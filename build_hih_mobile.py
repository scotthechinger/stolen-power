#!/usr/bin/env python3
"""Builds the phone and tablet How It Happens pages (plain HTML) from the
content saved out of Tubik's prototype, laid out to their Dec 7 phone frames."""
import json, re, html, os

C = json.load(open('/home/claude/hih_content.json'))
OUT = '/home/claude/site/'
IMG = 'how-it-happens'          # prototype images live under how-it-happens/images/
COL = {'pink': '#FFCFEB', 'yellow': '#FFD05F', 'lilac': '#D396FF', 'green': '#85D590', 'coral': '#FF957C',
       'blue': '#ABD1FF', 'sky': '#81BAFF', 'ink': '#1A1A1A', 'white': '#FFFFFF', 'paper': '#FDF9F9'}
FILES = {'intro': 'how-it-happens-mobile.html', 'home': 'how-it-happens-mobile-home.html',
         'school': 'how-it-happens-mobile-school.html', 'water': 'how-it-happens-mobile-water.html'}
DESK = {'intro': 'how-it-happens/', 'home': 'how-it-happens/home/', 'school': 'how-it-happens/school/',
        'water': 'how-it-happens/water/'}

e = lambda s: html.escape(s, quote=False)
import sys; sys.path.insert(0,'/home/claude'); import hih_restore_copy as R

def src(u):
    u = u['url'] if isinstance(u, dict) else u
    return IMG + u if u.startswith('/') else u
def col(n): return COL.get(n, n)
def fg(n): return '#FDF9F9' if n == 'ink' else '#1A1A1A'

def lines(t, cls='ln'):
    """Bayard draws capitals heavy and lowercase light, so the mixed case in the copy is the weight."""
    return ''.join('<span class="%s">%s</span>' % (cls, e(l)) for l in t.split('\n'))

def plates(t, color, cls=''):
    return '<span class="plates bay %s" style="--c:%s;--f:%s">%s</span>' % (cls, col(color), fg(color), ''.join(
        '<span class="pl"><i>%s</i></span>' % e(l) for l in t.split('\n')))

def notes(n, cls=''):
    if not n: return ''
    c = n.get('color', 'yellow')
    return '<span class="notes %s" style="--c:%s;--f:%s">%s</span>' % (cls, col(c), fg(c), ''.join(
        '<span class="pl%s"><i>%s</i></span>' % (' it' if l.get('italic') else '', e(l['text'])) for l in n['lines']))

def scribble(s, extra=''):
    if not s or 'frames' not in s: return ''
    b = s['box']
    d = IMG + s['frames'][0].rsplit('/', 1)[0]
    return ('<img class="scr" alt="" src="%s/00.png" data-dir="%s" data-n="%d" loading="lazy" '
            'style="left:%.3f%%;top:%.3f%%;width:%.3f%%;height:%.3f%%%s">') % (d, d, len(s['frames']), b['x'], b['y'], b['w'], b['h'], extra)

def cover(img, scr=None, pos='50% 50%'):
    """Photo that fills its section; the scribble rides on the photo's own box so it stays registered."""
    ar = img['width'] / img['height']
    return ('<div class="cover" data-p style="--ar:%.4f;--px:%s;--py:%s"><div class="cover-in">'
            '<img class="ph" src="%s" alt="%s" loading="lazy">%s</div></div>') % (
        ar, pos.split()[0], pos.split()[1], src(img), e(img.get('alt', '')), scribble(scr))

STAR = ('<svg class="star" viewBox="0 0 43.5 42.9" aria-hidden="true"><path fill="currentColor" stroke="#151515" stroke-width="1.2" '
        'd="M21.7478 0L24.6328 14.1569L35.9427 5.16652L29.0528 17.8658L43.4957 18.2486L30.0548 23.5481L40.8726 33.125L27.1698 28.545'
        'L29.3008 42.8349L21.7478 30.5184L14.1949 42.8349L16.3259 28.545L2.62311 33.125L13.4409 23.5481L0 18.2486L14.4428 17.8658'
        'L7.55295 5.16652L18.8629 14.1569L21.7478 0Z"/></svg>')

