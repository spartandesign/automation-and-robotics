import * as T from 'three';import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';
var q=function(s,r){return (r||document).querySelector(s)};
function start(el){if(el.dataset.on)return;el.dataset.on=1;var say=q('.asm__say',el),box=q('.asm__view',el);say.textContent='Loading the 3D model…';
 fetch(el.dataset.model).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(D){go(el,box,say,D)}).catch(function(){say.textContent='The 3D model didn’t load. Check your connection, and reload the page.'})}
function go(el,box,say,D){var steps=JSON.parse(q('script[type="application/json"]',el).textContent),R;
 try{R=new T.WebGLRenderer({antialias:true,alpha:true})}catch(e){say.textContent='This device can’t show 3D models. Use the build guide in myPLTW.';return}
 R.setPixelRatio(Math.min(2,window.devicePixelRatio||1));box.innerHTML='';box.appendChild(R.domElement);R.domElement.setAttribute('role','img');R.domElement.setAttribute('aria-label','3D model of the gear train. The steps below describe it in words.');
 var S=new T.Scene(),cam=new T.PerspectiveCamera(32,1.5,.1,200),O=new OrbitControls(cam,R.domElement);O.enablePan=false;O.minDistance=5;O.maxDistance=40;O.enableDamping=true;
 S.add(new T.HemisphereLight(0xffffff,0x8d99ab,2.1));var L=new T.DirectionalLight(0xffffff,2.2);L.position.set(5,8,12);S.add(L);var L2=new T.DirectionalLight(0xffffff,.8);L2.position.set(-8,-3,-9);S.add(L2);
 var G={};Object.keys(D.parts).forEach(function(k){var p=D.parts[k],g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p.v,3));g.setIndex(p.i);var f=g.toNonIndexed();f.computeVertexNormals();G[k]={g:f,e:new T.EdgesGeometry(g,28),c:p.c,n:p.n}});
 var spin={};['m','l','r'].forEach(function(k){var o=new T.Group();o.position.set(D.ax[k][0],D.ax[k][1],0);S.add(o);spin[k]=o});
 var items=D.items.map(function(i){var p=G[i.p],h=new T.Group(),m=new T.Mesh(p.g,new T.MeshStandardMaterial({color:p.c,roughness:.55,metalness:.12})),l=new T.LineSegments(p.e,new T.LineBasicMaterial({color:0x14181f,transparent:true,opacity:.55})),t=i.t,M=new T.Matrix4().set(t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7],t[8],t[9],t[10],t[11],0,0,0,1);
  if(i.g){M.premultiply(new T.Matrix4().makeTranslation(-D.ax[i.g][0],-D.ax[i.g][1],0))}h.matrixAutoUpdate=true;M.decompose(h.position,h.quaternion,h.scale);h.add(m);h.add(l);m.userData=i;(i.g?spin[i.g]:S).add(h);return{i:i,h:h,m:m,l:l,z:h.position.z,cur:0,vis:0}});
 var step=steps.length,ex=0,exT=0,ang=0,on=false,end=false,last=0,pick=null,dirty=true;
 var B=function(k){return q('[data-asm='+k+']',el)};
 function view(){cam.position.set(-7.5,5.2,14).multiplyScalar(box.clientWidth<520?1.22:.7);O.target.set(0,0,.3);dirty=true}
 function show(){var a=step>steps.length-1?null:step;B('step').textContent=step>=steps.length?'All done':'Step '+(step+1)+' of '+steps.length;say.innerHTML=step>=steps.length?(end?'<b>Crank on the end gear.</b> The middle gear is now an idler. The far gear turns the <b>same</b> way as the crank.':'<b>Crank on the middle gear.</b> Both end gears are outputs. They turn <b>opposite</b> to the crank.'):'<b>'+steps[step][0]+'</b> '+steps[step][1];
  items.forEach(function(x){var s=x.i.s-1;x.h.visible=s<=Math.min(step,99);var hot=s===a;x.l.material.color.set(hot?0xE8730C:0x14181f);x.l.material.opacity=hot?1:.55;x.m.material.emissive.set(x===pick?0x7a3a00:0)});
  B('prev').disabled=step===0;B('next').disabled=step>=steps.length;B('turn').disabled=step<steps.length;B('move').disabled=step<steps.length;if(step<steps.length&&on){on=false;B('turn').textContent='Turn the crank'}dirty=true}
 function place(){var a=step<steps.length?step:-1;items.forEach(function(x){var s=x.i.s-1,k=a<0?exT:(s===a?exT:0);x.cur+=(k-x.cur)*.16;x.h.position.z=x.z+x.i.e*x.cur*.55;if(Math.abs(k-x.cur)>.002)dirty=true})}
 function rot(){var m=ang;spin.m.rotation.z=m;spin.l.rotation.z=D.ph.l-D.ratio*m;spin.r.rotation.z=D.ph.r-D.ratio*m}

 function setEnd(v){end=v;items.forEach(function(x){if(!x.i.mv)return;(v?spin.r:spin.m).add(x.h)});B('move').textContent=v?'Move the crank to the middle':'Move the crank to an end gear';show()}
 function size(){var w=box.clientWidth,h=Math.round(Math.max(290,Math.min(460,w*.66)));R.setSize(w,h);cam.aspect=w/h;cam.updateProjectionMatrix();dirty=true}
 B('prev').onclick=function(){step=Math.max(0,step-1);ex1(1);show()};B('next').onclick=function(){step=Math.min(steps.length,step+1);ex1(step<steps.length?1:0);show()};B('first').onclick=function(){step=0;ex1(1);if(end)setEnd(false);show()};
 function ex1(v){exT=v;B('ex').value=v*100;dirty=true}
 B('ex').oninput=function(){exT=this.value/100;dirty=true};
 B('turn').onclick=function(){on=!on;this.textContent=on?'Stop':'Turn the crank';if(on){ex1(0);last=performance.now()}dirty=true};
 B('move').onclick=function(){setEnd(!end)};B('home').onclick=view;
 var dn=null,ray=new T.Raycaster();R.domElement.addEventListener('pointerdown',function(e){dn=[e.clientX,e.clientY]});R.domElement.addEventListener('pointerup',function(e){if(!dn||Math.hypot(e.clientX-dn[0],e.clientY-dn[1])>6)return;var r=R.domElement.getBoundingClientRect();ray.setFromCamera(new T.Vector2((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2),cam);var h=ray.intersectObjects(items.filter(function(x){return x.h.visible}).map(function(x){return x.m}))[0];pick=h?items.filter(function(x){return x.m===h.object})[0]:null;show();B('part').textContent=pick?'You tapped: '+G[pick.i.p].n:'Tap a part to see its name.'});
 O.addEventListener('change',function(){dirty=true});new ResizeObserver(size).observe(box);size();view();rot();show();
 var seen=true;new IntersectionObserver(function(e){seen=e[0].isIntersecting;last=performance.now()}).observe(box);
 (function f(n){requestAnimationFrame(f);if(!seen)return;O.update();if(on){ang-=Math.min(.05,(n-last)/1000)*1.1*(end?-1/D.ratio:1);last=n;rot();dirty=true}if(dirty){dirty=false;place();R.render(S,cam)}})(performance.now());
 el.asm={items:items,cam:cam,spin:spin}}
var io=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){io.unobserve(x.target);start(x.target)}})},{rootMargin:'300px'});
document.querySelectorAll('.asm').forEach(function(e){io.observe(e)});
