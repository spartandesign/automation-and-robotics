import math
N,B,O,G,P,K,GY='#1F3864','#2E75B6','#C55A11','#3F6B2A','#6B3FA0','#1c2430','#5b6470'
def svg(w,h,b,alt): return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{alt}">{b}</svg>'
def T(x,y,t,s=15,c=K,a='middle',b=0): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" text-anchor="{a}"'+(' font-weight="700"' if b else '')+f'>{t}</text>'
def L(x1,y1,x2,y2,c=K,w=2.5,ar=0,d=''): 
    s=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" {f"stroke-dasharray={chr(34)}{d}{chr(34)}" if d else ""}/>'
    if ar:
        a=math.atan2(y2-y1,x2-x1); q=lambda k:(x2-11*math.cos(a+k),y2-11*math.sin(a+k)); p1,p2=q(.45),q(-.45)
        s+=f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>'
    return s
def R(x,y,w,h,f='#fff',s=K,r=6,sw=2): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def Cc(x,y,r,f='#fff',s=K,w=2): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
M=3.4
def gear(cx,cy,n,c,off=0,rpm=0,label=''):
    r=M*n/2; ro,ri=r+M*.9,r-M*1.1; p=[]
    for k in range(n):
        a=2*math.pi*k/n+math.radians(off); w=2*math.pi/n
        for da,rr in((-.27,ri),(-.15,ro),(.15,ro),(.27,ri)): p.append(f'{rr*math.cos(a+da*w):.1f},{rr*math.sin(a+da*w):.1f}')
    return f'<g transform="translate({cx:.1f},{cy})"><g class="spin" data-rpm="{rpm}"><polygon points="{" ".join(p)}" fill="{c}" stroke="#fff" stroke-width="1"/><circle r="{r*.62:.1f}" fill="#fff" opacity=".25"/><rect x="-6" y="-6" width="12" height="12" fill="#fff"/><line x1="0" y1="{-r*.3:.1f}" x2="0" y2="{-r*.85:.1f}" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g></g>'+T(cx,cy+r+28,label,15,K,b=1)
def train(teeth,cols,labels,rpm=6,alt='',extra=''):
    m=M*sum(teeth)+60; pad=max(0,(520-m)/2); cy=M*max(teeth)/2+14; x=pad+M*teeth[0]/2+30; out='';off=0;w=rpm
    for i,n in enumerate(teeth):
        if i: x+=M*(teeth[i-1]+n)/2; w=-w*teeth[i-1]/n; off=0 if off else 180/n
        out+=gear(x,cy,n,cols[i],off,round(w,3),labels[i])
    W=x+M*teeth[-1]/2+30+pad
    return svg(round(W),round(cy+M*max(teeth)/2+44),out+extra,alt)
def flow(nodes,alt,w=330):
    "nodes: (kind,text) vertical; kinds o,r,d; d may have a third item: the No text"
    y=12;o='';cx=150
    W=w if not any(len(n)>2 for n in nodes) else 480
    for i,n in enumerate(nodes):
        k,t=n[0],n[1];ls=t.split('|')
        if k=='d':
            h=92; o+=f'<polygon points="{cx},{y} {cx+128},{y+h/2} {cx},{y+h} {cx-128},{y+h/2}" fill="#FBEFD6" stroke="{O}" stroke-width="2.5"/>'
        else:
            h=46 if len(ls)==1 else 60; o+=R(cx-115,y,230,h,'#E2EFDA' if k=='o' else '#EAF3FB',G if k=='o' else B,h/2 if k=='o' else 5,2.5)
        for j,l in enumerate(ls): o+=T(cx,y+h/2+5+(j-(len(ls)-1)/2)*18,l,15)
        if len(n)>2: o+=L(cx+128,y+h/2,cx+182,y+h/2,K,2.5,1)+T(cx+152,y+h/2-9,'No',14,O,b=1)+R(cx+184,y+h/2-26,138,52,'#fff',GY)+''.join(T(cx+253,y+h/2+5+(j-(len(n[2].split('|'))-1)/2)*17,l,14) for j,l in enumerate(n[2].split('|')))
        if i<len(nodes)-1:
            o+=L(cx,y+h,cx,y+h+30,K,2.5,1)
            if k=='d': o+=T(cx+20,y+h+20,'Yes',14,G,b=1)
        y+=h+30
    return svg(W,y-16,o,alt)
