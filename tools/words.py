"""Picture words with audio, sentence frames, worked examples and practice for one page. So far: 1.6."""
import math
def gear(x,y,r,n,col,fill,mark=0,off=0):
    h=math.pi*r/n*.62; p=2*math.pi/n; q=[]
    for k in range(n):
        for a,d in((-.29,-h),(-.15,h*.85),(.15,h*.85),(.29,-h)): t=(k+a)*p+off; q.append(f'{x+(r+d)*math.cos(t):.1f},{y+(r+d)*math.sin(t):.1f}')
    return f'<polygon points="{" ".join(q)}" fill="{col}"/><circle cx="{x:.1f}" cy="{y}" r="{r*.72:.1f}" fill="{fill}"/>'+(f'<path d="M{x:.1f} {y}V{y-r*.6:.1f}" stroke="{col}" stroke-width="4"/>' if mark else '')
O,N,G,Y='#C55A11','#1F3864','#3F6B2A','#5B6470'; fo,fn='#FBE5D6','#D9E1EE'
def pair(hi=''): # hi: which gear is in color
    a=(O,fo) if hi!='n' else ('#B9C4D3','#F2F7FC'); b=(N,fn) if hi!='o' else ('#B9C4D3','#F2F7FC')
    return gear(62,48,32,16,*a,1)+gear(114,48,20,10,*b,1,math.pi/10)
T=lambda x,y,t,c=N,z=17:f'<text x="{x:.0f}" y="{y}" text-anchor="middle" font-size="{z}" font-weight="700" fill="{c}" font-family="sans-serif">{t}</text>'
def turn(x,y,r,c): # an arrow almost all the way around
    a,b=math.radians(-60),math.radians(215); X,Z=x+r*math.cos(b),y+r*math.sin(b)
    return f'<path d="M{x+r*math.cos(a):.1f} {y+r*math.sin(a):.1f}A{r} {r} 0 1 1 {X:.1f} {Z:.1f}" fill="none" stroke="{c}" stroke-width="4"/><path d="M0 -13L8 3H-8z" transform="translate({X:.1f} {Z:.1f}) rotate(35)" fill="{c}"/>'
blk=''.join(f'<rect x="{x}" y="{y}" width="17" height="17" rx="2" fill="{G}"/>' for x in(78,97) for y in(64,83))
# file, word, Spanish, meaning, picture
W16=[('driving-gear','driving gear','engranaje conductor','The gear that gets turned first, by a motor or your hand.',pair('o')),
('driven-gear','driven gear','engranaje conducido','The gear that gets pushed. It is the output.',pair('n')),
('teeth','teeth','dientes','The bumps around a gear. They lock together so the gears can’t slip.',gear(90,140,104,30,O,fo)+f'<circle cx="90" cy="38" r="22" fill="none" stroke="{N}" stroke-width="4"/>'),
('rotation','rotation','rotación, o una vuelta','One full turn, all the way around.',gear(90,53,24,12,O,fo,1)+turn(90,53,42,N)),
('rpm','rpm','revoluciones por minuto','Rotations per minute. It tells how many full turns happen in one minute.',f'<circle cx="52" cy="52" r="34" fill="#fff" stroke="{N}" stroke-width="5"/><path d="M52 52V28M52 52L68 60" stroke="{O}" stroke-width="5" stroke-linecap="round" fill="none"/>'+T(130,54,'60',O,30)+T(130,76,'turns',Y,16)),
('gear-ratio','gear ratio','relación de engranajes','Two numbers that compare a pair of gears.',pair()+T(150,30,'10',N,20)+T(24,20,'16',O,20)),
('speed','speed','velocidad','How fast something turns or moves.',gear(112,52,28,12,N,fn,1)+''.join(f'<path d="M{a} {y}H72" stroke="{O}" stroke-width="5" stroke-linecap="round"/>' for a,y in((30,32),(16,52),(30,72)))),
('torque','torque','par de torsión','Turning force. More torque can move a heavier load.',gear(70,34,26,14,N,fn)+'<path d="M96 34V64" stroke="#1A1A1A" stroke-width="4"/>'+blk)]
def cards(ws):
    return '<div class="wc">'+''.join(f'<div class="wc__c"><svg viewBox="0 0 180 104" role="img" aria-label="Picture for {w}">{p}</svg><p class="wc__w"><strong>{w}</strong><button class="wc__b" type="button" data-word="media/words/{g}.mp3" aria-label="Hear {w}">🔊</button></p><p>{m}</p><p class="wc__es" lang="es">{es}</p></div>' for g,w,es,m,p in ws)+'</div>'
