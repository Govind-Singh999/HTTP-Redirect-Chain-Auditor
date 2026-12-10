"""Audit recorded HTTP redirect chains for repeated destinations, broken transitions and excessive hops without fetching URLs."""
import argparse, json, math, re
from pathlib import Path

def require(ok):
    if not ok: raise ValueError('Invalid input schema or value')

def integer(x, low=0, high=10**12):
    require(type(x) is int and low <= x <= high)
    return x

def label(x):
    require(isinstance(x,str) and 0 < len(x) <= 200 and x.strip()==x and all(c.isprintable() for c in x))
    return x

def rows(x, maximum=10000):
    require(isinstance(x,list) and len(x)<=maximum)
    return x

def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()))
    return x

from urllib.parse import urlsplit

def url(x):
    label(x); require(not any(c.isspace() or c=='\\' for c in x)); u=urlsplit(x)
    require(u.scheme=='https' and u.hostname and not u.username and not u.password and not u.fragment); port=u.port
    return x

def analyze(p):
    fields(p,'max_hops chain'); limit=integer(p['max_hops'],0,100);chain=rows(p['chain'],101);require(chain)
    seen=set();findings=[]; redirects=0
    for i,r in enumerate(chain):
        fields(r,'url status next'); current=url(r['url']);status=integer(r['status'],100,599)
        if current in seen:findings.append({'index':i,'reason':'repeated_url'})
        seen.add(current)
        if status in (301,302,303,307,308):
            redirects+=1;dest=url(r['next'])
            if i+1==len(chain) or not isinstance(chain[i+1],dict) or chain[i+1].get('url')!=dest:findings.append({'index':i,'reason':'broken_transition'})
        else:
            require(r['next'] is None)
            if i+1<len(chain):findings.append({'index':i,'reason':'unexpected_continuation'})
    return {'redirects':redirects,'over_limit':redirects>limit,'findings':findings}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file())
        with args.input.open('rb') as f: data=f.read(4_000_001)
        require(len(data)<=4_000_000)
        result=analyze(json.loads(data))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')
if __name__=='__main__': main()
