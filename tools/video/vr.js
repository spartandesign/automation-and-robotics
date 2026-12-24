/* VEXcode VR screencasts: real screens (vr/), a finger, and a robot that follows the path we recorded. */
var SC=SPEC.scenes,I={},Q=.742,AX=8,AY=68,ready=Promise.all(Object.keys(SPEC.img).map(function(k){return new Promise(function(r){var i=new Image();i.onload=r;i.src=SPEC.img[k];I[k]=i})}));
var ops=SPEC.ops.map(function(o){return Object.assign({},o,{t:at[o.id].start+(o.o||0)})}).sort(function(a,b){return a.t-b.t}),DL=1.5;
var K=[[0,700,420,0]],kf=function(t,x,y,d){K.push([t,x,y,d])};
ops.forEach(function(o){if(o.op==='tap'){kf(o.t-.15,o.x,o.y);kf(o.t,o.x,o.y,1);kf(o.t+.3,o.x,o.y)}if(o.op==='drag'){kf(o.t,o.a[0],o.a[1]);kf(o.t+.25,o.a[0],o.a[1],1);kf(o.t+DL-.15,o.b[0],o.b[1]);kf(o.t+DL,o.b[0],o.b[1])}if(o.op==='swipe'){kf(o.t,590,600,1);kf(o.t+.8,590,250);kf(o.t+1.1,590,560)}});
K.sort(function(a,b){return a[0]-b[0]});
function fin(t){var a=K[0],b=null;for(var i=0;i<K.length;i++){if(K[i][0]<=t)a=K[i];else{b=K[i];break}}if(!b)return[a[1],a[2]];var s=Math.max(a[0],b[0]-.8),p=E((t-s)/(b[0]-s||1));return[a[1]+(b[1]-a[1])*p,a[2]+(b[2]-a[2])*p]}
/* robot: 31.1 px = 200 mm, 82 px a second, a quarter turn takes half a second */
var V=82,SD=93.3,TS=SD/V,TT=.5;
function robot(kind,e){var x=0,y=0,r=0;if(kind==='until'){y=-Math.min(277,V*e)}else{var n=kind==='square'?4:1;for(var k=0;k<n&&e>0;k++){var d=Math.min(SD,V*e),q=k*Math.PI/2;x+=Math.sin(q)*d;y-=Math.cos(q)*d;e-=TS;if(e>0)r=q+E(e/TT)*Math.PI/2;else r=q;e-=TT}}return[x,y,r]}
var RUN={once:[670,643,570,646],square:[676,685,576,688],until:[676,685,576,688]};
function screen(t){var n=SPEC.first,run=null,old=null;ops.forEach(function(o){if(o.t+(o.op==='drag'?DL:0)>t)return;if(o.op==='img'||o.op==='drag'&&o.n){n=o.n;run=null}if(o.op==='run'){run=o;n=o.n}});
 c.drawImage(I[n],0,0);if(run){var e=t-run.t,B=RUN[run.k],p=robot(run.k,e-.3);c.save();c.globalCompositeOperation='multiply';c.translate(B[0]+p[0],B[1]+p[1]);c.rotate(p[2]);c.drawImage(I.bot,-13.5,-13);c.restore();var s=Math.max(0,e-.3),z=Math.floor(s*10);c.fillStyle='#D3D3D3';c.fillRect(B[2]-4,B[3]-11,72,23);M.text(c,'00:'+String(Math.floor(z/10)).padStart(2,'0')+':'+z%10,B[2]+31,B[3]+1,20,'#222','center',500)}}
