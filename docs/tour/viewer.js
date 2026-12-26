/* AGUILA 3-D viewer. Shapes come from the CAD model (model.json: one part per line).
   CAD frame: X = aircraft's left, Y = aft, Z = up, millimetres. Three.js frame: +Z is the nose, Y is up. */
{
const $=i=>document.getElementById(i), box=$('view'), cv=$('cv'), T=THREE;
const D=JSON.parse($('data').textContent), FL=D.flight, still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const css=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const say=(t,p)=>{const l=$('load'); if(!l)return; if(t===null){l.remove();return} l.querySelector('b').textContent=t; if(p!=null)l.querySelector('i').style.width=p+'%'};
let R;
try{R=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true,powerPreference:'high-performance'})}catch(e){say('This browser cannot show 3-D. The tests and the parts list below still work.')}
if(R){
R.setPixelRatio(Math.min(devicePixelRatio||1,2)); R.outputEncoding=T.sRGBEncoding; R.toneMapping=T.LinearToneMapping; R.toneMappingExposure=.8;
R.shadowMap.enabled=true; R.shadowMap.type=T.PCFSoftShadowMap;
const S=new T.Scene(), cam=new T.PerspectiveCamera(30,1,80,1200000), ctl=new T.OrbitControls(cam,cv);
ctl.enableDamping=true; ctl.dampingFactor=.09; ctl.minDistance=260; ctl.maxDistance=6000; ctl.maxPolarAngle=1.62; ctl.enablePan=true; ctl.zoomSpeed=.7;

/* light: one sun from the upper left, soft sky fill, and a small generated sky for reflections */
{const s=new T.Scene(), g=new T.SphereGeometry(10,24,16), c=[], a=new T.Color(0x9fd0f5), b=new T.Color(0xffffff), d=new T.Color(0x6f7f86), p=g.attributes.position;
 for(let i=0;i<p.count;i++){const y=p.getY(i)/10, k=y>0?b.clone().lerp(a,Math.min(1,y*1.6)):b.clone().lerp(d,Math.min(1,-y*2.4)); c.push(k.r,k.g,k.b)}
 g.setAttribute('color',new T.Float32BufferAttribute(c,3)); s.add(new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,side:T.BackSide})));
 for(const [x,y,z,w,h,i] of [[-5,7,3,5,3,5],[6,5,-3,3,4,2.5],[0,8,-5,6,2,2]]){const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(i,i,i),side:T.DoubleSide})); m.position.set(x,y,z); m.lookAt(0,0,0); s.add(m)}
 const pm=new T.PMREMGenerator(R); S.environment=pm.fromScene(s,.03).texture; pm.dispose()}
S.add(new T.HemisphereLight(0xffffff,0x7c8f9c,.22));
const sun=new T.DirectionalLight(0xfff6e8,1.45); sun.position.set(-900,1700,900); sun.castShadow=true; sun.shadow.mapSize.set(2048,2048); sun.shadow.radius=5; sun.shadow.bias=-.0006; sun.shadow.normalBias=1.2;
Object.assign(sun.shadow.camera,{left:-950,right:950,top:950,bottom:-950,near:200,far:4200}); S.add(sun,sun.target);

/* world that slides past: landing pads and a field */
const W=new T.Group(); S.add(W);
const pad=(label)=>{const c=document.createElement('canvas'); c.width=c.height=1024; const x=c.getContext('2d'); x.translate(512,512);
 x.fillStyle='rgba(255,255,255,.16)'; x.beginPath(); x.arc(0,0,470,0,7); x.fill(); x.strokeStyle='rgba(255,255,255,.95)'; x.lineWidth=9; x.beginPath(); x.arc(0,0,427,0,7); x.stroke();
 x.fillStyle='rgba(255,255,255,.95)'; x.font='700 38px "Helvetica Neue",Helvetica,"TeX Gyre Heros",Arial,sans-serif'; x.textAlign='center'; const ch=[...label], wd=ch.map(k=>x.measureText(k).width+1.5), all=wd.reduce((a,b)=>a+b,0); let at=-all/2; ch.forEach((k,i)=>{const f=(at+wd[i]/2)/404; at+=wd[i]; x.save(); x.rotate(-f); x.fillText(k,0,408); x.restore()});
 const t=new T.CanvasTexture(c); t.encoding=T.sRGBEncoding; t.anisotropy=8; const m=new T.Mesh(new T.PlaneGeometry(2400,2400),new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,toneMapped:false})); m.rotation.set(-Math.PI/2,0,-.61); m.position.y=.5; return m};
