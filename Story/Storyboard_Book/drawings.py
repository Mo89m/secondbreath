# -*- coding: utf-8 -*-
"""Pencil line drawings (pure vector SVG) for storyboard frames that have no photo yet.
Places and things only, never a person. draw(name) -> svg string, view box 640x360."""
import math, random

INK, DIM, FAINT, BG = '#d9d4c9', '#98948b', '#5a5852', '#1d1e21'
WARM, GREEN, RED, DARK = '#eda64c', '#86c296', '#cf5a41', '#131416'


GLOWS = (WARM, GREEN, RED, INK, '#8fb7e8')
DEFS = '<svg width="0" height="0" style="position:absolute"><defs>' + ''.join(
    '<radialGradient id="g%s"><stop offset="0" stop-color="%s" stop-opacity=".62"/><stop offset=".45" stop-color="%s" stop-opacity=".22"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>' % (c[1:], c, c, c)
    for c in GLOWS) + '<linearGradient id="fd"><stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="1" stop-color="%s" stop-opacity="1"/></linearGradient></defs></svg>' % (BG, BG)


class S:
    def __init__(s, seed, k=1.0):
        s.o, s.r, s.k = [], random.Random(seed), k

    def path(s, d, c=INK, w=1.5, fill='none', op=1):
        s.o.append('<path d="%s" fill="%s"%s%s/>' % (
            d, fill, ' stroke="%s" stroke-width="%.2f"' % (c, w * s.k) if c else '', ' opacity="%.2f"' % op if op < 1 else ''))

    def line(s, x1, y1, x2, y2, c=INK, w=1.5, j=1.0, twice=True):
        r = s.r.uniform
        L = math.hypot(x2 - x1, y2 - y1)
        j = min(j, L / 25)
        d = ''
        for n in range(2 if twice and L > 14 else 1):
            q = [r(-j, j) for _ in range(6)]
            d += 'M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (x1 + q[0], y1 + q[1], (x1 + x2) / 2 + q[2] * 1.6, (y1 + y2) / 2 + q[3] * 1.6, x2 + q[4], y2 + q[5])
        s.path(d, c, w * .8 if twice else w)

    def lines(s, pts, c=INK, w=1.5, close=False):
        p = pts + pts[:1] if close else pts
        for a, b in zip(p, p[1:]):
            s.line(*a, *b, c, w)

    def poly(s, pts, c=INK, w=1.5, fill=BG, op=1):
        if fill:
            s.path('M' + 'L'.join('%.1f %.1f' % p for p in pts) + 'Z', None, 0, fill, op)
        if c:
            s.lines(pts, c, w, True)

    def rect(s, x, y, w, h, c=INK, lw=1.5, fill=BG, op=1):
        s.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], c, lw, fill, op)

    def curve(s, pts, c=INK, w=1.5, fill='none', close=False, j=.6, op=1):
        p = [(x + s.r.uniform(-j, j), y + s.r.uniform(-j, j)) for x, y in pts]
        n = len(p)
        g = (lambda i: p[i % n]) if close else (lambda i: p[max(0, min(n - 1, i))])
        d = 'M%.1f %.1f' % p[0]
        for i in range(n if close else n - 1):
            a, b, e, f = g(i - 1), g(i), g(i + 1), g(i + 2)
            d += 'C%.1f %.1f %.1f %.1f %.1f %.1f' % (b[0] + (e[0] - a[0]) / 6, b[1] + (e[1] - a[1]) / 6, e[0] - (f[0] - b[0]) / 6, e[1] - (f[1] - b[1]) / 6, *e)
        s.path(d, c, w, fill, op)

    def ell(s, x, y, rx, ry=None, c=INK, w=1.5, fill=BG, op=1):
        ry = ry or rx
        n = 12
        s.curve([(x + rx * math.cos(6.2832 * i / n), y + ry * math.sin(6.2832 * i / n)) for i in range(n)], c, w, fill, True, min(.8, rx / 14), op)

    def dot(s, x, y, r, c=INK, op=1):
        s.o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"%s/>' % (x, y, r, c, ' opacity="%.2f"' % op if op < 1 else ''))

    def glow(s, x, y, r, c=WARM, op=.09):
        s.o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="url(#g%s)" opacity="%.2f"/>' % (x, y, r * 1.15, c[1:], min(1, op * 6)))

    def hatch(s, pts, a=45, gap=6, c=FAINT, w=.9):
        t = math.radians(a)
        C, Z = math.cos(t), math.sin(t)
        q = [(x * C + y * Z, -x * Z + y * C) for x, y in pts]
        y, y1, d = min(p[1] for p in q) + gap / 2, max(p[1] for p in q), ''
        while y < y1:
            xs = sorted(a_[0] + (y - a_[1]) * (b[0] - a_[0]) / (b[1] - a_[1]) for a_, b in zip(q, q[1:] + q[:1]) if (a_[1] > y) != (b[1] > y))
            for u, v in zip(xs[::2], xs[1::2]):
                v -= s.r.uniform(0, min(5, (v - u) * .2))
                d += 'M%.1f %.1fL%.1f %.1f' % (u * C - y * Z, u * Z + y * C, v * C - y * Z, v * Z + y * C)
            y += gap * s.r.uniform(.8, 1.2)
        if d:
            s.path(d, c, w)

    def hrect(s, x, y, w, h, a=45, gap=6, c=FAINT, lw=.9):
        s.hatch([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], a, gap, c, lw)

    # ---- things
    def stars(s, n=40, y1=170, x0=0, x1=640):
        for _ in range(n):
            s.dot(s.r.uniform(x0 + 8, x1 - 8), s.r.uniform(10, y1), s.r.choice([.7, .9, 1.4]), DIM)

    def moon(s, x, y, r=20):
        s.glow(x, y, r * 2.2, INK, .03)
        s.ell(x, y, r, c=INK, w=1.2, fill='#34353a')
        s.ell(x - r * .3, y - r * .2, r * .2, c=DIM, w=.8, fill='none')

    def ground(s, y, c=DIM, n=26, x0=0, x1=640):
        s.curve([(x0 + (x1 - x0) * i / 8, y + s.r.uniform(-2, 2)) for i in range(9)], c, 1.4)
        for _ in range(n):
            x, v = s.r.uniform(x0, x1 - 40), s.r.uniform(y + 8, 352)
            s.line(x, v, x + s.r.uniform(14, 46), v + s.r.uniform(-1, 1), FAINT, 1, twice=False)

    def hills(s, y, h, c=DIM, n=7, fill=BG, x0=0, x1=640):
        p = [(x0 + (x1 - x0) * i / n, y - (h * s.r.uniform(.2, 1) if 0 < i < n else h * .3)) for i in range(n + 1)]
        s.curve([(x0, 365)] + p + [(x1, 365)], None, 0, fill)
        s.curve(p, c, 1.3, j=0)

    def mounts(s, y, h, c=DIM, n=5, x0=-20, x1=660):
        p = [(x0, y)]
        w = (x1 - x0) / n
        for i in range(n):
            a = s.r.uniform(.55, 1) * h
            p += [(x0 + w * (i + .5), y - a), (x0 + w * (i + 1), y - a * .25 if i < n - 1 else y)]
        s.poly(p, c, 1.3)
        for i in range(n):
            (a, b), (d, e) = p[1 + 2 * i], p[2 + 2 * i]
            s.hatch([(a, b), (d, e), (a + 8, e)], 60, 8)

    def pine(s, x, y, h, c=DIM):
        s.line(x, y, x, y - h * .2, c, 1.6)
        for i in range(4):
            t = y - h * .14 - i * h * .2
            w = h * (.27 - i * .055)
            s.poly([(x - w, t), (x, t - h * .32), (x + w, t)], c, 1.1)
            s.hatch([(x, t), (x, t - h * .32), (x + w, t)], 70, 5)

    def house(s, x, y, w, h, c=INK, lit=False):
        r = h * .55
        s.poly([(x - w * .06, y - h), (x + w * .5, y - h - r), (x + w * 1.06, y - h)], c)
        s.hatch([(x - w * .06, y - h), (x + w * .5, y - h - r), (x + w * 1.06, y - h)], 20, 6)
        s.rect(x, y - h, w, h, c)
        s.rect(x + w * .4, y - h * .62, w * .2, h * .62, c, 1.2, DARK)
        for q in (.1, .7):
            s.rect(x + w * q, y - h * .66, w * .19, h * .3, c, 1.1, WARM if lit else DARK, .8 if lit else 1)

    def blocks(s, y, hmax, x0=0, x1=640, c=DIM, ruin=False, w=46):
        x = x0
        while x < x1 - 14:
            b, h = min(s.r.uniform(w * .6, w * 1.2), x1 - x), s.r.uniform(.35, 1) * hmax
            top = [(x, y - h), (x + b, y - h)] if not ruin else [(x, y - h), (x + b * .3, y - h - 6), (x + b * .5, y - h + 9), (x + b * .75, y - h + 2), (x + b, y - h + 14)]
            s.poly([(x, y)] + top + [(x + b, y)], c, 1.2)
            s.hrect(x + b * .72, y - h + 14, b * .26, h - 15, 90, 4)
            for v in range(int((h - 16) / 13)):
                for u in range(int(b * .65 / 10)):
                    if s.r.random() < .75:
                        s.rect(x + 5 + u * 10, y - h + 16 + v * 13, 4, 6, FAINT, .8, None)
            x += b + s.r.uniform(1, 7)

    def tower(s, x, y, h, lamp=None, c=INK, detail=True):
        """the giant air station: legs, louvred shaft, three rings of fans, antennas"""
        w = h * .15
        base, ring, top = y - h * .16, y - h * .56, y - h * .94
        if lamp:
            s.glow(x, y - h * .75, h * .3, lamp, .045)
        for e in (-1, 1):
            s.poly([(x + e * w * 1.35, y), (x + e * w * .95, y), (x + e * w * .62, base - h * .05), (x + e * w * .95, base - h * .05)], c, 1.3)
            s.line(x + e * w * .5, top, x + e * w * .5, top - h * .06, c, 1)
        s.poly([(x - w, base), (x - w * .82, ring), (x + w * .82, ring), (x + w, base)], c, 1.4)
        s.hatch([(x + w * .25, base), (x + w * .2, ring), (x + w * .82, ring), (x + w, base)], 0, max(3, h * .018))
        n = 6 if detail else 3
        for i in range(1, n):
            t = base + (ring - base) * i / n
            s.line(x - w * .95, t, x + w * .95, t, c if i % 2 else DIM, 1)
        s.poly([(x - w * .98, ring), (x - w * 1.02, ring - (ring - top) * .7), (x - w * .75, top), (x + w * .75, top), (x + w * 1.02, ring - (ring - top) * .7), (x + w * .98, ring)], c, 1.5)
        rh = (ring - top) / 3
        for k in range(3):
            cy = ring - rh * (k + .5)
            f = 1 if k < 2 else .85
            s.line(x - w * f, cy + rh * .5, x + w * f, cy + rh * .5, c, 1)
            for u, m in ((0, 1), (-.72, .45), (.72, .45)):
                R = rh * .4
                s.ell(x + u * w * f, cy, R * m, R, c, 1.1, DARK)
                if detail:
                    for a in range(6):
                        t = a * 1.047 + k
                        s.line(x + u * w * f, cy, x + u * w * f + R * m * .85 * math.cos(t), cy + R * .85 * math.sin(t), DIM, 1, twice=False)
            if lamp:
                for u in (-.4, .4):
                    s.path('M%.1f %.1fL%.1f %.1f' % (x + u * w, cy - rh * .36, x + u * w, cy + rh * .36), lamp, max(1.6, h * .011))

    def fire(s, x, y, k=1):
        s.glow(x, y - 16 * k, 62 * k)
        for i in range(9):
            t = 3.14 * i / 8
            s.ell(x + 30 * k * math.cos(t), y + 7 * k * math.sin(t), 6 * k, 4.6 * k, INK, 1.2)
        s.line(x - 20 * k, y, x + 14 * k, y - 11 * k, INK, 2)
        s.line(x + 20 * k, y, x - 14 * k, y - 11 * k, INK, 2)
        for a, b, w in ((0, 46, 13), (-9, 30, 8), (10, 27, 8)):
            s.curve([(x + (a - w) * k, y - 8 * k), (x + (a - w * .7) * k, y - b * .5 * k), (x + a * k, y - b * k), (x + (a + w * .5) * k, y - b * .55 * k), (x + (a + w) * k, y - 8 * k)], WARM, 1.6, WARM if a == 0 else 'none', op=.9)
        s.curve([(x - 5 * k, y - 8 * k), (x, y - 26 * k), (x + 6 * k, y - 8 * k)], DARK, 1.2)

    def lantern(s, x, y, k=1):
        s.glow(x, y - 22 * k, 60 * k)
        s.rect(x - 12 * k, y - 6 * k, 24 * k, 6 * k)
        s.curve([(x - 9 * k, y - 6 * k), (x - 13 * k, y - 20 * k), (x - 8 * k, y - 34 * k), (x + 8 * k, y - 34 * k), (x + 13 * k, y - 20 * k), (x + 9 * k, y - 6 * k)], INK, 1.4, BG)
        s.curve([(x - 4 * k, y - 8 * k), (x, y - 26 * k), (x + 4 * k, y - 8 * k)], WARM, 1.4, WARM)
        s.rect(x - 8 * k, y - 41 * k, 16 * k, 7 * k)
        s.curve([(x - 12 * k, y - 30 * k), (x - 10 * k, y - 54 * k), (x + 10 * k, y - 54 * k), (x + 12 * k, y - 30 * k)], INK, 1.2)

    def lamp(s, x, y0, y, k=1):
        s.line(x, y0, x, y - 14 * k, INK, 1.2)
        s.glow(x, y + 6, 70 * k)
        s.poly([(x - 22 * k, y), (x - 7 * k, y - 15 * k), (x + 7 * k, y - 15 * k), (x + 22 * k, y)])
        s.ell(x, y + 2, 7 * k, 5 * k, WARM, 1.2, WARM)

    def chair(s, x, y, k=1):  # the red folding chair of the film
        c = RED
        for e in (-1, 1):
            s.line(x + e * 25 * k, y - 104 * k, x + e * 31 * k, y, c, 2.6)
            s.line(x + e * 25 * k, y - 46 * k, x + e * 36 * k, y + 5 * k, c, 2.2)
        s.line(x - 31 * k, y - 16 * k, x + 31 * k, y - 16 * k, c, 2)
        s.poly([(x - 30 * k, y - 108 * k), (x + 30 * k, y - 108 * k), (x + 29 * k, y - 80 * k), (x - 29 * k, y - 80 * k)], c, 2.2, '#4a2620')
        s.hrect(x - 26 * k, y - 105 * k, 52 * k, 22 * k, 45, 6 * k, '#7d3a2d')
        for e in (-1, 1):
            for v in (-101, -87):
                s.dot(x + e * 24 * k, y + v * k, 1.6 * k, c)
        for i in range(4):
            t, w = -52 + i * 5, 26 + i * 3
            s.poly([(x - w * k, y + t * k), (x + w * k, y + t * k), (x + (w + 1) * k, y + (t + 4) * k), (x - (w + 1) * k, y + (t + 4) * k)], c, 1.6, '#4a2620')

    def radio(s, x, y, k=1, on=True):
        s.line(x + 40 * k, y - 50 * k, x + 66 * k, y - 104 * k, INK, 1.4)
        if on:
            s.glow(x + 24 * k, y - 32 * k, 46 * k)
        s.poly([(x - 54 * k, y), (x - 54 * k, y - 46 * k), (x - 48 * k, y - 52 * k), (x + 50 * k, y - 52 * k), (x + 55 * k, y - 46 * k), (x + 55 * k, y)], INK, 1.8)
        s.ell(x - 26 * k, y - 26 * k, 19 * k, c=INK)
        for i in range(-2, 3):
            z = 18 * math.cos(i * .5)
            s.line(x - (26 + z) * k, y - (26 - i * 7) * k, x - (26 - z) * k, y - (26 - i * 7) * k, DIM, 1)
        s.rect(x + 3 * k, y - 44 * k, 44 * k, 17 * k, WARM if on else DIM, 1.4, '#4a3517' if on else DARK)
        for i in range(8):
            s.line(x + (7 + i * 5) * k, y - 40 * k, x + (7 + i * 5) * k, y - (35 if i % 2 else 32) * k, WARM if on else DIM, .9, twice=False)
        for a in (13, 37):
            s.ell(x + a * k, y - 12 * k, 6 * k, c=INK, w=1.2)

    def waves(s, x, y, k=1, c=WARM, n=3):
        for i in range(1, n + 1):
            R = 13 * i * k
            s.curve([(x + R * math.cos(t), y - R * math.sin(t)) for t in (-.6, -.2, .2, .6)], c, 1.3)

    def book(s, x, y, k=1, open_=True, kind='text'):
        if not open_:
            s.poly([(x - 34 * k, y), (x + 26 * k, y + 5 * k), (x + 38 * k, y - 26 * k), (x - 18 * k, y - 30 * k)], INK, 1.6)
            s.poly([(x - 34 * k, y), (x + 26 * k, y + 5 * k), (x + 26 * k, y + 14 * k), (x - 34 * k, y + 9 * k)], INK, 1.4)
            s.line(x + 26 * k, y + 14 * k, x + 38 * k, y - 17 * k), s.line(x + 38 * k, y - 26 * k, x + 38 * k, y - 17 * k)
            s.line(x - 8 * k, y - 30 * k, x - 23 * k, y + 1 * k, RED, 1.6)
            return
        for e in (-1, 1):
            q = [(x, y), (x + e * 20 * k, y - 7 * k), (x + e * 62 * k, y - 2 * k), (x + e * 70 * k, y - 62 * k), (x + e * 24 * k, y - 68 * k), (x, y - 60 * k)]
            s.poly(q, INK, 1.6)
            for i in range(7):
                yy = y - (15 + i * 7) * k
                a, b = (12, 60) if kind == 'text' else s.r.choice(((12, 34), (12, 52), (30, 60)))
                s.line(x + e * a * k, yy, x + e * b * k, yy + 2 * k, WARM if kind == 'name' and i == 3 and e > 0 else DIM, 1.1, .7)

    def vial(s, x, y, k=1, c=RED):
        s.poly([(x - 4 * k, y - 34 * k), (x - 4 * k, y - 4 * k), (x, y), (x + 4 * k, y - 4 * k), (x + 4 * k, y - 34 * k)], INK, 1.3)
        s.poly([(x - 3 * k, y - 20 * k), (x - 3 * k, y - 5 * k), (x, y - 2 * k), (x + 3 * k, y - 5 * k), (x + 3 * k, y - 20 * k)], None, 0, c)
        s.rect(x - 6 * k, y - 40 * k, 12 * k, 7 * k, INK, 1.2)

    def table(s, y, x0=60, x1=580, legs=True):
        s.poly([(x0, y), (x1, y), (x1 + 24, y + 16), (x0 - 24, y + 16)], INK, 1.7)
        s.poly([(x0 - 24, y + 16), (x1 + 24, y + 16), (x1 + 24, y + 25), (x0 - 24, y + 25)], INK, 1.4)
        if legs:
            for x in (x0 - 10, x1 - 2):
                s.rect(x, y + 25, 11, 340 - y, DIM, 1.3)

    def cup(s, x, y, k=1, steam=False):
        s.ell(x + 16 * k, y - 13 * k, 7 * k, 8 * k, INK, 1.4, 'none')
        s.poly([(x - 14 * k, y - 26 * k), (x - 11 * k, y), (x + 11 * k, y), (x + 14 * k, y - 26 * k)], INK, 1.6)
        s.ell(x, y - 26 * k, 14 * k, 4 * k, INK, 1.4, DARK)
        if steam:
            for a in (-5, 5):
                s.curve([(x + a * k, y - 34 * k), (x + (a + 4) * k, y - 43 * k), (x + (a - 3) * k, y - 52 * k), (x + (a + 2) * k, y - 62 * k)], DIM, 1.1)

    def tent(s, x, y, w, h, c=INK, lit=False):
        s.poly([(x, y), (x + w * .42, y - h), (x + w, y - h * .92), (x + w * 1.3, y)], c, 1.5)
        s.hatch([(x + w * .84, y), (x + w * .42, y - h), (x + w, y - h * .92), (x + w * 1.3, y)], 60, 8)
        s.poly([(x + w * .28, y), (x + w * .42, y - h * .8), (x + w * .56, y)], c, 1.3, WARM if lit else DARK, .75 if lit else 1)
        s.line(x + w * .84, y, x + w * .42, y - h, c, 1.4)

    def tablemap(s, x, y, k=1, mark=True):
        s.poly([(x - 80 * k, y), (x + 76 * k, y + 6 * k), (x + 92 * k, y - 62 * k), (x - 62 * k, y - 66 * k)], INK, 1.6)
        for f in (-.28, .27):
            s.line(x + f * 160 * k, y + 3 * k, x + (f * 158 + 15) * k, y - 64 * k, FAINT, 1)
        s.curve([(x - 58 * k, y - 60 * k), (x - 30 * k, y - 40 * k), (x + 6 * k, y - 36 * k), (x + 34 * k, y - 14 * k), (x + 66 * k, y - 4 * k)], DIM, 1.6)
        for a, b in ((-50, -20), (-32, -14), (-14, -56), (10, -54), (52, -48), (62, -34)):
            s.rect(x + a * k, y + b * k, 11 * k, 7 * k, DIM, 1, None)
        if mark:
            s.line(x + 14 * k, y - 34 * k, x + 32 * k, y - 18 * k, RED, 3), s.line(x + 32 * k, y - 35 * k, x + 13 * k, y - 17 * k, RED, 3)

    def car(s, x, y, k=1, wreck=False, c=INK):
        s.poly([(x, y), (x, y - 20 * k), (x + 26 * k, y - 24 * k), (x + 42 * k, y - 44 * k), (x + 86 * k, y - 44 * k), (x + 102 * k, y - 24 * k), (x + 134 * k, y - 19 * k), (x + 134 * k, y)], c, 1.6)
        s.poly([(x + 32 * k, y - 25 * k), (x + 45 * k, y - 39 * k), (x + 62 * k, y - 39 * k), (x + 62 * k, y - 25 * k)], c, 1.1, DARK)
        s.poly([(x + 67 * k, y - 25 * k), (x + 67 * k, y - 39 * k), (x + 83 * k, y - 39 * k), (x + 94 * k, y - 25 * k)], c, 1.1, DARK)
        for a in (28, 106):
            s.ell(x + a * k, y + (3 if wreck else 0) * k, 13 * k, (9 if wreck else 13) * k, c, 1.6, DARK)
        if wreck:
            s.hrect(x + 4 * k, y - 18 * k, 126 * k, 14 * k, 30, 7)

    def truck(s, x, y, k=1):
        s.poly([(x, y), (x, y - 34 * k), (x + 74 * k, y - 34 * k), (x + 74 * k, y)], INK, 1.6)
        s.hrect(x + 4 * k, y - 31 * k, 66 * k, 26 * k, 90, 9 * k)
        s.poly([(x + 74 * k, y), (x + 74 * k, y - 62 * k), (x + 104 * k, y - 62 * k), (x + 118 * k, y - 34 * k), (x + 146 * k, y - 30 * k), (x + 146 * k, y)], INK, 1.6)
        s.poly([(x + 82 * k, y - 36 * k), (x + 82 * k, y - 55 * k), (x + 100 * k, y - 55 * k), (x + 109 * k, y - 36 * k)], INK, 1.1, DARK)
        for a in (30, 122):
            s.ell(x + a * k, y, 14 * k, c=INK, fill=DARK), s.ell(x + a * k, y, 5 * k, c=DIM)

    def watchtower(s, x, y, h, c=INK, lit=False):
        w = h * .16
        for e in (-1, 1):
            s.line(x + e * w * 1.3, y, x + e * w * .8, y - h * .66, c, 1.4)
        for i in range(3):
            a, b = y - h * .22 * i, y - h * .22 * (i + 1)
            s.line(x - w * (1.3 - .17 * i), a, x + w * (1.13 - .17 * i), b, DIM, 1)
        s.rect(x - w * 1.25, y - h * .86, w * 2.5, h * .2, c, 1.4)
        if lit:
            s.glow(x, y - h * .8, h * .22)
            s.rect(x - w * .8, y - h * .83, w * 1.6, h * .08, WARM, 1, WARM)
        s.poly([(x - w * 1.6, y - h * .88), (x, y - h * 1.02), (x + w * 1.6, y - h * .88)], c, 1.4)

    def fence(s, y, h, x0=0, x1=640, step=34, c=DIM, wire=True):
        x = x0
        while x <= x1:
            s.line(x, y, x, y - h, c, 1.6)
            x += step
        for i in range(3):
            s.line(x0, y - h * (.3 + .3 * i), x1, y - h * (.3 + .3 * i), c, 1)

    def gate(s, x, y, w, h, gap=0, chain=False, c=INK):
        s.rect(x - 26, y - h - 14, 26, h + 14, c, 1.7), s.hrect(x - 26, y - h - 14, 26, h + 14, 45, 6)
        s.rect(x + w, y - h - 14, 26, h + 14, c, 1.7), s.hrect(x + w, y - h - 14, 26, h + 14, 45, 6)
        half = w / 2
        for e in (0, 1):
            if gap:  # the leaves stand open, drawn in perspective
                a = x if e == 0 else x + w
                b = a + (half * .42 if e == 0 else -half * .42)
                q = [(a, y - h), (b, y - h - 16), (b, y + 20), (a, y)]
            else:
                a, b = (x, x + half - 1) if e == 0 else (x + w, x + half + 1)
                q = [(a, y - h), (b, y - h), (b, y), (a, y)]
            s.poly(q, c, 1.9, BG)
            n = 8
            for i in range(1, n):
                f = i / n
                s.line(a + (b - a) * f, q[0][1] + (q[1][1] - q[0][1]) * f, a + (b - a) * f, q[3][1] + (q[2][1] - q[3][1]) * f, c, 1.7)
            for f in (.33, .66):
                s.line(a, y - h * f, b, q[2][1] - (q[2][1] - q[1][1]) * f, c, 1.7)
        if chain:
            s.chain([(x + w * .1, y - h * .60), (x + w * .28, y - h * .50), (x + half, y - h * .47), (x + w * .72, y - h * .50), (x + w * .9, y - h * .60)], h * .034)
            s.chain([(x + half, y - h * .40), (x + half + 4, y - h * .16)], h * .034)
            s.rect(x + half - h * .055, y - h * .47, h * .11, h * .11, WARM, 1.9, '#3a2a14')

    def chain(s, pts, r=6, c=WARM):
        L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
        n = max(2, int(sum(L) / (r * 2.1)))
        for i in range(n + 1):
            d = sum(L) * i / n
            for (a, b), l in zip(zip(pts, pts[1:]), L):
                if d <= l + 1e-6:
                    break
                d -= l
            f = d / l
            x, y, t = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, math.atan2(b[1] - a[1], b[0] - a[0])
            m = .75 if i % 2 else .3
            q = [(r * 1.5 * math.cos(u), r * m * math.sin(u)) for u in [k * .7854 for k in range(8)]]
            s.curve([(x + p * math.cos(t) - v * math.sin(t), y + p * math.sin(t) + v * math.cos(t)) for p, v in q], c, max(1.4, r * .3), 'none', True, .2)

    def tree(s, x, y, h, c=INK):
        def br(x, y, a, l, w, n):
            x2, y2 = x + l * math.cos(a), y - l * math.sin(a)
            m = ((x + x2) / 2 + s.r.uniform(-.08, .08) * l, (y + y2) / 2)
            s.curve([(x, y), m, (x2, y2)], c, w)
            if n:
                for t in (.45, -.5) if n < 5 else (.6, -.55, .05):
                    br(x2, y2, a + t + s.r.uniform(-.15, .15), l * s.r.uniform(.6, .78), max(1, w * .62), n - 1)
        br(x, y, 1.57, h * .33, h * .045, 5)

    def bed(s, x, y, k=1, c=INK):
        s.poly([(x, y), (x, y - 34 * k), (x + 8 * k, y - 34 * k), (x + 8 * k, y)], c, 1.4)
        s.poly([(x + 8 * k, y - 8 * k), (x + 8 * k, y - 20 * k), (x + 92 * k, y - 20 * k), (x + 92 * k, y - 8 * k)], c, 1.5)
        s.curve([(x + 10 * k, y - 20 * k), (x + 12 * k, y - 30 * k), (x + 28 * k, y - 30 * k), (x + 31 * k, y - 20 * k)], c, 1.3, BG)
        s.hrect(x + 40 * k, y - 19 * k, 50 * k, 10 * k, 45, 6 * k)
        s.line(x + 92 * k, y - 26 * k, x + 92 * k, y, c, 1.6), s.line(x + 4 * k, y, x + 4 * k, y + 3 * k, c)

    def window(s, x, y, w, h, c=INK, fill=DARK):
        s.rect(x - 5, y - 5, w + 10, h + 10, c, 1.5), s.rect(x, y, w, h, c, 1.4, fill)

    def bars(s, x, y, w, h):
        s.line(x + w / 2, y, x + w / 2, y + h, INK, 1.7), s.line(x, y + h * .45, x + w, y + h * .45, INK, 1.7)
        s.rect(x, y, w, h, INK, 1.4, None)

    def room(s, y=262, x=0):
        s.line(0, y, 640, y, DIM, 1.5)
        for i in range(-3, 13):
            s.line(320 + (i * 64 - 320) * .8, y, 320 + (i * 64 - 320) * 1.9, 360, FAINT, .9, twice=False)

    def truckbox(s, x, y, w, h, c=INK):
        s.rect(x, y - h, w, h, c, 1.5)
        for i in range(1, 4):
            s.line(x, y - h * i / 4, x + w, y - h * i / 4, DIM, 1)

    def flower(s, x, y, k=1):
        c = '#8fb7e8'
        s.glow(x, y - 60 * k, 60 * k, c, .07)
        s.curve([(x, y), (x + 4 * k, y - 30 * k), (x - 2 * k, y - 62 * k)], GREEN, 2)
        for e in (-1, 1):
            s.curve([(x + 2 * k, y - 14 * k), (x + e * 20 * k, y - 30 * k), (x + e * 30 * k, y - 26 * k), (x + e * 14 * k, y - 14 * k)], GREEN, 1.4, BG, True)
        for a in range(5):
            t = 1.57 + (a - 2) * .62
            px, py = x - 2 * k, y - 62 * k
            u, v = math.cos(t), -math.sin(t)
            s.curve([(px, py), (px + 14 * k * u - 6 * k * v, py + 14 * k * v + 6 * k * u), (px + 32 * k * u, py + 32 * k * v), (px + 14 * k * u + 6 * k * v, py + 14 * k * v - 6 * k * u)], c, 1.6, '#22303f', True)
        s.dot(x - 2 * k, y - 62 * k, 3.5 * k, INK)

    def arrow(s, x1, y1, x2, y2, feather=True, broken=False):
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        u, v = dx / L, dy / L
        P = lambda d, e=0: (x1 + u * d - v * e, y1 + v * d + u * e)
        if broken:
            m = L * .56
            s.line(*P(0), *P(m), INK, 2.6)
            s.line(*P(m), *P(m + 5, 6), INK, 1.4), s.line(*P(m), *P(m + 8, -2), INK, 1.4)
            q = lambda d, e=0: (P(d, e)[0] + 14, P(d, e)[1] + 26)
            s.line(*q(m + 14), *q(L), INK, 2.6), s.poly([q(L, -8), q(L + 22), q(L, 8)], INK, 1.6)
        else:
            s.line(*P(0), *P(L), INK, 2.6), s.poly([P(L, -7), P(L + 20), P(L, 7)], INK, 1.6)
        if feather:
            for e in (-1, 1):
                s.poly([P(0, e * 2), P(-8, e * 15), P(44, e * 15), P(60, e * 2)], INK, 1.4, '#08080a')
                for i in range(5):
                    s.line(*P(8 + i * 9, e * 2), *P(i * 9, e * 14), DIM, .9, twice=False)

    def bag(s, x, y, k=1):
        s.curve([(x - 12 * k, y - 36 * k), (x - 8 * k, y - 52 * k), (x + 8 * k, y - 52 * k), (x + 12 * k, y - 36 * k)], INK, 1.8)
        s.poly([(x - 36 * k, y), (x - 34 * k, y - 34 * k), (x - 28 * k, y - 38 * k), (x + 28 * k, y - 38 * k), (x + 34 * k, y - 34 * k), (x + 36 * k, y)], INK, 1.7)
        s.line(x - 35 * k, y - 26 * k, x + 35 * k, y - 26 * k, DIM)
        s.heart(x, y - 9 * k, .7 * k)

    def heart(s, x, y, k=1, c=RED):
        s.path('M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1fZ' % (x, y + 6 * k, x - 20 * k, y - 8 * k, x - 9 * k, y - 20 * k, x, y - 9 * k, x + 9 * k, y - 20 * k, x + 20 * k, y - 8 * k, x, y + 6 * k), c, 1.6)
        s.lines([(x - 22 * k, y - 4 * k), (x - 7 * k, y - 4 * k), (x - 3 * k, y - 12 * k), (x + 2 * k, y + 1 * k), (x + 5 * k, y - 4 * k), (x + 22 * k, y - 4 * k)], c, 1.2)

    def chip(s, x, y, k=1, c=WARM):
        s.glow(x, y, 30 * k, c)
        s.rect(x - 12 * k, y - 9 * k, 24 * k, 18 * k, c, 1.8, '#3a2a14')
        s.rect(x - 5 * k, y - 4 * k, 10 * k, 8 * k, c, 1.2, None)
        for i in range(4):
            for e in (-1, 1):
                s.line(x + (-9 + i * 6) * k, y + e * 9 * k, x + (-9 + i * 6) * k, y + e * 14 * k, c, 1.2, twice=False)

    def drive(s, x, y, k=1):
        s.glow(x, y, 40 * k)
        s.rect(x - 24 * k, y - 9 * k, 36 * k, 18 * k, WARM, 1.8, '#0b0b0d')
        s.rect(x + 12 * k, y - 6 * k, 15 * k, 12 * k, INK, 1.5)
        s.dot(x - 15 * k, y, 2.4 * k, RED)

    def key(s, x, y, k=1, c=WARM):
        s.ell(x, y, 11 * k, c=c, w=2.2, fill='none')
        s.line(x + 11 * k, y, x + 48 * k, y, c, 2.6)
        for a in (36, 45):
            s.line(x + a * k, y, x + a * k, y + 10 * k, c, 2.4)

    def globe(s, x, y, k=1):
        s.ell(x, y - 42 * k, 26 * k, c=INK, w=1.7)
        for e in (.35, .75):
            s.ell(x, y - 42 * k, 26 * k * e, 26 * k, DIM, .9, 'none')
        s.line(x - 26 * k, y - 42 * k, x + 26 * k, y - 42 * k, DIM, 1)
        s.curve([(x - 14 * k, y - 60 * k), (x - 2 * k, y - 54 * k), (x - 8 * k, y - 40 * k), (x - 16 * k, y - 46 * k)], DIM, 1.2, '#33343a', True)
        s.curve([(x + 14 * k, y - 72 * k), (x + 33 * k, y - 44 * k), (x + 12 * k, y - 12 * k), (x, y - 10 * k)], INK, 1.8)
        s.poly([(x - 16 * k, y), (x - 5 * k, y - 10 * k), (x + 5 * k, y - 10 * k), (x + 16 * k, y)], INK, 1.6)

    def citadel(s, x, y, w, h, lit=True, gap=0):
        s.blocks(y - h * .3, h * .7, x + w * .2, x + w * .82, INK, w=34)
        if lit:
            for _ in range(14):
                s.rect(x + w * s.r.uniform(.22, .76), y - h * s.r.uniform(.35, .6), 4, 5, WARM, .8, WARM)
        s.rect(x, y - h * .36, w, h * .36, INK, 1.7)
        n = int(w / 42)
        for i in range(1, n):
            s.line(x + w * i / n, y - h * .36, x + w * i / n, y, DIM, 1.1)
        s.line(x, y - h * .18, x + w, y - h * .18, DIM, 1.1)
        s.hrect(x + w * .66, y - h * .36, w * .34, h * .36, 90, 7)
        for i in range(int(w / 12)):
            s.ell(x + 6 + i * 12, y - h * .36 - 6, 6, 6, DIM, .9, 'none')

    def armoured(s, x, y, w, h, glow=False):
        if glow:
            for i in range(5):
                q = 8 + i * 9
                s.rect(x - q, y - h - q, w + 2 * q, h + q, None, 0, WARM, .1)
            s.rect(x - 5, y - h - 5, w + 10, h + 5, WARM, 3, WARM)
        s.rect(x, y - h, w, h, INK, 2)
        s.line(x + w / 2, y - h, x + w / 2, y, WARM if glow else INK, 3 if glow else 2)
        for e in (0, 1):
            a = x + e * w / 2
            s.rect(a + w * .06, y - h * .93, w * .38, h * .36, DIM, 1.4, None), s.rect(a + w * .06, y - h * .46, w * .38, h * .38, DIM, 1.4, None)
            s.hrect(a + w * .06, y - h * .46, w * .38, h * .38, 45, 9)
        s.ell(x + w / 2, y - h * .5, w * .12, c=INK, w=2)
        for t in range(4):
            u = t * .785
            s.line(x + w / 2 - w * .12 * math.cos(u), y - h * .5 - w * .12 * math.sin(u), x + w / 2 + w * .12 * math.cos(u), y - h * .5 + w * .12 * math.sin(u), INK, 1.4)

    def marks16(s, x, y, w, h, red=1, frame=True):
        if frame:
            s.rect(x, y, w, h, INK, 1.8, DARK)
        for i in range(16):
            c = RED if i >= 16 - red else GREEN
            a, b = x + w * (.1 + (i % 8) * .114), y + h * (.44 if i < 8 else .88)
            g = h * .3
            s.poly([(a - g * .13, b), (a - g * .1, b - g * .5), (a - g * .2, b - g * .6), (a - g * .2, b - g), (a + g * .2, b - g), (a + g * .2, b - g * .6), (a + g * .1, b - g * .5), (a + g * .13, b)], c, 1.4, c, .9)

    def column(s, x, y0, y1, w=120):
        s.rect(x - w / 2, y0, w, y1 - y0, INK, 1.8)
        for r_ in range(3):
            for q in range(2):
                a, b = x - w * .43 + q * w * .45, y0 + 14 + r_ * (y1 - y0) * .27
                s.rect(a, b, w * .4, (y1 - y0) * .2, INK, 1.3, DARK)
                for i in range(4):
                    s.line(a + 5, b + 7 + i * 8, a + 5 + s.r.uniform(.3, .85) * w * .3, b + 7 + i * 8, RED if r_ == 1 and q else GREEN, 1.4, twice=False)

    def lcrate(s, x, y, w, h):
        s.rect(x, y - h, w, h, INK, 1.6)
        s.rect(x + 6, y - h + 6, w - 12, h - 12, DIM, 1.2, None)
        s.line(x + 6, y - 6, x + w - 6, y - h + 6, DIM, 1.4)

    def rain(s, x, y, w, h, n=34):
        for _ in range(n):
            a, b = x + s.r.uniform(6, w - 4), y + s.r.uniform(2, h - 16)
            s.line(a, b, a - 4, b + 13, DIM, 1, twice=False)

    def recorder(s, x, y, k=1):
        s.rect(x - 38 * k, y - 48 * k, 76 * k, 48 * k, INK, 1.8)
        s.rect(x - 28 * k, y - 41 * k, 56 * k, 25 * k, INK, 1.3, DARK)
        for e in (-1, 1):
            s.ell(x + e * 14 * k, y - 28 * k, 8 * k, c=WARM, w=1.6)
            for t in range(3):
                s.line(x + e * 14 * k, y - 28 * k, x + e * 14 * k + 6 * k * math.cos(t * 2.1), y - 28 * k + 6 * k * math.sin(t * 2.1), WARM, 1.1, twice=False)
        for i in range(5):
            s.rect(x + (-27 + i * 11.5) * k, y - 11 * k, 9 * k, 6 * k, RED if i == 0 else DIM, 1.1)

    def hammer(s, x, y, k=1, a=-25):
        t = math.radians(a)
        P = lambda u, v: (x + (u * math.cos(t) - v * math.sin(t)) * k, y + (u * math.sin(t) + v * math.cos(t)) * k)
        s.poly([P(0, -4), P(86, -3), P(86, 5), P(0, 5)], WARM, 1.6)
        s.poly([P(84, -22), P(106, -22), P(106, 18), P(98, 26), P(92, 18), P(84, 18)], INK, 1.8)


