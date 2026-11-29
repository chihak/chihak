"""Reusable set and prop builders for the cel style.

Sets are drawn on a SET_W x SET_H canvas (bigger than the 1080x1920 frame so the camera can
move). Each set returns layers {"back":svg, "mid":svg, "front":svg} for parallax.
Light is always two flat tones split by hard diagonal edges.
"""
import math
from kit import INK, INK_RED, blob, ink, ellipse_pts, rect_pts, poly, ticks, dots, dash_rows, cracks, glint, rng

SET_W, SET_H = 1500, 2400

PALETTES = {
    # night: lit surfaces pink/salmon, shadow cobalt
    "night": dict(wall="#3a4fae", wall_lit="#f29a8a", floor="#2b3a85", floor_lit="#e88576", sky="#1e2a6e", moon="#f6ecd2", trim="#24306e", wood="#7d3f39"),
    # day: pale blue sky, warm sunlit, blue-violet shadows
    "day": dict(wall="#8f8fd0", wall_lit="#f4d7a8", floor="#7b74b8", floor_lit="#eec48e", sky="#b9d3f2", moon="#fff7e0", trim="#5b5a9a", wood="#b0603e"),
    # interior: cool room with one warm shaft
    "interior": dict(wall="#56659f", wall_lit="#f3c99a", floor="#40497e", floor_lit="#e5aa77", sky="#cfe0f5", moon="#fff7e0", trim="#343d6e", wood="#9a5a3c"),
    # sickly: hospital green-grey with sour light
    # theatre: tiled operating room, mint walls, hard white lamp light
    "theatre": dict(wall="#3f8f8a", wall_lit="#eef0d8", floor="#2c625f", floor_lit="#d9e2c4", sky="#cfe8e4", moon="#fff7e0", trim="#22504c", wood="#6b4a3a"),
    # xray: dark basement, olive-black with a sour green glow
    "xray": dict(wall="#2c3a33", wall_lit="#b8e08a", floor="#1d2823", floor_lit="#8fb86a", sky="#3d5a48", moon="#e8ffd0", trim="#141c18", wood="#4a3a2a"),
    "ward": dict(wall="#5e7f86", wall_lit="#e9dcae", floor="#3e5a63", floor_lit="#d6c38c", sky="#d7e6e0", moon="#fff7e0", trim="#36525a", wood="#8b5a3c"),
}


def _floor(p, y0, seed):
    out = poly([(0, y0), (SET_W, y0), (SET_W, SET_H), (0, SET_H)], p["floor"], seed)
    for i in range(9):
        y = y0 + (SET_H - y0) * (i / 9) ** 1.4
        out += ink([(0, y), (SET_W / 2, y + 3), (SET_W, y)], 2.4, seed + i, INK, taper=False, opacity=0.35)
    for i in range(-8, 9):
        out += ink([(SET_W / 2 + i * 40, y0), (SET_W / 2 + i * 260, SET_H)], 2.0, seed + 40 + i, INK, taper=False, opacity=0.25)
    out += ticks(0, y0, SET_W, SET_H, 80, seed + 90, 10, 2.0, INK, opacity=0.25)
    return out


def _shaft(p, x0, x1, y_top, seed, spread=500):
    """Warm light patch falling from a window/door, hard diagonal edges."""
    return poly([(x0, y_top), (x1, y_top), (x1 + spread * 0.7, SET_H), (x0 + spread * 0.5, SET_H)], p["floor_lit"], seed, opacity=0.5)


def window(x, y, w, h, p, seed, night=False):
    out = blob(rect_pts(x - 18, y - 18, w + 36, h + 36, 2), p["trim"], 5, seed)
    out += poly(rect_pts(x, y, w, h, 1), p["sky"], seed + 1, 0.3)
    if night:
        out += blob(ellipse_pts(x + w * 0.65, y + h * 0.3, 70, 70, 14, seed + 2), p["moon"], 0, seed)
        out += blob(ellipse_pts(x + w * 0.65, y + h * 0.3, 52, 52, 14, seed + 3), "#fffaf0", 3, seed + 4)
        out += dots(x, y, x + w, y + h * 0.7, 18, seed + 5, 2.5, "#fff6d8", 0.9)
    out += ink([(x + w / 2, y), (x + w / 2, y + h)], 9, seed + 6, INK, taper=False)
    out += ink([(x, y + h / 2), (x + w, y + h / 2)], 9, seed + 7, INK, taper=False)
    return out


