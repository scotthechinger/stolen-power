"""Builds the Houston launch site (stolenpower.org) from the full site's Houston page.
Output: /home/claude/launch/  ->  index.html (forwards to /houston/), houston/index.html, fonts/, img/, favicon.ico
Only the Houston page ships. Fill in the three settings below when the final links exist."""
import re, os, shutil
SRC='/home/claude/site/'; OUT='/home/claude/launch/'
REPORT_URL='https://advancementproject.org/resource/houston-school-district-state-takeover'        # final report address (Advancement Project). Empty = buttons say the report is coming.
VIMEO_ID='1254834904?h=224a9d02d4'          # e.g. '123456789' or '123456789?h=abcdef' for an unlisted draft. Empty = placeholder panel.
UPDATES_URL=''       # sign-up form address. Empty = button says sign-up is not connected yet.
STORY_FORM='https://docs.google.com/forms/d/e/1FAIpQLSeTatxbMU7zNTn9s9Vv8ckEHncsjvArm9pnIEyMhyxcQJ0jrg/viewform'
PREVIEW=True         # True keeps search engines out until launch
LAUNCH_URL='https://stolen-power-houston.onrender.com'   # change to https://stolenpower.org at launch

s=open(SRC+'place-houston.html',encoding='utf-8').read()
def cut(a,b,t,keep=''):
    i=t.index(a); j=t.index(b,i)+len(b); return t[:i]+keep+t[j:]
# head
s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<base href="/">'+('\n<meta name="robots" content="noindex">' if PREVIEW else ''),1)
s=re.sub(r'<!--sp-headx-->.*?(?=<style id="sp-foot-tap">)','<!--sp-headx--><meta property="og:image" content="%s/share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:type" content="website"><meta property="og:url" content="%s/houston/"><meta property="og:site_name" content="Stolen Power"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%s/share.png">'%(LAUNCH_URL,LAUNCH_URL,LAUNCH_URL),s,flags=re.S)
s=s.replace('href="./" aria-label="Stolen Power, home"','href="/houston/" aria-label="Stolen Power"')
s=re.sub(r'<title>.*?</title>','<title>Houston: Our children\'s school | Stolen Power</title>',s,count=1)
s=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="In 2023 Texas removed Houston\'s elected school board. Watch the film, read the report, and hear from the parents, teachers and students living with it.">\n<meta property="og:title" content="Stolen Power: Houston">\n<meta property="og:description" content="In 2023 Texas removed Houston\'s elected school board. Watch the film and read the report.">',s,count=1)
# header: wordmark + two buttons, no menu
s=cut('<header class="topnav" id="topnav">','</header>',s,'''<header class="topnav" id="topnav">
  <a class="brand" href="/houston/" aria-label="Stolen Power"><span class="sp-wm"><i>Stolen</i><b>Power</b></span></a>
  <div class="nav-r sp-nav-r"><a class="sp-about" href="/houston/#film" data-film>Watch the film</a><a class="cta-top" href="/houston/#report">Read the report</a></div>
</header>''')
s=cut('<div class="sheet" id="sheet"','</div>\n</div>\n',s)
# hero: film + report buttons; the film takes over the hero block when played
s=s.replace('<span class="lbl">Places · one of three</span>','<span class="lbl">The state takeover of Houston’s schools</span>',1)
s=s.replace('''<p class="psub" data-r="drop" style="--d:.15s">Our children's school</p>''','''<p class="psub" data-r="drop" style="--d:.15s">Our children's school</p>
      <div class="btns hl-btns" data-r="rise" style="--d:.25s"><button type="button" class="btn hl-play" data-film><span class="tri" aria-hidden="true"></span>Watch the film</button><a class="btn ghost" href="/houston/#report">Read the report <i>→</i></a></div>''',1)
