const lerp=(a,b,t)=>Array.isArray(b)?!Array.isArray(a)||a.length!==b.length?b:b.map((x,i)=>a[i]+(x-a[i])*t):typeof b==='number'&&typeof a==='number'?a+(b-a)*t:b;
const $=i=>document.getElementById(i),el=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!==undefined)e.innerHTML=h;return e};
/* one independent live figure */
const mount=(host,step,name,onWin)=>{
const scene=SCENES[step.sc];if(!scene){host.textContent='missing scene '+step.sc;return{show(){}}}
const O_={...scene.o,...step.o},home=structuredClone({...scene.base,...step.v}),drag=step.drag||scene.drag||[],ctl=typeof(step.ctl||scene.ctl)==='function'?(step.ctl||scene.ctl)(O_):(step.ctl||scene.ctl||[]),eqf=step.eq===null?null:step.eq||scene.eq,tap=step.tap||scene.tap;
let V=structuredClone({...home,...step.from}),orb={y:-.55,p:.46,...scene.orb},W=0,H=0,P,labs=[],run=0,touched=false,settle=0,near_=false,played=!step.from;const pool=[];
host.innerHTML='<div class="fig"><svg><g></g><g></g></svg><div class="lab" aria-hidden="true"></div></div>'+(eqf||ctl.length?'<div class="dock"><div class="eq"></div><div class="ctl"></div></div>':'');
const fig=host.querySelector('.fig'),svg=fig.firstChild,[G,HS]=svg.children,lab=host.querySelector('.lab'),EQ=host.querySelector('.eq'),CT=host.querySelector('.ctl');
if(scene.tall)fig.classList.add('tall');
fig.setAttribute('role','group');fig.setAttribute('aria-label',(step.alt||scene.alt||'Interactive figure.')+(scene.orbit?' Left and right arrow keys turn it.':''));if(scene.orbit){fig.classList.add('orbit');fig.tabIndex=0}
const go=(to,ms=750)=>{const id=++run,from={};for(const k in to)from[k]=k in V?V[k]:to[k];const end=()=>{Object.assign(V,structuredClone(to));draw()};if(calm.matches)return end();const t0=performance.now(),f=t=>{if(id!==run)return;const q=Math.min(1,(t-t0)/ms);if(q>=1)return end();const e=1-(1-q)**3.2;for(const k in to)V[k]=lerp(from[k],to[k],e);draw();requestAnimationFrame(f)};requestAnimationFrame(f)};
/*KIT*/
const draw=()=>{if(!W)return;const e=eqf?.(V,O_)||'';P=kit();labs=[];G.innerHTML=scene.draw(P,V,O_);
 labs.forEach((l,i)=>{let d=pool[i];if(!d){d=pool[i]=document.createElement('div');lab.append(d)}if(d.t!==l[2]){d.t=l[2];d.innerHTML=tex(l[2],2);d.w=0}if(d.className!==l[4]){d.className=l[4];d.w=0}});
 /* keep labels inside the frame and off each other */
 const bx=labs.map((l,i)=>{const d=pool[i],w=d.w||(d.w=d.offsetWidth),h=/xs/.test(l[4])?12:/s /.test(l[4]+' ')?13:16,x=l[0]-w*(/end/.test(l[4])?1:/sta/.test(l[4])?0:.5);return{x:Math.max(4,Math.min(W-w-4,x)),y:Math.max(h*.5+4,Math.min(H-h*.5-4,l[1])),w,h,f:/xs/.test(l[4])}});
 for(let k=0;k<2;k++)for(let i=0;i<bx.length;i++)for(let j=i+1;j<bx.length;j++){const a=bx[i],b=bx[j];if(a.f&&b.f||labs[i][3]<.3||labs[j][3]<.3||Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x)<3)continue;const g=(a.h+b.h)/2+1-Math.abs(a.y-b.y);if(g<=0)continue;const s=b.y>=a.y?1:-1;if(b.f)a.y-=g*s;else b.y+=g*s;for(const z of[a,b])z.y=Math.max(z.h*.5+4,Math.min(H-z.h*.5-4,z.y))}
 labs.forEach((l,i)=>pool[i].style.cssText=`opacity:${l[3]};transform:translate(${bx[i].x}px,${bx[i].y}px) translate(0,-50%)`);for(let i=labs.length;i<pool.length;i++)pool[i].style.opacity=0;
 for(const h of HS.children){h.setAttribute('transform',`translate(${P.pt(V[h.k])})`);h.setAttribute('aria-valuetext',vec(V[h.k]))}
 if(CT)for(const r of CT.querySelectorAll('input')){const v=V[r.k];if(document.activeElement!==r||+r.value!==v)r.value=v;r.style.setProperty('--p',(100*(v-r.min)/(r.max-r.min))+'%');r.nextElementSibling.textContent=r.names?r.names[Math.round(v)-(+r.min)]:f(v)}
 if(EQ&&EQ.t!==e){EQ.t=e;EQ.style.setProperty('--z',1);EQ.innerHTML=e?eqHtml(e):'';const w=EQ.clientWidth,z=EQ.scrollWidth;if(w&&z>w+1)EQ.style.setProperty('--z',Math.max(.7,w/z*.98))}
 clearTimeout(settle);if(touched&&step.ok&&step.ok(V,O_))settle=setTimeout(onWin,300)};
