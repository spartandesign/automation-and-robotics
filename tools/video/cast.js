/* generic iPad screencast: a teaching re-creation of the VEXcode EXP app. SPEC.scenes=[{h,ids}], SPEC.ops=[{id,o,op,...}] */
var SC=SPEC.scenes,WX=350,WY=180,RAIL=['Motion','Screen','Events','Logic','Sensing','3-Wire','Comments'],RC={Motion:'#8FA2F5',Screen:'#B59BE8',Events:'#FFD21E',Logic:'#FFB43B',Sensing:'#6ECBCB','3-Wire':'#4FB3B3',Comments:'#C5CAD3'},ry=function(k){return 150+RAIL.indexOf(k)*68};
var B=function(k,p,x){return Object.assign({k:k,p:p},x)},MN=SPEC.motor||'FirstMotor',DR={Motion:[B('mo',['spin',{v:MN},{v:'forward'}]),B('mo',['spin',{v:MN},'for',{n:'90'},{v:'degrees'}]),B('mo',['stop',{v:MN}])],Screen:[B('sc',['print',{n:'VEXcode'}]),B('sc',['set cursor to row',{n:'1'}]),B('sc',['clear screen'])],Events:[B('ev',['when started'])],Logic:[B('lo',['wait',{n:'1'},'seconds']),B('lo',['repeat',{n:'10'}]),B('lo',['forever']),B('lo',['if',{h:'      ',e:1},'then']),B('lo',['if',{h:'      ',e:1},'then / else'])],Sensing:[{k:'se',p:[{h:'Optical2 found an object?'}]},{k:'se',p:[{h:'Optical2 detects red?'}]}],'3-Wire':[B('ev',['when',{v:'BumperA'},{v:'pressed'}]),B('wi',['set',{v:'LEDA'},'to',{v:'on'}])],Comments:[B('cm',['comment'])]};
var BT={brain:[888,54],dl:[954,54],run:[1020,54],stop:[1086,54],dev:[1200,74]},Z=20,dropAt=1.7;
var ops=SPEC.ops.map(function(o){return Object.assign({},o,{t:at[o.id].start+(o.o||0)})});
/* one block size for the whole video */
ops.forEach(function(o){if(o.op==='prog'&&o.p.length){while(M.rows(o.p,Z).h>400||Math.max.apply(0,o.p.map(function(b){return M.bw(c,b.p,Z)+(b.i||0)*Z*1.1}))>495)Z-=.5}});
var sy=function(d,i){return 178+i*66};
function yOf(p,i){return WY+M.rows(p,Z)[i].y+Z*1.15}
/* finger path */
var K=[[0,620,520,0]],kf=function(t,x,y,d){K.push([t,x,y,d?1:0])};
ops.forEach(function(o){var t=o.t;if(o.op==='drawer')kf(t+.45,42,ry(o.d),1);
 if(o.op==='prog'){if(o.from){kf(t+.45,42,ry(o.from),1);kf(t+1.0,170,sy(0,o.slot||0));kf(t+1.15,170,sy(0,o.slot||0));kf(t+dropAt,WX+110+((o.p[o.at]&&o.p[o.at].i)||0)*Z*1.1,yOf(o.p,o.at))}else if(o.at>=0)kf(t+.5,WX+Z*4+((o.p[o.at].i)||0)*Z*1.1,yOf(o.p,o.at),1);else if(o.trash){kf(t+.4,WX+90,WY+20);kf(t+1.4,190,320)}}
 if(BT[o.op]){kf(t+.4,BT[o.op][0],91,1);kf(t+1.3,760,560)}if(o.op==='proj')kf(t+.4,600,91,1);if(o.op==='tap')kf(t+.4,o.x,o.y,1);
 if(o.op==='add'){kf(t+.4,1200,91,1);kf(t+1.3,960,222,1);kf(t+2.3,960,236+(o.wire?130:o.type==='OPTICAL'?65:0),1);if(o.wire)kf(t+3.1,960,236,1);kf(t+(o.wire?4:3.3),835+((o.port-1)%5)*53,o.wire?238:238+Math.floor((o.port-1)/5)*60,1);kf(t+(o.wire?5.1:4.5),1025,374,1)}
 if(o.op==='conn'){kf(t+.4,888,91,1);kf(t+1.4,888,158,1)}if(o.op==='pick'){kf(t+.5,560,300,1);kf(t+1.6,590,442,1)}if(o.op==='code'){kf(t+.6,590,330,1);kf(t+2.6,590,442,1)}if(o.op==='away')kf(t+.6,640,560)});
