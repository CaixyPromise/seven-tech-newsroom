#!/usr/bin/env python3
"""Record one daily editorial outcome for the independent freshness check."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import tempfile

ROOT=Path(__file__).resolve().parents[1]

def atomic_json(path,data):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile('w',dir=path.parent,delete=False,encoding='utf-8') as stream:
        json.dump(data,stream,ensure_ascii=False,indent=2);stream.write('\n');temporary=Path(stream.name)
    os.replace(temporary,path)

def load_edition(root=ROOT):
    return json.loads((Path(root)/'content/edition.json').read_text(encoding='utf-8'))

def write_record(root,date,outcome,eligible_event_count,reason=None,issue_number=None,batch_id=None,now=None):
    root=Path(root);date=dt.date.fromisoformat(date).isoformat()
    if not isinstance(eligible_event_count,int) or isinstance(eligible_event_count,bool) or not 0<=eligible_event_count<=20:
        raise ValueError('eligible_event_count must be between 0 and 20')
    edition=load_edition(root)
    issues={row['date']:row for row in edition['issues']}
    latest=max(edition['issues'],key=lambda row:row['date'])
    recorded_at=now or dt.datetime.now(dt.timezone.utc).isoformat()
    dt.datetime.fromisoformat(recorded_at.replace('Z','+00:00'))
    if outcome=='published':
        issue=issues.get(date)
        if issue is None or latest['date']!=date:
            raise ValueError('A published status requires the latest issue to match the run date')
        if not 3<=eligible_event_count<=20 or eligible_event_count!=len(issue['event_ids']):
            raise ValueError('Published status count must match the issue and be 3–20')
        if issue_number is not None and str(issue_number)!=str(issue['number']):
            raise ValueError('Published status issue number mismatch')
        if not isinstance(batch_id,str) or not batch_id.strip():
            raise ValueError('Published status needs the verified build batch ID')
        record={'schema_version':1,'date':date,'outcome':'published',
            'eligible_event_count':eligible_event_count,'issue_date':date,
            'issue_number':str(issue['number']),'latest_issue_date':date,
            'coverage':issue.get('coverage'),'batch_id':batch_id,'recorded_at':recorded_at}
    elif outcome=='no_publish':
        if eligible_event_count>=3:
            raise ValueError('Normal no-publish is valid only below the three-story minimum')
        if date in issues:
            raise ValueError('Cannot record no-publish when an issue already exists for this date')
        if not isinstance(reason,str) or not reason.strip() or len(reason.strip())>300:
            raise ValueError('No-publish status needs a short reason')
        record={'schema_version':1,'date':date,'outcome':'no_publish',
            'eligible_event_count':eligible_event_count,'issue_date':None,
            'last_issue_date':latest['date'],'reason':reason.strip(),'recorded_at':recorded_at}
    else:
        raise ValueError('Unsupported daily outcome')
    path=root/'data'/'daily-status'/f'{date}.json'
    if path.exists():
        old=json.loads(path.read_text(encoding='utf-8'))
        old_core={k:v for k,v in old.items() if k not in {'recorded_at','history'}}
        new_core={k:v for k,v in record.items() if k!='recorded_at'}
        if old_core==new_core:
            return old
        if old.get('outcome')=='published' and outcome!='published':
            raise ValueError('A published daily result cannot be changed to no-publish')
        history=list(old.get('history',[]));history.append({k:v for k,v in old.items() if k!='history'})
        record['history']=history
    atomic_json(path,record)
    return record

def main(argv=None):
    parser=argparse.ArgumentParser()
    parser.add_argument('--date',required=True)
    parser.add_argument('--outcome',choices=['published','no_publish'],required=True)
    parser.add_argument('--eligible-event-count',type=int,required=True)
    parser.add_argument('--reason')
    parser.add_argument('--issue-number')
    parser.add_argument('--batch-id')
    args=parser.parse_args(argv)
    record=write_record(ROOT,args.date,args.outcome,args.eligible_event_count,args.reason,args.issue_number,args.batch_id)
    print(json.dumps(record,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
