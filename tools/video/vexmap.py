"""Matches each program in scripts.py to a picture of the same program, built in the real VEXcode EXP (pictures in vex/)."""
import json,os,base64,io
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/vex/'; MAP=json.load(open(H+'map.json'))
def code(bk):
    g=lambda x:next(x[k] for k in 'vnh' if k in x) if isinstance(x,dict) else x; q=[g(x) for x in bk['p']]; i=str(bk.get('i',0)); a=q[0]
    if a=='when started': c='S'
    elif a=='when': c='B'
    elif a=='spin': c=('q:' if len(q)>3 else 'p:')+q[1][0]+':'+q[2][0]
    elif a=='stop': c='x:'+q[1][0]
    elif a=='wait': c='w:'+q[1]
    elif a=='forever': c='r'
    elif a=='repeat': c='n:'+q[1]
    elif a=='if': c='i:'+('' if not q[1].strip() else 'o' if 'found' in q[1] else next(k[0] for k in('red','green','blue') if k in q[1]))
    elif a=='else': c='e'
    elif a=='set': c='l:'+q[-1]
    elif a=='print': c='t:'+q[1]
    elif a=='clear screen': c='c'
    elif a.startswith('set cursor'): c='u'
    else: c='m:'+a
    return i+c
def prep(spec):
    use={'frame0','frame1','rail3','railM','railO','pop','m_dir','m_col','m_ctx'}|{f[:-4] for f in os.listdir(H) if f[:2] in('d_','b_','n_')}; prev=[code(b) for b in spec.get('start') or []]; P={}
    def key(L):
        k=';'.join(L); m=MAP['P'].get(k)
        if L and not m: raise SystemExit('no picture for '+k)
        if L:
            j=0; r=[]
            for x in L:
                if x[1:]=='e': r.append(None)
                else: r.append(m['b'][j]); j+=1
            P[k]=dict(n=m['n'],w=m['w'],h=m['h'],b=r); use.add(m['n'])
        return k
    spec['key']=key(prev)
    for o in spec['ops']:
        if o['op']!='prog': continue
        L=[code(b) for b in o['p']]; o['key']=key(L); o['pkey']=';'.join(prev)
        if not o.get('from') and not o.get('trash') and o['at']>=0:
            a=o['at']; c=L[a][1]
            if len(L)>len(prev): o['menu']='ctx'
            elif L[a][0]==prev[a][0] and c==prev[a][1] and c in'pq': o['menu']='dir'
            elif c==prev[a][1]=='i': o['menu']='col'
        prev=L
    spec['P']=P; spec['S']=MAP['S']; spec['img']={n:'data:image/webp;base64,'+base64.b64encode(webp(n)).decode() for n in use}
def webp(n):
    b=io.BytesIO(); Image.open(H+n+'.png').save(b,'WEBP',lossless=True); return b.getvalue()
