import asyncio,subprocess,time,sys,json
from playwright.async_api import async_playwright
# usage: ms.py out_prefix url  selector[:offset] ...   (phone webkit)
async def main():
    pre,url,sels=sys.argv[1],sys.argv[2],sys.argv[3:]
    srv=subprocess.Popen(['python3','-I','-m','http.server','8840','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.webkit.launch()
            ctx=await b.new_context(**p.devices['iPhone 13']); pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
            await pg.goto('http://localhost:8840/'+url); await pg.wait_for_timeout(1500)
            for i,s in enumerate(sels):
                sel,_,off=s.partition('@'); off=int(off or 0)
                y=await pg.evaluate("([s,o])=>{var e=document.querySelector(s);if(!e)return -1;return e.getBoundingClientRect().top+scrollY+o}",[sel,off])
                if y<-5000: print('missing',sel); continue
                cur=await pg.evaluate("scrollY")
                step=300 if y>cur else -300
                while abs(y-cur)>300: cur+=step; await pg.evaluate("y=>scrollTo(0,y)",cur); await pg.wait_for_timeout(80)
                await pg.evaluate("y=>scrollTo(0,y)",max(0,y-60)); await pg.wait_for_timeout(2200)
                await pg.screenshot(path='/tmp/%s_%d.png'%(pre,i))
            print(errs); await b.close()
    finally: srv.terminate()
asyncio.run(main())