def system():
    o=''
    for i,(a,b,c,f) in enumerate([('INPUT','A signal goes in|button, sensor, program start',B,'#EAF3FB'),('PROCESS','The Brain runs|your program',O,'#FBEFD6'),('OUTPUT','Something happens|motor, light, screen',G,'#E2EFDA')]):
        x=8+i*240; o+=R(x,20,200,110,f,c,8,3)+T(x+100,50,a,18,c,b=1)+''.join(T(x+100,80+20*j,l,13.5) for j,l in enumerate(b.split('|')))
        if i<2: o+=L(x+203,75,x+238,75,K,3,1)
    return svg(698,150,o,'Input goes to process, which goes to output')
def brain():
    o=R(170,30,300,170,'#e9edf3',N,14,3)+R(245,65,150,90,N,N,6)+T(320,105,'EXP Brain',17,'#fff',b=1)+T(320,128,'screen',13,'#D6DEEC')
    for i in range(10): 
        y=42+(i%5)*30; x=178 if i<5 else 436; o+=R(x,y,26,20,B if i==0 else '#fff',N,3,2)+T(x+13,y+15,i+1,12,'#fff' if i==0 else K)
    for i,l in enumerate('ABCDEFGH'): o+=R(214+i*27,172,20,20,O if i==0 else '#fff',O,3,2)+T(224+i*27,187,l,12,'#fff' if i==0 else K)
    o+=L(130,52,176,52,B,4)+R(20,28,110,48,'#EAF3FB',B)+T(75,57,'Motor',15,b=1)+L(224,194,224,238,O,4)+R(150,238,150,38,'#FBEFD6',O)+T(225,262,'Bumper switch',15,b=1)
    o+=T(560,70,'Smart Ports 1 to 10',14,B,b=1)+T(560,90,'motors, optical sensor',13)+T(560,190,'3-Wire Ports A to H',14,O,b=1)+T(560,210,'bumper switch, LED',13)
    return svg(660,285,o,'Diagram, not to scale: a motor plugs into Smart Port 1 and a bumper switch plugs into 3-Wire Port A')
def timeline():
    o=''
    for i,(t,w,c) in enumerate([('No wait',3,O),('Wait 1 second',55,B),('Wait 10 seconds',420,G)]):
        y=20+i*48; o+=T(10,y+20,t,15,a='start',b=1)+R(160,y,w,28,c,c,3)+(T(175,y+20,'too short to see!',14,O,'start') if i==0 else '')
    return svg(600,185,o+L(160,155,590,155,K,2,1)+T(375,175,'time',13,GY),'With no wait the motor starts and stops at once. A longer wait keeps it spinning.')
def support():
    o=''
    for x,t,c,two in((30,'One support: wobbles',O,0),(360,'Two supports: steady',G,1)):
        o+=R(x+60,60,22,110,'#c9d1dc',N,3)+(R(x+170,60,22,110,'#c9d1dc',N,3) if two else '')
        o+=(L(x+20,85,x+250,85,K,9) if two else L(x+20,78,x+250,112,K,9))+R(x+215,85-40 if two else 66,18,80,c,c,8)+T(x+130,205,t,16,c,b=1)
        if not two: o+=L(x+262,75,x+262,140,O,3,1)+L(x+262,140,x+262,72,O,3,1)
    return svg(660,220,o,'A shaft held in one place tilts and wobbles. A shaft held in two places stays straight.')
