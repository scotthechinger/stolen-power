#!/usr/bin/env python3
"""Post-step 4 (after brand.py, links.py, finish.py): copy from the language document that the studio builds left out.
Laptop How It Happens (Nuxt build) and Timeline. Phone How It Happens pages get theirs in build_hih_mobile.py. Idempotent."""
import re,glob,json,sys,html
sys.path.insert(0,'/home/claude'); import hih_restore_copy as R
SITE='/home/claude/site'
e=html.escape
def closing_html():
    c=R.CLOSING
    cards=''.join('<a class="sp-wc" href="/%s" style="--c:%s"><strong>%s:</strong><em>%s</em><span>%s</span><i>→</i></a>'%(h,col,e(k),e(t),e(x)) for k,t,x,h,col in c['cards'])
    places=''.join('<a href="/%s">%s</a>'%(h,e(n)) for n,h in c['places'])
    return ('<section id="sp-wherenow" hidden><p class="sp-plot">'+e(R.SAME_PLOT)+'</p><div class="sp-wn"><p class="sp-eb"><i>%s</i></p><h2>%s</h2><p class="sp-lede">%s</p>'
            '<div class="sp-wcs">%s</div><p class="sp-pl">%s</p><div class="sp-places">%s</div>'
            '<p class="sp-again"><a href="/how-it-happens/#problems">%s →</a></p></div></section>')%(
            e(c['eyebrow']),'That is how stolen power <b>HAPPENS.</b><br>What it <b>LOOKS</b> like.',e(c['body']),cards,e(c['places_label']),places,e(c['again']))
