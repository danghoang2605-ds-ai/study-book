/* ---- navigation ---- */
$('pick').innerHTML='<option value="">All courses</option>'+COURSES.map(c=>`<option value="${c.id}">${c.code}</option>`).join('');$('pick').onchange=e=>{location.hash=e.target.value};
const wide=()=>innerWidth>1080;let nav=true;try{nav=localStorage.getItem('sb-nav')!=='0'}catch{}
const side=()=>{root.classList.toggle('nav-off',!nav);$('menu').setAttribute('aria-expanded',wide()?nav:$('toc').classList.contains('show'))};
const menu=o=>{$('toc').classList.toggle('show',o);side()};
$('menu').onclick=()=>{if(!wide())return menu(!$('toc').classList.contains('show'));const a=document.body.className==='book'?anchor():null;nav=!nav;try{localStorage.setItem('sb-nav',nav?'1':'0')}catch{}side();lay($('book'));fit($('tool'));a?.();pump()};side();
const hop=d=>{const i=order.indexOf(cur),x=order[Math.max(0,Math.min(order.length-1,i+d))];if(course&&x)location.hash=course.id+'/'+x};$('toc').addEventListener('click',e=>{if(e.target.closest('a'))menu(false)});
$('look').onclick=find;$('gb').onclick=glos;$('glx').onclick=()=>$('gl').close();$('gl').addEventListener('click',e=>{if(e.target===$('gl')||e.target.closest('a'))$('gl').close()});$('fq').oninput=seek;$('fq').onkeydown=e=>{if(e.key==='Escape'){e.preventDefault();$('find').close()}else if(e.key==='Enter'){e.preventDefault();$('hits').querySelector('a')?.click()}};$('find').addEventListener('click',e=>{if(e.target===$('find')||e.target.closest('a'))$('find').close()});
$('book').addEventListener('click',e=>{const w=e.target.closest('.wd');if(w)openPop(w)});$('book').addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.classList.contains('wd')){e.preventDefault();openPop(e.target)}});$('pop').addEventListener('click',e=>{if(e.target.closest('a'))closePop()});
addEventListener('keydown',e=>{if(e.key==='Escape')menu(false);if(e.target.closest?.('input,select,textarea,dialog')||e.ctrlKey||e.metaKey||e.altKey)return;if(e.key==='/'){e.preventDefault();find()}else if(e.key==='g')glos();else if(e.key==='['&&course)$('menu').click();else if((e.key==='n'||e.key==='p')&&document.body.className==='book')hop(e.key==='n'?1:-1);else if(keyQ&&/^[1-4]$/.test(e.key))keyQ.querySelectorAll('.ol button')[e.key-1]?.click()});
let rw=innerWidth,rt=0;addEventListener('resize',()=>{if(innerWidth===rw)return;rw=innerWidth;side();clearTimeout(rt);rt=setTimeout(()=>{const a=document.body.className==='book'?anchor():null;lay($('book'));reguess();fit($('tool'));a?.();pump()},200)});
let tick=0;addEventListener('scroll',()=>{moved=performance.now();goingUp=scrollY<lastY;lastY=scrollY;if(!tick)tick=requestAnimationFrame(()=>{tick=0;follow();closePop();pump()})},{passive:true});
const goTo=(b,o)=>{if(b&&where[b]&&$(b)){fill(b);$(b).scrollIntoView({behavior:'instant'});if(o)scrollBy({top:o,behavior:'instant'})}else scrollTo(0,0)};
const route=()=>{const[a,b]=location.hash.slice(1).split('/'),c=COURSES.find(x=>x.id===a);menu(false);closePop();if(!c){if(PAGE[a]&&(a==='review'||a==='words'))openTool(a,null);else openHome();scrollTo(0,0);return}if(course!==c)openCourse(c);if(PAGE[b]){openTool(b,c);scrollTo(0,0);return}keyQ=null;document.querySelectorAll('nav [data-t][aria-current]').forEach(a=>a.removeAttribute('aria-current'));document.body.className='book';document.title=c.code+' · Study book';$('pick').value=c.id;goTo(b);cur='~';follow();clearTimeout(nextT);nextT=setTimeout(pump,40)};
addEventListener('hashchange',route);try{history.scrollRestoration='manual'}catch{}
/* the link of the lesson you're already in goes to its title */
document.addEventListener('click',e=>{const a=e.target.closest?.('a[href^="#"]');if(a&&a.hash===location.hash&&!e.ctrlKey&&!e.metaKey){e.preventDefault();route()}});
document.addEventListener('visibilitychange',()=>{const e=document.hidden&&cur&&cur!=='~'&&$(cur);if(e)mark(Math.round(76-e.getBoundingClientRect().top))});
let hand=false;for(const k of['wheel','touchmove','keydown'])addEventListener(k,()=>{hand=true},{passive:true,once:true});
const back=history.state?.o,first=location.hash;chrome();route();if(back)goTo(location.hash.split('/')[1],back);
FT.then(()=>{if(document.body.className!=='book')return;const same=!hand&&location.hash===first,a=same?null:anchor();lay($('book'));if(same)goTo(first.split('/')[1],back);else a?.();pump()});

/* ---- a newer version on the website ---- */
if(location.protocol.startsWith('http')){let seen=0;const page=location.pathname+location.search,look=async()=>{if(document.hidden||Date.now()-seen<60000)return;seen=Date.now();try{const r=await fetch('version.txt?t='+seen,{cache:'no-store'}),v=(await r.text()).trim();if(r.ok&&/^[0-9a-f]{10}$/.test(v)&&v!=='/*VERSION*/'){$('upd').textContent=vi?'Có bản mới · Cập nhật':'New version · Update';$('upd').hidden=false}}catch{}};
$('upd').onclick=async()=>{$('upd').disabled=true;try{await(await fetch(page,{cache:'reload'})).text()}catch{}location.reload()};look();document.addEventListener('visibilitychange',look)}
