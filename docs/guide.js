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
})();
