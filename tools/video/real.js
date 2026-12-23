/* Loaded after cast.js. Same scripts and timing, but the app on the left is made of real VEXcode EXP screens. */
var I={},Q=.84,AY=66,AH=671,PX=486,PY=122;/* app pixels -> video: x*Q, AY+(y-0)*Q */
var ready=Promise.all(Object.keys(SPEC.img).map(function(k){return new Promise(function(r){var i=new Image();i.onload=r;i.src=SPEC.img[k];I[k]=i})}));
var LET={FirstMotor:'F',Motor1:'M',BumperA:'B',LEDA:'L',Optical2:'O'};
function devsAt(t){var d=SPEC.devs||'';ops.forEach(function(o){if(o.op==='add'&&t>=o.t+(o.wire?5.1:4.5))d+=LET[o.name]});return d}
function railOf(d){return /[BL]/.test(d)?'rail3':/[FM]/.test(d)?'railM':'railO'}
var RL={rail3:['Motion','Sound','Screen','Sensing','3-Wire','Inertial','Console','Logic'],railM:['Motion','Sound','Screen','Sensing','Inertial','Console','Logic'],railO:['Sound','Screen','Sensing','Inertial','Console','Logic']};
function catY(d,c){return 132+48*RL[railOf(d)].indexOf(c==='Comments'?'Logic':c)}
/* which drawer picture, how far it is scrolled, and which block you pick up */
function src(o,d){var m=/M/.test(d)?'M':'F',s=o.slot||0;switch(o.from){case'Motion':return[m==='M'?'motionM':'motionF',0,['spin'+m,'for'+m,'stop'+m][s]];case'Logic':return s<3?['logicTop',0,['wait','repeat','forever'][s]]:['logicMid',100,['ifthen','ifelse'][s-3]];case'Comments':return['logicCom',0,'comment'];case'Sensing':return[/L/.test(d)?'sensing':'sensing0',0,['found','detects'][s]];case'Screen':return s?['screenLow',0,['','cursor','clear'][s]]:['screenTop',0,'print'];case'3-Wire':return s?['wireL',0,'led']:['wireB',0,'bumper']}}
function grab(o,d){var s=src(o,d),r=SPEC.S[s[2]];return[r[0]+22,r[1]-s[1]+(s[2]==='found'||s[2]==='detects'?17:r[3]>80?18:r[3]/2)]}
function rectOf(k,i){var p=SPEC.P[k];if(!p||i<0||i>=p.b.length)return null;var q=k.split(';'),j=i;if(!p.b[i])while(j>0&&!(p.b[j]&&q[j][0]===q[i][0]&&q[j][1]==='i'))j--;var r=p.b[j];return[PX+r[0],PY+r[1],r[2],r[3]]}
function dest(o,d){var r=rectOf(o.key,o.at)||[PX,PY,80,40];return/found|detects/.test(src(o,d)[2])?[r[0]+50,r[1]+22]:[r[0]+22,r[1]+(r[3]>80?18:r[3]/2)]}
function spot(o){var r=rectOf(o.menu==='ctx'?o.pkey:o.key,o.menu==='ctx'?4:o.at)||[PX,PY,80,40],c=o.key.split(';')[o.at]||'';if(o.menu==='ctx')return[r[0]+20,r[1]+22];if(o.menu==='dir')return[r[0]+146,r[1]+18];if(o.menu==='col')return[r[0]+185,r[1]+24];var k=c[1];return k==='n'?[r[0]+67,r[1]+18]:k==='w'?[r[0]+56,r[1]+18]:k==='t'?[r[0]+90,r[1]+18]:[r[0]+60,r[1]+22]}
var typeXY={MOTOR:[808,397],OPTICAL:[950,505],BUMPER:[808,605],LED:[808,605]};
K=[[0,700,560,0]];
ops.forEach(function(o){var t=o.t,d=devsAt(t);
 if(o.op==='prog'){if(o.from){kf(t+.45,32,catY(d,o.from),1);var g=grab(o,d),e=dest(o,d);kf(t+1.0,g[0],g[1]);kf(t+1.15,g[0],g[1]);kf(t+dropAt,e[0],e[1])}else if(o.at>=0){var p=spot(o);kf(t+.45,p[0],p[1],1);if(o.menu){var n=o.key.split(';')[o.at].slice(-1),y=o.menu==='ctx'?22:o.menu==='dir'?(n==='r'?60:31):{r:31,g:60,b:89}[n];kf(t+1.2,p[0]+(o.menu==='ctx'?55:5),p[1]+y+(o.menu==='col'?18:18),1)}}else if(o.trash){kf(t+.4,PX+30,PY+30);kf(t+1.4,240,420)}}
 if(o.op==='dl'){kf(t+.4,829,24,1);kf(t+1.3,860,560)}if(o.op==='run'){kf(t+.4,872,24,1);kf(t+1.3,860,560)}if(o.op==='stop'){kf(t+.4,904,24,1)}
 if(o.op==='proj'){kf(t+.4,535,26,1);kf(t+2.35,670,180,1)}if(o.op==='tap')kf(t+.4,135,26,1);
 if(o.op==='add'){var w=o.wire,n=d.length;kf(t+.4,861,78,1);kf(t+1.3,740,149+80*n,1);kf(t+2.3,typeXY[o.type][0],typeXY[o.type][1],1);if(w)kf(t+3.1,759,o.type==='LED'?365:140,1);kf(t+(w?4:3.3),w?692:o.port===2?731:652,w?296:293,1);kf(t+(w?5.1:4.5),951,w?441:o.type==='OPTICAL'?453:502,1);kf(t+(w?5.9:5.3),1005,78,1);kf(t+(w?6.3:5.7),860,560)}});
