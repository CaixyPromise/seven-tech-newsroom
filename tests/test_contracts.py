"""Offline regression checks for daily imports, archives and deployed revision checks."""
import copy
import datetime as dt
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import io
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import publish_issue as editorial
import build
import check_live
import collect
import news_graphics
import image_candidates
import usage_freshness
import daily_status
import check_daily

def baseline():return json.loads((ROOT/'content/edition.json').read_text())
TEST_DATE=(max(dt.date.fromisoformat(i['date']) for i in baseline()['issues'])+dt.timedelta(days=1)).isoformat()
NOW=TEST_DATE+'T01:00:00+00:00'
LATER=TEST_DATE+'T02:00:00+00:00'
def draft(count=3):
    events=[]
    for n in range(count):
        events.append({'id':f'test-event-{n}','category':'研究','title':f'测试事件 {n}',
          'summary':'仅在测试临时目录使用的摘要','body':['第一段交代测试消息。','第二段提供细节与背景。'],'facts':['一条测试事实'],
          'context':'测试背景','status':'已发布','published_at':TEST_DATE,
          'sources':[{'publisher':'Test','url':f'https://example.com/source-{n}'}],
          'graphic':{'layout':'specs','theme':'blue','eyebrow':'TEST','title':'测试数据图','caption':'测试来源','source_refs':[0],'items':[{'label':'指标一','value':'值一','detail':'事实一'},{'label':'指标二','value':'值二','detail':'事实二'}]}})
    return {'issue':{'date':TEST_DATE,'title':'测试期刊','dek':'离线回归测试',
            'coverage':'仅用于离线测试的下一期','lead_ids':['test-event-0']},'events':events}

