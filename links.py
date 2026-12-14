#!/usr/bin/env python3
"""Post-step for the Stolen Power site: real destinations for links that were placeholders.
Idempotent. Run after brand.py, then copy pcp-home.html to index.html."""
import re,glob,os
SITE='/home/claude/site'
AP='https://advancementproject.org/'
X=' target="_blank" rel="noopener"'
SOCIAL=[('Instagram','https://www.instagram.com/advancementproject/'),('Facebook','https://www.facebook.com/AdvancementProject/'),('YouTube','https://www.youtube.com/@advprojectdc'),('LinkedIn','https://www.linkedin.com/company/advancement-project'),('Bluesky','https://bsky.app/profile/advancementproject.org')]
def footer(s):
    s=s.replace('<a href="#">For journalists</a>','<a href="%smedia-and-news/"%s>For journalists</a>'%(AP,X))
    s=s.replace('<a href="#">Contact</a>','<a href="%scontact/"%s>Contact</a>'%(AP,X))
    s=s.replace('<a href="#">Tell us your story</a>','<a href="find-your-campaign.html#share">Tell us your story</a>')
    if 'class="sp-ext-ap"' not in s:
        s=s.replace('<a href="about.html">About this project</a>','<a href="about.html">About this project</a><a class="sp-ext-ap" href="%s"%s>advancementproject.org</a><a href="%sdonate/"%s>Donate</a>'%(AP,X,AP,X))
    if 'class="sp-social"' not in s:
        soc='<span class="sp-social">'+''.join('<a href="%s"%s>%s</a>'%(u,X,n) for n,u in SOCIAL)+'</span>'
        s=s.replace('<span>Advancement Project &middot; People-Centered Power &middot; built with Zealous</span>',
          '<span><a href="%s"%s>Advancement Project</a> &middot; <a href="%speople-centered-power/"%s>People-Centered Power</a> &middot; built with <a href="https://zealo.us/"%s>Zealous</a></span>'%(AP,X,AP,X,X)+soc)
    if 'id="sp-links"' not in s:
        s=s.replace('</head>','<style id="sp-links">.fbase a{color:inherit;text-decoration:none}.fbase a:hover{text-decoration:underline;text-underline-offset:3px}.sp-social{display:flex;gap:16px;flex-wrap:wrap}.eyebrow a{color:inherit;text-decoration:none}.eyebrow a:hover{text-decoration:underline;text-underline-offset:4px}</style></head>',1)
    return s
def home(s):
    for k,slug in (('Your home','home'),("Your kid's school",'school'),('Your water','water')):
        s=re.sub(r'<a class="prob" href="how-it-happens\.html"([^>]*)>(\s*<img[^>]*>\s*<strong>%s</strong>)'%re.escape(k),r'<a class="prob" href="how-it-happens/%s/" data-story="%s"\1>\2'%(slug,slug),s)
    s=s.replace('<p class="eyebrow it">Advancement Project</p>','<p class="eyebrow it"><a href="%s"%s>Advancement Project</a></p>'%(AP,X))
    if 'id="sp-story-links"' not in s:
        k=s.rfind('</body>')
        s=s[:k]+'<script id="sp-story-links">/* on phones the story cards open the phone version of each story */if(matchMedia("(max-width:899px)").matches)document.querySelectorAll("a[data-story]").forEach(function(a){a.href="how-it-happens-mobile-"+a.dataset.story+".html"});</script>'+s[k:]
    return s