def door(x, y, w, h, p, seed, open_=False):
    out = blob(rect_pts(x - 16, y - 16, w + 32, h + 16, 2), p["trim"], 5, seed)
    if open_:
        out += poly(rect_pts(x, y, w, h, 1), "#120a10", seed + 1)
    else:
        out += blob(rect_pts(x, y, w, h, 2), p["wood"], 5, seed + 2)
        out += ticks(x + 10, y + 10, x + w - 10, y + h - 10, 30, seed + 3, 16, 2.0, INK, angle=math.pi / 2, opacity=0.5)
        out += blob(ellipse_pts(x + w - 30, y + h / 2, 10, 10, 8, seed + 4), "#e8b83a", 3, seed + 5)
        out += glint(x + w - 33, y + h / 2 - 3, 7)
    return out


def bed(x, y, p, seed, sheet="#efe4cc", occupant=None, blanket="#b9a27a"):
    """Iron hospital bed seen 3/4 from the foot. occupant: dict(skin=, hair=) draws a patient."""
    out = ""
    # iron head frame behind the pillow
    out += ink([(x + 8, y - 150), (x + 8, y + 250)], 9, seed, INK, taper=False)
    out += ink([(x + 150, y - 160), (x + 150, y + 30)], 9, seed + 1, INK, taper=False)
    out += ink([(x + 8, y - 150), (x + 80, y - 175), (x + 150, y - 160)], 8, seed + 2, INK, taper=False)
    for k in range(3):
        out += ink([(x + 40 + k * 35, y - 160), (x + 40 + k * 35, y - 10)], 4, seed + 3 + k, INK, taper=False, opacity=0.8)
    # mattress block (top + front face)
    top = [(x, y), (x + 150, y - 30), (x + 400, y + 40), (x + 250, y + 90)]
    out += blob(top, sheet, 5, seed + 10, wobble=0.6)
    out += blob([(x, y), (x + 250, y + 90), (x + 250, y + 150), (x, y + 60)], "#d8ccb0", 5, seed + 11, wobble=0.6)
    out += blob([(x + 250, y + 90), (x + 400, y + 40), (x + 400, y + 100), (x + 250, y + 150)], "#c4b796", 5, seed + 12, wobble=0.6)
    # blanket over the lower two thirds
    out += blob([(x + 70, y + 30), (x + 200, y + 2), (x + 400, y + 44), (x + 260, y + 92)], blanket, 4, seed + 13, wobble=0.8)
    out += dash_rows(x + 120, y + 30, x + 360, y + 80, 3, seed + 14, 12, 16, 2.0, INK, 0.35)
    # pillow
    out += blob(ellipse_pts(x + 70, y + 2, 55, 26, 10, seed + 15, 0.05, -0.2), "#fffaf0", 4, seed + 16)
    if occupant:
        out += blob(ellipse_pts(x + 72, y - 18, 30, 34, 12, seed + 17, 0.08), occupant.get("skin", "#f0a087"), 4, seed + 18)
        out += blob([(x + 40, y - 30), (x + 72, y - 56), (x + 104, y - 30), (x + 96, y - 10), (x + 48, y - 10)], occupant.get("hair", "#3b2a1e"), 3, seed + 19)
        out += ink([(x + 60, y - 14), (x + 68, y - 10)], 3, seed + 20)
        out += ink([(x + 78, y - 14), (x + 86, y - 10)], 3, seed + 21)
    # legs
    for dx, dy in ((0, 60), (250, 150), (400, 100)):
        out += ink([(x + dx, y + dy), (x + dx + 2, y + dy + 110)], 8, seed + 30 + dx, INK, taper=False)
    return out


def table(x, y, w, p, seed, top="#9a5a3c", cloth=None):
    out = blob([(x, y), (x + w, y - 10), (x + w + 20, y + 50), (x - 20, y + 60)], cloth or top, 5, seed)
    out += ticks(x, y, x + w, y + 50, 20, seed + 1, 18, 2.0, INK, angle=0.05, opacity=0.4)
    for dx in (0, w):
        out += blob(rect_pts(x + dx - 14, y + 50, 28, 230, 1), p["wood"], 4, seed + 2 + dx)
    return out


