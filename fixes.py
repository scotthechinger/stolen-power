"""Post-step, runs last. Small copy and layout fixes from Scott's Dec 11 review of How It Happens. Idempotent.
1. "prison" in quotation marks in the school story headline (laptop bundle + prerendered page, phone page).
2. Gabriel quote removed from the school library block on the phone page (the laptop page hides it in restore.py's CSS).
3. Home story, Virginia map: "And now the part that isn't hypothetical" moved from top right to top left, above the headline."""
import re, os
S='/home/claude/site/'
def sub(path,pairs):
    t=open(S+path,encoding='utf-8').read(); o=t
    for a,b in pairs:
        if b in t: continue
        assert a in t,(path,a[:60]); t=t.replace(a,b)
    if t!=o: open(S+path,'w',encoding='utf-8').write(t); print('fixed',path)
NOTE_Y='168.33'
sub('how-it-happens/_nuxt/CkbSbuPQ.js',[
 ('title:`Over half used the same word\nPRISON.`','title:`Over half used the same word\n“PRISON.”`'),
 ('notes:{lines:[{text:`And now the part that isn’t hypothetical`,italic:!0}],color:`green`,x:914.17,y:216.67}','notes:{lines:[{text:`And now the part that isn’t hypothetical`,italic:!0}],color:`green`,x:490.83,y:%s}'%NOTE_Y)])
sub('how-it-happens/school/index.html',[
 ('<!--[--><!--[--><span class="__upper">prison</span><!--]--><!--[--><!--[-->.<!--]--><!--]--><!--]-->','<!--[--><!--[--><!--[-->“<!--]--><!--]--><!--[--><span class="__upper">prison</span><!--]--><!--[--><!--[-->.”<!--]--><!--]--><!--]-->')])
sub('how-it-happens/home/index.html',[
 ('section-home-rule__map-notes" style="--x:914.17;--y:216.67;"','section-home-rule__map-notes" style="--x:490.83;--y:%s;"'%NOTE_Y)])
p='how-it-happens-mobile-school.html'; t=open(S+p,encoding='utf-8').read(); o=t
t=re.sub(r'\s*<figure class="qcard[^>]*>(?:(?!</figure>).)*?you could just wash it off\.</blockquote><figcaption>Gabriel, age 8</figcaption></figure>','',t,flags=re.S)
t=t.replace('<i>PRISON.</i>','<i>“PRISON.”</i>')
if t!=o: open(S+p,'w',encoding='utf-8').write(t); print('fixed',p)

# 4. Houston page: ten different speakers, no one quoted twice (Dec 12)
import sys; sys.path.insert(0,'/home/claude'); import houston_quotes
p='place-houston.html'; t=open(S+p,encoding='utf-8').read(); n=houston_quotes.apply(t)
if n!=t: open(S+p,'w',encoding='utf-8').write(n); print('fixed',p)

# 5. Favicons (Dec 12): yellow SP block on ink. Files live in /home/claude/fav.
import glob, shutil
ICONS='<!--sp-icons--><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#1A1A1A">'
for n in ('favicon.ico','favicon-32.png','icon-192.png','icon-512.png','apple-touch-icon.png'): shutil.copy('/home/claude/fav/'+n,S+n)
shutil.copy('/home/claude/fav/favicon.ico',S+'how-it-happens/favicon.ico')
for h in glob.glob(S+'*.html')+glob.glob(S+'how-it-happens/**/index.html',recursive=True):
    t=open(h,encoding='utf-8').read()
    if 'sp-icons' in t or '</head>' not in t: continue
    t=re.sub(r'<link rel="(?:shortcut )?icon"[^>]*>','',t)
    open(h,'w',encoding='utf-8').write(t.replace('</head>',ICONS+'</head>',1)); print('icons',h[len(S):])

# 6. Tracker: Iowa ICE-cooperation bill is HF 2041, not HF 2401 (digits were swapped; checked against the Iowa House Journal, 14 Jan 2026)
sub('tracker.html',[('HF 2401','HF 2041')])

