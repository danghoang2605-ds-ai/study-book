"""Bugs that were found once and must not come back. python3 test_bugs.py [page.html]"""
import asyncio,json,os,sys
from playwright.async_api import async_playwright
PAGE=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'dist/index.html'))
F='file://'+PAGE
CHROME=os.environ.get('CHROME') or next((p for p in('/usr/bin/google-chrome',) if os.path.exists(p)),None)
bad=[]
def ok(name,x):
    print('ok  ' if x else 'FAIL',name,flush=True)
    if not x: bad.append(name)
STORE="JSON.parse(localStorage.getItem('studybook')||'{}')"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME,args=['--no-proxy-server'])
        async def ctx(seed=None,w=1366,init='',**k):
            c=await b.new_context(viewport={'width':w,'height':800},reduced_motion='reduce',**k);c.E=[]
            if seed is not None: await c.add_init_script("if(!sessionStorage.z){sessionStorage.z=1;localStorage.setItem('studybook',"+json.dumps(json.dumps(seed))+")}")
            if init: await c.add_init_script(init)
            return c
        async def page(c,h=''):
            g=await c.new_page();g.set_default_timeout(4000);g.on('pageerror',lambda e:c.E.append(str(e)[:120]));await g.goto(F+h);await g.wait_for_timeout(600);return g
        async def go(g,h): await g.evaluate("h=>{location.hash=h}",h);await g.wait_for_timeout(500)

        # two tabs of the same book
        c=await ctx();a=await page(c,'#stat4220/s1-model');z=await page(c,'#math3300')
        await a.click('#s1-model .star');await a.evaluate("()=>{const t=document.querySelector('#s1-model .nt textarea');t.value='from tab one';t.dispatchEvent(new Event('input',{bubbles:true}))}");await a.wait_for_timeout(200)
        await z.bring_to_front();await z.evaluate("scrollTo(0,3000)");await z.wait_for_timeout(700);S=await z.evaluate(STORE)
        ok('two tabs: the second one keeps the star and the note of the first',S['s'].get('s1-model')==1 and S.get('m',{}).get('s1-model')=='from tab one')
        await z.evaluate("location.hash='stat4220/s1-model'");await z.wait_for_timeout(900);await z.evaluate("()=>{const t=document.querySelector('#s1-model .nt textarea');t.value='from tab two';t.dispatchEvent(new Event('input',{bubbles:true}));document.querySelector('#s1-model .done').click()}")
        await a.bring_to_front();await a.wait_for_timeout(400)
        ok('two tabs: the first one shows the new note and the new tick',await a.evaluate("[document.querySelector('#s1-model .nt textarea').value,document.querySelector('#s1-model .done').getAttribute('aria-pressed')].join()")=='from tab two,true')
        ok('two tabs: no errors',not c.E);await c.close()

        # My notes while the lesson itself is not on the page
        c=await ctx({'v':2,'m':{'s9-clear':'hello','s1-model':'x'}});g=await page(c,'#stat4220/notes');t=g.locator('.nl textarea').last;h=await t.evaluate('e=>e.offsetHeight')
        await t.evaluate("e=>{e.value='1\\n2\\n3\\n4\\n5\\n6';e.dispatchEvent(new Event('input',{bubbles:true}))}")
        ok('My notes: the box grows while you type, without an error',await t.evaluate('e=>e.offsetHeight')>h+40 and not c.E);await c.close()

        # Vietnamese after the glossary, a dotted word and another page
        c=await ctx();g=await page(c,'#stat4220/s1-model');await g.click('#gb');await g.wait_for_timeout(200);await g.click('#glx');await go(g,'');await g.click('#bvi');await g.wait_for_timeout(200)
        ok('Vietnamese switches on after the glossary was open',await g.evaluate("document.documentElement.classList.contains('vi-on')") and not c.E);await c.close()

        # a figure on the whole screen and the Back button
        c=await ctx(w=390,is_mobile=True,has_touch=True);g=await page(c,'#stat4220/s1-model');await go(g,'stat4220/reg-ls');await g.click('#reg-ls .big');await g.wait_for_timeout(200);full="!!document.querySelector('.stage.full')||document.documentElement.classList.contains('lock')"
        ok('the large figure opens',await g.evaluate(full));await g.go_back();await g.wait_for_timeout(500)
        ok('Back closes the large figure and stays in the lesson',not await g.evaluate(full) and 'reg-ls' in await g.evaluate('location.hash'))
        await g.click('#reg-ls .big');await g.wait_for_timeout(200);await g.click('#reg-ls .big');await g.wait_for_timeout(300)
        ok('its own button closes it and stays in the lesson',not await g.evaluate(full) and 'reg-ls' in await g.evaluate('location.hash'))
        await g.click('#reg-ls .big');await g.wait_for_timeout(200);await go(g,'math3300/la-dot')
        ok('a link away from the large figure leaves the page free to scroll',not await g.evaluate(full) and not c.E);await c.close()

        # the glossary is open and the reader goes back
        c=await ctx();g=await page(c,'#math3300');await go(g,'stat4220/s1-model');await g.keyboard.press('g');await g.wait_for_timeout(200);o=await g.locator('dialog[open]').count();await g.go_back();await g.wait_for_timeout(500)
        ok('Back closes the glossary',o==1 and await g.locator('dialog[open]').count()==0 and not c.E);await c.close()

        # more than 20 questions are due
        c=await ctx();g=await page(c);q=await g.evaluate("()=>{const q={};let n=0;for(const id in SEC)(SEC[id].qc||[]).forEach((_,i)=>{if(n<35){q[id+'#'+i]=[0,1,1,0,0,1];n++}});return q}");await c.close()
        c=await ctx({'v':2,'q':q});g=await page(c,'#review');n=0
        async def answer():
            k=0
            while await g.locator('.ses .qz').count() and k<60:
                await g.evaluate("()=>{const e=document.querySelector('.ses .qz'),k=e.dataset.q.split('#'),j=SEC[k[0]].qc[k[1]].o.findIndex(o=>o[4]);e.querySelector('[data-j=\"'+j+'\"]').click();document.querySelector('.nx .bt').click()}");k+=1
            return k
        n=await answer();t=await g.inner_text('#ses');ok('review: after 20 questions it says that 15 are left for today',n==20 and '15' in t and await g.locator('#more').count()==1)
        if await g.locator('#more').count(): await g.click('#more');n=await answer()
        ok('review: the other 15 follow',n==15 and await g.locator('#more').count()==0 and not c.E);await c.close()

        # the page stays open until the next morning
        for h,where in(('','#homeText'),('stat4220/review','#ses')):
            c=await b.new_context();c.E=[];g=await c.new_page();g.on('pageerror',lambda e:c.E.append(str(e)));await g.clock.install(time='2027-01-15T21:00:00');d=await g.evaluate("Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5)")
            await c.add_init_script("if(!sessionStorage.z){sessionStorage.z=1;localStorage.setItem('studybook','"+json.dumps({'v':2,'q':{'s1-model#0':[0,d+1,1,0,0,1]}})+"')}")
            await g.goto(F+'#'+h);await g.clock.run_for(1000);t=await g.inner_text(where);await g.clock.set_system_time('2027-01-16T08:00:00');await g.evaluate("document.dispatchEvent(new Event('visibilitychange'))");await g.clock.run_for(500);u=await g.inner_text(where)
            ok(f'the next morning the open page shows the questions of the day ({h or "first page"})',('1 question' in u and '1 question' not in t if not h else 'Next review' in t and '1 / 1' in u) and not c.E);await c.close()

        # new numbers are really new
        c=await ctx();g=await page(c,'#csci2610/practice');await g.select_option('#skill','binom')
        n=await g.evaluate("()=>{let L=[],r=0;for(let i=0;i<150;i++){const t=document.querySelector('.ses .pq').textContent;if(L.slice(-8).includes(t))r++;L.push(t);document.querySelector('.nx .bt').click()}return r}")
        ok('endless practice does not repeat one of the last eight problems',n==0 and not c.E);await c.close()

        # what the result of a test says
        c=await ctx();g=await page(c,'#csci2610/test');await g.click('#ts .bt');await g.wait_for_timeout(200)
        await g.evaluate("()=>document.querySelectorAll('.paper .qz').forEach(e=>{const k=e.dataset.q.split('#'),j=SEC[k[0]].qc[k[1]].o.findIndex(o=>o[4]);e.querySelector('[data-j=\"'+j+'\"]').click()})");await g.click('.hand .bt');await g.wait_for_timeout(200);t=await g.inner_text('#res')
        ok('only number problems were wrong: the result does not promise them for the review','review tomorrow' not in t and 'new numbers' in t and not c.E);await c.close()

        # printing a course in the dark
        c=await ctx();await c.add_init_script("try{localStorage.setItem('sb-theme','dark')}catch{}");g=await page(c,'#stat4220/s5-table');await g.evaluate("dispatchEvent(new Event('beforeprint'))")
        n=await g.evaluate("()=>{const F=[...document.querySelectorAll('#book .fig')];return[F.length,F.filter(f=>f.querySelector('svg').firstChild.childElementCount===0).length,document.querySelectorAll('#book .wait').length,document.documentElement.dataset.theme]}")
        ok('on paper all figures are drawn, in light colors',n[0]>50 and n[1:]==[0,0,'light']);await g.evaluate("dispatchEvent(new Event('afterprint'))");await g.wait_for_timeout(400)
        ok('after printing the screen looks as before',await g.evaluate("document.documentElement.dataset.theme")=='dark' and await g.evaluate("getComputedStyle(document.querySelector('#s5-table .fig')).height")!='290px' and '5.3' in await g.inner_text('#here') and not c.E);await c.close()

        # a saved place that is not in the course (any more)
        for at in('d9-props','constructor','gone'):
            c=await ctx({'v':2,'last':'stat4220','at':{'stat4220':at}});g=await page(c);h=len(await g.inner_text('#homeText'));await go(g,'stat4220')
            ok(f'the first page opens with the saved place "{at}"',h>200 and len(await g.inner_text('#last'))>5 and not c.E);await c.close()

        # addresses
        c=await ctx();g=await page(c);await go(g,'stat4220/constructor');ok('an unknown address opens the course',await g.title()=='STAT 4220 · Study book')
        await go(g,'');await go(g,'stat4220%2Fs6-table');ok('an address with %2F opens the lesson',await g.evaluate('document.body.className')=='book' and '6.2' in await g.inner_text('#here'));await c.close()

        # progress files
        async def load(data,seed=None):
            c=await ctx(seed);g=await page(c);await g.set_input_files('#impf',{'name':'p.json','mimeType':'application/json','buffer':data.encode()});await g.wait_for_timeout(300);return c,g,(await g.inner_text('.io')).replace('\n',' ')
        c,g,t=await load('{"a":1}');ok('a file that is no progress file is refused','could not be read' in t);await c.close()
        c,g,t=await load(json.dumps({'v':2,'d':{'s1-model':1},'t':[['stat4220',1,'<img src=x onerror=window.HACK=1>',2],['stat4220',1,10,7]]}));ok('a good file says that it is loaded','loaded' in t.lower());await go(g,'stat4220/test')
        ok('a file cannot put code on the page',await g.evaluate('window.HACK===undefined') and '7 of 10' in await g.inner_text('#tool') and not c.E);await c.close()
        c,g,t=await load(json.dumps({'v':2,'q':{'s1-model#0':[-7,0,1,0,0,1]}}));await go(g,'stat4220/review');await g.evaluate("()=>{const e=document.querySelector('.ses .qz'),k=e.dataset.q.split('#'),j=SEC[k[0]].qc[k[1]].o.findIndex(o=>o[4]);e.querySelector('[data-j=\"'+j+'\"]').click()}");x=(await g.evaluate(STORE))['q']['s1-model#0'];ok('an odd step in a file still gives a next day',isinstance(x[1],int) and x[1]>0);await c.close()

        # a browser that does not save, and one without popovers
        c=await ctx(init="Storage.prototype.setItem=()=>{throw new Error('quota')}");g=await page(c);ok('when the browser cannot save, the page says so','Progress is saved in this browser' not in await g.inner_text('.io') and not c.E);await c.close()
        c=await ctx(init="delete HTMLElement.prototype.showPopover;delete HTMLElement.prototype.hidePopover;const m=Element.prototype.matches;Element.prototype.matches=function(s){if(s.includes('popover-open'))throw new DOMException('x','SyntaxError');return m.call(this,s)}");g=await page(c,'#stat4220/reg-t');await g.wait_for_timeout(1000)
        n=len(await g.inner_text('#book'))
        if n>500: await g.evaluate("()=>{document.getElementById('pop').removeAttribute('popover');document.querySelector('#reg-t .wd').click()}");await g.wait_for_timeout(100)
        ok('an older browser shows the lesson and the meaning of a word',n>500 and await g.evaluate("document.getElementById('pop').offsetHeight>0&&document.getElementById('pop').innerText.length>30") and not c.E);await c.close()

        # numbers that readers type
        c=await ctx();g=await page(c,'#csci2610/d6-prac');await g.wait_for_timeout(500)
        async def typed(sec,pr,k,v): return await g.evaluate("([s,p,k,v])=>{const x=document.querySelectorAll('#'+s+' [data-p=\"'+p+'\"] .fill input')[k];x.value=v;x.dispatchEvent(new Event('input',{bubbles:true}));return x.parentNode.className}",[sec,pr,k,v])
        ok('a count that is off by one is wrong',[await typed('d6-prac',1,0,v) for v in('968','970','969','546')]==['','','yes',''] and await typed('d6-prac',2,0,'50401')=='')
        ok('50,400 and 50400 are the same',await typed('d6-prac',2,0,'50,400')=='yes' and await typed('d6-prac',2,0,'50400')=='yes')
        ok('9.69e2, 969.0 and x = 969 are read',[await typed('d6-prac',1,0,v) for v in('9.69e2','969.0','x = 969','1 937/2')]==['yes','yes','yes','']);
        ok('a mixed number is read: 968 2/2',await typed('d6-prac',1,0,'968 2/2')=='yes');await c.close()
        await b.close()
    print(len(bad),'failed',bad)
    sys.exit(bool(bad))
asyncio.run(main())