class EditorialTests(unittest.TestCase):
    def test_same_day_reimport_preserves_identity_and_sources(self):
        content,issue=editorial.merge(baseline(),draft(),NOW)
        again,second=editorial.merge(content,draft(),LATER)
        self.assertEqual(issue['number'],second['number'])
        self.assertEqual(issue['published_at'],second['published_at'])
        self.assertEqual(content,again)
        self.assertEqual(len(content['issues']),len(again['issues']))

    def test_issue_below_floor_is_not_publishable(self):
        before=baseline()
        with self.assertRaisesRegex(ValueError,'3–20'):
            editorial.merge(before,draft(2),NOW)
        self.assertEqual(before,baseline())

    def test_reimport_recovers_interrupted_metrics_write_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as temp:
            repo=Path(temp)/'repo'
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns('.git','dist','output','__pycache__','work','build-manifest.json'))
            snapshot=json.loads((ROOT/'data/snapshot.json').read_text())
            usage=json.loads((ROOT/'data/usage.json').read_text())
            pending=repo/'work'/'daily'/TEST_DATE/'publication-snapshot.json';pending.parent.mkdir(parents=True)
            transaction={'purpose':'seven-tech-newsroom-publish-transaction','schema_version':1,
                         'issue_date':TEST_DATE,'saved_at':NOW,'snapshot':snapshot,'usage':usage}
            pending.write_text(json.dumps(transaction,ensure_ascii=False))
            metrics=repo/'data/issues'/f'{TEST_DATE}.json'
            metrics.write_text(json.dumps({'issue_date':TEST_DATE,'saved_at':NOW,'snapshot':snapshot,'usage':usage},ensure_ascii=False))
            first=editorial.publish(repo,draft(),NOW)
            imported=(repo/'content/edition.json').read_bytes()
            frozen=metrics.read_bytes()
            self.assertEqual(first['number'],f'{int(max(i["number"] for i in baseline()["issues"]))+1:03d}')
            self.assertEqual(json.loads(frozen)['snapshot']['collected_at'],snapshot['collected_at'])
            self.assertFalse(pending.exists())
            editorial.publish(repo,draft(),LATER)
            self.assertEqual(imported,(repo/'content/edition.json').read_bytes())
            self.assertEqual(frozen,metrics.read_bytes())

    def test_unconfirmed_issue_metrics_file_is_preserved_and_blocks_publish(self):
        with tempfile.TemporaryDirectory() as temp:
            repo=Path(temp)/'repo';shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns('.git','dist','output','__pycache__','work','build-manifest.json'))
            metrics=repo/'data/issues'/f'{TEST_DATE}.json';metrics.write_text('{"user_edit":"keep"}')
            with self.assertRaisesRegex(RuntimeError,'unconfirmed file'):
                editorial.publish(repo,draft(),NOW)
            self.assertEqual(metrics.read_text(),'{"user_edit":"keep"}')

    def test_publish_cli_fixture_then_repeat_adds_no_second_issue(self):
        with tempfile.TemporaryDirectory() as temp:
            repo=Path(temp)/'repo';shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns('.git','dist','output','__pycache__','work','build-manifest.json'))
            work=repo/'work'/'daily'/TEST_DATE;work.mkdir(parents=True)
            draft_path=repo/'work'/'draft.json';draft_path.write_text(json.dumps(draft(),ensure_ascii=False))
            candidate=work/'metrics-candidate-fixture.json';candidate.write_text((repo/'data/snapshot.json').read_text())
            baseline_bytes=(repo/'content/edition.json').read_bytes()
            command=[sys.executable,str(repo/'scripts/publish_issue.py'),'--draft',str(draft_path),'--snapshot-candidate',str(candidate)]
            check=subprocess.run(command+['--check-only'],cwd=repo,capture_output=True,text=True)
            self.assertEqual(check.returncode,0,check.stdout+check.stderr)
            self.assertEqual(baseline_bytes,(repo/'content/edition.json').read_bytes())
            self.assertFalse((repo/'data/issues'/f'{TEST_DATE}.json').exists())
            first=subprocess.run(command,cwd=repo,capture_output=True,text=True)
            self.assertEqual(first.returncode,0,first.stdout+first.stderr)
            first_edition=(repo/'content/edition.json').read_bytes()
            first_metrics=(repo/'data/issues'/f'{TEST_DATE}.json').read_bytes()
            self.assertEqual(json.loads(first.stdout)['events'],3)
            candidate.unlink()
            second=subprocess.run([sys.executable,str(repo/'scripts/publish_issue.py'),'--draft',str(draft_path)],cwd=repo,capture_output=True,text=True)
            self.assertEqual(second.returncode,0,second.stdout+second.stderr)
            self.assertEqual(first_edition,(repo/'content/edition.json').read_bytes())
            self.assertEqual(first_metrics,(repo/'data/issues'/f'{TEST_DATE}.json').read_bytes())
            self.assertEqual(len([i for i in json.loads(first_edition)['issues'] if i['date']==TEST_DATE]),1)

    def test_concurrent_publish_lock_refuses_second_writer(self):
        with tempfile.TemporaryDirectory() as temp:
            repo=Path(temp)/'repo';repo.mkdir()
            with editorial.publish_lock(repo):
                with self.assertRaisesRegex(RuntimeError,'already in progress'):
                    with editorial.publish_lock(repo):pass

    def test_correction_required_and_recorded(self):
        content,_=editorial.merge(baseline(),draft(),NOW)
        changed=draft();changed['events'][0]['summary']='修正后的摘要'
        with self.assertRaisesRegex(ValueError,'correction'):editorial.merge(content,changed,LATER)
        changed['events'][0]['corrections']=[{'at':LATER,'note':'更正测试事实'}]
        result,_=editorial.merge(content,changed,LATER)
        self.assertEqual(result['events'][-3]['summary'],'修正后的摘要')

    def test_new_draft_requires_narrative_body(self):
        d=draft();d['events'][0].pop('body')
        with self.assertRaisesRegex(ValueError,'narrative'):editorial.validate_draft(d)
        d=draft();d['events'][0]['body']='不能把正文写成单个字符串'
        with self.assertRaisesRegex(ValueError,'narrative'):editorial.validate_draft(d)

    def test_prose_is_shared_and_escaped_across_formats(self):
        publisher=build.Publisher('https://example.com/newsroom')
        event=copy.deepcopy(publisher.events['anthropic-s1-ipo-filing'])
        event['body']=['第一段包含 <script> 和 &，需要保留为文字。','第二段是连贯背景。']
        publisher.events[event['id']]=event
        html=publisher.article(event)
        self.assertIn('&lt;script&gt;',html)
        self.assertNotIn('<h2>关键事实</h2>',html)
        self.assertNotIn('<h2>范围与背景</h2>',html)
        issue=next(i for i in publisher.issues if event['id'] in i['event_ids'])
        self.assertIn(event['body'][0],publisher.markdown(issue))
        captured={}
        with patch.object(publisher,'write',side_effect=lambda path,text:captured.update({path:text})):
            publisher.rss()
        import xml.etree.ElementTree as ET
        descriptions=[item.findtext('description') for item in ET.fromstring(captured['feed.xml']).findall('./channel/item')]
        self.assertTrue(any('&lt;script&gt;' in item and event['body'][1] in item for item in descriptions))

    def test_issue_accepts_twenty_but_rejects_twenty_one(self):
        self.assertEqual(editorial.validate_draft(draft(20)),TEST_DATE)
        with self.assertRaisesRegex(ValueError,'3–20'):editorial.validate_draft(draft(21))

    def test_graphics_require_sources_and_safe_local_artwork(self):
        d=draft();d['events'][0]['graphic']['source_refs']=[5]
        with self.assertRaisesRegex(ValueError,'source references'):editorial.validate_draft(d)
        d=draft();d['events'][0]['artwork']={'path':'content/images/../../secrets.png'}
        with self.assertRaisesRegex(ValueError,'local'):editorial.validate_draft(d)
        d=draft();d['events'][0].pop('graphic')
        with self.assertRaisesRegex(ValueError,'graphic brief'):editorial.validate_draft(d)

    def test_graphic_text_is_escaped_and_chart_scale_is_validated(self):
        event=draft()['events'][0];event['issue_date']=TEST_DATE
        event['graphic']['title']='图示 <script> & 内容'
        svg=news_graphics.render(event)
        self.assertIn('&lt;script&gt;',svg)
        self.assertNotIn('<script>',svg)
        event['graphic'].update(layout='bars',axis_max=100)
        for item in event['graphic']['items']:item['amount']=120
        with self.assertRaisesRegex(ValueError,'scale'):news_graphics.render(event)

    def test_image_candidates_are_deduplicated_and_not_approved(self):
        parser=image_candidates.Images('https://example.com/news/')
        parser.feed('<meta property="og:image" content="/hero.jpg"><meta name="twitter:image" content="/hero.jpg"><img src="/logo.png"><img src="javascript:bad"><img src="chart.png" alt="真实图表">')
        self.assertEqual([r['image_url'] for r in parser.rows],['https://example.com/hero.jpg','https://example.com/news/chart.png'])
        with patch.object(image_candidates,'fetch_source',return_value=parser.rows):
            result=image_candidates.discover(draft()['events'][0])
        self.assertTrue(all(r['rights_status']=='needs-review' for r in result['candidates']))
        with patch.object(image_candidates,'fetch_source',side_effect=TimeoutError):
            failed=image_candidates.discover(draft()['events'][0])
        self.assertFalse(failed['candidates'])
        self.assertEqual(failed['errors'][0]['error'],'TimeoutError')

    def test_duplicate_primary_source_rejected(self):
        d=draft();d['events'][1]['sources']=copy.deepcopy(d['events'][0]['sources'])
        with self.assertRaisesRegex(ValueError,'duplicated'):editorial.validate_draft(d)

    def test_unsafe_id_and_unknown_date_rejected(self):
        d=draft();d['events'][0]['id']='../escape'
        with self.assertRaisesRegex(ValueError,'Unsafe'):editorial.validate_draft(d)
        d=draft();d['events'][0]['published_at']=None
        with self.assertRaisesRegex(ValueError,'labelled'):editorial.validate_draft(d)

    def test_existing_event_cannot_move_to_another_issue(self):
        d=draft();d['events'][0]['id']=baseline()['events'][0]['id'];d['issue']['lead_ids']=[d['events'][0]['id']]
        with self.assertRaisesRegex(ValueError,'different issue'):editorial.merge(baseline(),d,NOW)

    def test_same_day_event_set_is_fixed(self):
        content,_=editorial.merge(baseline(),draft(),NOW)
        d=draft();d['events'][2]['id']='new-event'
        with self.assertRaisesRegex(ValueError,'event set'):editorial.merge(content,d,LATER)

    def test_collection_failure_retains_last_good_snapshot(self):
        previous=(ROOT/'data/snapshot.json').read_bytes()
        failed=[(key,{'error_type':'NetworkFailure'},None) for key in collect.ENDPOINTS]
        with patch.object(collect,'fetch',side_effect=lambda pair:next(x for x in failed if x[0]==pair[0])):
            with self.assertRaisesRegex(SystemExit,'retained'):collect.main([])
        self.assertEqual(previous,(ROOT/'data/snapshot.json').read_bytes())

    def test_script_json_cannot_close_script_tag(self):
        encoded=build.script_json({'value':'</script><script>alert(1)</script>'})
        self.assertNotIn('</script>',encoded)
        self.assertEqual(json.loads(encoded)['value'],'</script><script>alert(1)</script>')

    def test_next_issue_build_and_verify(self):
        with tempfile.TemporaryDirectory() as temp:
            repo=Path(temp)/'repo'
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns('.git','dist','output','__pycache__','work','build-manifest.json'))
            content,issue=editorial.merge(baseline(),draft(20),NOW)
            (repo/'content/edition.json').write_text(json.dumps(content,ensure_ascii=False))
            frozen={'issue_date':issue['date'],'saved_at':NOW,'snapshot':json.loads((ROOT/'data/snapshot.json').read_text()),'usage':json.loads((ROOT/'data/usage.json').read_text())}
            snapshot_path=repo/issue['metric_snapshot'];snapshot_path.parent.mkdir(parents=True,exist_ok=True);snapshot_path.write_text(json.dumps(frozen))
            for script in ['build.py','verify.py']:
                result=subprocess.run([sys.executable,str(repo/'scripts'/script)],cwd=repo,capture_output=True,text=True)
                self.assertEqual(result.returncode,0,result.stdout+result.stderr)
            self.assertTrue((repo/f'dist/downloads/data/{TEST_DATE}.json').exists())
            self.assertIn('本期数据快照',(repo/f'dist/daily/{TEST_DATE}/index.html').read_text())
            self.assertIn('urn:ai-rizhi:daily:'+TEST_DATE,(repo/'dist/feed.xml').read_text())
            self.assertEqual((ROOT/'content/edition.json').read_text(),json.dumps(baseline(),ensure_ascii=False,indent=2)+'\n')