def split(s):
    s.rect(316, -6, 8, 372, None, 0, '#0c0d0e')


SC = {}


def sc(*names):
    def f(g):
        for n in names:
            SC[n] = g
        return g
    return f


@sc('P0-08')
def _(s):
    s.curve([(452, 190), (440, 130), (470, 95), (420, 66), (470, 34), (520, 6), (600, -10), (660, 20), (640, 90), (560, 110), (540, 150), (548, 190)], DIM, 1.8, '#2b2b2d', True)
    for a, b, r in ((500, 60, 34), (560, 40, 30), (500, 118, 22), (606, 66, 26), (520, 158, 16)):
        s.curve([(a + r * math.cos(t * .8), b + r * .7 * math.sin(t * .8)) for t in range(6)], DIM, 1.4)
    s.hatch([(452, 190), (440, 130), (480, 90), (560, 100), (548, 190)], 60, 7)
    s.mounts(196, 40, FAINT)
    for x, h in ((70, 150), (170, 190), (300, 230), (440, 170), (570, 140)):
        s.tower(x, 262, h, GREEN, detail=h > 180)
    s.blocks(300, 60, 0, 640)
    s.blocks(366, 66, 0, 640, INK)


# (2026-12-26) "but life refused to end": the three rooms of N49, N50, N51, until the film pictures are there. Places and things only.
def sealed(s, x, y, w, h, boards=3):
    """a window shut for the year: plastic sheet, tape round it, boards across"""
    s.window(x, y, w, h, INK, '#232a33')
    for i in range(4):
        s.line(x + 6 + i * w / 4, y + 4, x + 2 + i * w / 4, y + h - 4, FAINT, .9, twice=False)
    s.rect(x - 9, y - 9, w + 18, h + 18, DIM, 1.1, None)
    for i in range(boards):
        yy = y + h * (i + .5) / boards - 7 + (i % 2) * 5
        s.poly([(x - 14, yy), (x + w + 14, yy + 4 - i * 3), (x + w + 14, yy + 17 - i * 3), (x - 14, yy + 13)], INK, 1.4, BG)
        s.dot(x - 6, yy + 6, 1.4, DIM), s.dot(x + w + 6, yy + 9 - i * 3, 1.4, DIM)