# 7. Tracker labels (Dec 13): Florida companions each carry their own number; federal bills written S. / H.R.
sub('tracker.html',[('{bill:"HB 479 / SB 718",state:"FL"','{bill:"HB 479",state:"FL"'),
 ('{bill:"SB 718 / HB 479",state:"FL"','{bill:"SB 718",state:"FL"'),
 ('{bill:"SB 685 / HB 3881",state:"U.S. Congress"','{bill:"S. 685 / H.R. 3881",state:"U.S. Congress"'),
 ("function billUrl(d){var m=/^([A-Z]+)\\s*(\\d+)/.exec(d.bill);if(!m)return '';var p=m[1],n=m[2],","function billUrl(d){var m=/^([A-Z.]+)\\s*(\\d+)/.exec(d.bill);if(!m)return '';var p=m[1].replace(/\\./g,''),n=m[2],")])

# 8. Jackson is 82% Black (Census QuickFacts, Black alone 82.0%), everywhere; "Black" capitalized (Dec 13)
sub('place-jackson.html',[('<b>80%</b><span>Black','<b>82%</b><span>Black')])
sub('how-it-happens/_nuxt/CkbSbuPQ.js',[('title:`Eighty\npercent\nBlack.`','title:`82\nPercent\nBlack.`'),
 ('text:`82% of Jackson’s citizens are black`','text:`82% of Jackson’s citizens are Black`')])
sub('how-it-happens/water/index.html',[('<!--[--><!--[--><!--[-->Eighty<!--]--><!--]--><!--]--> </span>','<!--[--><!--[--><!--[-->82<!--]--><!--]--><!--]--> </span>'),
 ('<!--[--><!--[--><!--[-->82<!--]--><!--]--><!--]--> </span><span class="section-majority__line" data-v-b099517d><!--[--><!--[--><!--[-->percent<!--]-->','<!--[--><!--[--><!--[-->82<!--]--><!--]--><!--]--> </span><span class="section-majority__line" data-v-b099517d><!--[--><!--[--><!--[-->Percent<!--]-->'),
 ('>82% of Jackson’s citizens are black </span>','>82% of Jackson’s citizens are Black </span>')])
# 9. Tracker: both Florida water bills died in committee on 13 Mar 2026 (Florida Senate site)
sub('tracker.html',[('{bill:"HB 479",state:"FL",filed:"2025-11-19",title:"Land and Water Management",issue:"Environment",status:"Introduced"','{bill:"HB 479",state:"FL",filed:"2025-11-19",title:"Land and Water Management",issue:"Environment",status:"Died in committee"'),
 ('{bill:"SB 718",state:"FL",filed:"2026-01-13",title:"Water Management",issue:"Environment",status:"Introduced"','{bill:"SB 718",state:"FL",filed:"2026-01-13",title:"Water Management",issue:"Environment",status:"Died in committee"')])

# 10. Homepage story tiles are a preview, not three separate doors (Scott, Dec 13): one link to the How It Happens intro, on every screen size
p='pcp-home.html'; t=open(S+p,encoding='utf-8').read(); o=t
if 'probs-link' not in t:
    t=re.sub(r'<a class="prob" href="how-it-happens/\w+/" data-story="\w+"','<span class="prob"',t)
    i=t.index('<div class="probs">'); j=t.index('</div>',i)
    blk=t[i:j].replace('</a>','</span>').replace('<span class="go">Start</span>','')
    blk=blk.replace('<div class="probs">','<p class="probs-cap lbl">A preview of what\u2019s inside · you\u2019ll choose one</p>\n      <a class="probs-link" href="how-it-happens.html" aria-label="How It Happens: three everyday problems. Your home, your kid\u2019s school, your water."><span class="probs">',1)
    t=t[:i]+blk+'</span></a>'+t[j+len('</div>'):]
    t=t.replace('</head>','<style id="sp-probs">.probs-link{display:block;text-decoration:none;color:inherit}.probs-link .probs{display:grid}.probs-link .prob{pointer-events:none}.probs-cap{margin:0 0 4px;opacity:.75}.probs-link:hover .prob,.probs-link:focus-visible .prob{rotate:0deg;translate:0 -10px;box-shadow:4px 10px 22px rgba(0,0,0,.2)}.probs-link:hover .prob img.ico{transform:translate(-3px,-5px) scale(1.06) rotate(-2deg)}</style></head>',1)
if t!=o: open(S+p,'w',encoding='utf-8').write(t); print('fixed',p)