CSS='''<style id="sp-restore-css">
.sp-cue{display:block;margin:.55em 0 0;font-weight:700;color:inherit;text-decoration:underline;text-underline-offset:.18em;cursor:pointer;pointer-events:auto}
.sp-cue:hover{text-decoration-thickness:2px}
#school-losses .section-losses__layer.--card{display:none!important}
#sp-wherenow{position:relative;z-index:4;background:#1A1A1A;color:#FDF9F9;padding:clamp(72px,8vw,140px) clamp(20px,4.4vw,72px) clamp(64px,7vw,120px);text-align:center;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}
#sp-wherenow .sp-wn{max-width:1240px;margin:0 auto}
#sp-wherenow .sp-plot{margin:calc(-1*clamp(72px,8vw,140px)) calc(-1*clamp(20px,4.4vw,72px)) clamp(72px,8vw,140px);background:#FFD05F;color:#1A1A1A;font-family:"SP Bayard","Anton",Impact,sans-serif;font-size:clamp(34px,4.6vw,76px);line-height:.95;text-transform:uppercase;padding:.55em .6em .42em}
#sp-wherenow .sp-eb i{font-family:"PP Editorial New","Editorial",Georgia,serif;font-style:italic;font-weight:200;font-size:clamp(18px,1.6vw,26px);background:#FFD05F;color:#1A1A1A;padding:.26em .7em .22em}
#sp-wherenow h2{font-family:"SP Bayard","Anton",Impact,sans-serif;font-weight:400;font-size:clamp(54px,7.4vw,124px);line-height:.9;letter-spacing:-.01em;text-transform:lowercase;margin:.3em 0 .28em}
#sp-wherenow h2 b{font-weight:400;text-transform:uppercase}
#sp-wherenow .sp-lede{max-width:44em;margin:0 auto;font-size:clamp(16px,1.25vw,20px);line-height:1.45}
.sp-wcs{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:clamp(36px,4vw,64px);text-align:left}
.sp-wc{position:relative;display:flex;flex-direction:column;background:var(--c);color:#1A1A1A;text-decoration:none;padding:24px 22px 26px;min-height:300px;transition:transform .25s cubic-bezier(.3,1.4,.5,1)}
.sp-wc:hover{transform:translateY(-6px) rotate(-.6deg)}
.sp-wc strong{font-family:"SP Bayard","Anton",Impact,sans-serif;font-weight:400;font-size:clamp(34px,3.4vw,54px);line-height:.92;text-transform:uppercase;padding-right:28px}
.sp-wc em{font-family:"PP Editorial New","Editorial",Georgia,serif;font-weight:200;font-size:clamp(19px,1.6vw,25px);line-height:1.15;letter-spacing:-.02em;margin:8px 0 16px}
.sp-wc span{font-size:15px;line-height:1.42;margin-top:auto}
.sp-wc i{position:absolute;right:20px;top:20px;font-style:normal;font-size:22px}
#sp-wherenow .sp-pl{margin-top:clamp(40px,4.4vw,72px);font-family:"PP Editorial New","Editorial",Georgia,serif;font-style:italic;font-weight:200;font-size:clamp(18px,1.6vw,24px)}
.sp-places{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:16px}
.sp-places a,.sp-again a{border:1.5px solid currentColor;color:inherit;text-decoration:none;font-size:15px;padding:11px 22px;transition:background-color .2s,color .2s}
.sp-places a:hover,.sp-again a:hover{background:#FDF9F9;color:#1A1A1A}
.sp-again{margin-top:28px}.sp-again a{display:inline-block;border-color:#FFD05F;color:#FFD05F}
@media (max-width:1000px){.sp-wcs{grid-template-columns:1fr 1fr}}
/* restored lines inside the studio sections */
.sp-open{max-width:30em;margin:1.4em auto 0;text-align:center;font-size:clamp(15px,1.25vw,20px);line-height:1.45}
.sp-open b{display:block;margin-top:.5em;font-weight:600}
.sp-did{position:absolute;z-index:3;left:5.5%;top:44%;width:20.5%;margin:0;color:#FDF9F9;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-size:clamp(14px,1.18vw,19px);line-height:1.45;text-align:left}
.sp-did::before{content:"";display:block;width:2.4em;height:3px;background:#ABD1FF;margin-bottom:1em}
#water-question-1 .section-question__text{display:none!important}
</style>'''
JS=r"""<script id="sp-restore-js">/* copy and navigation from the language document that the studio build left out. Applied as soon as the page has hydrated, and re-applied if the studio code redraws a section. */
(function(){var d=document,R=__REPLIES__,T=__TXT__;
function story(){var m=/\/how-it-happens\/(home|school|water)\/?$/.exec(location.pathname);return m?m[1]:'';}
function setText(el,t){if(el&&el.textContent!==t)el.textContent=t;}
function quiz(){d.querySelectorAll('.section-question').forEach(function(s){var r=R[s.id];if(!r)return;
  if(s.id==='water-question-1')setText(s.querySelector('.question-card__prompt'),T.wq);
  var bs=[].slice.call(s.querySelectorAll('.question-option')),i=-1;bs.forEach(function(b,k){if(b.classList.contains('is-picked'))i=k;});if(i<0||!r[i])return;
  setText(s.querySelector('.question-answer__text'),r[i]);
  var an=s.querySelector('.question-answer__text'),cu=an&&an.parentNode.querySelector('.sp-cue'),want=(s.id==='school-question-2'&&i===0);
  if(an&&want&&!cu){cu=el('a','sp-cue','Read it below \u2193');cu.href='#';cu.addEventListener('click',function(e){e.preventDefault();var q=s.querySelector('.section-question__quote .quote-card')||s.querySelector('.section-question__quote');if(q)scrollTo({top:q.getBoundingClientRect().top+scrollY-innerHeight*.3,behavior:'smooth'});});an.parentNode.appendChild(cu);}else if(cu&&!want)cu.remove();
  var st=s.querySelector('.sr-only[role=status]');if(st)setText(st,'Your answer: '+bs[i].textContent.trim().slice(1)+'. '+r[i]);});}
function add(host,mark,make){if(!host||host.querySelector(mark))return null;var n=make();if(n)host.appendChild(n);return n;}
function el(tag,cls,txt){var n=d.createElement(tag);n.className=cls;if(txt!=null)n.textContent=txt;return n;}
function lines(){
  /* opening lines */
  var note=d.querySelector('.section-problems__note');if(note&&!note.parentNode.querySelector('.sp-open')){var p=el('p','sp-open',T.open[0]);p.appendChild(el('b','',T.open[1]));note.parentNode.insertBefore(p,note);}
  /* school: librarian, paints, bathrooms */
  var w=d.querySelector('#school-losses .section-losses__layer.--pills');
  if(w){var ps=w.querySelectorAll('.section-losses__layer.--pill:not(.sp-paints)');if(ps.length){setText(ps[0].querySelector('.pill-sticker__text'),T.lib);
    add(w,'.sp-paints',function(){var c=ps[ps.length-1].cloneNode(true);c.classList.add('sp-paints');c.querySelector('.pill-sticker__text').textContent=T.paints;var pp=c.querySelector('.pill-sticker');pp.classList.remove('--color-ink');pp.classList.add('--color-white');pp.style.setProperty('--x','716');pp.style.setProperty('--y','484');pp.style.setProperty('--turn','-5deg');pp.style.setProperty('background','#FF957C');pp.style.setProperty('color','#1A1A1A');return c;});
    var cp=w.querySelector('.sp-paints'),o=ps[ps.length-1],op=o.querySelector('.pill-sticker'),np=cp&&cp.querySelector('.pill-sticker');
    if(op&&np){var oc=getComputedStyle(op);cp.style.transform=getComputedStyle(o).transform;np.style.setProperty('visibility',oc.visibility,'important');np.style.opacity=oc.opacity;np.style.transform='translate(-50%, -50%) rotate(-5deg)';}}}
  var as=d.querySelector('#school-losses .section-losses__aside.--lower');if(as&&!as.querySelector('.sp-bath')){var b=el('p','body-ml sp-bath',T.bath);as.insertBefore(b,as.firstChild);}
  /* water: what HB 1020 did */
  add(d.getElementById('water-bill'),'.sp-did',function(){return el('p','sp-did',T.did);});
  /* home: the full first pill */
  d.querySelectorAll('#home-deeds .pill-sticker__text').forEach(function(t){if(t.textContent===T.deedShort)t.textContent=T.deed;if(t.textContent===T.deed){var li=t.closest('.section-deeds__pill');if(li&&!li.classList.contains('sp-deed-w'))li.classList.add('sp-deed-w');}});
  /* labels */
  var st=story();if(st){var q=d.querySelector('#'+st+'-question-1 .section-question__counter');if(q&&!q.querySelector('.sp-tag'))q.insertBefore(el('span','sp-tag',T.tags[st]),q.firstChild);}
  var im=d.getElementById('outro-impact');if(im&&!im.querySelector('.sp-widen')){var wd=el('p','sp-widen');wd.appendChild(el('span','sp-tag',T.widen[0]));wd.appendChild(el('i','',T.widen[1]));im.appendChild(wd);}
  var pv=im&&im.previousElementSibling;if(st&&pv&&pv.tagName==='SECTION'&&!pv.querySelector('.sp-next')){var nx=el('p','sp-next'),a1=el('a','',T.only[st]+' →'),a2=el('a','ghost','← '+T.diff);a1.href='#';a1.dataset.go='impact';a2.href='/how-it-happens/#sp-choice';nx.appendChild(a1);nx.appendChild(a2);if(getComputedStyle(pv).position==='static')pv.style.position='relative';pv.appendChild(nx);}
  var wn=d.getElementById('sp-wherenow');if(wn)wn.hidden=!st;}
/* section bar */
function top(n){return n.getBoundingClientRect().top+scrollY;}
function targets(){var st=story();return st?[null,null,d.querySelector('#'+st+'-question-1'),d.getElementById('outro-impact'),d.getElementById('outro-journey'),d.getElementById('sp-wherenow')]:[d.getElementById('problems'),d.querySelector('.section-problems__options'),null,null,null,null];}
function bar(){var b=d.getElementById('sp-secbar');if(!b)return;var st=story(),key='r:'+st;
  if(b.dataset.r!==key){b.dataset.r=key;var h='';T.bar.forEach(function(l,i){var n='<b>0'+(i+1)+'</b> '+l;
    if(st&&i<2)h+='<a href="/how-it-happens/#sp-'+(i?'choice':'problem')+'">'+n+'</a>';else if(!st&&i>1)h+='<span class="off" title="Pick a story first">'+n+'</span>';else h+='<a href="#" data-i="'+i+'">'+n+'</a>';});
    b.querySelector('.sb-links').innerHTML=h;b.querySelector('.sb-text').href='/how-it-happens-mobile'+(st?'-'+st:'')+'.html?mobile&text';}
  var tg=targets(),y=scrollY+innerHeight*.4,cur=-1;tg.forEach(function(n,i){if(n&&!n.hidden&&top(n)<=y)cur=i;});
  b.querySelectorAll('a[data-i]').forEach(function(a){a.classList.toggle('on',+a.dataset.i===cur);});b.classList.toggle('show',scrollY>innerHeight*.6);}
d.addEventListener('click',function(ev){var g=ev.target.closest&&ev.target.closest('.sp-next a[data-go]');if(g){ev.preventDefault();var im2=d.getElementById('outro-impact');if(im2)scrollTo({top:top(im2)+2,behavior:'smooth'});return;}
  var a=ev.target.closest&&ev.target.closest('#sp-secbar a[data-i]');if(a){ev.preventDefault();var n=targets()[+a.dataset.i];if(n)scrollTo({top:top(n)+(a.dataset.i==='1'?0:2),behavior:'smooth'});return;}
  if(ev.target.closest&&ev.target.closest('.question-option')){requestAnimationFrame(quiz);setTimeout(quiz,60);}},true);
addEventListener('scroll',bar,{passive:true});
function run(){quiz();lines();bar();}
var q=0,started=0;function later(){if(!q){q=1;requestAnimationFrame(function(){q=0;run();});}}
function start(){if(started)return;started=1;run();var root=d.getElementById('__nuxt');if(root&&window.MutationObserver)new MutationObserver(later).observe(root,{childList:true,subtree:true,attributes:true,attributeFilter:['class']});setInterval(run,700);
  var hm=/^#sp-(problem|choice)$/.exec(location.hash);if(hm)setTimeout(function(){var n=targets()[hm[1]==='choice'?1:0];if(n)scrollTo({top:top(n)});},350);}
/* Wait until the studio app has finished hydrating (touching its markup earlier breaks it), then start. */
function hydrated(){var n=d.getElementById('__nuxt'),a=n&&n.__vue_app__,x=a&&a.config&&a.config.globalProperties&&a.config.globalProperties.$nuxt;return !!(x&&x.isHydrating===false);}
var loaded=d.readyState==='complete',tries=0;addEventListener('load',function(){loaded=true;});
var poll=setInterval(function(){tries++;if(loaded&&hydrated()){clearInterval(poll);setTimeout(start,450);}else if(tries>24000){clearInterval(poll);}},50);
})();</script>"""
BAR_HTML=('<nav id="sp-secbar" aria-label="Sections of this story"><div class="sb-links"></div>'
          '<div class="sb-btns"><a class="sb-text" href="/how-it-happens-mobile.html?mobile&amp;text">%s</a><a href="/how-it-happens/">%s</a></div></nav>')%(e(R.BAR_BTN[0]),e(R.BAR_BTN[1]))
