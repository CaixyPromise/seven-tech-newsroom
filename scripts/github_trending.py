#!/usr/bin/env python3
"""Read GitHub's public daily Trending HTML as an optional, isolated candidate."""
import argparse
import datetime as dt
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parents[1]
SOURCE_URL='https://github.com/trending?since=daily'

def utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def skipped(reason,checked_at=None):
    return {'schema_version':1,'status':'skipped','source_url':SOURCE_URL,
            'collected_at':checked_at or utc_now(),'reason':str(reason)[:240],
            'entries':[],'featured':[]}

class TrendingRows(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows=[];self.row=None;self.h2=0;self.p=0;self.metric=None

    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='article' and 'Box-row' in attrs.get('class','').split():
            self.row={'href':None,'title':[],'description':[],'text':[],
                      'stars':[],'forks':[],'language':None}
            self.rows.append(self.row);self.h2=0;self.p=0;self.metric=None
            return
        if self.row is None:return
        if tag=='h2':self.h2+=1
        elif tag=='p':self.p+=1
        elif tag=='a':
            href=attrs.get('href','')
            if self.h2 and self.row['href'] is None:self.row['href']=href
            if href.endswith('/stargazers'):self.metric='stars'
            elif href.endswith('/forks'):self.metric='forks'
        elif tag=='span' and attrs.get('itemprop')=='programmingLanguage':
            self.metric='language'

    def handle_endtag(self,tag):
        if self.row is None:return
        if tag=='h2':self.h2=max(0,self.h2-1)
        elif tag=='p':self.p=max(0,self.p-1)
        elif tag in {'a','span'}:self.metric=None
        elif tag=='article':self.row=None;self.metric=None

    def handle_data(self,data):
        if self.row is None:return
        self.row['text'].append(data)
        if self.h2:self.row['title'].append(data)
        if self.p:self.row['description'].append(data)
        if self.metric=='stars':self.row['stars'].append(data)
        elif self.metric=='forks':self.row['forks'].append(data)
        elif self.metric=='language':self.row['language']=data.strip()

def _number(value):
    found=re.search(r'\d[\d,]*',value)
    return int(found.group(0).replace(',','')) if found else None

def parse_html(html,checked_at=None):
    checked_at=checked_at or utc_now()
    try:
        stamp=dt.datetime.fromisoformat(checked_at.replace('Z','+00:00'))
        if stamp.tzinfo is None:return skipped('采集时间没有时区标记',checked_at)
        parser=TrendingRows();parser.feed(html);parser.close()
    except Exception as exc:
        return skipped(f'官方页面无法解析：{type(exc).__name__}',checked_at)
    if len(parser.rows)<5:return skipped(f'榜单结构异常：只识别到 {len(parser.rows)} 个项目行',checked_at)
    entries=[];seen=set()
    for rank,row in enumerate(parser.rows[:5],1):
        parsed=urllib.parse.urlparse(row['href'] or '')
        parts=[part for part in parsed.path.split('/') if part]
        if parsed.scheme or parsed.netloc or len(parts)!=2:
            return skipped(f'榜单结构异常：第 {rank} 行不是仓库链接',checked_at)
        repository='/'.join(parts)
        if repository in seen:return skipped('榜单结构异常：Top 5 中有重复仓库',checked_at)
        seen.add(repository)
        label_text=' '.join(' '.join(row['text']).split())
        match=re.search(r'\b([\d,]+\s+stars today)\b',label_text,re.IGNORECASE)
        total_stars=_number(''.join(row['stars']))
        forks=_number(''.join(row['forks']))
        daily_stars=_number(match.group(1)) if match else None
        if daily_stars is None or total_stars is None or forks is None:
            return skipped(f'榜单结构异常：第 {rank} 行缺少 stars today 或原榜项目统计',checked_at)
        entries.append({'rank':rank,'repository':repository,
            'url':'https://github.com/'+repository,
            'description':' '.join(' '.join(row['description']).split()),
            'language':row['language'],'stars_today':daily_stars,
            'stats_label':' '.join(match.group(1).split()),
            'total_stars':total_stars,'forks':forks})
    return {'schema_version':1,'status':'available','source_url':SOURCE_URL,
            'collected_at':checked_at,'stats_scope':'GitHub page label: stars today',
            'entries':entries,'featured':[]}

def collect(timeout=15,opener=None):
    opener=opener or urllib.request.urlopen
    checked_at=utc_now()
    request=urllib.request.Request(SOURCE_URL,headers={
        'User-Agent':'Seven-Tech-Newsroom/1.0 (public GitHub Trending HTML reader)',
        'Accept':'text/html'})
    try:
        with opener(request,timeout=timeout) as response:
            if response.status!=200:return skipped(f'GitHub 返回 HTTP {response.status}',checked_at)
            body=response.read(2_000_000)
        return parse_html(body.decode('utf-8','replace'),checked_at)
    except (urllib.error.URLError,TimeoutError,ConnectionError,OSError) as exc:
        return skipped(f'GitHub 暂不可用：{type(exc).__name__}',checked_at)
    except Exception as exc:
        return skipped(f'GitHub 页面读取失败：{type(exc).__name__}',checked_at)

def save_candidate(result,path,root=ROOT):
    if result.get('status')!='available':return None
    root=Path(root).resolve();path=Path(path)
    if not path.is_absolute():path=root/path
    path=path.resolve()
    try:path.relative_to(root)
    except ValueError as exc:raise ValueError('Trending candidate must stay inside the repository') from exc
    if path.exists():raise RuntimeError('Trending candidate path already exists; preserve it and choose a new run path')
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile('w',dir=path.parent,delete=False,encoding='utf-8') as stream:
        json.dump(result,stream,ensure_ascii=False,indent=2);stream.write('\n');temporary=Path(stream.name)
    try:
        os.link(temporary,path)
    except FileExistsError as exc:
        raise RuntimeError('Trending candidate path already exists; preserving the existing file') from exc
    finally:
        temporary.unlink(missing_ok=True)
    return path

def default_path(root=ROOT):
    local_date=dt.datetime.now(ZoneInfo('Asia/Singapore')).date().isoformat()
    token=dt.datetime.now(dt.timezone.utc).strftime('%H%M%S.%f')+f'-{os.getpid()}'
    return Path(root)/'work'/'daily'/local_date/f'github-trending-{token}.json'

def main(argv=None):
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',help='optional ignored staging path for a successful Top 5 read')
    args=parser.parse_args(argv)
    result=collect()
    path=None
    if result['status']=='available':
        try:path=save_candidate(result,args.output or default_path())
        except (OSError,RuntimeError,ValueError) as exc:
            result=skipped(f'本次榜单候选未写入：{type(exc).__name__}',result['collected_at'])
    print(json.dumps({**result,'candidate_path':str(path) if path else None},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
