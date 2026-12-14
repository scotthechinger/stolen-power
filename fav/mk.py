import asyncio,subprocess,time
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    import shutil; shutil.copy('/home/claude/fav/f.html','/home/claude/site/_fav.html')
    srv=subprocess.Popen(['python3','-I','-m','http.server','8860','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':700,'height':700})
            await pg.goto('http://localhost:8860/_fav.html'); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
            await (await pg.query_selector('#a')).screenshot(path='/home/claude/fav/icon-512.png'); await b.close()
    finally: srv.terminate(); import os; os.remove('/home/claude/site/_fav.html')
    im=Image.open('/home/claude/fav/icon-512.png').convert('RGBA')
    for n,sz in [('icon-192.png',192),('apple-touch-icon.png',180),('favicon-32.png',32)]: im.resize((sz,sz),Image.LANCZOS).save('/home/claude/fav/'+n)
    im.save('/home/claude/fav/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
    W=Image.new('RGB',(700,300),'#ddd'); W.paste(im.resize((256,256),Image.LANCZOS),(20,22)); 
    for k,sz in enumerate([64,32,16]): W.paste(im.resize((sz,sz),Image.LANCZOS),(320+k*110,120))
    W.save('/home/claude/fav/preview.png')
asyncio.run(main())
