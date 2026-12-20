#!/usr/bin/env python3
"""Focused static content, routing, provenance and feed acceptance checks."""
from collections import Counter
from check_daily import validate_record as validate_daily_record
from news_graphics import validate_graphic
from publish_issue import validate_presentation
from usage_freshness import validate_usage_freshness
from html.parser import HTMLParser
import datetime as dt
from email.utils import parsedate_to_datetime
import re
import hashlib
import importlib.util
import json
from pathlib import Path
import posixpath
import urllib.parse
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'dist'
errors=[];counts=Counter()
def check(ok,msg):
    counts['assertions']+=1
    if not ok:errors.append(msg)
class Page(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.refs=[];self.meta={};self.lang=None;self.h1=0;self.title=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id'in a:self.ids.append(a['id'])
        if tag=='html':self.lang=a.get('lang')
        if tag=='h1':self.h1+=1
        if tag=='title':self.title=True
        if tag=='meta':self.meta[a.get('name')]=a.get('content')
        for key in ['href','src']:
            if key in a:self.refs.append(a[key])
        if tag=='img':check(bool(a.get('alt')),f'Missing image alt: {a}')
pages={}
for path in OUT.rglob('*.html'):
    parser=Page();parser.feed(path.read_text());pages[path.relative_to(OUT).as_posix()]=parser
    check(parser.lang=='zh-CN',f'Language: {path}')
    check(parser.h1==1,f'Expected 1 h1: {path}, got {parser.h1}')
    check(parser.title,f'Missing title: {path}')
    check(len(parser.ids)==len(set(parser.ids)),f'Duplicate IDs: {path}')
for key,p in pages.items():
    for raw in p.refs:
        parsed=urllib.parse.urlparse(raw)
        if parsed.scheme or raw.startswith('//'):continue
        rel=posixpath.normpath(posixpath.join(posixpath.dirname(key),urllib.parse.unquote(parsed.path))) if parsed.path else key
        path=OUT/rel
        check(path.exists(),f'Broken local reference in {key}: {raw}')
        if parsed.fragment and rel in pages:check(parsed.fragment in pages[rel].ids,f'Broken fragment in {key}: {raw}')
manifest=json.loads((ROOT/'build-manifest.json').read_text())
content=json.loads((ROOT/'content/edition.json').read_text())
snapshot=json.loads((ROOT/'data/snapshot.json').read_text())
usage=json.loads((ROOT/'data/usage.json').read_text())
for key,p in pages.items():check(p.meta.get('ai-daily-batch')==manifest['batch_id'],f'Batch mismatch: {key}')
site=json.loads((ROOT/'config/site.json').read_text())
issues=content['issues'];events=content['events'];event_map={e['id']:e for e in events}
check(bool(issues) and bool(events),'Need sourced issues and events')
check(len({i['date'] for i in issues})==len(issues),'Duplicate issue dates')
check(len({i['number'] for i in issues})==len(issues),'Duplicate issue numbers')
check(len(event_map)==len(events),'Duplicate event IDs')
referenced=[]
for issue in issues:
    dt.date.fromisoformat(issue['date']);dt.datetime.fromisoformat(issue['published_at'])
    check(1<=len(issue['event_ids'])<=20,'Issue must have at most 20 events')
    check(1<=len(issue['lead_ids'])<=3 and set(issue['lead_ids'])<=set(issue['event_ids']),'Invalid lead set')
    if issue.get('presentation') is not None:
        try:validate_presentation(issue['presentation'],issue['event_ids'],issue['date'])
        except (ValueError,TypeError) as exc:check(False,f'Invalid daily presentation in issue {issue["date"]}: {exc}')
    for key in issue['event_ids']:
        check(key in event_map and event_map[key]['issue_date']==issue['date'],'Event ownership mismatch: '+key)
        referenced.append(key)
    if issue.get('metric_snapshot'):
        path=ROOT/issue['metric_snapshot'];check(path.is_file(),'Missing frozen metrics')
        if path.is_file():
            saved=json.loads(path.read_text());check(saved['issue_date']==issue['date'],'Frozen metrics issue mismatch')
            check(bool(saved['snapshot']['sources']),'Frozen metrics lack provenance')
    else:check(issue.get('kind')=='回溯样刊','Daily edition needs an actual saved metrics snapshot')
check(len(referenced)==len(set(referenced))==len(events),'Orphaned or multiply owned events')
for e in events:
    check(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',e['id']) is not None,'Unsafe event ID')
    check(bool(e['sources']) and bool(e['verified_at']),'Missing news provenance')
    for source in e['sources']:
        check(urllib.parse.urlparse(source['url']).scheme=='https','News source must use HTTPS')
        check(bool(source.get('accessed_at')),'News source missing access time')
check(all(e.get('daily_delta') is None or e.get('comparison_start') for e in snapshot['github']),'Unsubstantiated daily change')
check(all(r.get('http_status')==200 for r in snapshot['sources']),'Required source collection failed')
dt.date.fromisoformat(usage['source_as_of'])
check(bool(usage['collection_method']) and bool(usage['source_url']),'Usage provenance missing')
check(usage['license']=='CC BY 4.0','Missing usage attribution')
sgt_today=dt.datetime.now(dt.timezone.utc).astimezone(ZoneInfo('Asia/Singapore')).date().isoformat()
daily_status_path=ROOT/'data'/'daily-status'/f'{sgt_today}.json'
normal_no_publish=False
if daily_status_path.is_file():
    # A valid same-day no-publish record keeps the previous issue's metrics frozen.
    # Only the source-date age bound is waived; ranking and window checks still run.
    try:
        daily_record=validate_daily_record(ROOT,sgt_today)
        normal_no_publish=daily_record['outcome']=='no_publish'
    except (OSError,ValueError,KeyError,TypeError) as exc:
        check(False,f'Invalid current daily status: {exc}')
try:validate_usage_freshness(usage,allow_stale_source=normal_no_publish)
except ValueError as exc:check(False,str(exc))
latest_issue=max(issues,key=lambda row:row['date']) if issues else None
latest_saved=None
if latest_issue and latest_issue.get('metric_snapshot'):
    latest_path=ROOT/latest_issue['metric_snapshot']
    if latest_path.is_file():
        latest_saved=json.loads(latest_path.read_text())
        latest_usage=latest_saved.get('usage',{})
        try:validate_usage_freshness(latest_usage,allow_stale_source=normal_no_publish)
        except ValueError as exc:check(False,'Latest issue usage: '+str(exc))
        check(latest_usage==usage,'Latest issue OpenRouter snapshot differs from current data')
        correction=latest_saved.get('usage_correction')
        if correction:
            previous_path=correction.get('previous_snapshot_path','')
            previous_file=(ROOT/previous_path).resolve()
            try:previous_file.relative_to(ROOT.resolve());within_repo=True
            except ValueError:within_repo=False
            check(within_repo and previous_file.is_file(),'OpenRouter correction must preserve its prior snapshot')
            if within_repo and previous_file.is_file():
                previous=json.loads(previous_file.read_text())
                check(previous.get('usage',{}).get('source_as_of')==correction.get('previous_source_as_of'),'OpenRouter correction prior date mismatch')
            check(correction.get('corrected_source_as_of')==latest_usage.get('source_as_of'),'OpenRouter correction date mismatch')
            check(bool(correction.get('note') and correction.get('corrected_at')),'OpenRouter correction needs a dated public note')
check(bool(snapshot['prices']) and bool(snapshot['github']) and bool(snapshot['huggingface']),'Missing metrics group')
for key in pages:
    text=(OUT/key).read_text();footer=text.split('<footer',1)[-1]
    check(site['name'] in text,'Missing product name: '+key)
    check(site['author_url'] in footer and site['repository_url'] in footer,'Footer attribution missing: '+key)
status=json.loads((OUT/'status.json').read_text())
check(status['batch_id']==manifest['batch_id'],'Status batch mismatch')
check(status['latest_issue_date']==max(i['date'] for i in issues),'Status edition mismatch')
rss=ET.parse(OUT/'feed.xml');items=rss.findall('./channel/item')
atom=ET.parse(OUT/'atom.xml');ns='{http://www.w3.org/2005/Atom}'
check(len(items)==len(issues),'RSS item count')
check(len(atom.findall(ns+'entry'))==len(issues),'Atom item count')
guids=[i.findtext('guid') for i in items];check(len(set(guids))==len(issues),'RSS duplicate GUIDs')
for item in items:
    link=item.findtext('link');check(link.startswith(manifest['base_url']+'/'),'RSS origin mismatch')
    target=link[len(manifest['base_url'])+1:];check((OUT/target).exists(),'RSS link missing: '+target)
    check('原始资料' in item.findtext('description'),'RSS source links missing')
    check(parsedate_to_datetime(item.findtext('pubDate')).tzinfo is not None,'RSS publication date missing')
for e in content['events']:
    validate_graphic(e)
    if e.get('artwork'):check((ROOT/e['artwork']['path']).is_file(),'Missing local artwork')
    root=ET.fromstring((OUT/'assets/visuals'/f'{e["id"]}.svg').read_text())
    check(root.tag.endswith('svg'),'Invalid news SVG')
    if e['published_at'] is None:check('待确认' in e['status'],'Unknown date unlabelled')
check(set(guids)=={'urn:ai-rizhi:daily:'+i['date'] for i in issues},'RSS identity mismatch')
print(f'Checked {len(pages)} pages, {len(events)} event SVGs, 2 feeds; {counts["assertions"]} assertions.')
if errors:
    print('\n'.join('FAIL: '+e for e in errors));raise SystemExit(1)
print('PASS: internal links, anchors, content provenance, batch IDs, RSS/Atom and metric scope.')
