const lerp=(a,b,t)=>Array.isArray(b)?!Array.isArray(a)||a.length!==b.length?b:b.map((x,i)=>a[i]+(x-a[i])*t):typeof b==='number'&&typeof a==='number'?a+(b-a)*t:b;
const $=i=>document.getElementById(i),el=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!==undefined)e.innerHTML=h;return e};
/* closes the figure that fills the screen, if there is one */
let shut=null;
/* one independent live figure */
const mount=(host,step,name,onWin)=>{
const scene=SCENES[step.sc];if(!scene){host.textContent='missing scene '+step.sc;return{show(){},off(){},line(){},paper(){}}}
const O_={...scene.o,...step.o},home=structuredClone({...scene.base,...step.v}),drag=step.drag||scene.drag||[],ctl=typeof(step.ctl||scene.ctl)==='function'?(step.ctl||scene.ctl)(O_):(step.ctl||scene.ctl||[]),eqf=step.eq===null?null:step.eq||scene.eq,tap=step.tap||scene.tap;
let V=structuredClone({...home,...step.from}),orb={y:-.55,p:.46,...scene.orb},W=0,H=0,P,labs=[],run=0,touched=false,settle=0,near_=false,played=!step.from;const pool=[];
host.innerHTML='<div class="fig"><svg><g></g><g></g></svg><div class="lab" aria-hidden="true"></div></div>'+(eqf||ctl.length?'<div class="dock"><div class="eq"></div><div class="ctl"></div></div>':'');
const fig=host.querySelector('.fig'),svg=fig.firstChild,[G,HS]=svg.children,lab=host.querySelector('.lab'),EQ=host.querySelector('.eq'),CT=host.querySelector('.ctl');
if(scene.tall)fig.classList.add('tall');if(O_.low)fig.classList.add('low');
fig.setAttribute('role','group');fig.setAttribute('aria-label',(step.alt||scene.alt||'Interactive figure.')+(scene.orbit?' Left and right arrow keys turn it.':''));if(scene.orbit){fig.classList.add('orbit');fig.tabIndex=0}
const go=(to,ms=750)=>{const id=++run,from={};for(const k in to)from[k]=k in V?V[k]:to[k];const end=()=>{Object.assign(V,structuredClone(to));draw()};if(calm.matches)return end();const t0=performance.now(),f=t=>{if(id!==run)return;const q=Math.min(1,(t-t0)/ms);if(q>=1)return end();const e=1-(1-q)**3.2;for(const k in to)V[k]=lerp(from[k],to[k],e);draw();requestAnimationFrame(f)};requestAnimationFrame(f)};
/*KIT*/
const line=()=>{const w=EQ?.clientWidth,z=EQ?.scrollWidth;if(w&&z>w+1)EQ.style.setProperty('--z',Math.max(.64,w/z*.98))};
const draw=()=>{if(!W)return;const e=eqf?.(V,O_)||'';P=kit();labs=[];G.innerHTML=scene.draw(P,V,O_);
 labs.forEach((l,i)=>{let d=pool[i];if(!d){d=pool[i]=document.createElement('div');lab.append(d)}if(d.t!==l[2]){d.t=l[2];d.innerHTML=tex(l[2],2);d.w=0}if(d.className!==l[4]){d.className=l[4];d.w=0}});
 /* keep labels inside the frame and off each other */
 const bx=labs.map((l,i)=>{const d=pool[i],w=d.w||(d.w=d.offsetWidth),h=/xs/.test(l[4])?12:/s /.test(l[4]+' ')?13:16,x=l[0]-w*(/end/.test(l[4])?1:/sta/.test(l[4])?0:.5);return{x:Math.max(4,Math.min(W-w-4,x)),y:Math.max(h*.5+4,Math.min(H-h*.5-4,l[1])),w,h,f:/xs/.test(l[4])}});
 for(let k=0;k<2;k++)for(let i=0;i<bx.length;i++)for(let j=i+1;j<bx.length;j++){const a=bx[i],b=bx[j];if(a.f&&b.f||labs[i][3]<.3||labs[j][3]<.3||Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x)<3)continue;const g=(a.h+b.h)/2+1-Math.abs(a.y-b.y);if(g<=0)continue;const s=b.y>=a.y?1:-1;if(b.f)a.y-=g*s;else b.y+=g*s;for(const z of[a,b])z.y=Math.max(z.h*.5+4,Math.min(H-z.h*.5-4,z.y))}
 labs.forEach((l,i)=>pool[i].style.cssText=`opacity:${l[3]};transform:translate(${bx[i].x}px,${bx[i].y}px) translate(0,-50%)`);for(let i=labs.length;i<pool.length;i++)pool[i].style.opacity=0;
 for(const h of HS.children){h.setAttribute('transform',`translate(${P.pt(V[h.k])})`);h.setAttribute('aria-valuetext',vec(V[h.k]))}
 for(const z of ctlSync)z();
 if(EQ&&(EQ.t!==e||!EQ.in)){EQ.in=1;if(EQ.t!==e){EQ.style.setProperty('--z',1);EQ.innerHTML=e?eqHtml(e):''}EQ.t=e;line()}
 clearTimeout(settle);if(touched&&step.ok&&step.ok(V,O_))settle=setTimeout(onWin,300)};