const touch=()=>{run++;played=touched=true};
const con=step.con||scene.con,snap=step.snap||scene.snap||.5;
for(const k of drag){const h=document.createElementNS('http://www.w3.org/2000/svg','g');h.k=k;for(const[a,b]of[['class','h'],['tabindex','0'],['role','slider'],['aria-valuenow','0'],['aria-label','Point '+k+'. Arrow keys move it.']])h.setAttribute(a,b);h.innerHTML='<circle class="r" r="12" fill="var(--ink)" fill-opacity=".1" stroke="var(--ink)" stroke-opacity=".6" stroke-width="1.2"/><circle r="24" fill="transparent"/>';HS.append(h);
 const set=q=>{const b=P.box,m=.02*(b[2]-b[0]);q=q.map((x,i)=>{const z=Math.max(Math.ceil((b[i]+m)/snap)*snap,Math.min(Math.floor((b[i+2]-m)/snap)*snap,Math.round(x/snap)*snap));return Math.round(z*1000)/1000});if(con)q=con(k,q,V,O_);if(q+''!==V[k]+''){touch();V[k]=q;draw()}};
 h.onpointerdown=e=>{e.preventDefault();e.stopPropagation();h.focus({preventScroll:true});h.setPointerCapture(e.pointerId);h.onpointermove=m=>{const r=svg.getBoundingClientRect();set(P.inv(m.clientX-r.left,m.clientY-r.top))}};h.onpointerup=h.onpointercancel=()=>h.onpointermove=null;
 h.onkeydown=e=>{const d={ArrowLeft:[-snap,0],ArrowRight:[snap,0],ArrowUp:[0,snap],ArrowDown:[0,-snap]}[e.key];if(d){e.preventDefault();e.stopPropagation();set([V[k][0]+d[0],V[k][1]+d[1]])}}}
for(const[k,l,a,b,s,names]of ctl){const e=document.createElement('label');e.innerHTML=`<span>${rich(l)}</span><input type="range" min="${a}" max="${b}" step="${s}" name="${name}-${k}"><output></output>`;if(names)e.classList.add('nm');const r=e.querySelector('input');r.k=k;r.names=names;r.setAttribute('aria-label',l.replace(/[$\\{}]/g,''));r.oninput=()=>{touch();V[k]=+r.value;draw()};CT.append(e)}
let q=null;fig.addEventListener('pointerdown',e=>{if(scene.orbit&&!e.target.closest('[data-c]')){run++;q=[e.clientX,e.clientY];fig.setPointerCapture(e.pointerId)}});fig.addEventListener('pointermove',e=>{if(!q)return;orb.y+=(e.clientX-q[0])*.007;if(e.pointerType==='mouse')orb.p=Math.max(.12,Math.min(1.35,orb.p+(e.clientY-q[1])*.005));q=[e.clientX,e.clientY];draw()});for(const x of['pointerup','pointercancel'])fig.addEventListener(x,()=>q=null);
const hit=d=>{touch();if(tap){const c=tap(V,d,O_);if(c){Object.assign(V,c);draw()}}else{const[i,j]=d.split(',').map(Number);go({ci:i,cj:j},260)}};
fig.addEventListener('keydown',e=>{const c=e.target.closest('[data-c]');if(c&&(e.key==='Enter'||e.key===' ')){e.preventDefault();const d=c.dataset.c;hit(d);G.querySelector(`[data-c="${d}"]`)?.focus()}else if(scene.orbit&&/Arrow(Left|Right)/.test(e.key)){e.preventDefault();orb.y+=e.key==='ArrowLeft'?-.12:.12;draw()}});
fig.addEventListener('click',e=>{const c=e.target.closest('[data-c]');if(c)hit(c.dataset.c)});
const size=()=>{W=fig.clientWidth;H=fig.clientHeight;svg.setAttribute('viewBox',`0 0 ${W} ${H}`)};
const obs=[];const io=new IntersectionObserver(es=>{const on=es.at(-1).isIntersecting;if(on&&!near_){near_=true;size();draw();const ro=new ResizeObserver(()=>{size();draw()});ro.observe(fig);obs.push(ro);io.disconnect()}},{rootMargin:'700px'});io.observe(fig);obs.push(io);
if(step.from){const o=new IntersectionObserver(es=>{if(es.at(-1).isIntersecting){o.disconnect();if(!played){played=true;go(home,1500)}}},{threshold:.5});o.observe(fig);obs.push(o)}
document.fonts?.ready.then(()=>{pool.forEach(d=>d.w=0);near_&&draw()});
return{show(v){touched=played=true;go(v,1100)},off(){run++;clearTimeout(settle);obs.forEach(o=>o.disconnect())}}};