def lamp(x, y, seed, lit=True):
    out = ink([(x, 0), (x, y - 60)], 4, seed, INK, taper=False)
    out += blob([(x - 70, y), (x + 70, y), (x + 30, y - 70), (x - 30, y - 70)], "#2a3a4a", 5, seed + 1)
    if lit:
        out += blob(ellipse_pts(x, y + 8, 26, 16, 10, seed + 2), "#fff2b8", 3, seed + 3)
        out += glint(x + 6, y + 6, 16)
    return out


def basin(x, y, seed, liquid="#bfe3d6"):
    out = blob([(x - 110, y), (x + 110, y), (x + 80, y + 90), (x - 80, y + 90)], "#e8eef0", 5, seed)
    out += blob(ellipse_pts(x, y + 4, 100, 18, 12, seed + 1), liquid, 3, seed + 2)
    out += glint(x + 40, y, 12)
    return out


def bottle(x, y, seed, label="", glass="#9ec7b4"):
    out = blob([(x - 40, y), (x + 40, y), (x + 44, y + 150), (x - 44, y + 150)], glass, 5, seed, opacity=0.95)
    out += blob(rect_pts(x - 16, y - 50, 32, 52, 1), glass, 4, seed + 1)
    out += blob(rect_pts(x - 22, y - 66, 44, 20, 1), "#7a4b2a", 4, seed + 2)
    out += blob(rect_pts(x - 34, y + 50, 68, 50, 1), "#f3e6c8", 3, seed + 3)
    out += glint(x - 20, y + 20, 12)
    return out


def scalpel(x, y, seed, angle=-0.4, blood=True):
    c, s = math.cos(angle), math.sin(angle)
    def T(px, py):
        return (x + px * c - py * s, y + px * s + py * c)
    out = blob([T(0, -10), T(160, -12), T(170, 8), T(0, 10)], "#3a2c26", 4, seed)
    out += blob([T(170, -8), T(280, -4), T(300, 6), T(170, 8)], "#dfe6ea", 4, seed + 1)
    if blood:
        out += blob([T(250, -2), T(300, 6), T(260, 8)], "#b3192b", 0, seed + 2)
    out += glint(*T(220, -6), 14)
    return out


def letters(x, y, n, seed):
    r = rng(seed)
    out = ""
    for i in range(n):
        a = r.uniform(-0.3, 0.3)
        px, py = x + r.uniform(-80, 80), y + r.uniform(-40, 40) - i * 6
        w, h = 200, 140
        c, s = math.cos(a), math.sin(a)
        pts = [(px + dx * c - dy * s, py + dx * s + dy * c) for dx, dy in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]]
        out += blob(pts, "#f4ead2", 3, seed + i)
        for k in range(4):
            yy = -h / 2 + 30 + k * 24
            out += ink([(px + (-w / 2 + 24) * c - yy * s, py + (-w / 2 + 24) * s + yy * c),
                        (px + (w / 2 - 30) * c - yy * s, py + (w / 2 - 30) * s + yy * c)], 2.4, seed + 30 + i * 5 + k, INK_RED, opacity=0.7)
    return out


def candle(x, y, seed):
    out = blob(rect_pts(x - 16, y - 90, 32, 90, 1), "#f3e6c8", 4, seed)
    out += blob([(x, y - 140), (x + 14, y - 100), (x, y - 88), (x - 14, y - 100)], "#ffd166", 3, seed + 1)
    out += glint(x, y - 112, 16)
    return out