s=s.replace('<section class="phead place"','<section class="phead place" id="film"',1)
s=s.replace('''  </div>\n</section>\n<div class="pstats"''','''  </div>
  <div class="hl-film" id="filmBox" hidden><div class="hl-frame" id="filmFrame"></div><button type="button" class="hl-x" id="filmClose">Close film</button></div>
</section>
<div class="pstats"''',1)
import sys; sys.path.insert(0,'/home/claude'); import houston_quotes
s=houston_quotes.apply(s)
# closing block: the four asks
REPORT='''<section class="hl-report" id="report">
  <div class="wrap">
    <div class="kicker"><span class="sticker" data-r="slap">The report</span><span class="lbl">Advancement Project</span></div>
    <h2 class="bay d-xl" data-r="rise"><b>Read the report.</b></h2>
    <p class="lead">Advancement Project’s report on the state takeover of Houston’s schools, and what it has meant for the families inside them.</p>
    <div class="btns"><a class="btn" id="reportBtn" href="#" target="_blank" rel="noopener">Read the report <i>→</i></a><button type="button" class="btn ghost" id="shareBtn">Share the report <i>↗</i></button></div>
  </div>
</section>
'''
ASK3=('<a class="hl-ask" id="ask3" href="%s" target="_blank" rel="noopener"><span class="n">03</span><b>Sign up for updates</b><span>The full site and experience are on the way. Hear when they open.</span><i>→</i></a>'%UPDATES_URL) if UPDATES_URL else '<div class="hl-ask soon" id="ask3" aria-disabled="true"><span class="n">03</span><b>Sign up for updates</b><span>The full site and experience are on the way. Sign-up opens soon.</span><i class="tag">Coming soon</i></div>'
ASKS='''<section class="closer-cta" id="act">
  <div class="wrap">
    <h2 class="bay d-xl" data-r="rise"><b>What you can do</b></h2>
    <div class="hl-asks">
      <a class="hl-ask" id="ask1" href="#" target="_blank" rel="noopener"><span class="n">01</span><b>Read the report</b><span>Advancement Project’s findings on the Houston takeover.</span><i>→</i></a>
      <button type="button" class="hl-ask" id="ask2"><span class="n">02</span><b>Share it</b><span>Send it to a parent, a teacher, a neighbor, a reporter.</span><i>↗</i></button>
      %s
      <a class="hl-ask" href="%s" target="_blank" rel="noopener"><span class="n">04</span><b>Share your story</b><span>If the state took a decision away from your school or your city, tell us in your words.</span><i>→</i></a>
    </div>
    <p class="hl-soon"><i>Houston is just one story of stolen power from around the country.</i> Full site and experience coming soon.</p>
  </div>
</section>
''' % (ASK3, STORY_FORM)
s=cut('<section class="closer-cta">','</section>\n',s,ASKS)
# the report sits right under the numbers
k=s.index('<div class="pbody">'); s=s[:k]+REPORT+s[k:]
s=cut('<nav class="pswitch"','</nav>',s)
s=cut('<div class="fgrid">','    <div class="fbase">',s,'    <div class="fbase">')
s=s.replace('<body class="has-pill">','<body>',1)
# scripts: drop the full site's, add a small one
i=s.index('<script>\n(function(){\n  var d=document, reduce='); j=s.rindex('</body>')
JS='''<script>
(function(){
  var d=document, CFG={report:%r, vimeo:%r, updates:%r};
  d.documentElement.classList.add('js');
  var nav=d.getElementById('topnav'); function onScroll(){ nav.classList.toggle('solid', scrollY>40); } addEventListener('scroll',onScroll,{passive:true}); onScroll();
  var io=('IntersectionObserver' in window)?new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.remove('pre'); io.unobserve(e.target); } }); },{rootMargin:'0px 0px -10%% 0px',threshold:.1}):null;
  if(io) [].forEach.call(d.querySelectorAll('[data-r]'),function(el){ el.classList.add('pre'); io.observe(el); });
  var toast=d.createElement('div'); toast.className='toast'; toast.setAttribute('role','status'); d.body.appendChild(toast); var tt;
  function note(m){ toast.textContent=m; toast.classList.add('show'); clearTimeout(tt); tt=setTimeout(function(){toast.classList.remove('show')},3200); }
  /* the film takes over the opening block */
  var head=d.getElementById('film'), box=d.getElementById('filmBox'), frame=d.getElementById('filmFrame');
  function play(e){ if(e) e.preventDefault();
    frame.innerHTML=CFG.vimeo?'<iframe src="https://player.vimeo.com/video/'+CFG.vimeo+(CFG.vimeo.indexOf('?')<0?'?':'&')+'autoplay=1&title=0&byline=0&portrait=0" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="Stolen Power: Houston"></iframe>':'<div class="hl-ph"><b>The Houston film goes here</b><span>Draft in progress</span></div>';
    box.hidden=false; head.classList.add('playing'); scrollTo({top:0,behavior:'smooth'}); d.getElementById('filmClose').focus(); }
  function stop(){ frame.innerHTML=''; box.hidden=true; head.classList.remove('playing'); }
  [].forEach.call(d.querySelectorAll('[data-film]'),function(b){ b.addEventListener('click',play); });
  d.getElementById('filmClose').addEventListener('click',stop);
  d.addEventListener('keydown',function(e){ if(e.key==='Escape'&&!box.hidden) stop(); });
  /* report, share, sign-up */
  ['reportBtn','ask1'].forEach(function(id){ var a=d.getElementById(id); if(CFG.report) a.href=CFG.report; else a.addEventListener('click',function(e){ e.preventDefault(); note('The report link goes live at launch.'); }); });
  function share(){ var u=CFG.report||location.origin+'/houston', data={title:'Stolen Power: Houston',text:'In 2023 Texas removed Houston\\u2019s elected school board. Read what happened next.',url:u};
    if(navigator.share) navigator.share(data).catch(function(){}); else if(navigator.clipboard) navigator.clipboard.writeText(u).then(function(){ note('Link copied.'); }); else note(u); }
  d.getElementById('shareBtn').addEventListener('click',share); d.getElementById('ask2').addEventListener('click',share);
})();
</script>
''' % (REPORT_URL,VIMEO_ID,UPDATES_URL)
s=s[:i]+JS+s[j:]
CSS='''<style id="hl-css">
.hl-btns{margin-top:clamp(22px,2.6vw,40px)}
.hl-play .tri{width:0;height:0;border-left:.7em solid currentColor;border-top:.42em solid transparent;border-bottom:.42em solid transparent}
.sp-nav-r{gap:8px}
.phead.playing{padding:0;background:#000}
.phead.playing>.place-head{display:none}
.hl-film[hidden]{display:none}
.hl-film{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:min(100svh,56.25vw + 150px);padding:84px var(--gut) 28px;background:#000}
.hl-frame{width:min(100%,calc((100svh - 170px)*16/9));aspect-ratio:16/9;background:#111}
.hl-frame iframe{width:100%;height:100%;border:0;display:block}
.hl-ph{width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;color:var(--paper);text-align:center;border:2px dashed rgba(253,249,249,.4)}
.hl-ph b{font-family:var(--bay-b);font-weight:400;text-transform:uppercase;font-size:clamp(28px,4vw,64px);line-height:1}
.hl-ph span{font-family:var(--serif);font-style:italic;opacity:.7}
.hl-x{margin-top:18px;background:var(--paper);color:var(--ink);border:0;padding:10px 22px;font-size:14px;cursor:pointer}
.playing~* {}
.hl-report{background:var(--purple);padding:clamp(72px,9vw,150px) var(--gut)}
.hl-report h2{margin:clamp(14px,1.6vw,26px) 0}
.hl-report .lead{max-width:34em;margin:0}
.hl-asks{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:clamp(26px,3vw,48px) 0 0}
.hl-ask{position:relative;display:flex;flex-direction:column;gap:10px;text-align:left;text-decoration:none;background:var(--paper);color:var(--ink);border:0;padding:22px 22px 54px;font:inherit;cursor:pointer;transition:transform .3s var(--ez),background-color .2s}
.hl-ask:hover{transform:translateY(-4px);background:var(--yellow)}
.hl-ask.soon{cursor:default;opacity:.72}.hl-ask.soon:hover{transform:none;background:var(--paper)}.hl-ask.soon .tag{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;background:var(--ink);color:var(--paper);padding:5px 9px;right:16px;bottom:14px}
.hl-ask .n{font-family:var(--serif);font-style:italic;opacity:.6}
.hl-ask b{font-family:var(--bay-b);font-weight:400;text-transform:uppercase;font-size:clamp(30px,2.6vw,46px);line-height:.95}
.hl-ask span:not(.n){font-size:15px;line-height:1.45}
.hl-ask i{position:absolute;right:20px;bottom:16px;font-style:normal;font-size:22px}
.hl-soon{margin:clamp(34px,4vw,64px) 0 0!important;max-width:40em;opacity:.85}
.hl-soon i{font-family:var(--serif);color:var(--yellow)}
.foot{padding-top:28px;padding-bottom:36px}
.fbase{border-top:0!important;padding-top:0!important}
@media (max-width:980px){.hl-asks{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.hl-asks{grid-template-columns:1fr}.sp-about{display:none}.hl-film{padding-top:76px;min-height:0}}
</style>
'''
s=s.replace('</head>',CSS+'</head>',1)
s=re.sub(r'<script id="sp-close-pos">.*?</script>','',s,flags=re.S)
os.makedirs(OUT+'houston',exist_ok=True)
open(OUT+'houston/index.html','w',encoding='utf-8').write(s)
open(OUT+'index.html','w',encoding='utf-8').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=/houston/"><link rel="canonical" href="/houston/"><title>Stolen Power</title>'+('<meta name="robots" content="noindex">' if PREVIEW else '')+'<script>location.replace("/houston/"+location.hash)</script></head><body><p><a href="/houston/">Stolen Power: Houston</a></p></body></html>')
# assets actually used
for d_ in ('fonts','img'): os.makedirs(OUT+d_,exist_ok=True)
used=set(re.findall(r'(?:src|href)="((?:img|fonts)/[^"]+)"',s))|set(re.findall(r'url\(["\']?((?:img|fonts)/[^)"\']+)',s))
for u in sorted(used):
    if os.path.exists(SRC+u): shutil.copy(SRC+u,OUT+u)
    else: print('missing asset',u)
for n in ('favicon.ico','favicon-32.png','icon-192.png','icon-512.png','apple-touch-icon.png','share.png'): shutil.copy('/home/claude/fav/houston/'+n,OUT+n)  # sp-icons: Houston uses the school icon; tags come from the source page
left=[h for h in re.findall(r'href="([^"#][^"]*)"',s) if not h.startswith(('http','/houston','fonts/','img/','/favicon','favicon','mailto'))]
print('built',len(s),'bytes; assets',len(used),'; stray links:',sorted(set(left)))
