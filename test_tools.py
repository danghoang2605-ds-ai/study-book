# the study tools: review, practice, test, cheat sheet, words, search, saved progress
import asyncio,json,os
from playwright.async_api import async_playwright
U='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'dist/index.html'))
CHROME=os.environ.get('CHROME') or next((p for p in('/usr/bin/google-chrome',) if os.path.exists(p)),None)
bad=[]
def ok(name,x):
    print('ok  ' if x else 'FAIL',name)
    if not x: bad.append(name)
ANS="const right=e=>{const[a,b]=e.dataset.q.split('#');return[...e.querySelectorAll('[data-j]')].find(x=>SEC[a].qc[b].o[x.dataset.j][4])},wrong=e=>{const[a,b]=e.dataset.q.split('#');return[...e.querySelectorAll('[data-j]')].find(x=>!SEC[a].qc[b].o[x.dataset.j][4])};"
DAY="Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5)"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME,args=['--no-proxy-server'])
        c=await b.new_context(viewport={'width':1366,'height':800},accept_downloads=True,reduced_motion='reduce');pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)))
        ev=pg.evaluate;wait=pg.wait_for_timeout
        async def go(h): await ev(f"location.hash='{h}'");await wait(600)
        store=lambda:ev("JSON.parse(localStorage.getItem('studybook')||'{}')")
        await pg.goto(U);await wait(400)
        ok('Vietnamese is off at the start',not await ev("document.documentElement.classList.contains('vi-on')"))
        # quick check -> schedule
        await go('csci3360/la-dot');n=await ev("SEC['la-dot'].qc.length")
        await ev("()=>{"+ANS+"const L=[...document.querySelectorAll('#la-dot .qz')];wrong(L[0]).click();right(L[0]).click();L.slice(1).forEach(e=>right(e).click())}")
        S=await store();d=await ev(DAY);ok('a miss comes back tomorrow',S['q']['la-dot#0'][1]==d+1 and S['q']['la-dot#0'][4]==1);ok('a right answer comes back tomorrow, one step up',S['q']['la-dot#1'][:2]==[0,d+1]);ok('the right answer was found in the end',S['q']['la-dot#0'][5]==1)
        ok('questions alone do not finish a lesson with a figure',await ev("document.querySelector('#la-dot .done').getAttribute('aria-pressed')")=='false')
        await ev("document.querySelector('#la-dot .goal button').scrollIntoView({block:'center'})");await wait(300);await ev("document.querySelector('#la-dot .goal button').click()");await wait(2600)
        ok('goal and questions finish it',await ev("document.querySelector('#la-dot .done').getAttribute('aria-pressed')")=='true')
        await go('math3300/la-dot');ok('and it counts in MATH 3300',await ev("document.querySelector('#la-dot .done').getAttribute('aria-pressed')")=='true')
        # two days later
        await ev("()=>{const s=JSON.parse(localStorage.getItem('studybook'));for(const k in s.q)s.q[k][1]-=2;localStorage.setItem('studybook',JSON.stringify(s))}");await pg.reload();await wait(500)
        await go('math3300/review');ok('review shows what is due',await ev("document.querySelector('.ses .pg span').textContent")==f'1 / {n}');ok('the badge counts it',await ev("document.querySelector('nav [data-due]').textContent")==str(n))
        await ev("()=>{"+ANS+"wrong(document.querySelector('.ses .qz')).click();right(document.querySelector('.ses .qz')).click();document.querySelector('.nx .bt').click()}")
        ok('a missed question is asked once more at the end',await ev("document.querySelector('.ses .pg span').textContent")==f'2 / {n+1}')
        i=await ev("()=>{"+ANS+"const e=document.querySelector('.ses .qz');return[...e.querySelectorAll('[data-j]')].indexOf(right(e))+1}");await pg.keyboard.press(str(i));ok('keys 1 to 4 answer',await ev("!!document.querySelector('.ses .ok .rs')"))
        for _ in range(n+3): await ev("()=>{"+ANS+"const e=document.querySelector('.ses .qz');if(e){right(e).click();document.querySelector('.nx .bt').click()}}")
        t=await pg.inner_text('#ses');ok('the end of a session tells the result',f'of {n} right at the first try' in t and 'Next review' in t)
        S=await store();ok('a second right answer waits three days',[3 for k,x in S['q'].items() if x[0]==1 and x[1]==d+3]!=[])
        # practice
        await go('math3300/practice');await pg.select_option('#skill','inv');q1=await pg.inner_text('.ses .pq');await pg.click('.nx .bt');q2=await pg.inner_text('.ses .pq');ok('new numbers',q1!=q2)
        ok('a wrong number is not accepted',await ev("()=>{const I=[...document.querySelectorAll('.ses input')];I.forEach(x=>{x.value='77.7';x.dispatchEvent(new Event('input',{bubbles:true}))});return!document.querySelector('.ses .solved')}"))
        await pg.click('.nx .bt');await pg.locator('.ses .fill input').last.click();await pg.keyboard.type('77.7');await pg.keyboard.press('Enter');ok('Enter marks a wrong number',await pg.locator('.ses .fill input').last.get_attribute('aria-invalid')=='true')
        # mixed test
        await go('csci2610/test');await pg.click('#none');await pg.click('#ts .bt');ok('a test needs a chapter',await ev("!!document.querySelector('#ts')"));await pg.check('[name=ch][value="3"]');await pg.click('#ts .bt');await wait(300)
        L=await ev("[...document.querySelectorAll('.paper>li')].length");ok('ten questions',L==10);ok('only chapter 4',await ev("[...document.querySelectorAll('.paper .qz')].every(e=>COURSES.find(c=>c.id==='csci2610').ch[3].s.includes(e.dataset.q.split('#')[0]))"))
        ok('no answer is shown before handing in',await ev("()=>{document.querySelectorAll('.paper .qz .ol').forEach(e=>e.querySelector('button').click());return!document.querySelector('.paper .rs,.paper .yes,.paper .no')&&getComputedStyle(document.querySelector('.paper details')||document.body).display!=='flex'}"))
        await ev("()=>{"+ANS+"document.querySelectorAll('.paper .qz').forEach(e=>right(e).click())}");k=await ev("document.querySelectorAll('.paper .qz').length");await pg.click('.hand .bt');await wait(300)
        ok('the score counts right answers',await pg.inner_text('.score b')==str(k));S=await store();ok('the result is saved',S['t'][-1][0]=='csci2610' and S['t'][-1][2:]==[10,k])
        # cheat sheet, words, search
        await go('stat4365/formulas');await pg.click('#cov');ok('formulas can be covered',await ev("getComputedStyle(document.querySelector('.cv>*')).visibility")=='hidden');await pg.click('.cv >> nth=0');ok('and opened one by one',await ev("getComputedStyle(document.querySelector('.cv>*')).visibility")=='visible')
        await go('stat4365/words');a=await ev("document.querySelectorAll('.wl>div').length");await pg.fill('#wf','đường');ok('words can be found in Vietnamese',0<await ev("[...document.querySelectorAll('.wl>div')].filter(e=>!e.hidden).length")<a)
        await ev("document.activeElement.blur()");await pg.keyboard.press('/');await pg.keyboard.type('hoi quy');await wait(200);ok('search without accents',await ev("document.querySelectorAll('#hits .hl li').length")>0)
        await pg.fill('#fq','bayes');await pg.keyboard.press('Enter');await wait(700);ok('Enter opens the first lesson','/' in await ev("location.hash") and not await ev("document.querySelector('#find').open"))
        await pg.click('#look');await pg.fill('#fq','zzzz');ok('nothing found is said',"Nothing was found" in await pg.inner_text('#hits'));await pg.keyboard.press('Escape');ok('one Escape closes the search',not await ev("document.querySelector('#find').open"))
        await go('stat4220/reg-t');await wait(1500);await pg.click('#reg-t .wd >> nth=0');ok('a dotted word opens its meaning',len(await pg.inner_text('#pop'))>30)
        # steps as buttons, contents, large figure, star and note
        await go('csci3360/py-names');await wait(700);st="document.querySelector('#py-names .stage')"
        ok('steps are numbered buttons',await ev(st+".querySelectorAll('.cs button').length")==5 and await ev(st+".querySelectorAll('input').length")==0)
        await pg.click('#py-names .cs button >> nth=3');ok('step 4 can be chosen directly',await ev(st+".querySelector('[aria-pressed=true]').textContent")=='4')
        await pg.click('#py-names .nxt');await pg.click('#py-names .nxt');ok('next goes on and starts again after the end',await ev(st+".querySelector('[aria-pressed=true]').textContent")=='1')
        w=await ev("document.querySelector('#book').clientWidth");h=await ev("document.querySelector('#py-names').getBoundingClientRect().top");await pg.mouse.click(44,28);await wait(300);ok('the contents can be closed',await ev("document.querySelector('#book').clientWidth")>w+200);ok('the lesson stays in place',abs(await ev("document.querySelector('#py-names').getBoundingClientRect().top")-h)<90)
        await pg.reload();await wait(900);ok('and stay closed',await ev("getComputedStyle(document.querySelector('#toc')).display")=='none');await ev("document.activeElement.blur()");await pg.keyboard.press('[');ok('a key opens them',await ev("getComputedStyle(document.querySelector('#toc')).display")!='none')
        await ev("document.querySelector('#py-names .stage').scrollIntoView({block:'center'})");await wait(500);await pg.click('#py-names .big');await wait(200);ok('a large figure',await ev(st+".getBoundingClientRect().width")>=1300);await pg.click('#py-names .nxt');await pg.keyboard.press('Escape');ok('Escape closes it',not await ev(st+".classList.contains('full')"))
        await pg.click('#py-names .star');await pg.click('#py-names .nb');await pg.keyboard.type('two labels <b>one</b> list');await go('csci3360/notes');ok('star and note are on My notes',await ev("document.querySelector('.nl textarea').value")=='two labels <b>one</b> list' and await ev("!!document.querySelector('.nl .on')"))
        await go('csci3360/py-names');await ev("document.activeElement.blur()");await pg.keyboard.press('n');await wait(500);ok('n goes to the next lesson',await ev("(L=>location.hash.endsWith(L[L.indexOf('py-names')+1]))(COURSES.find(c=>c.id==='csci3360').ch[0].s)"))
        # save, load, old progress
        await pg.click('#bvi');await pg.click('#bth');await pg.select_option('#pick','');await wait(500)
        async with pg.expect_download() as dl: await pg.click('#exp')
        f='/tmp/progress.json';await (await dl.value).save_as(f);A=json.load(open(f));await pg.reload();await wait(400)
        ok('language and theme stay',await ev("document.documentElement.classList.contains('vi-on')&&!!document.documentElement.dataset.theme"))
        c2=await b.new_context();p2=await c2.new_page();await p2.goto(U);await p2.set_input_files('#impf',f);await p2.wait_for_timeout(600);B=await p2.evaluate("JSON.parse(localStorage.getItem('studybook'))");ok('a saved file loads in a new browser',B['q']==A['q'] and B['g']==A['g'] and B['t']==A['t'] and B['m']==A['m']!={} and B['s']==A['s'])
        c3=await b.new_context();p3=await c3.new_page();await p3.goto(U)
        await p3.evaluate("localStorage.setItem('studybook',JSON.stringify({g:{'la-dot':1,'la-mix':1},p:{},d:{'st-df':1},last:{}}))");await p3.reload();await p3.evaluate("location.hash='math3300/la-dot'");await p3.wait_for_timeout(900)
        ok('lessons finished in the old version stay finished',await p3.evaluate("['la-dot','la-mix'].every(i=>document.querySelector(`nav [data-l=\"${i}\"]`).classList.contains('ok'))"))
        await p3.evaluate("localStorage.setItem('studybook','{\"q\":{\"nope#9\":[1],\"la-dot#0\":\"x\"},\"t\":5,\"g\":null}')");await p3.reload();await p3.evaluate("location.hash='math3300/review'");await p3.wait_for_timeout(500);ok('broken saved data do not break the page',await p3.evaluate("!!document.querySelector('#tool h1')"))
        ok('no script errors '+str(E[:2]),not E);print(len(bad),'failed',bad);await b.close()
asyncio.run(main())
