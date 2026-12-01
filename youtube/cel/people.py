"""Parametric caricature cast for the cel style.

A character is a dict of params (see DEFAULT). `head_svg(c, expr)` and `body_svg(c, pose)`
return SVG bodies for separate layers so the renderer can swap heads (expressions) and bob
the body. Heads are big lumpy masses with small features crowded in the middle.

Canvas conventions:
  head: HEAD_W x HEAD_H, neck point at HEAD_NECK
  body: BODY_W x BODY_H, neck point at BODY_NECK, feet at the bottom edge
"""
import math
from kit import INK, INK_RED, blob, ink, ellipse_pts, ticks, dots, dash_rows, plaid, glint, rect_pts, poly

HEAD_W, HEAD_H = 520, 560
HEAD_NECK = (260, 520)
BODY_W, BODY_H = 760, 1200
BODY_NECK = (380, 300)

LILAC = "#e4d8f2"

DEFAULT = dict(
    seed=1,
    skin="#f08a6e", skin_dark="#c9604f", skin_light="#ffb39a",
    head_w=1.0, head_h=1.0, jaw=0.5, lump=0.06,
    nose="bulb", nose_size=1.0,
    hair="sides", hair_color="#2a1c14",
    facial="none", facial_color=None,
    hat=None, hat_color="#1d1a22",
    age=0.4,
    build="normal",
    coat="#2f4aa8", coat_dark="#22357c", shirt="#f4ecd8", pattern=None, pattern_color="#2b3f8f",
    collar="cravat", collar_color="#7a1e1e",
    trousers="#3a2c26",
    ring=False,
    glasses=None, glasses_color="#1d1a22",   # None | "round" | "square" (h005)
)


def C(**kw):
    c = dict(DEFAULT)
    c.update(kw)
    if c["facial_color"] is None:
        c["facial_color"] = c["hair_color"]
    return c


# ---------------------------------------------------------------- head

def _eyes(c, expr, cx, cy, sp, s):
    out = ""
    for side in (-1, 1):
        ex = cx + side * sp
        if expr == "blink":
            out += ink([(ex - 22, cy), (ex, cy + 5), (ex + 22, cy)], 5, s + side, INK)
            out += ink([(ex - 20, cy + 14), (ex + 18, cy + 15)], 2.2, s + side + 5, INK_RED, opacity=0.6)
            continue
        if expr == "shock":
            out += blob(ellipse_pts(ex, cy, 30, 32, 12, s + side), LILAC, 3.5, s + side * 3)
            out += f'<circle cx="{ex:.0f}" cy="{cy:.0f}" r="4" fill="{INK}"/>'
            continue
        ry = 13 if expr != "angry" else 10
        out += blob(ellipse_pts(ex, cy, 20, ry, 10, s + side), LILAC, 2.5, s + side * 3, wobble=0.5)
        pr = 8 if expr != "angry" else 5
        px = ex + (side * -3 if expr == "smug" else 0)
        out += f'<circle cx="{px:.0f}" cy="{cy + 1:.0f}" r="{pr}" fill="{INK}"/>'
        # hooded lid + thick lash line
        lid_y = cy - ry + (6 if expr in ("smug", "grief") else 2)
        out += ink([(ex - 25, lid_y + 3), (ex - 8, lid_y - 3), (ex + 10, lid_y - 2), (ex + 25, lid_y + 4)], 6.5, s + side * 7)
        if expr in ("smug", "grief"):
            out += blob([(ex - 22, lid_y), (ex + 22, lid_y), (ex + 20, lid_y + 9), (ex - 20, lid_y + 9)], c["skin_dark"], 0, s)
        # bags (age)
        if c["age"] > 0.3:
            out += ink([(ex - 18, cy + ry + 7), (ex, cy + ry + 12), (ex + 18, cy + ry + 6)], 2.4, s + side * 11, INK_RED, opacity=0.7)
        if c["age"] > 0.6:
            out += ink([(ex - 14, cy + ry + 16), (ex + 2, cy + ry + 20), (ex + 16, cy + ry + 15)], 2.0, s + side * 13, INK_RED, opacity=0.6)
    return out


def _brows(c, expr, cx, cy, sp, s, col):
    out = ""
    for side in (-1, 1):
        bx = cx + side * sp
        if expr == "angry":
            p = [(bx - side * 30, cy - 34), (bx, cy - 26), (bx + side * 26, cy - 12)]
        elif expr in ("shock", "fear"):
            p = [(bx - 26, cy - 52), (bx, cy - 62), (bx + 26, cy - 54)]
        elif expr == "grief":
            p = [(bx - side * 26, cy - 34), (bx, cy - 40), (bx + side * 24, cy - 50)]
        elif expr == "smug":
            p = [(bx - 24, cy - 36), (bx, cy - 44 - (8 if side == 1 else 0)), (bx + 24, cy - 38)]
        else:
            p = [(bx - 26, cy - 34), (bx, cy - 42), (bx + 26, cy - 36)]
        out += ink(p, 11, s + side * 17, col)
    return out


