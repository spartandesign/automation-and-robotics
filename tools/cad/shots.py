"""Draws the pictures and the PDF for a build guide from the same 3D model the animation uses."""
import sys,os,base64,json,http.server,threading,functools
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/..'); D=os.path.abspath(H+'/../../docs')
import buildguide as B
from playwright.sync_api import sync_playwright
o=f'{D}/media/{B.G["file"]}'; os.makedirs(o,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=D)); threading.Thread(target=s.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{s.server_port}/'
sv=lambda n,d:open(f'{o}/{n}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
bg="const _t=HTMLCanvasElement.prototype.toDataURL;HTMLCanvasElement.prototype.toDataURL=function(a,b){const c=document.createElement('canvas');c.width=this.width;c.height=this.height;const x=c.getContext('2d');x.fillStyle='#f6f9fc';x.fillRect(0,0,c.width,c.height);x.drawImage(this,0,0);return _t.call(c,a,b)};"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    def pg(w,h):
        g=b.new_page(viewport={'width':1000,'height':800}); g.on('pageerror',lambda e:print('ERR',e)); g.add_init_script(f'window.SHOT=[{w},{h}];'+bg); g.goto(U+B.G['file']+'.html'); g.wait_for_function("document.querySelector('.bg').guide"); return g
    big=pg(900,620)
    for i,x in enumerate(B.S):
        sv(f'step-{i+1:02d}',big.evaluate(f"document.querySelector('.bg').guide.shot({i},1,{json.dumps((x.get('pv') or [None])[0])})"))
        if x.get('pv'): sv(f'step-{i+1:02d}b',big.evaluate(f"document.querySelector('.bg').guide.shot({i},1,{json.dumps(x['pv'][1])},1.6)"))
    
    for i,x in enumerate(B.S):
        if x['a'] and i and not x.get('pv'): sv(f'done-{i+1:02d}',big.evaluate(f"document.querySelector('.bg').guide.shot({i},2)"))
    th=pg(240,180)
    for n,_,_ in B.PARTS: sv(n,th.evaluate(f"document.querySelector('.bg').guide.part('{n}',{dict(g48=1.25,sh3=1.33,s38=1.4).get(n,1)})"))
    open(o+'/_p.html','w').write(B.pdfhtml()); g=b.new_page(); g.goto(U+f'media/{B.G["file"]}/_p.html',wait_until='networkidle'); g.pdf(path=f'{o}/{B.G["file"]}.pdf',prefer_css_page_size=True,print_background=True); os.remove(o+'/_p.html'); b.close()
