MOBILE_CSS='\n/* ---- phone and tablet, per the studio\'s responsive frames (Dec 7): menu left, CTA right, brand hidden; compact era navigator */\n.mnav{display:none}\n@media (max-width:720px){\n  .topnav{padding:14px max(16px,env(safe-area-inset-right,0px)) 14px max(16px,env(safe-area-inset-left,0px))}\n  .topnav .brand{display:none}\n  .topnav .menu{display:flex!important;flex-direction:column;gap:8px;align-items:center;justify-content:center;width:72px;height:44px;border-radius:120px;filter:drop-shadow(1.2px 1.2px .35px rgba(0,0,0,.25))}\n  .topnav .menu i{width:32px;height:1px;box-shadow:none}\n  .topnav .menu i::after{content:"";display:block;width:32px;height:1px;margin-top:8px;background:var(--paper)}\n  .topnav .cta-top{padding:9px 14px;font-size:13px;line-height:24px}\n  .eranav{display:none!important}\n  .mnav{display:flex;position:fixed;z-index:22;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom,0px));align-items:center;justify-content:space-between;gap:10px;padding:12px 12px 12px 24px;border:1.5px solid var(--ink);border-radius:100px;background:var(--paper);color:var(--ink);font-family:var(--serif);font-weight:200;font-size:13px;line-height:1.4;transition:opacity .3s ease,translate .45s cubic-bezier(.22,1,.36,1)}\n  .mnav .ml{display:flex;gap:6px;min-width:0;font-style:italic;letter-spacing:-.02em}\n  .mnav .ml b{font-weight:200;flex:none}\n  .mnav .ml span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n  .mnav .mc{display:flex;align-items:center;gap:8px;flex:none}\n  .mnav .mn{white-space:nowrap;letter-spacing:-.01em}\n  .mnav button{width:44px;height:44px;border-radius:50%;border:1.5px solid var(--ink);display:grid;place-items:center;flex:none;transition:background-color .2s,color .2s,scale .2s}\n  .mnav button.nx{background:var(--ink);color:var(--paper)}\n  .mnav button:active{scale:.94}\n  .mnav button:disabled{opacity:.3}\n  body.at-end .mnav,body.is-open .mnav{opacity:0;translate:0 calc(100% + 30px);pointer-events:none}\n  .ptn:not(.on){display:none}\n  .ptn{bottom:calc(92px + env(safe-area-inset-bottom,0px))}\n}\n@media (prefers-reduced-motion:reduce){.mnav{transition:none}}\n'
MOBILE_HTML='\n<nav class="mnav" id="mnav" aria-label="Move through the timeline">\n  <div class="ml"><b id="mNum">01</b><span id="mName"></span></div>\n  <div class="mc"><span class="mn" id="mCount" aria-live="polite"></span>\n    <button type="button" id="mPrev" aria-label="Previous event"><svg width="20" height="16" viewBox="0 0 20 16" fill="none" aria-hidden="true"><path d="M19 8H2M2 8L8.5 1.5M2 8L8.5 14.5" stroke="currentColor" stroke-width="1.5"/></svg></button>\n    <button type="button" class="nx" id="mNext" aria-label="Next event"><svg width="20" height="16" viewBox="0 0 20 16" fill="none" aria-hidden="true"><path d="M1 8H18M18 8L11.5 1.5M18 8L11.5 14.5" stroke="currentColor" stroke-width="1.5"/></svg></button>\n  </div>\n</nav>\n<script>\n/* compact navigator for phone and tablet: current era, event counter, previous / next */\n(function(){const m=matchMedia(\'(max-width:720px)\'),num=document.getElementById(\'mNum\'),name=document.getElementById(\'mName\'),count=document.getElementById(\'mCount\'),pv=document.getElementById(\'mPrev\'),nx=document.getElementById(\'mNext\');\n const pad=n=>String(n).padStart(2,\'0\');let k=-1;\n function line(){return innerHeight*.4;}\n function sync(){if(!m.matches)return;const y=line();let e=0;eraEls.forEach((x,i)=>{if(x.panel.getBoundingClientRect().top<=y)e=i;});\n  k=-1;evEls.forEach((el,i)=>{if(el&&el.getBoundingClientRect().top<=y)k=i;});\n  num.textContent=pad(e+1);name.textContent=ERAS[e].name;count.textContent=pad(Math.max(k,0)+1)+\' / \'+EV.length;pv.disabled=k<=0&&scrollY<40;nx.disabled=k>=EV.length-1;}\n function go(i){i=Math.max(0,Math.min(EV.length-1,i));const el=evEls[i];if(!el)return;const top=el.getBoundingClientRect().top+scrollY-90;\n  scrollTo({top,behavior:matchMedia(\'(prefers-reduced-motion:reduce)\').matches?\'auto\':\'smooth\'});}\n pv.addEventListener(\'click\',()=>go(k<=0?0:k-1));nx.addEventListener(\'click\',()=>go(k+1));\n let raf=0;addEventListener(\'scroll\',()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;sync();});},{passive:true});addEventListener(\'resize\',sync);m.addEventListener(\'change\',sync);sync();\n})();\n</script>\n'
import re,base64,os
SRC='/home/claude/studio/tl/index.html'; OUT='/home/claude/site/'
s=open(SRC,encoding='utf-8').read()
# 1. head
i=s.index('<style>\n@font-face')
head='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Timeline: 150 years of stolen power | Stolen Power</title>
<meta name="description" content="From before 1865 to now: the long history of states taking power from Black and brown communities.">
<link rel="preload" href="fonts/BAYARD-Regular.woff2" as="font" type="font/woff2" crossorigin>
'''
s=head+s[i:]
# 2. fonts -> files
fonts=['fonts/BAYARD-Regular.woff2','fonts/PPEditorialNew-Ultralight.woff2','fonts/PPEditorialNew-UltralightItalic.woff2']
k=[0]
def ff(m):
    r='url(%s)'%fonts[k[0]]; k[0]+=1; return r
s=re.sub(r'url\(data:font/woff2;base64,[A-Za-z0-9+/=]+\)',ff,s); assert k[0]==3
# 3. images -> files
n=[0]
def im(m):
    key,mt,b=m.group(1),m.group(2),m.group(3)
    ext={'jpeg':'jpg'}.get(mt,mt); p='img/timeline/%s.%s'%(key,ext)
    open(OUT+p,'wb').write(base64.b64decode(b)); n[0]+=1
    return '"%s": "%s"'%(key,p)
s=re.sub(r'"(\w+)": "data:image/(\w+);base64,([A-Za-z0-9+/=]+)"',im,s)
print('images',n[0],'left data uris',len(re.findall('data:image',s)))
# 4. links -> relative, same tab
c=s.count('https://stolen-power.onrender.com/')
s=s.replace('https://stolen-power.onrender.com/','')
s=re.sub(r'(href="[\w-]+\.html") target="_blank" rel="noopener"',r'\1',s)
print('links fixed',c,'left _blank',s.count('_blank'))
# 5. brand -> link, menu wiring, site sheet
s=s.replace('<div class="brand"><span>Advancement Project</span><span>People-centered power</span></div>','<a class="brand" href="pcp-home.html" style="text-decoration:none"><span>Advancement Project</span><span>People-centered power</span></a>',1)
s=s.replace('<button class="menu" aria-label="Menu"><i></i></button>','<button class="menu" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="sheet"><i></i></button>',1)
sheet_css='''
/* site menu (shared with the rest of the site) */
.sp-sheet{position:fixed;inset:0;z-index:200;background:var(--ink);color:var(--paper);display:flex;flex-direction:column;padding:16px 20px 28px;visibility:hidden;opacity:0;transition:opacity .25s ease-out,visibility 0s linear .25s;overflow-y:auto}
.sp-sheet.open{visibility:visible;opacity:1;transition:opacity .25s ease-out}
.sp-sheet-top{display:flex;justify-content:space-between;align-items:center}
.sp-sheet .sp-brand{display:flex;gap:28px;font-size:clamp(13px,1vw,17px);line-height:1.42;white-space:nowrap;text-decoration:none}
.sp-close{width:72px;height:34px;border-radius:20px;background:var(--paper);color:var(--ink);font-size:13px;letter-spacing:.08em;text-transform:uppercase;font-weight:700}
.sp-sheet nav{margin:auto 0;padding:clamp(24px,5vh,60px) clamp(0px,3vw,48px) 0;display:flex;flex-direction:column}
.sp-sheet nav a{display:flex;align-items:baseline;gap:clamp(14px,2vw,32px);text-decoration:none;font-family:var(--bay-b);text-transform:uppercase;font-size:clamp(52px,11vh,136px);line-height:.92;padding:.06em 0;transform:translateY(24px);opacity:0}
.sp-sheet.open nav a{transform:none;opacity:1;transition:transform .6s cubic-bezier(.22,.61,.36,1) calc(var(--i)*50ms + 80ms),opacity .4s ease-out calc(var(--i)*50ms + 80ms),color .15s}
.sp-sheet nav a span{font-family:var(--serif);font-style:italic;font-weight:200;font-size:.22em;text-transform:none;color:var(--c);min-width:2.2em}
.sp-sheet nav a:hover,.sp-sheet nav a[aria-current]{color:var(--c)}
.sp-places{display:flex;flex-wrap:wrap;gap:10px;padding:28px clamp(0px,3vw,48px) 0}
.sp-places a{display:inline-block;border:1.5px solid currentColor;border-radius:40px;padding:9px 18px 7px;text-decoration:none;font-family:var(--bay-b);text-transform:uppercase;font-size:clamp(18px,1.55vw,26px);line-height:1;letter-spacing:.02em}
.sp-places a:hover{background:var(--paper);color:var(--ink)}
@media (max-width:720px){.sp-sheet .sp-brand span+span{display:none}.menu{display:grid!important;width:58px}}
@media (prefers-reduced-motion:reduce){.sp-sheet,.sp-sheet nav a{transition:none!important}}
[hidden]:not([hidden=until-found i]){display:none!important}
'''+MOBILE_CSS+'''</style>
</head>
<body>'''
assert s.count('</style>')==1
j=s.index('</style>'); s=s[:j]+sheet_css+s[j+8:]
sheet_html='''
<div class="sp-sheet" id="sheet" role="dialog" aria-modal="true" aria-label="Site menu">
  <div class="sp-sheet-top">
    <a class="sp-brand" href="pcp-home.html"><span>Advancement Project</span><span>People-centered power</span></a>
    <button class="sp-close" id="sheetClose">Close</button>
  </div>
  <nav aria-label="Main">
    <a href="how-it-happens.html" style="--i:0;--c:var(--pink)"><span>01</span>How It Happens</a>
    <a href="place-houston.html" style="--i:1;--c:var(--purple)"><span>02</span>Places</a>
    <a href="history.html" aria-current="page" style="--i:2;--c:var(--yellow)"><span>03</span>Timeline</a>
    <a href="tracker.html" style="--i:3;--c:var(--green)"><span>04</span>Tracker</a>
    <a href="voices.html" style="--i:4;--c:var(--blue)"><span>05</span>Voices</a>
  </nav>
  <div class="sp-places">
    <a href="place-houston.html">Houston</a><a href="place-jackson.html">Jackson</a><a href="place-virginia.html">Virginia</a><a href="place-stlouis.html">St. Louis</a>
  </div>
</div>
<script>
(function(){var d=document,sheet=d.getElementById('sheet'),mb=d.getElementById('menuBtn'),cb=d.getElementById('sheetClose');
function set(o){sheet.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);(o?cb:mb).focus();}
mb.addEventListener('click',function(){set(true)});cb.addEventListener('click',function(){set(false)});
/* while the menu is open, keep the timeline's own keyboard and wheel controls quiet */
['keydown','keyup','wheel'].forEach(function(t){window.addEventListener(t,function(e){if(!sheet.classList.contains('open'))return;if(t==='keydown'&&e.key==='Escape')set(false);e.stopImmediatePropagation();},true);});
})();
</script>
'''
j=s.index('<script>\nconst IMG'); s=s[:j]+sheet_html+s[j:]
s=s.replace('max-width:720px','max-width:900px').replace('min-width:721px','min-width:901px')
s=s.rstrip()
s=re.sub(r'\s*</body>\s*</html>\s*$','',s)+MOBILE_HTML
if not s.endswith('</html>'): s=re.sub(r'(</body>)?\s*(</html>)?\s*$','',s)+'\n</body>\n</html>\n'
open(OUT+'history.html','w',encoding='utf-8').write(s)
print('history.html',len(s))
