#!/usr/bin/env python3
"""Post-step for the Stolen Power site: wordmark in the top left, About link in the header and menu.
Idempotent. Run after port_tl.py / port_hih.py / build_hih_mobile.py."""
import re,glob,os,sys
SITE='/home/claude/site'
WM='<span class="sp-wm"><i>Stolen</i><b>Power</b></span>'
def css(font):
    return ('<style id="sp-brand">@font-face{font-family:"SP Bayard";src:url(%s) format("woff2");font-display:swap}'
    '.sp-wm{display:inline-flex;align-items:center;gap:0;font-family:"SP Bayard","Anton",Impact,sans-serif;font-size:clamp(27px,2.2vw,38px);line-height:1;letter-spacing:.015em;white-space:nowrap;color:inherit;text-decoration:none}'
    '.sp-wm i{font-style:normal;text-transform:lowercase;background:#1C1C1C;color:#FFFDF8;padding:.13em .2em .03em .22em}'
    '.sp-wm b{font-weight:400;text-transform:uppercase;background:#FFD05F;color:#1C1C1C;padding:.13em .22em .03em;rotate:-4deg;translate:-.05em .04em;position:relative;transition:rotate .3s cubic-bezier(.3,1.5,.5,1),translate .3s cubic-bezier(.3,1.5,.5,1)}'
    'a:hover>.sp-wm b,a:focus-visible>.sp-wm b{rotate:5deg;translate:.16em -.14em}'
    '.brand,.sp-brand,.the-header__name{text-decoration:none;align-items:center}'
    '.sp-nav-r{display:flex;align-items:center;justify-content:flex-end;gap:10px}'
    '.sp-about{display:inline-block;box-sizing:border-box;border:1.5px solid #1A1A1A;background:#FDF9F9;color:#1A1A1A;text-decoration:none;white-space:nowrap;padding:11.5px 24px;font-size:clamp(13px,1vw,17px);line-height:inherit;transition:background-color .2s,color .2s}'
    '.sp-about:hover{background:#1C1C1C;color:#FFFDF8;border-color:#1C1C1C}'
    '.sp-about:hover{box-shadow:0 0 0 1px rgba(253,249,249,.6)}'
    'a.sp-ab{background:#FFD05F!important;color:#1C1C1C!important;border-color:#FFD05F!important}'
    '.the-header__tagline{display:none!important}'
    '@media (max-width:640px){.topnav .sp-about,.top .sp-about,.the-header .sp-about{display:none}.sp-wm{font-size:24px}}'
    '@media (max-width:900px){.topnav .brand{display:flex!important}}'
    '.sheet-top,.sp-sheet-top{display:grid!important;grid-template-columns:1fr auto 1fr;align-items:center}.sheet-top>a,.sp-sheet-top>a{justify-self:start}.sheet-top>.close,.sp-sheet-top>.sp-close{grid-column:2}'
    '@media (max-width:480px){.sp-phone-brand .sp-wm{font-size:22px}.sp-phone-brand .menu{width:56px!important}.sp-phone-brand .cta-top{padding-inline:12px!important}}'
    '.sp-wm b{box-shadow:.07em .07em 0 #1A1A1A}'
    '.sp-wm i,header .cta-top,.the-header__cta,header .menu,.the-header__menu{box-shadow:0 0 0 1px rgba(253,249,249,.6)}'
    '@media (prefers-reduced-motion:reduce){.sp-wm b{transition:none}}</style>')%font