const padA=pad('2 m landing circle'), padB=pad('delivery point'); W.add(padA,padB); let left=null;
const shade=new T.Mesh(new T.PlaneGeometry(6000,6000),new T.ShadowMaterial({opacity:.26,color:0x06243f})); shade.rotation.x=-Math.PI/2; shade.receiveShadow=true; S.add(shade);
const field=(()=>{const c=document.createElement('canvas'); c.width=c.height=1024; const x=c.getContext('2d'); x.fillStyle='#5b9a49'; x.fillRect(0,0,1024,1024);
 /* a mown meadow: broad stripes across the flight path, clover patches, no two alike */
 let s=7; const r=()=>(s=(s*16807)%2147483647)/2147483647; for(let i=0;i<8;i++){x.fillStyle=i%2?'rgba(255,255,220,.07)':'rgba(10,50,20,.07)'; x.fillRect(0,i*128,1024,128)}
 for(let i=0;i<46;i++){const X=r()*1024,Y=r()*1024,q=18+r()*70; for(const [a,b] of [[0,0],[1024,0],[-1024,0],[0,1024],[0,-1024]]){const g=x.createRadialGradient(X+a,Y+b,0,X+a,Y+b,q); g.addColorStop(0,i%3?'rgba(30,85,30,.20)':'rgba(205,215,120,.22)'); g.addColorStop(1,'rgba(60,110,50,0)'); x.fillStyle=g; x.fillRect(X+a-q,Y+b-q,2*q,2*q)}}
 for(let i=0;i<5200;i++){x.fillStyle=r()>.5?'rgba(230,240,170,.10)':'rgba(15,55,20,.12)'; x.fillRect(r()*1024,r()*1024,2,2+r()*4)}
 const t=new T.CanvasTexture(c), Q=60; t.wrapS=t.wrapT=T.RepeatWrapping; t.repeat.set(Q,Q); t.encoding=T.sRGBEncoding; t.anisotropy=R.capabilities.getMaxAnisotropy();
 const m=new T.Mesh(new T.CircleGeometry(900000,64),new T.MeshBasicMaterial({map:t,transparent:true,opacity:0,toneMapped:false})); m.rotation.x=-Math.PI/2; m.position.y=-6; m.visible=false; m.userData.tile=1800000/Q; S.add(m); return m})();
S.fog=new T.Fog(0x7db8ea,90000,760000);

/* aircraft */
const A=new T.Group(), C=new T.Group(); C.rotation.x=-Math.PI/2; const CG=new T.Vector3(...D.cg);
/* turn about the balance point: shift CAD so the CG sits at A's origin */
C.position.set(-CG.x,-CG.z,CG.y); A.add(C); S.add(A); A.position.set(0,CG.z,0);
const J={}; for(const k in D.joints){const j=D.joints[k], g=new T.Group(); g.position.set(...j.p); g.userData={ax:new T.Vector3(...j.a).normalize(),p:new T.Vector3(...j.p)}; J[k]=g}
for(const k in D.joints){const p=D.joints[k].on; if(p){J[p].add(J[k]); J[k].position.sub(J[p].userData.p)} else C.add(J[k])}
const parts=[], st={tilt:0,yaw:0,ail:0,elev:0,door:0,can:0,canGone:false,ex:0,skin:0,spin:0,names:false,sel:null,fly:null}, MK={
 skin:c=>({color:c,roughness:.66,metalness:0,envMapIntensity:.55}),carbon:c=>({color:c,roughness:.34,metalness:.25,envMapIntensity:1.1}),print:c=>({color:c,roughness:.7,metalness:.05}),metal:c=>({color:c,roughness:.3,metalness:.85,envMapIntensity:1.2}),
 plastic:c=>({color:c,roughness:.48,metalness:.02}),prop:c=>({color:c,roughness:.42,metalness:.1}),can:c=>({color:c,roughness:.28,metalness:.55,envMapIntensity:1.1}),wood:c=>({color:c,roughness:.85,metalness:0}),rubber:c=>({color:c,roughness:.95,metalness:0})};
