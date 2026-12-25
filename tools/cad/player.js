/* Animated build guide. Plays one build step at a time: parts slide in, screws and nuts turn, the camera moves. */
import * as T from 'three';import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js';import {toCreasedNormals} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const q=(s,r)=>(r||document).querySelector(s),ez=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2,cl=x=>Math.max(0,Math.min(1,x)),calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
function start(el){const say=q('.bg__t',el);fetch(el.dataset.model).then(r=>{if(!r.ok)throw 0;return r.json()}).then(D=>go(el,D)).catch(e=>{console.error(e);q('.bg__view',el).textContent='The animation didn’t load. Use the pictures below.'})}
function go(el,D){
 const steps=JSON.parse(q('script[type="application/json"]',el).textContent),N=steps.length,box=q('.bg__view',el),B=k=>q('[data-bg='+k+']',el);let R;
 try{R=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:!!window.SHOT})}catch(e){box.textContent='This device can’t show the animation. Use the pictures below.';return}
 R.setPixelRatio(window.SHOT?1:Math.min(2,devicePixelRatio||1));box.innerHTML='';box.appendChild(R.domElement);R.domElement.setAttribute('role','img');R.domElement.setAttribute('aria-label','Animation of this build step. The words below describe it.');
 const S=new T.Scene(),cam=new T.PerspectiveCamera(30,1.5,.1,200),O=new OrbitControls(cam,R.domElement);O.enablePan=false;O.minDistance=4;O.maxDistance=50;
 S.add(new T.HemisphereLight(0xffffff,0x8d99ab,2.1));const rig=new T.Group();S.add(rig);[[4,7,10,2.2],[-7,-2,4,.7]].forEach(l=>{const d=new T.DirectionalLight(0xffffff,l[3]);d.position.set(l[0],l[1],l[2]);rig.add(d);rig.add(d.target)});
 const G={};for(const k in D.parts){const p=D.parts[k],g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p.v,3));g.setIndex(p.i);let f=g.toNonIndexed();if(D.edge)f=toCreasedNormals(f,.6);else f.computeVertexNormals();f.computeBoundingBox();G[k]={g:f,e:new T.EdgesGeometry(g,D.edge||28),c:p.c,b:f.boundingBox}}
 const spin={};for(const k in D.groups){const o=new T.Group();o.position.fromArray(D.groups[k].o);S.add(o);spin[k]=o}
 const Z=new T.Vector3(0,0,1),tq=new T.Quaternion(),V3=a=>new T.Vector3().fromArray(a);
 const items=D.items.map((i,n)=>{const h=new T.Group(),m=new T.Mesh(G[i.p].g,new T.MeshStandardMaterial({color:G[i.p].c==='#23262B'?'#3A4049':G[i.p].c,roughness:.55,metalness:.12})),l=new T.LineSegments(G[i.p].e,new T.LineBasicMaterial({color:0x14181f,transparent:true,opacity:.5}));h.add(m,l);
  const t=i.t,M=new T.Matrix4().set(t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7],t[8],t[9],t[10],t[11],0,0,0,1),w=V3([t[3],t[7],t[11]]);if(i.g){const o=D.groups[i.g].o;M.premultiply(new T.Matrix4().makeTranslation(-o[0],-o[1],-o[2]))}M.decompose(h.position,h.quaternion,h.scale);(i.g?spin[i.g]:S).add(h);
  const gl=new T.Line(new T.BufferGeometry().setFromPoints([w,w.clone()]),new T.LineDashedMaterial({color:0xE8730C,dashSize:.12,gapSize:.08}));gl.visible=false;gl.frustumCulled=false;S.add(gl);return{i,n,h,m,l,gl,w,p:h.position.clone(),q:h.quaternion.clone(),ev:[],hot:false,off:new T.Vector3()}});
 /* a part can take part in more than one step. d: the way it slides, out: it comes off, quiet: it was already there */
 steps.forEach((s,n)=>s.a.forEach(a=>items[a.i].ev.push({n,k:a.k,d:V3(a.d||[0,0,1]),out:a.out,quiet:a.quiet})));
 const len=s=>Math.max(s.min||1.2,...s.a.map(a=>a.k[a.k.length-1][1]))+(s.spin?6.283/Math.abs(s.spin):.5);
 /* number tags and target rings */
 const tag=(t,big)=>{const c=document.createElement('canvas');c.width=c.height=96;const x=c.getContext('2d');x.fillStyle=big?'#C55A11':'#1F3864';x.beginPath();x.arc(48,48,44,0,7);x.fill();x.fillStyle='#fff';x.font='bold 54px Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(t,48,52);const s=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(c),depthTest:false,transparent:true}));s.renderOrder=9;s.scale.setScalar(big?.52:.36);return s};
 const marks=steps.map(s=>{const g=new T.Group();g.visible=false;S.add(g);(s.count||[]).forEach((c,n)=>{const o=tag(c.n,c.big);o.position.fromArray(c.p);o.userData.t=.3+n*.28;g.add(o)});(s.ring||[]).forEach(p=>{const o=new T.Mesh(new T.TorusGeometry(.2,.035,10,32),new T.MeshBasicMaterial({color:0xE8730C,transparent:true}));o.position.fromArray(p);o.userData.r=1;g.add(o)});return g});
 let n=0,t=0,play=false,slow=false,free=false,dirty=true,last=0,from=null,voice=false;const A=new Audio();A.preload='none';
 const vw=v=>({c:V3(v.c),d:V3(v.d).normalize(),r:v.r}),dist=v=>Math.max(v.r,v.r*1.45/cam.aspect)/Math.tan(15*Math.PI/180)*.74;
 const mix=(a,b,k)=>{const x=new T.Quaternion().setFromUnitVectors(a.d,b.d),y=new T.Quaternion().slerp(x,k);return{c:a.c.clone().lerp(b.c,k),d:a.d.clone().applyQuaternion(y),r:a.r+(b.r-a.r)*k}};
 function viewAt(s,x){let v=from||vw(s.v[0][1]);const L=s.v;let c=mix(v,vw(L[0][1]),from?ez(cl(x/.9)):1);for(let j=1;j<L.length;j++)c=mix(c,vw(L[j][1]),ez(cl((x-L[j][0])/.9)));return c}
 function setCam(v){O.target.copy(v.c);cam.position.copy(v.c).addScaledVector(v.d,dist(v));cam.lookAt(v.c)}
 let front=true;function pose(X){/* X: exploded picture; X>1: the step when it is done */const s=steps[n];items.forEach(x=>{const L=x.ev.filter(v=>v.n<=n),e=L[L.length-1],w=L[L.length-2],off=x.off.set(0,0,0);let vis=false,turn=0,mv=false,hot=false,sc=1;
   if(e&&e.n<n){vis=!e.out;const q=e.k[e.k.length-1][3];if(vis&&q)off.copy(e.d).multiplyScalar(q)}
   else if(e){hot=!e.quiet;const K=e.k,E=K[K.length-1][3],first=!w||w.out;let z;
    if(X>1){vis=!e.out;z=E}
    else if(X){vis=true;z=K[0][4]!=null?K[0][4]:e.out?E*.62:first?K[0][2]*.62:E||K[0][2]*.62;mv=Math.abs(z)>.05}
    else{vis=!first||t>=K[0][0];z=K[0][2];for(const k of K){if(t>=k[0]){const f=ez(cl((t-k[0])/(k[1]-k[0])));z=k[2]+(k[3]-k[2])*f;turn=(k[5]||0)*6.283*(e.out?f:1-f);if(f<1)mv=true}}mv=mv||Math.abs(z)>.02;if(first&&!e.quiet)sc=.4+.6*cl((t-K[0][0])/.22);if(e.out&&t>K[K.length-1][1]+.25)vis=false}
    off.copy(e.d).multiplyScalar(z)}
   x.hot=hot;x.h.visible=vis;x.gl.visible=vis&&mv&&hot;x.l.material.color.set(hot&&!s.spin?0xE8730C:0x14181f);x.l.material.opacity=hot&&!s.spin?1:.5;const fd=(s.fade||[]).includes(x.n);if(fd!==!!x.fd){x.fd=fd;x.m.material.transparent=fd;x.m.material.opacity=fd?.1:1;x.m.material.depthWrite=!fd;x.m.material.needsUpdate=true}if(fd)x.l.material.opacity=.12;
   x.h.position.copy(x.p).add(off);x.h.quaternion.copy(x.q).multiply(tq.setFromAxisAngle(Z,turn));x.h.scale.setScalar(sc);
   if(x.gl.visible){const P=x.gl.geometry.attributes.position;P.setXYZ(0,x.w.x,x.w.y,x.w.z);P.setXYZ(1,x.w.x+off.x,x.w.y+off.y,x.w.z+off.z);P.needsUpdate=true;x.gl.computeLineDistances()}});
  marks.forEach((g,j)=>{g.visible=j===n&&(front||s.all);if(j===n)g.children.forEach(o=>{o.visible=X>1?false:X||(o.userData.r?t<(s.ringOff||99):t>=o.userData.t);if(o.userData.r&&!X)o.material.opacity=.55+.45*Math.sin(t*6)})});
  const ang=s.spin&&!X?-Math.max(0,t-.6)*s.spin:0;for(const k in D.groups){const g=D.groups[k];if(g.lift){const N=g.lift.length,f=((ang/6.283185*N)%N+N)%N,i=Math.floor(f),v=g.lift[i],w=g.lift[(i+1)%N];spin[k].position.y=g.o[1]+v+(w-v)*(f-i);continue}spin[k].quaternion.setFromAxisAngle(V3(g.a),g.uj?Math.atan2(Math.sin(ang)*g.uj,Math.cos(ang)):ang*g.r)}}
 function draw(){if(!free)setCam(viewAt(steps[n],t));front=cam.position.z>0;pose(0);rig.quaternion.copy(cam.quaternion);R.render(S,cam)}
 function label(){const s=steps[n],e=t>=len(s)-.01;B('play').textContent=play?'❚❚ Pause':e?'↻ Play again':'▶ Play';B('bar').value=Math.round(t/len(s)*1000);q('.bg__ok',el).classList.toggle('on',e)}
 function show(){const s=steps[n];B('n').textContent='Step '+(n+1)+' of '+N;B('h').textContent=s.h;q('.bg__t',el).innerHTML=s.t;q('.bg__ok',el).innerHTML='<b>✓ Check:</b> '+s.ok;q('.bg__parts',el).innerHTML=(s.parts||[]).map(p=>'<span class="bg__chip"><img alt="" src="'+el.dataset.img+p[0]+'.jpg"><b>'+p[1]+'×</b> '+p[2]+'</span>').join('');
  B('prev').disabled=!n;B('next').disabled=n===N-1;el.querySelectorAll('.bg__dots button').forEach((b,j)=>{b.classList.toggle('on',j===n);b.classList.toggle('did',j<n);j===n?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current')});label();dirty=true}
 function to(j,quiet){const old=window.SHOT?null:{c:O.target.clone(),d:cam.position.clone().sub(O.target).normalize(),r:0};if(old){old.r=cam.position.distanceTo(O.target)/dist({r:1})}from=j===n&&!n?null:old;if(quiet)from=null;n=Math.max(0,Math.min(N-1,j));free=false;t=calm||quiet==='end'?len(steps[n]):0;play=!calm&&!quiet;last=performance.now();show();if(!quiet){try{history.replaceState(null,'','#step-'+(n+1))}catch(e){}talk()}}
 function talk(){if(!voice){A.pause();return}A.src=el.dataset.audio+String(n+1).padStart(2,'0')+'.mp3';A.playbackRate=slow?.85:1;A.play().catch(()=>{})}
 B('prev').onclick=()=>to(n-1);B('next').onclick=()=>to(n+1);
 B('play').onclick=()=>{const L=len(steps[n]);if(play)play=false;else{if(t>=L-.01){t=0;free=false;from=null;talk()}play=true;last=performance.now()}label();dirty=true};
 B('bar').oninput=function(){play=false;free=false;t=this.value/1000*len(steps[n]);label();dirty=true};
 B('slow').onclick=function(){slow=!slow;this.setAttribute('aria-pressed',slow);A.playbackRate=slow?.85:1};B('voice').onclick=function(){voice=!voice;this.setAttribute('aria-pressed',voice);this.textContent=voice?'🔊 Voice is on':'🔈 Read it to me';talk()};
 B('home').onclick=()=>{free=false;from=null;dirty=true};
 el.querySelectorAll('.bg__dots button').forEach((b,j)=>b.onclick=()=>to(j));
 document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();to(+b.dataset.go);el.scrollIntoView({behavior:calm?'auto':'smooth'})}));
 O.addEventListener('start',()=>{free=true});O.addEventListener('change',()=>{dirty=true});
 function size(){const w=box.clientWidth;if(!w)return;const h=window.SHOT?window.SHOT[1]:Math.round(Math.max(270,Math.min(innerHeight*.56,w*.64)));R.setSize(window.SHOT?window.SHOT[0]:w,h);cam.aspect=(window.SHOT?window.SHOT[0]:w)/h;cam.updateProjectionMatrix();dirty=true}
 new ResizeObserver(size).observe(box);size();const h=/^#step-(\d+)$/.exec(location.hash);to(h?h[1]-1:0,true);draw();
 let seen=true;new IntersectionObserver(e=>{seen=e[0].isIntersecting;last=performance.now()}).observe(box);
 if(!window.SHOT)(function f(x){requestAnimationFrame(f);if(!seen)return;if(play){t+=Math.min(.05,(x-last)/1000)*(slow?.5:1);const L=len(steps[n]);if(t>=L){t=L;play=false}label();dirty=true}last=x;if(dirty){dirty=false;draw()}})(performance.now());
 /* pictures for print: fit the camera to what is showing */
 function fit(pad,only,hot){const b=new T.Box3(),P=[];S.updateMatrixWorld(true);items.forEach(x=>{if(x.h.visible&&(!only||only.includes(x))&&(only||!steps[n].focus||steps[n].focus.includes(x.n))&&(!hot||x.hot||steps[n].focus)){const g=G[x.i.p].b;for(let k=0;k<8;k++)P.push(new T.Vector3(k&1?g.max.x:g.min.x,k&2?g.max.y:g.min.y,k&4?g.max.z:g.min.z).applyMatrix4(x.h.matrixWorld))}});if(hot&&front)marks[n].children.forEach(o=>{for(const e of[-.3,.3])P.push(o.position.clone().add(new T.Vector3(e,e,0)))});P.forEach(p=>b.expandByPoint(p));const c=b.getCenter(new T.Vector3()),d=cam.position.clone().sub(O.target).normalize();let z=60;
   for(let k=0;k<14;k++){cam.position.copy(c).addScaledVector(d,z);cam.lookAt(c);cam.updateMatrixWorld();let a=[9,9,-9,-9];P.forEach(p=>{const v=p.clone().project(cam);a=[Math.min(a[0],v.x),Math.min(a[1],v.y),Math.max(a[2],v.x),Math.max(a[3],v.y)]});const s=Math.max(a[2]-a[0],a[3]-a[1])/2,hh=z*Math.tan(15*Math.PI/180);c.add(new T.Vector3((a[0]+a[2])/2*hh*cam.aspect,(a[1]+a[3])/2*hh,0).applyQuaternion(cam.quaternion));z*=s*pad}}
 el.guide={N,steps,at(j,x){n=j;from=null;t=x;free=false;show();draw()},shot(j,X,v,zm){n=j;setCam(vw(v||steps[j].v[0][1]));front=cam.position.z>0;pose(X);X===1&&steps[j].a.some(a=>!a.quiet)&&!steps[j].spin?fit(zm||steps[j].zoom||1.32,null,1):fit(1.09);rig.quaternion.copy(cam.quaternion);R.render(S,cam);return R.domElement.toDataURL('image/jpeg',.88)},
  part(p,z,d){const x=p.map(q=>items.find(y=>y.i.p===q));pose(2);items.forEach(y=>{y.h.visible=x.includes(y);y.h.position.copy(y.p);y.gl.visible=false;y.h.scale.setScalar(1);y.l.material.color.set(0x14181f)});marks.forEach(g=>g.visible=false);setCam(vw({c:[0,0,0],d:d||[-8,6,11],r:4}));fit(1.2*(z||1),x);rig.quaternion.copy(cam.quaternion);R.render(S,cam);return R.domElement.toDataURL('image/jpeg',.9)}}}
document.querySelectorAll('.bg').forEach(start);
