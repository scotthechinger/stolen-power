import asyncio,subprocess,time,sys
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    pages=sys.argv[1:]
    srv=subprocess.Popen(['python3','-I','-m','http.server','8846','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.webkit.launch()
            for n,u in enumerate(pages):
                ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True); pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
                await pg.goto('http://localhost:8846/'+u); await pg.wait_for_timeout(1200)
                H=await pg.evaluate("document.documentElement.scrollHeight"); y=0; ims=[]
                while y<H-200:
                    for k in range(4): await pg.evaluate("y=>scrollTo(0,y)",y-525+175*(k+1) if y else 0); await pg.wait_for_timeout(90)
                    await pg.wait_for_timeout(1100); f='/tmp/wk.png'; await pg.screenshot(path=f); ims.append(Image.open(f).resize((195,422)).copy()); y+=700
                print(u,H,len(ims),errs, await pg.evaluate("[].map.call(document.querySelectorAll('.photo'),function(s){return getComputedStyle(s).position}).join(',')"))
                for k in range(0,len(ims),8):
                    row=ims[k:k+8]; W=Image.new('RGB',(195*8,422),'white'); [W.paste(im,(j*195,0)) for j,im in enumerate(row)]; W.save('/tmp/wk_%d_%d.png'%(n,k//8))
                await ctx.close()
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