# 11. Find your campaign: the three filter buttons also filter the cards under the map (Dec 13)
sub('find-your-campaign.html',[
 ("""return '<div class="grp"><h2>'+gr[1]+'</h2></div><div class="cgrid">'+PINS""","""return '<div class="cgroup" data-g="'+gr[0]+'"><div class="grp"><h2>'+gr[1]+'</h2></div><div class="cgrid">'+PINS"""),
 ("""}).join('')+'</div>';\n  }).join('');""","""}).join('')+'</div></div>';\n  }).join('');"""),
 ("""p.classList.toggle('dim', f!=='all' && !p.classList.contains(f)); });\n  };""","""p.classList.toggle('dim', f!=='all' && !p.classList.contains(f)); });\n    document.querySelectorAll('.cgroup').forEach(function(g){ g.hidden = f!=='all' && g.dataset.g!==f; });\n  };""")])

# ---- 13 Dec audit fixes ----
# audit item 1: Safari hid quote text behind the floated portraits (shape-outside on a float with a negative margin). Plain float wraps the same in every browser.
for h in glob.glob(S+'*.html'):
    t=open(h,encoding='utf-8').read()
    if ';shape-outside:margin-box' in t: open(h,'w',encoding='utf-8').write(t.replace(';shape-outside:margin-box','')); print('fixed float',h[len(S):])
# audit item 3: the Timeline's compact navigator only updated under 720px while the upright layout runs to 900px
sub('history.html',[("(function(){const m=matchMedia('(max-width:720px)'),num=document.getElementById('mNum')","(function(){const m=matchMedia('(max-width:900px)'),num=document.getElementById('mNum')")])

# audit item 2: on a very slow connection the header additions went ahead after 20 seconds, before the studio app had started, and crashed it. They now wait for it however long it takes (restore.py has the same change).
for r in ('','home/','school/','water/'):
    sub('how-it-happens/'+r+'index.html',[("if((d.readyState==='complete'&&spHyd())||spN>400){clearInterval(spT);setTimeout(function(){spBrand();setInterval(spBrand,1500);},300);}","if(d.readyState==='complete'&&spHyd()){clearInterval(spT);setTimeout(function(){spBrand();setInterval(spBrand,1500);},300);}else if(spN>24000){clearInterval(spT);}")])

# audit item 9: on short sideways screens (tablets, small laptops) the Timeline scales down with the screen height but its two bottom bars did not, so they covered the lower row of events
p='history.html'; t=open(S+p,encoding='utf-8').read()
if 'sp-tl-short' not in t:
    open(S+p,'w',encoding='utf-8').write(t.replace('</head>','<style id="sp-tl-short">@media (min-width:901px) and (max-height:880px){.eranav,.ptn{zoom:.74}.keyhint{display:none}}@media (min-width:901px) and (max-height:700px){.eranav,.ptn{zoom:.62}}</style></head>',1)); print('fixed',p)

# ---- audit batch 2 (13 Dec) ----
SITE_URL='https://stolen-power.onrender.com'   # change to https://stolenpower.org when the full site takes the domain
LIVE=False                                     # True at full launch: lets search engines in
# item 5: Mississippi's own bill page shows raw code in current Chrome; LegiScan renders everywhere
sub('tracker.html',[("case 'MS':return 'https://billstatus.ls.state.ms.us/2026/pdf/history/'+p+'/'+p+('0000'+n).slice(-4)+'.xml';","case 'MS':return 'https://legiscan.com/MS/bill/'+p+n+'/2026';"),
# item 10: the table turned into stacked cards only under 980px, so a sideways tablet got a table wider than its screen
 ("@media (max-width:980px){\n  .kpis{","@media (max-width:1100px){\n  .kpis{")])