def shaft():
    o=L(20,100,600,100,'#8a94a3',12)+R(120,30,20,140,'#c9d1dc',N,3)+R(430,30,20,140,'#c9d1dc',N,3)+R(140,76,14,48,B,B,3)+R(416,76,14,48,B,B,3)+R(260,40,30,120,G,G,4)+R(154,84,60,32,'#FBEFD6',O,3)+R(290,84,30,32,O,O,3)
    for x,y,x2,y2,t,c in((440,170,440,196,'Frame',N),(147,130,147,196,'Bearing: lets it spin',B),(184,80,184,22,'Spacer: fills the gap',O),(275,165,300,196,'Gear',G),(305,82,390,22,'Collar: stops sliding',O)):
        o+=L(x,y,x2,y2-(0 if y2<y else 14),c,1.5)+T(x2+(4 if x2>140 else 0),y2+(0 if y2>y else -4),t,14,c,b=1)
    return svg(620,205,o,'A shaft through a frame with bearings, a spacer, a gear, and a collar')
def sketch():
    o=R(10,10,290,200,'#fff','#bbb')+Cc(90,150,28,'none')+Cc(210,150,28,'none')+L(60,110,240,110)+T(155,195,'Hard to build from',15,O,b=1)
    x=330;o+=R(x,10,320,200,'#fff','#bbb')+Cc(x+90,140,28,'none')+Cc(x+210,140,28,'none')+R(x+60,85,180,24,'none')+T(x+150,102,'18 cm',13)+L(x+262,60,x+232,84,B,1.5,1)+T(x+262,52,'base plate',13,B)+L(x+40,60,x+76,116,B,1.5,1)+T(x+60,52,'rubber wheel',13,B)
    o+=f'<path d="M{x+182} 124 A32 32 0 0 1 {x+236} 122" fill="none" stroke="{O}" stroke-width="3"/>'+T(x+262,136,'spins',13,O)+T(x+160,195,'Labels, size, and movement',15,G,b=1)
    return svg(660,220,o,'A sketch with no labels next to a sketch with labels, a size, and an arrow for movement')
def ujoint():
    def one(x,a,t,c):
        r=math.radians(a); ex,ey=x+150+110*math.cos(r),90+110*math.sin(r)
        return L(x+30,90,x+130,90,'#8a94a3',12)+f'<path d="M{x+128} 72 h14 a18 18 0 0 1 0 36 h-14z" fill="{N}"/>'+f'<g transform="translate({x+150},90) rotate({a})"><path d="M22 -18 h-14 a18 18 0 0 0 0 36 h14z" fill="{B}"/><line x1="20" y1="0" x2="115" y2="0" stroke="#8a94a3" stroke-width="12"/></g>'+Cc(x+146,90,8,O,'#fff')+T(x+140,205,t,15,c,b=1)
    return svg(660,220,one(10,0,'Straight: motion passes through',K)+one(340,35,'Bent: it still turns',G),'Two shafts joined by a universal joint, first in a line and then at an angle')
def angle():
    o=''
    for x,a,t,c in((10,30,'Good: gentle bend, slow crank',G),(340,85,'Too far: pins can pop out',O)):
        o+=L(x+40,60,x+140,60,'#8a94a3',12)+f'<g transform="translate({x+140},60) rotate({a})"><line x1="0" y1="0" x2="95" y2="0" stroke="#8a94a3" stroke-width="12"/></g>'+Cc(x+140,60,12,c,'#fff',3)+T(x+150,190,t,15,c,b=1)
    return svg(660,205,o,'A gentle bend is safe. A sharp bend can break the joint.')
def bevel():
    o=f'<polygon points="150,60 150,200 210,165 210,95" fill="{B}"/><polygon points="215,90 355,90 320,30 250,30" fill="{O}" transform="translate(-70,140)"/>'
    o=L(30,130,150,130,'#8a94a3',12)+f'<polygon points="150,60 150,200 205,160 205,100" fill="{B}"/>'+L(280,60,280,28,'#8a94a3',12)
    o=L(30,150,150,150,'#8a94a3',12)+L(233,40,233,82,'#8a94a3',12)+f'<polygon points="150,82 150,218 196,176 196,124" fill="{B}"/><polygon points="165,82 301,82 259,120 207,120" fill="{O}"/>'
    for i in range(6): o+=L(150,94+i*22,196,130+i*8,'#fff',2)+L(177+i*22,82,213+i*8,120,'#fff',2)
    o+=L(40,185,110,185,B,3,1)+T(80,210,'Crank side',15,B,b=1)+L(258,64,258,30,O,3,1)+T(330,50,'Output side',15,O,b=1)+T(480,130,'The motion turns',16,K)+T(480,152,'a 90° corner.',16,K)
    return svg(600,235,o,'Two cone-shaped gears meet at 90 degrees')
