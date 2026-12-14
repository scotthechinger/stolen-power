import os,re,shutil,sys
SRC='/home/claude/studio/hih'; DST='/home/claude/site/how-it-happens'; P='/how-it-happens'
if os.path.exists(DST): shutil.rmtree(DST)
shutil.copytree(SRC,DST)
n=0
for root,_,files in os.walk(DST):
    for f in files:
        p=os.path.join(root,f)
        if not f.endswith(('.html','.js','.css','.json')): continue
        s=open(p,encoding='utf-8').read(); o=s
        # static assets that live under the page's folder
        s=re.sub(r'''(?<=["'`(=\s])/(images|fonts|_i18n)/''',P+r'/\1/',s)
        if f.endswith('.html'):
            s=s.replace('baseURL:"/"','baseURL:"%s/"'%P)
            s=re.sub(r'''(?<=["'=(])/_nuxt/(?!",cdnURL)''',P+'/_nuxt/',s)
            s=re.sub(r'''(["'=])/((?:home/|school/|water/)?_payload\.json)''',r'\1'+P+r'/\2',s)
            s=re.sub(r'href="/(home|school|water)?"',lambda m:'href="%s/%s"'%(P,(m.group(1)+'/') if m.group(1) else ''),s)
            s=s.replace('href="/favicon.ico"','href="%s/favicon.ico"'%P)
        if s!=o: open(p,'w',encoding='utf-8').write(s); n+=1
print('rewrote',n,'files')

# ---- site wiring injected into each route (their compiled code is untouched)
WIRE = r'''
<style>
.sp-sheet{position:fixed;inset:0;z-index:99999;background:#1A1A1A;color:#FDF9F9;display:flex;flex-direction:column;padding:16px 20px 28px;visibility:hidden;opacity:0;transition:opacity .25s ease-out,visibility 0s linear .25s;overflow-y:auto;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}
.sp-sheet.open{visibility:visible;opacity:1;transition:opacity .25s ease-out}
.sp-sheet a{color:inherit}
.sp-sheet-top{display:flex;justify-content:space-between;align-items:center}
.sp-brand{display:flex;gap:28px;font-size:clamp(13px,1vw,17px);line-height:1.42;white-space:nowrap;text-decoration:none}
.sp-close{width:72px;height:34px;border:0;border-radius:20px;background:#FDF9F9;color:#1A1A1A;font:700 13px/1 "Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;cursor:pointer}
.sp-sheet nav{margin:auto 0;padding:clamp(24px,5vh,60px) clamp(0px,3vw,48px) 0;display:flex;flex-direction:column}
.sp-sheet nav a{display:flex;align-items:baseline;gap:clamp(14px,2vw,32px);text-decoration:none;font-family:"VTC Bayard","Anton","Impact",sans-serif;text-transform:uppercase;font-size:clamp(52px,11vh,136px);line-height:.92;padding:.06em 0;transform:translateY(24px);opacity:0}
.sp-sheet.open nav a{transform:none;opacity:1;transition:transform .6s cubic-bezier(.22,.61,.36,1) calc(var(--i)*50ms + 80ms),opacity .4s ease-out calc(var(--i)*50ms + 80ms),color .15s}
.sp-sheet nav a span{font-family:"PP Editorial New",Georgia,serif;font-style:italic;font-weight:200;font-size:.22em;text-transform:none;color:var(--c);min-width:2.2em}
.sp-sheet nav a:hover,.sp-sheet nav a[aria-current]{color:var(--c)}
.sp-places{display:flex;flex-wrap:wrap;gap:10px;padding:28px clamp(0px,3vw,48px) 0}
.sp-places a{display:inline-block;border:1.5px solid currentColor;border-radius:40px;padding:9px 18px 7px;text-decoration:none;font-family:"VTC Bayard","Anton","Impact",sans-serif;text-transform:uppercase;font-size:clamp(18px,1.55vw,26px);line-height:1;letter-spacing:.02em}
.sp-places a:hover{background:#FDF9F9;color:#1A1A1A}
@media (prefers-reduced-motion:reduce){.sp-sheet,.sp-sheet nav a{transition:none!important}}
</style>
<script>
/* Stolen Power site wiring for the How It Happens build: phone fallback, header links, site menu */
(function(){
  if(matchMedia('(max-width:899px)').matches&&!/[?&]desktop\b/.test(location.search)){var m=location.pathname.match(/\/(home|school|water)\/?$/);location.replace('/how-it-happens-mobile'+(m?'-'+m[1]:'')+'.html');return;}
  var d=document,sheet=d.createElement('div');sheet.className='sp-sheet';sheet.id='spSheet';sheet.setAttribute('role','dialog');sheet.setAttribute('aria-modal','true');sheet.setAttribute('aria-label','Site menu');
  sheet.innerHTML='<div class="sp-sheet-top"><a class="sp-brand" href="/pcp-home.html"><span>Advancement Project</span><span>People-centered power</span></a><button class="sp-close" type="button">Close</button></div>'
   +'<nav aria-label="Main"><a href="/how-it-happens.html" aria-current="page" style="--i:0;--c:#FFCFEB"><span>01</span>How It Happens</a><a href="/place-houston.html" style="--i:1;--c:#D396FF"><span>02</span>Places</a><a href="/history.html" style="--i:2;--c:#FFD05F"><span>03</span>Timeline</a><a href="/tracker.html" style="--i:3;--c:#85D590"><span>04</span>Tracker</a><a href="/voices.html" style="--i:4;--c:#ABD1FF"><span>05</span>Voices</a></nav>'
   +'<div class="sp-places"><a href="/place-houston.html">Houston</a><a href="/place-jackson.html">Jackson</a><a href="/place-virginia.html">Virginia</a><a href="/place-stlouis.html">St. Louis</a></div>';
  function mount(){d.body.appendChild(sheet);}
  if(d.body)mount();else d.addEventListener('DOMContentLoaded',mount);
  function set(o){sheet.classList.toggle('open',o);d.documentElement.style.overflow=o?'hidden':'';if(o)sheet.querySelector('.sp-close').focus();}
  var routes=[['.the-header__cta','/find-your-campaign.html'],['.journey-follow__cta','/history.html'],['a.the-header__name','/pcp-home.html']];
  d.addEventListener('click',function(e){var t=e.target;if(!t.closest)return;
    if(t.closest('.sp-close')){set(false);return;}
    if(t.closest('.the-header__menu')){e.preventDefault();e.stopImmediatePropagation();set(true);return;}
    for(var i=0;i<routes.length;i++){if(t.closest(routes[i][0])){e.preventDefault();e.stopImmediatePropagation();location.href=routes[i][1];return;}}
  },true);
  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&sheet.classList.contains('open'))set(false);},true);
})();
</script>
'''
for r in ['index.html','home/index.html','school/index.html','water/index.html']:
    p=os.path.join(DST,r); s=open(p,encoding='utf-8').read()
    assert '</body>' in s
    s=s.replace('</body>',WIRE+'</body>',1); open(p,'w',encoding='utf-8').write(s)
