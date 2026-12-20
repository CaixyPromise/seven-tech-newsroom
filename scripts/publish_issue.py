#!/usr/bin/env python3
"""Validate and import a sourced editorial draft; never execute draft content."""
import argparse
import copy
import fcntl
import datetime as dt
import json
from pathlib import Path
import re
import tempfile
from urllib.parse import urlparse
from collect import validate_snapshot, save_snapshot
from news_graphics import validate_graphic
from usage_freshness import validate_usage_freshness

ROOT=Path(__file__).resolve().parents[1]
_UNSET=object()
CATEGORIES={'模型','产品','价格','开源','研究','基础设施','产业','治理'}
def require(ok,message):
    if not ok:raise ValueError(message)
def safe_text(value,label,maximum):
    require(isinstance(value,str) and 0<len(value.strip())<=maximum,f'Invalid {label}')
    require(not any(c in value for c in ['\x00','\r']),f'Invalid control character in {label}')
    return value.strip()
def validate_draft(draft):
    issue=draft['issue'];date=dt.date.fromisoformat(issue['date']).isoformat()
    for key,limit in [('title',100),('dek',200),('coverage',180)]:safe_text(issue[key],key,limit)
    events=draft['events'];require(3<=len(events)<=20,'A reviewed issue requires 3–20 independent events')
    ids=set();urls=set()
    for e in events:
        require(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',e['id']) is not None,'Unsafe event ID')
        require(e['id'] not in ids,'Duplicate event ID');ids.add(e['id'])
        require(e['category'] in CATEGORIES,'Unknown category')
        for key,limit in [('title',120),('summary',350),('context',450),('status',80)]:safe_text(e[key],key,limit)
        body=e.get('body')
        require(isinstance(body,list) and 2<=len(body)<=4,'Need 2–4 narrative body paragraphs')
        for paragraph in body:safe_text(paragraph,'body paragraph',500)
        require(1<=len(e['facts'])<=4,'Need 1–4 sourced facts')
        for f in e['facts']:safe_text(f,'fact',250)
        require(1<=len(e['sources'])<=5,'Need original source links')
        for source in e['sources']:
            parsed=urlparse(source['url'])
            require(parsed.scheme=='https' and parsed.hostname and not parsed.username and not parsed.password,'Source must be a public HTTPS URL')
            require(parsed.hostname not in ['localhost','127.0.0.1'] and not re.match(r'^\d+\.\d+\.\d+\.\d+$',parsed.hostname),'Private/IP source is not allowed')
            safe_text(source['publisher'],'publisher',100)
        validate_graphic(e)
        main=e['sources'][0]['url'];require(main not in urls,'Same primary source duplicated');urls.add(main)
        if e.get('published_at'):dt.date.fromisoformat(e['published_at'][:10])
        else:require('待确认' in e['status'],'Unknown date must be labelled')
    require(1<=len(issue['lead_ids'])<=3 and set(issue['lead_ids'])<=ids,'Lead IDs must belong to this issue')
    if 'presentation' in issue:validate_presentation(issue['presentation'],[e['id'] for e in events],date)
    return date

def validate_presentation(presentation,event_ids,issue_date):
    require(isinstance(presentation,dict) and presentation.get('schema_version')==1,'Invalid daily presentation schema')
    deep=presentation.get('deep_dive')
    require(isinstance(deep,dict),'Daily presentation needs one deep-dive record')
    deep_id=deep.get('event_id')
    require(isinstance(deep_id,str) and deep_id in event_ids,'Deep-dive event is outside this issue')
    for key,label in [('what_changed','what changed'),('who_can_use','who can use it'),('unverified','what remains unverified')]:
        safe_text(deep.get(key),f'deep-dive {label}',700)
    briefs=presentation.get('brief_event_ids')
    require(isinstance(briefs,list) and 2<=len(briefs)<=6,'Daily presentation should target 4–6 briefs; 2 are allowed at the existing issue floor')
    require(all(isinstance(key,str) for key in briefs),'Daily presentation brief IDs must be strings')
    require(len(set(briefs))==len(briefs) and deep_id not in briefs,'Daily presentation event IDs must be unique')
    require([deep_id,*briefs]==event_ids,'Daily presentation must account for every issue event in display order')
    trending=presentation.get('github_trending')
    if trending is None:return presentation
    require(isinstance(trending,dict) and trending.get('schema_version')==1,'Invalid GitHub Trending snapshot schema')
    require(trending.get('source_url')=='https://github.com/trending?since=daily','GitHub Trending source must be its official daily HTML page')
    try:observed=dt.datetime.fromisoformat(trending['collected_at'].replace('Z','+00:00'))
    except (KeyError,ValueError,TypeError) as exc:raise ValueError('GitHub Trending collection time is invalid') from exc
    require(observed.tzinfo is not None,'GitHub Trending collection time needs a timezone')
    require(observed.astimezone(dt.timezone(dt.timedelta(hours=8))).date().isoformat()==issue_date,
            'GitHub Trending snapshot is from a different UTC+8 issue date')
    if trending.get('status')=='skipped':
        safe_text(trending.get('reason'),'GitHub Trending skip reason',240)
        require(trending.get('entries',[])==[] and trending.get('featured',[])==[],
                'Skipped GitHub Trending must not carry stale ranking entries')
        return presentation
    require(trending.get('status')=='available','GitHub Trending status must be available or skipped')
    require(trending.get('stats_scope')=='GitHub page label: stars today','GitHub Trending stats scope must preserve the source label')
    entries=trending.get('entries')
    require(isinstance(entries,list) and len(entries)==5,'GitHub Trending snapshot needs the original Top 5 rows')
    repositories=[]
    for rank,row in enumerate(entries,1):
        require(isinstance(row,dict) and row.get('rank')==rank,'GitHub Trending rows must keep official Top 5 order')
        repository=safe_text(row.get('repository'),'GitHub repository',120)
        require(re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',repository) is not None,'Invalid GitHub repository name')
        require(row.get('url')=='https://github.com/'+repository,'GitHub Trending repository URL mismatch')
        require(repository not in repositories,'Duplicate GitHub Trending repository');repositories.append(repository)
        for field in ['stars_today','total_stars','forks']:
            value=row.get(field)
            require(isinstance(value,int) and not isinstance(value,bool) and value>=0,f'Invalid GitHub Trending {field}')
        label=safe_text(row.get('stats_label'),'GitHub stars today source label',80)
        require(label==f'{row["stars_today"]:,} stars today','GitHub stars today label/value mismatch')
        require(isinstance(row.get('description'),str) and len(row['description'])<=1000,'Invalid GitHub project description')
        require(row.get('language') is None or isinstance(row.get('language'),str),'Invalid GitHub project language')
    featured=trending.get('featured')
    require(isinstance(featured,list) and 1<=len(featured)<=2,'Choose one or two suitable GitHub projects')
    seen=set()
    for item in featured:
        require(isinstance(item,dict),'Invalid featured GitHub project explanation')
        repository=safe_text(item.get('repository'),'featured GitHub repository',120)
        require(repository in repositories and repository not in seen,'Featured GitHub project must be unique and in the Top 5');seen.add(repository)
        evidence=urlparse(safe_text(item.get('evidence_url'),'GitHub project source URL',500))
        require(evidence.scheme=='https' and evidence.hostname=='github.com' and
                (evidence.path==f'/{repository}' or evidence.path.startswith(f'/{repository}/')),
                'Featured GitHub explanation needs an original repository source')
        safe_text(item.get('use_case'),'GitHub project use case',500)
        safe_text(item.get('best_fit'),'GitHub project fit',500)
    return presentation
def merge(content,draft,now):
    date=validate_draft(draft);out=copy.deepcopy(content)
    old_issue=next((i for i in out['issues'] if i['date']==date),None)
    old_events={e['id']:e for e in out['events']}
    for event in draft['events']:
        prior=old_events.get(event['id'])
        require(not prior or prior['issue_date']==date,'Existing event belongs to a different issue; link follow-up or choose a new ID')
        e=copy.deepcopy(event);e['issue_date']=date
        e['discovered_at']=prior['discovered_at'] if prior else now
        e['verified_at']=e.get('verified_at',now)
        if prior and prior.get('editorial_updated_at'):e.setdefault('editorial_updated_at',prior['editorial_updated_at'])
        e.setdefault('published_at',None);e.setdefault('visual','grid');e.setdefault('tags',[e['category']])
        e.setdefault('corrections',prior.get('corrections',[]) if prior else [])
        e.setdefault('publication_precision','date' if e['published_at'] else 'unknown')
        for s in e['sources']:
            old_source=next((x for x in prior['sources'] if x['url']==s['url']),{}) if prior else {}
            s.setdefault('accessed_at',old_source.get('accessed_at',now));s.setdefault('published_at',e['published_at']);s.setdefault('title',e['title'])
        if prior:
            changed={k:v for k,v in e.items() if k not in ['verified_at','corrections']} != {k:v for k,v in prior.items() if k not in ['verified_at','corrections']}
            if changed:
                require(bool(e['corrections']) and e['corrections']!=prior.get('corrections',[]),'Changing an existing event requires a new correction record')
            else:
                e=copy.deepcopy(prior)
        for correction in e['corrections']:
            dt.datetime.fromisoformat(correction['at']);safe_text(correction['note'],'correction note',300)
        old_events[e['id']]=e
    ids=[e['id'] for e in draft['events']]
    if old_issue:require(ids==old_issue['event_ids'],'Same-day corrections must preserve the published event set')
    issue=copy.deepcopy(draft['issue']);issue['event_ids']=ids
    issue['number']=old_issue['number'] if old_issue else f'{max((int(i["number"]) for i in out["issues"]),default=0)+1:03d}'
    issue['published_at']=old_issue['published_at'] if old_issue else now
    issue['updated_at']=now;issue['kind']=old_issue.get('kind','每日精选') if old_issue else '每日精选'
    issue['metric_snapshot']=old_issue.get('metric_snapshot') if old_issue else f'data/issues/{date}.json'
    if old_issue:
        prior_presentation=old_issue.get('presentation')
        proposed_presentation=issue.get('presentation')
        require(proposed_presentation is None or proposed_presentation==prior_presentation,
                'Same-day reimport cannot replace the published daily presentation snapshot')
        if prior_presentation is not None:issue['presentation']=copy.deepcopy(prior_presentation)
    out['events']=list(old_events.values());out['issues']=[i for i in out['issues'] if i['date']!=date]+[issue]
    if old_issue:
        same_issue={k:v for k,v in issue.items() if k!='updated_at'}=={k:v for k,v in old_issue.items() if k!='updated_at'}
        if same_issue and out['events']==content['events']:
            return copy.deepcopy(content),copy.deepcopy(old_issue)
    out['updated_at']=now
    return out,issue
def atomic_json(path,data,expected_bytes=_UNSET):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile('w',dir=path.parent,delete=False,encoding='utf-8') as f:
        json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n');tmp=Path(f.name)
    if expected_bytes is not _UNSET:
        current=path.read_bytes() if path.exists() else None
        if current!=expected_bytes:
            tmp.unlink(missing_ok=True)
            raise RuntimeError(f'Protected file changed during publish; refusing to overwrite {path.name}')
    tmp.replace(path)

def publish_lock(root=ROOT):
    """Serialize writes; flock is released by the OS after a process crash."""
    from contextlib import contextmanager
    @contextmanager
    def held():
        path=Path(root)/'work'/'publish-issue.lock'
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('a+') as stream:
            try:fcntl.flock(stream.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError as exc:raise RuntimeError('Another issue import is already in progress') from exc
            try:yield
            finally:fcntl.flock(stream.fileno(),fcntl.LOCK_UN)
    return held()

def publish(root,draft,now=None,check_only=False,snapshot_candidate=None):
    root=Path(root)
    now=now or dt.datetime.now(dt.timezone.utc).isoformat()
    draft_obj=json.loads(Path(draft).read_text(encoding='utf-8')) if isinstance(draft,(str,Path)) else copy.deepcopy(draft)
    content_path=root/'content/edition.json'
    content_raw=content_path.read_bytes()
    content=json.loads(content_raw)
    candidate_path=Path(snapshot_candidate) if snapshot_candidate else None
    if candidate_path and not candidate_path.is_absolute():candidate_path=root/candidate_path
    def load_candidate():
        candidate=json.loads(candidate_path.read_text(encoding='utf-8')) if candidate_path else json.loads((root/'data/snapshot.json').read_text(encoding='utf-8'))
        return validate_snapshot(candidate)
    out,issue=merge(content,draft_obj,now)
    old_issue=next((row for row in content['issues'] if row['date']==issue['date']),None)
    metrics=root/issue['metric_snapshot'] if issue['metric_snapshot'] else None
    usage=json.loads((root/'data/usage.json').read_text(encoding='utf-8'))
    if check_only and metrics and (not old_issue or not metrics.exists()):
        pending=root/'work'/'daily'/issue['date']/'publication-snapshot.json'
        if pending.exists():
            transaction=json.loads(pending.read_text(encoding='utf-8'))
            if (not isinstance(transaction,dict) or transaction.get('purpose')!='seven-tech-newsroom-publish-transaction'
                    or transaction.get('schema_version')!=1 or transaction.get('issue_date')!=issue['date']):
                raise RuntimeError('Interrupted publish record does not match this issue; preserving it')
            validate_snapshot(transaction.get('snapshot'))
        else:
            load_candidate()
    if not check_only:
        with publish_lock(root):
            # Re-read after acquiring the lock so concurrent same-day imports are serialized.
            content_raw=content_path.read_bytes()
            content=json.loads(content_path.read_text(encoding='utf-8'))
            out,issue=merge(content,draft_obj,now)
            old_issue=next((row for row in content['issues'] if row['date']==issue['date']),None)
            metrics=root/issue['metric_snapshot'] if issue['metric_snapshot'] else None
            usage=json.loads((root/'data/usage.json').read_text(encoding='utf-8'))
            pending=root/'work'/'daily'/issue['date']/'publication-snapshot.json'
            pending_raw=pending.read_bytes() if pending.exists() else None
            pending_record=None
            if pending_raw is not None:
                try:pending_record=json.loads(pending_raw)
                except (json.JSONDecodeError,UnicodeDecodeError):pending_record=None
            pending_owned=(isinstance(pending_record,dict) and
                           pending_record.get('purpose')=='seven-tech-newsroom-publish-transaction' and
                           pending_record.get('schema_version')==1 and pending_record.get('issue_date')==issue['date'])
            if old_issue and metrics and not metrics.exists() and not pending.exists():
                raise RuntimeError('Published issue metrics are missing and no interrupted publish snapshot is available; preserving history')
            if not old_issue and metrics and metrics.exists() and not pending.exists():
                raise RuntimeError('Issue metrics destination already exists without an interrupted publish record; preserving the unconfirmed file')
            if metrics and (not old_issue or not metrics.exists()):
                # Keep the exact reviewed metrics input across interruption between snapshot,
                # frozen metrics and edition writes. A same-day retry reuses this owned file.
                if pending.exists():
                    transaction=pending_record
                    if not pending_owned:
                        raise RuntimeError('Interrupted publish record does not match this issue; preserving it')
                    publication_candidate=validate_snapshot(transaction.get('snapshot'))
                    frozen_usage=transaction.get('usage')
                    saved_at=transaction.get('saved_at')
                    if not isinstance(frozen_usage,dict) or not isinstance(saved_at,str):
                        raise RuntimeError('Interrupted publish record is incomplete; preserving it')
                    validate_usage_freshness(frozen_usage)
                else:
                    validate_usage_freshness(usage)
                    publication_candidate=load_candidate()
                    saved_at=now
                    frozen_usage=usage
                    transaction={'purpose':'seven-tech-newsroom-publish-transaction','schema_version':1,
                                 'issue_date':issue['date'],'saved_at':saved_at,
                                 'snapshot':publication_candidate,'usage':frozen_usage}
                    atomic_json(pending,transaction,expected_bytes=None)
                    pending_raw=pending.read_bytes()
                snapshot_path=root/'data/snapshot.json'
                current_snapshot_raw=snapshot_path.read_bytes() if snapshot_path.exists() else None
                if not old_issue and current_snapshot_raw!=((json.dumps(publication_candidate,ensure_ascii=False,indent=2)+'\n').encode()):
                    save_snapshot(publication_candidate,snapshot_path,root=root,preserve_previous=True,
                                  expected_current_bytes=current_snapshot_raw)
                metric_record={'issue_date':issue['date'],'saved_at':saved_at,
                               'snapshot':publication_candidate,'usage':frozen_usage}
                if metrics.exists():
                    existing=json.loads(metrics.read_text(encoding='utf-8'))
                    if existing!=metric_record:
                        raise RuntimeError('Issue metrics changed during interrupted publish; preserving the unconfirmed file')
                else:
                    atomic_json(metrics,metric_record,expected_bytes=None)
            if out!=content:
                atomic_json(content_path,out,expected_bytes=content_raw)
            if metrics and metrics.exists() and pending_owned and pending.exists() and pending.read_bytes()==pending_raw:
                pending.unlink()
    return issue

def main(argv=None,root=ROOT):
    p=argparse.ArgumentParser();p.add_argument('--draft',required=True);p.add_argument('--check-only',action='store_true');p.add_argument('--snapshot-candidate');args=p.parse_args(argv)
    issue=publish(root,args.draft,check_only=args.check_only,snapshot_candidate=args.snapshot_candidate)
    print(json.dumps({'date':issue['date'],'number':issue['number'],'events':len(issue['event_ids']),'check_only':args.check_only},ensure_ascii=False))
if __name__=='__main__':main()
