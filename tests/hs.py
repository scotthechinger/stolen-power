import asyncio,subprocess,time,sys
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    srv=subprocess.Popen(['python3','-I','-m','http.server','8843','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.webkit.launch(); ctx=await b.new_context(**p.devices['iPhone 13']); pg=await ctx.new_page()
            await pg.goto('http://localhost:8843/index.html'); await pg.wait_for_timeout(1500); await pg.screenshot(path='/tmp/h0.png')
            print(await pg.evaluate("(function(){var p=document.getElementById('piece').getBoundingClientRect();return [innerWidth,p.left,p.right,p.width]})()"))
            await pg.tap('#piece'); await pg.wait_for_timeout(620); await pg.screenshot(path='/tmp/h1.png'); await pg.wait_for_timeout(1200); await pg.screenshot(path='/tmp/h2.png')
            print(await pg.evaluate("(function(){var p=document.getElementById('piece').getBoundingClientRect();return [innerWidth,p.left,p.right,p.width]})()"))
            for i,y in enumerate([700,1500]):
                await pg.evaluate("y=>scrollTo(0,y)",y); await pg.wait_for_timeout(900); await pg.screenshot(path='/tmp/h%d.png'%(3+i))
            await b.close()
        ims=[Image.open('/tmp/h%d.png'%i) for i in range(5)]; ims=[i.resize((312,int(i.height*312/i.width))) for i in ims]
        W=Image.new('RGB',(312*5,ims[0].height)); [W.paste(im,(k*312,0)) for k,im in enumerate(ims)]; W.save('/tmp/hg.png')
    finally: srv.terminate()
asyncio.run(main())
