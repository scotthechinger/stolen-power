#!/usr/bin/env python3
"""Post-step 3 for the Stolen Power site (run after brand.py and links.py, then copy pcp-home.html to index.html).
Footer clean-up, footer on Timeline and How It Happens, accessibility page, small copy fixes. Idempotent."""
import re,glob,os
SITE='/home/claude/site'
AP='https://advancementproject.org/'; X=' target="_blank" rel="noopener"'
def footer(s):
    s=re.sub(r'<a href="#">From The Roots &mdash; the zine</a>','<a href="%sresource/from-the-roots-preemption-zine/"%s>From The Roots &mdash; the zine</a>'%(AP,X),s)
    for cut in ('<a href="#">Sample testimony</a>','<a href="#">Campaign updates</a>','<a href="#">Espa&ntilde;ol &mdash; the full site</a>','<span>Prototype &middot; September 2026</span>'): s=s.replace(cut,'')
    s=s.replace('<a href="#">Partner with us</a>','<a href="%scontact/"%s>Partner with us</a>'%(AP,X))
    s=s.replace('<a href="#">Accessibility</a>','<a href="accessibility.html">Accessibility</a>')
    return s
def foot_block(root):
    h=open(SITE+'/pcp-home.html',encoding='utf-8').read()
    g=re.search(r'<div class="fgrid">.*?</div>\s*<div class="fbase">.*?</div>',h,re.S).group(0)
    g=re.sub(r'href="(?!https?:|#|/)([^"]+)"',lambda m:'href="%s%s"'%(root,m.group(1)),g)
    return '<footer class="sp-foot" id="sp-foot">'+g+'</footer>'
FOOT_CSS=('<style id="sp-foot-css">.sp-foot{position:relative;z-index:5;box-sizing:border-box;background:#1A1A1A;color:#FDF9F9;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:15px;line-height:1.3;padding:clamp(40px,5vw,72px) clamp(20px,4.4vw,72px) 32px;text-align:left}'
 '.sp-foot .fgrid{max-width:1568px;margin:0 auto 36px;display:grid;grid-template-columns:repeat(5,1fr);gap:28px}'
 '.sp-foot h3{margin:0 0 14px;opacity:.6;font:700 12px/1.2 "Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase}'
 '.sp-foot a{display:block;color:inherit;text-decoration:none;padding:5px 0}.sp-foot a:hover{text-decoration:underline;text-underline-offset:3px}'
 '.sp-foot .fbase{max-width:1568px;margin:0 auto;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:13px;opacity:.7;padding-top:18px;border-top:1px solid rgba(253,249,249,.3)}'
 '.sp-foot .fbase a{display:inline;padding:0}.sp-foot .sp-social{display:flex;gap:16px;flex-wrap:wrap}'
 '@media (max-width:1000px){.sp-foot .fgrid{grid-template-columns:repeat(3,1fr)}}@media (max-width:600px){.sp-foot .fgrid{grid-template-columns:1fr 1fr}}'
 '.track>.sp-foot{flex:0 0 auto;width:min(760px,100vw);height:100%;display:flex;flex-direction:column;justify-content:center;padding:96px 56px 110px}.track>.sp-foot .fgrid{grid-template-columns:repeat(3,1fr);margin:0 0 32px}'
 '@media (max-width:900px){.track>.sp-foot{width:100%;height:auto;display:block;padding:44px 20px 120px}.track>.sp-foot .fgrid{grid-template-columns:1fr 1fr}}</style>')
def add_foot(s,root,where):
    s=re.sub(r'<style id="sp-foot-css">.*?</style>','',s,flags=re.S); s=re.sub(r'<footer class="sp-foot" id="sp-foot">.*?</footer>','',s,flags=re.S); s=re.sub(r'<script id="sp-foot-js">.*?</script>','',s,flags=re.S)
    s=s.replace('</head>',FOOT_CSS+'</head>',1); fb=foot_block(root)
    if where=='track':
        k=s.rfind('</body>')
        js='<template id="sp-foot-tpl">'+fb+'</template><script id="sp-foot-js">/* footer as the last panel of the timeline */(function(){var d=document;function put(){var t=d.getElementById("track");if(!t||t.querySelector(".sp-foot"))return;t.appendChild(d.getElementById("sp-foot-tpl").content.cloneNode(true));}addEventListener("load",function(){put();var t=d.getElementById("track");if(t)new MutationObserver(put).observe(t,{childList:true});});})();</script>'
        s=re.sub(r'<template id="sp-foot-tpl">.*?</template>','',s,flags=re.S); k=s.rfind('</body>'); return s[:k]+js+s[k:]
    k=s.find(where); assert k>0,where
    return s[:k]+fb+s[k:]
