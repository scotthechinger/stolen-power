import asyncio,subprocess,time,sys
from playwright.async_api import async_playwright
async def main():
    srv=subprocess.Popen(['python3','-I','-m','http.server','8820','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
            for path in ['how-it-happens/','how-it-happens/home/','how-it-happens/school/','how-it-happens/water/']:
                for kbps,cpu in [(0,1),(1500,4)]:
                    ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page(); logs=[]
                    pg.on('console',lambda m:logs.append(m.text[:160]) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:logs.append('PE '+str(e)[:160]))
                    c=await ctx.new_cdp_session(pg)
                    if kbps:
                        await c.send('Network.enable'); await c.send('Network.emulateNetworkConditions',{'offline':False,'latency':250,'downloadThroughput':kbps*125,'uploadThroughput':kbps*125})
                        await c.send('Emulation.setCPUThrottlingRate',{'rate':cpu})
                    await pg.goto('http://localhost:8820/'+path,wait_until='commit')
                    await pg.wait_for_timeout(9000 if kbps else 4500)
                    bad=await pg.evaluate("/Internal Server Error/.test(document.body.innerText)")
                    print(path,'net',kbps,'=> ERROR PAGE' if bad else 'ok', 'open' if await pg.evaluate("!!document.querySelector('.sp-open,.sp-tag')") else 'NOT APPLIED', 'bar' if await pg.evaluate("!!document.querySelector('#sp-secbar .sb-links a')") else 'nobar', [l for l in logs if 'null' in l or 'ydrat' in l][:2])
                    await ctx.close()
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