K.sort(function(a,b){return a[0]-b[0]});
function fin(t){for(var i=0;i<K.length-1;i++)if(t<K[i+1][0]){var a=K[i],b=K[i+1],d=Math.min(.7,b[0]-a[0]),p=E((t-(b[0]-d))/d);return[a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p]}return K[K.length-1].slice(1,3)}
function state(t){var s={prog:SPEC.start||[],drawer:'Events',proj:SPEC.proj||'VEXcode Project',saved:!!SPEC.proj,conn:SPEC.conn!==false,v:Object.assign({ports:[1]},SPEC.view||{}),hi:-1,vel:0,pos:0,tv:0};
 ops.forEach(function(o){if(o.t>t)return;var e=t-o.t;
  if(o.op==='drawer'&&e>.45)s.drawer=o.d;
  if(o.op==='prog'){if(o.from){if(e>.45)s.drawer=o.from;if(e>1.15&&e<dropAt)s.drag=o.drag||o.p[o.at];if(e>=dropAt){s.prog=o.p;s.hi=-1;if(e<dropAt+.7)s.hi=o.at}}else if(o.trash){if(e<1.4)s.drag=e>.4?B('ev',['when started']):0;if(e>.4)s.prog=o.p}else if(e>.5){s.prog=o.p;s.hi=e<1.4?o.at:-1}}
  if(o.op==='hi')s.hi=o.i;if(o.op==='proj'){if(e>.4){s.proj=o.n.slice(0,Math.ceil((e-.6)*12))||' ';s.typing=e<2.6;if(e>2.2)s.saved=true}}
  if(o.op==='add'){var d=o.wire?5.1:4.5;if(e>.4&&e<d+.15)s.panel={k:e<1.3?'dev':e<2.3?'type':o.wire&&e<3.1?'wire':e<(o.wire?4:3.3)?'port':'done',o:o};if(e>=d)s.v.ports=s.v.ports.concat([])}
  if(o.op==='conn')s.menu=e>.4&&e<1.6?'conn':0;if(o.op==='pick'){s.modal=e<1.8?'list':0;if(e>1.8)s.v.code=1}if(o.op==='code'){s.modal=e<2.8?'code':0;s.codeN='0204'.slice(0,Math.floor((e-.8)*3));if(e>2.8){s.conn=true;s.v.code=0}}if(o.op==='list')s.modal='list';
  if(o.op==='dl'&&e>.4){s.dl=e<1.9?(e-.4)/1.5:0;s.done=e>=1.9&&e<3.2}if(o.op==='run'&&e>.4){s.runT=e-.4}
  if(o.op==='view'){if('note' in o.v)s.v.bad=0;Object.assign(s.v,o.v)}if(o.op==='vel'){s.pos+=s.vel*(o.t-s.tv);s.vel=o.v;s.tv=o.t}if(o.op==='pos'){s.pos=o.v;s.vel=0;s.tv=o.t}
  if(o.op==='msg')s.msg=o.m;if(o.op==='check')s.check=o;if(o.op==='end')s.end=o});
 s.pos+=s.vel*(t-s.tv);return s}