def quote_card(q, color='white', mark_color=None, rot=0, cls=''):
    hl = col(mark_color or q.get('mark') or 'lilac')
    body = e(q.get('before', ''))
    if q.get('highlight'): body += '<mark style="--c:%s">%s</mark>' % (hl, e(q['highlight']))
    body += e(q.get('after', ''))
    marks = q.get('marks', {})
    mi = marks.get('image', marks) if marks else None
    return ('<figure class="qcard rv %s" style="--bg:%s;--r:%sdeg">%s<blockquote>%s</blockquote><figcaption>%s</figcaption></figure>') % (
        cls, col(color), rot, ('<img class="qmarks" src="%s" alt="" loading="lazy">' % src(mi)) if mi else '', body, e(q['cite']))

def pill(p, rot):
    return '<span class="pill" style="--c:%s;--f:%s;--r:%sdeg">%s</span>' % (col(p['color']), fg(p['color']), rot, e(p['text']))

# ---------------------------------------------------------------- blocks
def b_hero(b):
    p = b['people']
    return '''<section class="hero" style="--bg:%s">
  <p class="eyebrow rv">%s</p>
  <h1 class="bay t-hero rv">%s</h1>
  <div class="hero-pic rv" data-p aria-hidden="true"><span class="ell"></span>
    <span class="cut man"><img class="ol" src="%s" alt=""><img src="%s" alt=""></span>
    <span class="cut woman"><img class="ol" src="%s" alt=""><img src="%s" alt=""></span></div>
  <p class="bay t-hero rv">%s</p>
  %s
</section>''' % (COL['yellow'], e(b['eyebrow']), lines(b['titleStart']), src(p['man']['outline']), src(p['man']['photo']),
                 src(p['woman']['outline']), src(p['woman']['photo']), lines(b['titleEnd']),
                 notes({'lines': b['notes'], 'color': 'lilac'}, 'center rv'))

def card(p, i):
    return '''<a class="pcard rv" href="%s" style="--r:%sdeg">
      <span class="pcard-t">%s</span><img src="%s" alt="" loading="lazy"><span class="pcard-x">%s</span><span class="pcard-go">Start</span></a>''' % (
        FILES[p['id']], [-1.6, 1.2, -1][i % 3], e(p['title'].replace('\n', ' ')), src(p['icon']), e(p['text']))

def b_problems(b):
    return ('''<section class="statement" id="problem" style="--bg:%s"><h2 class="bay t-64 rv">%s</h2>'''+''.join('<p class="body open rv">%s</p>' % e(t) for t in R.OPENING)+'''%s</section>
<section class="options" id="pick">
  <h2 class="bay t-64 rv">%s</h2><p class="body rv">%s</p>%s
  <div class="pcards">%s</div><span class="ground" aria-hidden="true"></span>
</section>''') % (COL['lilac'], lines(b['title']), notes({'lines': [{'text': b['note'], 'italic': True}], 'color': 'yellow'}, 'center rv'),
                 lines(b['question']), e(b['text']), notes({'lines': [{'text': b['pickLabel'], 'italic': True}], 'color': 'lilac'}, 'center rv'),
                 ''.join(card(p, i) for i, p in enumerate(b['problems'])))