def candle(s, x, y, k=1):
    s.glow(x, y - 26 * k, 34 * k)
    s.rect(x - 4 * k, y - 20 * k, 8 * k, 20 * k, INK, 1.2)
    s.curve([(x - 3 * k, y - 21 * k), (x, y - 34 * k), (x + 3 * k, y - 21 * k)], WARM, 1.2, WARM)


@sc('P0-03a')
def _(s):
    s.room(266)
    sealed(s, 420, 60, 120, 130)
    s.bed(120, 262, 2.6)
    s.line(250, 196, 250, 150, INK, 1.4), s.ell(250, 143, 9, 11, DIM, 1.3, 'none')        # the mask on the bed rail
    s.line(244, 152, 256, 152, DIM, 1.1)
    s.rect(52, 206, 56, 58, INK, 1.5), s.line(52, 232, 108, 232, DIM, 1.1)                  # nightstand, lamp, gauze
    s.lantern(80, 206, 1.0)
    s.ell(100, 202, 7, 4, INK, 1.2, BG), s.rect(93, 196, 14, 6, INK, 1.1)
    s.ell(360, 250, 24, 7, INK, 1.5, BG), s.line(360, 257, 360, 292, INK, 1.6), s.line(344, 296, 376, 296, INK, 1.6)   # her round seat
    s.line(590, 266, 590, 96, DIM, 1.3), s.line(578, 100, 602, 100, DIM, 1.3)              # drip stand, unused
    s.rect(300, 96, 40, 30, DIM, 1.1, None), s.heart(320, 112, .55)                         # a child's drawing