def _mouth(c, expr, cx, cy, s, width=1.0):
    W = 46 * width
    if expr in ("shock", "fear"):
        h = 58 if expr == "shock" else 34
        pts = ellipse_pts(cx, cy + 10, W * 0.75, h / 2, 14, s, 0.05)
        out = blob(pts, "#3a0d0a", 4, s)
        out += blob(ellipse_pts(cx, cy + 10 + h * 0.28, W * 0.45, h * 0.16, 10, s + 1), "#c2464a", 0, s)
        # top teeth row, one by one
        for i in range(-2, 3):
            tx = cx + i * W * 0.22
            out += blob(rect_pts(tx - W * 0.1, cy + 10 - h / 2 + 3, W * 0.2, 12, 1), "#f6efdc", 1.6, s + 40 + i, wobble=0.4)
        return out
    if expr in ("joy", "smug"):
        if expr == "joy":
            pts = [(cx - W, cy - 4), (cx, cy + 6), (cx + W, cy - 4), (cx + W * 0.6, cy + 30), (cx, cy + 40), (cx - W * 0.6, cy + 30)]
            out = blob(pts, "#3a0d0a", 4, s)
            for i in range(-3, 4):
                tx = cx + i * W * 0.24
                out += blob(rect_pts(tx - W * 0.11, cy + 2 + abs(i) * -1, W * 0.22, 13, 1), "#f6efdc", 1.5, s + 50 + i, wobble=0.3)
            out += blob(ellipse_pts(cx, cy + 30, W * 0.4, 7, 8, s + 2), "#c2464a", 0, s)
            return out
        return ink([(cx - W * 0.8, cy + 6), (cx - W * 0.1, cy + 10), (cx + W * 0.7, cy - 2), (cx + W * 0.95, cy - 10)], 6, s)
    if expr == "angry":
        out = blob([(cx - W * 0.8, cy + 4), (cx + W * 0.8, cy + 4), (cx + W * 0.7, cy + 22), (cx - W * 0.7, cy + 22)], "#3a0d0a", 4, s)
        for i in range(-3, 4):
            tx = cx + i * W * 0.21
            out += blob(rect_pts(tx - W * 0.1, cy + 6, W * 0.2, 14, 1), "#f6efdc", 1.4, s + 60 + i, wobble=0.3)
        return out
    if expr == "grief":
        return ink([(cx - W * 0.7, cy + 12), (cx, cy), (cx + W * 0.7, cy + 12)], 6, s)
    return ink([(cx - W * 0.6, cy + 6), (cx, cy + 9), (cx + W * 0.6, cy + 5)], 5.5, s)


def _nose(c, cx, cy, s):
    k = c["nose_size"]
    t = c["nose"]
    if t == "long":
        pts = [(cx - 6, cy - 50 * k), (cx + 14 * k, cy + 18 * k), (cx + 6, cy + 30 * k), (cx - 22 * k, cy + 26 * k), (cx - 16 * k, cy + 6)]
    elif t == "hook":
        pts = [(cx - 4, cy - 46 * k), (cx + 26 * k, cy + 4 * k), (cx + 10 * k, cy + 30 * k), (cx - 18 * k, cy + 24 * k)]
    else:  # bulb
        pts = ellipse_pts(cx, cy + 10 * k, 26 * k, 24 * k, 10, s, 0.08)
    out = blob(pts, c["skin_light"], 4, s)
    out += ink([(cx - 16 * k, cy + 24 * k), (cx - 6, cy + 30 * k)], 3, s + 3, INK_RED)
    out += ink([(cx + 10 * k, cy + 26 * k), (cx + 18 * k, cy + 22 * k)], 3, s + 4, INK_RED)
    return out