def access_page():
    s=open(SITE+'/about.html',encoding='utf-8').read()
    i=s.find('<main'); j=s.find('</main>')+7
    sec=lambda n,c,h,body:'<section class="asec"><div class="side"><span class="tn" style="--c:var(--%s)">%s</span><h2 class="bay d-m" data-r="rise"><b>%s</b></h2></div><div class="body">%s</div></section>'%(c,n,h,body)
    main=('<main><section class="phead" style="--bg:var(--blue)"><div class="wrap"><div class="kicker"><span class="sticker" data-r="slap" style="--ac:var(--yellow)">Accessibility</span></div>'
     '<h1 class="bay d-xl" data-r="rise" style="max-width:10em">This site should work for <b>EVERYONE.</b></h1></div></section><div>'
     +sec('01','purple','Our commitment','<p>Advancement Project wants every person to be able to read, watch and use this site. That includes people who use screen readers, keyboard navigation, captions, voice control or larger text.</p><p>We are working toward the Web Content Accessibility Guidelines (WCAG) 2.1 at Level AA, the standard most public websites are measured against.</p>')
     +sec('02','blue','How the site is built','<p>We built these pages so that links and buttons can be reached with a keyboard, images that carry meaning have text descriptions, text can be enlarged in your browser, and every page has a layout for phones.</p><p>If your device is set to reduce motion, most animation on this site is turned down or off.</p>')
     +sec('03','yellow','What may not work yet','<p>The Timeline and How It Happens are animated stories that move as you scroll. Parts of them may be harder to use with a screen reader or without a mouse or touch screen.</p><p>Videos will carry captions when they are published. The site is in English for now. A Spanish version is planned.</p>')
     +sec('04','green','Tell us what is not working','<p>If something on this site does not work for you, tell us. We will fix it, or send you the same information in a format you can use.</p><p><a class="btn" href="%scontact/"%s>Contact Advancement Project <i>→</i></a></p><p style="opacity:.7;font-size:.9em">This statement was last reviewed in December 2026.</p>'%(AP,X))
     +'</div></main>')
    t=s[:i]+main+s[j:]
    t=re.sub(r'<title>.*?</title>','<title>Accessibility · Stolen Power</title>',t,count=1,flags=re.S)
    t=re.sub(r'(<meta name="description" content=")[^"]*','\\1How Advancement Project is making the Stolen Power site usable for everyone, and how to tell us what is not working.',t,count=1)
    open(SITE+'/accessibility.html','w',encoding='utf-8').write(t)
access_page()
for f in sorted(glob.glob(SITE+'/*.html')):
    b=os.path.basename(f); s=open(f,encoding='utf-8').read(); t=footer(s)
    if b in('pcp-home.html','index.html'):
        t=t.replace('<a class="btn" href="how-it-happens.html">Watch video <i>→</i></a>\n        <a class="btn ghost" href="#toc">Learn more <i>→</i></a>','<a class="btn" href="#toc">Learn more <i>→</i></a>')
    if b.startswith('place-'): t=t.replace('<b>Where to now</b>','<b>Where to now?</b>')
    if b=='tracker.html': t=t.replace('{bill:"SB 2203",state:"IA"','{bill:"SF 2203",state:"IA"').replace('{bill:"SB 3549",state:"MN"','{bill:"SF 3549",state:"MN"')
    if t!=s: open(f,'w',encoding='utf-8').write(t); print('updated',b)
for f in sorted(glob.glob(SITE+'/*.html')):
    b=os.path.basename(f); s=open(f,encoding='utf-8').read(); t=s
    if b=='history.html': t=add_foot(s,'','track')
    elif b.startswith('how-it-happens-mobile'): t=add_foot(s,'','<div class="sheet" id="sheet"')
    if t!=s: open(f,'w',encoding='utf-8').write(t); print('footer',b)
for f in sorted(glob.glob(SITE+'/how-it-happens/**/index.html',recursive=True)):
    s=open(f,encoding='utf-8').read()
    if 'Stolen Power site wiring' not in s: continue
    t=add_foot(s,'/','<script id="sp-close-pos">')
    if t!=s: open(f,'w',encoding='utf-8').write(t); print('footer',f[len(SITE):])

# --- forms (Google Forms created 11 Dec 2026, owned by Scott's account) ---
STORY_FORM='https://docs.google.com/forms/d/e/1FAIpQLSeTatxbMU7zNTn9s9Vv8ckEHncsjvArm9pnIEyMhyxcQJ0jrg/viewform'
BILL_FORM='https://docs.google.com/forms/d/e/1FAIpQLSfJ42EDEGoBuJuKJ3vL1Yz1fWMMP6C5XNYK0RTkcPoxEM1EkA/viewform'
f=SITE+'/find-your-campaign.html'; s=open(f,encoding='utf-8').read()
t=s.replace('<a class="btn on-ink" href="#">Share your story <i>→</i></a>','<a class="btn on-ink" href="%s"%s>Share your story <i>→</i></a>'%(STORY_FORM,X))
if t!=s: open(f,'w',encoding='utf-8').write(t); print('story form wired')
f=SITE+'/tracker.html'; s=open(f,encoding='utf-8').read()
t=s.replace('''<button type="button" class="btn ghost" onclick="note('Submission form would open here.')">Tell us about a bill we’re missing</button>''','<a class="btn ghost" href="%s"%s>Tell us about a bill we’re missing</a>'%(BILL_FORM,X))
if t!=s: open(f,'w',encoding='utf-8').write(t); print('bill form wired')
