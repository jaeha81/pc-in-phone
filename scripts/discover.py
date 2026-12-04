"""Read-only local screen and command discovery."""
from __future__ import annotations
import http.client, json, select, shutil, socket
from html.parser import HTMLParser
from urllib.request import urlopen

class Title(HTMLParser):
    def __init__(self):
        super().__init__(); self.in_title=False; self.value=''
    def handle_starttag(self, tag, attrs): self.in_title=tag=='title'
    def handle_endtag(self, tag): self.in_title=False
    def handle_data(self, data):
        if self.in_title: self.value+=data

def title(port):
    try:
        with socket.create_connection(('127.0.0.1',port),timeout=.15): pass
        with urlopen(f'http://127.0.0.1:{port}',timeout=.5) as r: body=r.read(120000).decode('utf-8','replace')
        parser=Title(); parser.feed(body); return parser.value.strip()[:120] or '(제목 없음)'
    except (OSError,ValueError,http.client.HTTPException): return None

def listening_ports():
    found=[]
    for start in range(1,65536,512):
        sockets=[]
        for port in range(start,min(start+512,65536)):
            sock=socket.socket();sock.setblocking(False);sock.connect_ex(('127.0.0.1',port));sockets.append((port,sock))
        _,ready,_=select.select([], [sock for _,sock in sockets], [], .08)
        found.extend(port for port,sock in sockets if sock in ready and sock.getsockopt(socket.SOL_SOCKET,socket.SO_ERROR)==0)
        for _,sock in sockets:sock.close()
    return found

def main():
    screens=[]
    for port in listening_ports():
        name=title(port)
        if name is not None: screens.append({'port':port,'url':f'http://127.0.0.1:{port}','title':name})
    print(json.dumps({'screens':screens,'commands':{x:bool(shutil.which(x)) for x in ('claude','codex')}},ensure_ascii=False))
if __name__=='__main__': main()