@sc('P0-03b')
def _(s):
    s.room(262)
    sealed(s, 70, 56, 110, 120)
    s.line(300, 268, 330, 86, INK, 2), s.line(450, 268, 420, 86, INK, 2), s.line(375, 250, 375, 96, DIM, 1.4)      # easel
    s.rect(296, 82, 158, 112, INK, 1.8, DARK)
    s.line(310, 98, 372, 98, INK, 1.2), s.line(310, 122, 420, 122, DIM, 1.1), s.line(310, 142, 400, 142, DIM, 1.1), s.line(310, 162, 350, 162, INK, 1.2)
    s.line(300, 198, 450, 198, INK, 1.6)
    s.lantern(500, 206, 1.1), s.rect(476, 206, 50, 60, DIM, 1.2, None)
    for x, y in ((150, 300), (360, 316)):                                                  # two benches
        s.poly([(x, y), (x + 170, y), (x + 182, y + 12), (x - 12, y + 12)], INK, 1.6)
        s.line(x + 4, y + 12, x + 4, y + 44, INK, 1.5), s.line(x + 166, y + 12, x + 166, y + 44, INK, 1.5)
    s.lantern(300, 348, .9)
    for i in range(5):                                                                     # five small masks on hooks by the door
        s.line(566 + i * 14, 120, 566 + i * 14, 132, DIM, 1), s.ell(566 + i * 14, 140, 5, 7, DIM, 1.1, 'none')
    s.line(556, 116, 632, 116, DIM, 1.2)


@sc('P0-03c')
def _(s):
    s.room(258)
    sealed(s, 150, 50, 100, 120), sealed(s, 380, 50, 100, 120)
    for x in (140, 176, 250, 372, 430, 492):
        candle(s, x, 184, .8)
    s.table(232, 500, 600, True)                                                           # the wind-up record player
    s.poly([(516, 232), (516, 208), (588, 208), (588, 232)], INK, 1.6)
    s.poly([(516, 208), (524, 160), (596, 160), (588, 208)], INK, 1.5, BG)
    s.ell(552, 214, 30, 8, INK, 1.4, DARK), s.ell(552, 214, 9, 3, WARM, 1, 'none'), s.line(552, 214, 584, 198, INK, 1.6)
    s.line(588, 222, 606, 222, INK, 1.6), s.line(606, 222, 606, 212, INK, 1.6)
    candle(s, 506, 232, .9)
    for x in (40, 96):                                                                     # two chairs seat to seat, a coat over the sleeper
        s.line(x, 330, x, 262, INK, 1.6), s.line(x + 50, 330, x + 50, 296, INK, 1.5), s.line(x, 296, x + 50, 296, INK, 1.6)
    s.curve([(36, 296), (60, 268), (110, 262), (150, 284), (152, 298)], INK, 1.6, '#26272b')
    s.hatch([(44, 294), (64, 272), (110, 266), (146, 286), (146, 296)], 40, 6)
    for i in range(9):                                                                     # the cleared floor, steps of a slow turn
        a = i * .7
        s.dot(330 + 52 * math.cos(a), 318 + 16 * math.sin(a), 1.6, FAINT)
    candle(s, 250, 346, .9), candle(s, 420, 350, .9)


@sc('P2-02')
def _(s):
    s.ground(268)
    for x in (300, 400, 500, 590):
        s.line(x, 280, x, 130 if x != 590 else 150, INK, 3)
    s.line(290, 132, 606, 132, INK, 2.6), s.line(300, 200, 500, 200, DIM, 2)
    for i in range(3):
        s.rect(402, 262 - i * 20, 186, 18, INK, 1.4)
    for i in range(5):
        s.line(300 + i * 74, 132, 330 + i * 60, 84, INK, 1.8)
    s.line(326, 84, 576, 84, INK, 2)
    s.fire(150, 292, 1.35), s.lcrate(330, 330, 70, 40), s.hammer(424, 326, 1.1, -14)


@sc('P2-03')
def _(s):
    s.rect(120, 20, 400, 270, INK, 1.8), s.hrect(120, 20, 400, 40, 0, 6)
    s.rect(210, 80, 220, 210, INK, 2.2, DARK)
    for i in range(1, 6):
        s.line(210, 80 + i * 35, 430, 80 + i * 35, DIM, 1.6)
    for x in (165, 475):
        s.ell(x, 150, 34, c=INK, fill=DARK)
        for a in range(6):
            s.line(x, 150, x + 28 * math.cos(a * 1.05), 150 + 28 * math.sin(a * 1.05), DIM, 1.2)
        s.hrect(x - 38, 200, 76, 84, 0, 8)
    s.dot(320, 66, 5, RED), s.glow(320, 66, 26, RED)
    s.ground(290), s.lcrate(270, 346, 120, 44)
    s.glow(330, 280, 80)
    q = lambda x, y: (330 + (x - 320) * 2, 292 + (y - 296) * 2)
    s.poly([q(*p) for p in ((288, 288), (288, 276), (352, 274), (354, 284), (322, 287), (316, 301), (302, 301), (306, 288))], WARM, 2.4, DARK)
    s.ell(*q(325, 291), 12, 9, WARM, 1.8, 'none')


@sc('P2-05')
def _(s):
    s.stars(30, 110), s.tower(490, 250, 235, GREEN), s.ground(262)
    s.house(60, 262, 190, 92, lit=True), s.rect(120, 128, 68, 34, INK, 1.4), s.heart(154, 149, 1.1)
    s.fire(330, 316, 1.5)
    for x in (222, 256, 416, 452):
        s.curve([(x - 16, 326), (x - 10, 340), (x + 10, 340), (x + 16, 326)], INK, 1.6, BG), s.ell(x, 326, 16, 4.5, INK, 1.4, DARK)


@sc('P2-06')
def _(s):
    s.stars(34, 130), s.ground(276), s.lcrate(110, 326, 130, 74), s.radio(176, 251, 1.35), s.fire(460, 318, 1.9)
    for x, y in ((290, 150), (326, 122), (370, 96)):
        s.ell(x, y, 6, 4.4, WARM, 1.4, WARM), s.line(x + 6, y, x + 6, y - 24, WARM, 1.6), s.line(x + 6, y - 24, x + 15, y - 17, WARM, 1.6)


@sc('P2-07', 'cast:لورا')
def _(s):
    s.table(286, 40, 600, False), s.radio(310, 288, 3), s.waves(520, 160, 1.6)


@sc('P2-08')
def _(s):
    s.stars(80, 190), s.hills(262, 26)
    s.rect(70, 150, 130, 100, INK, 1.6), s.hrect(156, 152, 42, 96, 90, 5)
    for r in range(4):
        for c in range(5):
            s.rect(80 + c * 15, 162 + r * 20, 8, 10, FAINT, 1, DARK)
    s.rect(112, 132, 46, 18, INK, 1.3), s.heart(135, 144, .55)
    s.blocks(256, 40, 214, 380, FAINT)
    s.poly([(0, 288), (640, 268), (640, 366), (0, 366)], INK, 2), s.line(0, 300, 640, 280, INK, 1.5)
    s.hatch([(0, 302), (640, 282), (640, 366), (0, 366)], 4, 11)
    s.lantern(330, 316, 1.1)


@sc('P3-01')
def _(s):
    s.blocks(196, 26, 0, 640, FAINT)
    for x in (40, 90, 560, 610):
        s.pine(x, 250, 130)
    s.ground(262), s.poly([(150, 90), (470, 90), (486, 120), (134, 120)], INK, 1.8), s.hrect(136, 104, 348, 15, 0, 4)
    for x in (190, 420):
        s.rect(x, 120, 12, 146, INK, 1.5)
    for x in (260, 330):
        s.rect(x, 206, 36, 62, INK, 1.7), s.rect(x + 7, 214, 22, 15, INK, 1.2, DARK), s.curve([(x + 36, 220), (x + 50, 238), (x + 44, 258), (x + 36, 250)], INK, 1.6)
    s.truck(440, 312, 1.2)


@sc('P3-02')
def _(s):
    s.rect(60, 60, 520, 246, INK, 1.8)
    for i in range(1, 10):
        s.line(60 + i * 52, 60, 60 + i * 52, 306, INK, 1.4)
    for y in (100, 262):
        s.rect(60, y, 520, 20, INK, 1.6)
    s.ground(312), s.arrow(190, 130, 450, 224, broken=True)


@sc('P3-03')
def _(s):
    s.ell(520, 150, 26, c=WARM, w=1.5, fill='#4a3517'), s.glow(520, 150, 70)
    s.house(20, 236, 120, 70), s.house(470, 226, 90, 52, DIM), s.house(180, 214, 70, 40, DIM)
    s.line(280, 212, 90, 360, DIM, 1.6), s.line(380, 212, 600, 360, DIM, 1.6), s.line(330, 226, 330, 250, FAINT, 2), s.line(330, 270, 330, 306, FAINT, 2.4)
    for x in (264, 412):
        s.line(x, 236, x, 120, DIM, 1.8), s.line(x - 18, 134, x + 18, 134, DIM, 1.6)
    s.curve([(264, 134), (338, 152), (412, 134)], DIM, 1.2), s.car(210, 322, 1.75, True)


@sc('P3-04')
def _(s):
    s.ell(320, 168, 34, c=WARM, w=1.6, fill='#4a3517'), s.glow(320, 168, 100)
    s.hills(196, 20)
    for x in (120, 250, 400, 530):
        s.watchtower(x, 214, 74)
    s.fence(224, 16, 90, 560, 22), s.house(296, 214, 56, 26, DIM)
    for i in range(12):
        s.line(320 + (i - 6) * 26, 228, 320 + (i - 6) * 74, 296, FAINT, 1, twice=False)
    s.poly([(0, 292), (640, 292), (640, 366), (0, 366)], INK, 2), s.line(0, 306, 640, 306, INK, 1.4), s.hrect(0, 308, 640, 56, 0, 9)
    s.lcrate(60, 294, 70, 34)


@sc('P3-05')
def _(s):
    s.stars(26, 90), s.hills(206, 30), s.citadel(170, 226, 300, 120)
    s.poly([(0, 272), (640, 272), (640, 366), (0, 366)], INK, 2), s.line(0, 286, 640, 286, INK, 1.4), s.hrect(0, 288, 640, 76, 0, 10)
    for x in (500, 540):
        s.line(x, 236, x, 330, WARM, 2.6)
    for i in range(5):
        s.line(500, 246 + i * 18, 540, 246 + i * 18, WARM, 2)


@sc('P3-06')
def _(s):
    s.glow(466, 84, 90), s.ell(466, 84, 26, c=WARM, w=1.5, fill='#4a3517')
    s.house(90, 262, 280, 120), s.ground(266)
    for _ in range(40):
        x, y = s.r.uniform(0, 640), s.r.uniform(272, 350)
        s.line(x, y, x + s.r.uniform(-4, 4), y - s.r.uniform(8, 20), DIM, 1.1, twice=False)
    s.chair(470, 328, 1.45)


@sc('P4-01')
def _(s):
    s.room(250), s.window(270, 60, 100, 90), s.bars(270, 60, 100, 90)
    s.bed(60, 286, 1.7), s.bed(400, 286, 1.7)
    s.lcrate(284, 292, 74, 50)
    s.poly([(300, 242), (304, 222), (340, 222), (344, 242)], INK, 1.6), s.line(334, 224, 352, 200, INK, 3)
    s.key(140, 122, 1.5), s.line(140, 64, 140, 104, DIM, 1.2), s.heart(500, 110, 1.9)


