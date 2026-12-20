#!/usr/bin/env python3
"""Collect public metadata with bounded retries and optional staging output."""
import argparse
import concurrent.futures
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

from usage_freshness import validate_usage_freshness

ROOT = Path(__file__).resolve().parents[1]
REPOS = ['huggingface/transformers','ggml-org/llama.cpp','ollama/ollama',
         'vllm-project/vllm','langchain-ai/langchain','open-webui/open-webui']
ENDPOINTS = {f'github:{r}': f'https://api.github.com/repos/{r}' for r in REPOS}
ENDPOINTS.update({
 'hf:text-generation': 'https://huggingface.co/api/models?pipeline_tag=text-generation&sort=downloads&direction=-1&limit=6',
 'hf:feature-extraction': 'https://huggingface.co/api/models?pipeline_tag=feature-extraction&sort=downloads&direction=-1&limit=6',
 'openrouter:models': 'https://openrouter.ai/api/v1/models',
})
RETRYABLE_HTTP = {408, 425, 429, 500, 502, 503, 504}
_UNSET=object()


def fetch(pair, attempts=3, timeout=25):
    key, url = pair
    last_meta = None
    for attempt in range(1, max(1, attempts) + 1):
        at = dt.datetime.now(dt.timezone.utc).isoformat()
        try:
            req = urllib.request.Request(url, headers={'User-Agent':'Seven-Tech-Newsroom/1.0','Accept':'application/json'})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read(12_000_000)
                status = resp.status
            return key, {'source_url':url,'observed_at':at,'http_status':status,
                         'response_sha256':hashlib.sha256(body).hexdigest()}, json.loads(body)
        except urllib.error.HTTPError as exc:
            last_meta = {'source_url':url,'observed_at':at,'http_status':exc.code,'error_type':type(exc).__name__}
            retry = exc.code in RETRYABLE_HTTP
            exc.close()
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError, json.JSONDecodeError) as exc:
            last_meta = {'source_url':url,'observed_at':at,'error_type':type(exc).__name__}
            retry = True
        except Exception as exc:
            return key, {'source_url':url,'observed_at':at,'error_type':type(exc).__name__}, None
        if not retry or attempt >= max(1, attempts):
            return key, last_meta, None
        time.sleep(min(2 ** (attempt - 1), 4))
    return key, last_meta, None


def validate_snapshot(snapshot):
    if not isinstance(snapshot, dict) or snapshot.get('schema_version') != 1:
        raise ValueError('Invalid collector snapshot schema')
    sources = snapshot.get('sources')
    if not isinstance(sources, list):
        raise ValueError('Collector snapshot is missing source provenance')
    source_ids = [row.get('id') for row in sources if isinstance(row, dict)]
    if len(source_ids) != len(ENDPOINTS) or set(source_ids) != set(ENDPOINTS):
        raise ValueError('Collector snapshot source groups are incomplete or duplicated')
    if any(row.get('http_status') != 200 for row in sources):
        raise ValueError('Collector snapshot contains a failed source group')
    if len(snapshot.get('github', [])) != len(REPOS):
        raise ValueError('Collector snapshot GitHub group is incomplete')
    if set(snapshot.get('huggingface', {})) != {'text-generation', 'feature-extraction'}:
        raise ValueError('Collector snapshot Hugging Face groups are incomplete')
    if not snapshot.get('prices'):
        raise ValueError('Collector snapshot has no model prices')
    dt.datetime.fromisoformat(snapshot['collected_at'].replace('Z', '+00:00'))
    return snapshot


def atomic_json(path, data, expected_bytes=_UNSET):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False, encoding='utf-8') as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
        temporary = Path(stream.name)
    if expected_bytes is not _UNSET:
        current=path.read_bytes() if path.exists() else None
        if current!=expected_bytes:
            temporary.unlink(missing_ok=True)
            raise RuntimeError(f'Protected file changed during collection; refusing to overwrite {path.name}')
    os.replace(temporary, path)


def archive_snapshot(path, history_dir):
    path = Path(path)
    if not path.exists():
        return None
    old = json.loads(path.read_text(encoding='utf-8'))
    stamp = old['collected_at'].replace(':', '').replace('+', '_')
    history_dir = Path(history_dir)
    destination = history_dir / f'{stamp}.json'
    encoded = json.dumps(old, ensure_ascii=False, indent=2) + '\n'
    if destination.exists():
        if destination.read_text(encoding='utf-8') == encoded:
            return destination
        suffix = hashlib.sha256(encoded.encode()).hexdigest()[:8]
        base = history_dir / f'{stamp}-{suffix}'
        destination=Path(f'{base}.json')
        counter=2
        while destination.exists():
            if destination.read_text(encoding='utf-8')==encoded:return destination
            destination=Path(f'{base}-{counter}.json');counter+=1
    atomic_json(destination, old)
    return destination


def save_snapshot(snapshot, path, root=ROOT, preserve_previous=True, expected_current_bytes=_UNSET):
    path = Path(path)
    if not path.is_absolute():
        path = Path(root) / path
    root = Path(root).resolve()
    path = path.resolve()
    try:
        path.relative_to(root)
    except ValueError as exc:
        raise ValueError('Snapshot output must stay inside the repository') from exc
    validate_snapshot(snapshot)
    if expected_current_bytes is not _UNSET:
        current=path.read_bytes() if path.exists() else None
        if current!=expected_current_bytes:
            raise RuntimeError(f'Protected file changed during collection; refusing to overwrite {path.name}')
    if preserve_previous and path == (root / 'data/snapshot.json').resolve():
        archive_snapshot(path, root / 'data/observations')
    if expected_current_bytes is _UNSET:
        atomic_json(path,snapshot)
    else:
        atomic_json(path,snapshot,expected_bytes=expected_current_bytes)
    return path


