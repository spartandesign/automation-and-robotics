(function(){
var $=function(i){return document.getElementById(i)},still=matchMedia('(prefers-reduced-motion:reduce)').matches;
var sp=[].slice.call(document.querySelectorAll('.spin')),ch=document.querySelector('.chain'),cam=document.querySelector('.cam');
function draw(t){sp.forEach(function(g){g.setAttribute('transform','rotate('+(t*6*g.dataset.rpm%360)+')')});
 if(ch)ch.setAttribute('stroke-dashoffset',-(t*7*6*Math.PI/180*47.6)%16);
 if(cam){var a=t*60*Math.PI/180,x=28*Math.sin(a),y=-28*Math.cos(a);cam.querySelector('.fol').setAttribute('transform','translate(0,'+(190+y-Math.sqrt(58*58-x*x)-108)+')')}}
draw(0);
if(!still&&(sp.length||ch)){var s=null;requestAnimationFrame(function f(n){s=s||n;draw((n-s)/1000);requestAnimationFrame(f)})}
if($('calc')){var T=[12,24,36,48,60,72],a=$('g1'),b=$('g2');T.forEach(function(n){a.add(new Option(n,n));b.add(new Option(n,n))});a.value=24;b.value=48;
 var gcd=function(x,y){return y?gcd(y,x%y):x},go=function(){var d=+a.value,v=+b.value,g=gcd(v,d);$('gout').innerHTML='<b>'+v+' : '+d+' = '+v/g+' : '+d/g+'</b><br>If the driving gear turns 100 times a minute, the driven gear turns about '+Math.round(100*d/v)+' times.<br>Speed: '+(v>d?'slower':v<d?'faster':'the same')+'. Torque: '+(v>d?'more':v<d?'less':'the same')+'.'};a.onchange=b.onchange=go;go()}
if($('door')){var D=$('door'),sc=D.querySelector('.scene'),hand=false,on=false,tm,cl;
 var step=function(){sc.classList.toggle('open',hand);sc.classList.toggle('lit',hand)};
 $('hand').onclick=function(){hand=!hand;this.setAttribute('aria-pressed',hand);this.textContent=hand?'Take the hand away':'Put a hand in front';if(!on){$('msg').textContent='The program isn’t running. Press Run.';return}
  if($('fv').checked){step();$('msg').textContent=hand?'The loop checked again and saw the hand. Door opens.':'The loop checked again. Nothing there, so the door closes.'}else $('msg').textContent='Nothing changes. The program already checked once and finished.'};
 $('run').onclick=function(){on=true;step();$('msg').textContent=$('fv').checked?'Running. The sensor is checked again and again.':(hand?'Checked once: saw a hand. Now the program is over.':'Checked once: saw nothing. Now the program is over.')};
 $('fv').onchange=function(){on=false;sc.classList.remove('open','lit');$('msg').textContent='Press Run to start.'}}
if($('hr')){var h=$('hr'),f=function(){var v=+h.value;$('hv').textContent=v;$('needle').setAttribute('transform','rotate('+v+' 150 150)');$('hn').textContent='This looks '+(v<20||v>=340?'red':v<45?'orange':v<70?'yellow':v<165?'green':v<200?'blue-green':v<260?'blue':v<300?'purple':'pink')+'.'};h.oninput=f;f()}
/* 1.2: motor and gear train */
if($('gt')){var gc=$('gt').getContext('2d'),gon=false,dir=1,slow=false,ang=0,last=0;
 var gd=function(){gc.clearRect(0,0,760,330);M.motor(gc,18,88,130,gon);M.line(gc,[[148,140],[262,140]],'#8a94a3',12);M.train(gc,262,140,92,ang);['Driving','Idler','Driven'].forEach(function(s,i){M.text(gc,s,262+i*184,275,25,[M.O,M.Y,M.N][i],'center',700);M.text(gc,gon?((i%2?-dir:dir)>0?'↻ clockwise':'↺ counter'):'stopped',262+i*184,308,20,M.Y,'center')})};
 var gl=function(n){if(!gon)return;ang+=dir*(slow?.08:.35)*Math.min(.05,(n-last)/1000);last=n;gd();requestAnimationFrame(gl)};
 $('gtgo').onclick=function(){gon=!gon;this.textContent=gon?'Stop the motor':'Start the motor';$('gtsay').textContent=gon?'The driving and driven gears turn the same way. The idler turns the other way.':'Stopped. Press Start to go again.';gd();if(gon){last=performance.now();requestAnimationFrame(gl)}};
 $('gtrev').onclick=function(){dir=-dir;$('gtsay').textContent='Motor direction: '+(dir>0?'forward':'reverse')+'. Every gear switches.';gd()};
 $('gtslow').onclick=function(){slow=!slow;this.setAttribute('aria-pressed',slow);this.textContent=slow?'Normal speed':'Slow motion'};gd()}
/* 1.2: wait block */
if($('wt')){var wc=$('wt').getContext('2d'),wa=0,wrun=0;
 var wd=function(el,hi,w){wc.clearRect(0,0,760,380);var b=[M.BL.start,M.BL.spin];if(w)b.push(M.BL.wait(w));b.push(M.BL.stop);M.stack(wc,14,24,b,19,hi);M.motor(wc,395,62,90,hi>=0&&el>0&&w>0);M.line(wc,[[485,98],[535,98]],'#8a94a3',10);M.train(wc,535,98,40,wa);M.text(wc,'Motor time',395,232,24,M.Y,'left',700);M.rr(wc,395,258,345,26,13,'#E3E8EF');var m=w?Math.min(el,w):0;if(el>0||hi>=0)M.rr(wc,395,258,Math.max(4,345*m/10),26,13,w?M.G:'#B42318');M.text(wc,hi<0&&!el?'not run yet':w?m.toFixed(1)+' seconds':'almost zero',395,315,26,w?M.G:'#B42318','left',800)};
 var W0=function(){return +$('wts').value};
 $('wts').onchange=function(){wrun++;wa=0;$('wtsay').textContent='Predict what the motor will do. Then press Run.';wd(0,-1,W0())};
 $('wtgo').onclick=function(){var me=++wrun,w=W0(),t0=performance.now();$('wtsay').textContent=w?'Running…':'Spin and stop ran almost together, so the motor never got going.';if(!w){wd(.01,2,0);setTimeout(function(){if(me===wrun)wd(.01,-1,0)},700);return}
  requestAnimationFrame(function f(){if(me!==wrun)return;var e=(performance.now()-t0)/1000;wa=Math.min(e,w)*.35;if(e<.15)wd(0,1,w);else if(e<w)wd(e,2,w);else{wd(w,-1,w);$('wtsay').textContent='The motor ran for '+w+(w===1?' second':' seconds')+'. Then the stop block ran.';return}requestAnimationFrame(f)})};wd(0,-1,W0())}
/* input or output */
if($('io')){var rs=[].slice.call(document.querySelectorAll('.io__r'));rs.forEach(function(r){r.querySelectorAll('button').forEach(function(b){b.onclick=function(){var ok=b.dataset.v===r.dataset.a;r.dataset.ok=ok?1:0;r.querySelectorAll('button').forEach(function(q){q.classList.remove('ok','no')});b.classList.add(ok?'ok':'no');var n=rs.filter(function(q){return q.dataset.ok==='1'}).length;$('iosay').textContent=(ok?'Yes. ':'Not quite. Does it bring information in, or make something happen? ')+n+' of 5 correct'}})})}
})();