@sc('P4-02')
def _(s):
    s.moon(400, 56, 24)
    for x, h in ((20, 270), (84, 220), (420, 200), (560, 260), (622, 290)):
        s.pine(x, 292, h, FAINT)
    s.poly([(130, 300), (160, 210), (220, 172), (300, 186), (340, 236), (360, 300)], INK, 1.9), s.hatch([(240, 300), (260, 200), (300, 186), (340, 236), (360, 300)], 60, 7)
    s.ground(300), s.flower(190, 330, 1.15), s.flower(262, 340, .9), s.flower(330, 334, .75)
    for x in (470, 504):
        s.glow(x, 236, 16), s.path('M%d 236Q%d 226 %d 233Q%d 243 %d 236Z' % (x - 9, x, x + 9, x, x - 9), WARM, 1.2, WARM)
    s.curve([(440, 296), (446, 250), (450, 206), (464, 220), (488, 214), (510, 220), (524, 206), (530, 250), (536, 296)], DIM, 1.6)
    s.curve([(476, 262), (487, 268), (498, 262)], DIM, 1.6)


@sc('P4-03')
def _(s):
    s.stars(30, 110)
    for x, h in ((40, 190), (110, 150), (540, 170), (604, 210)):
        s.pine(x, 266, h, FAINT)
    s.ground(268), s.fire(210, 306, 1.7)
    s.poly([(350, 330), (380, 290), (560, 286), (584, 326)], INK, 1.7), s.hatch([(480, 328), (500, 288), (560, 286), (584, 326)], 30, 7)
    s.line(410, 316, 520, 298, INK, 2.6), s.ell(518, 298, 4, 2, INK, 1, DARK)
    s.curve([(518, 298), (548, 284), (560, 304), (536, 318), (500, 312), (470, 322), (440, 312)], RED, 1.8)


@sc('P4-04')
def _(s):
    s.table(300, 40, 600, False)
    s.poly([(170, 300), (150, 60), (470, 44), (486, 292)], INK, 1.9, '#26272b')
    s.ell(210, 104, 20, c=WARM, w=2.2, fill='none')
    for i in range(8):
        s.line(210 + 26 * math.cos(i * .785), 104 + 26 * math.sin(i * .785), 210 + 38 * math.cos(i * .785), 104 + 38 * math.sin(i * .785), WARM, 2)
    for x, c in ((290, '#8fb7e8'), (370, RED)):  # a child's stick figures on the paper
        s.ell(x, 146, 15, c=c, w=2.4, fill='none'), s.line(x, 161, x, 216, c, 2.4), s.line(x, 216, x - 14, 254, c, 2.4), s.line(x, 216, x + 14, 254, c, 2.4)
        s.line(x, 180, x + (40 if x < 330 else -40), 204, c, 2.4), s.line(x, 180, x + (-26 if x < 330 else 26), 206, c, 2.4)
    s.line(176, 262, 470, 256, GREEN, 2)
    for x, a, c in ((530, -8, WARM), (556, -14, '#8fb7e8'), (92, 12, RED)):
        s.line(x, 304, x + 30, 304 + a, c, 5)


@sc('P4-05')
def _(s):
    s.table(300, 30, 610, False), s.lamp(110, 0, 90, 1.2), s.book(320, 300, 3, True, 'name')


@sc('P4-07')
def _(s):
    s.window(60, 40, 190, 130), s.blocks(168, 40, 62, 150, FAINT), s.rect(160, 86, 74, 82, INK, 1.4)
    for r in range(3):
        for c in range(4):
            s.rect(168 + c * 16, 96 + r * 22, 8, 10, FAINT, 1, DARK)
    s.bars(60, 40, 190, 130), s.table(280, 20, 620, False), s.book(150, 290, 1.5, True, 'name'), s.recorder(330, 290, 1.7)
    for i in range(4):
        s.vial(440 + i * 26, 290, 1.5)
    s.line(424, 262, 534, 262, INK, 1.8), s.line(424, 270, 534, 270, INK, 1.8)


@sc('P5-01')
def _(s):
    s.tower(460, 236, 226, GREEN)
    for x, h in ((20, 170), (70, 130), (600, 160), (550, 120)):
        s.pine(x, 240, h, FAINT)
    s.ground(240), s.tent(70, 262, 130, 86), s.tent(260, 252, 100, 64)
    s.ell(330, 314, 200, 34, WARM, 2.2, '#242321'), s.ell(330, 314, 190, 30, DIM, 1, 'none')
    for a in range(18):
        x, y = 330 + s.r.uniform(-150, 150), 314 + s.r.uniform(-18, 18)
        s.line(x, y, x + 12, y + 1, FAINT, 1.2, twice=False)


@sc('P5-02')
def _(s):
    s.lamp(320, 0, 96, 1.6), s.table(250, 70, 570), s.tablemap(300, 262, 1.7), s.cup(500, 262, 1.3, True), s.cup(150, 262, 1.3, True)


@sc('P5-03')
def _(s):
    s.stars(26, 130, 180, 460), s.tower(330, 274, 236, GREEN)
    for x, h in ((210, 80), (250, 100), (410, 96), (450, 76), (290, 60), (376, 58)):
        s.pine(x, 282, h, FAINT)
    s.poly([(0, 0), (330, -10), (240, 120), (180, 366), (0, 366)], INK, 2), s.hatch([(0, 0), (330, -10), (240, 120), (180, 366), (0, 366)], 65, 11)
    s.poly([(640, 0), (330, -10), (420, 120), (470, 366), (640, 366)], INK, 2), s.hatch([(640, 0), (330, -10), (420, 120), (470, 366), (640, 366)], 115, 11)
    s.lantern(86, 330, 1.4)


@sc('P5-04')
def _(s):
    s.stars(30, 100), s.ground(270), s.tent(60, 290, 260, 200, lit=True), s.tent(430, 266, 110, 74, DIM)
    s.lantern(410, 330, 1.7), s.bag(512, 334, 1.5)


@sc('P5-06')
def _(s):
    s.hills(210, 30, FAINT), s.house(20, 214, 80, 40, DIM), s.ground(232)
    for r in range(4):
        for c in range(6 - r):
            x, y = 40 + c * 34 + r * 17, 300 - r * 28
            s.ell(x, y, 17, 14, INK, 1.6), s.ell(x, y, 9, 7, DIM, 1, 'none'), s.dot(x, y, 1.6, DIM)
    s.poly([(300, 330), (306, 282), (394, 282), (400, 330)], INK, 1.9), s.ell(350, 282, 44, 11, INK, 1.7), s.ell(350, 282, 24, 6, DIM, 1, 'none'), s.hrect(360, 296, 36, 34, 90, 6)
    s.poly([(346, 283), (326, 250), (346, 226), (376, 246), (366, 262)], INK, 2)
    s.line(356, 238, 452, 150, WARM, 5)


@sc('P5-07')
def _(s):
    s.tower(110, 236, 220, GREEN), s.house(180, 238, 110, 54), s.rect(212, 160, 44, 22, INK, 1.2), s.heart(234, 174, .7), s.ground(240)
    s.poly([(420, 304), (560, 296), (566, 326), (424, 336)], INK, 1.9), s.ell(422, 320, 11, 16, INK, 1.7), s.ell(422, 320, 5, 8, DIM, 1, 'none'), s.hatch([(440, 326), (560, 316), (566, 326), (440, 335)], 0, 5)
    for i in range(8):
        f = i / 8
        x, y = 388 - f * 140, 326 - f * 72
        s.ell(x + (5 if i % 2 else -5), y, 6 * (1 - f * .6), 3 * (1 - f * .6), DIM, 1.2, '#0e0f10')
    s.hatch([(430, 338), (570, 328), (640, 350), (500, 358)], 8, 5)


@sc('P6-01')
def _(s):
    s.stars(40, 150, 0, 360), s.moon(70, 56, 20), s.watchtower(190, 262, 170, lit=True), s.ground(264), s.fence(272, 44, 0, 330, 30)
    s.poly([(350, 366), (350, 60), (640, 20), (640, 366)], INK, 2)
    for i in range(1, 9):
        s.line(350 + i * 34, 56 - i * 4.4, 350 + i * 34, 366, INK, 1.5)
    s.hatch([(350, 366), (350, 60), (640, 20), (640, 366)], 88, 11)
    s.glow(452, 230, 90), s.path('M448 130L456 130L457 330L450 330Z', None, 0, WARM)


@sc('P6-02')
def _(s):
    for i in range(16):
        s.line(i * 43, 0, i * 43, 262, INK if i % 2 else DIM, 1.5)
    s.hrect(0, 0, 640, 262, 88, 14), s.path('M214 60L220 60L221 262L215 262Z', None, 0, '#6f86a8')
    s.line(0, 40, 640, 30, INK, 2.4), s.poly([(0, 262), (640, 262), (640, 366), (0, 366)], None, 0, BG)
    for _ in range(120):
        x, y, a = s.r.uniform(0, 620), s.r.uniform(270, 352), s.r.uniform(-.7, .7)
        s.line(x, y, x + 24 * math.cos(a), y + 24 * math.sin(a), DIM, 1.1, twice=False)
    s.lantern(470, 310, 2), s.poly([(270, 330), (290, 296), (370, 292), (386, 326)], INK, 1.6), s.drive(328, 312, 1.3)


@sc('P6-03')
def _(s):
    for i in range(8):
        s.rect(i * 82 - 10, -6, 78, 372, INK if i % 2 else DIM, 1.6)
        for k in range(4):
            a = i * 82 + 8 + k * 16
            s.curve([(a, 0), (a + 5, 110), (a - 3, 220), (a + 4, 360)], FAINT, 1)
        s.dot(i * 82 + 26, 34, 3, DIM), s.dot(i * 82 + 26, 322, 3, DIM)
    s.glow(320, 180, 170), s.path('M311 -5L324 -5L328 180L323 366L313 366L309 190Z', None, 0, WARM)
    for i in range(3):
        s.line(414 + i * 28, 130, 408 + i * 28, 214, WARM, 5)


@sc('P6-04')
def _(s):
    s.poly([(0, 0), (240, 90), (240, 236), (0, 366)], INK, 1.6), s.poly([(640, 0), (400, 90), (400, 236), (640, 366)], INK, 1.6)
    s.rect(240, 90, 160, 146, INK, 1.6), s.rect(290, 124, 60, 112, INK, 1.5, DARK)
    s.hatch([(240, 90), (400, 90), (640, 0), (0, 0)], 0, 10)
    s.poly([(424, 104), (616, 40), (616, 288), (424, 222)], INK, 1.8, '#2a2f34')
    s.line(520, 72, 520, 254, INK, 1.6)
    c = '#c9ccd0'
    s.ell(568, 172, 13, 15, c, 1.2, c, .75)
    for a, l in ((-1.0, 22), (-.45, 30), (-.05, 33), (.35, 30), (.95, 20)):
        s.line(568 + 11 * math.sin(a), 172 - 11 * math.cos(a), 568 + l * math.sin(a), 172 - l * math.cos(a), c, 5, twice=False)
    for i, x in enumerate((40, 120)):
        q = [(x, 110 + i * 22), (x + 52, 126 + i * 18), (x + 52, 190 + i * 2), (x, 200 - i * 6)]
        s.poly(q, DIM, 1.4, '#26272b'), s.ell(x + 26, 154 + i * 4, 9, 11, WARM, 1.6, 'none')
        for t in range(6):
            s.line(x + 26 + 13 * math.cos(t), 154 + i * 4 + 14 * math.sin(t), x + 26 + 19 * math.cos(t), 154 + i * 4 + 20 * math.sin(t), WARM, 1.2, twice=False)
    s.poly([(196, 290), (238, 290), (250, 302), (238, 314), (196, 314)], INK, 1.5), s.line(246, 302, 286, 302, INK, 1.2), s.key(304, 302, 1.7)


@sc('P6-05')
def _(s):
    s.stars(34, 150, 0, 310), s.moon(80, 60, 18), s.hills(220, 30, DIM, 5, x1=316)
    for x in (190, 270):
        s.watchtower(x, 226, 60, DIM, True)
    s.house(212, 228, 40, 20, DIM, True), s.poly([(0, 280), (150, 250), (316, 290), (316, 366), (0, 366)], INK, 1.8), s.hatch([(0, 282), (150, 252), (316, 292), (316, 366), (0, 366)], 8, 10)
    s.radio(130, 330, 1.15)
    s.rect(324, 0, 330, 366, None, 0, BG), s.room(270), s.rect(324, 0, 0, 0, None)
    s.path('M0 262H316V366H0Z', None, 0, BG) if False else None
    s.window(380, 40, 180, 140), s.moon(520, 76, 18), s.stars(12, 120, 384, 500), s.bars(380, 40, 180, 140)
    s.radio(470, 330, 1.15)


@sc('P7-01')
def _(s):
    s.poly([(0, 40), (640, 40), (640, 320), (0, 320)], DIM, 1.6), s.hrect(0, 40, 640, 280, 0, 17)
    for _ in range(26):
        x, y = s.r.uniform(0, 620), s.r.uniform(50, 300)
        s.line(x, y, x, y + 15, FAINT, 1.2, twice=False)
    s.rect(140, 26, 260, 300, None, 0, DARK), s.gate(140, 322, 260, 270, chain=True), s.ground(326)


@sc('P7-02')
def _(s):
    s.room(250), s.rect(60, 60, 120, 190, INK, 1.7, DARK), s.rect(460, 60, 120, 190, INK, 1.7, DARK), s.rect(262, 90, 116, 160, INK, 1.8, '#303135')
    s.line(320, 90, 320, 250, INK, 1.6)
    for y in range(6):
        s.curve([(60 + i * 90 + s.r.uniform(-20, 20), 200 + y * 22 + s.r.uniform(-7, 7)) for i in range(7)], FAINT, 1.8)
    s.rect(196, 270, 160, 40, INK, 1.7), s.line(196, 280, 356, 280, DIM)
    for x, a in ((430, 1), (500, -1)):
        s.line(x, 330, x + 40, 330 - 20 * a, INK, 2.2), s.line(x + 10, 326, x + 14, 296, INK, 2), s.line(x + 34, 316, x + 44, 290, INK, 2)
    s.rect(280, 56, 80, 22, INK, 1.4), s.heart(320, 71, .7)


