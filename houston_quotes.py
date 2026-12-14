"""Houston page quotes: ten different people, no one twice (Scott, Dec 12 2026).
Wording as on the Voices page / earlier Houston page. Used by fixes.py (full site) and launch_houston.py."""
import re
# quotes: ten different people, no one twice (Scott, Dec 12). Wording as on the Voices page / current Houston page.
QUOTES={
 '01':[('yates-student','Yates student (name withheld)','Student, Jack Yates High School',"It's a really cultural school. It's a lot of positivity over there and it's a lot of people who just make the school feel like it's just like family in there because it's a lot of bloodlines in that school running down.")],
 '02':[('deanna-johnson','Deanna Johnson','Parent',"Parents were not given any type of say, so there are board meetings, but it's just like talking to a brick wall.")],
 '03':[('fred-woods','Fred Woods','Parent',"We do not have a librarian and parents help to run the library. It's a volunteer basis so that kids can still have access to books."),
       ('michaela-castillo','Michaela Castillo','Student',"When they're instructing the class, I feel like they do have a limit of three minutes to teach one slide and then move on. And if you don't get the information within those three minutes, then they move on to the next slide and you miss out on the learning."),
       ('kourtney-revels','Kourtney Revels','Parent / organizer',"After the state takeover, school for my child became like prison. And those are her words."),
       ('drapon-allen','Drapon Allen','Student',"Being a student HISD feels like being a prisoner.")],
 '04':[('minhdan-tran','MinhDan Tran','Teacher',"We did have an election this past November where we elected four school board positions, but the people we elected have no voting power, so they're kind of there."),
       ('melissa-yarborough','Melissa Yarborough','Parent and former teacher',"There is no accountability to parents. There's no accountability to the students in the room. There's no accountability to the community, to Houston. It's only to this one man. It's a very strange situation.")],
 '05':[('toshiba-dixon','Toshiba Dixon','Parent',"The single biggest change I would make to improve my experience at HISD right now is to end the takeover and give the power back to the community."),
       ('nalleli-hidalgo','Nalleli Hidalgo','Community ally',"I know that there's a lot of stories that may never be shared, but I hope that at some point they are so that everybody really knows what unfolded during these last three to two years here in this specific space around education.")]}
import html as _h
def fig(q):
    return ('<figure class="pquote" data-r="drop"><span class="marks" aria-hidden="true">&ldquo;</span><div class="ph"><img src="img/por-%s.webp" alt="%s" loading="lazy" width="360" height="360"></div>'
            '<blockquote>&ldquo;%s&rdquo;</blockquote><figcaption>— %s · %s</figcaption></figure>')%(q[0],_h.escape(q[1]),_h.escape(q[3],quote=False),_h.escape(q[1]),_h.escape(q[2]))
def requote(m):
    sec=m.group(0); n=re.search(r'<span class="tn">(\d\d)</span>',sec).group(1)
    figs=list(re.finditer(r'\s*<figure class="pquote".*?</figure>',sec,re.S))
    new='\n    '+'\n    '.join(fig(q) for q in QUOTES[n])
    # keep the first figure's position, drop the rest
    out=sec[:figs[0].start()]+new+sec[figs[0].end():]
    for f in figs[1:]: out=out.replace(f.group(0),'',1)
    return out

def apply(s):
    s=re.sub(r'<section class="psec">.*?</section>',requote,s,flags=re.S)
    names=re.findall(r'<figcaption>— (.*?) ·',s); assert len(names)==10 and len(set(names))==10,names
    return s