def b_question(b):
    q = b['question']
    st = b.get('stickers', [])
    stk = ''.join('<img class="stk s%d rv" src="%s" alt="" loading="lazy">' % (i, src(s['image'])) for i, s in enumerate(st))
    rep = R.REPLIES.get(b['id'], [q['answer']] * len(q['options']))
    if b['id'] == 'water-question-1': q = dict(q, prompt=R.WATER_Q1_PROMPT); b = dict(b, text=[])
    opts = ''.join('<button type="button" class="opt" data-a="%s"><span class="k">%s</span><span>%s</span></button>' % (e(rep[i]), 'ABC'[i], e(o['label']))
                   for i, o in enumerate(q['options']))
    extra = ''
    if b.get('quote'):
        qq = b['quote']
        extra = quote_card(qq, 'white', 'lilac', 0, 'q-in') + '<img class="qfig rv" src="%s" alt="%s" loading="lazy">' % (
            src(qq['figure']['image']), e(qq['figure']['image'].get('alt', '')))
    tag = notes({'lines': [{'text': R.TAGS[b['id'].split('-')[0]], 'italic': True}], 'color': 'white'}, 'center rv tag') if b['step'] == 1 else ''
    return ('''<section class="question%s"%s style="--bg:%s">
  '''+tag.replace('%','%%')+'''<p class="count rv">%d/%d</p><h2 class="bay t-44 rv">%s</h2>%s
  <div class="quiz rv">%s
    <div class="quiz-card"><p class="prompt">%s</p><div class="opts" role="group" aria-label="%s">%s</div></div>
    <p class="answer" style="--c:%s" aria-live="polite">%s<span class="a-t">%s</span></p>
  </div>%s
</section>''') % (' has-quote' if b.get('quote') else '', ' id="path"' if b['step'] == 1 else '', col(b['color']), b['step'], b['total'], lines(b['title']),
                 ''.join('<p class="body rv">%s</p>' % e(t) for t in b.get('text', [])), stk, e(q['prompt']), e(q['prompt']), opts,
                 col(q['answerColor']), STAR, e(q['answer']), extra)

POS = {'home-council': '50% 50%', 'home-keep-going': '50% 40%', 'home-permission': '62% 50%', 'school-board': '70% 50%',
       'school-accountability': '55% 50%', 'water-council': '60% 50%', 'water-jackson': '92% 50%', 'water-money': '70% 50%'}
def b_photo(b):
    xs = b['title'].get('size') == 'display-xs'
    solo = not b.get('notes')
    return '''<section class="photo%s" data-id="%s">%s
  <div class="photo-cap"><h2 class="rv">%s</h2>%s</div>
</section>''' % (' solo' if solo else '', b['id'], cover(b['image'], b['image'].get('scribble'), POS.get(b['id'], '50% 50%')),
                 plates(b['title']['text'], b['title']['color'], 't-30' if xs else 't-40'), notes(b.get('notes'), 'rv'))

def b_deeds(b):
    pl = [dict(p) for p in b['pills']]
    for p in pl:
        if p['text'] == R.DEED_SHORT: p['text'] = R.DEED
    b = dict(b, pills=pl)
    rots = [-3, 2, 6, -3, -16]
    order = [2, 3, 4, 0, 1]
    pills = ''.join(pill(b['pills'][i], rots[k]) for k, i in enumerate(order))
    t = b['they']
    can = ''.join(pill(b['pills'][i], 0) for i in (0, 2, 3, 4))
    return '''<section class="deeds">
  <p class="lead rv">%s</p>
  <h2 class="rv"><span class="plates bay t-56 row" style="--c:%s;--f:#1A1A1A"><span class="pl"><i>WHAT</i></span><span class="pl"><i>YOU</i></span><span class="pl"><i>DID</i></span></span></h2>
  <div class="pills drop">%s</div>
</section>
<section class="deeds they" style="--bg:%s">
  <p class="lead rv">%s</p>
  <h2 class="rv"><span class="plates bay t-56 row" style="--c:%s;--f:#1A1A1A"><span class="pl"><i>WHAT</i></span><span class="pl stamp"><i>%s</i></span><span class="pl"><i>DID</i></span></span></h2>
  <p class="body-l rv">%s</p>
  <div class="can" data-p aria-hidden="true"><img class="can-b" src="%s" alt="" loading="lazy"><div class="can-p">%s</div><img class="can-f" src="%s" alt="" loading="lazy"></div>
  <p class="body-l rv">%s</p>
  %s
</section>''' % (e(b['lead']), COL['coral'], pills, COL['blue'], e(b['lead']), COL['coral'], e(t['stamp']['text']), e(t['paragraphs'][0]['text']), src(t['canBack']), can,
                 src(t['canFront']), e(t['paragraphs'][1]['text']).replace('\n', '<br>'), notes(t['notes'], 'center rv'))