def interior(pal="interior", seed=1, windows=((1050, 520, 260, 360),), doors=(), night=False, floor_y=1350, extras_back="", extras_mid="", extras_front=""):
    p = PALETTES[pal]
    back = poly([(0, 0), (SET_W, 0), (SET_W, floor_y), (0, floor_y)], p["wall"], seed)
    # lit diagonal plane on the wall
    back += poly([(SET_W * 0.55, 0), (SET_W, 0), (SET_W, floor_y * 0.55), (SET_W * 0.78, floor_y)], p["wall_lit"], seed + 1, opacity=0.32)
    back += dash_rows(0, 120, SET_W, floor_y - 40, 10, seed + 2, 60, 80, 2.2, INK, 0.18)
    back += cracks(220, 400, 160, seed + 3, 2.4)
    back += ink([(0, floor_y - 60), (SET_W, floor_y - 66)], 10, seed + 4, p["trim"], taper=False)
    for (x, y, w, h) in windows:
        back += window(x, y, w, h, p, seed + 10 + x, night)
    for (x, y, w, h, op) in doors:
        back += door(x, y, w, h, p, seed + 20 + x, op)
    back += _floor(p, floor_y, seed + 30)
    for (x, y, w, h) in windows:
        back += _shaft(p, x, x + w, floor_y, seed + 40 + x, spread=-420 if x > SET_W / 2 else 420)
    return {"back": back + extras_back, "mid": extras_mid, "front": extras_front}


def street(pal="night", seed=1, extras_mid="", extras_front=""):
    p = PALETTES[pal]
    back = poly([(0, 0), (SET_W, 0), (SET_W, 1300), (0, 1300)], p["sky"], seed)
    if pal == "night":
        back += blob(ellipse_pts(1150, 320, 150, 150, 18, seed + 1), p["moon"], 0, seed, opacity=0.25)
        back += blob(ellipse_pts(1150, 320, 90, 90, 16, seed + 2), "#fffaf0", 3, seed + 3)
        back += dots(0, 0, SET_W, 700, 40, seed + 4, 2.4, "#fff6d8", 0.9)
    r = rng(seed)
    x = -40
    i = 0
    while x < SET_W:
        w = r.uniform(240, 380)
        h = r.uniform(700, 1100)
        col = p["wall"] if i % 2 else p["trim"]
        back += blob(rect_pts(x, 1300 - h, w, h + 40, 2), col, 5, seed + 10 + i)
        back += poly([(x + w * 0.5, 1300 - h), (x + w, 1300 - h), (x + w, 1300)], p["wall_lit"], seed + 30 + i, opacity=0.45)
        for wy in range(int(1300 - h + 80), 1220, 170):
            for wx in (x + 40, x + w - 110):
                lit = r.random() < 0.4
                back += blob(rect_pts(wx, wy, 70, 100, 1), "#ffd88a" if lit else "#1b2250", 3, seed + int(wx + wy))
        back += dash_rows(x + 10, 1300 - h + 40, x + w - 10, 1290, 8, seed + 50 + i, 30, 40, 2.0, INK, 0.2)
        x += w - 10
        i += 1
    back += poly([(0, 1300), (SET_W, 1300), (SET_W, SET_H), (0, SET_H)], p["floor"], seed + 60)
    for row in range(14):
        y = 1300 + row * 80 + row * row * 2
        off = 40 if row % 2 else 0
        for cx_ in range(-off, SET_W, 120):
            back += ink([(cx_, y), (cx_ + 100, y + 4)], 2.0, seed + 70 + row * 50 + cx_, INK, opacity=0.35)
    back += poly([(300, 1300), (900, 1300), (SET_W, SET_H), (0, SET_H)], p["floor_lit"], seed + 80, opacity=0.4)
    return {"back": back, "mid": extras_mid, "front": extras_front}


# ---------------------------------------------------------------- props added for h002 (cardiac catheter story)

def catheter(pts, seed, color="#b5532c", w=9):
    """A thin rubber tube along a path: dark ink core with a lighter highlight."""
    out = ink(pts, w + 5, seed, INK, taper=False, wobble=0.3)
    out += ink(pts, w, seed + 1, color, taper=False, wobble=0.3)
    out += ink([(x - 2, y - 3) for x, y in pts], max(2, w * 0.25), seed + 2, "#f3b48e", taper=False, wobble=0.2, opacity=0.8)
    return out