function ibtn(k,l,col,w){var p=BT[k];w=w||62;M.rr(c,p[0]-w/2,72,w,38,6,'rgba(255,255,255,.14)');M.text(c,l,p[0],92,11.5,col||'#fff','center',700)}
function modal(title){c.fillStyle='rgba(20,30,50,.35)';c.fillRect(0,116,1280,514);M.rr(c,400,170,380,310,14,'#fff','#8a94a3',2);M.rr(c,400,170,380,52,14,'#1B75BB');c.fillRect(400,200,380,22);M.text(c,title,590,197,20,'#fff','center',800)}
function pill(l,x,y,w,col){M.rr(c,x-w/2,y-21,w,42,8,col||M.B);M.text(c,l,x,y+1,18,'#fff','center',800)}
function build(s,t){c.fillStyle='#EEF2F8';c.fillRect(860,116,420,514);c.fillStyle='#CBD4E1';c.fillRect(859,116,1,514);M.text(c,s.v.title||'Your build',880,142,18,M.K,'left',800);var v=s.v,a=s.pos;
 c.save();c.translate(878,168);c.scale(.51,.51);
 if(v.kind==='train'){M.motor(c,0,70,120,s.vel!==0);M.line(c,[[120,118],[190,118]],'#8a94a3',12);M.train(c,190,118,88,a)}
 else if(v.kind==='robot'){var x=Math.max(110,Math.min(660,140+a*100));M.S.robot(c,0,{x:x,bump:v.bump,press:v.press});if(v.hand){c.beginPath();c.arc(x+88,120+(v.press?22:0),24,0,7);c.fillStyle='rgba(197,90,17,.55)';c.fill()}}
 else if(v.kind==='door')M.S.door(c,0,{p:v.p||0,open:Math.max(0,Math.min(1,a)),lit:!!v.lit,quiet:1});

 else if(v.kind==='cam')M.S.cam(c,a);
 c.restore();
 if(v.kind==='color'){M.rr(c,890,190,58,44,6,M.K);c.beginPath();c.arc(919,212,11,0,7);c.fillStyle='#8fd0ff';c.fill();M.text(c,'Optical sensor',919,252,14,M.Y,'center',700);if(v.cube>=0){M.rr(c,1050,178,72,72,8,['#D93025','#2E9E44','#2A62D9'][v.cube]);M.text(c,['red','green','blue'][v.cube]+' cube',1086,270,16,M.K,'center',700)}else{M.rr(c,1050,178,72,72,8,'#fff','#CBD4E1',3);M.text(c,'no cube',1086,270,16,M.Y,'center',700)}}
 if(v.kind==='cam'&&v.p){M.text(c,'person near',1210,320,14,M.O,'center',700)}
 if(v.note){M.rr(c,890,345,340,36,9,v.bad?'#FDE8E6':'#E2EFDA');M.text(c,v.note,1060,364,17,v.bad?'#B42318':M.G,'center',800)}
 M.brain(c,905,392,250,{port:v.ports,wire:v.wire,screen:v.code?['Bluetooth ID','0204']:v.screen||['EXP Brain']});if(v.code){M.rr(c,965,422,130,75,6,'#E8730C');M.text(c,'Bluetooth ID',1030,443,14,'#fff','center',700);M.text(c,'0204',1030,473,27,'#fff','center',800)}
 M.rr(c,1184,440,44,44,22,v.checkp?M.O:'#c9d1dc',N0,2);M.text(c,'✓',1206,463,22,v.checkp?'#fff':M.K,'center',800);M.text(c,'Check',1206,500,13,M.Y,'center',700);
 M.text(c,s.conn?'● Connected by Bluetooth':'○ Not connected',1030,575,15,s.conn?M.G:'#B42318','center',700)}
