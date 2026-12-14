import asyncio,subprocess,time
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    srv=subprocess.Popen(['python3','-I','-m','http.server','8850','--directory','/home/claude/launch'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
            for name,vp in [('d',(1440,900)),('m',(390,844))]:
                pg=await b.new_page(viewport={'width':vp[0],'height':vp[1]}); errs=[]; bad=[]
                pg.on('pageerror',lambda e:errs.append(str(e)[:120])); pg.on('response',lambda r: bad.append(r.url) if r.status>=400 else None)
                await pg.goto('http://localhost:8850/'); await pg.wait_for_timeout(1500); print(name,pg.url)
                await pg.screenshot(path='/tmp/l_%s_0.png'%name)
                await pg.click('.hl-play'); await pg.wait_for_timeout(900); await pg.screenshot(path='/tmp/l_%s_1.png'%name)
                await pg.click('#filmClose'); await pg.wait_for_timeout(300)
                H=await pg.evaluate("document.documentElement.scrollHeight")
                for y in range(0,H,400): await pg.evaluate("y=>scrollTo(0,y)",y); await pg.wait_for_timeout(120)
                await pg.evaluate("document.getElementById('report').scrollIntoView()"); await pg.wait_for_timeout(900); await pg.screenshot(path='/tmp/l_%s_2.png'%name)
                await pg.evaluate("document.getElementById('act').scrollIntoView()"); await pg.wait_for_timeout(900); await pg.screenshot(path='/tmp/l_%s_3.png'%name)
                await pg.evaluate("scrollTo(0,document.documentElement.scrollHeight)"); await pg.wait_for_timeout(600); await pg.screenshot(path='/tmp/l_%s_4.png'%name)
                await pg.click('#ask3',force=True); await pg.wait_for_timeout(200)
                print(name,'errors',errs,'404s',bad,'toast',await pg.evaluate("document.querySelector('.toast').textContent"))
                await pg.close()
            await b.close()
        for name,w,h in [('d',480,300),('m',240,520)]:
            ims=[Image.open('/tmp/l_%s_%d.png'%(name,i)).resize((w,h)) for i in range(5)]; W=Image.new('RGB',(w*5,h)); [W.paste(im,(k*w,0)) for k,im in enumerate(ims)]; W.save('/tmp/lg_%s.png'%name)
    finally: srv.terminate()
asyncio.run(main())