const touch=()=>{run++;played=touched=true};
const con=step.con||scene.con,snap=step.snap||scene.snap||.5;
for(const k of drag){const h=document.createElementNS('http://www.w3.org/2000/svg','g');h.k=k;for(const[a,b]of[['class','h'],['tabindex','0'],['role','slider'],['aria-valuenow','0'],['aria-label','Point '+k+'. Arrow keys move it.']])h.setAttribute(a,b);h.innerHTML='<circle class="r" r="12" fill="var(--ink)" fill-opacity=".1" stroke="var(--ink)" stroke-opacity=".6" stroke-width="1.2"/><circle r="24" fill="transparent"/>';HS.append(h);
 const set=q=>{const b=P.box,m=.02*(b[2]-b[0]);q=q.map((x,i)=>{const z=Math.max(Math.ceil((b[i]+m)/snap)*snap,Math.min(Math.floor((b[i+2]-m)/snap)*snap,Math.round(x/snap)*snap));return Math.round(z*1000)/1000});if(con)q=con(k,q,V,O_);if(q+''!==V[k]+''){touch();V[k]=q;draw()}};
 h.onpointerdown=e=>{e.preventDefault();e.stopPropagation();h.focus({preventScroll:true});h.setPointerCapture(e.pointerId);h.onpointermove=m=>{const r=svg.getBoundingClientRect();set(P.inv(m.clientX-r.left,m.clientY-r.top))}};h.onpointerup=h.onpointercancel=()=>h.onpointermove=null;
 h.onkeydown=e=>{const d={ArrowLeft:[-snap,0],ArrowRight:[snap,0],ArrowUp:[0,snap],ArrowDown:[0,-snap]}[e.key];if(d){e.preventDefault();e.stopPropagation();set([V[k][0]+d[0],V[k][1]+d[1]])}}}