function ring(r,a){c.save();c.globalAlpha=a;c.strokeStyle='#fff';c.lineWidth=9;c.beginPath();c.roundRect(r[0]-4,r[1]-4,r[2]+8,r[3]+8,10);c.stroke();c.strokeStyle=M.O;c.lineWidth=5;c.stroke();c.restore()}
function lines(s,z,mw,w){c.font=w+' '+z+'px Inter,Arial';var L=[],l='';s.split(' ').forEach(function(q){var n=l?l+' '+q:q;if(c.measureText(n).width>mw&&l){L.push(l);l=q}else l=n});L.push(l);return L}
function side(t){var o=ops.filter(function(q){return q.op==='note'&&q.t<=t}).pop();c.fillStyle='#EEF2F8';c.fillRect(892,66,388,564);if(!o)return;fade(P(t,o.id,o.o||0,.4),function(){var y=120;if(o.k){M.rr(c,916,96,Math.max(90,26+o.k.length*11),34,17,M.O);M.text(c,o.k,930,114,16,'#fff','left',800);y=170}lines(o.b,31,330,800).forEach(function(s){M.text(c,s,916,y,31,M.N,'left',800);y+=41});y+=12;(o.s||[]).forEach(function(x){lines(x,22,330,500).forEach(function(s){M.text(c,s,916,y,22,M.K,'left',500);y+=31});y+=12})})}
/* camera: the whole screen, the blocks, or the robot */
var CAM={out:[0,0,1],code:[0,60,1.4],playA:[337,132,1.4],playB:[337,174,1.4]};
function cam(t){var v=CAM.out.slice();ops.forEach(function(o){if(o.op!=='zoom'||t<o.t)return;var p=E((t-o.t)/.7),g=CAM[o.k];v=v.map(function(x,i){return x+(g[i]-x)*p})});return v}
function draw(t){var i=0;SC.forEach(function(q,k){if(t>=at[q.ids[0]].start-.05)i=k});head(SPEC.tag,SC[i].h,i,SC.length);side(t);
 c.save();c.beginPath();c.rect(AX,AY,1180*Q,760*Q-4);c.clip();c.translate(AX,AY);var cm=cam(t);c.scale(Q*cm[2],Q*cm[2]);c.translate(-cm[0],-cm[1]);screen(t);
 ops.forEach(function(o){var e=t-o.t;if(o.op==='ring'&&e>0&&e<o.len)ring(o.r,Math.min(1,e*4,(o.len-e)*4));if(o.op==='drag'&&e>.25&&e<DL){var u=fin(t),g=o.crop;c.save();c.globalAlpha=.92;c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=14;c.drawImage(I[o.src],g[0],g[1],g[2],g[3],u[0]-(o.a[0]-g[0]),u[1]-(o.a[1]-g[1]),g[2],g[3]);c.restore()}});
 var u=fin(t),d=K.some(function(k){return k[3]&&t>=k[0]&&t<k[0]+.3});c.beginPath();c.arc(u[0],u[1],d?32:22,0,7);c.fillStyle=d?'rgba(197,90,17,.5)':'rgba(70,80,100,.32)';c.fill();c.strokeStyle='#fff';c.lineWidth=3;c.stroke();c.strokeStyle=d?M.O:'#4b5568';c.lineWidth=1.5;c.stroke();c.restore();
 ops.forEach(function(o){if(o.op==='card'&&t>=o.t&&t<(o.till?at[o.till]&&at[o.till].start:1e9)){c.fillStyle='rgba(250,251,253,.97)';c.fillRect(0,66,W,564);o.L.forEach(function(x,k){fade(E((t-o.t-k*(o.gap||.5))/.4),function(){M.rr(c,180,130+k*118,920,96,14,'#fff','#CFE0F2',3);M.text(c,x[0],235,179+k*118,36,M.O,'center',900);lines(x[1],27,780,700).forEach(function(s,j,A){M.text(c,s,285,179+k*118+(j-(A.length-1)/2)*32,27,M.N,'left',700)})})})}});
}
window.frame=function(t){var z=1.5;if(cv.width!==1920){cv.width=1920;cv.height=1080}c.setTransform(z,0,0,z,0,0);c.imageSmoothingQuality='high';draw(t);cap(t);return cv.toDataURL('image/jpeg',.93)};
