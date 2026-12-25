import './player.js';import * as T from 'three';import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';import {toCreasedNormals} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
var q=function(s,r){return (r||document).querySelector(s)};
function start(el){if(el.dataset.on)return;el.dataset.on=1;var say=q('.asm__say',el),box=q('.asm__view',el);say.textContent='Loading the 3D model…';
 fetch(el.dataset.model).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(D){go(el,box,say,D)}).catch(function(){say.textContent='The 3D model didn’t load. Check your connection, and reload the page.'})}
function go(el,box,say,D){var steps=JSON.parse(q('script[type="application/json"]',el).textContent),R;
 try{R=new T.WebGLRenderer({antialias:true,alpha:true})}catch(e){say.textContent='This device can’t show 3D models. Use the pictures in the build guide.';return}
 R.setPixelRatio(Math.min(2,window.devicePixelRatio||1));box.innerHTML='';box.appendChild(R.domElement);R.domElement.setAttribute('role','img');R.domElement.setAttribute('aria-label','3D model of this build. The steps below describe it in words.');
 var S=new T.Scene(),cam=new T.PerspectiveCamera(32,1.5,.1,200),O=new OrbitControls(cam,R.domElement);O.enablePan=false;O.minDistance=5;O.maxDistance=40;O.enableDamping=true;
 S.add(new T.HemisphereLight(0xffffff,0x8d99ab,2.1));var L=new T.DirectionalLight(0xffffff,2.2);L.position.set(5,8,12);S.add(L);var L2=new T.DirectionalLight(0xffffff,.8);L2.position.set(-8,-3,-9);S.add(L2);
 var G={};Object.keys(D.parts).forEach(function(k){var p=D.parts[k],g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p.v,3));g.setIndex(p.i);var f=g.toNonIndexed();if(D.edge)f=toCreasedNormals(f,.6);else f.computeVertexNormals();G[k]={g:f,e:new T.EdgesGeometry(g,D.edge||28),c:p.c,n:p.n}});
 var spin={},GR=D.groups||{};Object.keys(GR).forEach(function(k){var o=new T.Group();o.position.fromArray(GR[k].o);S.add(o);spin[k]=o});
 var mat=function(t){return new T.Matrix4().set(t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7],t[8],t[9],t[10],t[11],0,0,0,1)};
 var pose=function(x,g,t){var M=mat(t);if(g){var o=GR[g].o;M.premultiply(new T.Matrix4().makeTranslation(-o[0],-o[1],-o[2]))}M.decompose(x.h.position,x.h.quaternion,x.h.scale);x.p=x.h.position.clone();(g?spin[g]:S).add(x.h)};
 var items=D.items.map(function(i){var p=G[i.p],h=new T.Group(),m=new T.Mesh(p.g,new T.MeshStandardMaterial({color:p.c,roughness:.55,metalness:.12})),l=new T.LineSegments(p.e,new T.LineBasicMaterial({color:0x14181f,transparent:true,opacity:.55}));h.add(m);h.add(l);var x={i:i,h:h,m:m,l:l,cur:0};pose(x,i.g,i.t);return x});
 var step=steps.length,ex=0,exT=0,ang=0,on=false,end=false,last=0,pick=null,dirty=true,osc=0,near=0;
 var B=function(k){return q('[data-asm='+k+']',el)};
 var V=D.view,U=JSON.parse(el.dataset.ui||'{}'),base=D.base||0;
 function view(){var d=new T.Vector3().fromArray(V.d).normalize().multiplyScalar(Math.max(V.r,(V.w||V.r)/cam.aspect)/Math.sin(16*Math.PI/180)*.92);O.target.fromArray(V.c);cam.position.copy(O.target).add(d);O.maxDistance=V.r*9;O.minDistance=V.r*.7;dirty=true}
 function shown(i,n){return !i.act&&(i.s<=n)&&!(i.out&&n>i.out)}
 function hotAt(i,n){return n>0&&(i.s===n||i.out===n||i.off===n)&&!(base&&n===1)}
 function show(){var fin=step>=steps.length,n=fin?99:step+1;B('step').textContent=fin?'All done':'Step '+n+' of '+steps.length;say.innerHTML=fin?(end?U.end:U.done):'<b>'+steps[step][0]+'</b> '+steps[step][1];
  items.forEach(function(x){x.h.visible=shown(x.i,n);var hot=!fin&&hotAt(x.i,n);x.l.material.color.set(hot?0xE8730C:0x14181f);x.l.material.opacity=hot?1:.55;x.m.material.emissive.set(x===pick?0x7a3a00:0)});
  B('prev').disabled=step===0;B('next').disabled=fin;B('turn').disabled=!fin;if(B('move'))B('move').disabled=!fin;if(!fin&&on){on=false;B('turn').textContent=U.turn}dirty=true}
 var tv=new T.Vector3();
 function place(){var fin=step>=steps.length,n=fin?99:step+1;items.forEach(function(x){var i=x.i,k=(fin?!i.out:hotAt(i,n))?exT:0;if(i.out&&i.out===n)k=Math.max(k,.0);x.cur+=(k-x.cur)*.16;if(Math.abs(k-x.cur)>.002)dirty=true;else x.cur=k;if(i.q!==undefined)track(x);if(i.cg!==undefined)cargo(x);if(i.act){x.h.visible=fin&&near>.01;x.h.position.copy(x.p).add(tv.fromArray(i.act).multiplyScalar(1-near));return}if(i.lit)x.m.material.color.set(near>.95?0x35e06a:G[i.p].c);var e=i.off===n&&i.e2?i.e2:i.e;x.h.position.copy(x.p).add(tv.set(e[0]*x.cur,e[1]*x.cur,e[2]*x.cur))})}
 /* chain links and riders follow the loop */
 function track(x){var P=D.path,r=P.r,X=P.x,A=Math.PI*r,L=4*X+2*A,s=x.i.q+ang*r,t=0,px,py;s=(s%L+L)%L;if(s<2*X){px=-X+s;py=r}else if((s-=2*X)<A){t=-s/r;px=X+r*Math.sin(s/r);py=r*Math.cos(s/r)}else if((s-=A)<2*X){t=-Math.PI;px=X-s;py=-r}else{s-=2*X;t=-Math.PI-s/r;px=-X-r*Math.sin(s/r);py=-r*Math.cos(s/r)}x.h.rotation.set(0,0,t);x.p.set(px,py,x.p.z)}
 /* cubes: ride the top of the chain, tip over the end, slide down the ramp, and rest. Same steps as cargo() in builds.py */
 function cargo(x){var C=D.cargo,X=C.X,r=C.r,R0=r+C.h,A=2*X-C.s0,u=((x.i.cg+ang*r)%C.cyc+C.cyc)%C.cyc,px,py,t=0,k=1,w=u-A,q;if(w<0){px=-X+C.s0+u;py=R0;k=Math.min(1,u/.35)}else if(w/r<C.th){t=-w/r;px=X-R0*Math.sin(t);py=R0*Math.cos(t)}else{q=Math.min(1,(w-C.th*r)/C.fall);px=X+R0*Math.sin(C.th);py=R0*Math.cos(C.th);px+=(C.x2-px)*q;py+=(C.y2-py)*(.45*q+.55*q*q);t=-C.th+(C.th-Math.PI/2)*Math.min(1,q*1.15);k=Math.max(0,Math.min(1,(C.cyc-C.gone-u)/.5))}x.h.rotation.set(0,0,t);x.h.scale.setScalar(Math.max(.001,k));x.p.set(px,py,x.p.z)}
 var ax=new T.Vector3();
 function rot(){Object.keys(GR).forEach(function(k){var g=GR[k],a=ang*g.r;if(g.uj){a=Math.atan2(Math.sin(ang)*1,Math.cos(ang)*g.uj)}if(g.lift){var n=g.lift.length,f=((ang/6.283185*n)%n+n)%n,i=Math.floor(f),v=g.lift[i],w=g.lift[(i+1)%n];spin[k].position.y=g.o[1]+v+(w-v)*(f-i);return}spin[k].quaternion.setFromAxisAngle(ax.fromArray(g.a),a)})}
 function setEnd(v){end=v;items.forEach(function(x){if(!x.i.mv)return;pose(x,v?D.alt.g:x.i.g,v?x.i.t2:x.i.t)});B('move').textContent=v?U.moveb:U.move;show()}
 function size(){var w=box.clientWidth;if(!w)return;var h=Math.round(Math.max(290,Math.min(460,w*.66)));R.setSize(w,h);cam.aspect=w/h;cam.updateProjectionMatrix();dirty=true}
 B('prev').onclick=function(){step=Math.max(0,step-1);ex1(base&&step===0?0:1);show()};B('next').onclick=function(){step=Math.min(steps.length,step+1);ex1(step<steps.length&&!(base&&step===0)?1:0);show()};B('first').onclick=function(){step=0;ex1(base?0:1);if(end)setEnd(false);show()};
 function ex1(v){exT=v;B('ex').value=v*100;dirty=true}
 B('ex').oninput=function(){exT=this.value/100;dirty=true};
 B('turn').onclick=function(){on=!on;this.textContent=on?'Stop':U.turn;last=performance.now();if(on)ex1(0);dirty=true};
 if(B('move'))B('move').onclick=function(){setEnd(!end)};B('home').onclick=view;
 var dn=null,ray=new T.Raycaster();R.domElement.addEventListener('pointerdown',function(e){dn=[e.clientX,e.clientY]});R.domElement.addEventListener('pointerup',function(e){if(!dn||Math.hypot(e.clientX-dn[0],e.clientY-dn[1])>6)return;var r=R.domElement.getBoundingClientRect();ray.setFromCamera(new T.Vector2((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2),cam);var h=ray.intersectObjects(items.filter(function(x){return x.h.visible}).map(function(x){return x.m}))[0];pick=h?items.filter(function(x){return x.m===h.object})[0]:null;show();B('part').textContent=pick?'You tapped: '+G[pick.i.p].n:'Tap a part to see its name.'});
 O.addEventListener('change',function(){dirty=true});new ResizeObserver(size).observe(box);size();view();rot();show();
 var seen=true;new IntersectionObserver(function(e){seen=e[0].isIntersecting;last=performance.now()}).observe(box);
 (function f(n){requestAnimationFrame(f);if(!seen)return;O.update();var dt=Math.min(.05,(n-last)/1000);if(D.near&&near!==(on?1:0)){near=on?Math.min(1,near+dt*1.1):Math.max(0,near-dt*1.6);if(!on)last=n;dirty=true}if(on&&D.near&&near<1)last=n;else if(on){osc+=dt;ang+=U.dir*dt*1.1*(end?D.alt.k:1)*(D.osc&&Math.floor(osc/D.osc)%2?-1:1);last=n;rot();dirty=true}if(dirty){dirty=false;place();R.render(S,cam)}})(performance.now());
 el.asm={items:items,cam:cam,spin:spin,ang:function(){return ang},set:function(a){ang=a;rot();dirty=true}}}
var io=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){io.unobserve(x.target);start(x.target)}})},{rootMargin:'300px'});
document.querySelectorAll('.asm').forEach(function(e){io.observe(e)});