var N0=M.N;
function draw(t){var i=0;SC.forEach(function(q,k){if(t>=at[q.ids[0]].start-.05)i=k});head(SPEC.tag,SC[i].h,i,SC.length);var s=state(t);
 c.fillStyle='#1B75BB';c.fillRect(0,66,W,50);M.text(c,'VEXcode EXP',16,91,16,'#fff','left',800);M.rr(c,128,74,50,34,6,s.file?'#0f4f86':'rgba(255,255,255,.14)');M.text(c,'File',153,91,14,'#fff','center',700);M.text(c,'SLOT 1',215,91,12,'#fff','center',700);
 M.rr(c,450,74,300,34,6,s.typing?'#fff':'rgba(255,255,255,.18)');M.text(c,s.proj,600,91,16,s.typing?M.K:'#fff','center',700);M.text(c,s.saved?'Saved':'Not saved',790,91,13,'#D7E5F5','center',600);
 ibtn('brain','BRAIN',s.conn?'#7CFF8A':'#fff');ibtn('dl','DOWNLD');ibtn('run','▶ RUN');ibtn('stop','■ STOP');ibtn('dev','DEVICES',0,84);
 c.fillStyle='#F1F3F7';c.fillRect(0,116,84,514);c.fillStyle='#E7ECF3';c.fillRect(84,116,236,514);c.fillStyle='#fff';c.fillRect(320,116,540,514);c.fillStyle='#E9EDF3';for(var x=340;x<860;x+=26)for(var y=136;y<630;y+=26)c.fillRect(x,y,2,2);
 RAIL.forEach(function(k){var yy=ry(k);if(k===s.drawer)M.rr(c,5,yy-32,74,64,8,'#fff',M.O,2);c.beginPath();c.arc(42,yy-8,14,0,7);c.fillStyle=RC[k];c.fill();M.text(c,k,42,yy+19,12.5,M.K,'center',600)});
 M.text(c,s.drawer,98,140,18,M.K,'left',800);c.save();c.beginPath();c.rect(84,116,236,514);c.clip();DR[s.drawer].forEach(function(b,k){M.block(c,96,sy(0,k)-14,b,12.5)});c.restore();
 M.prog(c,WX,WY,s.prog,Z,s.hi);
 build(s,t);
 if(s.dl){M.rr(c,860,124,250,40,8,M.N);M.rr(c,870,150,230*s.dl,6,3,'#7CFF8A');M.text(c,'Downloading…',985,139,15,'#fff','center',700)}else if(s.done){M.rr(c,860,124,250,40,8,M.G);M.text(c,'✓ Downloaded',985,145,16,'#fff','center',700)}
 if(s.msg){var L=s.msg;M.rr(c,355,L.length>1?512:530,470,L.length>1?90:62,14,'#FFF3EA',M.O,3);M.text(c,L[0],590,L.length>1?541:562,22,M.O,'center',800);if(L[1])M.text(c,L[1],590,575,20,M.K,'center',600)}
 if(s.menu){M.rr(c,800,120,176,120,10,'#fff','#8a94a3',2);M.text(c,'EXP Brain',888,140,14,M.Y,'center',700);pill('Connect',888,172,140)}
 if(s.modal==='list'){modal('Select a VEX EXP Brain');[['TEAM_4',1],['TEAM_7'],['TEAM_9']].forEach(function(q,k){M.rr(c,430,240+k*55-0,320,46,8,q[1]&&t%99?'#EAF3FB':'#F4F6F9',q[1]?M.B:'#CBD4E1',2);M.text(c,q[0],590,264+k*55,19,M.N,'center',700)});pill('Connect',590,442,160)}
 if(s.modal==='code'){modal('Radio Connection Code');M.text(c,'Type the code on the Brain',590,265,18,M.Y,'center',600);M.rr(c,490,300,200,62,8,'#fff',M.O,3);M.text(c,s.codeN||'',590,333,34,M.K,'center',800);pill('Submit',590,442,160)}
 if(s.panel){var k=s.panel.k,o=s.panel.o;M.rr(c,800,124,300,300,10,'#fff','#8a94a3',2);c.fillStyle='#2A4A78';c.fillRect(801,125,298,40);M.text(c,{dev:'Devices',type:'Select a device',wire:'3-WIRE',port:'Select a port',done:'Select a port'}[k],820,146,18,'#fff','left',800);
  if(k==='dev'){M.rr(c,820,196,260,52,8,'#EAF3FB',M.B,2);M.text(c,'+ Add a device',950,223,20,M.B,'center',800)}
  if(k==='type')['MOTOR','OPTICAL','3-WIRE'].forEach(function(l,j){M.rr(c,820,210+j*65,260,53,8,'#F4F7FB','#CBD4E1',2);M.text(c,l,950,237+j*65,19,M.N,'center',800)});
  if(k==='wire')[o.type,o.type==='LED'?'BUMPER':'LIMIT'].forEach(function(l,j){M.rr(c,820,210+j*65,260,53,8,'#F4F7FB','#CBD4E1',2);M.text(c,l,950,237+j*65,19,M.N,'center',800)});
  if(k==='port'||k==='done'){var P0=o.wire?'ABCDEFGH'.split(''):['1','2','3','4','5','6','7','8','9','10'];P0.forEach(function(l,n){var on=k==='done'&&n+1===o.port;M.rr(c,812+(n%5)*53,214+Math.floor(n/5)*60,46,48,6,on?M.O:'#F1F3F7',on?M.O:'#CBD4E1',2);M.text(c,l,835+(n%5)*53,239+Math.floor(n/5)*60,19,on?'#fff':M.K,'center',700)});if(k==='done')M.text(c,o.name,820,374,20,M.N,'left',800);pill('Done',1025,374,110,k==='done'?M.B:'#B9C4D4')}}
 if(s.check){c.fillStyle='rgba(250,251,253,.95)';c.fillRect(0,116,W,514);s.check.c.forEach(function(r,k){fade(P(t,s.check.ids[k],0,.4),function(){M.rr(c,200,180+k*125,880,98,14,'#fff','#CFE0F2',3);M.text(c,'✓',255,230+k*125,40,M.G,'center',900);M.text(c,r,305,230+k*125,28,M.N,'left',700)})})}
 if(s.end){c.fillStyle='rgba(250,251,253,.97)';c.fillRect(0,116,W,514);c.save();c.translate(640-M.bw(c,s.prog.reduce(function(a,b){return M.bw(c,b.p,16)>M.bw(c,a.p,16)?b:a},s.prog[0]).p,16)/2,150);M.prog(c,0,0,s.prog,16,-1);c.restore();fade(P(t,s.end.id,.8),function(){M.rr(c,390,545,500,68,16,M.N);M.text(c,s.end.m||'Now do it in myPLTW',640,580,27,'#fff','center',800)})}
 if(!s.check&&!s.end){M.text(c,'Re-created iPad screen for teaching. Yours may look a little different.',590,618,13,M.Y,'center',500);var u=fin(t);if(s.drag){c.save();c.globalAlpha=.92;M.block(c,u[0]-100,u[1]-20,s.drag,Z);c.restore()}var ck=K.some(function(k){return k[3]&&t>=k[0]&&t<k[0]+.3});c.beginPath();c.arc(u[0],u[1],ck?30:21,0,7);c.fillStyle=ck?'rgba(197,90,17,.5)':'rgba(70,80,100,.32)';c.fill();c.strokeStyle='#fff';c.lineWidth=3;c.stroke();c.strokeStyle=ck?M.O:'#4b5568';c.lineWidth=1.5;c.stroke()}
}