BAR_CSS="""<style id="sp-secbar-css">
#sp-secbar{position:fixed;left:0;right:0;bottom:0;z-index:25;display:flex;align-items:stretch;justify-content:space-between;background:#1A1A1A;color:#FDF9F9;font:14px/1 "Helvetica Neue",Helvetica,Arial,sans-serif;transform:translateY(100%);transition:transform .3s ease-out}
#sp-secbar.show{transform:none}
#sp-secbar .sb-links,#sp-secbar .sb-btns{display:flex}
#sp-secbar a,#sp-secbar span.off{display:flex;align-items:center;gap:8px;height:48px;padding:0 clamp(12px,1.5vw,24px);color:inherit;text-decoration:none;white-space:nowrap;opacity:.72;transition:opacity .2s,background-color .2s}
#sp-secbar a:hover{opacity:1}
#sp-secbar b{font-weight:400;opacity:.55;font-variant-numeric:tabular-nums}
#sp-secbar a.on{opacity:1;background:#FFD05F;color:#1A1A1A}
#sp-secbar span.off{opacity:.3;cursor:default}
#sp-secbar .sb-btns a{opacity:1;border-left:1px solid rgba(253,249,249,.25)}
#sp-secbar .sb-btns a:hover{background:#FDF9F9;color:#1A1A1A}
#sp-foot{padding-bottom:84px}
.sp-tag{font-family:"PP Editorial New","Editorial",Georgia,serif;font-style:italic;font-weight:200;font-size:clamp(15px,1.25vw,20px);line-height:1;letter-spacing:-.02em;background:#FDF9F9;color:#1A1A1A;padding:.34em .8em .28em;white-space:nowrap}
.section-question__counter{position:relative}
.section-question__counter .sp-tag{position:absolute;left:50%;bottom:calc(100% + .7em);transform:translateX(-50%)}
.sp-widen{position:absolute;z-index:3;left:0;right:0;top:clamp(84px,7vw,120px);margin:0;display:flex;flex-direction:column;align-items:center;gap:.7em;text-align:center}
.sp-widen .sp-tag{background:#1A1A1A;color:#FDF9F9}
.sp-widen i{font-family:"PP Editorial New","Editorial",Georgia,serif;font-weight:200;font-size:clamp(17px,1.5vw,24px);letter-spacing:-.02em}
.sp-next{position:absolute;z-index:6;left:0;right:0;bottom:clamp(20px,2.4vw,40px);margin:0;display:flex;gap:10px;justify-content:center;font:15px/1 "Helvetica Neue",Helvetica,Arial,sans-serif}
.sp-next a{background:#1A1A1A;color:#FDF9F9;text-decoration:none;padding:13px 20px;box-shadow:0 0 0 1px rgba(253,249,249,.6);transition:transform .2s}
.sp-next a.ghost{background:#FDF9F9;color:#1A1A1A;box-shadow:0 0 0 1.5px #1A1A1A}
.sp-next a:hover{transform:translateY(-2px)}
#school-voices{padding-bottom:84px!important;background:#FDF9F9}
#school-voices .sp-next{bottom:20px}
.section-deeds__pill.sp-deed-w{width:auto!important}.section-deeds__pill.sp-deed-w .pill-sticker{padding:0 1.5rem}
</style>"""
def nuxt(s):
    for pat in (r'<style id="sp-restore-css">.*?</style>',r'<style id="sp-secbar-css">.*?</style>',r'<section id="sp-wherenow".*?</section>',r'<nav id="sp-secbar".*?</nav>',r'<script id="sp-restore-js">.*?</script>'): s=re.sub(pat,'',s,flags=re.S)
    txt={'wq':R.WATER_Q1_PROMPT,'open':R.OPENING,'lib':R.LIBRARIAN,'paints':R.PAINTS,'bath':R.BATHROOMS,'did':R.HB1020,'plot':R.SAME_PLOT,
         'only':R.ONLY,'diff':R.DIFF,'deed':R.DEED,'deedShort':R.DEED_SHORT,'tags':R.TAGS,'widen':list(R.WIDEN),'bar':R.BAR}
    js=JS.replace('__REPLIES__',json.dumps(R.REPLIES,ensure_ascii=False)).replace('__TXT__',json.dumps(txt,ensure_ascii=False))
    s=s.replace('</head>',CSS+BAR_CSS+'</head>',1)
    k=s.find('<footer class="sp-foot"'); assert k>0
    s=s[:k]+closing_html()+s[k:]
    k=s.find('</footer>',k)+9; s=s[:k]+BAR_HTML+s[k:]
    k=s.rfind('</body>'); return s[:k]+js+s[k:]
