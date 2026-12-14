import asyncio,subprocess,time,sys
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    srv=subprocess.Popen(['python3','-I','-m','http.server','8842','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.webkit.launch(); out=[]
            for st in ['home','school','water']:
                ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True); pg=await ctx.new_page()
                await pg.goto('http://localhost:8842/how-it-happens-mobile-%s.html'%st); await pg.wait_for_timeout(1200)
                n=await pg.evaluate("document.querySelectorAll('section.photo').length")
                for i in range(n):
                    y=await pg.evaluate("i=>document.querySelectorAll('section.photo')[i].getBoundingClientRect().top+scrollY",i)
                    cur=await pg.evaluate("scrollY")
                    while cur<y-150: cur=min(y-150,cur+350); await pg.evaluate("y=>scrollTo(0,y)",cur); await pg.wait_for_timeout(70)
                    await pg.wait_for_timeout(2000); f='/tmp/ph_%s_%d.png'%(st,i); await pg.screenshot(path=f); out.append(f)
                await ctx.close()
            await b.close()
        ims=[Image.open(f).resize((260,563)) for f in out]
        for k in range(0,len(ims),6):
            row=ims[k:k+6]; W=Image.new('RGB',(260*len(row),563),'white'); [W.paste(im,(j*260,0)) for j,im in enumerate(row)]; W.save('/tmp/phg_%d.png'%(k//6))
        print(len(out),out)
    finally: srv.terminate()
asyncio.run(main())