@sc('P7-03')
def _(s):
    s.room(200)
    for x in (120, 270, 420):
        s.window(x, 40, 90, 90, DIM), s.bars(x, 40, 90, 90)
        s.path('M%d 135L%d 135L%d 300L%d 300Z' % (x, x + 90, x + 60, x - 60), None, 0, INK, .05)
    for i in range(4):
        s.bed(40 + i * 148, 232, .95, DIM)
    for i in range(3):
        s.bed(20 + i * 222, 320, 1.6)
        s.rect(66 + i * 222, 300, 22, 14, WARM, 1.3, None)


@sc('P7-04')
def _(s):
    s.glow(320, 150, 190), s.ell(320, 130, 40, c=WARM, w=2, fill='#7a5522')
    for i in range(16):
        t = i * .3927
        s.line(320 + 54 * math.cos(t), 130 + 54 * math.sin(t), 320 + (84 + 14 * (i % 2)) * math.cos(t), 130 + (84 + 14 * (i % 2)) * math.sin(t), WARM, 1.8)
    s.hills(270, 24, DIM, 6, BG, 180, 460), s.poly([(0, 0), (154, 0), (154, 366), (0, 366)], INK, 1.6), s.hrect(0, 0, 154, 366, 45, 11)
    s.poly([(486, 0), (640, 0), (640, 366), (486, 366)], INK, 1.6), s.hrect(486, 0, 154, 366, 45, 11)
    s.gate(180, 300, 280, 240, gap=1)
    s.line(250, 366, 300, 276, DIM), s.line(390, 366, 340, 276, DIM)


@sc('P7-05')
def _(s):
    s.table(270, 30, 610, False), s.lamp(110, 0, 86, 1.2)
    s.rect(220, 110, 230, 164, INK, 1.9)
    s.rect(238, 126, 90, 42, WARM, 1.5, '#4a3517'), s.line(283, 164, 306, 134, WARM, 1.8)
    s.ell(390, 150, 28, c=INK), s.ell(390, 150, 14, c=DIM)
    for i in range(4):
        s.ell(256 + i * 46, 206, 12, c=INK, w=1.5), s.line(256 + i * 46, 206, 262 + i * 46, 197, INK, 1.5)
        s.rect(246 + i * 46, 236, 20, 12, DIM, 1.2)
    s.ell(128, 276, 26, 7, INK, 1.7), s.line(128, 274, 128, 226, INK, 2.4), s.ell(128, 204, 16, 22, INK, 1.8), s.hatch([(114, 190), (142, 190), (142, 220), (114, 220)], 45, 5, DIM)
    s.book(530, 282, .95), s.vial(478, 282, 1.25)


@sc('P7-06')
def _(s):
    s.window(330, 36, 230, 190), s.stars(20, 180, 336, 556), s.tower(446, 226, 178, GREEN), s.bars(330, 36, 230, 190)
    s.table(286, 30, 610, False), s.radio(170, 292, 1.9), s.book(400, 296, 1, False), s.lamp(170, 0, 74, 1)


@sc('P8-01')
def _(s):
    s.room(230), s.rect(70, 40, 110, 74, INK, 1.8), s.rect(106, 70, 38, 28, DIM, 1.3, None), s.ell(125, 122, 24, 6, WARM, 2.2, 'none')
    for i in range(5):
        s.line(102 + i * 11, 126, 110 + i * 7, 156, DIM, 1.1)
    s.lamp(330, 0, 70, 1.1)
    s.lcrate(400, 300, 130, 100), s.ell(465, 250, 32, c=INK, fill=DARK)
    for a in range(6):
        s.line(465, 250, 465 + 27 * math.cos(a * 1.05), 250 + 27 * math.sin(a * 1.05), DIM, 1.4)
    s.curve([(530, 250), (570, 244), (580, 200), (616, 190)], INK, 5), s.waves(430, 196, .8, INK, 2)
    s.poly([(60, 330), (90, 288), (270, 282), (300, 324)], INK, 1.6), s.hatch([(60, 330), (90, 288), (270, 282), (300, 324)], 20, 10, DIM)
    s.ell(340, 316, 17, c=WARM, w=1.8), s.curve([(324, 312), (340, 318), (356, 312)], WARM, 1.3)


@sc('P8-03')
def _(s):
    for x in (130, 320, 510):
        s.lamp(x, 0, 70, 1.1)
    s.poly([(120, 200), (520, 200), (620, 330), (20, 330)], INK, 1.9), s.rect(20, 330, 600, 16, INK, 1.5)
    s.poly([(276, 214), (282, 256), (358, 256), (364, 214)], INK, 1.8), s.ell(320, 214, 44, 10, INK, 1.7, DARK)
    for a in (-8, 12):
        s.curve([(320 + a, 200), (326 + a, 186), (316 + a, 172), (322 + a, 158)], DIM, 1.3)
    for x, y, k in ((190, 226, .8), (440, 226, .8), (140, 268, 1), (490, 268, 1), (90, 316, 1.2), (230, 316, 1.2), (390, 316, 1.2), (530, 316, 1.2)):
        s.cup(x, y, k)


@sc('P8-04')
def _(s):
    s.stars(30, 110), s.tower(110, 270, 246, GREEN), s.hills(236, 60)
    for x, y in ((330, 206), (430, 196), (530, 210)):
        for e in (0, 26):
            s.glow(x + e, y, 24), s.dot(x + e, y, 5, WARM)
            s.path('M%d %dL%d %dL%d %dZ' % (x + e, y, x + e - 90, y + 90, x + e - 20, y + 100), None, 0, WARM, .1)
        s.car(x - 16, y + 9, .5, c=DIM)
    s.ground(300)
    s.poly([(0, 300), (0, 262), (240, 262), (240, 300)], INK, 1.7), s.poly([(400, 300), (400, 262), (640, 262), (640, 300)], INK, 1.7)
    for x0 in (0, 400):
        for r in range(2):
            for c in range(8):
                s.ell(x0 + 15 + c * 30, 272 + r * 18, 14, 8, DIM, 1.1)
    s.line(240, 306, 240, 236, INK, 5), s.line(400, 306, 400, 236, INK, 5)


@sc('P8-05')
def _(s):
    for i in range(9):
        s.rect(i * 74 - 10, -6, 70, 372, DIM, 1.4), s.curve([(i * 74 + 18, 0), (i * 74 + 24, 180), (i * 74 + 16, 360)], FAINT, 1)
    s.poly([(196, 80), (440, 66), (452, 282), (360, 290), (204, 292)], INK, 2, '#2b2b2e')
    for i in range(6):
        s.line(226, 128 + i * 24, 420 - (90 if i == 5 else s.r.uniform(0, 30)), 124 + i * 24, DIM, 1.8)
    s.arrow(250, 24, 316, 92), s.line(520, 366, 500, 300, RED, 2.4), s.curve([(500, 300), (484, 270), (506, 250), (524, 276), (500, 300)], RED, 2.4)


@sc('P9-01')
def _(s):
    s.stars(20, 80), s.hills(120, 24, FAINT), s.poly([(130, 236), (180, 146), (460, 146), (520, 236)], INK, 1.5)
    s.fence(152, 10, 180, 460, 18), s.fence(244, 18, 130, 520, 26)
    for x, y, h in ((180, 156, 60), (460, 156, 60), (130, 246, 96), (520, 246, 96)):
        s.watchtower(x, y, h, lit=True)
    s.house(220, 196, 76, 32), s.tree(400, 220, 70)
    s.poly([(0, 300), (160, 280), (640, 296), (640, 366), (0, 366)], INK, 1.9), s.hatch([(0, 302), (160, 282), (640, 298), (640, 366), (0, 366)], 3, 11), s.tablemap(320, 348, .75)


@sc('P9-02')
def _(s):
    s.hills(236, 26, FAINT), s.watchtower(500, 250, 120, DIM), s.house(20, 250, 110, 54, DIM), s.fence(254, 30, 0, 640, 34), s.ground(262)
    s.tree(280, 322, 330)
    for y in (232, 240, 248):
        s.curve([(269, y), (280, y + 5), (292, y - 1)], WARM, 2.4)
    s.curve([(290, 246), (312, 268), (306, 300), (330, 322)], WARM, 2)
    s.line(420, 336, 428, 226, INK, 5), s.glow(429, 206, 70)
    s.curve([(416, 226), (414, 204), (430, 168), (444, 202), (442, 226)], WARM, 2, WARM), s.curve([(424, 226), (430, 200), (436, 226)], DARK, 1.5)


@sc('P9-03')
def _(s):
    s.glow(540, 210, 130), s.ell(540, 210, 34, c=WARM, w=2, fill='#5a3f1a'), s.hills(240, 22), s.ground(246), s.tree(130, 316, 300)
    s.curve([(130, 316), (170, 330), (206, 318), (230, 334), (262, 326)], INK, 3), s.curve([(90, 330), (60, 340), (40, 330)], INK, 3)
    s.poly([(320, 336), (346, 290), (470, 284), (500, 330), (420, 348)], INK, 1.8, '#28292d'), s.curve([(346, 292), (390, 306), (404, 346)], DIM, 1.2), s.drive(418, 314, 1.7)


@sc('P9-04')
def _(s):
    s.room(286), s.window(150, 30, 340, 220, INK, '#26282c'), s.blocks(249, 150, 152, 488, DIM, True), s.bars(150, 30, 340, 220)
    s.lines([(400, 34), (420, 80), (396, 110), (430, 150)], INK, 1.3), s.lines([(420, 80), (470, 96)], INK, 1.2)
    s.curve([(110, 14), (130, 120), (104, 290)], INK, 1.8), s.curve([(140, 14), (150, 110), (128, 288)], INK, 1.5), s.line(84, 14, 556, 14, INK, 2.4)
    s.curve([(512, 14), (506, 130), (530, 288)], INK, 1.8), s.curve([(546, 14), (540, 120), (562, 288)], INK, 1.5)


@sc('P9-05')
def _(s):
    s.window(380, 24, 180, 150), s.blocks(173, 40, 382, 558, FAINT, True), s.poly([(452, 173), (456, 50), (494, 40), (500, 173)], INK, 1.6)
    for i in range(6):
        s.line(456, 66 + i * 17, 498, 62 + i * 17, DIM, 1)
    s.line(476, 45, 478, 173, DIM, 1), s.bars(380, 24, 180, 150), s.line(0, 290, 640, 290, DIM)
    s.curve([(60, 250), (60, 172), (90, 156), (420, 156), (450, 172), (450, 250)], INK, 1.9, BG), s.line(255, 158, 255, 246, DIM)
    s.rect(70, 240, 370, 44, INK, 1.8), s.line(255, 240, 255, 284, DIM)
    for x in (34, 432):
        s.curve([(x, 300), (x, 214), (x + 20, 200), (x + 44, 214), (x + 44, 300)], INK, 1.9, BG, True)
    s.tablemap(250, 262, .95)


@sc('P9-06')
def _(s):
    s.hills(170, 40, FAINT), s.blocks(178, 50, 420, 640, FAINT)
    for y in range(9):
        for _ in range(4):
            x = s.r.uniform(0, 600)
            s.line(x, 226 + y * 15, x + s.r.uniform(20, 60), 226 + y * 15, FAINT, 1.2, twice=False)
    s.poly([(0, 196), (640, 176), (640, 192), (0, 216)], INK, 1.9)
    for x in (150, 450):
        yb = 206 - x * .036
        s.poly([(x - 16, 330), (x - 10, 60), (x + 10, 60), (x + 16, 330)], INK, 1.7), s.hrect(x, 64, 12, 260, 0, 7)
        for i in range(1, 7):
            for e in (-1, 1):
                s.line(x, 66 + i * 5, x + e * i * 24, yb - 6 - e * i * .8, DIM, 1.1)
    for i in range(30):
        x = i * 22
        s.line(x, 196 - x * .031, x, 180 - x * .031, DIM, 1.1, twice=False)
    s.line(0, 180, 640, 160, INK, 1.4), s.glow(560, 116, 16), s.dot(560, 116, 2.6, WARM)


@sc('P9-08')
def _(s):
    s.window(60, 24, 520, 170, INK, '#25272b'), s.blocks(193, 130, 62, 578, DIM, True)
    for x in (190, 320, 450):
        s.line(x, 24, x, 194, INK, 1.8)
    s.table(270, 40, 600, False)
    s.poly([(130, 282), (150, 200), (330, 200), (344, 282)], INK, 1.8, DARK), s.poly([(120, 284), (354, 284), (354, 306), (120, 306)], INK, 1.8), s.hatch([(130, 282), (150, 200), (330, 200), (344, 282)], 30, 9), s.rect(222, 290, 30, 9, WARM, 1.4)
    s.recorder(460, 292, 1.35)


@sc('P9-09')
def _(s):
    s.curve([(20, 90), (110, 150), (180, 110), (250, 170), (300, 184)], RED, 5), s.curve([(340, 184), (420, 150), (480, 240), (560, 210), (640, 280)], RED, 5)
    s.curve([(300, 184), (272, 140), (312, 116), (352, 140), (330, 190), (286, 214), (300, 246), (352, 240), (364, 200), (340, 184)], RED, 5)
    s.curve([(26, 96), (112, 156), (182, 116), (250, 176)], '#7d3a2d', 1.5)
    s.chip(322, 182, 2.3)