K.sort(function(a,b){return a[0]-b[0]});
var im=function(n,x,y){c.drawImage(I[n],x,y)};
function ring(r,p){c.strokeStyle='#fff';c.lineWidth=7;c.beginPath();c.roundRect(r[0]-3,r[1]-3,r[2]+6,r[3]+6,9);c.stroke();c.strokeStyle=M.O;c.lineWidth=4;c.stroke()}
function panel(o,e,d){var w=o.wire,n='L'+(d||'0'),tEnd=w?5.1:4.5;if(e<1.3);else if(e<2.3)n=w?'type2':'type';else if(w&&e<3.1)n='wire';else if(e<(w?4:3.3))n=o.type==='MOTOR'?'portM':o.type==='BUMPER'?'portB':o.type==='LED'?'wire':'type';else if(e<tEnd)n=o.type==='MOTOR'?(o.name==='FirstMotor'&&e>3.9?'nameF':'nameM'):o.type==='BUMPER'?'nameB':o.type==='LED'?'nameL':/[FM]/.test(d)?'nameO':'nameO1';im('n_'+n,594,50)}
function app(s,t,still){c.fillStyle='#fff';c.fillRect(0,0,1024,AH);im(s.conn?'frame1':'frame0',0,0);c.font='500 14px Inter,Arial';M.text(c,s.proj,545,26,14,'#fff','center',500);
 var d=devsAt(t),rl=railOf(d),lp=null,act=null;ops.forEach(function(o){if(o.op==='prog'&&o.from&&t>=o.t+.45){lp=o;if(t<o.t+dropAt)act=o}});
 var dd=lp?src(lp,devsAt(lp.t)):[/M/.test(d)?'motionM':/F/.test(d)?'motionF':'screenTop',0],cat=lp?(lp.from==='Comments'?'Logic':lp.from):/[FM]/.test(d)?'Motion':'Sound';
 c.save();c.beginPath();c.rect(64,106,390,AH);c.clip();c.fillStyle='#F9F9F9';c.fillRect(64,106,390,AH);im('d_'+dd[0],64,106-dd[1]);if(dd[1]){c.fillStyle='#F9F9F9';c.fillRect(64,60,390,46)}c.restore();
 c.fillStyle='#fff';c.fillRect(0,106,64,AH);c.fillStyle='#DDE6F0';c.fillRect(0,catY(d,cat)-23,64,48);c.save();c.globalCompositeOperation='multiply';im(rl,0,106);c.restore();
 var k=s.key;if(k){im(SPEC.P[k].n,PX,PY);if(s.hi>=0){var r=rectOf(k,s.hi);if(r)ring(r)}}
 return act}
