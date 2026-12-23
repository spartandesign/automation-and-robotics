/* mech.js: shared drawing for the page animations and the narrated videos */
var M=(function(){
var N='#1F3864',B='#2E75B6',O='#C55A11',G='#3F6B2A',K='#1A1A1A',Y='#5B6470',F='Inter,"Segoe UI",Arial,sans-serif',m={N:N,B:B,O:O,G:G,K:K,Y:Y};
m.text=function(c,s,x,y,z,col,al,w){c.font=(w||400)+' '+z+'px '+F;c.fillStyle=col||K;c.textAlign=al||'left';c.textBaseline='middle';c.fillText(s,x,y);return c.measureText(s).width};
m.rr=function(c,x,y,w,h,r,f,s,lw){c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=lw||2;c.stroke()}};
m.line=function(c,p,s,w,d){c.beginPath();c.setLineDash(d||[]);c.moveTo(p[0][0],p[0][1]);for(var i=1;i<p.length;i++)c.lineTo(p[i][0],p[i][1]);c.strokeStyle=s;c.lineWidth=w;c.lineJoin='round';c.lineCap='round';c.stroke();c.setLineDash([])};
m.arrow=function(c,x1,y1,x2,y2,s,w){m.line(c,[[x1,y1],[x2,y2]],s,w);var a=Math.atan2(y2-y1,x2-x1),q=w*3.2;c.beginPath();c.moveTo(x2+q*.6*Math.cos(a),y2+q*.6*Math.sin(a));c.lineTo(x2-q*Math.cos(a-.5),y2-q*Math.sin(a-.5));c.lineTo(x2-q*Math.cos(a+.5),y2-q*Math.sin(a+.5));c.fillStyle=s;c.fill()};
/* gear: real teeth, pitch radius r, n teeth, angle a (radians) */
m.gear=function(c,x,y,r,n,a,col,fill){var h=Math.PI*r/n*.62,p=2*Math.PI/n;c.save();c.translate(x,y);c.rotate(a);c.beginPath();for(var k=0;k<n;k++){[[-.29,r-h],[-.15,r+h*.85],[.15,r+h*.85],[.29,r-h]].forEach(function(q,i){var t=(k+q[0])*p,X=q[1]*Math.cos(t),Z=q[1]*Math.sin(t);k||i?c.lineTo(X,Z):c.moveTo(X,Z)})}c.closePath();c.fillStyle=col;c.fill();
 c.beginPath();c.arc(0,0,r*.74,0,7);c.fillStyle=fill||'#fff';c.fill();m.line(c,[[0,0],[0,-r*.62]],col,Math.max(3,r*.07));m.rr(c,-r*.11,-r*.11,r*.22,r*.22,2,col);c.restore()};
/* three equal gears, t = turns of the driving gear */
m.train=function(c,x,y,r,t,lab){var n=20,a=t*2*Math.PI,cs=[[O,'#FBE5D6'],[Y,'#E3E8EF'],[N,'#D9E1EE']],o=[0,Math.PI/n,0];for(var i=0;i<3;i++)m.gear(c,x+i*2*r,y,r,n,(i%2?-1:1)*a+o[i],cs[i][0],cs[i][1]);if(lab)['Driving gear','Idler gear','Driven gear'].forEach(function(s,i){m.text(c,s,x+i*2*r,y+r*1.2+24,Math.max(15,r*.24),cs[i][0],'center',700)})};
m.motor=function(c,x,y,w,on){m.rr(c,x,y,w,w*.8,8,N);m.rr(c,x+w*.12,y+w*.12,w*.76,w*.1,3,'#3d5a8c');m.text(c,'Motor',x+w/2,y+w*.46,w*.19,'#fff','center',700);c.beginPath();c.arc(x+w*.86,y+w*.66,w*.05,0,7);c.fillStyle=on?'#5fe36f':'#7788a6';c.fill()};
m.brain=function(c,x,y,w,o){o=o||{};var h=w*.6;m.rr(c,x,y,w,h,w*.05,'#dfe4ec',N,3);m.rr(c,x+w*.24,y+h*.2,w*.52,h*.5,6,N);(o.screen||['EXP Brain']).forEach(function(s,i){m.text(c,s,x+w*.5,y+h*.45+(i-((o.screen||[1]).length-1)/2)*w*.085,w*.066,'#fff','center',600)});
 for(var i=0;i<10;i++){var X=i<5?x+w*.035:x+w*.865,Z=y+h*(.1+.165*(i%5)),on=o.port===i+1;m.rr(c,X,Z,w*.1,h*.13,3,on?O:'#fff',on?O:N,1.5);m.text(c,String(i+1),X+w*.05,Z+h*.07,w*.05,on?'#fff':K,'center',700)}
 for(i=0;i<8;i++){var on3=o.wire==='ABCDEFGH'[i];m.rr(c,x+w*(.2+.076*i),y+h*.82,w*.062,h*.12,3,on3?O:'#fff',O,1.5);m.text(c,'ABCDEFGH'[i],x+w*(.231+.076*i),y+h*.885,w*.042,on3?'#fff':K,'center',700)}};
/* blocks styled after VEXcode: hat (events) and stack blocks. parts: 'text', {v:'menu'}, {n:'number'} */
var C={ev:['#FFD21E','#D9A800'],mo:['#A5B4FC','#7C8BE0'],lo:['#FFB43B','#D98A0B'],se:['#6ECBCB','#3E9E9E'],cm:['#E8EAED','#B9BEC6']};
m.bw=function(c,p,z){c.font='600 '+z+'px '+F;return p.reduce(function(w,q){var s=q.v?q.v+' ▾':q.n!==undefined?q.n:q;return w+c.measureText(s).width+(q.v||q.n!==undefined?z*1.3:0)+z*.55},z*1.1)};
m.block=function(c,x,y,b,z,hi){z=z||18;var h=z*2.3,w=Math.max(m.bw(c,b.p,z),z*6),k=C[b.k],hat=b.k==='ev';c.beginPath();
 if(hat){c.moveTo(x,y+h);c.lineTo(x,y+z*.5);c.bezierCurveTo(x+z*1.5,y-z*.7,x+z*3.5,y-z*.7,x+z*5,y+z*.35);c.lineTo(x+w-6,y+z*.35);c.arcTo(x+w,y+z*.35,x+w,y+z,6)}
 else{c.moveTo(x,y+h);c.lineTo(x,y+4);c.arcTo(x,y,x+4,y,4);c.lineTo(x+z*.8,y);c.lineTo(x+z*1.1,y+z*.28);c.lineTo(x+z*1.8,y+z*.28);c.lineTo(x+z*2.1,y);c.lineTo(x+w-5,y);c.arcTo(x+w,y,x+w,y+5,5)}
 c.lineTo(x+w,y+h);c.lineTo(x+z*2.1,y+h);c.lineTo(x+z*1.8,y+h+z*.28);c.lineTo(x+z*1.1,y+h+z*.28);c.lineTo(x+z*.8,y+h);c.closePath();c.fillStyle=k[0];c.fill();c.strokeStyle=hi?O:k[1];c.lineWidth=hi?4:1.5;c.stroke();
 var X=x+z*.75,Y0=y+h/2+(hat?z*.2:z*.08);b.p.forEach(function(q){var s=q.v?q.v+' ▾':q.n!==undefined?q.n:q;c.font='600 '+z+'px '+F;var tw=c.measureText(s).width;if(q.v||q.n!==undefined){m.rr(c,X,Y0-z*.78,tw+z*1.1,z*1.56,q.n!==undefined?z*.78:4,q.n!==undefined?'#fff':'rgba(255,255,255,.42)',q.hot?O:k[1],q.hot?3:1);m.text(c,s,X+z*.55,Y0,z,'#1b2333','left',600);X+=tw+z*1.1+z*.55}else{m.text(c,s,X,Y0,z,'#1b2333','left',600);X+=tw+z*.55}});return h};
m.stack=function(c,x,y,bs,z,hi){bs.forEach(function(b,i){y+=m.block(c,x+(b.i||0)*z*1.1,y,b,z,hi===i)})};
m.BL={start:{k:'ev',p:['when started']},spin:{k:'mo',p:['spin',{v:'FirstMotor'},{v:'forward'}]},stop:{k:'mo',p:['stop',{v:'FirstMotor'}]},wait:function(n,hot){return{k:'lo',p:['wait',{n:String(n),hot:hot},'seconds']}}};
return m})();
if(typeof module!=='undefined')module.exports=M;
