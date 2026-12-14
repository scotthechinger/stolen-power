import asyncio,subprocess,time,shutil,os
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
async def main():
    shutil.copy('/home/claude/fav/opts.html','/home/claude/site/_fav.html')
    srv=subprocess.Popen(['python3','-I','-m','http.server','8861','--directory','/home/claude/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':2300,'height':600})
            await pg.goto('http://localhost:8861/_fav.html'); await pg.wait_for_timeout(700)
            for k in 'abcd': await (await pg.query_selector('#'+k)).screenshot(path='/home/claude/fav/opt_%s.png'%k)
            await b.close()
    finally: srv.terminate(); os.remove('/home/claude/site/_fav.html')
    W=Image.new('RGB',(1000,330),'#e6e6e6'); d=ImageDraw.Draw(W)
    for n,k in enumerate('abcd'):
        im=Image.open('/home/claude/fav/opt_%s.png'%k).convert('RGB'); x=20+n*245
        W.paste(im.resize((200,200),Image.LANCZOS),(x,40)); W.paste(im.resize((32,32),Image.LANCZOS),(x,260)); W.paste(im.resize((16,16),Image.LANCZOS),(x+50,268))
        d.text((x,14),'ABCD'[n],fill='#111')
    W.save('/home/claude/Stolen Power favicon options.png')
asyncio.run(main())
