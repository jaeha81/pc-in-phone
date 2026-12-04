"""Local-only bridge for the phone PWA. Uses Python standard library only."""
from __future__ import annotations
import argparse,json,mimetypes,secrets,subprocess,threading,time,uuid
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]; TEMPLATE=ROOT/'template'; SERVER=ROOT/'server'; TOKEN_FILE=SERVER/'.token'; CONFIG_FILE=SERVER/'bridge.config.json'; EXAMPLE_CONFIG=SERVER/'bridge.config.example.json'; jobs={}; lock=threading.Lock()
def read_json(path, fallback):
    try:return json.loads(path.read_text(encoding='utf-8'))
    except (OSError,json.JSONDecodeError):return fallback
def config():return read_json(CONFIG_FILE,read_json(EXAMPLE_CONFIG,{"allowed_dirs":[],"timeout_sec":900,"max_jobs":2}))
def get_token():
    if TOKEN_FILE.exists():return TOKEN_FILE.read_text(encoding='utf-8').strip()
    value=secrets.token_urlsafe(32);TOKEN_FILE.write_text(value+'\n',encoding='utf-8')
    try:TOKEN_FILE.chmod(0o600)
    except OSError:pass
    return value
TOKEN=get_token()
def allowed_cwd(value, cfg):
    if not value:return None
    try:target=Path(value).resolve()
    except OSError:return None
    for item in cfg.get('allowed_dirs',[]):
        try:
            base=Path(item).resolve();target.relative_to(base);return str(target)
        except (OSError,ValueError):pass
    return None
def run_job(job_id, command, cwd, timeout):
    try:
        proc=subprocess.Popen(command,cwd=cwd,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace',shell=False)
        try:output,_=proc.communicate(timeout=timeout);status='done' if proc.returncode==0 else 'error'
        except subprocess.TimeoutExpired:proc.kill();output,_=proc.communicate();status='error';output+='\n시간 제한을 넘었습니다.'
        session_id=None
        for line in output.splitlines():
            try:
                value=json.loads(line)
                session_id=value.get('session_id') or value.get('thread_id') or session_id
                if isinstance(value.get('thread'),dict):session_id=value['thread'].get('id') or session_id
            except json.JSONDecodeError:pass
        with lock:jobs[job_id].update(status=status,output=output[-200000:],session_id=session_id)
    except OSError as exc:
        with lock:jobs[job_id].update(status='error',output=str(exc))
class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt,*args):pass
    def send_json(self,status,data):
        raw=json.dumps(data,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
    def authed(self):return secrets.compare_digest(self.headers.get('Authorization',''),f'Bearer {TOKEN}')
    def do_GET(self):
        path=self.path.split('?',1)[0]
        if path=='/api/health':return self.send_json(200,{"ok":True})
        if path=='/api/apps':return self.api_apps()
        if path.startswith('/api/jobs/'):return self.api_job(path.rsplit('/',1)[-1])
        if path.startswith('/api/'):return self.send_json(404,{"error":"없음"})
        self.static(path)
    def api_apps(self):
        if not self.authed():return self.send_json(401,{"error":"비밀 코드 필요"})
        return self.send_json(200,read_json(TEMPLATE/'apps.json',read_json(TEMPLATE/'apps.example.json',[])))
    def api_job(self,job_id):
        if not self.authed():return self.send_json(401,{"error":"비밀 코드 필요"})
        with lock:data=jobs.get(job_id)
        return self.send_json(200,data) if data else self.send_json(404,{"error":"작업 없음"})
    def do_POST(self):
        if self.path.split('?',1)[0]!='/api/ask':return self.send_json(404,{"error":"없음"})
        if not self.authed():return self.send_json(401,{"error":"비밀 코드 필요"})
        try:data=json.loads(self.rfile.read(int(self.headers.get('Content-Length','0'))));agent=data['agent'];text=data['text'].strip()
        except (ValueError,KeyError,AttributeError):return self.send_json(400,{"error":"요청 형식 오류"})
        if agent not in ('claude','codex') or not text or len(text)>20000:return self.send_json(400,{"error":"요청 내용 오류"})
        cfg=config();cwd=allowed_cwd(data.get('cwd'),cfg)
        if data.get('cwd') and not cwd:return self.send_json(400,{"error":"허용하지 않은 작업 폴더"})
        cwd=cwd or str(ROOT)
        with lock:
            if sum(x['status']=='running' for x in jobs.values())>=int(cfg.get('max_jobs',2)):return self.send_json(429,{"error":"동시 작업 한도"})
            job_id=uuid.uuid4().hex;jobs[job_id]={"status":"running","output":"","session_id":None}
        session=data.get('session_id');command=(['claude','-p',text,'--output-format','json']+(['--resume',session] if session else [])) if agent=='claude' else (['codex','exec','resume',session,text] if session else ['codex','exec','--json',text])
        threading.Thread(target=run_job,args=(job_id,command,cwd,int(cfg.get('timeout_sec',900))),daemon=True).start();self.send_json(202,{"id":job_id})
    def static(self,path):
        rel='index.html' if path=='/' else path.lstrip('/')
        target=(TEMPLATE/rel).resolve()
        try:target.relative_to(TEMPLATE.resolve())
        except ValueError:return self.send_error(404)
        if not target.is_file():return self.send_error(404)
        raw=target.read_bytes();self.send_response(200);self.send_header('Content-Type',mimetypes.guess_type(str(target))[0] or 'application/octet-stream');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
def main():
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8787);args=p.parse_args();server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler);print(f'Token: {TOKEN}',flush=True);print(f'http://127.0.0.1:{args.port}',flush=True);server.serve_forever()
if __name__=='__main__':main()
