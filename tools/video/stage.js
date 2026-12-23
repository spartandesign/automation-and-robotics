/* shared stage: header, captions, timing helpers */
var W=1280,H=720,cv=document.getElementById('c'),c=cv.getContext('2d'),S=META.segs,at={};S.forEach(function(s){at[s.id]=s});
var E=function(x){x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
var P=function(t,id,off,len){return E((t-at[id].start-(off||0))/(len||.6))};      // eased 0..1 after a segment starts
var on=function(t,a,b){return t>=at[a].start&&(!b||t<at[b].start)};
var fade=function(p,f){if(p<=0)return;c.save();c.globalAlpha=p;f();c.restore()};
function wrap(s,x,y,z,mw,col,al,w,lh){c.font=(w||400)+' '+z+'px Inter,Arial';var L=[],l='';s.split(' ').forEach(function(q){var n=l?l+' '+q:q;if(c.measureText(n).width>mw){L.push(l);l=q}else l=n});L.push(l);L.forEach(function(q,i){M.text(c,q,x,y+(i-(L.length-1)/2)*(lh||z*1.35),z,col,al,w)})}
function head(tag,title,i,n){c.fillStyle='#FAFBFD';c.fillRect(0,0,W,H);c.fillStyle=M.N;c.fillRect(0,0,W,62);c.fillStyle=M.O;c.fillRect(0,62,W,4);c.letterSpacing='2px';var w=M.text(c,tag,34,32,14,'#9DC3E6','left',700);c.letterSpacing='0px';M.text(c,title,34+w+26,32,25,'#fff','left',800);for(var k=0;k<n;k++){c.beginPath();c.arc(W-40-(n-1-k)*20,32,5,0,7);c.fillStyle=k===i?M.O:k<i?'#9DC3E6':'#4b6490';c.fill()}}
function cap(t){var s=S.filter(function(q){return t>=q.start-.05}).pop();c.fillStyle='#fff';c.fillRect(0,630,W,90);c.fillStyle='#E3E8EF';c.fillRect(0,630,W,1);if(s)wrap(s.cap,W/2,676,25,1180,M.K,'center',500)}
window.frame=function(t){c.setTransform(1,0,0,1,0,0);draw(t);cap(t);return cv.toDataURL('image/jpeg',.92)};
