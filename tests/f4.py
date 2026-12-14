import asyncio,subprocess,time
from playwright.async_api import async_playwright
async def main():
    srv=subprocess.Popen(['python3','-I','-m','http.server','8831','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
            for path,shots in [('how-it-happens/school/',['school-question-2','school-losses','school-prison']),('how-it-happens/home/',['home-rule'])]:
                ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page(); logs=[]
                pg.on('console',lambda m:logs.append(m.text[:200]) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:logs.append('PE '+str(e)[:200]))
                await pg.goto('http://localhost:8831/'+path); await pg.wait_for_timeout(4500)
                print(path,'ERROR PAGE' if await pg.evaluate("/Internal Server Error/.test(document.body.innerText)") else 'ok',[l for l in logs if 'ydrat' in l or 'PE' in l or 'null' in l][:3])
                for sid in shots:
                    y=await pg.evaluate("(id)=>{var e=document.getElementById(id);return e.getBoundingClientRect().top+scrollY}",sid)
                    h=await pg.evaluate("(id)=>document.getElementById(id).offsetHeight",sid)
                    # scroll gradually so scroll-driven pieces run
                    cur=await pg.evaluate("scrollY")
                    while cur<y: cur=min(y,cur+500); await pg.evaluate("y=>scrollTo(0,y)",cur); await pg.wait_for_timeout(120)
                    await pg.wait_for_timeout(900)
                    if sid=='school-question-2':
                        await pg.evaluate("document.querySelector('#school-question-2 .question-option').click()"); await pg.wait_for_timeout(1200)
                        await pg.evaluate("y=>scrollTo(0,y)",y+150); await pg.wait_for_timeout(600)
                        await pg.screenshot(path='/tmp/f_q2.png')
                        print('cue',await pg.evaluate("(function(){var c=document.querySelector('.sp-cue');return c?c.textContent+' '+JSON.stringify(c.getBoundingClientRect()):null})()"))
                        y0=await pg.evaluate("scrollY"); await pg.click('.sp-cue'); await pg.wait_for_timeout(1500); print('scrolled',y0,'->',await pg.evaluate("scrollY"))
                        await pg.screenshot(path='/tmp/f_q2b.png')
                        await pg.evaluate("document.querySelectorAll('#school-question-2 .question-option')[1].click()"); await pg.wait_for_timeout(800); print('cue after B',await pg.evaluate("!!document.querySelector('.sp-cue')"))
                    else:
                        for k,off in enumerate([0,int(h*0.35),int(h*0.7)] if sid!='school-prison' else [0,300]):
                            await pg.evaluate("y=>scrollTo(0,y)",y+off); await pg.wait_for_timeout(900); await pg.screenshot(path='/tmp/f_%s_%d.png'%(sid,k))
                await ctx.close()
            ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); pg=await ctx.new_page()
            await pg.goto('http://localhost:8831/how-it-happens-mobile-school.html'); await pg.wait_for_timeout(1500)
            for sel,n in [('.losses .print','m_loss'),('.photo.prison','m_prison')]:
                await pg.evaluate("s=>document.querySelector(s).scrollIntoView({block:'start'})",sel); await pg.wait_for_timeout(900); await pg.screenshot(path='/tmp/f_%s.png'%n)
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