CLOSE_JS='<script id="sp-close-pos">/* the menu\'s Close button sits exactly where the menu button was */(function(){var d=document;function pos(){var m=d.querySelector("#menuBtn,.the-header__menu"),c=d.querySelector(".sheet .close,.sp-sheet .sp-close");if(!m||!c)return;var r=m.getBoundingClientRect();if(!r.width)return;c.style.position="fixed";c.style.left=(r.left+r.width/2)+"px";c.style.top=(r.top+r.height/2)+"px";c.style.translate="-50% -50%";c.style.margin="0";}d.addEventListener("click",function(e){if(e.target.closest&&e.target.closest("#menuBtn,.the-header__menu"))pos();},true);addEventListener("resize",pos);})();</script>'
TONE_JS='<script id="sp-nav-tone">/* header items switch to light-on-dark when the page behind them is dark, so they never disappear */(function(){var d=document,cv=d.createElement("canvas"),cx,cache={};cv.width=cv.height=1;function parse(c){var m=/rgba?\\(([^)]+)\\)/.exec(c);if(!m)return null;var p=m[1].split(/[, \\/]+/).map(parseFloat);return[p[0],p[1],p[2],p.length>3?p[3]:1]}function imgc(e){var k=e.currentSrc||e.src;if(k in cache)return cache[k];try{cx=cx||cv.getContext("2d",{willReadFrequently:true});cx.clearRect(0,0,1,1);cx.drawImage(e,0,0,1,1);var q=cx.getImageData(0,0,1,1).data;cache[k]=q[3]>200?[q[0],q[1],q[2],1]:null}catch(x){cache[k]=null}return cache[k]}function behind(it){var r=it.getBoundingClientRect();if(r.width<4)return null;var st=d.elementsFromPoint(r.left+r.width/2,r.top+r.height/2);for(var i=0;i<st.length;i++){var e=st[i];if(e===it||it.contains(e))continue;var cs=getComputedStyle(e);if(cs.visibility==="hidden"||+cs.opacity<.5)continue;if(e.tagName==="IMG"){if(cs.mixBlendMode==="normal"&&e.complete&&e.naturalWidth&&e.getBoundingClientRect().width>r.width){var c=imgc(e);if(c)return c}continue}var b=parse(cs.backgroundColor);if(b&&b[3]>.5)return b}return[253,249,249,1]}var SEL=["header .brand,header .the-header__name","header #menuBtn,header .the-header__menu","header .sp-about","header .cta-top,header .the-header__cta"];function run(){SEL.forEach(function(s,n){d.querySelectorAll(s).forEach(function(it){var c=behind(it);if(!c)return;var L=(.2126*c[0]+.7152*c[1]+.0722*c[2])/255;it.classList.toggle("sp-dark",L<.4);if(n===0)it.classList.toggle("sp-onyellow",Math.abs(c[0]-255)+Math.abs(c[1]-208)+Math.abs(c[2]-95)<70)})})}var q=0;function later(){if(!q){q=1;requestAnimationFrame(function(){q=0;run()})}}d.addEventListener("scroll",later,true);addEventListener("resize",later);addEventListener("load",run);d.addEventListener("click",function(){setTimeout(run,450)},true);setInterval(run,500);run()})();</script>'
def patch(s,root):
    font=root+'fonts/BAYARD-Regular.woff2'
    s=re.sub(r'<style id="sp-brand">.*?</style>','',s,flags=re.S)
    s=s.replace('</head>',css(font)+'</head>',1)
    s=re.sub(r'<script id="sp-close-pos">.*?</script>','',s,flags=re.S)
    s=re.sub(r'<script id="sp-nav-tone">.*?</script>','',s,flags=re.S)
    k=s.rfind('</body>'); s=s[:k]+CLOSE_JS+s[k:]
    # brand text -> wordmark (header and menu sheet)
    s=re.sub(r'(<a class="(?:brand|sp-brand)"[^>]*>)(?:<span>Advancement Project</span><span>People-centered power</span>|Advancement Project)(</a>)',
             lambda m:m.group(1).replace('>',' aria-label="Stolen Power, home">',1)+WM+m.group(2),s)
    # phone-design headers (How It Happens phone pages, Timeline): add the wordmark and mark the header
    if '<header class="top">' in s and '<header class="top"><a class="brand"' not in s:
        s=s.replace('<header class="top">','<header class="top sp-phone-brand"><a class="brand" href="pcp-home.html" aria-label="Stolen Power, home">'+WM+'</a>',1)
    s=s.replace('<header class="topnav">','<header class="topnav sp-phone-brand">',1)
    # About in the header
    if 'class="sp-about"' not in s:
        s=re.sub(r'<div class="nav-r">(<a class="cta-top"[^>]*>[^<]*</a>)</div>',
                 r'<div class="nav-r sp-nav-r"><a class="sp-about" href="about.html">About</a>\1</div>',s)
        s=re.sub(r'(</button>\s*)(<a class="cta-top"[^>]*>[^<]*</a>)(\s*</header>)',
                 r'\1<div class="sp-nav-r"><a class="sp-about" href="about.html">About</a>\2</div>\3',s)
    # About in the menu sheet only
    s=re.sub(r'<a class="(?:pill )?sp-ab" href="/?about\.html">About</a>','',s)
    i=s.find('Site menu')
    if i>=0:
        s=s[:i]+re.sub(r'<a( class="pill")? href="(/?)place-virginia\.html">Virginia</a>',
                 lambda m:m.group(0)+('<a class="pill sp-ab" href="%sabout.html">About</a>' if m.group(1) else '<a class="sp-ab" href="%sabout.html">About</a>')%m.group(2),s[i:],count=1)
    return s
