"""An open old page must notice a new version, load it and keep the progress."""
import asyncio,functools,http.server,re,shutil,tempfile,threading
from playwright.async_api import async_playwright
d=tempfile.mkdtemp();new=open('dist/index.html').read();ver=open('dist/version.txt').read()
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a): pass
    def end_headers(s): s.send_header('Cache-Control','max-age=600');super().end_headers()
def put(h,v): open(d+'/index.html','w').write(h);open(d+'/version.txt','w').write(v)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d));threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
    old='0ddba11f00';put(new.replace(ver,old),old)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server'])
        pg=await (await b.new_context(viewport={'width':390,'height':844})).new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)))
        u=f'http://127.0.0.1:{srv.server_port}/';vis=lambda:pg.is_visible('#upd')
        await pg.goto(u+'#stat4220/s8-cube');await pg.wait_for_timeout(900);assert not await vis(),'same version: no button'
        await pg.click('#s8-cube .star');sv=await pg.evaluate("localStorage.getItem('studybook')")
        put(new,ver);await pg.goto('about:blank');await pg.goto(u+'#stat4220/s8-cube');await pg.wait_for_timeout(900)
        assert old in await pg.content(),'the browser still holds the old page';assert await vis(),'the button appears'
        await pg.screenshot(path='/tmp/audit/upd.png');await pg.click('#upd');await pg.wait_for_timeout(1500)
        assert old not in await pg.content(),'new page loaded';assert not await vis(),'button gone'
        assert await pg.evaluate("localStorage.getItem('studybook')")==sv!=None,'progress kept';assert 's8-cube' in pg.url and not E,E
        print('ok');await b.close()
asyncio.run(main())
