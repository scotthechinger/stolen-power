import asyncio,subprocess,time,sys
from playwright.async_api import async_playwright
CHK="""()=>({open:!!document.querySelector('.sp-open'),bar:!!document.querySelector('#sp-secbar .sb-links a'),t:Math.round(performance.now())})"""
async def run(p,name):
    eng=getattr(p,name)
    b=await (eng.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']) if name=='chromium' else eng.launch())
    pg=await b.new_page(viewport={'width':1440,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
    await pg.goto('http://localhost:8812/how-it-happens/?desktop',wait_until='commit')
    first=None
    for i in range(80):
        await pg.wait_for_timeout(50)
        try:
            r=await pg.evaluate(CHK)
            if r['open']: first=r['t']; break
        except Exception: pass
    hyd=await pg.evaluate("performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd|0")
    await pg.wait_for_timeout(2500)
    out={'engine':name,'opening lines present at ms':first,'DOMContentLoaded ms':hyd}
    await pg.goto('http://localhost:8812/how-it-happens/water/?desktop'); await pg.wait_for_timeout(3500)
    async def to(sel,extra=0):
        y=await pg.evaluate("(s)=>document.querySelector(s).getBoundingClientRect().top+scrollY",sel); c=await pg.evaluate('scrollY')
        while abs(c-(y+extra))>300: c+=300 if y+extra>c else -300; await pg.evaluate('window.scrollTo(0,%d)'%c); await pg.wait_for_timeout(40)
        await pg.evaluate('window.scrollTo(0,%d)'%(y+extra)); await pg.wait_for_timeout(1000)
    await to('#water-question-1'); 
    out['tag']=await pg.evaluate("document.querySelector('#water-question-1 .sp-tag')?.textContent")
    await pg.locator('#water-question-1 .question-option').nth(2).click(); await pg.wait_for_timeout(700)
    out['reply C']=await pg.evaluate("document.querySelector('#water-question-1 .question-answer__text').textContent")
    await pg.locator('#water-question-1 .question-option').nth(1).click(); await pg.wait_for_timeout(700)
    out['reply B']=await pg.evaluate("document.querySelector('#water-question-1 .question-answer__text').textContent")
    if name=='chromium': await pg.screenshot(path='shots/x_q.png')
    await to('#water-bill'); out['did']=await pg.evaluate("!!document.querySelector('#water-bill .sp-did')")
    await to('#outro-impact'); out['widen']=await pg.evaluate("document.querySelector('.sp-widen')?.innerText.replace(/\\n/g,' / ')")
    if name=='chromium': await pg.screenshot(path='shots/x_w.png')
    out['bar on']=await pg.evaluate("document.querySelector('#sp-secbar a.on')?.textContent")
    await pg.locator('#sp-secbar a[data-i="5"]').click(); await pg.wait_for_timeout(2500)
    out['after click 06: wherenow top']=await pg.evaluate("Math.round(document.getElementById('sp-wherenow').getBoundingClientRect().top)")
    out['bar on 2']=await pg.evaluate("document.querySelector('#sp-secbar a.on')?.textContent")
    if name=='chromium': await pg.screenshot(path='shots/x_b.png')
    out['text-only href']=await pg.evaluate("document.querySelector('#sp-secbar .sb-text').getAttribute('href')")
    await pg.goto('http://localhost:8812/how-it-happens/home/?desktop'); await pg.wait_for_timeout(3500)
    await to('#home-deeds',200); await pg.wait_for_timeout(800)
    out['deed']=await pg.evaluate("[...document.querySelectorAll('#home-deeds .pill-sticker__text')].map(t=>t.textContent)[0]")
    if name=='chromium': await pg.screenshot(path='shots/x_d.png')
    await pg.goto('http://localhost:8812/how-it-happens/school/?desktop'); await pg.wait_for_timeout(3500); await to('#school-losses',250); await pg.wait_for_timeout(1500)
    out['paints visible']=await pg.evaluate("(()=>{var p=document.querySelector('#school-losses .sp-paints .pill-sticker');return p?getComputedStyle(p).visibility+' '+Math.round(p.getBoundingClientRect().top):'none'})()")
    out['bath']=await pg.evaluate("!!document.querySelector('#school-losses .sp-bath')")
    out['errors']=errs
    await b.close(); return out
async def main():
    srv=subprocess.Popen(['python3','-I','-m','http.server','8812','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            for n in sys.argv[1:]:
                try: print(await run(p,n))
                except Exception as e: print(n,'FAILED',str(e)[:300])
    finally: srv.terminate()
asyncio.run(main())
