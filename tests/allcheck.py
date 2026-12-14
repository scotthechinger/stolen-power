import asyncio,subprocess,time,glob,os
from playwright.async_api import async_playwright
PAGES=['','how-it-happens/','how-it-happens/home/','how-it-happens/school/','how-it-happens/water/','how-it-happens-mobile.html?mobile','how-it-happens-mobile-home.html?mobile','how-it-happens-mobile-school.html?mobile','how-it-happens-mobile-water.html?mobile','history.html','place-houston.html','place-jackson.html','place-virginia.html','voices.html','tracker.html','find-your-campaign.html','about.html','accessibility.html','houston/','404.html']
async def main():
    srv=subprocess.Popen(['python3','-I','-m','http.server','8890','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    n=0; issues=[]
    try:
        async with async_playwright() as p:
            for eng in ['chromium','webkit','firefox']:
                b=await (p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']) if eng=='chromium' else getattr(p,eng).launch())
                for w,h in [(390,844),(768,1024),(1024,768),(1440,900)]:
                    ctx=await b.new_context(viewport={'width':w,'height':h})
                    async def one(u):
                        nonlocal n
                        pg=await ctx.new_page(); errs=[]; bad=[]
                        pg.on('pageerror',lambda e:errs.append(str(e)[:90])); pg.on('response',lambda r: bad.append(r.url[-50:]) if r.status>=400 else None)
                        try:
                            await pg.goto('http://localhost:8890/'+u,timeout=60000); await pg.wait_for_timeout(3500 if 'how-it-happens/' in u else 1500)
                            H=await pg.evaluate("document.documentElement.scrollHeight")
                            for y in range(0,min(H,30000),1200): await pg.evaluate("y=>scrollTo(0,y)",y); await pg.wait_for_timeout(40)
                            r=await pg.evaluate("[document.documentElement.scrollWidth-innerWidth,/Internal Server Error/.test(document.body.innerText),[].filter.call(document.images,function(i){return i.complete&&!i.naturalWidth&&i.getAttribute('src')}).length]")
                            if errs or bad or r[0]>2 or r[1] or r[2]: issues.append((eng,w,u,'wider by %d'%r[0] if r[0]>2 else '', 'CRASH' if r[1] else '', 'broken imgs %d'%r[2] if r[2] else '', errs[:1], bad[:2]))
                        except Exception as e: issues.append((eng,w,u,'EXC',str(e)[:80]))
                        n+=1; await pg.close()
                    for k in range(0,len(PAGES),5): await asyncio.gather(*[one(u) for u in PAGES[k:k+5]])
                    await ctx.close()
                await b.close()
    finally: srv.terminate()
    print('loads',n,'issues',len(issues))
    for i in issues: print(i)
asyncio.run(main())