def b_home_rule(b):
    m = b['map']
    return '''<section class="photo" data-id="home-map">%s
  <div class="photo-cap">%s<h2 class="rv">%s</h2></div>
</section>
<section class="block" style="--bg:%s"><h2 class="bay t-40 left rv">%s</h2></section>
<section class="rule" style="--bg:%s;--fg:#FDF9F9">
  <div class="rule-sign rv"><span class="disc"></span><img src="%s" alt="%s" loading="lazy"></div>
  <p class="note rv">%s</p>
  %s
  <div class="rule-dillon rv"><img src="%s" alt="%s" loading="lazy"><p class="note">%s</p></div>
</section>''' % (cover(m['image'], m.get('scribble'), '78% 42%'), notes(m['notes'], 'rv'), plates(m['title']['text'], m['title']['color'], 't-40'),
                 COL['green'], ''.join('<span class="para">%s</span>' % lines(s) for s in b['statement']), COL['ink'],
                 src(b['sign']), e(b['sign']['alt']), e(b['note']), ''.join('<p class="serif-l rv">%s</p>' % e(s['text']) for s in b['states']),
                 src(b['dillon']), e(b['dillon']['alt']), e(b['dillonNote']))

def b_statement(b):
    q = b.get('quote')
    return '''<section class="statement big" style="--bg:%s"><h2 class="bay t-76 rv">%s</h2>%s%s</section>''' % (
        col(b['color']), lines(b['title']), notes(b.get('notes'), 'center rv'), quote_card(q, 'white', 'yellow', -1.5) if q else '')

def b_result(b):
    return '''<section class="result">
  <h2 class="bay t-76 rv">%s</h2>
  <img class="fig" data-p src="%s" alt="%s" loading="lazy">
  <div class="cols"><p class="rv" style="--c:%s">%s</p><p class="rv" style="--c:%s">%s</p></div>
</section>''' % (lines(b['title']), src(b['figure']), e(b['figure']['alt']), COL['coral'], e(b['residents']), COL['sky'], e(b['officials']))

def b_takeover(b):
    return '''<section class="block center"><p class="lead rv">%s</p><h2 class="bay t-44 rv">%s</h2>
  <div class="board rv"><img src="%s" alt="%s" loading="lazy"><img class="over" src="%s" alt="" loading="lazy"></div></section>
<section class="block" style="--bg:%s"><h2 class="bay t-36 left rv">%s</h2><p class="body left rv">%s</p></section>
<section class="photo cap-top" data-id="school-students">%s<div class="photo-cap">%s</div></section>''' % (
        e(b['lead']), lines(b['title']), src(b['board']['image']), e(b['board']['image']['alt']), src(b['board']['marks']['image']),
        COL['coral'], e(b['statement']), e(b['text']), cover(b['photo']['image'], b['photo'].get('scribble'), '50% 50%'), notes(b['notes'], 'rv'))

def b_losses(b):
    a = b['asides']
    pl = [dict(p) for p in b['pills']]; pl[0]['text'] = R.LIBRARIAN
    pl.insert(1, {'text': R.PAINTS, 'color': 'coral'})
    b = dict(b, pills=pl)
    return '''<section class="losses" style="--bg:%s">
  <h2 class="bay t-76 rv">%s</h2><div class="pills drop">%s</div>
  %s
  <div class="print rv" data-p><img src="%s" alt="%s" loading="lazy"></div>
  %s
  %s
  %s
</section>''' % (COL['yellow'], lines(b['title']), ''.join(pill(p, r) for p, r in zip(b['pills'], [4, -5, 6, -4])),
                 ''.join('<p class="body rv">%s</p>' % e(t) for t in a[0]), src(b['print']['image']), e(b['print']['image']['alt']),
                 quote_card(b['quote'], 'white', 'lilac', 1), '<p class="body rv">%s</p>' % e(R.BATHROOMS) + ''.join('<p class="body rv">%s</p>' % e(t) for t in a[1]), notes(b['notes'], 'center rv'))