class LiveCheckTests(unittest.TestCase):
    def test_daily_cutoff_date_edges(self):
        zone=dt.timezone(dt.timedelta(hours=8))
        cases=[
            ('2026-12-12T01:10:00+08:00','2026-12-11'),
            ('2026-12-13T00:06:00+08:00','2026-12-12'),
            ('2026-12-19T14:59:00+08:00','2026-12-19'),
            ('2026-12-20T09:46:59+08:00','2026-12-19'),
            ('2026-12-20T09:47:00+08:00','2026-12-20'),
        ]
        for timestamp,expected in cases:
            with self.subTest(timestamp=timestamp):
                self.assertEqual(check_live.scheduled_issue_date(dt.datetime.fromisoformat(timestamp)),expected)

    def test_freshness_mismatch_is_failure(self):
        with patch.object(check_live,'get',return_value=json.dumps({'latest_issue_date':'2026-10-26'})):
            with self.assertRaisesRegex(ValueError,'stale'):check_live.inspect('https://example.com','2026-10-27')

    def test_wrong_commit_is_failure(self):
        with patch.object(check_live,'get',return_value=json.dumps({'latest_issue_date':'2026-10-27','batch_id':'batch','commit_sha':'old'})):
            with self.assertRaisesRegex(ValueError,'commit'):check_live.inspect('https://example.com',expected_commit='new')

    def test_rss_must_contain_exact_latest_issue_guid(self):
        site=json.loads((ROOT/'config/site.json').read_text())
        homepage='batch Seven Tech Newsroom '+site['author_url']+' '+site['repository_url']
        responses=[json.dumps({'latest_issue_date':TEST_DATE,'batch_id':'batch','commit_sha':'right'}),
                   homepage,'batch','<rss><channel><item><guid>urn:ai-rizhi:daily:old</guid></item></channel></rss>']
        with patch.object(check_live,'get',side_effect=responses):
            with self.assertRaisesRegex(ValueError,'RSS is missing the latest issue GUID'):
                check_live.inspect('https://example.com',TEST_DATE,'batch','right')

    def test_daily_workflow_passes_one_explicit_due_date_and_commit(self):
        workflow=(ROOT/'.github/workflows/daily-health.yml').read_text()
        self.assertIn('--resolve-scheduled-date',workflow)
        self.assertIn('scripts/check_daily.py --date "$CHECK_DATE" --commit "$GITHUB_SHA"',workflow)
        self.assertNotIn('check_live.py --today',workflow)