def cam():
    return svg(520,290,f'<g class="cam"><g transform="translate(170,190)"><g class="spin" data-rpm="10"><circle cx="0" cy="-28" r="58" fill="{O}"/><circle r="8" fill="#fff"/></g></g><g class="fol"><rect x="162" y="-6" width="16" height="110" fill="{B}"/><rect x="140" y="98" width="60" height="10" fill="{B}"/></g></g>'+R(135,60,20,30,'#c9d1dc',N,3)+R(185,60,20,30,'#c9d1dc',N,3)+T(350,60,'Follower: goes up and down',15,B,b=1)+T(350,82,'Guide keeps it straight',14,GY)+T(350,200,'Cam: spins off-center',15,O,b=1)+T(350,222,'Far side up = follower up',14),'An off-center wheel spins and pushes a rod up and down')
def stable():
    o=''
    for x,w,t,c in((40,40,'Narrow base: tips over',O),(330,170,'Wide base, low weight: stays up',G)):
        o+=R(x+115-w/2,170,w,14,c,c,3)+R(x+105,60,20,110,'#c9d1dc',N,3)+Cc(x+115,45,26,'#FBEFD6',O)+(L(x+115,110,x+45,170,N,6)+L(x+115,110,x+185,170,N,6) if w>100 else '')+T(x+115,212,t,15,c,b=1)
    return svg(620,225,o,'A narrow base tips. A wide base with braces stays up.')
def chain():
    def sp(cx,n,c,l,rpm): return gear(cx,100,n,c,0,rpm,'')+T(cx,190,l,15,c,b=1)
    o=f'<path class="chain" d="M120 {100-54} L470 {100-54} A54 54 0 0 1 470 154 L120 154 A54 54 0 0 1 120 46Z" fill="none" stroke="{K}" stroke-width="9" stroke-dasharray="11 5"/>'+sp(120,28,B,'Crank sprocket',7)+sp(470,28,G,'Far sprocket',7)+R(270,14,28,26,O,O,3)+L(310,27,360,27,O,3,1)+T(395,32,'cube',14,O,b=1)
    return svg(600,205,o,'A chain loops around two sprockets and carries a cube along the top')
def tension():
    o=''
    for i,(d,t,c) in enumerate([(2,'Too tight: hard to turn',O),(14,'Just right: a small dip',G),(48,'Too loose: it can skip',O)]):
        x=20+i*215; o+=Cc(x+30,60,22,'#e9edf3',N)+Cc(x+160,60,22,'#e9edf3',N)+L(x+30,38,x+160,38,K,5)+f'<path d="M{x+30} 82 Q{x+95} {82+2*d} {x+160} 82" fill="none" stroke="{K}" stroke-width="5"/>'+T(x+95,170,t,14.5,c,b=1)
    return svg(660,185,o,'Three chains: too tight, just right with a small dip, and too loose')
def hue():
    o='';st=lambda a,r:(150+r*math.cos(math.radians(a-90)),150+r*math.sin(math.radians(a-90)))
    for a in range(0,360,6):
        p=[st(a,120),st(a+6.4,120),st(a+6.4,75),st(a,75)]; o+=f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in p)}" fill="hsl({a+3},85%,50%)"/>'
    for a in (0,90,180,270): x,y=st(a,138); o+=T(round(x),round(y+5),f'{a}°',14)
    return svg(300,300,o+f'<g id="needle" transform="rotate(0 150 150)">{L(150,150,150,84,K,5,1)}</g>'+Cc(150,150,9,K),'A color wheel. Hue is measured in degrees from 0 to 359.')