# entry file the rest of the site links to; phones and tablets get the plain-HTML build
open('/home/claude/site/how-it-happens.html','w').write('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>How It Happens | Stolen Power</title>
<script>location.replace(matchMedia('(max-width:899px)').matches?'how-it-happens-mobile.html':'how-it-happens/');</script>
<noscript><meta http-equiv="refresh" content="0;url=how-it-happens/"></noscript>
</head><body><p><a href="how-it-happens/">How It Happens</a></p></body></html>
''')
print('wired')


# ---- COPY FIXES (8 Dec): the approved wireframe and language document have the final say
BUILT = "After the Civil War, Black communities across the South did exactly what you just did. They organized. They built schools and hospitals. They elected local officials, passed local rules that made their lives better, cared for each other. In some places they governed outright."
TAKEN = "Within a decade, white paramilitary coalitions calling themselves \u201cRedeemers\u201d took back the state legislatures\u2014and used them to abolish local governments altogether. They rewrote state constitutions to eliminate Black-led governance."
PAIRS = [('eyebrow:`How it works`', 'eyebrow:`How it happens`', 1), ('So you do the THing you ARe\nsupposed to DO.', 'So you do the THing you’RE\nsupposed to DO.', 3), ('Not so fast. Somebody can undo it.', 'Not so fast. Somebody can still undo this.', 1), ('years of permission does.\nIt does Not only take your power.', 'years of asking permission does.\nIt doesN’t only take your power.', 1), ('First you cannot drink it. Then you\ncannot decide about it.', 'First you can’t drink it. Then you\ncan’t decide about it.', 1), ('Home rule is the government of a colony, dependent country, or region by its own citizens.', 'Home rule is the power of a city or county to make its own decisions about local matters without asking the state first.', 1), ('Virginia runs on something called Dillon’s Rule: a locality', 'Virginia runs on the opposite, something called Dillon’s Rule: a locality', 1), ('Explore the 150 years of stolen power', 'Explore the full 150 years of stolen power', 1)]
def fix_js(t):
    for a, b, n in PAIRS:
        assert t.count(a) == n, (a, t.count(a))
        t = t.replace(a, b)
    a = t.index('taken:{label:`What was taken`,text:`') + len('taken:{label:`What was taken`,text:`')
    assert t[a:a+len(BUILT)] == BUILT
    t = t[:a] + TAKEN + t[a+len(BUILT):]
    n1 = t.count('you could just wash it off.`,after:``,cite:`Rukia Lumumba, Jackson`'); n2 = t.count('highlight:`community.`,after:``,cite:`Gabriel, age 8`')
    assert n1 == 1 and n2 == 1, (n1, n2)
    t = t.replace('you could just wash it off.`,after:``,cite:`Rukia Lumumba, Jackson`', 'you could just wash it off.`,after:``,cite:`Gabriel, age 8`')
    t = t.replace('highlight:`community.`,after:``,cite:`Gabriel, age 8`', 'highlight:`community.`,after:``,cite:`Rukia Lumumba, Jackson`')
    return t
def fix_html(t, route):
    i = t.find('What was taken')
    if i > 0:
        j = t.find(BUILT, i); assert j > 0, route
        t = t[:j] + TAKEN + t[j+len(BUILT):]
    def swap(t, anchor, old, new):
        i = t.find(anchor)
        while i >= 0:
            j = t.find(old, i)
            if 0 <= j - i < 900: t = t[:j] + new + t[j+len(old):]
            i = t.find(anchor, i + len(anchor))
        return t
    for a, b, n in PAIRS:
        if '\n' not in a and not a.startswith('eyebrow:'): t = t.replace(a, b)
    t = t.replace('>How it works<', '>How it happens<')
    SSR_TITLE = ('<!--[--><!--[-->ing you <!--]--><!--]--><!--[--><span class="__upper">ar</span><!--]--><!--[--><!--[-->e<!--]--><!--]--><!--]-->', '<!--[--><!--[-->ing you’<!--]--><!--]--><!--[--><span class="__upper">re</span><!--]--><!--]-->')
    assert route == 'index.html' or t.count(SSR_TITLE[0]) == 1, route
    t = t.replace(*SSR_TITLE)
    t = t.replace('years of permission does.', 'years of asking permission does.').replace('<span class="__upper">n</span><!--]--><!--[--><!--[-->ot only take your power.', '<span class="__upper">n</span><!--]--><!--[--><!--[-->\u2019t only take your power.').replace('It does <!--]-->', 'It does<!--]-->')
    t = t.replace('First you cannot drink it. Then you', 'First you can\u2019t drink it. Then you').replace('cannot decide about it.', 'can\u2019t decide about it.')
    t = swap(t, 'you could just wash it off.', 'Rukia Lumumba, Jackson', 'Gabriel, age 8')
    t = swap(t, 'a law we agreed to as a', 'Gabriel, age 8', 'Rukia Lumumba, Jackson')
    return t
p = os.path.join(DST, '_nuxt/CkbSbuPQ.js'); _t = fix_js(open(p, encoding='utf-8').read()); open(p, 'w', encoding='utf-8').write(_t)
for r in ['index.html','home/index.html','school/index.html','water/index.html']:
    p = os.path.join(DST, r); _t = fix_html(open(p, encoding='utf-8').read(), r); open(p, 'w', encoding='utf-8').write(_t)
print('copy fixes applied')

# ---- library photo: the version showing the pupil's face (exported from Figma by Scott, 8 Dec)
shutil.copy('/home/claude/site_build_tools/library-polaroid-face.webp', os.path.join(DST, 'images/school/library-polaroid-face.webp'))
for r in ['_nuxt/CkbSbuPQ.js', 'school/index.html']:
    p = os.path.join(DST, r); _t = open(p, encoding='utf-8').read(); assert 'library-polaroid.avif' in _t, r
    open(p, 'w', encoding='utf-8').write(_t.replace('library-polaroid.avif', 'library-polaroid-face.webp'))
print('library photo swapped')