class UsageFreshnessTests(unittest.TestCase):
    def test_stale_openrouter_usage_is_rejected(self):
        old=copy.deepcopy(json.loads((ROOT/'data/usage.json').read_text()))
        old['source_as_of']='2026-10-31'
        with self.assertRaisesRegex(ValueError,'stale'):
            usage_freshness.validate_usage_freshness(old,now=dt.datetime(2026,12,2,1,tzinfo=dt.timezone.utc))

    def test_previous_utc_day_is_accepted_and_period_is_checked(self):
        fresh={'source_as_of':'2026-12-01','observed_at':'2026-12-02T14:30:00+00:00',
          'period_start':'2026-12-01T14:00:00Z','period_end':'2026-12-02T14:00:00Z',
          'source_url':'https://openrouter.ai/rankings','collection_method':'public page',
          'rows':[{'rank':1,'name':'Model','tokens_trillion':1.0,'change_label':'0%'}]}
        usage_freshness.validate_usage_freshness(fresh,now=dt.datetime(2026,12,2,15,tzinfo=dt.timezone.utc))
        fresh['period_end']='2026-12-02T15:00:00Z'
        with self.assertRaisesRegex(ValueError,'period'):
            usage_freshness.validate_usage_freshness(fresh,now=dt.datetime(2026,12,2,15,tzinfo=dt.timezone.utc))

    def test_historical_issue_metric_correction_is_visible(self):
        publisher=build.Publisher('https://example.com/newsroom')
        issue=next(i for i in publisher.issues if i.get('metric_snapshot') and
                   build.load(i['metric_snapshot']).get('usage_correction'))
        self.assertIn('指标更正',publisher.markdown(issue))
        self.assertIn('指标更正',publisher.issue_page(issue))

    def test_verify_rejects_stale_current_and_latest_issue_usage(self):
        with tempfile.TemporaryDirectory() as temp:
            repo=Path(temp)/'repo'
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns('.git','dist','output','__pycache__','work','build-manifest.json'))
            stale=json.loads((repo/'data/usage.json').read_text())
            stale.update({'source_as_of':'2026-10-31','period_start':'2026-10-31T00:00:00Z','period_end':'2026-11-01T00:00:00Z','observed_at':'2026-11-01T01:05:02+00:00'})
            (repo/'data/usage.json').write_text(json.dumps(stale,ensure_ascii=False))
            issue_path=repo/'data/issues/2026-12-02.json'
            saved=json.loads(issue_path.read_text());saved['usage']=stale
            issue_path.write_text(json.dumps(saved,ensure_ascii=False))
            for script in ['build.py']:
                result=subprocess.run([sys.executable,str(repo/'scripts'/script)],cwd=repo,capture_output=True,text=True)
                self.assertEqual(result.returncode,0,result.stdout+result.stderr)
            result=subprocess.run([sys.executable,str(repo/'scripts/verify.py')],cwd=repo,capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0,result.stdout+result.stderr)
            self.assertIn('OpenRouter daily usage is stale',result.stdout)

