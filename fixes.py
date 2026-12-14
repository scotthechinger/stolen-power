"""Post-step, runs last. Small copy and layout fixes from Scott's Dec 11 review of How It Happens. Idempotent.
1. "prison" in quotation marks in the school story headline (laptop bundle + prerendered page, phone page).
2. Gabriel quote removed from the school library block on the phone page (the laptop page hides it in restore.py's CSS).
3. Home story, Virginia map: "And now the part that isn't hypothetical" moved from top right to top left, above the headline."""
import re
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