const sRGB=c=>new T.Color(c).convertSRGBToLinear();
const b64=(s,K)=>{const b=atob(s), u=new Uint8Array(b.length); for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i); return new K(u.buffer)};
function add(p){
 const q=b64(p.p,Uint16Array), n=b64(p.n,Int8Array), ix=b64(p.i,p.w===16?Uint16Array:Uint32Array), f=new Float32Array(q.length), o=p.j?J[p.j].userData.p:new T.Vector3(), oo=[o.x,o.y,o.z];
 for(let i=0;i<q.length;i++){const k=i%3; f[i]=q[i]*p.sc[k]+p.lo[k]-oo[k]}
 const g=new T.BufferGeometry(); g.setAttribute('position',new T.BufferAttribute(f,3)); const nf=new Float32Array(n.length); for(let i=0;i<n.length;i++)nf[i]=n[i]/127; g.setAttribute('normal',new T.BufferAttribute(nf,3)); g.setIndex(new T.BufferAttribute(ix,1)); g.computeBoundingSphere();
 const m=new T.MeshStandardMaterial(MK[p.m](sRGB(p.c))); m.side=p.m==='skin'?T.DoubleSide:T.FrontSide; const me=new T.Mesh(g,m); me.castShadow=me.receiveShadow=true;
 me.userData={p,ex:new T.Vector3(...p.ex),col:new T.Color(p.c)}; (p.j?J[p.j]:C).add(me); parts.push(me);
 if(p.k==='can'){const h=new T.Group(); h.rotation.x=-Math.PI/2; const c=new T.Mesh(g,m.clone()); c.castShadow=true; h.add(c); h.visible=false; h.position.set(0,-p.lo[2],0); padB.parent.add(h); left=h; left.userData.y=CG.y}}
/* blurred discs for turning propellers */
const discs=[]; for(const k of ['propR','propL','propT']) if(J[k]){const d=new T.Mesh(new T.RingGeometry(14,140,72),new T.MeshBasicMaterial({color:0x1b2a38,transparent:true,opacity:0,side:T.DoubleSide,depthWrite:false})); J[k].add(d); discs.push(d)}

