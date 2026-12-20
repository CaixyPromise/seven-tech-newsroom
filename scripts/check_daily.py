#!/usr/bin/env python3
"""Validate a daily editorial outcome and its deployed Pages/RSS state."""
import argparse
import datetime as dt
import json
from pathlib import Path
import time

import check_live
import daily_status

ROOT=Path(__file__).resolve().parents[1]

def validate_record(root,expected_date):
    root=Path(root);expected_date=dt.date.fromisoformat(expected_date).isoformat()
    path=root/'data'/'daily-status'/f'{expected_date}.json'
    if not path.is_file():
        raise ValueError(f'missing daily run status for {expected_date}')
    record=json.loads(path.read_text(encoding='utf-8'))
    if record.get('schema_version')!=1 or record.get('date')!=expected_date:
        raise ValueError('Daily run status schema/date mismatch')
    try:dt.datetime.fromisoformat(record['recorded_at'].replace('Z','+00:00'))
    except (KeyError,ValueError,TypeError) as exc:raise ValueError('Daily run status timestamp is invalid') from exc
    edition=daily_status.load_edition(root)
    issues={row['date']:row for row in edition['issues']}
    latest=max(edition['issues'],key=lambda row:row['date'])
    count=record.get('eligible_event_count')
    if record.get('outcome')=='published':
        issue=issues.get(expected_date)
        if issue is None or latest['date']!=expected_date:
            raise ValueError('Published run status does not match the latest repository issue')
        if not isinstance(count,int) or isinstance(count,bool) or count!=len(issue['event_ids']) or not 3<=count<=20:
            raise ValueError('Published run status event count mismatch')
        if str(record.get('issue_number'))!=str(issue['number']):
            raise ValueError('Published run status issue number mismatch')
        if not isinstance(record.get('batch_id'),str) or not record['batch_id'].strip():
            raise ValueError('Published run status is missing its verified build batch')
        return record
    if record.get('outcome')=='no_publish':
        if not isinstance(count,int) or isinstance(count,bool) or not 0<=count<3:
            raise ValueError('Normal no-publish status must record fewer than three eligible stories')
        if expected_date in issues or record.get('last_issue_date')!=latest['date']:
            raise ValueError('Normal no-publish status conflicts with repository issue history')
        if not isinstance(record.get('reason'),str) or not record['reason'].strip():
            raise ValueError('Normal no-publish status is missing its reason')
        daily_status.validate_collection_evidence(record.get('collection'),expected_date,record.get('recorded_at'))
        return record
    raise ValueError('Daily run status does not report a recognized completed outcome')

def inspect(root,base,expected_date,expected_commit):
    record=validate_record(root,expected_date)
    is_published=record['outcome']=='published'
    status=check_live.inspect(base,expected_date=expected_date if is_published else None,
                              expected_batch=record.get('batch_id') if is_published else None,
                              expected_commit=expected_commit)
    if not is_published and status['latest_issue_date']!=record['last_issue_date']:
        raise ValueError('Live last published issue does not match the normal no-publish record')
    return {'result':'PASS','date':expected_date,'outcome':record['outcome'],
            'eligible_event_count':record['eligible_event_count'],
            'issue_date':status['latest_issue_date'],'commit_sha':status.get('commit_sha'),
            'batch_id':status.get('batch_id')}

def main(argv=None):
    parser=argparse.ArgumentParser()
    parser.add_argument('--date',required=True,help='fixed UTC+8 daily due date')
    parser.add_argument('--commit',required=True,help='current main revision expected in Pages')
    parser.add_argument('--base-url')
    parser.add_argument('--retries',type=int,default=6)
    parser.add_argument('--delay',type=int,default=10)
    args=parser.parse_args(argv)
    site=json.loads((ROOT/'config/site.json').read_text(encoding='utf-8'))
    base=args.base_url or site['site_url']
    for attempt in range(max(1,args.retries)):
        try:
            print(json.dumps(inspect(ROOT,base,args.date,args.commit),ensure_ascii=False,indent=2))
            return
        except Exception as exc:
            print(f'Check {attempt+1}: {type(exc).__name__}: {exc}',flush=True)
            if attempt+1>=max(1,args.retries):raise SystemExit(1)
            time.sleep(min(max(args.delay,0),30))

if __name__=='__main__':main()
