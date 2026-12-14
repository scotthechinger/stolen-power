import asyncio,subprocess,time,sys
from playwright.async_api import async_playwright
async def main():
    pre,url,ids=sys.argv[1],sys.argv[2],sys.argv[3:]
    srv=subprocess.Popen(['python3','-I','-m','http.server','8841','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
            pg=await b.new_page(viewport={'width':1440,'height':900}); await pg.goto('http://localhost:8841/'+url); await pg.wait_for_timeout(4000)
            for i,s in enumerate(ids):
                sid,_,off=s.partition('@'); y=await pg.evaluate("(id)=>document.getElementById(id).getBoundingClientRect().top+scrollY",sid)+int(off or 0)
                cur=await pg.evaluate("scrollY")
                while cur<y: cur=min(y,cur+500); await pg.evaluate("y=>scrollTo(0,y)",cur); await pg.wait_for_timeout(100)
                await pg.wait_for_timeout(1200); await pg.screenshot(path='/tmp/%s_%d.png'%(pre,i))
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