/* controls: buttons for steps and choices, a switch for yes or no, minus and plus for counting, a slider only for what really glides */
const SEQ=/^(step|stage|look|clause|round|rounds done|example|number|word)$/,ico=d=>`<svg viewBox="0 0 20 20" aria-hidden="true"><path d="${d}"/></svg>`,ctlSync=[];
for(const[k,l,a,b,s,names]of ctl){const N=Math.round((b-a)/s)+1,plain_=l.replace(/[$\\{}]/g,''),pair=/^\w+, \w+$/.test(l)&&b===1?l.split(', '):null,glide=(l==='stage'&&s<1)||pair||k==='u'&&s<1,at=()=>Math.max(0,Math.min(N-1,Math.round((V[k]-a)/s))),to=v=>{touch();if(glide)go({[k]:v},650);else{V[k]=v;draw()}};
 const nm=v=>names[Math.round(v)-a],yes=names?.join()==='no,yes'||k==='u'&&s<1;
 if(l==='new lottery'){const e=el('div','cgr one',`<button type="button" class="cb1">${ico('M3 6h3c5 0 5 8 10 8M3 14h3c1.700 0 2.800-1 3.700-2.300M12 7.500C13 6.600 14.300 6 16 6M14 3.500L17 6l-3 2.500M14 11.500l3 2.500-3 2.500')}<span>Draw again</span></button>`);e.firstChild.onclick=()=>to(V[k]>=b?a:Math.round(V[k])+1);CT.append(e);continue}
 if(yes){const e=el('div','cgr one',`<button type="button" role="switch" class="sw" aria-checked="false"><i></i><span>${rich(l)}</span></button>`),t=e.firstChild;t.setAttribute('aria-label',plain_);t.onclick=()=>to(t.getAttribute('aria-checked')==='true'?a:b);ctlSync.push(()=>t.setAttribute('aria-checked',V[k]>(a+b)/2));CT.append(e);continue}
 const vals=pair?[a,b]:glide?[0,1,2,3]:names?[...Array(N).keys()].map(i=>a+i*s):N<=(SEQ.test(l)?12:10)&&s>=1?[...Array(N).keys()].map(i=>a+i*s):null;
 if(vals&&vals.length<=(names?9:12)){const of=names?.every((x,i)=>x===`${i+1} of ${names.length}`),seq=(SEQ.test(l)||of)&&!pair,num=!pair&&(!names||of),idx=of||/^(step|stage|example)$/.test(l),txt=v=>pair?pair[v===a?0:1]:names&&!of?nm(v):idx?vals.indexOf(v)+1:f(v);
  const e=el('div',`cgr${num?' num':''}${vals.length>4||seq||names?' full':''}`,`${pair||/^(step|stage)$/.test(l)?'':`<span class="cl">${rich(l)}</span>`}<div class="cs" role="group"></div>${seq?`<div class="cn"><button type="button" aria-label="Back">${ico('M12 4l-6 6 6 6')}</button><button type="button" class="nxt" aria-label="Next"></button></div>`:''}`),cs=e.querySelector('.cs');cs.setAttribute('aria-label',plain_);
  const B=vals.map(v=>{const x=el('button','',esc(String(txt(v))));x.type='button';if(num)x.setAttribute('aria-label',plain_+' '+txt(v));x.onclick=()=>to(v);cs.append(x);return x}),pos=()=>{let i=0;vals.forEach((v,j)=>{if(Math.abs(v-V[k])<Math.abs(vals[i]-V[k]))i=j});return i};let want=0;
  cs.onkeydown=z=>{const d={ArrowRight:1,ArrowLeft:-1}[z.key];if(!d)return;z.preventDefault();z.stopPropagation();const i=Math.max(0,Math.min(vals.length-1,B.indexOf(document.activeElement)+d));B[i].focus();B[i].click()};
  const[bk,nx]=seq?e.querySelectorAll('.cn button'):[];if(seq){bk.onclick=()=>{if(want>0)to(vals[want-1])};nx.onclick=()=>to(vals[want>=vals.length-1?0:want+1])}
  let was=-1;ctlSync.push(()=>{const i=pos();if(i===was)return;was=want=i;B.forEach((x,j)=>x.setAttribute('aria-pressed',j===i));if(seq){bk.setAttribute('aria-disabled',i===0);const end=i===vals.length-1;nx.setAttribute('aria-label',end?'Start again':'Next');nx.innerHTML=end?ico('M4.500 10a5.500 5.500 0 1 0 1.900-4.200M4 3.500v3.200h3.200'):ico('M8 4l6 6-6 6')}});CT.append(e);continue}
 const count=s>=1&&N<=61&&!/angle|direction/.test(l),e=el('div','cr'+(names?' nm':'')+(count?' ct':''));e.innerHTML=`<span class="cl">${rich(l)}</span>${count?`<button type="button" class="pm" aria-label="Less">${ico('M5 10h10')}</button>`:''}<input type="range" min="${a}" max="${b}" step="${s}" name="${name}-${k}">${count?`<button type="button" class="pm" aria-label="More">${ico('M5 10h10M10 5v10')}</button>`:''}<output></output>`;const r=e.querySelector('input'),o=e.querySelector('output');r.k=k;r.setAttribute('aria-label',plain_);r.oninput=()=>{touch();V[k]=+r.value;draw()};
 if(count){const[m,p]=e.querySelectorAll('.pm');m.onclick=()=>to(Math.max(a,a+(at()-1)*s));p.onclick=()=>to(Math.min(b,a+(at()+1)*s))}
 ctlSync.push(()=>{const v=V[k];if(document.activeElement!==r||+r.value!==v)r.value=v;r.style.setProperty('--p',(100*(v-a)/(b-a))+'%');o.textContent=names?nm(v):f(v)});CT.append(e)}