def xray_film(x, y, w, h, seed, cath=True, glow="#d8f5c0"):
    """Back-lit chest film on a light box: ribs, spine, heart shadow, and the catheter line."""
    out = blob(rect_pts(x - 24, y - 24, w + 48, h + 48, 2), "#2a2a2a", 5, seed)
    out += poly(rect_pts(x, y, w, h, 1), "#0e1512", seed + 1)
    cx = x + w / 2
    out += blob(ellipse_pts(cx, y + h * 0.5, w * 0.42, h * 0.46, 16, seed + 2), "#33473d", 0, seed + 3, opacity=0.9)
    out += blob(rect_pts(cx - 16, y + 20, 32, h - 40, 2), glow, 0, seed + 4, opacity=0.55)
    for i in range(7):
        yy = y + h * 0.16 + i * h * 0.1
        for side in (-1, 1):
            out += ink([(cx + side * 20, yy), (cx + side * w * 0.22, yy - h * 0.04), (cx + side * w * 0.38, yy + h * 0.03), (cx + side * w * 0.4, yy + h * 0.1)],
                       7, seed + 10 + i * 2 + side, glow, taper=True, wobble=0.4, opacity=0.75)
    out += ink([(cx - w * 0.36, y + h * 0.1), (cx - 16, y + h * 0.14)], 8, seed + 30, glow, opacity=0.8)
    out += ink([(cx + w * 0.36, y + h * 0.1), (cx + 16, y + h * 0.14)], 8, seed + 31, glow, opacity=0.8)
    out += blob([(cx - w * 0.12, y + h * 0.48), (cx + w * 0.05, y + h * 0.42), (cx + w * 0.3, y + h * 0.58), (cx + w * 0.22, y + h * 0.82), (cx - w * 0.14, y + h * 0.8)],
                glow, 0, seed + 32, opacity=0.4)
    if cath:
        pts = [(x + 10, y + h * 0.2), (cx - w * 0.3, y + h * 0.22), (cx - w * 0.12, y + h * 0.26), (cx - w * 0.05, y + h * 0.4), (cx - w * 0.04, y + h * 0.58)]
        out += ink(pts, 7, seed + 40, "#ffffff", taper=False, wobble=0.2, opacity=0.95)
        out += blob(ellipse_pts(cx - w * 0.04, y + h * 0.58, 9, 9, 8, seed + 41), "#ffffff", 0, seed + 42)
    out += glint(x + w - 30, y + 30, 16)
    return out


def light_box(x, y, w, h, seed):
    """Wall light box frame glow for the X-ray room."""
    out = blob(rect_pts(x - 40, y - 40, w + 80, h + 80, 2), "#d9f2c6", 0, seed, opacity=0.25)
    return out


def op_table(x, y, w, p, seed, sheet="#e8efe8"):
    """Iron operating table with a white sheet and a crank wheel."""
    out = blob(rect_pts(x + w * 0.4, y + 40, 60, 260, 1), "#4a5a5e", 4, seed)
    out += blob([(x + w * 0.25, y + 300), (x + w * 0.75, y + 300), (x + w * 0.8, y + 330), (x + w * 0.2, y + 330)], "#3a474a", 4, seed + 1)
    out += blob([(x, y), (x + w, y - 8), (x + w + 16, y + 56), (x - 16, y + 62)], sheet, 5, seed + 2)
    out += ticks(x, y, x + w, y + 56, 14, seed + 3, 22, 2.0, INK, angle=0.4, opacity=0.3)
    out += blob(ellipse_pts(x + w * 0.4 + 30, y + 160, 44, 44, 12, seed + 4), "#6a7a7e", 4, seed + 5)
    out += ink([(x + w * 0.4 - 14, y + 160), (x + w * 0.4 + 74, y + 160)], 4, seed + 6)
    out += ink([(x + w * 0.4 + 30, y + 116), (x + w * 0.4 + 30, y + 204)], 4, seed + 7)
    return out


def strap(x0, y0, x1, y1, seed):
    """Leather restraint strap with a brass buckle."""
    out = ink([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 6), (x1, y1)], 26, seed, INK, taper=False, wobble=0.3)
    out += ink([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + 6), (x1, y1)], 18, seed + 1, "#7a4a2a", taper=False, wobble=0.3)
    bx, by = (x0 + x1) / 2, (y0 + y1) / 2 + 6
    out += blob(rect_pts(bx - 22, by - 20, 44, 40, 1), "#e8b83a", 4, seed + 2)
    out += glint(bx - 8, by - 8, 9)
    return out