def b_prison(b):
    cards = ''.join(quote_card(q, q['color'], q['mark'], r) for q, r in zip(b['quotes'], [1, 2, -7]))
    return '''<section class="photo prison" data-id="school-prison"><div class="cover" style="--ar:1.675;--px:50%%;--py:50%%"><div class="cover-in">
    <img class="ph" src="%s" alt="%s" loading="lazy"></div></div><img class="bars" src="%s" alt="" loading="lazy">
  <div class="photo-cap mid">%s<h2 class="rv">%s</h2></div></section>
<section class="prison-q" style="--bg:%s;--fg:#FDF9F9"><div class="disc-ph rv"><img src="%s" alt="" loading="lazy"><img class="bars" src="%s" alt="" loading="lazy"></div>%s</section>''' % (
        src(b['photo']), e(b['photo']['alt']), src(b['bars']),
        notes({'lines': [b['note']], 'color': 'green'}, 'center rv'), plates(b['title'], 'green', 't-44 center'),
        COL['ink'], src(b['photo']), src(b['bars']), cards)

def b_voices(b):
    vs = ''.join('''<section class="voice" style="--bg:%s;--fg:%s"><img class="vm rv" src="%s" alt="" loading="lazy">
  <blockquote class="rv">%s</blockquote><p class="cite rv">%s</p></section>''' % (col(v['color']), fg(v['color']), src(v['marks']), e(v['text']), e(v['cite']))
                 for v in b['voices'])
    return '<section class="block center"><h2 class="bay t-44 rv">%s</h2></section>%s' % (lines(b['title']), vs)

def b_majority(b):
    dots = ''.join('<i class="%s" style="--i:%d"></i>' % ('on' if i < b['filled'] else '', i) for i in range(b['total']))
    return '''<section class="majority" style="--bg:%s;--fg:#FDF9F9"><div class="dots rv" role="img" aria-label="%d of %d dots filled">%s</div>%s</section>
<section class="block center" style="--bg:%s"><h2 class="bay t-84 rv">%s</h2><p class="body rv">%s</p></section>''' % (
        COL['ink'], b['filled'], b['total'], dots, notes(b['notes'], 'center rv'), COL['pink'], lines(b['title']), e(b['text']))

def b_crisis(b):
    im = b['image']
    return '''<section class="photo crisis" data-id="water-failed">%s
  <div class="photo-cap topc">%s<h2 class="bay t-84 white rv">%s</h2></div></section>
<section class="block center" style="--bg:%s;--fg:#FDF9F9"><h2 class="bay t-56 rv">%s</h2>%s%s</section>''' % (
        cover(im['photo'], im.get('scribble'), '40% 45%'), notes(b['eyebrow'], 'center rv'), lines(b['title']),
        COL['ink'], lines(b['then']), notes(b['notes'], 'center rv'), quote_card(b['quote'], 'white', 'yellow', -1.5))

def b_bill(b):
    t = b['text']
    return ('''<section class="bill" style="--bg:%s;--fg:#FDF9F9">%s<h2 class="bay t-40 rv">%s</h2>
  <div class="collage rv"><img src="%s" alt="%s" loading="lazy"><img class="stampi" src="%s" alt="" loading="lazy"></div>
  <p class="body did rv">'''+e(R.HB1020)+'''</p>
  <p class="serif-l rv">%s<em>%s</em>%s</p><p class="bay t-40 rv">%s</p></section>''') % (
        COL['ink'], notes(b['eyebrow'], 'center rv'), lines(b['title']), src(b['collage']['image']), e(b['collage']['image']['alt']),
        src(b['stamp']['image']), e(t['before']), e(t['italic']), e(t['after']), lines(b['closing']))

def b_assembly(b):
    return '''<section class="block center"><h2 class="bay t-44 rv">%s</h2></section>
<section class="block" style="--bg:%s"><p class="body left rv">%s</p><h2 class="bay t-36 left rv">%s</h2></section>
<section class="capitol"><img src="%s" alt="%s" loading="lazy"><img class="over rv" src="%s" alt="" loading="lazy"></section>''' % (
        lines(b['title']), COL['lilac'], e(b['text']), e(b['statement'].replace('\n', ' ')), src(b['photo']), e(b['photo']['alt']), src(b['marks']))