BILL_JS=r"""
/* official page for each bill (legislature site; LegiScan where the state has no stable bill address) */
function billUrl(d){var m=/^([A-Z]+)\s*(\d+)/.exec(d.bill);if(!m)return '';var p=m[1],n=m[2],y=d.filed.slice(0,4),ch=(p.charAt(0)==='S');
  switch(d.state){
    case 'FL':return 'https://www.flsenate.gov/Session/Bill/2026/'+n;
    case 'IA':return 'https://www.legis.iowa.gov/legislation/BillBook?ga=91&ba='+(ch?'SF':'HF')+n;
    case 'IL':return 'https://ilga.gov/ftp/legislation/104/BillStatus/HTML/10400'+p+n+'.html';
    case 'IN':return 'https://iga.in.gov/legislative/2026/bills/'+(ch?'senate':'house')+'/'+n+'/details';
    case 'KY':return 'https://apps.legislature.ky.gov/record/26rs/'+p.toLowerCase()+n+'.html';
    case 'MN':return 'https://www.revisor.mn.gov/bills/94/2026/0/'+(ch?'SF':'HF')+'/'+n;
    case 'MO':return ch?(n==='896'?'https://www.senate.mo.gov/BillTracking/Bills/Billinformation?year=2026&billid=249':'https://legiscan.com/MO/bill/SB'+n+'/'+y):'https://house.mo.gov/Bill.aspx?bill=HB'+n+'&year='+(y==='2026'?'2026':'2025')+'&code=R';
    case 'MS':return 'https://billstatus.ls.state.ms.us/2026/pdf/history/'+p+'/'+p+('0000'+n).slice(-4)+'.xml';
    case 'OH':return 'https://www.legislature.ohio.gov/legislation/136/'+p.toLowerCase()+n;
    case 'OK':return 'https://www.oklegislature.gov/BillInfo.aspx?Bill='+p.toLowerCase()+n+'&Session=2600';
    case 'SC':return 'https://legiscan.com/SC/bill/'+p+n+'/2025';
    case 'TX':return 'https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill='+p+n;
    case 'WV':return 'https://www.wvlegislature.gov/Bill_Status/Bills_history.cfm?input='+n+'&year=2026&sessiontype=RS&btype=bill';
    case 'U.S. Congress':return 'https://www.congress.gov/bill/119th-congress/'+(ch?'senate-bill':'house-bill')+'/'+n;
  }return '';}
function openEmbed(){var m=document.getElementById('embedModal'),u=location.href.split('#')[0].split('?')[0];m.querySelector('textarea').value='<iframe src="'+u+'" title="Preemption tracker, Advancement Project" width="100%" height="900" style="border:0" loading="lazy"></iframe>';m.hidden=false;document.body.style.overflow='hidden';m.querySelector('textarea').select();}
function closeEmbed(){document.getElementById('embedModal').hidden=true;document.body.style.overflow='';}
function copyEmbed(b){var t=document.getElementById('embedModal').querySelector('textarea');t.select();try{navigator.clipboard.writeText(t.value)}catch(e){document.execCommand('copy')}b.textContent='Copied';}
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!document.getElementById('embedModal').hidden)closeEmbed()});
"""
EMBED_HTML='<div class="modal" id="embedModal" hidden onclick="if(event.target===this)closeEmbed()"><div class="mbox" role="dialog" aria-modal="true" aria-labelledby="etitle"><button type="button" class="mclose" onclick="closeEmbed()" aria-label="Close">&times;</button><h2 id="etitle">Embed this tracker</h2><p>Paste this code into any web page. The tracker stays current as bills are added.</p><textarea readonly rows="5" style="width:100%;box-sizing:border-box;font:13px/1.5 ui-monospace,Menlo,monospace;padding:12px;border:1.5px solid #1C1C1C;background:#fff;resize:vertical"></textarea><p style="margin-top:14px"><button type="button" class="btn" onclick="copyEmbed(this)">Copy code</button></p></div></div>'
def tracker(s):
    old="""'<td class="bill"><a href="#" onclick="return false">'+d.bill+'</a></td>'+"""
    new="""'<td class="bill">'+(billUrl(d)?'<a href="'+billUrl(d)+'" target="_blank" rel="noopener" title="Open the official bill page">'+d.bill+'</a>':d.bill)+'</td>'+"""
    if old in s: s=s.replace(old,new)
    if 'function billUrl' not in s:
        k=s.find('function render(){'); assert k>0; s=s[:k]+BILL_JS.strip()+'\n'+s[k:]
    s=s.replace("""onclick="note('Embed code would be provided here.')">Embed this tracker""","""onclick="openEmbed()">Embed this tracker""")
    if 'id="embedModal"' not in s:
        k=s.find('<div class="modal" id="modal"'); assert k>0; s=s[:k]+EMBED_HTML+'\n'+s[k:]
    return s
for f in sorted(glob.glob(SITE+'/*.html')):
    b=os.path.basename(f); s=open(f,encoding='utf-8').read(); t=s
    if 'class="fbase"' in t: t=footer(t)
    if b in('pcp-home.html','index.html'): t=home(t)
    if b=='tracker.html': t=tracker(t)
    if t!=s: open(f,'w',encoding='utf-8').write(t); print('updated',b)