def head_svg(c, expr="neutral"):
    s = c["seed"] * 1000
    cx, cy = HEAD_W / 2, 300
    rx, ry = 150 * c["head_w"], 175 * c["head_h"]
    j = c["jaw"]
    # lumpy head mass, jaw widens the bottom
    pts = []
    for i in range(18):
        a = 2 * math.pi * i / 18 - math.pi / 2
        x, y = math.cos(a), math.sin(a)
        wid = rx * (1 + (0.35 * j if y > 0.2 else 0) * y)
        pts.append((cx + x * wid, cy + y * ry))
    from kit import jitter
    pts = jitter(pts, 9 * (1 + c["lump"] * 5), s + 1)
    out = ""
    # back hair / long hair behind head
    hc = c["hair_color"]
    if c["hair"] in ("long", "mop"):
        out += blob(ellipse_pts(cx, cy - 30, rx * 1.1, ry * 1.05, 16, s + 2, 0.08), hc, 5, s + 2)
    # ears
    for side in (-1, 1):
        out += blob(ellipse_pts(cx + side * rx * 0.98, cy + 10, 26, 40, 10, s + 3 + side, 0.1), c["skin"], 4, s + 5 + side)
        out += ink([(cx + side * rx * 0.98, cy - 5), (cx + side * rx * 1.02, cy + 22)], 3, s + 7 + side, INK_RED)
    out += blob(pts, c["skin"], 0, s + 9)
    from kit import catmull, _d
    cid = f"hc{s}{expr}"
    out += f'<clipPath id="{cid}"><path d="{_d(catmull(pts, 5, closed=True))}"/></clipPath><g clip-path="url(#{cid})">'
    # shade plane: one darker tone where the head throws shade (right side), one light tone on cheekbone
    shade = [(cx + rx * 0.25, cy - ry * 0.95), (cx + rx * 1.02, cy - ry * 0.4), (cx + rx * 1.02, cy + ry * 0.7),
             (cx + rx * 0.5, cy + ry * 0.98), (cx + rx * 0.62, cy + ry * 0.2)]
    out += poly(shade, c["skin_dark"], s + 10, opacity=0.55)
    out += blob(ellipse_pts(cx - rx * 0.45, cy + 30, 30, 18, 8, s + 11), c["skin_light"], 0, s, opacity=0.8)
    # pores / age ticks
    out += ticks(cx - rx * 0.6, cy + 40, cx + rx * 0.6, cy + ry * 0.7, int(10 + 18 * c["age"]), s + 12, 7, 2.0, INK_RED)
    out += "</g>"
    from kit import outline as _ol
    out += _ol(pts, 5, s + 12)
    # nose-to-jowl folds and jowls (age)
    if c["age"] > 0.35:
        for side in (-1, 1):
            out += ink([(cx + side * 40, cy + 40), (cx + side * 62, cy + 85), (cx + side * 58, cy + 120)], 3.6, s + 13 + side, INK_RED)
    if c["age"] > 0.55:
        out += ink([(cx - rx * 0.5, cy - ry * 0.55), (cx, cy - ry * 0.6), (cx + rx * 0.45, cy - ry * 0.55)], 2.6, s + 15, INK_RED, opacity=0.7)
        out += ink([(cx - rx * 0.4, cy - ry * 0.45), (cx, cy - ry * 0.5), (cx + rx * 0.4, cy - ry * 0.45)], 2.4, s + 16, INK_RED, opacity=0.6)
    if j > 0.6:
        out += ink([(cx - 70, cy + ry * 0.86), (cx, cy + ry * 0.96), (cx + 70, cy + ry * 0.86)], 3.2, s + 17, INK_RED)
    # features crowded in the middle
    ey = cy + 6
    out += _eyes(c, expr, cx, ey, 46, s + 20)
    brow_col = c["hair_color"] if c["hair"] != "bald" else INK
    out += _brows(c, expr, cx, ey, 46, s + 30, brow_col)
    if c.get("glasses"):
        gcol = c.get("glasses_color", INK)
        for side in (-1, 1):
            ex = cx + side * 48
            if c["glasses"] == "square":
                gp = rect_pts(ex - 38, ey - 30, 76, 60, 2)
            else:
                gp = ellipse_pts(ex, ey + 2, 40, 38, 16, s + 160 + side)
            out += poly(gp, "#dff3ff", s + 162 + side, opacity=0.25)
            out += ink(gp + gp[:2], 6, s + 164 + side, gcol, taper=False)
            out += ink([(ex + side * 40, ey - 6), (cx + side * rx * 0.97, ey - 16)], 4.5, s + 168 + side, gcol, taper=False)
        out += ink([(cx - 10, ey - 2), (cx, ey - 9), (cx + 10, ey - 2)], 5, s + 166, gcol, taper=False)
        out += glint(cx - 62, ey - 14, 9)
    out += _nose(c, cx, ey + 30, s + 40)
    if c.get("nose_metal"):
        # metal nose prosthesis over the bridge (h010, Tycho Brahe): a brass plate with a rivet glint
        k, ny_ = c["nose_size"], ey + 30
        mc = c.get("nose_metal_color", "#d8a83a")
        out += blob([(cx - 15 * k, ny_ - 44 * k), (cx + 9 * k, ny_ - 46 * k), (cx + 16 * k, ny_ + 2 * k), (cx + 6 * k, ny_ + 14 * k),
                     (cx - 20 * k, ny_ + 10 * k)], mc, 4, s + 44)
        out += poly([(cx + 2 * k, ny_ - 44 * k), (cx + 9 * k, ny_ - 46 * k), (cx + 16 * k, ny_ + 2 * k), (cx + 6 * k, ny_ + 14 * k)],
                    "#8a5a1e", s + 45, opacity=0.6)
        out += glint(cx - 6 * k, ny_ - 22 * k, 10 * k)
    my = ey + 112 + 10 * j
    fac = c["facial"]
    fc = c["facial_color"]
    if fac in ("beard",):
        bpts = [(cx - rx * 0.9, cy + 40), (cx - rx * 0.7, cy + ry * 1.2), (cx, cy + ry * 1.45), (cx + rx * 0.7, cy + ry * 1.2),
                (cx + rx * 0.9, cy + 40), (cx + 50, my - 10), (cx - 50, my - 10)]
        out += blob(bpts, fc, 5, s + 50)
        out += ticks(cx - rx * 0.7, cy + 80, cx + rx * 0.7, cy + ry * 1.3, 40, s + 51, 14, 2.6, "#f3e6c8" if fc != "#f3e6c8" else INK, opacity=0.35)
    if fac == "goatee":
        # pointed chin beard (h010)
        out += blob([(cx - 34, my + 26), (cx + 34, my + 26), (cx + 22, cy + ry * 1.18), (cx, cy + ry * 1.42), (cx - 20, cy + ry * 1.2)], fc, 4, s + 53)
    if fac == "stubble":
        out += dots(cx - rx * 0.6, my - 20, cx + rx * 0.6, cy + ry * 0.95, 80, s + 52, 1.6, INK, 0.6)
    out += _mouth(c, expr, cx, my, s + 60, 1.0 + 0.3 * j)
    if fac in ("mustache", "big_mustache", "beard", "goatee"):
        k = 1.5 if fac == "big_mustache" else 1.0
        for side in (-1, 1):
            m = [(cx, my - 24), (cx + side * 40 * k, my - 30), (cx + side * 80 * k, my - 6), (cx + side * 96 * k, my + 14 * k),
                 (cx + side * 60 * k, my - 4), (cx + side * 20, my - 6)]
            out += blob(m, fc, 4, s + 70 + side)
    if fac == "sideburns" or c["hair"] == "sides_burns":
        for side in (-1, 1):
            out += blob([(cx + side * rx * 0.95, cy - 60), (cx + side * rx * 1.0, cy + 90), (cx + side * rx * 0.78, cy + 130),
                         (cx + side * rx * 0.75, cy - 40)], fc, 4, s + 80 + side)
    # hair
    hs = c["hair"]
    if hs in ("sides", "sides_burns"):
        for side in (-1, 1):
            out += blob([(cx + side * rx * 0.55, cy - ry * 0.75), (cx + side * rx * 1.05, cy - ry * 0.45), (cx + side * rx * 1.06, cy + 0),
                         (cx + side * rx * 0.9, cy - 10), (cx + side * rx * 0.7, cy - ry * 0.5)], hc, 4, s + 90 + side)
        out += ticks(cx - rx * 0.4, cy - ry * 0.95, cx + rx * 0.4, cy - ry * 0.7, 10, s + 93, 10, 2.0, INK_RED, opacity=0.5)
    elif hs == "slick":
        out += blob([(cx - rx * 1.02, cy - 10), (cx - rx * 0.9, cy - ry * 0.8), (cx, cy - ry * 1.08), (cx + rx * 0.9, cy - ry * 0.8),
                     (cx + rx * 1.02, cy - 10), (cx + rx * 0.7, cy - ry * 0.6), (cx - rx * 0.2, cy - ry * 0.7), (cx - rx * 0.8, cy - ry * 0.45)], hc, 5, s + 94)
        for i in range(5):
            out += ink([(cx - rx * 0.6 + i * 40, cy - ry * 0.85), (cx - rx * 0.4 + i * 44, cy - ry * 0.7)], 2.6, s + 95 + i, "#6b5a4a", opacity=0.6)
    elif hs == "mop":
        for i in range(9):
            a = math.pi + i * math.pi / 8
            x, y = cx + math.cos(a) * rx * 0.95, cy - 40 + math.sin(a) * ry * 0.95
            out += blob(ellipse_pts(x, y, 62, 50, 9, s + 100 + i, 0.15), hc, 4, s + 110 + i)
    elif hs == "long":
        out += blob([(cx - rx * 1.05, cy + 60), (cx - rx, cy - ry * 0.7), (cx, cy - ry * 1.08), (cx + rx, cy - ry * 0.7),
                     (cx + rx * 1.05, cy + 60), (cx + rx * 0.7, cy - ry * 0.5), (cx - rx * 0.7, cy - ry * 0.5)], hc, 5, s + 120)
    elif hs == "bonnet_hair":
        pass
    # hats
    hat = c["hat"]
    if hat == "top":
        hc2 = c["hat_color"]
        out += blob([(cx - rx * 0.75, cy - ry * 0.75), (cx - rx * 0.7, cy - ry * 1.9), (cx + rx * 0.72, cy - ry * 1.95), (cx + rx * 0.78, cy - ry * 0.75)], hc2, 5, s + 130)
        out += blob([(cx - rx * 1.25, cy - ry * 0.72), (cx + rx * 1.25, cy - ry * 0.78), (cx + rx * 1.15, cy - ry * 0.6), (cx - rx * 1.15, cy - ry * 0.56)], hc2, 5, s + 131)
        out += poly([(cx - rx * 0.72, cy - ry * 1.05), (cx + rx * 0.76, cy - ry * 1.08), (cx + rx * 0.76, cy - ry * 0.92), (cx - rx * 0.73, cy - ry * 0.9)], "#7a1e1e", s + 132)
        out += glint(cx - rx * 0.4, cy - ry * 1.6, 14)
    elif hat == "cap":
        out += blob([(cx - rx * 0.95, cy - ry * 0.5), (cx - rx * 0.7, cy - ry * 1.05), (cx + rx * 0.7, cy - ry * 1.05), (cx + rx * 0.95, cy - ry * 0.5)], c["hat_color"], 5, s + 133)
        out += blob([(cx - rx * 0.2, cy - ry * 0.55), (cx + rx * 1.3, cy - ry * 0.5), (cx + rx * 1.2, cy - ry * 0.38), (cx - rx * 0.1, cy - ry * 0.42)], c["hat_color"], 4, s + 134)
    elif hat == "bonnet":
        out += blob([(cx - rx * 1.15, cy + 80), (cx - rx * 1.1, cy - ry * 0.9), (cx, cy - ry * 1.2), (cx + rx * 1.1, cy - ry * 0.9),
                     (cx + rx * 1.15, cy + 80), (cx + rx * 0.85, cy - ry * 0.5), (cx - rx * 0.85, cy - ry * 0.5)], c["hat_color"], 5, s + 135)
        out += dash_rows(cx - rx * 0.9, cy - ry * 1.0, cx + rx * 0.9, cy - ry * 0.6, 3, s + 136, 8, 10, 2.0, INK, 0.4)
    elif hat == "brim":
        # wide-brimmed felt/straw work hat (h003)
        hc2 = c["hat_color"]
        out += blob([(cx - rx * 0.78, cy - ry * 0.62), (cx - rx * 0.62, cy - ry * 1.32), (cx + rx * 0.62, cy - ry * 1.36), (cx + rx * 0.8, cy - ry * 0.64)], hc2, 5, s + 137)
        out += ink([(cx - rx * 0.3, cy - ry * 1.3), (cx, cy - ry * 1.18), (cx + rx * 0.3, cy - ry * 1.32)], 4, s + 138, INK, opacity=0.6)
        out += blob([(cx - rx * 1.55, cy - ry * 0.55), (cx - rx * 0.6, cy - ry * 0.74), (cx + rx * 0.6, cy - ry * 0.76), (cx + rx * 1.58, cy - ry * 0.58),
                     (cx + rx * 1.3, cy - ry * 0.44), (cx - rx * 1.3, cy - ry * 0.42)], hc2, 5, s + 139)
        out += poly([(cx - rx * 0.78, cy - ry * 0.8), (cx + rx * 0.8, cy - ry * 0.82), (cx + rx * 0.79, cy - ry * 0.68), (cx - rx * 0.77, cy - ry * 0.66)],
                    c.get("hat_band", "#7a1e1e"), s + 142)
        out += glint(cx - rx * 0.35, cy - ry * 1.15, 12)
    elif hat == "bandage":
        # linen head bandage wrapped over the crown (h003); no wound shown
        for k in range(4):
            y0 = cy - ry * (0.55 + k * 0.17)
            out += blob([(cx - rx * (1.02 - k * 0.12), y0 + 34), (cx - rx * (0.9 - k * 0.14), y0 - 22), (cx + rx * (0.9 - k * 0.14), y0 - 30),
                         (cx + rx * (1.02 - k * 0.12), y0 + 26), (cx, y0 + 18)], "#f4eedf" if k % 2 else "#e6dcc6", 4, s + 143 + k)
        out += dash_rows(cx - rx * 0.6, cy - ry * 1.05, cx + rx * 0.6, cy - ry * 0.55, 4, s + 148, 10, 14, 2.0, INK, 0.3)
    elif hat == "ushanka":
        # fur trapper hat with ear flaps (h009); hat_color = cloth crown, hat_fur = fur trim
        hc2, fur = c["hat_color"], c.get("hat_fur", "#e8dcc4")
        out += blob([(cx - rx * 0.9, cy - ry * 0.5), (cx - rx * 0.78, cy - ry * 1.18), (cx, cy - ry * 1.32), (cx + rx * 0.78, cy - ry * 1.18),
                     (cx + rx * 0.9, cy - ry * 0.5)], hc2, 5, s + 170)
        for side in (-1, 1):
            out += blob([(cx + side * rx * 0.8, cy - ry * 0.55), (cx + side * rx * 1.2, cy - ry * 0.5), (cx + side * rx * 1.22, cy + ry * 0.35),
                         (cx + side * rx * 1.05, cy + ry * 0.45), (cx + side * rx * 0.92, cy - ry * 0.1)], fur, 5, s + 171 + side)
            out += ticks(cx + side * rx * 0.95, cy - ry * 0.4, cx + side * rx * 1.18, cy + ry * 0.3, 8, s + 173 + side, 12, 2.0, INK, opacity=0.4)
        out += blob([(cx - rx * 1.05, cy - ry * 0.72), (cx - rx * 0.6, cy - ry * 1.0), (cx + rx * 0.6, cy - ry * 1.02), (cx + rx * 1.05, cy - ry * 0.74),
                     (cx + rx * 0.95, cy - ry * 0.5), (cx - rx * 0.95, cy - ry * 0.48)], fur, 5, s + 175)
        out += ticks(cx - rx * 0.9, cy - ry * 0.95, cx + rx * 0.9, cy - ry * 0.55, 22, s + 176, 12, 2.0, INK, opacity=0.4)
        out += glint(cx - rx * 0.35, cy - ry * 1.12, 12)
    elif hat == "beret":
        # floppy Renaissance beret tipped to one side with a long plume (h010); hat_feather = plume colour
        hc2, fc2 = c["hat_color"], c.get("hat_feather", "#f4f0e6")
        out += blob([(cx - rx * 1.15, cy - ry * 0.6), (cx - rx * 0.9, cy - ry * 1.12), (cx - rx * 0.1, cy - ry * 1.3), (cx + rx * 0.9, cy - ry * 1.2),
                     (cx + rx * 1.3, cy - ry * 0.85), (cx + rx * 0.95, cy - ry * 0.62), (cx, cy - ry * 0.7)], hc2, 5, s + 180)
        out += ink([(cx - rx * 1.0, cy - ry * 0.64), (cx, cy - ry * 0.74), (cx + rx * 1.0, cy - ry * 0.66)], 9, s + 181, "#e8b83a", taper=False)
        plume = [(cx + rx * 0.55, cy - ry * 1.05), (cx + rx * 1.1, cy - ry * 1.6), (cx + rx * 1.65, cy - ry * 1.55), (cx + rx * 1.35, cy - ry * 1.3),
                 (cx + rx * 1.6, cy - ry * 1.12), (cx + rx * 1.2, cy - ry * 1.1), (cx + rx * 0.8, cy - ry * 0.92)]
        out += blob(plume, fc2, 4, s + 182)
        out += ink([(cx + rx * 0.6, cy - ry * 1.0), (cx + rx * 1.1, cy - ry * 1.3), (cx + rx * 1.55, cy - ry * 1.5)], 3, s + 183, INK, opacity=0.6)
        out += glint(cx - rx * 0.4, cy - ry * 1.1, 12)
    elif hat == "tuque":
        # knitted voyageur stocking cap with a long tip flopping to one side and a tassel (h012); hat_band = knit stripe
        hc2, band = c["hat_color"], c.get("hat_band", "#f4ead2")
        out += blob([(cx - rx * 1.02, cy - ry * 0.5), (cx - rx * 0.9, cy - ry * 1.05), (cx - rx * 0.2, cy - ry * 1.32), (cx + rx * 0.6, cy - ry * 1.3),
                     (cx + rx * 1.25, cy - ry * 1.05), (cx + rx * 1.6, cy - ry * 0.7), (cx + rx * 1.5, cy - ry * 0.55), (cx + rx * 1.05, cy - ry * 0.75),
                     (cx + rx * 1.02, cy - ry * 0.5), (cx, cy - ry * 0.62)], hc2, 5, s + 184)
        out += poly([(cx + rx * 0.2, cy - ry * 1.28), (cx + rx * 1.25, cy - ry * 1.02), (cx + rx * 1.55, cy - ry * 0.66), (cx + rx * 0.7, cy - ry * 0.9)],
                    "#000000", s + 185, opacity=0.18)
        out += ink([(cx - rx * 1.0, cy - ry * 0.62), (cx, cy - ry * 0.74), (cx + rx * 1.0, cy - ry * 0.62)], 22, s + 186, band, taper=False)
        out += ink([(cx - rx * 0.98, cy - ry * 0.52), (cx, cy - ry * 0.63), (cx + rx * 0.98, cy - ry * 0.52)], 3.5, s + 187, INK, opacity=0.5)
        out += ticks(cx - rx * 0.8, cy - ry * 1.15, cx + rx * 0.9, cy - ry * 0.8, 16, s + 188, 10, 2.0, INK, angle=1.5, opacity=0.35)
        out += blob(ellipse_pts(cx + rx * 1.58, cy - ry * 0.55, 30, 30, 10, s + 189, 0.2), band, 4, s + 190)
        out += glint(cx - rx * 0.45, cy - ry * 1.1, 12)
    elif hat == "surgcap":
        # plain cotton surgeon's cap (h009)
        hc2 = c["hat_color"]
        out += blob([(cx - rx * 1.0, cy - ry * 0.45), (cx - rx * 0.85, cy - ry * 1.08), (cx, cy - ry * 1.22), (cx + rx * 0.85, cy - ry * 1.08),
                     (cx + rx * 1.0, cy - ry * 0.45), (cx, cy - ry * 0.58)], hc2, 5, s + 177)
        out += ink([(cx - rx * 0.98, cy - ry * 0.55), (cx, cy - ry * 0.68), (cx + rx * 0.98, cy - ry * 0.55)], 4, s + 178, INK, opacity=0.5)
        out += dash_rows(cx - rx * 0.7, cy - ry * 1.05, cx + rx * 0.7, cy - ry * 0.75, 2, s + 179, 10, 14, 2.0, INK, 0.3)
    # tear for grief
    if expr == "grief":
        out += blob(ellipse_pts(cx - 52, ey + 40, 7, 11, 8, s + 140), "#9fd0ff", 2, s + 141)
    if expr == "angry":
        for side in (-1, 1):
            out += ink([(cx + side * 16, ey + 52), (cx + side * 30, ey + 46)], 3, s + 150 + side, INK)
    return out