class CollectionReliabilityTests(unittest.TestCase):
    def test_transient_source_failure_retries_once_then_succeeds(self):
        failure=urllib.error.HTTPError('https://example.com',503,'Busy',{},None)
        response=io.BytesIO(b'{"ok": true}')
        response.status=200
        with patch.object(collect.urllib.request,'urlopen',side_effect=[failure,response]) as urlopen, patch.object(collect.time,'sleep') as sleep:
            key,meta,data=collect.fetch(('test','https://example.com'),attempts=2)
        self.assertEqual(data,{'ok':True})
        self.assertEqual(meta['http_status'],200)
        self.assertEqual(urlopen.call_count,2)
        sleep.assert_called_once()

    def test_staged_collection_survives_interruption_and_rerun(self):
        with tempfile.TemporaryDirectory() as temp:
            repo=Path(temp)/'repo';shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns('.git','dist','output','__pycache__','work','build-manifest.json'))
            tracked=repo/'data/snapshot.json';before=tracked.read_bytes()
            user_note=repo/'work/user-note.txt';user_note.parent.mkdir(parents=True,exist_ok=True);user_note.write_text('keep this foreign work')
            observations_before=sorted(path.name for path in (repo/'data/observations').glob('*'))
            endpoint_pairs=list(collect.ENDPOINTS.items())
            generation={'value':0}
            def fake_fetch(pair):
                key,url=pair
                stamp=f'2026-12-20T0{generation["value"]}:00:00+00:00'
                meta={'source_url':url,'observed_at':stamp,'http_status':200,'response_sha256':'a'*64}
                if key.startswith('github:'):
                    name=key.split(':',1)[1]
                    data={'full_name':name,'name':name.split('/')[-1],'html_url':'https://github.com/'+name,'stargazers_count':100+generation['value'],'forks_count':10,'description':'test'}
                elif key.startswith('hf:'):
                    data=[{'id':'test/model','downloads':1000+generation['value'],'likes':5,'pipeline_tag':key.split(':',1)[1]}]
                else:
                    data={'data':[{'id':mid,'name':mid,'pricing':{'prompt':'0.000001','completion':'0.000002'},'context_length':1000} for mid in ['moonshotai/kimi-k3.1-pro','minimax/minimax-m3.1-flash','deepseek/deepseek-v4.1-flash-1017','anthropic/claude-sonnet-5.5','anthropic/claude-haiku-5.5','openai/gpt-6-luna','google/gemini-4-argon','qwen/qwen3.8-max']]}
                return key,meta,data
            with patch.object(collect,'ENDPOINTS',dict(endpoint_pairs)):
                collect.collect(root=repo,fetcher=fake_fetch)
                candidates=sorted((repo/'work'/'daily').rglob('metrics-candidate-*.json'))
                self.assertEqual(len(candidates),1)
                candidate=candidates[0]
                first=json.loads(candidate.read_text())
                self.assertEqual(before,tracked.read_bytes())
                self.assertEqual(observations_before,sorted(path.name for path in (repo/'data/observations').glob('*')))
                # Simulate interruption after collection; the next run creates a separate ignored candidate.
                generation['value']=1
                collect.collect(root=repo,fetcher=fake_fetch)
                with self.assertRaisesRegex(RuntimeError,'already exists'):
                    collect.collect(output_path=user_note,root=repo,fetcher=fake_fetch)
                candidates=sorted((repo/'work'/'daily').rglob('metrics-candidate-*.json'))
            self.assertEqual(len(candidates),2)
            second=json.loads(candidates[-1].read_text())
            self.assertNotEqual(first['collected_at'],second['collected_at'])
            self.assertTrue(candidate.exists())
            self.assertEqual(before,tracked.read_bytes())
            self.assertEqual(user_note.read_text(),'keep this foreign work')

    def test_publish_refuses_to_overwrite_external_change_after_read(self):
        with tempfile.TemporaryDirectory() as temp:
            target=Path(temp)/'protected.json';baseline_bytes=b'{"baseline":true}\n';target.write_bytes(baseline_bytes)
            target.write_text('{"user_edit":"keep"}\n')
            with self.assertRaisesRegex(RuntimeError,'refusing to overwrite'):
                editorial.atomic_json(target,{'assistant':'write'},expected_bytes=baseline_bytes)
            self.assertEqual(target.read_text(),'{"user_edit":"keep"}\n')

