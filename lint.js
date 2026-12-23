const katex=require('./node_modules/katex');const fs=require('fs');const{SEC,COURSES,SCENES,WORDS,FORM,DRILLS}=require('./dist/_content.js');
const h=fs.readFileSync('src/helpers.js','utf8');const m=eval('('+h.slice(h.indexOf('macros=')+7,h.indexOf('};',h.indexOf('macros='))+1)+')');
let c=0;const t=(id,s,d)=>{s=tidy(s);try{katex.renderToString(s,{displayMode:d,macros:{...m},trust:true,strict:false,throwOnError:true})}catch(e){if(c++<25)console.log('TEX',id,s.slice(0,80),String(e.message).slice(0,90))}};
/* the line under a figure goes through the same function as in the page, for many slider positions */
const src=n=>{const i=h.indexOf('const '+n+'=');return h.slice(i+7+n.length,h.indexOf('\n',i)).replace(/;$/,'')};
const tidy=eval(src('tidy'));let where='';const tex=(s,d)=>{t(where,tidy(s),!!d);return''};const eqHtml=eval(src('eqHtml'));
const line=(id,z)=>{where=id;if(/undefined|NaN(?!\})|\[object/.test(z))console.log('JUNK',id,z.slice(0,90));eqHtml(z)};
const walk=(id,x)=>{if(typeof x==='string'){for(const q of x.matchAll(/\$([^$]+)\$/g))t(id,q[1],false)}else if(Array.isArray(x)){if(x[0]==='m')t(id,x[1],true);else if(x[0]!=='code')x.forEach(y=>walk(id,y))}else if(x&&typeof x==='object')for(const k of Object.keys(x))if(!['fig','see','okf','show'].includes(k))walk(id,x[k])};
const used=new Set;for(const C of COURSES){walk(C.id,[C.lead,C.ch.map(x=>[x.t,x.d||''])]);const s=new Set;for(const x of C.ch)for(const id of x.s){if(!SEC[id])console.log('MISSING',C.id,id);if(s.has(id))console.log('TWICE',C.id,id);s.add(id);used.add(id)}}
for(const id in SEC){walk(id,SEC[id]);if(!used.has(id))console.log('UNUSED',id);const s=SEC[id];if(s.see)for(const x of s.see)if(!SEC[x])console.log('SEE',id,x);
 if(s.fig){const S=SCENES[s.fig.sc];if(!S){console.log('NO SCENE',id,s.fig.sc);continue}const o={...S.o,...s.fig.o},v=structuredClone({...S.base,...s.fig.v,...s.show});try{if(s.okf&&!s.okf(v,o))console.log('GOAL NOT MET BY SHOW',id);if(s.okf&&s.okf(structuredClone({...S.base,...s.fig.v}),o))console.log('GOAL MET AT THE START',id)}catch(e){console.log('GOAL ERR',id,e.message)}
 const eq=s.fig.eq===null?null:s.fig.eq||S.eq;if(eq){const go=v=>{try{const z=eq(v,o);if(z)line(id,z)}catch(e){console.log('EQ ERR',id,e.message)}};go(v);const w=structuredClone({...S.base,...s.fig.v}),C=s.fig.ctl===undefined?S.ctl:s.fig.ctl;go(w);
  const L=typeof C==='function'?C(o,w):C||[];for(const[k,,a,b,st]of L)for(let q=0;q<=6;q++)go({...w,[k]:a+Math.round((b-a)*q/6/st)*st})}}}

/* pictures that must show what the text says */
{const E=[...Array(10)].map((_,i)=>SCENES.flex.fit(i+1)),t=E.map(e=>e.b),m=Math.min(...t),k=t.indexOf(m)+1;if(k<3||k>6||t[9]<2*m)console.log('OVERFITTING NOT VISIBLE',k,t.map(x=>x.toFixed(2)).join(' '));if(E.some((e,i)=>i&&e.a>E[i-1].a+1e-9))console.log('TRAINING ERROR RISES')}
{const K=SCENES.km.run(3),W=K.map(s=>SCENES.km.W(s,SCENES.km.o));if(W.some((w,i)=>i&&w>W[i-1]+1e-9))console.log('KMEANS W RISES')}

/* words, formulas, and the endless practice: 300 random problems of every kind */
for(const w of WORDS){walk('word '+w[0],w.slice(0,4));if(w[5])try{new RegExp(w[5])}catch(e){console.log('WORD PATTERN',w[0])}}
for(const f of FORM){if(f[1][0]!=='`')t('formula '+f[0],f[1],true);walk('formula '+f[0],f.slice(2))}
const seed=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const RND=r=>({i:(a,b)=>a+Math.floor(r()*(b-a+1)),nz(a,b){let x;do x=this.i(a,b);while(!x);return x},of:a=>a[Math.floor(r()*a.length)],mix(a){a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a},r});
const ids=new Set,said=new Set,say=(d,k,x)=>{if(!said.has(d.id+k)){said.add(d.id+k);console.log('DRILL',d.id,k,String(x).slice(0,150))}};
for(const d of DRILLS){if(ids.has(d.id))console.log('DRILL TWICE',d.id);ids.add(d.id);if(!SEC[d.at])say(d,'no such lesson',d.at);if(!d.t[1])say(d,'title vi','');const kinds=new Set;
 for(let i=0;i<300;i++){let q;try{q=d.make(RND(seed(i*7919+d.id.length*31+d.id.charCodeAt(0))))}catch(e){say(d,'throws',e.message);break}
  if(i<40)walk('drill '+d.id,[q.q,(q.a||[]).map(a=>a.slice(0,2)),(q.o||[]).map(o=>o.slice(0,2)),q.s]);
  const txt=JSON.stringify([q.q,(q.a||[]).map(a=>a.slice(0,2)),q.o||[],q.s]);kinds.add(JSON.stringify(q.q));
  if(/undefined|NaN|null|\[object|Infinity/.test(txt))say(d,'junk',txt.match(/.{40}(undefined|NaN|null|\[object|Infinity).{20}/)?.[0]);
  const m=txt.match(/.{12}(\+-|--|\+\+|-\+|\d\.\d{6,}|e-\d).{12}/);if(m&&!/\(-,|\+,-/.test(m[0]))say(d,'signs or digits',m[0]);
  if(!q.s?.length)say(d,'no solution','');for(const b of[...q.q,...q.s])if(b[0]==='p'&&!b[2])say(d,'no VI',b[1]);
  if(!q.a&&!q.o)say(d,'no answer','');
  for(const a of q.a||[]){if(typeof a[2]!=='number'||!isFinite(a[2]))say(d,'value',a);if(Number.isInteger(a[2])&&Math.abs(a[2])>=250&&!(a[3]<1e-6))say(d,'needs exact',a);if(Math.abs(a[2])>1e-9&&Math.abs(a[2])<.0025)say(d,'too small to check',a);const z=[3,4,2].map(k=>String(+Math.abs(a[2]).toFixed(k)));z.push(String(Math.abs(Math.round(a[2]*1000)/1000)));if(!z.some(x=>JSON.stringify(q.s).includes(x)))say(d,'solution never says',a)}
  if(q.o){if(q.o.filter(x=>x[2]).length!==1||q.o.length<3||new Set(q.o.map(x=>x[0])).size<q.o.length)say(d,'options',JSON.stringify(q.o))}}
 if(kinds.size<25)say(d,'few different problems',kinds.size)}