def screen():
    o=''
    for x,t,ls,c in((10,'Never cleared',['RED','RED','RED','BLUE','RED','BLUE'],O),(340,'Cleared each time',['BLUE'],G)):
        o+=R(x,10,300,170,N,N,12)+''.join(T(x+24,40+i*25,l,18,'#fff','start') for i,l in enumerate(ls))+T(x+150,206,t,16,c,b=1)
    return svg(650,220,o,'A cluttered screen next to a clear one')
def blocks(rows):
    "rows: (indent,cat,text)"
    return '<div class="code" role="img" aria-label="Block program">'+''.join(f'<div class="b {c}" style="margin-left:{i*26}px">{t}</div>' for i,c,t in rows)+'</div><p class="cap">Drawn to look like VEXcode blocks. Yours may be worded a little differently.</p>'
def shapes():
    """our own chart of the five block shapes"""
    T=lambda x,y,s,c='#fff':f'<text x="{x}" y="{y}" fill="{c}" font-size="17" font-weight="700" font-family="Inter,Arial,sans-serif">{s}</text>'
    sv=lambda h,b,l:f'<svg viewBox="0 0 250 {h}" width="250" height="{h}" role="img" aria-label="{l}" style="width:200px;max-width:none;height:auto;display:block">{b}</svg>'
    nt=lambda x,y,w,h:f'M{x} {y+5}q0-5 5-5h12l5 6h14l5-6h{w-46}q5 0 5 5v{h-10}q0 5-5 5h-{w-46}l-5 6h-14l-5-6h-12q-5 0-5-5z' # stack block: notch on top, bump below
    hat=f'<path fill="#B77900" d="M6 26q55-34 110 0h70q5 0 5 5v34q0 5-5 5h-144l-5 6h-14l-5-6h-7q-5 0-5-5z"/>'+T(20,55,'when started')
    st=f'<path fill="#2B6CB0" d="{nt(6,4,226,42)}"/>'+T(20,32,'stop FirstMotor')
    c='<path fill="#B4500F" d="M6 9q0-5 5-5h12l5 6h14l5-6h140q5 0 5 5v28q0 5-5 5h-118l-5 6h-14l-5-6h-12q-5 0-5 5v28q0 5 5 5h154q5 0 5 5v16q0 5-5 5h-140l-5 6h-14l-5-6h-12q-5 0-5-5z"/><rect x="82" y="11" width="40" height="24" rx="12" fill="#fff"/>'+T(18,29,'repeat')+T(97,29,'3','#1a2433')+f'<text x="60" y="70" fill="#4a5668" font-size="14" font-family="Inter,Arial,sans-serif">blocks go here</text>'
    bo='<path fill="#1F6E79" d="M24 4h176l18 20-18 20h-176l-18-20z"/>'+T(34,30,'BumperA pressed?')
    re='<rect x="6" y="4" width="196" height="40" rx="20" fill="#1F6E79"/>'+T(28,30,'timer in seconds')
    R=[('Hat',sv(80,hat,'Hat block with a rounded top: when started'),'Starts a stack. Nothing can go above it.'),('Stack',sv(54,st,'Stack block with a notch on top and a bump below: stop FirstMotor'),'Tells the robot to do one thing. Blocks can snap on above and below.'),('C block',sv(114,c,'C-shaped block that wraps around other blocks: repeat 3'),'Wraps around other blocks. It repeats them, or decides if they run.'),('Boolean',sv(48,bo,'Block with pointed ends: BumperA pressed?'),'Answers true or false. It fits in a space with pointed ends.'),('Reporter',sv(48,re,'Block with round ends: timer in seconds'),'Gives a number. It fits in a space with round ends.')]
    return '<div class="tablewrap"><table class="dtable"><tr><th>Shape</th><th>What it does</th></tr>'+''.join(f'<tr><td style="text-align:left"><b>{a}</b><br>{b}</td><td style="text-align:left;white-space:normal;vertical-align:middle">{d}</td></tr>' for a,b,d in R)+'</table></div><p class="cap">Drawn to look like VEXcode blocks. Your colors may be a little different.</p>'
