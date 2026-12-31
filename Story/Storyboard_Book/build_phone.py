# -*- coding: utf-8 -*-
"""The storyboard book as one flowing page for the phone (and the PC): the same book.json and pictures as build_book.py.
Run after build_book.py:  python build_phone.py OUTDIR   ->  OUTDIR/index.html + OUTDIR/img/*.jpg
It goes on the owner's PRIVATE page only (it tells the end of the story): never on the public documents page."""
import html, json, os, shutil, sys
from PIL import Image, ImageEnhance
import drawings

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
OUT = os.path.abspath(sys.argv[1])
os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
B = json.load(open(os.path.join(HERE, 'book.json'), encoding='utf8'))
e = html.escape


def picture(p, name, whole=False):
    out = os.path.join(OUT, 'img', name + '.jpg')
    src = p['src'] if os.path.isabs(p['src']) else os.path.join(ROOT, p['src'])
    done = os.path.join(HERE, 'img', name + '.jpg')
    if whole and os.path.exists(src):  # (the book lets these sink into the page beside the words: here the clean picture)
        im = Image.open(src).convert('RGB')
        w, h = im.size
        c = p.get('crop') or [0, 0, 1, 1]
        im = im.crop((int(c[0] * w), int(c[1] * h), int(c[2] * w), int(c[3] * h)))
        im = ImageEnhance.Color(im).enhance(.45 if p.get('tint') else .84)
        g, tint = 1 / p.get('lift', 1), p.get('tint')
        lo, hi = ((26, 20, 15), (255, 236, 200)) if tint else ((13, 13, 14), (247, 241, 230))
        im = im.point([int(lo[k] + (hi[k] - lo[k]) * (v / 255) ** g) for k in range(3) for v in range(256)])
    else:
        if whole:
            print('source gone, the book\'s own picture used:', name)
        im = Image.open(done).convert('RGB')
    im.thumbnail((1280, 1280), Image.LANCZOS)
    im.save(out, quality=80, optimize=True, progressive=True)
    return '<img src="img/%s.jpg" width="%d" height="%d" loading="lazy" alt="">' % (name, im.width, im.height)


BOX = {'دانيال (28)': '200 20 240 340', 'لويس': '212 40 250 340', 'أوين': '205 40 230 340', 'الرقيب راي': '192 40 262 340', 'لورا': '128 -60 372 480'}
cast = ''
for j, c in enumerate(B['cast']):
    if c['pic']:
        pic = picture(c['pic'], 'cast_%02d' % (j + 1)).replace(' alt=', ' style="object-position:%d%% 30%%" alt=' % c.get('pos', 50))
    else:
        pic = drawings.draw('cast:' + c['name'], 1.3).replace('viewBox="0 0 640 360"', 'viewBox="%s"' % BOX.get(c['name'], '195 0 250 360')).replace(' slice', ' meet')
    cast += '<div class="c"><div class="po">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (pic, e(c['name']), e(c['who']))

body, nav, n = '', '', 0
for i, part in enumerate(B['parts']):
    t, _, sub = part['title'].partition(':')
    nav += '<a href="#p%d">%s</a>' % (i, e((sub or t).strip()))
    f = ''
    for p in part['panels']:
        n += 1
        art = picture(p['pic'], p['id'], bool(p.get('big'))) if p['pic'] else drawings.draw(p['id'], 1.0) + '<i class="tag">رسم أوّلي</i>'
        f += '<article><div class="pic">%s<i class="n">%d</i></div><p>%s</p><b>%s</b><q>%s</q></article>' % (art, n, e(p['text']), e(p['speaker']), e(p['line']))
    body += '<section id="p%d"><div class="open"><h2>%s</h2>%s<p>%s</p></div><div class="fr">%s</div></section>' % (
        i, e(t.strip()), '<h3>%s</h3>' % e(sub.strip()) if sub else '', e(part['intro']), f)
w, g = B['when'], B['where']
when = ''.join('<div class="%s"><b>%s</b><h3>%s</h3><p>%s</p></div>' % ('hot' if x.get('hot') else '', e(x['t']), e(x['h']), e(x['b'])) for x in w['items'])
two = ''.join('<div><h3>%s</h3><p>%s</p></div>' % (e(x['h']), e(x['b'])) for x in w['two'])
where = ''.join('<div><div class="pic">%s</div><h3>%s</h3><p>%s</p></div>' % (drawings.draw(x['art']), e(x['h']), e(x['b'])) for x in g['items'])