# ---------------------------------------------------------------- body

def _hand(x, y, c, seed, lit=True, ring=False, scale=1.0):
    col = c["skin"] if lit else c["skin_dark"]
    k = scale
    out = blob(ellipse_pts(x, y, 34 * k, 30 * k, 10, seed, 0.1), col, 4, seed)
    for i in range(4):
        fx = x - 26 * k + i * 17 * k
        out += blob([(fx - 7 * k, y + 8 * k), (fx + 8 * k, y + 8 * k), (fx + 7 * k, y + 46 * k), (fx - 6 * k, y + 46 * k)], col, 3, seed + 10 + i, wobble=0.6)
        out += f'<path d="M{fx - 4 * k:.0f},{y + 40 * k:.0f} L{fx + 4 * k:.0f},{y + 40 * k:.0f} L{fx + 4 * k:.0f},{y + 45 * k:.0f} L{fx - 4 * k:.0f},{y + 45 * k:.0f}Z" fill="#5a2a1e"/>'
        out += ink([(fx - 4 * k, y + 26 * k), (fx + 4 * k, y + 27 * k)], 2, seed + 20 + i, INK_RED)
    out += blob([(x + 26 * k, y - 6 * k), (x + 48 * k, y + 8 * k), (x + 44 * k, y + 22 * k), (x + 26 * k, y + 14 * k)], col, 3, seed + 30)
    if ring:
        out += blob(rect_pts(x - 12 * k, y + 22 * k, 16 * k, 7 * k, 1), "#e8b83a", 2, seed + 31)
        out += glint(x - 6 * k, y + 24 * k, 8)
    return out


