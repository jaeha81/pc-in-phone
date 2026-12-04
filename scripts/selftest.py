from __future__ import annotations
import json,subprocess,sys,urllib.error,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];PORT=18787

def request(path,token=None,method='GET',body=None):
    headers={'Authorization':'Bearer '+token} if token else {}
    req=urllib.request.Request(f'http://127.0.0.1:{PORT}'+path,data=body,headers=headers,method=method)
    try:
        with urllib.request.urlopen(req,timeout=3) as r: return r.status,r.headers,r.read()
    except urllib.error.HTTPError as e: return e.code,e.headers,e.read()

def check(ok,message):
    print(('PASS ' if ok else 'FAIL ')+message)
    if not ok: raise AssertionError(message)

def main():
    proc=subprocess.Popen([sys.executable,str(ROOT/'server'/'bridge.py'),'--port',str(PORT)],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8')
    try:
        line=proc.stdout.readline(); token=line.split(': ',1)[1].strip(); proc.stdout.readline()
        status,headers,raw=request('/api/health'); check(status==200 and json.loads(raw)['ok'],'health')
        status,_,_=request('/api/apps'); check(status==401,'apps token required')
        status,headers,raw=request('/api/apps',token); check(status==200 and isinstance(json.loads(raw),list),'apps response')
        check(headers.get('Cache-Control')=='no-store','api no-store')
        status,_,_=request('/api/ask',token,'POST',b'{"agent":"bad","text":"x"}'); check(status==400,'invalid agent')
        status,_,_=request('/api/ask',token,'POST',b'{"agent":"codex","text":"x","cwd":"/not-allowed"}'); check(status==400,'cwd allowlist')
        status,_,raw=request('/sw.js'); check(status==200 and b"pathname.startsWith('/api/')" in raw,'service worker skips api')
        status,_,raw=request('/icons/icon-192.png'); check(status==200 and raw.startswith(b'\x89PNG'),'png icon')
        print('ALL PASS')
    finally:
        proc.terminate(); proc.wait(timeout=3)
if __name__=='__main__': main()
