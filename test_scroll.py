# phones: only the lessons near the reader are built, and the text being read never moves by itself
import asyncio,os
from playwright.async_api import async_playwright
U='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'dist/index.html'))
CHROME=os.environ.get('CHROME') or next((p for p in('/usr/bin/google-chrome',) if os.path.exists(p)),None)
bad=[]
def ok(name,x,info=''):
    print('ok  ' if x else 'FAIL',name,info)
    if not x: bad.append(name)
READ="""async([dir,step,n,pause])=>{const raf=()=>new Promise(r=>requestAnimationFrame(r));let worst=0,where='',blank=0;const pick=()=>{for(const s of document.querySelectorAll('#book [data-s]:not(.wait)'))for(const e of s.querySelectorAll('h3,li,p,tr')){const r=e.getBoundingClientRect();if(r.height&&r.top>120&&r.top<innerHeight-80&&!e.closest('.fs_,.goal'))return e}return null};
 for(let i=0;i<n;i++){const e=pick();scrollBy({top:dir*step,behavior:'instant'});const y=e?.getBoundingClientRect().top;await raf();await raf();if(pause)await new Promise(r=>setTimeout(r,pause));if(e?.isConnected){const d=e.getBoundingClientRect().top-y;if(Math.abs(d)>Math.abs(worst)){worst=Math.round(d);where=e.closest('[data-s]').id}}
  for(const s of document.querySelectorAll('.wait')){const r=s.getBoundingClientRect();if(r.top+90<innerHeight&&r.bottom>60)blank++}}return[worst,where,blank]}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME,args=['--no-proxy-server'])
        for W,vi in((390,0),(390,1),(990,0),(1366,1)):
            c=await b.new_context(viewport={'width':W,'height':844 if W<700 else 800},is_mobile=W<700,has_touch=W<700);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
            await g.goto(U);await g.wait_for_timeout(300)
            if vi: await g.click('#bvi')
            top=lambda:g.evaluate("Math.round(document.getElementById(location.hash.split('/')[1]).getBoundingClientRect().top)")
            for h in('stat4220/s3-f','csci3360/c7-model','math3300/m4-imt','csci2610/d4-euclid','stat4365/pd-merge'):
                await g.evaluate(f"location.hash='{h}'");await g.wait_for_timeout(1500);t=await top();n=await g.evaluate("document.querySelectorAll('*').length")
                ok(f'{W} {vi} {h}: opens at its title, small page',abs(t-76)<3 and n<16000,(t,n))
                d=await g.evaluate(READ,[1,300,50,60]);u=await g.evaluate(READ,[-1,300,90,60]);ok('   reading down and up',abs(d[0])<4 and abs(u[0])<4 and not d[2] and not u[2],(d,u))
                await g.evaluate(READ,[1,900,30,0]);await g.evaluate(READ,[-1,900,60,0]);await g.wait_for_timeout(3000);f=await g.evaluate("document.querySelectorAll('#book [data-s]:not(.wait)').length");ok('   far lessons are taken away again',f<=16,f)
            # a reload, also when the phone closed the page, comes back to the same line
            await g.evaluate("location.hash='stat4220/s3-multi'");await g.wait_for_timeout(1200);await g.evaluate("scrollBy(0,700)");await g.wait_for_timeout(900)
            L="(()=>{for(const e of document.querySelectorAll('#book h3,#book li,#book p')){const r=e.getBoundingClientRect();if(r.top>150&&r.height)return[e.textContent.slice(0,40),Math.round(r.top)]}})()"
            x=await g.evaluate(L);await g.evaluate("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))");await g.reload();await g.wait_for_timeout(1500);y=await g.evaluate(L);ok(f'{W} {vi} a reload keeps the line',x[0]==y[0] and abs(x[1]-y[1])<6,(x,y))
            await g.evaluate("scrollBy(0,500)");await g.wait_for_timeout(300);await g.evaluate("document.querySelector('nav a[aria-current]')?.click()");await g.wait_for_timeout(500);ok('   the link of the open lesson goes to its title',abs(await top()-76)<3,await top())
            ok('   no script errors',not E,E[:2]);await c.close()
        g=await b.new_page();await g.goto(U+'#math3300/m1-elim');await g.wait_for_timeout(900);await g.evaluate("dispatchEvent(new Event('beforeprint'))");ok('printing gets the whole course',await g.evaluate("document.querySelectorAll('.wait').length")==0)
        print(len(bad),'failed',bad);await b.close()
asyncio.run(main())