def collect(output_path=None, root=ROOT, fetcher=None):
    root = Path(root).resolve()
    fetcher = fetcher or fetch
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(fetcher, ENDPOINTS.items()))
    snapshot = {'schema_version':1,'collected_at':dt.datetime.now(dt.timezone.utc).isoformat(),
      'github':[], 'huggingface':{}, 'prices':[], 'sources':[],
      'history_available':False, 'scope':'First public metadata observation; not historical daily snapshots.'}
    for key, meta, data in results:
        snapshot['sources'].append({'id':key,**meta})
        if data is None: continue
        if key.startswith('github:'):
            snapshot['github'].append({'id':data['full_name'],'name':data['name'],
                'url':data['html_url'],'stars':data['stargazers_count'],'forks':data['forks_count'],
                'description':data.get('description'),'observed_at':meta['observed_at'],
                'source_url':meta['source_url'],'daily_delta':None})
        elif key.startswith('hf:'):
            snapshot['huggingface'][key.split(':',1)[1]]=[{
                'id':row['id'],'downloads_30d':row.get('downloads'),'likes':row.get('likes'),
                'task':row.get('pipeline_tag'),'url':'https://huggingface.co/'+row['id'],
                'observed_at':meta['observed_at']} for row in data]
        else:
            models=data.get('data',[])
            wanted=['moonshotai/kimi-k3.1-pro','minimax/minimax-m3.1-flash',
                    'deepseek/deepseek-v4.1-flash-1017','anthropic/claude-sonnet-5.5',
                    'anthropic/claude-haiku-5.5','openai/gpt-6-luna',
                    'google/gemini-4-argon','qwen/qwen3.8-max']
            for mid in wanted:
                row=next((m for m in models if m['id']==mid),None)
                if row is None: continue
                p=row.get('pricing',{})
                if p.get('prompt') is None or p.get('completion') is None: continue
                ip,op=float(p['prompt'])*1e6,float(p['completion'])*1e6
                snapshot['prices'].append({'id':row['id'],'canonical_slug':row.get('canonical_slug'),
                    'name':row['name'],'input_per_million':ip,'output_per_million':op,
                    'context_tokens':row.get('context_length'),'currency':'USD',
                    'fixed_text_cost':round(ip*.01+op*.002,8),
                    'url':'https://openrouter.ai/'+row['id'],'observed_at':meta['observed_at'],
                    'source_url':meta['source_url'],'scope':'OpenRouter listed route base token price'})
            snapshot['price_catalog_model_count']=len(models)
    snapshot['github'].sort(key=lambda r:r['stars'],reverse=True)
    failed=[key for key,meta,data in results if data is None or meta.get('http_status') != 200]
    if failed or len(snapshot['github'])!=len(REPOS) or len(snapshot['huggingface'])!=2 or not snapshot['prices']:
        raise SystemExit('Collection incomplete; previous snapshot retained. Failed groups: '+', '.join(failed))
    validate_snapshot(snapshot)
    target=Path(root)/'data/snapshot.json'
    if output_path is None:
        run_date=dt.datetime.now(ZoneInfo('Asia/Singapore')).date().isoformat()
        run_token=dt.datetime.now(dt.timezone.utc).strftime('%H%M%S.%f')+f'-{os.getpid()}'
        output=Path('work')/'daily'/run_date/f'metrics-candidate-{run_token}.json'
    else:
        output=Path(output_path)
    if not output.is_absolute():
        output=Path(root)/output
    preserve_previous=output.resolve()==target.resolve()
    if not preserve_previous and output.exists():
        raise RuntimeError('Candidate output already exists; preserve it and choose a new run path')
    save_snapshot(snapshot,output,root=root,preserve_previous=preserve_previous,
                  expected_current_bytes=None if not preserve_previous else _UNSET)
    return snapshot


def main(argv=None, root=ROOT):
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',help='write to an in-repository staging file instead of data/snapshot.json')
    args=parser.parse_args(argv)
    output_path=args.output
    if output_path is None:
        run_date=dt.datetime.now(ZoneInfo('Asia/Singapore')).date().isoformat()
        run_token=dt.datetime.now(dt.timezone.utc).strftime('%H%M%S.%f')+f'-{os.getpid()}'
        output_path=Path('work')/'daily'/run_date/f'metrics-candidate-{run_token}.json'
    snapshot=collect(output_path=output_path,root=root)
    usage=json.loads((Path(root)/'data/usage.json').read_text(encoding='utf-8'))
    try:
        validate_usage_freshness(usage)
        usage_status={'status':'fresh_manual_snapshot','source_as_of':usage['source_as_of']}
    except ValueError as exc:
        usage_status={'status':'stale_manual_snapshot','source_as_of':usage.get('source_as_of'),'detail':str(exc)}
    print(json.dumps({'github':len(snapshot['github']),'hf_groups':list(snapshot['huggingface']),
        'prices':len(snapshot['prices']),'model_ids':[p['id'] for p in snapshot['prices']],
        'openrouter_usage':usage_status,
        'snapshot_candidate':str(output_path),
        'sources':[{'id':x['id'],'status':x.get('http_status',x.get('error_type'))} for x in snapshot['sources']]},ensure_ascii=False,indent=2))


if __name__=='__main__': main()