def ex(title,q,steps,a,b):
    k=60/max(a,b); r1,r2=a*k,b*k; w=2*(r1+r2)+20
    fig=f'<svg class="ex__g" viewBox="0 0 {w:.0f} 160" role="img" aria-label="A {a}-tooth driving gear next to a {b}-tooth driven gear">{gear(10+r1,68,r1,a,O,fo,1)}{gear(10+2*r1+r2,68,r2,b,N,fn,1,math.pi/b)}{T(10+r1,152,a,O,18)}{T(10+2*r1+r2,152,b,N,18)}</svg>'
    return f'<div class="ex"><h3>{title}</h3><p class="ex__q">{q}</p><div class="ex__in">{fig}<ol>'+''.join(f'<li><strong>{x}</strong><span>{y}</span></li>' for x,y in steps)+'</ol></div></div>'
PRACT='<h2 id="practice">Practice: solve it, then check it</h2><p>Tap <b>New problem</b> to get new numbers. If you’re stuck, tap <b>Hint</b>. It isn’t graded, and nothing is saved.</p><div class="pr" id="practice-tool"><noscript>Turn on JavaScript to use the practice problems.</noscript></div>'
FR=[('Before you start: if a big gear drives a small gear…','I predict the output will turn ___ than the driving gear, because ___.'),
('Fan challenge','The fan has to turn ___ than the motor, so a ___ gear should drive a ___ gear. I divided ___ by ___ and got ___. I picked ___ teeth and ___ teeth. I checked: ___.'),
('What happens to torque when a gear train makes the output faster?','When the output turns faster, torque ___. In gear train ___, the ratio was ___ and the output torque was ___. This happens because ___.'),
('Why do designers and engineers care about gear ratios?','A designer might need ___ for a machine that ___. The gear ratio helps them ___.'),
('The two ways to write a ratio are flipped.','When I count turns, I write ___ first. When I count teeth, I write ___ first. They are flipped because the gear with more teeth ___.')]
row=lambda a,b:f'<div class="fr__r"><p>{a}</p><p class="fr__f">{b}</p></div>'
FRAMES=('<h3 id="frames">Sentence frames</h3><p>Not sure how to start? Use a frame, or write it your own way. Fill in the blanks with <b>your</b> numbers.</p><div class="fr">'+''.join(row(f'<strong>{q}</strong>',f) for q,f in FR)+'</div>'
 '<h3 id="model">What a claim, evidence, and reasoning answer looks like</h3><p>This one is about paper bridges, not gears. The numbers are made up. Look at the job each part does.</p><div class="fr"><div class="fr__r"><p><strong>Question:</strong> Does folding the paper make a bridge stronger?</p></div>'
 +row('<strong>Claim</strong> answers the question.','Folding the paper makes the bridge stronger.')
 +row('<strong>Evidence</strong> gives numbers and says where they came from.','In my test table, the flat bridge held 3 coins. The folded bridge held 28, 31, and 30 coins in three trials.')
 +row('<strong>Reasoning</strong> explains why.','The folds stand up like little walls, so the paper is harder to bend. It can hold more coins before it sags.')+'</div>')
X={'a1-6':dict(js='practice.js',
 pre='<h2 id="words">Words to know</h2><p>Tap 🔊 to hear the word and what it means.</p>'+cards(W16),
 mid='<h2 id="examples">Two solved examples</h2><p>Cover the steps with your hand. Move it down one step at a time, and guess what comes next.</p>'
  +ex('Find the ratio from teeth','The driving gear has 20 teeth. The driven gear has 50 teeth. What does the output do?',[('50 : 20','Write the driven gear first.'),('5 : 2','Divide both sides by 10.'),('Slower','The driven gear is bigger, so it turns slower.'),('More torque','Speed goes down, so torque goes up.')],20,50)
  +ex('Choose the gears','A motor turns at 100 rpm. A mixer has to turn at 400 rpm. Which gears work?',[('Faster','400 is more than 100, so a big gear drives a small gear.'),('400 ÷ 100 = 4','The output has to be 4 times faster.'),('48 drives 12','The driving gear needs 4 times the teeth.'),('100 × 4 = 400 rpm','Check it with math.')],48,12)+PRACT,
 frames=FRAMES)}
if __name__=='__main__':
    import os,subprocess,numpy as np,soundfile as sf
    from kokoro_onnx import Kokoro
    k=Kokoro('/home/claude/work/tts/kokoro-v1.0.onnx','/home/claude/work/tts/voices-v1.0.bin'); D=os.path.dirname(os.path.abspath(__file__))+'/../docs/media/words'; os.makedirs(D,exist_ok=True); os.makedirs('/tmp/vid',exist_ok=True)
    for g,w,es,m,_ in W16:
        au=[np.zeros(2400,'float32')]
        for t in((w.capitalize() if w!='rpm' else 'R P M')+'.',m):
            y,r=k.create(t,voice='af_heart',speed=.85); y=y.astype('float32'); nz=np.where(abs(y)>.01)[0]; au+=[y[max(0,nz[0]-900):nz[-1]+2500],np.zeros(int(.35*r),'float32')]
        z=np.concatenate(au); sf.write('/tmp/vid/w.wav',z*.9/abs(z).max(),24000)
        subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/vid/w.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','24000','-ac','1','-b:a','56k',f'{D}/{g}.mp3'],check=True); print(g,round(len(z)/24000,1))
