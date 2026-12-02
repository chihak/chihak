"""Ink kit for the Sketch Clinic "cel" style: old hand-inked cartoon look, drawn fully in code.

Every line is a filled variable-width polygon (never SVG stroke): Catmull-Rom smoothing,
pressure swell, tapered ends, slight wobble. Shapes get jittered hand-cut edges.
All randomness is seeded so a part redraws identically every time.
"""
import math
import random

INK = "#170b08"       # warm sepia-black
INK_RED = "#4d140a"   # finest strokes
CREAM = "#f3e6c8"


def rng(seed):
    return random.Random(seed)


def catmull(pts, n=6, closed=False):
    """Catmull-Rom spline through pts."""
    if len(pts) < 3:
        return list(pts)
    P = list(pts)
    if closed:
        P = [P[-1]] + P + [P[0], P[1]]
    else:
        P = [P[0]] + P + [P[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    if not closed:
        out.append(P[-2])
    return out


def jitter(pts, amt, seed):
    r = rng(seed)
    return [(x + r.uniform(-amt, amt), y + r.uniform(-amt, amt)) for x, y in pts]


def _d(poly):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in poly) + " Z"


def ink(pts, w=4.0, seed=1, color=INK, taper=True, wobble=0.6, opacity=1.0, smooth=6):
    """Open ink stroke as a filled variable-width polygon."""
    r = rng(seed)
    pts = jitter(pts, wobble, seed)
    sp = catmull(pts, smooth) if len(pts) > 2 else pts
    if len(sp) < 2:
        return ""
    n = len(sp)
    left, right = [], []
    for i, (x, y) in enumerate(sp):
        a = sp[max(i - 1, 0)]
        b = sp[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        t = i / (n - 1)
        p = math.sin(math.pi * t) ** 0.6 if taper else 1.0
        p = max(p, 0.08 if taper else 1.0)
        ww = w * p * (0.8 + 0.4 * r.random()) / 2
        left.append((x + nx * ww, y + ny * ww))
        right.append((x - nx * ww, y - ny * ww))
    op = f' fill-opacity="{opacity}"' if opacity < 1 else ""
    return f'<path d="{_d(left + right[::-1])}" fill="{color}"{op}/>'


def outline(pts, w=4.0, seed=1, color=INK, wobble=0.8):
    """Closed outline drawn as two overlapping tapered strokes (looks hand-inked)."""
    sp = catmull(jitter(pts, wobble, seed), 5, closed=True)
    n = len(sp)
    h = n // 2
    a = sp[: h + 3]
    b = sp[h - 2:] + sp[:3]
    return ink(a, w, seed + 7, color, wobble=0.3, smooth=1) + ink(b, w, seed + 11, color, wobble=0.3, smooth=1)


def blob(pts, fill, w=4.0, seed=1, line=True, wobble=1.2, color=INK, opacity=1.0):
    """Flat-filled hand-cut shape with an ink outline."""
    sp = catmull(jitter(pts, wobble, seed), 5, closed=True)
    op = f' fill-opacity="{opacity}"' if opacity < 1 else ""
    s = f'<path d="{_d(sp)}" fill="{fill}"{op}/>'
    if line and w > 0:
        s += outline(pts, w, seed + 3, color)
    return s


def ellipse_pts(cx, cy, rx, ry, n=14, seed=0, lump=0.0, rot=0.0):
    r = rng(seed)
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + r.uniform(-lump, lump)
        x, y = rx * k * math.cos(a), ry * k * math.sin(a)
        c, s = math.cos(rot), math.sin(rot)
        out.append((cx + x * c - y * s, cy + x * s + y * c))
    return out


def rect_pts(x, y, w, h, n=3):
    pts = []
    for i in range(n):
        pts.append((x + w * i / n, y))
    for i in range(n):
        pts.append((x + w, y + h * i / n))
    for i in range(n):
        pts.append((x + w - w * i / n, y + h))
    for i in range(n):
        pts.append((x, y + h - h * i / n))
    return pts


def poly(pts, fill, seed=1, wobble=0.8, opacity=1.0):
    """Hard-edged flat polygon (no smoothing): light shafts, shadow planes."""
    op = f' fill-opacity="{opacity}"' if opacity < 1 else ""
    return f'<path d="{_d(jitter(pts, wobble, seed))}" fill="{fill}"{op}/>'


def ticks(x0, y0, x1, y1, n, seed, length=8, w=2.2, color=INK, angle=None, opacity=0.85):
    """Short tick marks scattered in a box (pores, stubble, grain)."""
    r = rng(seed)
    s = ""
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        a = angle if angle is not None else r.uniform(-1.2, 1.2) - math.pi / 2
        a += r.uniform(-0.3, 0.3)
        L = length * r.uniform(0.6, 1.2)
        s += ink([(x, y), (x + L * math.cos(a) / 2, y + L * math.sin(a) / 2), (x + L * math.cos(a), y + L * math.sin(a))],
                 w, seed * 31 + i, color, wobble=0.2, opacity=opacity, smooth=2)
    return s


def dots(x0, y0, x1, y1, n, seed, r_=2.0, color=INK, opacity=0.8):
    r = rng(seed)
    s = ""
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        rr = r_ * r.uniform(0.6, 1.3)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{color}" fill-opacity="{opacity}"/>'
    return s


def dash_rows(x0, y0, x1, y1, rows, seed, dash=10, gap=8, w=2.2, color=INK, opacity=0.7):
    """Rows of small dashes for knit, wool, fur, brick hints."""
    r = rng(seed)
    s = ""
    for j in range(rows):
        y = y0 + (y1 - y0) * (j + 0.5) / rows
        x = x0 + r.uniform(0, gap)
        while x < x1 - dash:
            s += ink([(x, y + r.uniform(-1, 1)), (x + dash, y + r.uniform(-1.5, 1.5))], w, seed + j * 97 + int(x), color,
                     wobble=0.3, opacity=opacity, smooth=1)
            x += dash + gap + r.uniform(-2, 3)
    return s


def cracks(x, y, length, seed, w=2.5, color=INK, depth=2):
    r = rng(seed)
    s = ""
    pts = [(x, y)]
    a = r.uniform(0, 2 * math.pi)
    for i in range(5):
        a += r.uniform(-0.6, 0.6)
        x += length / 5 * math.cos(a)
        y += length / 5 * math.sin(a)
        pts.append((x, y))
        if depth and r.random() < 0.35:
            s += cracks(x, y, length * 0.45, seed * 7 + i, w * 0.7, color, depth - 1)
    return ink(pts, w, seed, color, wobble=0.5) + s


def plaid(x0, y0, x1, y1, seed, step=34, color="#2b3f8f", opacity=0.55, w=3.0):
    s = ""
    x = x0 + step / 2
    i = 0
    while x < x1:
        s += ink([(x, y0), (x, y1)], w, seed + i, color, taper=False, wobble=0.5, opacity=opacity, smooth=1)
        x += step
        i += 1
    y = y0 + step / 2
    while y < y1:
        s += ink([(x0, y), (x1, y)], w, seed + i, color, taper=False, wobble=0.5, opacity=opacity, smooth=1)
        y += step
        i += 1
    return s


def glint(x, y, size=18, color="#fff6d8"):
    """Four-point sparkle on lamps, coins, blades."""
    p = [(x, y - size), (x + size * 0.18, y - size * 0.18), (x + size, y), (x + size * 0.18, y + size * 0.18),
         (x, y + size), (x - size * 0.18, y + size * 0.18), (x - size, y), (x - size * 0.18, y - size * 0.18)]
    return f'<path d="{_d(p)}" fill="{color}"/>'


def svg(w, h, body, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}{body}</svg>'
