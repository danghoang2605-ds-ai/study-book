const katex=require('./node_modules/katex');const fs=require('fs');const{SEC,COURSES,SCENES}=require('./dist/_content.js');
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