# item 7: the full site answers at /houston, so the film's link and QR code keep working after the domain moves
os.makedirs(S+'houston',exist_ok=True)
open(S+'houston/index.html','w',encoding='utf-8').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=/place-houston.html"><link rel="canonical" href="/place-houston.html"><title>Houston | Stolen Power</title><meta name="robots" content="noindex"><script>location.replace("/place-houston.html"+location.hash)</script></head><body><p><a href="/place-houston.html">Stolen Power: Houston</a></p></body></html>')
# item 21: a branded "page not found"
open(S+'404.html','w',encoding='utf-8').write("""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found | Stolen Power</title><meta name="robots" content="noindex"><link rel="icon" href="/favicon.ico" sizes="48x48">
<style>@font-face{font-family:B;src:url(/fonts/BAYARD-Regular.woff2) format("woff2");font-display:swap}html,body{height:100%;margin:0}body{background:#1A1A1A;color:#FDF9F9;font-family:Helvetica,Arial,sans-serif;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:24px;box-sizing:border-box}
.wm{display:inline-flex;font:400 44px/.9 B,Impact,sans-serif;text-transform:uppercase;text-decoration:none;margin-bottom:48px}.wm i{font-style:normal;background:#FDF9F9;color:#1A1A1A;padding:8px 10px 2px}.wm b{font-weight:400;background:#FFD05F;color:#1A1A1A;padding:8px 10px 2px;transform:rotate(-4deg)}
h1{font:400 clamp(64px,13vw,170px)/.86 B,Impact,sans-serif;text-transform:uppercase;margin:0 0 20px}p{font-size:19px;line-height:1.5;max-width:30em;margin:0 0 30px;opacity:.85}.b{display:inline-block;background:#D396FF;color:#1A1A1A;text-decoration:none;padding:14px 24px;font-weight:700;margin:4px}.b.g{background:none;color:#FDF9F9;border:1.5px solid #FDF9F9}</style></head>
<body><a class="wm" href="/" aria-label="Stolen Power, home"><i>Stolen</i><b>Power</b></a><h1>This page is missing.</h1><p>The address may have changed, or the page may not be up yet.</p><div><a class="b" href="/">Go to the front page</a><a class="b g" href="/find-your-campaign.html">Find your campaign</a></div></body></html>""")
# items 15, 16, 17, 18 on every page
shutil.copy('/home/claude/fav/share.png',S+'share.png')
open(S+'robots.txt','w').write('User-agent: *\n'+('Allow: /\n' if LIVE else 'Disallow: /\n'))
HEADX='<!--sp-headx--><meta property="og:image" content="%s/share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:type" content="website"><meta property="og:site_name" content="Stolen Power"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%s/share.png">%s<style id="sp-foot-tap">footer a,.foot a,.sp-foot a{display:inline-block;padding-top:4px;padding-bottom:4px}</style>'%(SITE_URL,SITE_URL,'' if LIVE else '<meta name="robots" content="noindex">')
for h in glob.glob(S+'*.html')+glob.glob(S+'how-it-happens/**/index.html',recursive=True):
    if h.endswith('404.html'): continue
    t=open(h,encoding='utf-8').read(); o=t
    t=re.sub(r'<!--sp-headx-->.*?</style>','',t,flags=re.S)
    if '<meta name="robots"' in t and not LIVE: t=re.sub(r'<meta name="robots"[^>]*>','',t)   # one tag only; HEADX carries it
    t=t.replace('</head>',HEADX+'</head>',1)
    # item 17: the logo goes to the front door, not to a file name
    t=t.replace('href="pcp-home.html#','href="./#').replace('href="pcp-home.html"','href="./"').replace('"/pcp-home.html"','"/"').replace("'/pcp-home.html'","'/'")
    if t!=o: open(h,'w',encoding='utf-8').write(t)
# item 21: studio page titles end like every other tab
for r in ('','home/','school/','water/'):
    p='how-it-happens/'+r+'index.html'; t=open(S+p,encoding='utf-8').read(); n=t.replace(' — Advancement Project</title>',' | Stolen Power</title>')
    if n!=t: open(S+p,'w',encoding='utf-8').write(n)
p='how-it-happens/_nuxt/CkbSbuPQ.js'; t=open(S+p,encoding='utf-8').read(); n=t.replace(' — Advancement Project`',' | Stolen Power`')
if n!=t: open(S+p,'w',encoding='utf-8').write(n); print('fixed titles')
# item 11: a decorative circle made the laptop stories wider than the screen
for r in ('','home/','school/','water/'):
    p='how-it-happens/'+r+'index.html'; t=open(S+p,encoding='utf-8').read()
    if 'sp-clipx' not in t: open(S+p,'w',encoding='utf-8').write(t.replace('</head>','<style id="sp-clipx">html,body{overflow-x:clip}/* item 12: credits never under 11px; the section bar gives way on short screens */.quote-card__cite,.section-voices__cite{font-size:max(11px,.675rem)!important}@media (max-height:820px){#sp-secbar{zoom:.82}}</style></head>',1))
