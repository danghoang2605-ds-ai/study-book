import asyncio,sys,json,os
from playwright.async_api import async_playwright
U='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'dist/index.html'))
CHROME=os.environ.get('CHROME') or next((p for p in('/usr/bin/google-chrome',) if os.path.exists(p)),None)
OVER="""()=>{const out=[];const W=document.documentElement;if(W.scrollWidth>W.clientWidth+1)out.push('PAGE '+W.scrollWidth);
const ids=e=>e.closest('[data-s]')?.id||'hero';
for(const e of document.querySelectorAll('#book .katex-html')){const w=e.closest('td,th')?e.closest('.tb'):e.closest('.m,p,li,h3,.pq>div,button,label,.eq,.os,.why');if(!w||!w.clientWidth||e.closest('svg,.stage .lab'))continue;const R=w.getBoundingClientRect();let a=1e9,b=-1e9;for(const k of e.children){if(k.classList.contains('newline'))continue;const r=k.getBoundingClientRect();if(!r.width)continue;a=Math.min(a,r.left);b=Math.max(b,r.right)}if(b>R.right+2||a<R.left-2)out.push(ids(e)+' '+w.className+'/'+w.tagName+' over '+Math.round(b-R.right)+' '+e.parentNode.querySelector('annotation')?.textContent.slice(0,60))}
for(const e of document.querySelectorAll('#book .tb,#book pre'))if(e.clientHeight&&e.scrollHeight>e.clientHeight)out.push(ids(e)+' '+(e.className||e.tagName)+' vertical scrollbar +'+(e.scrollHeight-e.clientHeight));
for(const e of document.querySelectorAll('#book .tb,#book pre'))if(e.scrollWidth>e.clientWidth+2)out.push(ids(e)+' '+(e.className||e.tagName)+' scroll +'+(e.scrollWidth-e.clientWidth));
return out}"""
async def main():
    mode=sys.argv[1];only=sys.argv[2:] 
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME,args=['--no-proxy-server'])
        w,h=(1366,800) if mode=='d' else (390,800)
        c=await b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce'); pg=await c.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(U+'?all');await pg.wait_for_timeout(500)
        cs=await pg.evaluate("COURSES.map(c=>c.id)")
        if mode=='m' or 'vi' in only: await pg.click('#bvi')
        for k in cs:
            await pg.evaluate(f"location.hash='{k}'");await pg.wait_for_timeout(1500)
            await pg.evaluate("document.querySelectorAll('#book details').forEach(d=>d.open=true)");await pg.wait_for_timeout(700)
            print(k,'red latex',await pg.evaluate("[...document.querySelectorAll('.katex-error')].map(e=>e.closest('[data-s]')?.id)"));o=await pg.evaluate(OVER);print(k,'overflow',len(o));[print('   ',x) for x in o[:25]]
            # every goal, every problem
            r=await pg.evaluate("""async()=>{const bad=[];const sl=t=>new Promise(r=>setTimeout(r,t));
 for(const s of document.querySelectorAll('#book [data-s]')){const id=s.id,q=SEC[id];const g=s.querySelector('.goal');
  if(g&&!g.classList.contains('ok')){g.scrollIntoView({block:'center'});await sl(60);g.querySelector('button').click();let n=0;while(!g.classList.contains('ok')&&n++<50)await sl(60);if(!g.classList.contains('ok'))bad.push('goal '+id)}
  (q.qc||[]).forEach((x,i)=>{const e=s.querySelector(`.qk [data-q="${id}#${i}"]`);if(!e){bad.push('no question '+id+i);return}if(e.classList.contains('ok')||e.classList.contains('seen'))return;const B=[...e.querySelectorAll('[data-j]')],W=B.find(b=>!x.o[b.dataset.j][4]),K=B.find(b=>x.o[b.dataset.j][4]);if(B.length!==x.o.length)bad.push('options '+id+i);
   W.click();if(!W.parentNode.querySelector('.rs')?.textContent.trim()||e.classList.contains('ok'))bad.push('wrong option '+id+i);K.click();if(!e.classList.contains('ok')||!K.parentNode.querySelector('.rs')?.textContent.trim())bad.push('right option '+id+i)});
  (q.pr||[]).forEach((x,i)=>{const e=s.querySelector(`[data-p="${i}"]`);if(e.classList.contains('solved'))return;const I=[...e.querySelectorAll('.fill input')];
   I.forEach((n,j)=>{n.value='987.6';n.dispatchEvent(new Event('input'))});if(I.length&&e.classList.contains('solved'))bad.push('accepts wrong '+id+i);
   I.forEach((n,j)=>{const v=x.a[j][2];n.value=String(+(+v).toFixed(Math.abs(v)<1?3:2));n.dispatchEvent(new Event('input'))});
   if(x.o){const W=x.o.findIndex(o=>!o[2]);e.querySelector(`.os [data-j="${W}"]`).click();if(e.classList.contains('solved'))bad.push('wrong ok '+id+i);e.querySelector(`.os [data-j="${x.o.findIndex(o=>o[2])}"]`).click()}
   if(!e.classList.contains('solved'))bad.push('not solved '+id+' '+i)});
  if(!isDoneX(id)&&(g||q.pr||q.qc))bad.push('not done '+id)}return bad}""".replace("isDoneX(id)","document.querySelector(`[data-s=\"${id}\"] .done`).getAttribute('aria-pressed')==='true'"))
            print(k,'interaction problems',r)
            await pg.wait_for_timeout(1500);o=await pg.evaluate(OVER);o=[x for x in o];print('   after:',o)
        await pg.reload();await pg.wait_for_timeout(2500);await pg.evaluate("location.hash=''");await pg.wait_for_timeout(800)
        print('progress after reload',await pg.evaluate("[...document.querySelectorAll('#homeText svg')].map(e=>e.getAttribute('aria-label'))"))
        print('JS errors',set(errs));await b.close()
asyncio.run(main())
