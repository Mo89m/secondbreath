# -*- coding: utf-8 -*-
"""Builds the storyboard book: book.json + drawings.py -> img/*.jpg -> book.html -> Second_Breath_Storyboard_AR.pdf
Run:  python build_book.py        (needs Pillow, and Edge or Chrome on the PC)
Change a picture: edit its pic.src / pic.crop in book.json and run again. If a source file is gone, the copy in img/ is used."""
import html, json, os, re, subprocess, sys, tempfile
from PIL import Image, ImageEnhance
import drawings

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
PDF = os.path.join(HERE, 'Second_Breath_Storyboard_AR.pdf')
FONTS = [os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\Windows\Fonts'), r'C:\Windows\Fonts']
B = json.load(open(os.path.join(HERE, 'book.json'), encoding='utf8'))
e = html.escape
missing, frame_no = [], 0
GROUND = (29, 30, 33)  # same as --g in the style and BG in drawings.py


def picture(p, name, full=None):
    """crop, grade to one family, save small. Returns the html path."""
    out = os.path.join(HERE, 'img', name + '.jpg')
    src = p['src'] if os.path.isabs(p['src']) else os.path.join(ROOT, p['src'])
    if os.path.exists(src):
        im = Image.open(src).convert('RGB')
        w, h = im.size
        c = p.get('crop') or [0, 0, 1, 1]
        im = im.crop((int(c[0] * w), int(c[1] * h), int(c[2] * w), int(c[3] * h)))
        im.thumbnail((1600, 1600), Image.LANCZOS)
        im = ImageEnhance.Color(im).enhance(.45 if p.get('tint') else .84)
        g, tint = 1 / p.get('lift', 1), p.get('tint')
        lo, hi = ((26, 20, 15), (255, 236, 200)) if tint else ((13, 13, 14), (247, 241, 230))  # ash in the shadows, warm paper in the lights
        im = im.point([int(lo[k] + (hi[k] - lo[k]) * (v / 255) ** g) for k in range(3) for v in range(256)])
        if full:  # a whole page: push the subject away from the words and let the picture sink into the ground there
            right = full.get('side', 'right') == 'right'
            w, h = im.size
            im = im.resize((1600, round(1600 * h / w)), Image.LANCZOS)
            im = im.crop((0, (im.height - 900) // 2, 1600, (im.height - 900) // 2 + 900))
            q = full.get('pos', 50) * 3.9
            pg = Image.new('RGB', (1600, 900), GROUND)
            pg.paste(im, (round(-q if right else 390 - q), 0))
            x0, x1 = full.get('fade', [470, 900])
            a = []
            for x in range(1600):
                d = 1600 - x if right else x
                t = min(1, max(0, (d - x0) / (x1 - x0)))
                a.append(round(255 * t * t * (3 - 2 * t)))
            m = Image.new('L', (1600, 1))
            m.putdata(a)
            im = Image.composite(pg, Image.new('RGB', (1600, 900), GROUND), m.resize((1600, 900)))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        im.save(out, quality=82, optimize=True)
    elif not os.path.exists(out):
        raise SystemExit('No picture for %s: %s' % (name, src))
    return 'img/%s.jpg' % name


def num(t):  # keep figures in one piece inside Arabic text
    return e(t)


def words(p, n):
    return ('<div class="w"><p class="act">%s</p><div class="say"><b>%s</b><q>%s</q></div></div>' % (num(p['text']), e(p['speaker']), num(p['line'])))


def art(p, n, svgk=1.0):
    if p['pic']:
        return '<div class="pic"><img src="%s"><i class="n">%d</i></div>' % (picture(p['pic'], p['id']), n)
    missing.append(p['id'])
    return '<div class="pic drawn">%s<i class="n">%d</i><i class="tag">رسم أوّلي</i></div>' % (drawings.draw(p['id'], svgk), n)


pages = []


def page(cls, body, head='', no=True):
    k = len(pages) + 1
    pages.append('<section class="pg %s">%s%s%s</section>' % (
        cls, '<header><span>%s</span><span>%s</span></header>' % (e(head), e(B['title'])) if head else '', body, '<footer>%d</footer>' % k if no else ''))


CASTBOX = {'دانيال (28)': '200 20 240 340', 'لويس': '212 40 250 340', 'أوين': '205 40 230 340', 'الرقيب راي': '192 40 262 340', 'لورا': '128 -60 372 480'}


def rows_of(p):  # how many rows the words of a narrow column take, roughly
    return -(-len(p['text']) // 30) + 1 + -(-len(re.sub('[\u064b-\u0652]', '', p['line'])) // 33) * 1.1


# ---- front
page('cover', '<img src="%s"><div class="t"><h1>%s</h1><h2 dir="ltr">%s</h2><h3>%s</h3><p>%s</p></div><div class="warn">%s</div>' % (
    picture(B['cover_pic'], 'cover'), e(B['title']), e(B['title_en']), e(B['kind']), e(B['cover_line']), e(B['cover_warn'])), no=False)

w = B['when']
page('when', '<h2 class="big">%s</h2><div class="tl">%s</div><h3 class="two">%s</h3><div class="twos">%s</div>' % (
    e(w['title']), ''.join('<div class="%s"><b>%s</b><i></i><h4>%s</h4><p>%s</p></div>' % ('hot' if i.get('hot') else '', e(i['t']), e(i['h']), e(i['b'])) for i in w['items']),
    e(w['two_title']), ''.join('<div><h4>%s</h4><p>%s</p></div>' % (e(i['h']), e(i['b'])) for i in w['two'])))
w = B['where']
page('where', '<h2 class="big">%s</h2><div class="g">%s</div><p class="read">%s</p>' % (
    e(w['title']), ''.join('<div><div class="pic drawn">%s</div><h4>%s</h4><p>%s</p></div>' % (drawings.draw(i['art']), e(i['h']), e(i['b'])) for i in w['items']), e(w['read'])))
for a in range(0, len(B['cast']), 6):
    h = ''
    for j, c in enumerate(B['cast'][a:a + 6]):
        if c['pic']:
            pic = '<img src="%s" style="object-position:%d%% 50%%">' % (picture(c['pic'], 'cast_%02d' % (a + j + 1)), c.get('pos', 50))
        else:
            missing.append('cast:' + c['name'])
            pic = drawings.draw('cast:' + c['name'], 1.3).replace('viewBox="0 0 640 360"', 'viewBox="%s"' % CASTBOX.get(c['name'], '195 0 250 360')).replace(' slice', ' meet')
        h += '<div class="c"><div class="po">%s</div><div><h4>%s</h4><p>%s</p></div></div>' % (pic, e(c['name']), e(c['who']))
    page('cast', '<h2 class="big">%s</h2><div class="g">%s</div>' % (e(B['cast_title']), h))

# ---- the story
GROUP = {1: [1], 2: [2], 4: [2, 2]}


def groups(n):
    if n in GROUP:
        return GROUP[n]
    return [3] + (groups(n - 3) if n > 3 else [])


duo = 0
for pi, part in enumerate(B['parts']):
    t, _, sub = part['title'].partition(':')
    page('open', '%s<div class="t"><h2>%s</h2>%s<p>%s</p></div><div class="steps">%s</div>' % (
        drawings.draw('part:' + part['id'], .8, 'bg', (375, 470)), e(t.strip()), '<h3>%s</h3>' % e(sub.strip()) if sub else '', e(part['intro']),
        ''.join('<i class="%s"></i>' % ('on' if k == pi else 'past' if k < pi else '') for k in range(len(B['parts'])))))
    head, run = part['title'], []

    def flush():
        global duo, frame_no
        i = 0
        for g in groups(len(run)) if run else []:
            f = []
            for p in run[i:i + g]:
                frame_no += 1
                f.append('<article>%s%s</article>' % (art(p, frame_no), words(p, frame_no)))
            i += g
            k = {1: 'wide', 3: 'trio'}.get(g)
            if g == 2:
                duo += 1
                k = 'rows' if duo % 2 else 'duo'
            k += ' tight' if g == 3 and max(rows_of(p) for p in run[i - g:i]) > 11.2 else ''
            page('fr ' + k, '<main>%s</main>' % ''.join(f), head)
        run.clear()

    for p in part['panels']:
        if not p.get('big'):
            run.append(p)
            continue
        flush()
        frame_no += 1
        f = p.get('full', {})
        if f.get('fit'):
            page('fr wide', '<main><article>%s%s</article></main>' % (art(p, frame_no), words(p, frame_no)), head)
            continue
        side = f.get('side', 'right')
        if p['pic']:
            a = '<img class="bg" src="%s">' % picture(p['pic'], p['id'], dict(f, side=side))
        else:
            missing.append(p['id'])
            a = drawings.draw(p['id'], .72, 'bg', (350, 425), f.get('shift', 0))
        page('full ' + side, '%s<div class="t"><i class="n">%d</i>%s</div>%s' % (a, frame_no, words(p, frame_no), '' if p['pic'] else '<i class="tag">رسم أوّلي</i>'))
    flush()

page('ask', '<h2 class="big">%s</h2><p class="in">%s</p><ol>%s</ol>' % (e(B['q_title']), e(B['q_intro']), ''.join('<li>%s</li>' % e(q) for q in B['questions'])))


def face(fam, f, wt):
    for d in FONTS:
        q = os.path.join(d, f)
        if os.path.exists(q):
            return "@font-face{font-family:'%s';font-weight:%d;src:url('file:///%s')}" % (fam, wt, q.replace('\\', '/'))
    print('font not found:', f)
    return ''


CSS = ''.join([face('BookText', 'NotoSansArabic-Regular.ttf', 400), face('BookText', 'NotoSansArabic-SemiBold.ttf', 600),
               face('BookHead', 'Beiruti-Medium.ttf', 500), face('BookHead', 'Beiruti-ExtraBold.ttf', 800)]) + '''
@page{size:1600px 900px;margin:0}
:root{--g:#1d1e21;--deep:#131416;--ink:#ece7dc;--dim:#a29d93;--w:#eda64c;--rule:#3a3a3d}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{direction:rtl;background:var(--g);color:var(--ink);font:400 30px/1.5 BookText,'Noto Sans Arabic','Dubai','Segoe UI',sans-serif}
.pg{position:relative;width:1600px;height:900px;overflow:hidden;background:var(--g);break-after:page}
.pg:last-child{break-after:auto}
h1,h2,h3,h4,q,.n,.big{font-family:BookHead,'Beiruti','Dubai',sans-serif;word-spacing:.13em}
header{position:absolute;top:22px;inset-inline:56px;display:flex;justify-content:space-between;font-size:22px;color:var(--dim)}
footer{position:absolute;bottom:14px;left:56px;font:500 24px/1 BookHead;color:var(--dim);z-index:5}
i{font-style:normal}
.pic{position:relative;overflow:hidden;background:var(--deep);aspect-ratio:16/9;flex:none}
.pic img,.pic svg{display:block;width:100%;height:100%;object-fit:cover}
.drawn{background:#1d1e21;outline:2px solid #4a4945;outline-offset:-2px}
.n{position:absolute;top:0;right:0;min-width:58px;height:50px;padding:0 12px;text-align:center;font-size:36px;line-height:50px;font-weight:800;background:var(--w);color:#17130c}
.tag{position:absolute;left:2px;bottom:2px;padding:0 12px 4px;background:#1d1e21;font-size:20px;color:var(--dim)}
.act{text-wrap:pretty}
.say{margin-top:14px}
.say b{display:block;font-size:26px;line-height:1.35;font-weight:600;color:var(--w)}
q{display:block;font-size:36px;line-height:1.4;font-weight:500;quotes:'«' '»';color:#fff6e4;text-wrap:pretty}
.fr main{position:absolute;top:66px;bottom:48px;inset-inline:56px;display:grid}
.trio main{grid-template-columns:repeat(3,1fr);gap:26px}
.duo main{grid-template-columns:1fr 1fr;gap:44px}
.trio .w,.duo .w{padding-top:16px}
.trio .act{font-size:33px;line-height:1.48}
.trio q{font-size:39px;line-height:1.34}
.trio .say{margin-top:20px}
.trio.tight .act{font-size:30px}.trio.tight q{font-size:36px}
.duo .act{font-size:34px;line-height:1.46}.duo q{font-size:41px;line-height:1.34}.duo .say{margin-top:14px}
.rows main{grid-template-rows:1fr 1fr;gap:24px}
.rows article{display:grid;grid-template-columns:672px 1fr;gap:44px;align-items:center}
.rows .act{font-size:33px}.rows q{font-size:41px}
.rows article:nth-child(2) .pic{order:2}.rows article:nth-child(2){grid-template-columns:1fr 672px}
.wide article{display:grid;grid-template-columns:1fr 1010px;gap:44px;align-items:center;height:100%}
.wide .pic{order:2}
.wide .act{font-size:33px}.wide q{font-size:42px}.wide .say{margin-top:26px}
.full .n{position:static;display:inline-block;margin-bottom:22px}
.full .t{position:absolute;top:0;bottom:0;width:500px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;z-index:3}
.full.right .t{right:56px}.full.left .t{left:56px}
.full .act{font-size:34px;line-height:1.52}.full q{font-size:44px;line-height:1.36}.full .say{margin-top:30px}
.bg{position:absolute;inset:0;width:100%;height:100%}
.full .tag{right:56px;left:auto;bottom:14px;z-index:4}
.open .t{position:absolute;right:90px;top:0;bottom:60px;width:640px;display:flex;flex-direction:column;justify-content:center}
.open svg.bg{width:1600px;left:-180px;right:auto}
.open .t p{max-width:565px}
.open h2{font-size:92px;line-height:1.08;font-weight:800;color:var(--w);text-wrap:balance}
.open h3{font-size:60px;line-height:1.2;font-weight:500;margin-top:14px;text-wrap:balance}
.open p{font-size:36px;line-height:1.6;margin-top:34px;text-wrap:pretty}
.steps{position:absolute;bottom:44px;right:90px;display:flex;gap:10px}
.steps i{width:36px;height:6px;background:#3d3d40}.steps .past{background:#7c6034}.steps .on{background:var(--w)}
.cover img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.cover .t{position:absolute;right:90px;top:120px}
.cover h1{font-size:190px;line-height:1.12;font-weight:800;color:#fff6e4}
.cover h2{font-size:64px;line-height:1.1;font-weight:500;color:var(--w);text-align:right}
.cover h3{font-size:60px;line-height:1.2;font-weight:800;margin-top:96px}
.cover p{font-size:36px;margin-top:8px}
.cover .warn{position:absolute;right:90px;bottom:56px;font-size:30px;color:var(--w)}
.big{position:absolute;top:36px;right:56px;font-size:76px;line-height:1.1;font-weight:800;color:var(--w)}
h4{font-size:42px;line-height:1.2;font-weight:800}
.when .tl{position:absolute;top:170px;inset-inline:56px;display:grid;grid-template-columns:repeat(4,1fr);gap:36px}
.when .tl:before{content:'';position:absolute;top:72px;left:0;right:0;height:4px;background:#5a5852}
.when .tl b{display:block;font:500 40px/48px BookHead;color:var(--dim)}
.when .tl i{display:block;position:relative;width:28px;height:28px;margin:12px 0 22px;border-radius:50%;background:var(--ink);box-shadow:0 0 0 8px var(--g)}
.when .hot i{background:var(--w)}.when .hot b,.when .hot h4{color:var(--w)}
.when .tl p{margin-top:8px}
.two{position:absolute;top:572px;right:56px;font-size:46px;font-weight:800}
.twos{position:absolute;top:650px;inset-inline:56px;display:grid;grid-template-columns:1fr 1fr;gap:36px}
.twos>div{background:#28292d;padding:22px 28px 24px}
.where .g{position:absolute;top:136px;inset-inline:56px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px 36px}
.where .pic{width:330px;outline:0}
.where h4{margin-top:2px;font-size:38px}.where .g p{font-size:29px;line-height:1.36}
.where .read{position:absolute;bottom:26px;right:56px;left:170px;font-size:29px;line-height:1.4;color:var(--w)}
.cast .g{position:absolute;top:142px;bottom:52px;inset-inline:56px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:26px 34px}
.cast .c{display:grid;grid-template-columns:206px 1fr;gap:20px}
.cast .po{overflow:hidden;background:#26272b;height:340px}
.cast .po img{width:100%;height:100%;object-fit:cover;display:block}.cast .po svg{width:100%;height:100%}
.cast p{font-size:29px;line-height:1.42;margin-top:6px}
.ask .in{position:absolute;top:132px;right:56px;font-size:36px}
.ask ol{position:absolute;top:222px;bottom:50px;inset-inline:56px;columns:2;column-gap:56px;list-style:none;counter-reset:q}
.ask li{break-inside:avoid;position:relative;padding:0 70px 28px 0;font-size:34px;line-height:1.5;counter-increment:q}
.ask li:before{content:counter(q);position:absolute;right:0;top:2px;font:800 54px/1 BookHead;color:var(--w)}
'''
AUDIT = '''<script>document.fonts.ready.then(()=>{let o=[];document.querySelectorAll('.pg').forEach((p,i)=>{let P=p.getBoundingClientRect();
let lim=p.querySelector('main,ol,.cast .g'),L=lim?lim.getBoundingClientRect():P;
p.querySelectorAll('p,q,h1,h2,h3,h4,b,li').forEach(x=>{let r=x.getBoundingClientRect(),c=x.closest('.cast .c');
if(r.bottom>Math.min(L.bottom+2,P.bottom-14)&&!x.closest('.read,.big')||r.left<P.left+40||r.right>P.right-40||c&&r.bottom>c.getBoundingClientRect().bottom+2)o.push((i+1)+' '+x.tagName+' '+Math.round(r.bottom-P.top)+' '+Math.round(r.left))})});
document.body.setAttribute('data-audit',o.join(' | ')||'ok')})</script>'''


def browser():
    for a in (r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Google\Chrome\Application\chrome.exe'):
        if os.path.exists(a):
            return a
    raise SystemExit('Edge or Chrome is needed to make the pdf')


doc = '<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>%s — %s</title><style>%s</style></head><body>%s%s%%s</body></html>' % (
    e(B['title']), e(B['kind']), CSS.replace('%', '%%'), drawings.DEFS, ''.join(pages).replace('%', '%%'))
H = os.path.join(HERE, 'book.html')
open(H, 'w', encoding='utf8').write(doc % '')
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    chk = os.path.join(HERE, '_check.html')
    open(chk, 'w', encoding='utf8').write(doc % AUDIT)
    base = [browser(), '--headless=new', '--disable-gpu', '--no-first-run', '--allow-file-access-from-files', '--renderer-process-limit=1', '--user-data-dir=' + tmp, '--virtual-time-budget=20000']
    r = subprocess.run(base + ['--window-size=1600,900', '--dump-dom', 'file:///' + chk.replace('\\', '/')], capture_output=True).stdout.decode('utf8', 'ignore')
    os.remove(chk)
    m = re.search(r'data-audit="([^"]*)"', r)
    print('text that does not fit:', m.group(1) if m else 'NOT CHECKED')
    if os.path.exists(PDF):
        os.remove(PDF)
    subprocess.run(base + ['--no-pdf-header-footer', '--print-to-pdf=' + PDF, 'file:///' + H.replace('\\', '/')], capture_output=True)
print('pages %d, frames %d, %.1f MB' % (len(pages), frame_no, os.path.getsize(PDF) / 1e6))
print('still drawings (%d): %s' % (len(missing), ' '.join(missing)))