def instrument_tray(x, y, seed):
    out = blob([(x - 160, y), (x + 160, y - 4), (x + 150, y + 40), (x - 150, y + 44)], "#c9d2d4", 5, seed)
    for i in range(4):
        out += ink([(x - 120 + i * 70, y + 18), (x - 70 + i * 70, y + 8)], 6, seed + 1 + i, "#eef3f4", taper=True)
        out += ink([(x - 120 + i * 70, y + 18), (x - 70 + i * 70, y + 8)], 2, seed + 10 + i, INK, opacity=0.6)
    out += glint(x + 100, y + 6, 10)
    return out


def syringe(x, y, seed, angle=-0.3, length=260):
    c, s = math.cos(angle), math.sin(angle)
    def T(px, py):
        return (x + px * c - py * s, y + px * s + py * c)
    L = length
    out = blob([T(0, -26), T(L * 0.62, -26), T(L * 0.62, 26), T(0, 26)], "#e6f2f4", 5, seed, opacity=0.95)
    out += blob([T(L * 0.05, -18), T(L * 0.45, -18), T(L * 0.45, 18), T(L * 0.05, 18)], "#bfe3f0", 0, seed + 1, opacity=0.8)
    out += blob([T(-L * 0.25, -8), T(0, -8), T(0, 8), T(-L * 0.25, 8)], "#9aa6aa", 4, seed + 2)
    out += blob([T(-L * 0.3, -30), T(-L * 0.25, -30), T(-L * 0.25, 30), T(-L * 0.3, 30)], "#9aa6aa", 4, seed + 3)
    out += ink([T(L * 0.62, 0), T(L, 0)], 4, seed + 4, "#dfe6ea", taper=True)
    for i in range(1, 5):
        out += ink([T(L * 0.1 * i, -26), T(L * 0.1 * i, -10)], 2, seed + 5 + i)
    out += glint(*T(L * 0.3, -12), 10)
    return out


def medal(x, y, r, seed, ribbon="#2b3f8f"):
    """Gold prize medal on a ribbon (no real insignia)."""
    out = blob([(x - r * 0.5, y - r * 2.4), (x - r * 0.1, y - r * 2.4), (x + r * 0.1, y - r * 0.8), (x - r * 0.3, y - r * 0.8)], ribbon, 4, seed)
    out += blob([(x + r * 0.1, y - r * 2.4), (x + r * 0.5, y - r * 2.4), (x + r * 0.3, y - r * 0.8), (x - r * 0.1, y - r * 0.8)], "#7a1e1e", 4, seed + 1)
    out += blob(ellipse_pts(x, y, r, r, 18, seed + 2), "#e8b83a", 6, seed + 3)
    out += blob(ellipse_pts(x, y, r * 0.75, r * 0.75, 16, seed + 4), "#f6d36a", 3, seed + 5)
    out += blob(ellipse_pts(x - r * 0.05, y - r * 0.05, r * 0.3, r * 0.36, 10, seed + 6), "#c9962a", 3, seed + 7)
    out += glint(x - r * 0.4, y - r * 0.4, r * 0.25)
    return out


def journal(x, y, seed, angle=0.08, title_bars=3):
    """An open journal with a small chest-film figure printed on the right page."""
    c, s = math.cos(angle), math.sin(angle)
    def T(px, py):
        return (x + px * c - py * s, y + px * s + py * c)
    out = blob([T(-260, -170), T(0, -150), T(260, -170), T(270, 170), T(0, 186), T(-270, 170)], "#f4ead2", 5, seed)
    out += ink([T(0, -150), T(0, 186)], 4, seed + 1)
    for k in range(8):
        yy = -120 + k * 34
        out += ink([T(-230, yy), T(-30, yy + 2)], 3, seed + 10 + k, INK, opacity=0.55)
    out += blob([T(40, -120), T(230, -124), T(230, 120), T(40, 124)], "#1a221e", 3, seed + 40)
    out += ink([T(135, -100), T(135, 100)], 6, seed + 41, "#cfe8c0", opacity=0.6)
    out += ink([T(60, -70), T(110, -60), T(125, 0), T(126, 40)], 4, seed + 42, "#ffffff")
    return out