def b_impact(b):
    pre = notes({'lines': [{'text': R.WIDEN[0], 'italic': True}], 'color': 'ink'}, 'center rv tag') + '<p class="eyebrow center rv">%s</p>' % e(R.WIDEN[1])
    return ('''<section class="impact" id="widen">'''+pre.replace('%','%%')+'''<div class="impact-t"><h2 class="bay t-impact rv">%s</h2><div class="pills over drop">%s</div></div>
  <p class="body rv">%s</p></section>
<section class="impact-y" style="--bg:%s"><h2 class="bay t-40 rv">%s</h2><img class="engr" src="%s" alt="%s" loading="lazy"></section>''') % (
        lines(b['title']), ''.join(pill(p, r) for p, r in zip(b['pills'], [-6, 14, -3])), e(b['note']), COL['yellow'], lines(b['text']),
        src(b['image']), e(b['image']['alt']))

def closing():
    c = R.CLOSING
    cards = ''.join('<a class="wcard rv" href="%s" style="--c:%s"><strong>%s:</strong> <span class="w-h">%s</span><span class="w-x">%s</span><i>→</i></a>' % (h, colr, e(k), e(t), e(x)) for k, t, x, h, colr in c['cards'])
    places = ''.join('<a href="%s">%s</a>' % (h, e(n)) for n, h in c['places'])
    return ('<section class="wherenow" id="wherenow" style="--bg:#1A1A1A;--fg:#FDF9F9">%s<h2 class="bay t-56 rv">%s</h2><p class="body rv">%s</p><div class="wcards">%s</div>'
            '<p class="w-pl rv">%s</p><div class="w-places rv">%s</div></section>') % (
        notes({'lines': [{'text': c['eyebrow'], 'italic': True}], 'color': 'yellow'}, 'center rv'), e(c['title']), e(c['body']), cards, e(c['places_label']), places)

def b_journey(b):
    bu, ta = b['built'], b['taken']
    return ('''<section class="block center" id="history"><p class="count rv">%s</p><h2 class="bay t-40 rv">%s</h2></section>
<section class="journey built" style="--bg:#9BE3A4">%s<p class="body left rv">%s</p><img class="rv" src="%s" alt="" loading="lazy"></section>
<section class="journey taken">%s<p class="body left rv">%s</p><div class="jt"><img class="rv" src="%s" alt="%s" loading="lazy">%s</div>
  <p class="bay t-40 plot rv">'''+e(R.SAME_PLOT)+'''</p>
  <a class="cta rv" href="history.html">%s</a></section>'''+closing().replace('%','%%')) % (
        e(b['year']), lines(b['title']), notes({'lines': [{'text': bu['label'], 'italic': True}], 'color': 'pink'}, 'rv'), e(bu['text']), src(bu['image']),
        notes({'lines': [{'text': ta['label'], 'italic': True}], 'color': 'green'}, 'rv'), e(ta['text']), src(ta['image']), e(ta['image']['alt']),
        notes({'lines': ta['notes'], 'color': 'pink'}, 'rv'), e(bu['cta']['label']))

BLOCKS = {'hero-home': b_hero, 'section-question': b_question, 'section-photo': b_photo, 'section-deeds': b_deeds,
          'section-home-rule': b_home_rule, 'section-statement': b_statement, 'section-result': b_result, 'section-takeover': b_takeover,
          'section-losses': b_losses, 'section-prison': b_prison, 'section-voices': b_voices, 'section-majority': b_majority,
          'section-crisis': b_crisis, 'section-bill': b_bill, 'section-assembly': b_assembly, 'section-impact': b_impact,
          'section-journey': b_journey}

# ---------------------------------------------------------------- page shell
CSS = open('/home/claude/hih_mobile.css').read()
CSS = re.sub(r'(?<![\w.#-])(-?\d+(?:\.\d+)?)u(?![\w-])', r'calc(var(--u)*\1)', CSS)
JS = open('/home/claude/hih_mobile.js').read()

