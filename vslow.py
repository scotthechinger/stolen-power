import asyncio,subprocess,time,sys
from playwright.async_api import async_playwright
# very slow connection: 25 KB/s = 200 kbps. Waits until the app has started (or 6 minutes), then checks.
async def main():
    root=sys.argv[1]; paths=sys.argv[2:]
    srv=subprocess.Popen(['python3','-I','-m','http.server','8821','--directory',root],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
            async def one(path):
                ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page(); logs=[]
                pg.on('console',lambda m:logs.append(m.text[:160]) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:logs.append('PE '+str(e)[:160]))
                c=await ctx.new_cdp_session(pg); await c.send('Network.enable'); await c.send('Network.emulateNetworkConditions',{'offline':False,'latency':300,'downloadThroughput':200*125,'uploadThroughput':200*125})
                t0=time.time(); await pg.goto('http://localhost:8821/'+path,wait_until='commit',timeout=120000)
                hyd=False
                while time.time()-t0<360:
                    await pg.wait_for_timeout(3000)
                    st=await pg.evaluate("(function(){var n=document.getElementById('__nuxt'),a=n&&n.__vue_app__,x=a&&a.config.globalProperties.$nuxt;return [/Internal Server Error/.test(document.body.innerText),!!(x&&x.isHydrating===false)]})()")
                    if st[0] or st[1]: hyd=st[1]; break
                th=time.time()-t0; await pg.wait_for_timeout(6000)
                bad=await pg.evaluate("/Internal Server Error/.test(document.body.innerText)")
                print(path,'started after %ds'%th,'=> ERROR PAGE' if bad else 'ok','applied' if await pg.evaluate("!!document.querySelector('.sp-open,.sp-tag')") else 'NOT APPLIED','wordmark' if await pg.evaluate("!!document.querySelector('.the-header .sp-wm')") else 'no wordmark',[l for l in logs if 'null' in l or 'ydrat' in l][:2],flush=True)
                await ctx.close()
            await asyncio.gather(*[one(x) for x in paths])
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