var state0=state;
state=function(t){var s=state0(t);s.key=SPEC.key;ops.forEach(function(o){if(o.op!=='prog'||t<o.t)return;var e=t-o.t;if(o.from?e>=dropAt:o.trash?e>.4:e>(o.menu?1.25:.5))s.key=o.key});return s};
function draw(t){var i=0;SC.forEach(function(q,k){if(t>=at[q.ids[0]].start-.05)i=k});head(SPEC.tag,SC[i].h,i,SC.length);var s=state(t);c.fillStyle='#EEF2F8';c.fillRect(860,66,420,52);build(s,t);M.text(c,'Real VEXcode EXP screens. The build and the Brain are drawings.',1070,614,12.5,M.Y,'center',500);
 c.save();c.beginPath();c.rect(0,AY,860,564);c.clip();c.translate(0,AY);c.scale(Q,Q);var act=app(s,t),u=fin(t),d=devsAt(t);
 ops.forEach(function(o){var e=t-o.t;
  if(o.op==='proj'&&e>.4&&e<2.6){im('pop',388,50);c.fillStyle='#E9F1FA';c.fillRect(507,80,192,36);M.text(c,e<.7?'VEXcode Project':(o.n.slice(0,Math.ceil((e-.7)*14))+'|'),512,98,16,'#0775E3','left',500)}
  if(o.op==='add'){var w=o.wire,z=w?5.1:4.5;if(e>.4&&e<z+.95)panel(o,e,e>=z?d:devsAt(o.t))}
  if(o.op==='prog'&&o.menu&&e>.45&&e<1.25){var p=spot(o);if(o.menu==='dir')im('m_dir',p[0]-52,p[1]+16);if(o.menu==='col')im('m_col',p[0]-52,p[1]+15);if(o.menu==='ctx')im('m_ctx',p[0],p[1])}
  if(o.op==='prog'&&o.trash&&e>.4&&e<1.4){c.globalAlpha=.9;im(SPEC.P[o.pkey].n,u[0]-30,u[1]-30);c.globalAlpha=1}});
 if(act&&t>=act.t+1.15){var g=grab(act,devsAt(act.t)),n=src(act,devsAt(act.t)),r=SPEC.S[n[2]];c.globalAlpha=.93;im('b_'+n[2],u[0]-(g[0]-r[0]),u[1]-(g[1]-(r[1]-n[1])));c.globalAlpha=1}
 if(s.dl){c.fillStyle=M.N;M.rr(c,730,60,220,46,8,M.N);M.rr(c,742,90,196*s.dl,7,3,'#7CFF8A');M.text(c,'Downloading…',840,76,16,'#fff','center',700)}else if(s.done){M.rr(c,730,60,220,46,8,M.G);M.text(c,'✓ Downloaded',840,84,17,'#fff','center',700)}
 if(!s.check&&!s.end){var ck=K.some(function(k){return k[3]&&t>=k[0]&&t<k[0]+.3});c.beginPath();c.arc(u[0],u[1],ck?30:21,0,7);c.fillStyle=ck?'rgba(197,90,17,.5)':'rgba(70,80,100,.32)';c.fill();c.strokeStyle='#fff';c.lineWidth=3;c.stroke();c.strokeStyle=ck?M.O:'#4b5568';c.lineWidth=1.5;c.stroke()}
 c.restore();
 if(s.msg){var L=s.msg,h=L.length>1?86:58;M.rr(c,378,618-h,474,h,14,'#FFF3EA',M.O,3);M.text(c,L[0],615,618-h+30,22,M.O,'center',800);if(L[1])M.text(c,L[1],615,618-h+61,19,M.K,'center',600)}
 if(s.check){c.fillStyle='rgba(250,251,253,.95)';c.fillRect(0,66,W,564);s.check.c.forEach(function(r,k){fade(P(t,s.check.ids[k],0,.4),function(){M.rr(c,200,180+k*125,880,98,14,'#fff','#CFE0F2',3);M.text(c,'✓',255,230+k*125,40,M.G,'center',900);M.text(c,r,305,230+k*125,28,M.N,'left',700)})})}
 if(s.end){c.fillStyle='rgba(250,251,253,.97)';c.fillRect(0,66,W,564);var p=SPEC.P[s.key],f=Math.min(1.15,420/p.h);c.drawImage(I[p.n],640-p.w*f/2,92,p.w*f,p.h*f);fade(P(t,s.end.id,.8),function(){M.rr(c,390,545,500,68,16,M.N);M.text(c,s.end.m||'Now do it in myPLTW',640,580,27,'#fff','center',800)})}
}
window.frame=function(t,q){var z=1.5;if(cv.width!==1920){cv.width=1920;cv.height=1080}c.setTransform(z,0,0,z,0,0);c.imageSmoothingQuality='high';draw(t);cap(t);return cv.toDataURL('image/jpeg',.93)};
/* step pictures: the same real screens, with rings and an arrow */
function shot(w,h,f){var a=document.createElement('canvas'),z=1.25;a.width=w*z;a.height=h*z;var old=c;c=a.getContext('2d');c.scale(z,z);c.imageSmoothingQuality='high';f();c=old;return a.toDataURL('image/png')}
function num(n,x,y){c.beginPath();c.arc(x,y,17,0,7);c.fillStyle=M.O;c.fill();c.strokeStyle='#fff';c.lineWidth=3;c.stroke();M.text(c,String(n),x,y+1,19,'#fff','center',800)}
function arrow(a,b){var m=[(a[0]+b[0])/2,Math.min(a[1],b[1])-60],g=function(){c.beginPath();c.moveTo(a[0],a[1]);c.quadraticCurveTo(m[0],m[1],b[0],b[1]);c.stroke()};c.lineCap='round';c.strokeStyle='#fff';c.lineWidth=10;g();c.strokeStyle=M.O;c.lineWidth=5;g();var q=Math.atan2(b[1]-m[1],b[0]-m[0]);c.save();c.translate(b[0],b[1]);c.rotate(q);c.beginPath();c.moveTo(7,0);c.lineTo(-15,-11);c.lineTo(-15,11);c.closePath();c.fillStyle=M.O;c.fill();c.strokeStyle='#fff';c.lineWidth=2;c.stroke();c.restore()}
window.still=function(j){var o=ops[j],d=devsAt(o.t);
 if(o.op==='prog'&&o.from){var P0=SPEC.P[o.key],h=Math.min(AH,Math.max(400,PY+P0.h+22)),sr=src(o,d),r=SPEC.S[sr[2]];h=Math.max(h,catY(d,o.from)+40,Math.min(AH,r[1]-sr[1]+r[3]+22));return shot(Math.max(850,PX+P0.w+20),h,function(){var s=state(o.t+dropAt+.01);s.hi=-1;s.conn=true;app(s,o.t+dropAt+.01);var y=catY(d,o.from);ring([3,y-22,58,46]);ring([r[0],r[1]-sr[1],r[2],r[3]]);var q=rectOf(o.key,o.at),z=/found|detects/.test(sr[2]);if(z)q=[q[0]+24,q[1]+6,r[2],r[3]];ring(q);arrow([Math.min(r[0]+r[2]+10,440),r[1]-sr[1]+Math.min(r[3]/2,22)],[q[0]-10,q[1]+Math.min(q[3]/2,20)]);num(1,58,y-20);num(2,r[0]+r[2],r[1]-sr[1]);num(3,q[0]+q[2],q[1])})}
 if(o.op==='prog'&&o.at>=0){var b=SPEC.P[o.key];return shot(Math.max(440,b.w+40),b.h+30+(o.menu?0:0),function(){c.fillStyle='#fff';c.fillRect(0,0,2000,2000);c.translate(20-PX,15-PY);im(b.n,PX,PY);var q=rectOf(o.key,o.at);ring(q)})}
 if(o.op==='proj')return shot(376,172,function(){im('pop',0,0);c.fillStyle='#E9F1FA';c.fillRect(119,30,192,36);M.text(c,o.n,124,48,16,'#0775E3','left',500);ring([112,24,204,46]);ring([243,112,79,34]);num(1,112,24);num(2,322,112)});
 if(o.op==='dl')return shot(384,100,function(){c.drawImage(I.frame1,640,0,384,100,0,0,384,100);ring([161,3,56,42]);ring([222,3,24,42]);num(1,189,66);num(2,234,66)});
 if(o.op==='add'){var w=o.wire,L=[['L'+d,[610-594,122-50+80*d.length,398,56]]];if(w){L=[['type2',[765-594,565-50,88,90]],['wire',o.type==='LED'?[722-594,328-50,76,92]:[722-594,107-50,76,76]],[o.type==='LED'?'nameL':'nameB',[658-594,258-50,68,64],[906-594,423-50,92,36]]]}else if(o.type==='MOTOR')L=[['type',[765-594,362-50,88,86]],['portM',[619-594,259-50,68,68]],[o.name==='FirstMotor'?'nameF':'nameM',[683-594,123-50,144,54],[906-594,484-50,92,36]]];else L=[['type',[906-594,472-50,88,86]],[/[FM]/.test(d)?'nameO':'nameO1',[697-594,259-50,68,68],[906-594,435-50,92,36]]];
  var n=1;return shot(L.length*446-16,w?640:560,function(){c.fillStyle='#fff';c.fillRect(0,0,2000,1000);L.forEach(function(q,k){c.save();c.beginPath();c.roundRect(k*446,0,430,w?640:560,12);c.clip();im('n_'+q[0],k*446,0);c.restore();q.slice(1).forEach(function(r){var z=[r[0]+k*446,r[1],r[2],r[3]];ring(z);num(n++,z[0]+2,z[1]+2)})})})}
 return null};