def secbar(key):
    story = key != 'intro'
    tg = ['how-it-happens-mobile.html#problem', 'how-it-happens-mobile.html#pick', '#path', '#widen', '#history', '#wherenow'] if story else ['#problem', '#pick', None, None, None, None]
    items = ''.join(('<a href="%s" data-t="%s"><b>%02d</b> %s</a>' % (h, h.split('#')[1] if h.startswith('#') else '', i + 1, e(l))) if h else
                    ('<span class="off" title="Pick a story first"><b>%02d</b> %s</span>' % (i + 1, e(l))) for i, (h, l) in enumerate(zip(tg, R.BAR)))
    return ('<nav class="secbar" id="secbar" aria-label="Sections of this story"><div class="sb-links">%s</div>'
            '<div class="sb-btns"><a class="sb-text" href="%s?mobile&amp;text" data-full="%s">%s</a><a href="how-it-happens-mobile.html">%s</a></div></nav>') % (
        items, FILES[key], FILES[key], e(R.BAR_BTN[0]), e(R.BAR_BTN[1]))

def page(key, title, desc, body):
    if key != 'intro':  # a main heading for screen readers; the visible opener is a styled plate
        body = '<h1 class="sr">%s</h1>\n' % title.split(' | ')[0] + body
    return '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%s</title>
<meta name="description" content="%s">
<script>/* wide screens get the animated desktop build */if(matchMedia('(min-width:900px)').matches&&!/[?&]mobile\\b/.test(location.search))location.replace('%s');</script>
<script>/* text-only reading mode */if(/[?&]text\\b/.test(location.search))document.documentElement.classList.add('textonly');</script>
<link rel="preload" href="fonts/BAYARD-Regular.woff2" as="font" type="font/woff2" crossorigin>
<style>
%s
</style>
</head>
<body>
<header class="top"><button class="menu" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="sheet"><i></i><i></i></button>
  <a class="cta-top" href="find-your-campaign.html">Find your campaign</a></header>
<main>
%s
</main>
%s
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-label="Site menu">
  <div class="sheet-top"><a class="brand" href="pcp-home.html">Advancement Project</a><button class="close" id="sheetClose">Close</button></div>
  <nav aria-label="Main">
    <a href="how-it-happens.html" aria-current="page" style="--i:0;--c:#FFCFEB"><span>01</span>How It Happens</a>
    <a href="place-houston.html" style="--i:1;--c:#D396FF"><span>02</span>Places</a>
    <a href="history.html" style="--i:2;--c:#FFD05F"><span>03</span>Timeline</a>
    <a href="tracker.html" style="--i:3;--c:#85D590"><span>04</span>Tracker</a>
    <a href="voices.html" style="--i:4;--c:#ABD1FF"><span>05</span>Voices</a>
  </nav>
  <div class="places"><a href="place-houston.html">Houston</a><a href="place-jackson.html">Jackson</a><a href="place-virginia.html">Virginia</a></div>
</div>
<script>
%s
</script>
</body>
</html>
''' % (e(title), html.escape(desc), DESK[key], CSS, body, secbar(key), JS)

def build():
    intro = C['intro']
    prob = intro['layout'][1]
    out = {}
    out['intro'] = page('intro', 'How It Happens | Stolen Power', C['intro']['meta']['description'],
                        b_hero(intro['layout'][0]) + b_problems(prob))
    for r in ('home', 'school', 'water'):
        body = ''.join(BLOCKS[b['blockType']](b) for b in C[r]['layout'])
        body += '<section class="nextrow"><a class="cta rv" href="#widen">%s →</a><a class="cta ghost rv" href="how-it-happens-mobile.html#pick">← %s</a></section>' % (e(R.ONLY[r]), e(R.DIFF))
        body += ''.join(BLOCKS[b['blockType']](b) for b in intro['outro'])
        others = [x for x in ('home', 'school', 'water') if x != r]
        body += '''<section class="options again"><h2 class="bay t-44 rv">%s</h2>%s<div class="pcards">%s</div></section>''' % (
            e(R.CLOSING['again']),
            notes({'lines': [{'text': prob['pickLabel'], 'italic': True}], 'color': 'lilac'}, 'center rv'),
            ''.join(card(p, i) for i, p in enumerate(p for p in prob['problems'] if p['id'] in others)))
        out[r] = page(r, C[r]['meta']['title'].replace('Advancement Project', 'Stolen Power').replace(' — ', ' | '), C[r]['meta']['description'], body)
    for k, v in out.items():
        open(OUT + FILES[k], 'w', encoding='utf-8').write(v)
        print(FILES[k], len(v))

build()