@sc('P9-10')
def _(s):
    s.mounts(200, 170, DIM, 4), s.house(30, 226, 90, 46), s.house(520, 226, 86, 44), s.ground(232)
    for x in (160, 390):
        s.rect(x, 160, 100, 88, INK, 1.8, DARK)
        for i in range(1, 8):
            s.line(x + i * 12.5, 160, x + i * 12.5, 248, INK, 1.8)
        s.line(x, 204, x + 100, 204, INK, 1.6)
    s.ell(325, 306, 190, 34, WARM, 2.4, '#242321')
    s.line(300, 314, 330, 306, INK, 5), s.poly([(330, 301), (386, 288), (392, 292), (334, 311)], INK, 1.7, '#55585d')


@sc('P9-11')
def _(s):
    s.window(330, 30, 230, 180), s.tower(448, 210, 168, GREEN, DIM), s.rain(330, 30, 230, 180, 60), s.bars(330, 30, 230, 180), s.line(0, 282, 640, 282, DIM)
    s.curve([(110, 306), (140, 326), (260, 326), (290, 306)], INK, 2.6)
    s.poly([(120, 220), (134, 300), (266, 300), (280, 220)], INK, 1.9)
    for i in range(1, 9):
        s.line(120 + i * 17.7, 222, 134 + i * 14.7, 300, DIM, 1.3)
    s.curve([(122, 222), (112, 170), (150, 140), (196, 146), (198, 222)], INK, 1.8, BG), s.hatch([(130, 220), (122, 176), (150, 150), (190, 152), (192, 220)], 60, 8)
    s.lantern(430, 320, 1.5)


@sc('P10-01')
def _(s):
    s.stars(30, 80)
    for x, h in ((60, 130), (180, 100), (430, 110), (580, 140)):
        s.tower(x, 176, h, GREEN, DIM, False)
    s.hills(190, 16), s.tent(40, 226, 60, 40, DIM), s.tent(500, 224, 70, 44, DIM), s.tent(250, 214, 50, 34, DIM)
    for x, y, k in ((160, 226, .5), (330, 222, .45), (440, 232, .55), (600, 246, .55), (80, 262, .75), (270, 270, .85), (500, 282, .95), (170, 330, 1.25), (390, 336, 1.3)):
        s.fire(x, y, k)


@sc('P10-02')
def _(s):
    s.stars(90, 210), s.moon(70, 60, 20), s.tower(250, 256, 150, GREEN, DIM), s.hills(250, 24)
    for x, y in ((60, 240), (130, 250), (210, 244), (300, 250)):
        s.glow(x, y, 12), s.dot(x, y, 2, WARM)
    s.poly([(0, 276), (640, 262), (640, 366), (0, 366)], INK, 2), s.line(0, 290, 640, 276, INK, 1.5), s.hatch([(0, 292), (640, 278), (640, 366), (0, 366)], 4, 11)
    s.book(200, 316, 1.7, False), s.lantern(330, 322, 1.6)


@sc('P10-04')
def _(s):
    s.glow(320, 230, 150), s.rect(200, 80, 240, 210, None, 0, '#4a3517', .8), s.citadel(0, 290, 640, 300, False)
    s.rect(230, 130, 190, 162, INK, 2, '#5a3f1a'), s.rect(230, 130, 74, 162, INK, 2)
    for i in range(1, 6):
        s.line(230 + i * 12, 130, 230 + i * 12, 292, DIM, 1.6)
    for a, b, r in ((90, 90, 40), (150, 60, 34), (520, 80, 44), (580, 46, 34), (470, 40, 26)):
        s.curve([(a + r * math.cos(t * .7), b + r * .7 * math.sin(t * .7)) for t in range(8)], DIM, 1.6)
    for x1, y1, x2, y2 in ((60, 340, 210, 250), (600, 330, 470, 236), (520, 352, 440, 270)):
        s.line(x1, y1, x2, y2, WARM, 1.8)
    s.ground(294)


@sc('P10-05')
def _(s):
    s.glow(500, 100, 120), s.ell(500, 100, 30, c=WARM, w=2, fill='#5a3f1a'), s.blocks(240, 130, 330, 640), s.ground(250)
    s.rect(40, 90, 250, 196, INK, 1.9), s.hrect(40, 90, 250, 30, 0, 6), s.rect(110, 140, 90, 146, INK, 1.8, DARK)
    s.poly([(200, 140), (258, 128), (258, 302), (200, 286)], INK, 1.9)
    for i in range(1, 5):
        s.line(200 + i * 11.6, 138 - i * 2.4, 200 + i * 11.6, 286 + i * 3.2, INK, 1.6)
    s.poly([(350, 330), (366, 300), (520, 296), (546, 326)], INK, 1.7)
    s.curve([(390, 312), (396, 280), (430, 268), (470, 270), (502, 284), (504, 312)], WARM, 2.2, '#3a2a14', True)
    for i in range(3):
        s.line(424 + i * 24, 280, 414 + i * 24, 296, WARM, 2)


@sc('P10-06')
def _(s):
    s.tower(330, 200, 176, RED), s.blocks(206, 60, 180, 290, DIM), s.blocks(206, 66, 370, 520, DIM)
    for x in (210, 440, 480):
        s.rect(x, 90, 12, 60, DIM, 1.4), s.curve([(x + 6, 88), (x + 18, 70), (x + 6, 56), (x + 26, 36)], FAINT, 1.8)
    s.ground(210), s.line(320, 214, 200, 366, INK, 1.8), s.line(344, 214, 470, 366, INK, 1.8)
    for i in range(5):
        s.line(332, 224 + i * i * 7, 332, 232 + i * i * 8.4, DIM, 1.5 + i * .5)
    s.poly([(60, 334), (80, 292), (170, 288), (186, 328)], INK, 1.8), s.poly([(60, 334), (186, 328), (186, 338), (62, 345)], INK, 1.6), s.line(82, 312, 178, 306, DIM)


@sc('P10-07')
def _(s):
    s.glow(320, 170, 110), s.mounts(214, 70, DIM, 5, 120, 520), s.tower(336, 216, 110, RED, DIM, False), s.line(300, 218, 200, 366, DIM, 1.8), s.line(340, 218, 450, 366, DIM, 1.8)
    s.poly([(0, 40), (130, 40), (130, 366), (0, 366)], INK, 1.8), s.poly([(510, 40), (640, 40), (640, 366), (510, 366)], INK, 1.8)
    for x in (0, 510):
        for i in range(1, 7):
            s.line(x + i * 18.6, 40, x + i * 18.6, 366, DIM, 1.2)
        s.line(x, 200, x + 130, 200, INK, 1.6)
        for i in range(11):
            s.ell(x + 6 + i * 12, 32, 7, 7, DIM, 1, 'none')
    s.bag(330, 340, 1.5)


@sc('P11-01')
def _(s):
    s.poly([(30, 366), (250, 210), (330, 190), (330, 262), (290, 366)], None, 0, WARM, .1)
    for x, w in ((40, 110), (470, 130)):
        s.rect(x, 90, w, 180, INK, 1.8), s.ell(x + w / 2, 90, w / 2, 16, INK, 1.7), s.hrect(x + w * .6, 104, w * .4, 164, 90, 6)
        for y in (140, 200):
            s.line(x, y, x + w, y + 3, DIM, 1.4)
    for y in (30, 48):
        s.line(0, y, 640, y, INK, 1.8)
    s.curve([(180, 48), (186, 120), (240, 130)], INK, 4), s.curve([(440, 48), (436, 100), (400, 120)], INK, 4)
    s.room(270), s.glow(320, 190, 90, RED, .07), s.armoured(250, 270, 140, 160)
    for x in (236, 404):
        s.dot(x, 120, 5, RED)


@sc('P11-02')
def _(s):
    s.room(290), s.rect(60, 30, 520, 260, INK, 2.2, '#25292c'), s.line(320, 30, 320, 290, INK, 1.8)
    for a in (100, 130, 420, 456):
        s.line(a, 200, a + 90, 70, '#4b5156', 2.4)
    s.rect(200, 180, 90, 90, DIM, 1.4), s.rect(208, 190, 30, 34, DIM, 1.1), s.bed(360, 270, 1.5, DIM), s.lamp(160, 30, 80, .9)
    s.ell(320, 316, 60, 12, None, 0, '#0e0f10')
    s.curve([(268, 318), (290, 300), (330, 300), (366, 312), (350, 332), (300, 334), (272, 322)], RED, 3.2), s.curve([(366, 312), (392, 304), (410, 318)], RED, 3.2)


@sc('P11-03')
def _(s):
    s.rect(110, 20, 420, 280, INK, 2, DARK), s.ell(320, 160, 26, c=WARM, w=2.2, fill='#3a2a14'), s.ell(320, 160, 12, c=WARM, w=1.6, fill='none')
    for i in range(16):
        t = i * .3927
        x, y = 320 + 176 * math.cos(t), 160 + 108 * math.sin(t)
        s.line(320 + 28 * math.cos(t), 160 + 28 * math.sin(t), x, y, DIM, 1.4), s.tower(x, y + 15, 32, None, GREEN if i != 12 else RED, False)
    s.line(60, 336, 580, 336, DIM)


@sc('P11-04')
def _(s):
    s.glow(320, 170, 200, RED, .04), s.ell(320, 300, 280, 50, INK, 1.8), s.ell(320, 300, 180, 30, DIM, 1.4, 'none')
    for x in (30, 130, 470, 570):
        s.line(x, 0, x + (320 - x) * .06, 280 if 100 < x < 500 else 300, INK, 2)
    s.curve([(0, 40), (160, 22), (320, 18), (480, 22), (640, 40)], INK, 1.8), s.column(320, 20, 300, 130)
    for x in (80, 548):
        for y in (210, 226, 242):
            s.curve([(x - 60, y), (x - 20, y - 8), (x + 20, y + 6), (x + 70, y - 4)], DIM, 1.8)


@sc('P11-05')
def _(s):
    s.glow(480, 60, 110, RED, .06), s.dot(480, 60, 8, RED), s.line(480, 0, 480, 52, INK)
    for i in range(-6, 14):
        s.line(320 + (i * 60 - 320) * .5, 150, 320 + (i * 60 - 320) * 2, 366, FAINT, 1.3)
    for y in (150, 168, 196, 236, 292):
        s.line(0, y, 640, y, FAINT, 1.3)
    s.rect(80, 0, 90, 156, INK, 1.8), s.hrect(130, 0, 40, 156, 90, 6)
    s.chip(330, 262, 2.6)
    for i in range(4):
        s.curve([(200 - i * 26, 210 - i * 14), (226 - i * 20, 206 - i * 10), (254 - i * 14, 222 - i * 8)], WARM, 1.5) if i < 2 else None


@sc('P11-06')
def _(s):
    s.glow(250, 90, 170, RED, .06), s.ell(290, 300, 330, 70, INK, 1.6)
    s.rect(60, -5, 84, 300, INK, 2), s.hrect(106, 0, 38, 290, 90, 6), s.lines([(66, 120), (90, 140), (80, 170), (110, 190)], INK, 1.8)
    s.column(300, -5, 250, 110)
    s.poly([(150, 330), (174, 292), (232, 280), (250, 312), (214, 336)], INK, 1.8), s.poly([(40, 336), (52, 312), (96, 306), (106, 332)], INK, 1.6)
    for y in range(5):
        s.curve([(i * 80 + s.r.uniform(-14, 14), 190 + y * 20 + s.r.uniform(-8, 8)) for i in range(6)], DIM, 1.5)
    s.chip(350, 304, 1.9)


@sc('P11-07', 'P12-01')
def _(s):
    s.marks16(150, 20, 340, 150), s.poly([(90, 210), (550, 210), (610, 330), (30, 330)], INK, 2), s.rect(30, 330, 580, 20, INK, 1.7)
    for x in (270, 370):
        s.rect(x - 40, 234, 80, 50, INK, 1.6, DARK), s.chip(x, 259, 1.35)
    for x, c in ((150, GREEN), (490, RED)):
        s.rect(x - 26, 234, 52, 70, INK, 1.7, DARK), s.line(x, 280, x + (8 if x < 300 else -8), 240, c, 6), s.dot(x + (8 if x < 300 else -8), 240, 7, c)


@sc('P11-07')
def _(s):
    s.ell(320, 300, 300, 50, INK, 1.8), s.column(320, 10, 292, 150)
    for y in range(4):
        s.curve([(i * 90 + s.r.uniform(-14, 14), 292 + y * 16 + s.r.uniform(-4, 4)) for i in range(8)], FAINT, 1.6)
    s.poly([(150, 330), (170, 290), (290, 290), (306, 330)], INK, 1.8), s.chip(202, 311, 1.1), s.chip(258, 311, 1.1)
    s.curve([(420, 330), (440, 306), (480, 300), (520, 312), (540, 332)], INK, 1.8, '#303136', True), s.curve([(440, 324), (470, 312), (500, 322)], DIM, 1.4)
    s.dot(560, 60, 6, RED), s.glow(560, 60, 50, RED)


@sc('P12-02')
def _(s):
    s.room(280), s.line(150, 60, 150, 300, INK, 3), s.line(120, 304, 180, 304, INK, 3), s.line(130, 68, 170, 68, INK, 2.6)
    s.poly([(150, 72), (118, 88), (96, 190), (112, 196), (124, 140), (116, 262), (184, 262), (176, 140), (190, 196), (204, 190), (182, 88)], INK, 1.9, '#303237'), s.line(150, 84, 150, 260, DIM, 1.4), s.rect(158, 130, 16, 20, DIM, 1.2, None)
    s.marks16(300, 40, 270, 120), s.table(230, 300, 570), s.cup(360, 242, 1.4, True), s.rect(470, 196, 40, 46, INK, 1.7, DARK), s.line(490, 228, 498, 200, RED, 5), s.dot(498, 200, 7, RED)


@sc('P12-03')
def _(s):
    s.poly([(0, 0), (150, 30), (150, 290), (0, 366)], DIM, 1.5), s.poly([(640, 0), (490, 30), (490, 290), (640, 366)], DIM, 1.5)
    s.hatch([(0, 0), (150, 30), (150, 290), (0, 366)], 90, 14), s.hatch([(640, 0), (490, 30), (490, 290), (640, 366)], 90, 14)
    s.armoured(215, 292, 210, 236, True), s.line(150, 292, 490, 292, DIM), s.radio(320, 350, .75, False)