/* view helpers */
let W0=0,H0=0,dirty=true,tw=null,userMoved=false; const inv=()=>{dirty=true};
function size(){const w=box.clientWidth,h=box.clientHeight; if(!w||!h||(w===W0&&h===H0))return; W0=w;H0=h; R.setSize(w,h,false); cam.aspect=w/h; cam.updateProjectionMatrix(); if(!userMoved)home(0); inv()}
const vro=new ResizeObserver(size); vro.observe(box);
function go(pos,tgt,ms){if(!ms||still){cam.position.copy(pos);ctl.target.copy(tgt);tw=null;inv();return} tw={a:cam.position.clone(),b:pos,c:ctl.target.clone(),d:tgt,t:performance.now(),ms}; inv()}
function home(ms){const k=Math.max(1,1.32/cam.aspect), d=(1840+st.ex*560)*k, v=new T.Vector3(-.60,.42,.86).normalize().multiplyScalar(d); const t=new T.Vector3(0,40+st.ex*400,-40); go(v.add(t),t,ms)}
const hint=on=>{$('cap').hidden=!on}; ctl.addEventListener('start',()=>{userMoved=true;tw=null;hint(false)}); ctl.addEventListener('change',inv);
const setQ=(g,deg)=>g&&g.quaternion.setFromAxisAngle(g.userData.ax,deg*Math.PI/180);
function pose(){
 for(const k of ['tiltR','tiltL','hornR','hornL'])setQ(J[k],st.tilt); setQ(J.yaw,st.yaw); setQ(J.hornT,st.yaw); setQ(J.ailR,st.ail); setQ(J.ailL,-st.ail); setQ(J.elev,st.elev); setQ(J.door,st.door); setQ(J.latch,st.door>0?Math.min(26,st.door*4):0);
 /* the two pushrods slide: a 1:1 parallelogram link follows the lever tip */
 const a=st.tilt*Math.PI/180, L=D.link; for(const k of ['linkR','linkL'])if(J[k]){const y=L[0]*Math.cos(a)-L[1]*Math.sin(a)-L[0], z=L[0]*Math.sin(a)+L[1]*Math.cos(a)-L[1]; J[k].position.set(J[k].userData.p.x,J[k].userData.p.y+y,J[k].userData.p.z+z)}
 if(J.linkT){const b=st.yaw*Math.PI/180; J.linkT.position.set(J.linkT.userData.p.x+(D.linkT[0]*Math.cos(b)+D.linkT[1]*Math.sin(b)-D.linkT[0]),J.linkT.userData.p.y,J.linkT.userData.p.z+(-D.linkT[0]*Math.sin(b)+D.linkT[1]*Math.cos(b)-D.linkT[1]))}
 if(!st.fly)A.position.y=CG.z+Math.max(st.ex*340,st.tilt/90*120);      /* tilted rotors reach below the feet, so show the aircraft in the air */
 for(const m of parts){const u=m.userData,p=u.p; m.position.copy(u.ex).multiplyScalar(st.ex); if(p.k==='can')m.position.z-=st.can;
  const sk=p.m==='skin'; m.visible=!(sk&&st.skin===2)&&!(p.k==='can'&&st.canGone); const gh=sk&&st.skin===1, mt=m.material; if(mt.transparent!==gh){mt.transparent=gh;mt.depthWrite=!gh;mt.needsUpdate=true} mt.opacity=gh?.16:1; m.castShadow=!gh;
  const on=st.sel&&st.sel.has(p.id); mt.emissive.set(on?0xff2a02:0); mt.emissiveIntensity=on?.55:0}
 for(const d of discs)d.material.opacity=st.spin>.5?.13:0; if(left)left.visible=st.canGone&&!!st.fly; inv()}

/* names beside the model, each joined to its part by a line */
const tags=D.tags.map(t=>{const e=document.createElement('button'); e.type='button'; e.className='tag'; e.textContent=t.t; e.onclick=()=>pick(t.ids,true); box.append(e); return {e,ids:t.ids,m:[]}}), leads=$('leads');
function place(){leads.style.display=st.names?'block':'none'; if(!st.names){for(const t of tags)t.e.style.display='none'; return}
 const small=W0<620, side=[[],[]], b=new T.Vector3(); tags.forEach((t,i)=>{if(!t.m.length)t.m=parts.filter(m=>t.ids.includes(m.userData.p.id)); if(!t.m.length||(small&&i>11)){t.e.style.display='none';return}
  b.copy(t.m[0].geometry.boundingSphere.center); t.m[0].localToWorld(b); b.project(cam); if(b.z>1){t.e.style.display='none';return} t.x=(b.x*.5+.5)*W0; t.y=(-b.y*.5+.5)*H0; side[0].push(t)});
 const all=side[0].sort((a,b)=>a.x-b.x), h=Math.ceil(all.length/2); side[0]=all.slice(0,h); side[1]=all.slice(h); const step=small?31:34, edge=small?8:Math.max(16,W0/2-520); let o='';
 side.forEach((L,k)=>{L.sort((a,b)=>a.y-b.y); const mid=L.reduce((s,t)=>s+t.y,0)/(L.length||1), top=Math.max(10,Math.min(H0-L.length*step-6,mid-L.length*step/2)); L.forEach((t,i)=>{t.e.style.display='block'; const y=top+i*step, w=t.e.offsetWidth||90, x=k?W0-edge-w:edge; t.e.style.transform=`translate(${Math.round(x)}px,${Math.round(y)}px)`; const X=k?x:x+w; o+=`<path d="M${X} ${y+13}L${t.x.toFixed(1)} ${t.y.toFixed(1)}"/><circle cx="${t.x.toFixed(1)}" cy="${t.y.toFixed(1)}" r="3.2"/>`})});
 leads.innerHTML=o}