for f in sorted(glob.glob(SITE+'/how-it-happens/**/index.html',recursive=True)):
    s=open(f,encoding='utf-8').read()
    if 'Stolen Power site wiring' not in s: continue
    t=nuxt(s)
    if t!=s: open(f,'w',encoding='utf-8').write(t); print('restored',f[len(SITE):])

# ---------------------------------------------------------------- Timeline
TL_ALEC_OLD="intro:'The American Legislative Exchange Council — ALEC — drafts “model policies” and sends them to multiple states. You can usually tell ALEC is behind a bill when numerous states introduce legislation on the same topic in almost identical language.'"
TL_ALEC_NEW="intro:'The American Legislative Exchange Council — ALEC — is a powerful lobbying group responsible for a significant number of preemption bills across the country. It drafts what it calls “model policies” and sends them to multiple states. You can usually tell ALEC is behind a bill when numerous states introduce legislation on the same topic in almost identical language. ALEC rose to power in the 1980s and 1990s, and became increasingly involved in blocking growth and reform in labor, housing, gun control and climate movements in the 21st century.'"
TL_LINKS=[('DILLON','this is Virginia’s story','place-virginia.html'),
 ('ALABAMA CONSTITUTION','a throughline to the legal regime in Virginia','place-virginia.html'),
 ('MASSIVE RESISTANCE','The continuing fight for home rule in Virginia','place-virginia.html'),
 ('MASSIVE RESISTANCE','The active state takeover of schools in Houston','place-houston.html'),
 ('JERSEY CITY','Explore how this is happening in Houston today','place-houston.html'),
 ('EMERGENCY MANAGERS','Explore the current state takeover of majority-Black Jackson, Mississippi’s water, courts and police','place-jackson.html'),
 ('TEXAS TAKES HOUSTON','Educational theft in Houston','place-houston.html'),
 ('TEXAS TAKES HOUSTON','State police takeover in Jackson, Mississippi','place-jackson.html')]