NUXT_JS=r"""
  /* wordmark and About link in the studio header, added after the page has hydrated */
  function spBrand(){var n=d.querySelector('a.the-header__name');if(n&&!n.querySelector('.sp-wm')){n.setAttribute('aria-label','Stolen Power, home');n.innerHTML='<span class="sp-wm"><i>Stolen</i><b>Power</b></span>';}
    var c=d.querySelector('.the-header__cta');if(c&&!d.querySelector('.the-header .sp-about')){var a=d.createElement('a');a.className='sp-about';a.href='/about.html';a.textContent='About';a.style.cssText='position:absolute;display:flex;align-items:center;padding:0 24px;z-index:2';c.parentNode.insertBefore(a,c);}
    var ab=d.querySelector('.the-header .sp-about');if(ab&&c){var h=c.parentNode.getBoundingClientRect(),r=c.getBoundingClientRect();if(getComputedStyle(c.parentNode).position==='static')c.parentNode.style.position='relative';ab.style.top=(r.top-h.top)+'px';ab.style.height=r.height+'px';ab.style.right=(h.right-r.left+10)+'px';ab.style.fontSize=getComputedStyle(c).fontSize;}}
  /* wait for the studio app to finish hydrating before touching its header */
  function spHyd(){var n=d.getElementById('__nuxt'),a=n&&n.__vue_app__,x=a&&a.config&&a.config.globalProperties&&a.config.globalProperties.$nuxt;return !!(x&&x.isHydrating===false);}
  var spN=0,spT=setInterval(function(){spN++;if(d.readyState==='complete'&&spHyd()){clearInterval(spT);setTimeout(function(){spBrand();setInterval(spBrand,1500);},300);}else if(spN>24000){clearInterval(spT);}},50);
"""
def patch_nuxt(s):
    s=patch(s,'/')
    s=s.replace('<a class="sp-brand" href="/pcp-home.html"><span>Advancement Project</span><span>People-centered power</span></a>','<a class="sp-brand" href="/pcp-home.html" aria-label="Stolen Power, home">'+WM+'</a>')
    import re as _r
    s=_r.sub(r"\n  /\* wordmark and About link in the studio header.*?setInterval\(spBrand,1500\);\}\);\n",'',s,flags=_r.S)
    if 'function spBrand' not in s:
        k="  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&sheet.classList.contains('open'))set(false);},true);"
        assert k in s; s=s.replace(k,k+NUXT_JS)
        s=s.replace("['a.the-header__name','/pcp-home.html']","['a.the-header__name','/pcp-home.html'],['.the-header .sp-about','/about.html']")
    return s
n=0
for f in sorted(glob.glob(SITE+'/*.html')):
    if os.path.basename(f)=='how-it-happens.html': continue
    s=open(f,encoding='utf-8').read(); t=patch(s,'')
    if t!=s: open(f,'w',encoding='utf-8').write(t); n+=1
    print(os.path.basename(f),'wm',t.count('sp-wm"'),'about',t.count('class="sp-about"'),'menu',t.count('sp-ab"'))
for f in sorted(glob.glob(SITE+'/how-it-happens/**/index.html',recursive=True)):
    s=open(f,encoding='utf-8').read()
    if 'Stolen Power site wiring' not in s: continue
    t=patch_nuxt(s)
    if t!=s: open(f,'w',encoding='utf-8').write(t); n+=1
    print(f[len(SITE):],'spBrand' in t, t.count('sp-ab'))
print('changed',n)