class DailyStatusTests(unittest.TestCase):
    def test_normal_no_publish_is_distinguished_from_missing_or_stale(self):
        with tempfile.TemporaryDirectory() as temp:
            repo=Path(temp)/'repo';shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns('.git','dist','output','__pycache__','work','build-manifest.json'))
            last=max(i['date'] for i in baseline()['issues'])
            record=daily_status.write_record(repo,TEST_DATE,'no_publish',2,'Only two window-valid stories',now=NOW)
            self.assertEqual(record['last_issue_date'],last)
            with patch.object(check_live,'inspect',return_value={'latest_issue_date':last,'commit_sha':'target'}) as inspect:
                result=check_daily.inspect(repo,'https://example.com',TEST_DATE,'target')
            self.assertEqual(result['result'],'PASS')
            inspect.assert_called_once()
            with patch.object(check_live,'inspect',return_value={'latest_issue_date':'2026-10-01','commit_sha':'target'}):
                with self.assertRaisesRegex(ValueError,'last published issue'):
                    check_daily.inspect(repo,'https://example.com',TEST_DATE,'target')
            (repo/'data/daily-status'/f'{TEST_DATE}.json').unlink()
            with self.assertRaisesRegex(ValueError,'missing daily run status'):
                check_daily.inspect(repo,'https://example.com',TEST_DATE,'target')

    def test_published_status_requires_current_issue_and_strict_commit(self):
        with tempfile.TemporaryDirectory() as temp:
            repo=Path(temp)/'repo';shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns('.git','dist','output','__pycache__','work','build-manifest.json'))
            content,issue=editorial.merge(json.loads((repo/'content/edition.json').read_text()),draft(),NOW)
            (repo/'content/edition.json').write_text(json.dumps(content,ensure_ascii=False))
            record=daily_status.write_record(repo,TEST_DATE,'published',3,issue_number=issue['number'],batch_id='batch-1',now=NOW)
            with patch.object(check_live,'inspect',return_value={'latest_issue_date':TEST_DATE,'commit_sha':'right'}) as inspect:
                self.assertEqual(check_daily.inspect(repo,'https://example.com',TEST_DATE,'right')['result'],'PASS')
            self.assertEqual(inspect.call_args.args,( 'https://example.com',))
            self.assertEqual(inspect.call_args.kwargs,{'expected_date':TEST_DATE,'expected_batch':'batch-1','expected_commit':'right'})
            with patch.object(check_live,'inspect',side_effect=ValueError('Deployed commit does not match')):
                with self.assertRaisesRegex(ValueError,'commit'):
                    check_daily.inspect(repo,'https://example.com',TEST_DATE,'wrong')

if __name__=='__main__':unittest.main()