TL_INTRO=('<section class="sp-tl-intro" id="sp-tl-intro"><p class="sp-tl-eb"><i>150 years</i></p>'
 '<h1 class="bay">The methods have <b>CHANGED.</b><br>The purpose has <b>NOT.</b></h1>'
 '<p class="sp-tl-body">Every era on this timeline begins the same way: a community builds something. Then the decision gets ripped from their reach. Read it end to end. There is a direct line from slavery through to today’s growing efforts to steal decisionmaking power from Black and brown communities.</p></section>')
TL_CSS='''<style id="sp-tl-restore">
.sp-tl-intro{flex:0 0 auto;box-sizing:border-box;width:calc(820*var(--s));height:100%;background:#FFD05F;color:#1A1A1A;display:flex;flex-direction:column;justify-content:center;padding:calc(110*var(--s)) calc(72*var(--s)) calc(170*var(--s)) calc(64*var(--s))}
.sp-tl-intro .sp-tl-eb i{font-family:var(--serif);font-style:italic;font-weight:200;font-size:max(15px,calc(26*var(--s)));background:#1A1A1A;color:#FDF9F9;padding:.3em .8em .26em;border-radius:99px;display:inline-block;rotate:-3deg}
.sp-tl-intro h1{margin:calc(26*var(--s)) 0 calc(28*var(--s));font-family:"SP Bayard","Anton",Impact,sans-serif;font-weight:400;font-size:calc(118*var(--s));line-height:.9;letter-spacing:0;text-transform:lowercase}
.sp-tl-intro h1 b{font-weight:400;text-transform:uppercase}
.sp-tl-intro .sp-tl-body{margin:0;max-width:calc(560*var(--s));font-family:var(--serif);font-weight:200;font-size:max(14px,calc(24*var(--s)));line-height:1.3;letter-spacing:-.01em}
/* the ALEC chapter intro is longer than the others, so it gets a wider column */
#track>:nth-child(14) .intro{width:calc(620*var(--s));left:0;right:auto;font-size:max(13px,calc(18.5*var(--s)))}
#track>:nth-child(14) .head{top:calc(596*var(--s))}
@media (max-width:900px){#track>:nth-child(14) .intro{width:auto;font-size:inherit}#track>:nth-child(14) .head{top:auto}}
.dlinks{display:flex;flex-direction:column;gap:10px;margin-top:4px}
.dlinks[hidden]{display:none}
.dlinks a{display:block;color:inherit;text-decoration:none;border:1.5px solid currentColor;padding:12px 16px;font-size:15px;line-height:1.3;transition:background-color .2s,color .2s}
.dlinks a:hover{background:var(--dfg,#1A1A1A);color:var(--dbg,#FDF9F9)}
@media (max-width:900px){.sp-tl-intro{width:100%;height:auto;display:block;padding:104px 20px 56px}.sp-tl-intro h1{font-size:64px;margin:20px 0 22px}.sp-tl-intro .sp-tl-body{max-width:none;font-size:18px}.sp-tl-intro .sp-tl-eb i{font-size:18px}}
</style>'''
def timeline(s):
    for pat in (r'<style id="sp-tl-restore">.*?</style>',r'<template id="sp-tl-intro-tpl">.*?</template>',r'<script id="sp-tl-intro-js">.*?</script>'): s=re.sub(pat,'',s,flags=re.S)
    if TL_ALEC_OLD in s: s=s.replace(TL_ALEC_OLD,TL_ALEC_NEW)
    assert TL_ALEC_NEW in s
    s=s.replace('</head>',TL_CSS+'</head>',1)
    if 'id="dLinks"' not in s:
        a='<p class="dtext" id="dText"></p>'; assert a in s; s=s.replace(a,a+'\n    <div class="dlinks" id="dLinks" hidden></div>',1)
    if 'const SPL=' not in s:
        a="document.getElementById('dText').textContent=x[4];showPics(k);"; assert a in s
        s=s.replace(a,a+"{const L=SPL.filter(l=>x[2].toUpperCase().includes(l[0])),el=document.getElementById('dLinks');el.innerHTML=L.map(l=>`<a href=\"${l[2]}\">→ ${l[1]}</a>`).join('');el.hidden=!L.length;}",1)
        a="function fillD(k){"; assert a in s
        s=s.replace(a,"/* links from events to the place pages (language document) */\nconst SPL="+json.dumps([list(l) for l in TL_LINKS],ensure_ascii=False)+";\n"+a,1)
    # "Jump to" bar: hovering a colour names its era; clicking switches the label at once
    if 'spPeek' not in s:
        a1="[...segs.children].forEach((s,i)=>s.classList.toggle('on',i===era));setName(era,dir);}"
        assert a1 in s
        s=s.replace(a1,"[...segs.children].forEach((s,i)=>s.classList.toggle('on',i===era));if(spLock===era)spLock=-1;if(spPeek<0&&spLock<0&&curEra!==era)setName(era,dir);}",1)
        a1="const sh=scroller.scrollLeft>=24;if(sh!==nameShow)"
        assert a1 in s
        s=s.replace(a1,"const sh=scroller.scrollLeft>=24||spPeek>=0||spLock>=0;if(sh!==nameShow)",1)
        a2="scroller.addEventListener('scroll',update,{passive:true});requestAnimationFrame(update);"
        assert a2 in s
        s=s.replace(a2,"""let spPeek=-1,spLock=-1,spT=0;
[...segs.children].forEach((s,i)=>{const go=t=>{if(t>=0&&curEra!==t)setName(t,t>curEra?1:-1);};
  const show=()=>{spPeek=i;if(!nameShow){nameShow=true;ename.classList.add('show');}go(i);ename.classList.toggle('peek',i!==(spLock>=0?spLock:lastEra));};
  const back=()=>{spPeek=-1;ename.classList.remove('peek');go(spLock>=0?spLock:lastEra);const sh=scroller.scrollLeft>=24||spLock>=0;if(sh!==nameShow){nameShow=sh;ename.classList.toggle('show',sh);fitName();}};
  s.addEventListener('mouseenter',show);s.addEventListener('focus',show);s.addEventListener('mouseleave',back);s.addEventListener('blur',back);
  s.addEventListener('click',()=>{spLock=i;ename.classList.remove('peek');go(i);clearTimeout(spT);spT=setTimeout(()=>{spLock=-1;if(spPeek<0)go(lastEra);},3500);});});
"""+a2,1)
        s=s.replace('</head>','<style id="sp-tl-peek">.ename.peek .inner{opacity:.6}.ename .inner{transition:opacity .2s}</style></head>',1)
    js='<template id="sp-tl-intro-tpl">'+TL_INTRO+'</template><script id="sp-tl-intro-js">/* opening panel of the timeline (language document: page framing) */(function(){var d=document;function put(){var t=d.getElementById("track");if(!t||t.querySelector(".sp-tl-intro"))return;t.insertBefore(d.getElementById("sp-tl-intro-tpl").content.cloneNode(true),t.firstChild);}if(d.readyState==="complete")put();else addEventListener("load",put);})();</script>'
    k=s.rfind('</body>'); return s[:k]+js+s[k:]
f=SITE+'/history.html'; s=open(f,encoding='utf-8').read(); t=timeline(s)
if t!=s: open(f,'w',encoding='utf-8').write(t); print('restored /history.html')

# Timeline: the clause the studio build cut from the immigration sentence
f=SITE+'/history.html'; s=open(f,encoding='utf-8').read()
a="refusing 287(g) agreements. Other categories"
if a in s:
    open(f,'w',encoding='utf-8').write(s.replace(a,"refusing 287(g) agreements — the arrangements that pull local police and sheriffs into federal immigration enforcement. Other categories")); print('restored 287(g) clause')

# Timeline: image caption as the language document words it
f=SITE+'/history.html'; s=open(f,encoding='utf-8').read()
if R.TL_CAPTION[0] in s:
    open(f,'w',encoding='utf-8').write(s.replace(R.TL_CAPTION[0],R.TL_CAPTION[1])); print('restored image caption')