CSS = '''
:root{--g:#1d1e21;--deep:#131416;--ink:#ece7dc;--dim:#a9a49a;--w:#eda64c}
*{box-sizing:border-box;min-width:0;margin:0}
html{scroll-padding-top:64px;background:var(--g)}
body{color-scheme:dark;background:var(--g);color:var(--ink);font:400 18px/1.75 'Noto Sans Arabic','Dubai','Segoe UI',sans-serif;overflow-x:clip}
h1,h2,h3,q,.n{font-family:'Beiruti','Dubai',sans-serif}
i{font-style:normal}img,svg{display:block;width:100%;height:auto}
.top{position:relative;min-height:min(78vh,760px);display:flex;align-items:flex-end;background:var(--deep)}
.top img{position:absolute;inset:0;height:100%;object-fit:cover}
.top div{position:relative;width:100%;padding:120px 16px 24px;background:linear-gradient(transparent,#131416 78%)}
h1{font-size:clamp(56px,14vw,120px);line-height:1.05;font-weight:800;color:#fff6e4}
.top p{color:var(--w)}
nav{position:sticky;top:0;z-index:9;display:flex;gap:8px;overflow-x:auto;padding:8px 16px;background:var(--deep);scrollbar-width:none}
nav a{flex:none;min-height:44px;padding:8px 14px;border-radius:8px;background:#2a2b2f;color:var(--ink);font-size:15px;text-decoration:none}
nav a.on{background:var(--w);color:#17130c}
nav a:focus-visible{outline:3px solid #fff6e4}
.in,.open,.fr{max-width:1240px;margin-inline:auto;padding-inline:16px}
.in{padding-block:36px}
h2{font-size:clamp(34px,8vw,56px);line-height:1.15;font-weight:800;color:var(--w)}
h3{font-size:25px;line-height:1.3;font-weight:800}
.open{padding-block:56px 20px}.open h3{font-size:clamp(26px,6vw,40px);font-weight:500}.open p{max-width:62ch;margin-top:12px}
.fr,.gr{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,370px),1fr));gap:36px 26px}
.gr{margin-top:20px;gap:24px 26px}
.pic{position:relative;overflow:hidden;background:var(--deep);aspect-ratio:16/9;margin-bottom:12px}
.pic img,.pic svg{height:100%;object-fit:cover}
article .pic{margin-inline:-16px}
@media(min-width:800px){article .pic{margin-inline:0}}
.n{position:absolute;top:0;right:0;min-width:42px;padding:0 10px;text-align:center;font-size:24px;line-height:38px;font-weight:800;background:var(--w);color:#17130c}
.tag{position:absolute;left:0;bottom:0;padding:1px 10px;background:#1d1e21;font-size:13px;color:var(--dim)}
article b{display:block;margin-top:10px;font-size:15px;font-weight:600;color:var(--w)}
q{display:block;font-size:25px;line-height:1.45;font-weight:500;quotes:'«' '»';color:#fff6e4}
.c{display:grid;grid-template-columns:112px 1fr;gap:14px}.c p{font-size:16px;line-height:1.65}
.po{height:172px;overflow:hidden;background:#26272b}.po img,.po svg{height:100%;object-fit:cover}
.gr b{color:var(--dim);font-weight:400}.hot b,.hot h3{color:var(--w)}
.read{margin-top:20px;color:var(--w)}
ol{margin-top:16px;padding-inline-start:28px}li{padding-bottom:16px}li::marker{color:var(--w)}
'''
JS = '''{
const links=[...document.querySelectorAll('nav a')],seen=new Set();
const watch=new IntersectionObserver(es=>{for(const x of es)x.isIntersecting?seen.add(x.target.id):seen.delete(x.target.id);
const id=links.map(a=>a.hash.slice(1)).find(i=>seen.has(i));
for(const a of links){const on=a.hash==='#'+id;if(on&&!a.classList.contains('on')){const r=a.parentNode;r.scrollBy({left:a.getBoundingClientRect().left-(r.clientWidth-a.clientWidth)/2})}a.classList.toggle('on',on)}
},{rootMargin:'-70px 0px -60% 0px'});
for(const s of document.querySelectorAll('section[id]'))watch.observe(s);
}'''
doc = '''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>ستوري بورد اللعبة</title>
<meta name="claude:search" content="The storyboard of a story game in Arabic: %d numbered pictures in order, each with what happens and the spoken line, grouped by chapter, plus the cast, the time line and the places. A dark comic-like page to read on a phone.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Beiruti:wght@500;800&family=Noto+Sans+Arabic:wght@400;600&display=swap">
<style>%s</style></head><body>%s
<header class="top">%s<div><h1>%s</h1><p>%s</p><p>%s</p></div></header>
<nav><a href="#start">البداية</a>%s<a href="#ask">%s</a></nav>
<section id="start"><div class="in"><h2>%s</h2><div class="gr">%s</div></div>
<div class="in"><h2>%s</h2><div class="gr">%s</div></div>
<div class="in"><h2>%s</h2><div class="gr">%s</div><p class="read">%s</p></div>
<div class="in"><h2>%s</h2><div class="gr">%s</div></div></section>
%s
<section id="ask"><div class="in"><h2>%s</h2><p>%s</p><ol>%s</ol></div></section>
<script>%s</script></body></html>''' % (
    n, CSS, drawings.DEFS, picture(B['cover_pic'], 'cover').replace(' loading="lazy"', ''), e(B['title']), e(B['cover_line']), e(B['cover_warn']), nav, e(B['q_title']),
    e(w['title']), when, e(w['two_title']), two, e(g['title']), where, e(g['read']), e(B['cast_title']), cast, body,
    e(B['q_title']), e(B['q_intro']), ''.join('<li>%s</li>' % e(q) for q in B['questions']), JS)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf8', newline='\n').write(doc)
print('%d frames, page %.1f MB, pictures %.1f MB' % (n, len(doc.encode()) / 1e6, sum(os.path.getsize(os.path.join(OUT, 'img', x)) for x in os.listdir(os.path.join(OUT, 'img'))) / 1e6))
