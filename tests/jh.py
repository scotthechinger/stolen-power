import asyncio,subprocess,time
from playwright.async_api import async_playwright
async def main():
    srv=subprocess.Popen(['python3','-I','-m','http.server','8832','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
            for vp in [(1440,900),(390,844)]:
                pg=await b.new_page(viewport={'width':vp[0],'height':vp[1]}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:100]))
                await pg.goto('http://localhost:8832/'); await pg.wait_for_timeout(1500)
                H=await pg.evaluate("document.documentElement.scrollHeight"); last=None; y=0
                while y<H:
                    await pg.evaluate("y=>scrollTo(0,y)",y); await pg.wait_for_timeout(60)
                    st=await pg.evaluate("[document.getElementById('jump').classList.contains('show'),document.getElementById('jn').textContent,Math.round(document.getElementById('story').getBoundingClientRect().top)]")
                    if (st[0],st[1])!=last: print(vp[0],'y',y,'shown',st[0],repr(st[1]),'storyTop',st[2]); last=(st[0],st[1])
                    y+=40
                print(errs); await pg.close()
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