/* the line under the figure is there from the start, so the text below never moves when the figure is drawn */
if(EQ){EQ.t=eqf?.(V,O_)||'';EQ.innerHTML=EQ.t?eqHtml(EQ.t):''}
let q=null;fig.addEventListener('pointerdown',e=>{if(scene.orbit&&!e.target.closest('[data-c]')){run++;q=[e.clientX,e.clientY];fig.setPointerCapture(e.pointerId)}});fig.addEventListener('pointermove',e=>{if(!q)return;orb.y+=(e.clientX-q[0])*.007;if(e.pointerType==='mouse')orb.p=Math.max(.12,Math.min(1.35,orb.p+(e.clientY-q[1])*.005));q=[e.clientX,e.clientY];draw()});for(const x of['pointerup','pointercancel'])fig.addEventListener(x,()=>q=null);
const hit=d=>{touch();if(tap){const c=tap(V,d,O_);if(c){Object.assign(V,c);draw()}}else{const[i,j]=d.split(',').map(Number);go({ci:i,cj:j},260)}};
fig.addEventListener('keydown',e=>{const c=e.target.closest('[data-c]');if(c&&(e.key==='Enter'||e.key===' ')){e.preventDefault();const d=c.dataset.c;hit(d);G.querySelector(`[data-c="${d}"]`)?.focus()}else if(scene.orbit&&/Arrow(Left|Right)/.test(e.key)){e.preventDefault();orb.y+=e.key==='ArrowLeft'?-.12:.12;draw()}});
fig.addEventListener('click',e=>{const c=e.target.closest('[data-c]');if(c)hit(c.dataset.c)});
/* the same figure on the whole screen */
if(name!=='home'&&name!=='hero'){const z=el('button','big');z.type='button';const set=o=>{host.classList.toggle('full',o);root.classList.toggle('lock',o);z.setAttribute('aria-label',o?'Close the large figure':'Large figure');z.title=o?'Close (Esc)':'Large figure';z.innerHTML=ico(o?'M5 5l10 10M15 5L5 15':'M12 3h5v5M8 17H3v-5M17 3l-6 6M3 17l6-6')};set(false);
 /* on a phone, Back closes the large figure and the reader stays in the lesson */
 let step_=false;const open=()=>{shut?.();set(true);shut=()=>{shut=null;set(false)};try{history.pushState(history.state,'');step_=true}catch{step_=false}},leave=()=>{shut?.();if(step_)history.back()};
 z.onclick=()=>host.classList.contains('full')?leave():open();host.addEventListener('keydown',e=>{if(e.key==='Escape'&&host.classList.contains('full')){e.stopPropagation();leave();z.focus()}});(host.querySelector('.dock')||host).append(z)}
const size=()=>{W=fig.clientWidth;H=fig.clientHeight;svg.setAttribute('viewBox',`0 0 ${W} ${H}`)};
const obs=[];const io=new IntersectionObserver(es=>{const on=es.at(-1).isIntersecting;if(on&&!near_){near_=true;size();draw();const ro=new ResizeObserver(()=>{size();draw()});ro.observe(fig);obs.push(ro);io.disconnect()}},{rootMargin:'700px'});io.observe(fig);obs.push(io);
if(step.from){const o=new IntersectionObserver(es=>{if(es.at(-1).isIntersecting){o.disconnect();if(!played){played=true;go(home,1500)}}},{threshold:.5});o.observe(fig);obs.push(o)}
FT.then(()=>{pool.forEach(d=>d.w=0);near_&&draw()});
/* on paper every figure is drawn, at a fixed size, also those the reader has not scrolled to */
const paper=o=>{fig.style.cssText='';size();if(!W)return;draw();if(EQ){EQ.style.setProperty('--z',1);line()}if(o)fig.style.cssText=`width:${W}px;height:${H}px!important`};
return{line,paper,show(v){touched=played=true;go(v,1100)},off(){run++;clearTimeout(settle);obs.forEach(o=>o.disconnect())}}};
