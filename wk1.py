import asyncio,subprocess,time,sys
from playwright.async_api import async_playwright
# overlap test: any text line box of blockquote intersecting the portrait box
JS="""[].map.call(document.querySelectorAll('figure.pquote, figure.quote, .vcard, figure'),function(f){var ph=f.querySelector('.ph'),bq=f.querySelector('blockquote');if(!ph||!bq)return null;var p=ph.getBoundingClientRect(),r=document.createRange();r.selectNodeContents(bq);var hit=0;[].forEach.call(r.getClientRects(),function(c){if(c.width>2&&c.right>p.left+6&&c.left<p.right-6&&c.bottom>p.top+6&&c.top<p.bottom-6)hit++});return hit}).filter(function(x){return x!==null})"""
async def main():
    root=sys.argv[1]; pages=sys.argv[2:]
    srv=subprocess.Popen(['python3','-I','-m','http.server','8880','--directory',root],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            for eng in ['webkit','chromium']:
                b=await (p.webkit.launch() if eng=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']))
                for w in [390,1440]:
                    for u in pages:
                        pg=await b.new_page(viewport={'width':w,'height':850}); await pg.goto('http://localhost:8880/'+u); await pg.wait_for_timeout(900)
                        r=await pg.evaluate(JS); print(eng,w,u,'cards',len(r),'overlapping',sum(1 for x in r if x)); await pg.close()
                await b.close()
    finally: srv.terminate()
asyncio.run(main())