@sc('P12-04')
def _(s):
    s.glow(250, 170, 230), s.ell(250, 170, 40, c=WARM, w=2, fill='#7a5522')
    for i in range(14):
        t = 3.3 + i * .2
        s.line(250 + 56 * math.cos(t), 170 + 56 * math.sin(t), 250 + 120 * math.cos(t), 170 + 120 * math.sin(t), WARM, 1.4)
    s.poly([(0, 186), (640, 186), (640, 366), (0, 366)], None, 0, BG), s.line(0, 186, 640, 186, INK, 1.4)
    for i, (x, h) in enumerate(((20, 34), (62, 40), (110, 38), (160, 44), (330, 44), (380, 40), (430, 46), (490, 40), (550, 44), (610, 40))):
        s.tower(x, 196, h, GREEN, DIM, False)
    s.blocks(236, 34, 0, 640, FAINT, w=30)
    for x, h in ((60, 120), (200, 110), (420, 124), (560, 112)):
        s.tower(x, 262, h, GREEN, DIM, False)
    s.blocks(306, 46, 0, 640, DIM)
    s.tower(130, 346, 210, GREEN), s.tower(340, 350, 200, GREEN)
    s.blocks(372, 50, 0, 640, INK, w=60)


@sc('P12-07')
def _(s):
    s.ell(160, 300, 150, 30, DIM, 1.5), s.column(170, 0, 290, 100), s.glow(170, 280, 90)
    for x, h in ((90, 50), (250, 60), (120, 30), (216, 34)):
        s.curve([(x - 12, 320), (x - 10, 320 - h * .5), (x, 320 - h), (x + 9, 320 - h * .5), (x + 12, 320)], WARM, 2, '#6b4718')
    split(s)
    s.rect(324, 0, 330, 366, None, 0, BG), s.rect(360, 50, 250, 140, INK, 2.2, '#1c2622')
    s.tower(420, 176, 110, None, INK, False), s.curve([(470, 100), (500, 86), (530, 104), (560, 90)], INK, 2), s.line(470, 130, 580, 128, INK, 2), s.line(470, 150, 556, 148, INK, 2)
    s.line(360, 200, 610, 200, INK, 2.6), s.table(280, 390, 590, False), s.cup(490, 292, 1.4, True)


@sc('P12-08')
def _(s):
    s.room(270), s.rect(60, 50, 110, 220, INK, 2), s.rect(76, 68, 78, 84, DIM, 1.3, None), s.rect(76, 168, 78, 84, DIM, 1.3, None), s.dot(154, 164, 5, WARM), s.hrect(62, 52, 106, 216, 60, 9)
    s.window(330, 30, 150, 110), s.tower(405, 138, 96, None, DIM, False), s.bars(330, 30, 150, 110)
    s.table(250, 230, 600, False), s.rect(222, 276, 390, 90, INK, 1.7), s.hrect(222, 276, 390, 90, 90, 13)
    s.globe(300, 260, 1.35), s.rect(480, 206, 74, 54, INK, 1.8, DARK), s.line(517, 246, 508, 214, RED, 6), s.dot(508, 214, 8, RED), s.glow(508, 214, 40, RED)
    for i in range(4):
        s.poly([(370 + i * 3, 260 - i * 5), (440 + i * 3, 260 - i * 5), (450 + i * 3, 252 - i * 5), (382 + i * 3, 252 - i * 5)], INK, 1.2)


@sc('P12-09')
def _(s):
    s.glow(560, 150, 110), s.mounts(196, 110, '#7d90a8', 5), s.stars(18, 60), s.poly([(0, 262), (640, 250), (640, 366), (0, 366)], INK, 2)
    for i in range(1, 7):
        s.line(0, 262 + i * 17, 640, 250 + i * 17, FAINT, 1.4)
    s.chair(190, 316, 1.45), s.lcrate(300, 326, 110, 46), s.radio(346, 281, .85), s.waves(410, 230, .9)
    s.book(480, 316, .95, False), s.poly([(500, 346), (630, 330), (632, 342), (502, 358)], INK, 1.7), s.hammer(516, 300, .9, -8)


# ---- people without a picture: a thing that belongs to them
@sc('cast:دانيال (28)')
def _(s):
    s.line(200, 40, 440, 40, INK, 3), s.line(320, 40, 320, 62, INK, 3)
    s.poly([(320, 62), (262, 86), (214, 250), (246, 262), (270, 180), (262, 320), (378, 320), (370, 180), (394, 262), (426, 250), (378, 86)], INK, 2.2, '#2a2c30')
    s.line(320, 66, 320, 318, INK, 1.8), s.poly([(290, 72), (320, 62), (350, 72), (320, 108)], INK, 1.8), s.rect(280, 150, 28, 30, DIM, 1.5, None), s.rect(334, 150, 28, 14, WARM, 1.6, None)
    s.line(264, 262, 376, 262, INK, 2.4), s.hatch([(340, 110), (372, 90), (370, 180), (376, 318), (344, 318)], 80, 7)


@sc('cast:لويس')
def _(s):
    s.table(280, 60, 580, False), s.cup(270, 294, 3.6, True), s.rect(360, 190, 90, 116, INK, 2.2), s.rect(392, 178, 26, 14, INK, 1.8), s.line(405, 178, 392, 60, WARM, 3), s.line(405, 178, 440, 60, WARM, 3)
    s.rect(374, 206, 62, 40, DIM, 1.6, DARK), s.line(374, 262, 436, 262, INK, 2.2), s.line(374, 278, 420, 278, DIM, 2)
    s.glow(100, 90, 90, GREEN, .05)


@sc('cast:أوين')
def _(s):
    s.table(286, 60, 580, False)
    s.curve([(230, 250), (226, 190), (260, 146), (320, 136), (380, 146), (414, 190), (410, 250)], INK, 2.4, '#2a2c30'), s.curve([(230, 250), (270, 236), (370, 236), (410, 250)], INK, 2)
    s.curve([(236, 252), (262, 276), (320, 288), (378, 276), (404, 252), (370, 238), (270, 238)], INK, 2.2, DARK, True)
    s.line(320, 138, 320, 236, DIM, 1.4), s.rect(296, 180, 48, 26, WARM, 1.8), s.dot(320, 136, 5, INK), s.hatch([(350, 150), (384, 150), (412, 196), (408, 246), (356, 236)], 70, 7)


@sc('cast:الرقيب راي')
def _(s):
    s.table(286, 60, 580, False), s.cup(250, 300, 4)
    s.poly([(330, 300), (344, 180), (440, 186), (430, 304)], INK, 2, '#28292d')
    for i in range(7):
        s.line(354, 202 + i * 13, 420 - s.r.uniform(0, 26), 205 + i * 13, WARM if i == 2 else DIM, 2)
    s.curve([(300, 60), (340, 120), (400, 130), (450, 60)], INK, 1.6)
    for x in (366, 392):
        s.rect(x, 128, 20, 36, INK, 1.8)


# ---- part openers
@sc('part:P0')
def _(s): s.stars(40, 200), s.tower(320, 340, 320, RED), s.blocks(366, 60, 0, 640)


@sc('part:P1')
def _(s):
    for x, h in ((40, 280), (120, 220), (540, 240), (610, 300)):
        s.pine(x, 290, h, FAINT)
    s.ground(290), s.poly([(210, 340), (222, 240), (418, 240), (432, 340)], INK, 2.2), s.ell(320, 240, 98, 22, INK, 2), s.ell(320, 240, 60, 13, DIM, 1.2, 'none'), s.ell(320, 240, 26, 6, DIM, 1.2, 'none'), s.hrect(350, 262, 76, 76, 90, 8)
    s.poly([(316, 244), (270, 190), (300, 150), (352, 176), (338, 210)], INK, 2.4), s.line(326, 168, 452, 50, WARM, 8)


@sc('part:P2')
def _(s): s.stars(40, 140), s.tower(180, 270, 250, GREEN, DIM), s.ground(276), s.fire(310, 330, 2.6)


@sc('part:P3')
def _(s): s.moon(380, 60, 22), s.stars(40, 130), s.hills(310, 50, FAINT), s.arrow(130, 100, 400, 214), s.arrow(131, 101, 401, 215)


@sc('part:P4')
def _(s): s.moon(140, 60, 24), s.ground(320), s.flower(280, 344, 3.1), s.flower(382, 346, 1.5), s.flower(150, 346, 1.3)


@sc('part:P5')
def _(s): s.chain([(20, 60), (180, 190), (330, 226), (480, 180), (630, 40)], 19), s.chain([(330, 226), (330, 370)], 19)


@sc('part:P6')
def _(s):
    s.moon(240, 60, 20), s.stars(30, 130), s.watchtower(136, 210, 110, lit=True), s.rect(320, 126, 90, 84, INK, 1.6), s.heart(365, 158, 1.1), s.hrect(388, 128, 20, 80, 90, 5), s.ground(214, n=8)
    for a, b in (((206, 366), (130, 222)), ((250, 300), (156, 220)), ((250, 300), (344, 220)), ((296, 366), (372, 220))):
        s.curve([a, ((a[0] + b[0]) / 2 + 8, (a[1] + b[1]) / 2 + 10), b], INK, 2.2)


@sc('part:P7')
def _(s): s.glow(320, 200, 170), s.gate(170, 330, 300, 270, gap=1), s.line(230, 366, 300, 300, DIM), s.line(410, 366, 340, 300, DIM), s.ell(320, 210, 34, c=WARM, w=2, fill='#7a5522')


@sc('part:P8')
def _(s):
    s.stars(26, 90), s.rect(125, 130, 290, 180, INK, 2), s.poly([(110, 130), (270, 60), (430, 130)], INK, 2), s.hatch([(110, 130), (270, 60), (430, 130)], 15, 8), s.rect(244, 220, 52, 90, INK, 2, DARK)
    for x in (138, 192, 310, 364):
        s.glow(x + 20, 190, 34), s.rect(x, 170, 40, 44, INK, 1.6, WARM, .85), s.line(x + 20, 170, x + 20, 214, INK)
    s.ell(270, 104, 14, c=INK), s.line(270, 104, 270, 95, INK), s.line(270, 104, 277, 106, INK), s.ground(312)


@sc('part:P9')
def _(s): s.glow(170, 230, 110), s.ell(170, 230, 26, c=WARM, w=1.8, fill='#5a3f1a'), s.hills(276, 20), s.ground(284), s.tree(300, 336, 340), s.curve([(292, 250), (302, 256), (314, 248)], WARM, 3), s.curve([(312, 250), (336, 280), (328, 336), (352, 346)], WARM, 2.4)


@sc('part:P10')
def _(s): s.stars(40, 110), s.hills(260, 50, FAINT), s.citadel(110, 310, 310, 260), s.ground(312)


@sc('part:P11')
def _(s): s.glow(320, 180, 210, RED, .05), s.armoured(200, 330, 240, 300), s.line(0, 330, 640, 330, INK), s.dot(170, 60, 8, RED), s.dot(470, 60, 8, RED)


@sc('part:P12')
def _(s): s.glow(160, 130, 140), s.ell(160, 130, 36, c=WARM, w=2, fill='#7a5522'), s.hills(230, 26), s.ground(270), s.chair(296, 340, 2.5)


# ---- places
@sc('place:city')
def _(s): s.tower(330, 300, 270, GREEN), s.blocks(330, 130, 0, 640), s.line(0, 330, 640, 330, INK)


@sc('place:citadel')
def _(s): s.stars(20, 90), s.citadel(60, 320, 520, 280), s.line(0, 320, 640, 320, INK)


@sc('place:forest')
def _(s):
    s.mounts(210, 120, FAINT)
    for x, h in ((40, 220), (120, 260), (210, 190), (430, 230), (520, 280), (600, 210)):
        s.pine(x, 320, h)
    s.house(270, 324, 110, 54, lit=True), s.line(0, 324, 640, 324, INK)


@sc('place:haven')
def _(s): s.tower(470, 300, 280, None), s.house(60, 306, 130, 70), s.fire(300, 330, 1.5), s.line(0, 306, 640, 306, DIM)


@sc('place:farm')
def _(s): s.watchtower(110, 310, 190), s.watchtower(540, 310, 190), s.house(230, 310, 180, 90), s.fence(324, 50, 0, 640, 40)


@sc('place:lab')
def _(s):
    s.tower(320, 310, 290, RED), s.blocks(320, 100, 60, 250), s.blocks(320, 110, 390, 580)
    for x in (120, 470):
        s.rect(x, 130, 18, 100, INK, 1.6), s.curve([(x + 9, 126), (x + 26, 100), (x + 8, 80), (x + 34, 50)], DIM, 2)
    s.line(0, 320, 640, 320, INK)


def draw(name, k=1.0, cls='', fade=None, shift=0):
    s = S(name, k)
    SC[name](s)
    if shift:
        s.o = ['<g transform="translate(%d 0)">' % shift] + s.o + ['</g>']
    if fade:  # the drawing sinks into the page where the words stand
        a, b = fade
        s.o.append('<rect x="%d" y="-20" width="%d" height="400" fill="url(#fd)"/><rect x="%d" y="-20" width="400" height="400" fill="%s"/>' % (a, b - a + 1, b, BG))
    return '<svg class="%s" viewBox="0 0 640 360" preserveAspectRatio="xMidYMid slice" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (cls, ''.join(s.o))


if __name__ == '__main__':  # contact sheet of every drawing
    import sys
    h = DEFS + '<body style="background:#111;color:#ccc;margin:0;display:grid;grid-template-columns:repeat(5,380px);gap:4px;font:14px sans-serif">'
    a, b = int(sys.argv[2]), int(sys.argv[3])
    for n in sorted(SC)[a:b]:
        h += '<div style="background:%s">%s<div>%s</div></div>' % (BG, draw(n).replace('<svg ', '<svg width="380" '), n)
    open(sys.argv[1], 'w', encoding='utf8').write('<meta charset=utf8>' + h)
