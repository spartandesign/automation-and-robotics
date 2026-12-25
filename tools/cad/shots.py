"""Draws the pictures and the PDF for a build guide from the same 3D model the animation uses."""
import sys,os,base64,json,http.server,threading,functools
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/..'); D=os.path.abspath(H+'/../../docs')
import buildguide as B
from playwright.sync_api import sync_playwright
import guides as GG
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=D)); threading.Thread(target=s.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{s.server_port}/'
sv=lambda n,d:open(f'{o}/{n}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
bg="const _t=HTMLCanvasElement.prototype.toDataURL;HTMLCanvasElement.prototype.toDataURL=function(a,b){const c=document.createElement('canvas');c.width=this.width;c.height=this.height;const x=c.getContext('2d');x.fillStyle='#f6f9fc';x.fillRect(0,0,c.width,c.height);x.drawImage(this,0,0);return _t.call(c,a,b)};"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for K in sys.argv[1:] or list(B.BY):
        g_=B.BY[K]; o=f'{D}/media/{g_["file"]}'; os.makedirs(o,exist_ok=True); [os.remove(f'{o}/{f}') for f in os.listdir(o) if f.endswith('.jpg')]
        def pg(w,h):
            g=b.new_page(viewport={'width':1000,'height':800}); g.on('pageerror',lambda e:print('ERR',e)); g.add_init_script(f'window.SHOT=[{w},{h}];'+bg); g.goto(U+g_['file']+'.html'); g.wait_for_function("document.querySelector('.bg').guide",timeout=90000); return g
        big=pg(900,620); ev=lambda *a:big.evaluate("a=>document.querySelector('.bg').guide.shot(...a)",list(a))
        for i,x in enumerate(g_['S']):
            z=x.get('zoom'); pv=x.get('pv') or [None]; sv(f'step-{i+1:02d}',ev(i,1,pv[0],z))
            if len(pv)>1: sv(f'step-{i+1:02d}b',ev(i,1,pv[1],z or 1.6))
            elif x['a'] and i: sv(f'done-{i+1:02d}',ev(i,2,x['v'][-1][1]))
        big.close(); th=pg(240,180)
        for n,_,_ in g_['PARTS']: sv(n,th.evaluate("a=>document.querySelector('.bg').guide.part(...a)",[GG.COMBO.get(n,[n]),dict(g48=1.25,sh3=1.33,s38=1.4).get(n,1),GG.VIEW.get(n)]))
        th.close(); open(o+'/_p.html','w').write(B.pdfhtml(g_)); g=b.new_page(); g.goto(U+f'media/{g_["file"]}/_p.html',wait_until='networkidle'); g.pdf(path=f'{o}/{g_["file"]}.pdf',prefer_css_page_size=True,print_background=True); g.close(); os.remove(o+'/_p.html'); print(K,flush=True)
    b.close()
