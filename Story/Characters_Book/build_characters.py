# -*- coding: utf-8 -*-
"""Builds the characters book: characters.json + img/<id>.jpg -> characters.html -> Second_Breath_Characters_AR.pdf
Run:  python build_characters.py     (needs Pillow, and Edge or Chrome on the PC)
First it takes over every new picture of Tools/Story/photo_characters.py: Saved/CharacterPhotos/<id>.png -> img/<id>.jpg (only when newer).
Whoever has no picture yet gets a grey stand-in that says so. The words are only in characters.json; no page is written by hand.
Besides <id>.jpg it uses, when they are there: <id>_figure.jpg (second page of the main people), laura_before.jpg.
BOOK_IMG=<folder> takes the pictures from another folder, BOOK_PDF=<file> writes another pdf (tests)."""
import html, json, os, re, subprocess, tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
IMG = os.environ.get('BOOK_IMG') or os.path.join(HERE, 'img')
PDF = os.environ.get('BOOK_PDF') or os.path.join(HERE, 'Second_Breath_Characters_AR.pdf')
PHOTOS = os.path.join(ROOT, 'Saved', 'CharacterPhotos')
FONTS = [os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\Windows\Fonts'), r'C:\Windows\Fonts']
B = json.load(open(os.path.join(HERE, 'characters.json'), encoding='utf8'))
P = {p['id']: p for p in B['people']}
G = {g['id']: g for g in B['groups']}
SHE = set('mia lily mother hailey nora peggy sally zoe vera grace nell laura sarah megan'.split())
e = html.escape
missing, pages = [], []

# ---- new pictures from the engine
if not os.environ.get('BOOK_IMG'):
    os.makedirs(IMG, exist_ok=True)
    for f in sorted(os.listdir(PHOTOS)) if os.path.isdir(PHOTOS) else []:
        src, out = os.path.join(PHOTOS, f), os.path.join(IMG, f[:-4] + '.jpg')
        if f.endswith('.png') and f[0] != '_' and (not os.path.exists(out) or os.path.getmtime(src) > os.path.getmtime(out)):
            im = Image.open(src).convert('RGB')
            im.thumbnail((1080, 1350), Image.LANCZOS)
            im.save(out, quality=84, optimize=True)


def has(i):
    return os.path.exists(os.path.join(IMG, i + '.jpg'))


def face(i, cls='', cap=None):
    """His picture (cut to the box, the eyes stay high), or the grey stand-in."""
    if has(i):
        im = '<img src="file:///%s">' % e(os.path.join(IMG, i + '.jpg').replace('\\', '/'))
    else:
        if i not in missing:
            missing.append(i)
        im = '<svg viewBox="0 0 400 500" preserveAspectRatio="xMidYMid slice"><rect width="400" height="500" fill="#2b2c30"/><circle cx="200" cy="190" r="78" fill="#45464b"/><path d="M40 500C44 368 116 306 200 306s156 62 160 194z" fill="#45464b"/></svg>'
        if cls != 'dot':
            cap = 'الصورة لم تُلتقط بعد'
    return '<div class="pic %s">%s%s</div>' % (cls, im, '<i class="cap">%s</i>' % e(cap) if cap else '')


def page(cls, body, head=''):
    k = len(pages) + 1
    pages.append('<section class="pg %s">%s%s%s</section>' % (cls, '<header><span>%s</span><span>النَّفَس الثاني</span></header>' % e(head) if head else '', body, '<footer>%d</footer>' % k if cls != 'cover' else ''))


# ---- a person's words
def row(p, *keys):
    she, out = p['id'] in SHE, ''
    names = dict(before='قبل الرماد', now='الآن', wants='تريد' if she else 'يريد', fears='تخاف' if she else 'يخاف', secret='السر', role='الدور في القصة', fate='النهاية', chapters='أين تظهر' if she else 'أين يظهر')
    if p['group'] == 'greys':
        names.update(before='من كان', role='ماذا يعني')
    for k in keys:
        t = p.get(k)
        if k == 'ties':
            if p['ties']:
                out += '<p class="ties%s"><b>مع من</b> %s</p>' % (' many' if len(p['ties']) > 5 else '', ''.join('<span><u>%s</u> %s</span>' % (e(t['name'] + ':'), e(t['text'])) for t in p['ties']))
            continue
        if not t:
            continue
        if k == 'fate':
            t = re.sub(r'^غير مذكور\.', 'لم تُكتب بعد.', t)
        if k == 'chapters' and t[0].isdigit():
            t = {1: 'الفصل ', 2: 'الفصلان '}.get(len(re.findall(r'\d+', t)), 'الفصول ') + t
        out += '<p class="%s"><b>%s</b> %s</p>' % (k, names[k], e(t))
    return out


def quote(p):
    l = p.get('line')
    if not l:
        return ''
    # (the lines carry their stage words in brackets: they are not spoken)
    t = re.sub(r'\s*\([^)]*\)\s*', ' ', l['text']).strip()
    who = '' if l['speaker'] in p['name_ar'] or p['id'] in ('abe', 'laura') else '<small>%s</small>' % e(l['speaker'] + ' عن ' + p['name_ar'].split(' (')[0] if p['id'] in ('lewis', 'scout', 'megan', 'ash_giant') else '')
    return '<div class="say"><q>%s</q>%s</div>' % (e(t), who)


def top(p):
    a = p.get('age')
    a = '' if not a or a == 'غير مذكور' else '%s سنة، ' % a if int(re.sub(r'\D', '', a)) > 10 else '%s سنوات، ' % a
    return '<h2>%s <em dir="ltr">%s</em></h2><p class="tag">%s</p><p class="job">%s</p>' % (e(p['name_ar']), e(p['name_en']), e(p['tag']), e(a + p['job']))


# ---- front
MAIN = ['eric', 'mia', 'lily', 'hawke', 'silas', 'laura']
page('cover', '<div class="strip">%s</div><div class="veil"></div><div class="t"><h1>النَّفَس الثاني</h1><h2 dir="ltr">Second Breath</h2><h3>كتاب الشخصيات</h3><p>من هم، وماذا يخفون، وماذا يفعلون في القصة</p></div><div class="warn">فيه القصة كلها، بأسرارها ونهاياتها.</div>' % ''.join(face(i, 'dot') for i in reversed(MAIN)))
page('words', '<h2 class="big">تسع كلمات قبل أن تبدأ</h2><div class="g">%s</div>' % ''.join('<div><h4>%s</h4><p>%s</p></div>' % (e(a), e(b)) for a, b in B['words']))

# ---- who belongs to whom: places in the page, and the ties as lines
AT = dict(eric=(950, 470, 88), mia=(560, 470, 88), ray=(950, 215, 60), lewis=(755, 215, 60), walter=(560, 215, 60), hailey=(270, 215, 60), sean=(190, 440, 60), laura=(230, 725, 60), silas=(560, 755, 60), hawke=(950, 755, 60),
          mother=(1210, 215, 60), daniel=(1440, 270, 60), lily=(1290, 480, 60), grace=(1500, 560, 60), owen=(1200, 755, 60), blake=(1450, 780, 60))
TIES = [('eric', 'mia', 'يحبها، ويخفي عنها سر البوابة', 1), ('eric', 'mother', 'أمه', .5), ('eric', 'daniel', 'أخوه', .62), ('eric', 'lily', 'أخته', .5), ('eric', 'ray', 'قائده', .5), ('eric', 'lewis', 'زميله', .5),
        ('eric', 'owen', 'تلميذه', .5), ('eric', 'hawke', 'آواه ثم صار عدوّه', .62), ('hawke', 'silas', 'أطاعه، ويريد قتله', .5), ('silas', 'laura', 'كان مديرها', .5), ('laura', 'mia', 'خبّأت المفتاح في خيطها', .42),
        ('mia', 'sean', 'مات بين يديها', .5), ('mia', 'walter', 'مثل ابنته', .5), ('walter', 'hailey', 'آواها', .5), ('lily', 'grace', 'سجّانتها', .5), ('lily', 'blake', 'ضربته وهربت', .5), ('hawke', 'owen', 'حارسه', .5)]
lines = labels = ''
for a, b, t, at in TIES:
    (x, y, _), (u, v, _) = AT[a], AT[b]
    hot = {a, b} == {'eric', 'mia'}
    at = .5 if at == 1 else at
    lines += '<line x1="%d" y1="%d" x2="%d" y2="%d" class="%s"/>' % (x, y, u, v, 'hot' if hot else '')
    labels += '<span class="lb%s" style="left:%dpx;top:%dpx">%s</span>' % (' hot' if hot else '', x + (u - x) * at, y + (v - y) * at, e(t))
page('map', '<h2 class="big">من مع من</h2><svg class="ln" viewBox="0 0 1600 900">%s</svg>%s%s' % (lines, ''.join(
    '<div class="nd" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">%s<b>%s</b></div>' % (x - r, y - r, 2 * r, 2 * r, face(i, 'dot'), e(P[i]['name_ar'].split(' (')[0])) for i, (x, y, r) in AT.items()), labels))
for a, b in ((0, 8), (8, 14)):
    page('grp', '<h2 class="big">المجموعات%s</h2><div class="g n%d">%s</div>' % (' (تتمة)' if a else '', b - a, ''.join('<div><h4>%s</h4><p>%s</p><p class="who">%s</p></div>' % (
        e(g['title']), e(g['intro']), e('، '.join(re.sub(r'\s*[(«].*', '', p['name_ar']) for p in B['people'] if p['group'] == g['id']))) for g in B['groups'][a:b])))

# ---- everybody
small = []


def two(ps):
    page('duo' + (' one' if len(ps) == 1 else ''), '<main>%s</main>' % ''.join('<article class="fit"><div class="hd">%s<div>%s%s</div></div>%s</article>' % (
        face(p['id'], 'mid', p.get('pic_note')), top(p), quote(p), row(p, 'before', 'now', 'wants', 'fears', 'secret', 'role', 'ties', 'fate', 'chapters')) for p in ps),
        ' · '.join(dict.fromkeys(G[p['group']]['title'] for p in ps)))


def long(p):
    return len(''.join([p.get(k) or '' for k in ('before', 'now', 'wants', 'fears', 'secret', 'role', 'fate', 'chapters')] + [t['name'] + t['text'] for t in p['ties']])) > 840


for g in B['groups']:
    if g['id'] == 'greys' and small:
        two(small)
        small = []
    here = [p for p in B['people'] if p['group'] == g['id']]
    for p in here:
        if p['tier'] == 'main' or p['tier'] == 'big' and long(p):          # (two pages: with everything on one the words are too small for a phone)
            page('solo', '%s<div class="t fit">%s%s%s</div>' % (face(p['id'], 'tall', p.get('pic_note')), top(p), quote(p), row(p, 'before', 'now', 'wants', 'fears')), g['title'])
            more = next((q for q in ('laura_before', p['id'] + '_figure') if q.startswith(p['id']) and has(q)), None)
            page('solo next' + ('' if more else ' bare'), '%s<div class="t fit"><h3>%s</h3>%s</div>' % (
                face(more, 'tall', 'قبل الرماد' if more == 'laura_before' else None) if more else '', e(p['name_ar'].split(' (')[0]), row(p, 'secret', 'role', 'ties', 'fate', 'chapters')), g['title'])
        elif p['tier'] == 'big':
            page('solo', '%s<div class="t fit">%s%s%s</div>' % (face(p['id'], 'tall', p.get('pic_note')), top(p), quote(p), row(p, 'before', 'now', 'wants', 'fears', 'secret', 'role', 'ties', 'fate', 'chapters')), g['title'])
    if g['id'] == 'greys':
        page('greys', '<h2 class="big">ثلاثة أنواع أخرى</h2><main>%s</main>' % ''.join('<article class="fit"><div class="pair">%s</div>%s%s</article>' % (
            face(p['id'], 'mid', p.get('pic_note')), top(p), row(p, 'before', 'now', 'role', 'chapters')) for p in here if p['tier'] == 'small'))
        continue
    for p in here:
        if p['tier'] == 'small':
            small.append(p)
            if len(small) == 2:
                two(small)
                small = []
page('rest', '<h2 class="big">أسماء أخرى تسمعها</h2><div class="g">%s</div>' % ''.join('<div><h4>%s</h4>%s</div>' % (e(t), ''.join('<p><b>%s</b>%s</p>' % (e(a), e(b)) for a, b in r)) for t, r in B['others']) +
     '<div class="open"><h4>نهايات لم تُكتب بعد</h4><p>%s</p></div>' % e('، '.join(re.sub(r'\s*[(«].*', '', p['name_ar']) for p in B['people'] if re.search('غير مذكور|لم يُكتب', p.get('fate') or '')) + '.'))


def font(fam, f, wt):
    for d in FONTS:
        q = os.path.join(d, f)
        if os.path.exists(q):
            return "@font-face{font-family:'%s';font-weight:%d;src:url('file:///%s')}" % (fam, wt, q.replace('\\', '/'))
    print('font not found:', f)
    return ''


CSS = ''.join([font('BookText', 'NotoSansArabic-Regular.ttf', 400), font('BookText', 'NotoSansArabic-SemiBold.ttf', 600), font('BookHead', 'Beiruti-Medium.ttf', 500), font('BookHead', 'Beiruti-ExtraBold.ttf', 800)]) + '''
@page{size:1600px 900px;margin:0}
:root{--g:#1d1e21;--deep:#131416;--ink:#ece7dc;--dim:#a29d93;--w:#eda64c}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{direction:rtl;background:var(--g);color:var(--ink);font:400 30px/1.44 BookText,'Noto Sans Arabic','Dubai','Segoe UI',sans-serif}
.pg{position:relative;width:1600px;height:900px;overflow:hidden;background:var(--g);break-after:page}
.pg:last-of-type{break-after:auto}
h1,h2,h3,h4,q,.big{font-family:BookHead,'Beiruti','Dubai',sans-serif}
i,em,u{font-style:normal;text-decoration:none}
header{position:absolute;top:18px;inset-inline:56px;display:flex;justify-content:space-between;font-size:22px;color:var(--dim);z-index:4}
footer{position:absolute;bottom:14px;left:56px;font:500 24px/1 BookHead;color:var(--dim);z-index:5}
p{text-wrap:pretty}
.big{position:absolute;top:36px;right:56px;font-size:72px;line-height:1.1;font-weight:800;color:var(--w)}
h4{font-size:42px;line-height:1.2;font-weight:800}
.pic{position:relative;overflow:hidden;background:var(--deep);flex:none}
.pic img,.pic svg{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 25%}
.cap{position:absolute;bottom:0;right:0;left:0;padding:5px 12px 7px;font-size:21px;line-height:1.3;color:var(--ink);background:rgba(19,20,22,.8)}
.cover .strip{position:absolute;inset:0;display:grid;grid-template-columns:repeat(6,1fr)}
.cover .strip .pic{height:900px}
.cover .veil{position:absolute;inset:0;background:linear-gradient(to left,rgba(19,20,22,.95),rgba(19,20,22,.84) 44%,rgba(19,20,22,.2) 78%)}
.cover .t{position:absolute;right:90px;top:120px}
.cover h1{font-size:190px;line-height:1.12;font-weight:800;color:#fff6e4}
.cover h2{font-size:64px;line-height:1.1;font-weight:500;color:var(--w);text-align:right}
.cover h3{font-size:72px;line-height:1.2;font-weight:800;margin-top:84px}
.cover p{font-size:36px;margin-top:8px}
.cover .warn{position:absolute;right:90px;bottom:56px;font-size:30px;color:var(--w)}
.words .g{position:absolute;top:158px;bottom:60px;inset-inline:56px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px 44px;align-content:space-between}
.words .g h4{color:var(--w)}.words .g p{font-size:30px;margin-top:4px}
.ln{position:absolute;inset:0;width:1600px;height:900px}
.ln line{stroke:#5a5852;stroke-width:3}.ln .hot{stroke:var(--w);stroke-width:6}
.nd{position:absolute}.nd .pic{width:100%;height:100%;border-radius:50%;box-shadow:0 0 0 5px var(--g),0 0 0 8px #5a5852}
.nd .pic img,.nd .pic svg{object-position:50% 22%}
.nd b{position:absolute;top:calc(100% + 4px);left:50%;transform:translateX(-50%);white-space:nowrap;font:800 32px/1.15 BookHead;background:var(--g);padding:0 10px}
.lb{position:absolute;transform:translate(-50%,-50%);white-space:nowrap;font-size:24px;line-height:1.3;background:var(--g);padding:1px 10px;color:var(--ink)}
.lb.hot{color:var(--w);font-weight:600;white-space:normal;width:216px;text-align:center}
.grp .g{position:absolute;top:140px;bottom:52px;inset-inline:56px;display:grid;grid-template-columns:1fr 1fr;gap:18px 48px;align-content:space-between}
.grp .g p{font-size:27px;line-height:1.4}.grp .g .who{color:var(--w);font-weight:600}
.solo .tall{position:absolute;top:0;right:0;width:600px;height:900px}
.solo .t{position:absolute;top:62px;bottom:48px;right:648px;left:56px}
.next .tall{right:auto;left:0;width:430px}.next .t{right:56px;left:474px}.next.bare .t{left:56px}
.next footer{left:auto;right:56px}.next header{inset-inline:56px 474px}.solo:not(.next) header{inset-inline:648px 56px}.next.bare header{inset-inline:56px}
.next h3{font-size:54px;line-height:1.1;font-weight:800;color:var(--w);margin-bottom:10px}
.fit{--fs:27px;font-size:var(--fs);line-height:1.42;overflow:hidden}
.fit p{margin-bottom:.34em}
.fit p b{font-weight:600;color:var(--w);margin-inline-end:.45em}
.fit h2{font-size:64px;line-height:1.1;font-weight:800;color:#fff6e4}
.fit h2 em{font-size:.5em;font-weight:500;color:var(--dim);margin-inline-start:8px;unicode-bidi:isolate}
.fit .tag{font:500 34px/1.25 BookHead;color:var(--w)}
.fit .job{color:var(--dim)}
q{quotes:'«' '»'}
.fit .say{margin:.35em 0 .55em;padding-inline-start:18px;border-inline-start:5px solid var(--w)}
.fit q{display:block;font-size:35px;line-height:1.32;font-weight:500;color:#fff6e4}
.fit small{color:var(--dim);font-size:.85em}
.ties span{display:inline}.ties span+span:before{content:' · ';color:var(--dim)}
.ties u{font-weight:600}
.next .ties span{display:block;break-inside:avoid}.next .ties.many{columns:2;column-gap:36px}.next .ties.many b{column-span:all;display:block}.next .ties span+span:before{content:none}
.duo main{position:absolute;top:62px;bottom:48px;inset-inline:56px;display:grid;grid-template-columns:1fr 1fr;gap:56px}
.duo article{min-height:0;position:relative}
.duo.one main{grid-template-columns:900px}
.hd{display:grid;grid-template-columns:240px 1fr;gap:22px;margin-bottom:12px}
.hd .mid{width:240px;height:300px}
.duo h2{font-size:50px}.duo h2 em{display:block;margin:0;font-size:28px;text-align:right}
.duo .tag{font-size:30px}.duo q{font-size:29px}
.greys main{position:absolute;top:140px;bottom:48px;inset-inline:56px;display:grid;grid-template-columns:repeat(3,1fr);gap:44px}
.greys article{min-height:0}
.pair{display:grid;grid-auto-flow:column;gap:10px;justify-content:start}.greys .mid{width:208px;height:260px}
.greys h2{margin-top:10px}.greys .fit h2{font-size:48px}
.greys h2.big{margin:0}
.rest .g{position:absolute;top:150px;inset-inline:56px;display:grid;grid-template-columns:1.25fr .8fr 1.1fr;gap:48px}
.rest h4{color:var(--w)}.rest p{font-size:28px;line-height:1.36;margin-top:8px}.rest p b{display:block;font-weight:600}
.rest .open{position:absolute;bottom:56px;inset-inline:56px 56px;border-top:3px solid #5a5852;padding-top:16px}
'''
# the words of every .fit take the largest size with which they fit; what does not fit even with the smallest is reported
FIT = '''<script>document.fonts.ready.then(()=>{let o=[],z=[];document.querySelectorAll('.fit').forEach(b=>{let s=31;const pg=1+[...document.querySelectorAll('.pg')].indexOf(b.closest('.pg'));
for(;;s-=.5){b.style.setProperty('--fs',s+'px');if(b.scrollHeight<=b.clientHeight||s<=22)break}z.push(pg+':'+s);if(b.scrollHeight>b.clientHeight)o.push('page '+pg+' over by '+(b.scrollHeight-b.clientHeight))});
document.querySelectorAll('.pg').forEach((p,i)=>{const P=p.getBoundingClientRect();p.querySelectorAll('p,h1,h2,h3,h4,q,.lb,.nd b').forEach(x=>{const r=x.getBoundingClientRect();
if(r.width&&(r.bottom>P.bottom-10||r.left<P.left+20||r.right>P.right-20))o.push('page '+(i+1)+' '+x.tagName+' leaves the page')})});
document.body.dataset.audit=o.join(' | ')||'all fits';document.body.dataset.sizes=z.join(' ')})</script>'''


def browser():
    for a in (r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Google\Chrome\Application\chrome.exe'):
        if os.path.exists(a):
            return a
    raise SystemExit('Edge or Chrome is needed to make the pdf')


H = os.path.join(HERE, 'characters.html') if not os.environ.get('BOOK_PDF') else PDF[:-4] + '.html'
open(H, 'w', encoding='utf8').write('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>النَّفَس الثاني — كتاب الشخصيات</title><style>%s</style></head><body>%s%s</body></html>' % (CSS, ''.join(pages), FIT))
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    base = [browser(), '--headless=new', '--disable-gpu', '--no-first-run', '--allow-file-access-from-files', '--renderer-process-limit=1', '--user-data-dir=' + tmp, '--virtual-time-budget=20000', '--window-size=1600,900']
    url = 'file:///' + H.replace('\\', '/')
    r = subprocess.run(base + ['--dump-dom', url], capture_output=True).stdout.decode('utf8', 'ignore')
    for k in ('audit', 'sizes'):
        m = re.search(r'data-%s="([^"]*)"' % k, r)
        print('%s: %s' % ({'audit': 'fit', 'sizes': 'size of the words (page:px)'}[k], m.group(1) if m else 'NOT CHECKED'))
    if os.path.exists(PDF):
        os.remove(PDF)
    subprocess.run(base + ['--no-pdf-header-footer', '--print-to-pdf=' + PDF, url], capture_output=True)
if not os.path.exists(PDF):
    raise SystemExit('the pdf was not made')
print('pages %d, people %d, %.1f MB: %s' % (len(pages), len(P), os.path.getsize(PDF) / 1e6, PDF))
print('without a picture (%d): %s' % (len(missing), ' '.join(missing)))