/* picking */
const ray=new T.Raycaster(); let dn=null;
cv.addEventListener('pointerdown',e=>{dn=[e.clientX,e.clientY]});
cv.addEventListener('pointerup',e=>{if(!dn||Math.hypot(e.clientX-dn[0],e.clientY-dn[1])>6||st.fly)return; const r=cv.getBoundingClientRect(); ray.setFromCamera(new T.Vector2((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2),cam);
 const h=ray.intersectObjects(parts.filter(m=>m.visible&&!(m.userData.p.m==='skin'&&st.skin===1)),false)[0]; h?pick([h.object.userData.p.id],false):pick(null)});
const info=$('info');
function pick(ids,zoom,item){st.sel=ids?new Set(ids):null; const m=ids&&parts.filter(m=>st.sel.has(m.userData.p.id));
 if(!ids||!m.length){info.hidden=true; $('find').value=''; pose(); return}
 const p=m[0].userData.p, b=D.bom.find(x=>x.id===p.b); if(zoom&&st.skin===0&&m.some(x=>x.userData.p.in)&&m.every(x=>x.userData.p.m!=='skin'))skin(1);
 if(b)for(const x of parts)if(x.userData.p.b===p.b&&zoom)st.sel.add(x.userData.p.id);
 info.hidden=false; info.querySelector('h3').textContent=item?item.name:p.t; info.querySelector('p').textContent=item?item.why:p.d; info.querySelector('dl').innerHTML=''; const dl=info.querySelector('dl'), row=(a,c)=>{const x=document.createElement('dt'),y=document.createElement('dd'); x.textContent=a; y.textContent=c; dl.append(x,y)};
 if(item){row('How many',item.qty); if(item.spec)row('Model',item.spec)}
 if(p.g&&!(item&&item.bulk))row('Weight'+(item&&item.qty>1?' each':''),p.g<1?p.g.toFixed(1)+' g':Math.round(p.g)+' g'); if(p.mk&&!item)row('How to get it',p.mk); if(p.mt&&!item)row('Material',p.mt); if(b&&b.price)row('Price',b.price);
 const l=info.querySelector('.go'); l.innerHTML=''; if(b)for(const [n,u] of b.links.slice(0,2)){const a=document.createElement('a'); a.href=u; a.target='_blank'; a.rel='noopener'; a.textContent='Buy: '+n; l.append(a)}
 if(b)$('find').value=b.id; if(zoom){const c=new T.Vector3(),n=new T.Vector3(); pose(); A.updateMatrixWorld(true); for(const x of m){c.add(x.localToWorld(n.copy(x.geometry.boundingSphere.center)))} c.divideScalar(m.length); const r=Math.max(...m.map(x=>x.geometry.boundingSphere.radius)), sp=Math.max(...m.map(x=>x.localToWorld(n.copy(x.geometry.boundingSphere.center)).distanceTo(c))); const dir=cam.position.clone().sub(ctl.target).normalize(); if(dir.y<.3){dir.y=.35;dir.normalize()} userMoved=true; const far=Math.max(620,Math.min(2100,r*5+sp*2.7))*Math.max(1,1.2/cam.aspect); if(W0<=820)c.y-=far*.125; go(c.clone().add(dir.multiplyScalar(far)),c,700)} hint(false); pose()}
const find=$('find'); find.onchange=()=>{const v=find.value; if(!v){pick(null);userMoved=false;home(600);return} stop(); const ids=parts.filter(m=>m.userData.p.b===v).map(m=>m.userData.p.id); ids.length?pick(ids,true,D.bom.find(b=>b.id===v)):pick(null)};
document.addEventListener('click',e=>{const b=e.target.closest('[data-show]'); if(!b)return; find.value=b.dataset.show; find.onchange(); box.scrollIntoView({block:'center',behavior:still?'auto':'smooth'})});
info.querySelector('.x').onclick=()=>{pick(null);userMoved=false;home(600)};

/* controls */
const tilt=$('tilt'), ex=$('ex'), bs=[...document.querySelectorAll('[data-skin]')];
function skin(n){st.skin=n; bs.forEach(b=>b.setAttribute('aria-pressed',+b.dataset.skin===n)); pose()}
bs.forEach(b=>b.onclick=()=>skin(+b.dataset.skin));
tilt.oninput=()=>{stop(); hint(false); st.tilt=+tilt.value; lab(); pose()}; ex.oninput=()=>{stop(); hint(false); st.ex=+ex.value/100; lab(); pose(); if(!userMoved)home(0)};
const lab=()=>{$('tiltv').textContent=st.tilt<3?'hover':st.tilt>87?'cruise':Math.round(st.tilt)+'°'; $('exv').textContent=st.ex<.01?'together':Math.round(st.ex*100)+' %'};
let had=0; $('names').onclick=e=>{st.names=!st.names; e.currentTarget.setAttribute('aria-pressed',st.names); if(st.names){had=st.skin; if(!st.skin)skin(1)}else if(!had)skin(0); inv()};
/* open the can door on the ground: the latch lets go, the door swings, the can rolls out */
let dr=null; $('door').onclick=()=>{stop(); const open=!(dr?dr.b:st.door>0); $('door').setAttribute('aria-pressed',open); $('door').textContent=open?'Close the door':'Open the door'; dr={a:st.door,b:open?95:0,t:performance.now()}; hint(!open); if(open){userMoved=true; const t=new T.Vector3(0,85,0),k=Math.max(1,1.3/cam.aspect); go(new T.Vector3(-470*k,150,560*k),t,700)}else{userMoved=false;home(700)} inv()};
$('reset').onclick=()=>{stop(); Object.assign(st,{tilt:0,ex:0,ail:0,elev:0,yaw:0,door:0,can:0,canGone:false}); shut(); tilt.value=0;ex.value=0; skin(0); pick(null); lab(); userMoved=false; hint(true); home(600)};

/* fly the simulated delivery */
const shut=()=>{dr=null; $('door').setAttribute('aria-pressed',false); $('door').textContent='Open the door'};
const hud=$('hud'), fb=$('fly');
fb.onclick=()=>st.fly?stop():start();
function start(){pick(null); shut(); st.ex=0; ex.value=0; skin(0); st.fly={t0:performance.now(),i:-1}; hud.hidden=false; hint(false); fb.textContent='Stop the flight'; field.visible=true; userMoved=true; lab(); inv()}
function stop(){if(!st.fly)return; st.fly=null; hud.hidden=true; hint(true); fb.textContent='Fly the delivery'; field.visible=false; Object.assign(st,{tilt:0,spin:0,door:0,can:0,canGone:false,elev:0,ail:0}); tilt.value=0; A.position.set(0,CG.z,0); A.rotation.set(0,0,0); W.position.set(0,0,0); shade.position.y=0; shade.material.opacity=.26; padA.visible=padB.visible=true; padA.position.z=0; padB.position.set(0,.5,900000); lab(); pose(); userMoved=false; home(700)}
padB.position.set(0,.5,900000);
const tot=FL.dur.reduce((a,b)=>a+b,0);
function flight(now){const s=Math.max(0,(now-st.fly.t0)/1000); if(s>=tot+1.2){stop();return} let k=0,u=Math.min(s,tot-.001); while(u>=FL.dur[k]){u-=FL.dur[k];k++} const F=FL.fr[k], f=u/FL.dur[k]*(F.length-1), i=Math.min(F.length-2,Math.floor(f)), q=f-i, a=F[i], b=F[i+1], v=a.map((x,j)=>x+(b[j]-x)*q);
 /* v: x m, height m, speed, tilt, pitch, battery %, seconds, door, can drop mm, can gone */
 const [x,h,V,tl,pt,bt,sec,door,can,gone]=v; st.tilt=tl; st.door=door; st.can=can; st.canGone=gone>.5; st.spin=s<.4?0:1; const X=x*1000, Hh=h*1000;
 A.position.set(0,CG.z+Hh,0); A.rotation.x=-pt*Math.PI/180; W.position.z=-X; padB.position.z=FL.drop*1000; if(left)left.position.z=FL.drop*1000-left.userData.y; field.material.opacity=Math.max(0,Math.min(1,s/1.6,(tot-s)/1.6)); 
 /* the ground slides toward the tail. The film squeezes minutes into seconds, so the ground's speed is capped at 70 m/s: faster, and the mown stripes strobe */
 const G=st.fly, go1=Math.min(Math.max(X-(G.X??X),0),70000*Math.min(.1,(now-(G.n??now))/1000)), mp=field.material.map; G.X=X; G.n=now; mp.offset.y=(mp.offset.y-go1/field.userData.tile)%1; padA.position.z=x>3000?FL.drop*2000:0; shade.material.opacity=.26*Math.max(0,1-h/9);
 const near=Math.min(1,h/12), d=(2050+near*450)*Math.max(1,1.15/cam.aspect), az=-.62-.55*Math.sin(s/tot*Math.PI*2), el=.22+.16*near; cam.position.set(Math.sin(az)*Math.cos(el)*d,A.position.y+Math.sin(el)*d,Math.cos(az)*Math.cos(el)*d); ctl.target.set(0,A.position.y-20,0);
 sun.position.set(-900,A.position.y+1700,900); sun.target.position.set(0,A.position.y,0);
 $('hp').textContent=FL.name[k]; $('hv').textContent=(V*3.6).toFixed(0); $('hh').textContent=h.toFixed(0); $('hb').textContent=bt.toFixed(0); $('ht').textContent=Math.floor(sec/60)+':'+String(Math.floor(sec%60)).padStart(2,'0'); $('hd').textContent=(x/1000).toFixed(1); pose()}
let last=0,vis=true; const io=new IntersectionObserver(e=>{vis=e[0].isIntersecting; inv()}); io.observe(box);
function loop(now){requestAnimationFrame(loop); const dt=Math.min(.05,(now-last)/1000); last=now; if(!vis)return;
 if(st.fly)flight(now); else{sun.position.set(-900,1700,900);sun.target.position.set(0,0,0)}
 if(dr){const k=still?1:Math.min(1,(now-dr.t)/900), e=k*k*(3-2*k); st.door=dr.a+(dr.b-dr.a)*e; const f=Math.max(0,Math.min(1,(st.door-50)/40)); st.can=f*f*D.fall; pose(); if(k===1)dr=null}
 if(tw){const k=Math.min(1,(now-tw.t)/tw.ms), e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2; cam.position.lerpVectors(tw.a,tw.b,e); ctl.target.lerpVectors(tw.c,tw.d,e); if(k===1)tw=null; dirty=true}
 if(st.spin>.5){J.propR&&J.propR.rotateZ(dt*31);J.propL&&J.propL.rotateZ(-dt*31);if(J.propT&&st.tilt<80)J.propT.rotateZ(dt*31);dirty=true}
 if(ctl.update())dirty=true; if(!dirty)return; dirty=false; R.render(S,cam); place()}

/* load the shapes, showing real progress */
(async()=>{try{const r=await fetch('model.json'); if(!r.ok)throw 0; const n=D.bytes, rd=r.body.getReader(), ch=[]; let g=0; for(;;){const {done,value}=await rd.read(); if(done)break; ch.push(value); g+=value.length; say('Loading the aircraft, '+(g/1e6).toFixed(1)+' of '+(n/1e6).toFixed(1)+' MB',Math.min(100,g/n*100))}
 const L=JSON.parse(await new Blob(ch).text()); for(const p of L)add(p); say(null); size(); lab(); pose(); home(0); requestAnimationFrame(loop); window.AG={st,pose,home,parts,cam,ctl,R,S,J,pick,skin,start,stop,go,flight,render(){R.render(S,cam);place()}}; box.dataset.ready=1}
 catch(e){say('The 3-D model did not load. Reload the page to try again.')}})();
}
}
