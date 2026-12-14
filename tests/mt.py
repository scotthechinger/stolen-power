import asyncio,subprocess,time
from playwright.async_api import async_playwright
async def main():
    srv=subprocess.Popen(['python3','-I','-m','http.server','8844','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.webkit.launch(); ctx=await b.new_context(**p.devices['iPhone 13']); pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
            await pg.goto('http://localhost:8844/find-your-campaign.html'); await pg.wait_for_timeout(1500)
            await pg.evaluate("document.querySelector('svg.us').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(600)
            pins=await pg.evaluate("[].map.call(document.querySelectorAll('.pin'),function(p){var r=p.querySelector('.dot').getBoundingClientRect();return [p.dataset.id,r.left+r.width/2,r.top+r.height/2]})")
            ok=0;bad=[]
            for pid,_,_ in pins:
                for dx,dy in [(0,0),(-9,7),(8,-8),(0,11),(30,2)]:
                    await pg.evaluate("document.querySelector('svg.us').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(350)
                    x,y=await pg.evaluate("(id)=>{var r=document.querySelector('.pin[data-id=\"'+id+'\"] .dot').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}",pid)
                    await pg.touchscreen.tap(x+dx,y+dy); await pg.wait_for_timeout(120)
                    on=await pg.evaluate("(document.querySelector('.pin.on')||{dataset:{}}).dataset.id")
                    if on==pid: ok+=1
                    else: bad.append((pid,dx,dy,on))
            print('pins',len(pins),'ok',ok,'bad',bad,errs)
            print('hit r',await pg.evaluate("document.querySelector('.pin .hit').getAttribute('r')"))
            await pg.screenshot(path='/tmp/map.png'); await b.close()
    finally: srv.terminate()
asyncio.run(main())