def body_svg(c, pose="stand"):
    s = c["seed"] * 1000 + 500
    cx, ny = BODY_NECK
    b = c["build"]
    sw = {"huge": 260, "thin": 130, "short": 170, "normal": 175}[b]   # half shoulder width
    belly = {"huge": 1.35, "thin": 0.9, "short": 1.1, "normal": 1.0}[b]
    top = ny + 20
    hip = BODY_H - (300 if b != "short" else 250)
    out = ""
    # legs
    for side in (-1, 1):
        lx = cx + side * sw * 0.45
        out += blob([(lx - 55, hip - 20), (lx + 55, hip - 20), (lx + 48, BODY_H - 50), (lx - 50, BODY_H - 50)], c["trousers"], 5, s + side)
        out += blob(ellipse_pts(lx + side * 18, BODY_H - 40, 70, 30, 10, s + 3 + side), "#1c1210", 4, s + 5 + side)
        out += glint(lx + side * 18 - 30, BODY_H - 52, 9)
    # torso (coat)
    torso = [(cx - sw, top + 40), (cx - sw * 0.6, top), (cx + sw * 0.6, top), (cx + sw, top + 40),
             (cx + sw * belly * 0.95, hip - 140), (cx + sw * 0.85, hip + 30), (cx - sw * 0.85, hip + 30), (cx - sw * belly * 0.95, hip - 140)]
    out += blob(torso, c["coat"], 6, s + 10)
    out += poly([(cx + sw * 0.15, top + 10), (cx + sw, top + 50), (cx + sw * belly * 0.95, hip - 140), (cx + sw * 0.8, hip + 25), (cx + sw * 0.3, hip + 25)],
                c["coat_dark"], s + 11, opacity=0.7)
    out += ticks(cx - sw * 0.9, top + 60, cx + sw * 0.9, hip, 26, s + 9, 9, 2.0, INK, opacity=0.35)
    # shirt front
    shirt = [(cx - 60, top + 4), (cx + 60, top + 4), (cx + 70 * belly, hip - 60), (cx, hip), (cx - 70 * belly, hip - 60)]
    out += blob(shirt, c["shirt"], 4, s + 12)
    if c["pattern"] == "plaid":
        out += plaid(cx - 60, top + 10, cx + 60, hip - 70, s + 13, 26, c["pattern_color"], 0.5, 2.5)
    elif c["pattern"] == "stripes":
        # horizontal sailor stripes on the shirt front (h009)
        for k in range(int((hip - 90 - top) / 34)):
            yy = top + 22 + k * 34
            out += ink([(cx - 58, yy), (cx, yy + 3), (cx + 58, yy)], 9, s + 600 + k, c["pattern_color"], taper=False, opacity=0.9)
    out += dots(cx - 6, top + 60, cx + 6, hip - 80, 4, s + 14, 6, INK, 0.9)
    # lapels
    for side in (-1, 1):
        out += blob([(cx + side * 60, top + 4), (cx + side * 120, top + 20), (cx + side * 80, top + 260), (cx + side * 50, top + 200)], c["coat_dark"], 4, s + 15 + side)
    if c["collar"] == "cravat":
        out += blob([(cx - 50, top), (cx + 50, top), (cx + 30, top + 70), (cx, top + 110), (cx - 30, top + 70)], c["collar_color"], 4, s + 17)
    elif c["collar"] == "apron":
        out += blob([(cx - sw * 0.7, top + 160), (cx + sw * 0.7, top + 160), (cx + sw * 0.8, hip + 140), (cx - sw * 0.8, hip + 140)], "#efe6d2", 5, s + 18)
        out += dash_rows(cx - sw * 0.6, top + 200, cx + sw * 0.6, hip + 100, 6, s + 19, 12, 18, 2.0, INK, 0.25)
    elif c["collar"] == "gown":
        out += blob([(cx - sw, top + 40), (cx + sw, top + 40), (cx + sw * 1.1, BODY_H - 60), (cx - sw * 1.1, BODY_H - 60)], c["coat"], 6, s + 20)
        out += dash_rows(cx - sw * 0.8, top + 120, cx + sw * 0.8, BODY_H - 120, 9, s + 21, 10, 22, 2.0, INK, 0.3)
    if c.get("sash"):
        # woven voyageur sash tied at the waist, fringed ends hanging on one side (h012)
        sc_, sc2 = c["sash"], c.get("sash2", "#e8b83a")
        wy = hip - 120
        out += blob([(cx - sw * belly * 0.97, wy - 40), (cx + sw * belly * 0.97, wy - 40), (cx + sw * 0.92, wy + 40), (cx - sw * 0.92, wy + 40)], sc_, 5, s + 700)
        for k in range(-3, 4):
            out += ink([(cx + k * sw * 0.26 - 16, wy - 30), (cx + k * sw * 0.26, wy), (cx + k * sw * 0.26 - 16, wy + 30)], 6, s + 701 + k, sc2, taper=False)
        out += blob([(cx - sw * 0.55, wy + 10), (cx - sw * 0.35, wy + 20), (cx - sw * 0.38, wy + 200), (cx - sw * 0.6, wy + 190)], sc_, 4, s + 710)
        out += ticks(cx - sw * 0.62, wy + 195, cx - sw * 0.36, wy + 235, 9, s + 711, 26, 3.0, sc2, angle=1.57, opacity=0.9)
    # neck
    out += blob([(cx - 48, ny - 30), (cx + 48, ny - 30), (cx + 52, top + 10), (cx - 52, top + 10)], c["skin_dark"], 4, s + 22)
    if c["collar"] == "ruff":
        # pleated Elizabethan millstone ruff around the neck (h010)
        rc = c.get("collar_color", "#f6f2e6")
        out += blob(ellipse_pts(cx, ny - 6, 150, 62, 22, s + 23, 0.06), rc, 5, s + 24)
        for k in range(14):
            a = math.pi * (0.04 + k / 13 * 0.92)
            out += ink([(cx - math.cos(a) * 60, ny - 6 + math.sin(a) * 20), (cx - math.cos(a) * 146, ny - 6 + math.sin(a) * 58)],
                       3, s + 25 + k, INK, opacity=0.6)
        out += ink([(cx - 140, ny + 10), (cx, ny + 58), (cx + 140, ny + 10)], 4, s + 40, INK, opacity=0.5)
    # arms by pose
    arm_c, arm_d = c["coat"], c["coat_dark"]
    if pose in ("stand", "breathe"):
        for side in (-1, 1):
            sx = cx + side * sw * 0.95
            out += blob([(sx - 45, top + 50), (sx + 45, top + 40), (sx + side * 40 + 40, hip - 40), (sx + side * 40 - 40, hip - 30)],
                        arm_c if side < 0 else arm_d, 5, s + 30 + side)
            out += _hand(sx + side * 40, hip - 20, c, s + 40 + side * 5, lit=side < 0, ring=c["ring"] and side < 0)
    elif pose == "point":
        sx = cx - sw * 0.95
        out += blob([(sx - 45, top + 50), (sx + 45, top + 40), (sx - 20, hip - 40), (sx - 100, hip - 30)], arm_c, 5, s + 30)
        out += _hand(sx - 60, hip - 20, c, s + 41, lit=True)
        sx = cx + sw * 0.95
        out += blob([(sx - 40, top + 30), (sx + 30, top + 60), (sx + 230, top - 40), (sx + 200, top - 90)], arm_d, 5, s + 32)
        out += _hand(sx + 230, top - 90, c, s + 43, lit=False, scale=1.0)
    elif pose == "arms_up":
        for side in (-1, 1):
            sx = cx + side * sw * 0.95
            out += blob([(sx - 40, top + 60), (sx + 40, top + 40), (sx + side * 120 + 30, top - 260), (sx + side * 120 - 40, top - 250)],
                        arm_c if side < 0 else arm_d, 5, s + 33 + side)
            out += _hand(sx + side * 120, top - 300, c, s + 44 + side * 5, lit=side < 0)
    elif pose == "hold":
        for side in (-1, 1):
            sx = cx + side * sw * 0.95
            out += blob([(sx - 45, top + 50), (sx + 45, top + 40), (cx + side * 70 + 40, top + 330), (cx + side * 70 - 40, top + 340)],
                        arm_c if side < 0 else arm_d, 5, s + 35 + side)
            out += _hand(cx + side * 60, top + 340, c, s + 46 + side * 5, lit=side < 0, ring=c["ring"] and side < 0)
    elif pose == "drink":
        # left arm hangs; right arm bends up so the hand sits at the chin (for a cup/glass prop held at the mouth) (h005)
        sx = cx - sw * 0.95
        out += blob([(sx - 45, top + 50), (sx + 45, top + 40), (sx - 40 + 40, hip - 40), (sx - 40 - 40, hip - 30)], arm_c, 5, s + 30)
        out += _hand(sx - 40, hip - 20, c, s + 41, lit=True, ring=c["ring"])
        sx = cx + sw * 0.95
        ex_, ey_ = sx + 40, top + 250
        hx, hy = cx + 70, top - 60
        out += blob([(sx - 42, top + 40), (sx + 44, top + 50), (ex_ + 42, ey_ + 10), (ex_ - 42, ey_ - 4)], arm_d, 5, s + 39)
        dx_, dy_ = hx - ex_, hy - ey_
        L = math.hypot(dx_, dy_)
        px_, py_ = -dy_ / L * 40, dx_ / L * 40
        out += blob([(ex_ + px_, ey_ + py_), (hx + px_ * 0.85, hy + py_ * 0.85), (hx - px_ * 0.85, hy - py_ * 0.85), (ex_ - px_, ey_ - py_)],
                    arm_c, 5, s + 38)
        out += _hand(hx, hy, c, s + 49, lit=False)
    elif pose == "slump":
        for side in (-1, 1):
            sx = cx + side * sw * 0.9
            out += blob([(sx - 45, top + 70), (sx + 45, top + 60), (sx + side * 10 + 40, hip + 40), (sx + side * 10 - 40, hip + 50)],
                        arm_c if side < 0 else arm_d, 5, s + 37 + side)
            out += _hand(sx + side * 10, hip + 60, c, s + 48 + side * 5, lit=side < 0)
    return out
