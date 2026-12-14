(function(){
  var d=document;d.documentElement.classList.add('js');
  /* reveal on scroll */
  var els=[].slice.call(d.querySelectorAll('.rv,.drop,.dots'));
  d.querySelectorAll('.drop').forEach(function(g){[].forEach.call(g.children,function(c,i){c.style.setProperty('--k',i);});});
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:.12});
    els.forEach(function(el){io.observe(el);});
  }else els.forEach(function(el){el.classList.add('in');});
  /* line order for the staggered headline reveal */
  d.querySelectorAll('.rv').forEach(function(r){var k=0;r.querySelectorAll('.ln,.pl').forEach(function(l){l.style.setProperty('--i',k++);});});
  d.querySelectorAll('.pl').forEach(function(l){var i=l.querySelector('i');if(i)i.style.setProperty('--i',l.style.getPropertyValue('--i')||0);});
  /* movement tied to scrolling: each [data-p] piece gets --p, 0 as it enters at the bottom of the screen, 1 as it leaves the top */
  if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches&&!d.documentElement.classList.contains('textonly')){
    var live=[],raf=0,po=new IntersectionObserver(function(es){es.forEach(function(x){var k=live.indexOf(x.target);if(x.isIntersecting){if(k<0)live.push(x.target);}else if(k>=0)live.splice(k,1);});tickP();},{rootMargin:'12% 0px 12% 0px'});
    function tickP(){raf=0;var vh=innerHeight;live.forEach(function(el){var r=el.getBoundingClientRect(),p=(vh-r.top)/(vh+r.height);el.style.setProperty('--p',Math.max(0,Math.min(1,p)).toFixed(3));});}
    d.querySelectorAll('[data-p]').forEach(function(el){el.style.setProperty('--p','0');po.observe(el);});
    addEventListener('scroll',function(){if(!raf)raf=requestAnimationFrame(tickP);},{passive:true});addEventListener('resize',tickP);
  }
  /* scribbles: the studio's 15-frame drawings, played once when the photo comes into view */
  var still=matchMedia('(prefers-reduced-motion:reduce)').matches;
  function play(img){var n=+img.dataset.n,dir=img.dataset.dir,i=0,frames=[];
    for(var k=0;k<n;k++){var f=new Image();f.src=dir+'/'+String(k).padStart(2,'0')+'.png';frames.push(f);}
    if(still){img.src=frames[n-1].src;img.classList.add('on');return;}
    img.classList.add('on');
    var t=setInterval(function(){i++;if(i>=n){clearInterval(t);return;}if(frames[i].complete)img.src=frames[i].src;else i--;},75);}
  if('IntersectionObserver' in window){
    var so=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){so.unobserve(x.target);play(x.target);}});},{threshold:.35});
    d.querySelectorAll('.scr').forEach(function(s){so.observe(s);});
  }else d.querySelectorAll('.scr').forEach(function(s){s.src=s.dataset.dir+'/'+String(+s.dataset.n-1).padStart(2,'0')+'.png';s.classList.add('on');});
  /* questions: any choice can be tried; choosing shows the answer */
  d.querySelectorAll('.quiz').forEach(function(q){q.addEventListener('click',function(e){var b=e.target.closest('.opt');if(!b)return;
    q.querySelectorAll('.opt').forEach(function(o){o.classList.toggle('on',o===b);o.setAttribute('aria-pressed',o===b);});var t=q.querySelector('.a-t');if(t&&b.dataset.a)t.textContent=b.dataset.a;q.classList.add('picked');});});
  /* section bar: marks where you are; Text-only switches to a plain reading version */
  var bar=d.getElementById('secbar');
  if(bar){var txt=d.documentElement.classList.contains('textonly'),tb=bar.querySelector('.sb-text');
    if(txt){tb.textContent='Full version';tb.href=tb.dataset.full+(matchMedia('(min-width:900px)').matches?'':'');
      d.querySelectorAll('a[href^="how-it-happens-mobile"]').forEach(function(a){if(a===tb)return;var h=a.getAttribute('href').split('#');a.setAttribute('href',h[0].split('?')[0]+'?mobile&text'+(h[1]?'#'+h[1]:''));});}
    var ls=[].slice.call(bar.querySelectorAll('a[data-t]')).filter(function(a){return a.dataset.t&&d.getElementById(a.dataset.t);});
    function mark(){var y=scrollY+innerHeight*.4,cur=null;ls.forEach(function(a){if(d.getElementById(a.dataset.t).getBoundingClientRect().top+scrollY<=y)cur=a;});
      ls.forEach(function(a){a.classList.toggle('on',a===cur);});bar.classList.toggle('show',scrollY>innerHeight*.5||txt);
      if(cur&&bar._c!==cur){bar._c=cur;var w=bar.querySelector('.sb-links');w.scrollTo({left:cur.offsetLeft-12,behavior:'smooth'});}}
    addEventListener('scroll',mark,{passive:true});mark();}
  /* menu */
  var sheet=d.getElementById('sheet'),mb=d.getElementById('menuBtn'),cb=d.getElementById('sheetClose');
  function set(o){sheet.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);d.body.style.overflow=o?'hidden':'';(o?cb:mb).focus();}
  mb.addEventListener('click',function(){set(true);});cb.addEventListener('click',function(){set(false);});
  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&sheet.classList.contains('open'))set(false);});
})();
