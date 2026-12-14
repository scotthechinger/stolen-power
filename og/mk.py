import asyncio,subprocess,time,shutil,os
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    shutil.copy('/home/claude/og/og.html','/home/claude/site/_og.html')
    srv=subprocess.Popen(['python3','-I','-m','http.server','8875','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':1300,'height':800})
            await pg.goto('http://localhost:8875/_og.html'); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(900)
            for k in 'abch': await (await pg.query_selector('#'+k)).screenshot(path='/home/claude/og/og_%s.png'%k)
            await b.close()
    finally: srv.terminate(); os.remove('/home/claude/site/_og.html')
    ims=[Image.open('/home/claude/og/og_%s.png'%k).resize((600,315)) for k in 'abch']
    W=Image.new('RGB',(1220,650),'#ddd'); [W.paste(im,(5+(i%2)*610,5+(i//2)*325)) for i,im in enumerate(ims)]; W.save('/home/claude/Share picture options.png')
asyncio.run(main())
