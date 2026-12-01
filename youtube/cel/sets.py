"""Reusable set and prop builders for the cel style.

Sets are drawn on a SET_W x SET_H canvas (bigger than the 1080x1920 frame so the camera can
move). Each set returns layers {"back":svg, "mid":svg, "front":svg} for parallax.
Light is always two flat tones split by hard diagonal edges.
"""
import math
from kit import INK, INK_RED, blob, ink, ellipse_pts, rect_pts, poly, ticks, dots, dash_rows, cracks, glint, rng, plaid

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
    # quarry: late-afternoon railway rock cut, plum shadow rock, apricot light (h003)
    "quarry": dict(wall="#6e4466", wall_lit="#f0a764", floor="#4c3350", floor_lit="#e3955a", sky="#f6cf86", moon="#fff1cf", trim="#3a2440", wood="#8a5a34"),
    # vermont: autumn valley, teal hills, mustard fields (h003)
    "vermont": dict(wall="#2f6f6a", wall_lit="#e9c25a", floor="#5a6a2e", floor_lit="#d9b856", sky="#a9d6e6", moon="#fff7e0", trim="#1f4a46", wood="#9a4a2a"),
    # andes: dry gold mountain road under a hot turquoise sky (h003)
    "andes": dict(wall="#a0527a", wall_lit="#f4c27a", floor="#b5774a", floor_lit="#f1c98a", sky="#7fd0d6", moon="#fff7e0", trim="#6a2f52", wood="#7a3a24"),
    # museum: oxblood gallery, cream lamplight (h003)
    "museum": dict(wall="#6a1f2e", wall_lit="#f1dcae", floor="#3e1a24", floor_lit="#c99a6a", sky="#e8d9c0", moon="#fff7e0", trim="#3a0f1a", wood="#5a3424"),
    # parlour: warm mustard sitting room, teal shadow, tomato trim (h004)
    "parlour": dict(wall="#2f7f86", wall_lit="#f4c95e", floor="#7a3b4a", floor_lit="#f0a070", sky="#bfe4ea", moon="#fff7e0", trim="#1d5257", wood="#8a3f2a"),
    # lab: 1990s neuroscience lab, cool lavender with tangerine bench light (h004)
    "lab": dict(wall="#6b5fa8", wall_lit="#ffb870", floor="#3f3a6e", floor_lit="#e89a68", sky="#d8e4f8", moon="#fff7e0", trim="#3a3266", wood="#5a4a7a"),
    # perth: 1980s Perth hospital lab, mustard walls, teal shadow, hot white sun (h005)
    "perth": dict(wall="#c98a2e", wall_lit="#fff0b8", floor="#2f6f78", floor_lit="#f2c46a", sky="#8fd8f0", moon="#fff7e0", trim="#1f4f58", wood="#7a3f22"),
    # patho: pathology lab, deep plum with lime microscope light (h005)
    "patho": dict(wall="#4a2a5e", wall_lit="#d8f08a", floor="#2e1a3e", floor_lit="#b8d070", sky="#c8e8d8", moon="#f6ffe0", trim="#2a1438", wood="#6a3a2a"),
    # dawn: home bathroom at 6 am, blue tiles, peach dawn light (h005)
    "dawn": dict(wall="#3f7fb8", wall_lit="#ffc8a0", floor="#2a4f80", floor_lit="#f4a88a", sky="#ffb88a", moon="#fff1cf", trim="#1f3f66", wood="#8a4a3a"),
    # endo: endoscopy suite, salmon walls, cool aqua shade (h005)
    "endo": dict(wall="#e07a6a", wall_lit="#fff0d8", floor="#2f7a7a", floor_lit="#bfe8d8", sky="#d8f0f0", moon="#fff7e0", trim="#8a3a3a", wood="#5a4a4a"),
    # hall: medical-conference hall, bottle green and brass (h005)
    "hall": dict(wall="#1f5a46", wall_lit="#f0c860", floor="#5a2a2a", floor_lit="#d89a5a", sky="#d8e8d0", moon="#fff7e0", trim="#123a2c", wood="#6a3020"),
    # gala: prize-ceremony stage, royal blue and gold (h005)
    "gala": dict(wall="#24307a", wall_lit="#ffd86a", floor="#7a1a2a", floor_lit="#f0a060", sky="#e8e0ff", moon="#fff7e0", trim="#141c4a", wood="#5a2418"),
    # barn: 1920s Iowa barn, oxblood boards, straw-gold light (h006)
    "barn": dict(wall="#7a2a26", wall_lit="#ffd27a", floor="#5a3a2a", floor_lit="#e8b860", sky="#ffe8b0", moon="#fff7e0", trim="#4a1816", wood="#a0602a"),
    # prairie: open farmland, gold corn, violet dusk shadows (h006)
    "prairie": dict(wall="#6a5aa0", wall_lit="#ffd86a", floor="#b08a2a", floor_lit="#f4d070", sky="#f6b48a", moon="#fff1cf", trim="#463a78", wood="#8a3a2a"),
    # surgery: 1920s doctor's office, olive walls, cream lamplight, rust trim (h006)
    "surgery": dict(wall="#5a6a3a", wall_lit="#f6e4b0", floor="#3a2c2a", floor_lit="#d8a870", sky="#dfe8c8", moon="#fff7e0", trim="#8a3a1e", wood="#6a3a24"),
    # porch: farmhouse porch, robin's-egg boards, lemon sun (h006)
    "porch": dict(wall="#4aa0b0", wall_lit="#fff0a0", floor="#8a5a3a", floor_lit="#f0c070", sky="#c8ecf4", moon="#fff7e0", trim="#2a6470", wood="#a0582e"),
    # kitchen: 1980s farmhouse kitchen, mint walls, peach light, cherry trim (h006)
    "kitchen": dict(wall="#7ac0a0", wall_lit="#ffd0a8", floor="#a04a4a", floor_lit="#f0a080", sky="#e0f4ff", moon="#fff7e0", trim="#3a7a62", wood="#b0703a"),
    # den: grandpa's living room, bubblegum-pink walls, butter light, navy floor (h007)
    "den": dict(wall="#d8608e", wall_lit="#fff0b8", floor="#2f4f86", floor_lit="#f2c27a", sky="#c8f0ff", moon="#fff7e0", trim="#8a2a5a", wood="#6a3a4a"),
    # moonroom: a kid's bedroom at night, deep indigo with mint moonlight (h007)
    "moonroom": dict(wall="#2e2a6a", wall_lit="#a8f0d0", floor="#4a2a5a", floor_lit="#c8a0e0", sky="#141040", moon="#f6ffe8", trim="#18163e", wood="#7a4a6a"),
    # gutwall: explainer wall, deep teal with apricot light (h007)
    "gutwall": dict(wall="#1f6a64", wall_lit="#ffd8a0", floor="#173f4a", floor_lit="#e8a87a", sky="#d0f0e8", moon="#fff7e0", trim="#0f3a36", wood="#6a3a2a"),
    # clinic98: late-1990s paediatric clinic, sky-blue walls, lemon light, plum floor (h007)
    "clinic98": dict(wall="#78b4dc", wall_lit="#fff6c0", floor="#5a3a6a", floor_lit="#e8b890", sky="#e8f8ff", moon="#fff7e0", trim="#2a5a8a", wood="#8a4a2a"),
    # h008 (John Snow, Broad Street 1854): smoggy ochre Soho, night Soho, terracotta study, green vestry,
    # slate workhouse, amber brewery, periwinkle Hampstead parlour
    "soho": dict(wall="#3f7a6a", wall_lit="#ffe08a", floor="#6a4a3e", floor_lit="#e8b070", sky="#e8c27a", moon="#fff1cf", trim="#24483e", wood="#7a3a24"),
    "sohonight": dict(wall="#2a3a5e", wall_lit="#e8b86a", floor="#2a2a3e", floor_lit="#9a7a6a", sky="#141a32", moon="#fff1cf", trim="#161e3a", wood="#5a3424"),
    "snowroom": dict(wall="#b8643a", wall_lit="#ffe0a0", floor="#3a2a4a", floor_lit="#d89a70", sky="#f0e4c0", moon="#fff7e0", trim="#6a2a1a", wood="#5a3020"),
    "vestry": dict(wall="#355e3a", wall_lit="#f0e0a0", floor="#5a2a3a", floor_lit="#d89870", sky="#e0e8c8", moon="#fff7e0", trim="#1e3a1e", wood="#7a4a2a"),
    "workhouse": dict(wall="#74789a", wall_lit="#ece6c4", floor="#46485a", floor_lit="#c8bea0", sky="#d8e0ec", moon="#fff7e0", trim="#36384e", wood="#6a4a3a"),
    "brewery": dict(wall="#a8622a", wall_lit="#ffd890", floor="#4a2a1a", floor_lit="#e0a060", sky="#ffe8b8", moon="#fff7e0", trim="#5a2a10", wood="#8a4a20"),
    "hampstead": dict(wall="#7f90d0", wall_lit="#fff0c8", floor="#6a3a5a", floor_lit="#f0b0a0", sky="#d8f0ff", moon="#fff7e0", trim="#46568e", wood="#8a4a3a"),
    # h009 (Rogozov, Antarctica 1961)
    "polarhut": dict(wall="#2f5a8a", wall_lit="#ffd890", floor="#5a3a2a", floor_lit="#e8b070", sky="#16224e", moon="#eaf4ff", trim="#1c3458", wood="#8a5a34"),
    "polarop": dict(wall="#3a8080", wall_lit="#fff4c8", floor="#3a3044", floor_lit="#d8b080", sky="#142040", moon="#eaf4ff", trim="#1f4a4a", wood="#6a4a3a"),
    "polar": dict(wall="#9ab4dc", wall_lit="#ffffff", floor="#d6e4f4", floor_lit="#ffffff", sky="#4a5a9a", moon="#f0f4ff", trim="#6a7eb4", wood="#6a3a2a"),
    "banquet": dict(wall="#7a1f3a", wall_lit="#ffcf6a", floor="#3a2a5a", floor_lit="#e8a85a", sky="#1a1840", moon="#fff1cf", trim="#4a0f22", wood="#6a3a1e"),
    "bedchamber": dict(wall="#2a5a5e", wall_lit="#f4d08a", floor="#4a2a3a", floor_lit="#c89070", sky="#121a3a", moon="#f4f0dc", trim="#163a3e", wood="#5a3020"),
    "crypt": dict(wall="#5a5470", wall_lit="#c8f0e8", floor="#33304a", floor_lit="#a8d0c8", sky="#d8e4f0", moon="#f6ffe8", trim="#2a2640", wood="#5a4a3a"),
    "clinic10": dict(wall="#f08a5a", wall_lit="#fff4d0", floor="#3a6a8a", floor_lit="#a8e0e0", sky="#e8f8ff", moon="#fff7e0", trim="#a84a2a", wood="#8a5a3a"),
    "etherdome": dict(wall="#8a3a5a", wall_lit="#ffe6a0", floor="#2f5a6a", floor_lit="#e8c088", sky="#cfe8f0", moon="#fff7e0", trim="#4a1a32", wood="#7a4426"),
    "hall1845": dict(wall="#4a5a7a", wall_lit="#d8e0a8", floor="#3a2e3e", floor_lit="#b8a07a", sky="#c8d8e8", moon="#fff7e0", trim="#2a3450", wood="#5a3a2a"),
    "georgia": dict(wall="#4f8a52", wall_lit="#fff0a8", floor="#8a4a2e", floor_lit="#f0b870", sky="#bfe8f4", moon="#fff7e0", trim="#2a5a30", wood="#9a5a30"),
    "patentroom": dict(wall="#e0a23a", wall_lit="#fff4cc", floor="#4a2a5a", floor_lit="#d89a8a", sky="#e8f0ff", moon="#fff7e0", trim="#8a4a1a", wood="#6a3a22"),
    # h012 St. Martin: fur-trading post (rust + gold), Beaumont's fort surgery (slate blue), candlelit night lab (plum),
    # chemist's room (mustard), Quebec farm at dusk (outdoor), the 1880 churchyard at night (outdoor)
    "furpost": dict(wall="#a8452e", wall_lit="#ffd890", floor="#3a2e48", floor_lit="#e0a870", sky="#f0e0b0", moon="#fff7e0", trim="#5a1e14", wood="#6a3a1e"),
    "fortroom": dict(wall="#4a6a9a", wall_lit="#fff0c0", floor="#6a3a2a", floor_lit="#e8b480", sky="#9ad0e8", moon="#fff7e0", trim="#2a3e66", wood="#8a5030"),
    "candlelab": dict(wall="#4a2a5a", wall_lit="#ffc870", floor="#2a2038", floor_lit="#d8945a", sky="#141030", moon="#fff1cf", trim="#2a1438", wood="#7a4426"),
    "chemroom": dict(wall="#b8902a", wall_lit="#fff6cc", floor="#2f4a5a", floor_lit="#a8d0c8", sky="#e8f4f0", moon="#fff7e0", trim="#6a4a10", wood="#6a3a22"),
    "quebec": dict(wall="#3f6a4a", wall_lit="#ffd27a", floor="#7a8a3a", floor_lit="#f0d070", sky="#f6a87a", moon="#fff1cf", trim="#24402e", wood="#8a4a2a"),
    "churchyard": dict(wall="#2a3a5e", wall_lit="#9ab8d8", floor="#2a3a3a", floor_lit="#6a8a7a", sky="#121a3a", moon="#f4f0dc", trim="#161e36", wood="#5a3a2a"),
    # h013 (Donald Unger, knuckle cracking): allergist's office, a 1930s family kitchen, prize-night stage, MRI room, study room
    "allergist": dict(wall="#e0783a", wall_lit="#fff0c0", floor="#2a6a7a", floor_lit="#a8e0d8", sky="#d8f0ff", moon="#fff7e0", trim="#8a3a18", wood="#6a3a2a"),
    "momkitchen": dict(wall="#d86a8a", wall_lit="#fff2c8", floor="#4a6a2a", floor_lit="#d8d070", sky="#cfeaff", moon="#fff7e0", trim="#8a2a4a", wood="#a0602a"),
    "igstage": dict(wall="#8a1a2a", wall_lit="#ffd86a", floor="#2a1a3a", floor_lit="#e8a060", sky="#1a1030", moon="#fff1cf", trim="#4a0a16", wood="#5a2a1a"),
    "mriroom": dict(wall="#3a8ab0", wall_lit="#e8fff4", floor="#4a3a7a", floor_lit="#b8b0e8", sky="#d8f4ff", moon="#fff7e0", trim="#1f4a66", wood="#6a6a7a"),
    "studyhall": dict(wall="#5a7a2a", wall_lit="#fff2a8", floor="#5a2a4a", floor_lit="#e0a090", sky="#e8f4d8", moon="#fff7e0", trim="#2e4414", wood="#7a4a2a"),
    # h014 (Lister and carbolic acid, Glasgow 1865)
    "glasgow1865": dict(wall="#9a5e48", wall_lit="#f6c890", floor="#4a4a5e", floor_lit="#c8b090", sky="#e0d0a8", moon="#fff7e0", trim="#5a3436", wood="#7a4a2a"),
    "oldtheatre": dict(wall="#5e4a38", wall_lit="#e8cc8a", floor="#3a2a2a", floor_lit="#a88a6a", sky="#d8c8a0", moon="#fff7e0", trim="#2a1e18", wood="#5a3a24"),
    "listerstudy": dict(wall="#2a3e70", wall_lit="#ffc878", floor="#4e2a3a", floor_lit="#d89a6a", sky="#141a3a", moon="#fff1cf", trim="#18203e", wood="#6a3a22"),
    "carlisle": dict(wall="#6a8a4a", wall_lit="#f8e090", floor="#7a6a3a", floor_lit="#e0c870", sky="#a8d0e8", moon="#fff7e0", trim="#3a5a3a", wood="#6a4a2a"),
    "listerward": dict(wall="#4a7aa0", wall_lit="#fff0c0", floor="#6a3a4a", floor_lit="#e8a888", sky="#e0f0ff", moon="#fff7e0", trim="#2a4a6a", wood="#8a5a3a"),
    "sprayroom": dict(wall="#c8786a", wall_lit="#fff0d8", floor="#2a5a6a", floor_lit="#a8d8d0", sky="#e8f4f0", moon="#fff7e0", trim="#7a3a32", wood="#6a3a2a"),
    "lancetclub": dict(wall="#3a3a6a", wall_lit="#e8d088", floor="#5a3a2a", floor_lit="#d0a070", sky="#d8d8e8", moon="#fff7e0", trim="#1e1e40", wood="#6a3a20"),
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


def scalpel(x, y, seed, angle=-0.4, blood=True, length=1.0):
    """(x, y) = handle end; the blade tip is 300*length along `angle`."""
    c, s = math.cos(angle) * length, math.sin(angle) * length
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


# ---------------------------------------------------------------- outdoor set + props added for h003 (Phineas Gage)

def outdoor(pal="vermont", seed=1, horizon=1250, ridges=3, rock_walls=False, sun=None, extras_back="", extras_mid="", extras_front=""):
    """Open landscape: flat sky, layered lumpy ridges (two-tone, hard diagonal light), ground plane.
    rock_walls=True adds steep cut walls left and right (a railway cutting)."""
    p = PALETTES[pal]
    r = rng(seed)
    back = poly([(0, 0), (SET_W, 0), (SET_W, horizon + 40), (0, horizon + 40)], p["sky"], seed)
    back += poly([(0, horizon * 0.55), (SET_W, horizon * 0.4), (SET_W, horizon + 40), (0, horizon + 40)], p["wall_lit"], seed + 1, opacity=0.25)
    if sun:
        sx, sy = sun
        back += blob(ellipse_pts(sx, sy, 150, 150, 18, seed + 2), p["moon"], 0, seed + 3, opacity=0.35)
        back += blob(ellipse_pts(sx, sy, 92, 92, 16, seed + 4), "#fffaf0", 3, seed + 5)
    for k in range(ridges):
        base = horizon - 260 + k * 110
        pts = [(-40, horizon + 60)]
        n = 7
        for i in range(n + 1):
            x = -40 + (SET_W + 80) * i / n
            pts.append((x, base - r.uniform(80, 320) * (1 - k * 0.22)))
        pts.append((SET_W + 40, horizon + 60))
        col = [p["trim"], p["wall"], p["floor"]][min(k, 2)]
        back += blob(pts, col, 5, seed + 10 + k, wobble=1.6)
        # lit flank: diagonal slabs on the right side of each peak
        for i in range(1, n, 2):
            x0, y0 = pts[i + 1]
            back += poly([(x0, y0), (x0 + 120, y0 + 90), (x0 + 60, horizon + 40), (x0 - 20, horizon + 40)], p["wall_lit"], seed + 20 + k * 10 + i, opacity=0.35)
        back += ticks(0, base - 200, SET_W, horizon, 18, seed + 40 + k, 14, 2.0, INK, opacity=0.25)
    back += poly([(0, horizon), (SET_W, horizon), (SET_W, SET_H), (0, SET_H)], p["floor"], seed + 60)
    back += poly([(SET_W * 0.25, horizon), (SET_W * 0.7, horizon), (SET_W, SET_H), (0, SET_H)], p["floor_lit"], seed + 61, opacity=0.45)
    back += ticks(0, horizon + 30, SET_W, SET_H, 90, seed + 62, 14, 2.2, INK, opacity=0.3)
    back += dots(0, horizon + 60, SET_W, SET_H, 60, seed + 63, 3, INK, 0.3)
    if rock_walls:
        for side in (-1, 1):
            x0 = 0 if side < 0 else SET_W
            pts = [(x0, -20), (x0 - side * 420, -20), (x0 - side * 360, 500), (x0 - side * 470, 900), (x0 - side * 330, horizon + 120), (x0, horizon + 200)]
            back += blob(pts, p["wall"], 6, seed + 70 + side, wobble=1.8)
            back += poly([(x0 - side * 420, -20), (x0 - side * 300, -20), (x0 - side * 250, 600), (x0 - side * 360, 500)], p["wall_lit"], seed + 72 + side, opacity=0.5)
            for k in range(5):
                back += cracks(x0 - side * (120 + k * 50), 200 + k * 220, 120, seed + 80 + k + side * 10, 2.6)
            back += dash_rows(min(x0, x0 - side * 400), 100, max(x0, x0 - side * 400), horizon, 9, seed + 90 + side, 30, 50, 2.2, INK, 0.25)
    return {"back": back + extras_back, "mid": extras_mid, "front": extras_front}


def rails(y, seed, x0=-40, x1=None, color="#4a3a3a"):
    """A pair of rails on wooden sleepers running across the ground."""
    x1 = SET_W + 40 if x1 is None else x1
    out = ""
    n = int((x1 - x0) / 120)
    for i in range(n + 1):
        x = x0 + i * 120
        out += blob(rect_pts(x, y - 10, 70, 90, 1), "#7a4a2a", 3, seed + i)
    for dy in (0, 60):
        out += ink([(x0, y + dy), (x1, y + dy + 4)], 12, seed + 200 + dy, INK, taper=False, wobble=0.2)
        out += ink([(x0, y + dy - 3), (x1, y + dy + 1)], 4, seed + 300 + dy, "#c9c2b6", taper=False, wobble=0.2, opacity=0.8)
    return out


def tamping_iron(x0, y0, x1, y1, seed, w=22):
    """Smooth iron rod, thick end tapering to a point (about 3 ft 7 in). Drawn from the blunt end (x0,y0) to the point."""
    import math as _m
    dx, dy = x1 - x0, y1 - y0
    L = _m.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    def P(t, off):
        return (x0 + dx * t + nx * off, y0 + dy * t + ny * off)
    body = [P(0, -w / 2), P(0.7, -w / 2), P(1, -w * 0.08), P(1, w * 0.08), P(0.7, w / 2), P(0, w / 2)]
    out = blob(body, "#5a5f66", 4, seed, wobble=0.3)
    out += ink([P(0.02, -w * 0.18), P(0.85, -w * 0.12)], max(2, w * 0.18), seed + 1, "#c9d0d8", taper=True, wobble=0.2, opacity=0.9)
    out += glint(*P(0.3, -w * 0.2), w * 0.5)
    return out


def spark_burst(x, y, r, seed, color="#ffd166"):
    """Cartoon blast star: jagged flash, inner white core, flying chips."""
    rr = rng(seed)
    pts = []
    for i in range(18):
        a = 2 * math.pi * i / 18
        k = r if i % 2 == 0 else r * rr.uniform(0.38, 0.55)
        pts.append((x + math.cos(a) * k, y + math.sin(a) * k))
    out = blob(pts, color, 5, seed, wobble=0.5)
    out += blob(ellipse_pts(x, y, r * 0.32, r * 0.3, 12, seed + 1, 0.2), "#fffaf0", 3, seed + 2)
    for i in range(10):
        a = rr.uniform(0, 2 * math.pi)
        d = rr.uniform(r * 1.05, r * 1.6)
        cx, cy = x + math.cos(a) * d, y + math.sin(a) * d
        out += blob(ellipse_pts(cx, cy, 14, 10, 6, seed + 10 + i, 0.3), "#6e4466", 3, seed + 20 + i)
        out += ink([(x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8), (cx, cy)], 3, seed + 30 + i, INK, opacity=0.5)
    return out


def speed_lines(x0, y0, x1, y1, n, seed, spread=60, color=INK):
    rr = rng(seed)
    out = ""
    for i in range(n):
        o = rr.uniform(-spread, spread)
        f = rr.uniform(0.0, 0.3)
        out += ink([(x0 + (x1 - x0) * f + o * 0.3, y0 + (y1 - y0) * f + o), (x1 + o * 0.3, y1 + o)], rr.uniform(2.5, 5), seed + i, color, opacity=0.6)
    return out


def boulder(x, y, w, h, p, seed, hole=False):
    out = blob(ellipse_pts(x, y, w, h, 14, seed, 0.18), p["wall"], 6, seed + 1, wobble=1.6)
    out += poly([(x, y - h), (x + w * 0.9, y - h * 0.4), (x + w * 0.6, y + h * 0.4), (x + w * 0.1, y)], p["wall_lit"], seed + 2, opacity=0.55)
    out += cracks(x - w * 0.5, y - h * 0.2, w * 0.5, seed + 3, 2.4)
    if hole:
        out += blob(ellipse_pts(x - w * 0.1, y - h * 0.55, 26, 12, 10, seed + 4), "#1a0f14", 3, seed + 5)
    return out


def powder_flask(x, y, seed):
    out = blob([(x - 60, y), (x - 70, y - 120), (x - 20, y - 170), (x + 20, y - 170), (x + 70, y - 120), (x + 60, y)], "#8a5a34", 5, seed)
    out += blob(rect_pts(x - 14, y - 220, 28, 54, 1), "#c9962a", 4, seed + 1)
    out += dash_rows(x - 50, y - 130, x + 50, y - 20, 3, seed + 2, 10, 12, 2.0, INK, 0.4)
    out += glint(x - 30, y - 120, 12)
    return out


def oxcart(x, y, seed, p, ox=True):
    """Side-view wooden cart on two big wheels, pulled by a stocky ox (facing left). (x, y) = cart bed centre on the ground line."""
    out = ""
    if ox:
        ox_x = x - 560
        out += blob(ellipse_pts(ox_x, y - 230, 210, 120, 14, seed, 0.1), "#8a5a3a", 6, seed + 1)
        out += poly([(ox_x - 40, y - 340), (ox_x + 200, y - 300), (ox_x + 180, y - 160), (ox_x - 20, y - 130)], "#5a3826", seed + 2, opacity=0.55)
        for lx in (-150, -90, 110, 170):
            out += blob(rect_pts(ox_x + lx - 22, y - 150, 44, 150, 1), "#6e4630", 4, seed + 10 + lx)
            out += blob(rect_pts(ox_x + lx - 26, y - 14, 52, 22, 1), "#2a1c14", 3, seed + 20 + lx)
        hx, hy = ox_x - 230, y - 270
        out += blob(ellipse_pts(hx, hy, 80, 66, 12, seed + 30, 0.1), "#9a6a46", 5, seed + 31)
        out += blob(ellipse_pts(hx - 50, hy + 30, 40, 30, 10, seed + 32), "#e0a88a", 4, seed + 33)
        out += ink([(hx + 10, hy - 50), (hx + 40, hy - 100), (hx + 90, hy - 110)], 12, seed + 34, "#f3e6c8")
        out += ink([(hx - 30, hy - 50), (hx - 60, hy - 100), (hx - 110, hy - 105)], 12, seed + 35, "#f3e6c8")
        out += blob(ellipse_pts(hx - 10, hy - 10, 9, 9, 8, seed + 36), INK, 0, seed + 37)
        out += ink([(ox_x + 200, y - 260), (ox_x + 250, y - 180), (ox_x + 230, y - 120)], 6, seed + 38, INK)
        out += ink([(ox_x - 150, y - 330), (x - 260, y - 200)], 14, seed + 39, "#7a4a2a", taper=False)
    out += blob([(x - 280, y - 320), (x + 280, y - 330), (x + 300, y - 190), (x - 300, y - 180)], p.get("wood", "#8a5a34"), 6, seed + 50)
    out += dash_rows(x - 260, y - 300, x + 260, y - 200, 3, seed + 51, 50, 20, 2.4, INK, 0.45)
    out += blob([(x - 270, y - 330), (x + 270, y - 340), (x + 280, y - 300), (x - 280, y - 290)], "#e2c27a", 4, seed + 52)
    for wx in (-170, 170):
        out += blob(ellipse_pts(x + wx, y - 110, 115, 115, 18, seed + 60 + wx), "#5a3826", 6, seed + 61 + wx)
        out += blob(ellipse_pts(x + wx, y - 110, 85, 85, 16, seed + 62 + wx), p.get("floor", "#5a6a2e"), 3, seed + 63 + wx)
        for k in range(6):
            a = k * math.pi / 3
            out += ink([(x + wx, y - 110), (x + wx + math.cos(a) * 92, y - 110 + math.sin(a) * 92)], 8, seed + 70 + wx + k, "#5a3826", taper=False)
        out += blob(ellipse_pts(x + wx, y - 110, 22, 22, 10, seed + 80 + wx), "#3a2418", 3, seed + 81 + wx)
    return out


def horse(x, y, seed, coat="#7a4a2a", s=1.0, phase=0.0):
    """Simple side-view horse facing left; (x, y) = hooves line under the body centre."""
    def S(px, py):
        return (x + px * s, y + py * s)
    out = ""
    for i, lx in enumerate((-110, -60, 90, 140)):
        sw = 24 * math.sin(phase + i * 1.7)
        out += ink([S(lx, -200), S(lx + sw * 0.5, -100), S(lx + sw, -10)], 20 * s, seed + i, "#3a2418", taper=False)
    out += blob([S(-170, -300), S(-40, -330), S(150, -320), S(200, -260), S(170, -190), S(-150, -190)], coat, 5 * s, seed + 10)
    out += blob([S(-150, -300), S(-210, -400), S(-260, -420), S(-300, -390), S(-280, -350), S(-220, -330), S(-170, -230)], coat, 5 * s, seed + 11)
    out += blob([S(-170, -400), S(-120, -390), S(-140, -300)], "#2a1c14", 3 * s, seed + 12)
    out += ink([S(195, -300), S(250, -240), S(240, -170)], 12 * s, seed + 13, "#2a1c14")
    out += blob(ellipse_pts(*S(-262, -400), 6 * s, 6 * s, 8, seed + 14), INK, 0, seed + 15)
    out += ink([S(-230, -360), S(-120, -290), S(-40, -300)], 4 * s, seed + 16, "#e8b83a", taper=False)
    return out


def stagecoach(x, y, seed, body="#8a2a2a", trim="#e8b83a", wheel="#3a2418"):
    """Side-view stagecoach (facing left) with a driver's box at front-left; (x, y) = ground line under its centre."""
    out = ""
    out += blob([(x - 300, y - 620), (x + 280, y - 640), (x + 320, y - 300), (x - 320, y - 290)], body, 6, seed)
    out += poly([(x + 60, y - 630), (x + 280, y - 640), (x + 320, y - 300), (x + 120, y - 300)], "#5a1a1a", seed + 1, opacity=0.5)
    out += blob(rect_pts(x - 150, y - 560, 260, 170, 2), "#f4d79a", 4, seed + 2)
    out += ink([(x - 20, y - 560), (x - 20, y - 390)], 6, seed + 3, INK, taper=False)
    out += ink([(x - 300, y - 600), (x + 290, y - 616)], 8, seed + 4, trim, taper=False)
    out += ink([(x - 320, y - 320), (x + 320, y - 330)], 8, seed + 5, trim, taper=False)
    out += blob([(x - 280, y - 680), (x + 260, y - 700), (x + 240, y - 640), (x - 260, y - 625)], "#4a2a1a", 5, seed + 6)
    out += blob([(x - 500, y - 420), (x - 300, y - 440), (x - 300, y - 360), (x - 520, y - 350)], "#5a3826", 5, seed + 7)
    for wx, r in ((-230, 130), (210, 160)):
        out += blob(ellipse_pts(x + wx, y - r, r, r, 18, seed + 10 + wx), wheel, 6, seed + 11 + wx)
        out += blob(ellipse_pts(x + wx, y - r, r * 0.75, r * 0.75, 16, seed + 12 + wx), "#c9a46a", 3, seed + 13 + wx)
        for k in range(8):
            a = k * math.pi / 4
            out += ink([(x + wx, y - r), (x + wx + math.cos(a) * r * 0.8, y - r + math.sin(a) * r * 0.8)], 7, seed + 20 + wx + k, wheel, taper=False)
        out += blob(ellipse_pts(x + wx, y - r, 20, 20, 10, seed + 30 + wx), trim, 3, seed + 31 + wx)
    out += glint(x - 100, y - 540, 16)
    return out


def skull_diagram(x, y, r, seed, path=True, rod=False, paper=True, rod_color="#5a5f66"):
    """Pale side-view cartoon skull (facing left) on parchment; dashed line shows the rod's path:
    under the left cheekbone, up behind the eye and out of the top. Educational, not gory."""
    out = ""
    if paper:
        out += blob([(x - r * 1.7, y - r * 1.7), (x + r * 1.7, y - r * 1.75), (x + r * 1.75, y + r * 1.7), (x - r * 1.72, y + r * 1.66)], "#f4ead2", 5, seed)
        out += ticks(x - r * 1.6, y - r * 1.6, x + r * 1.6, y + r * 1.6, 30, seed + 1, 18, 2.0, INK, angle=0.4, opacity=0.18)
    cr = [(x - r * 0.95, y - r * 0.1), (x - r * 0.8, y - r * 0.75), (x - r * 0.2, y - r * 1.05), (x + r * 0.55, y - r * 0.9), (x + r * 0.95, y - r * 0.3),
          (x + r * 0.85, y + r * 0.35), (x + r * 0.45, y + r * 0.55), (x + r * 0.2, y + r * 0.95), (x - r * 0.45, y + r * 0.95),
          (x - r * 0.6, y + r * 0.6), (x - r * 1.0, y + r * 0.45), (x - r * 1.05, y + r * 0.15)]
    out += blob(cr, "#f2ead6", 6, seed + 2)
    out += poly([(x + r * 0.2, y - r * 1.0), (x + r * 0.95, y - r * 0.3), (x + r * 0.85, y + r * 0.35), (x + r * 0.3, y + r * 0.3)], "#d9cba8", seed + 3, opacity=0.7)
    out += blob(ellipse_pts(x - r * 0.55, y - r * 0.12, r * 0.22, r * 0.2, 12, seed + 4), "#3a2a2a", 4, seed + 5)
    out += blob([(x - r * 0.98, y + r * 0.15), (x - r * 0.88, y + r * 0.08), (x - r * 0.86, y + r * 0.3)], "#3a2a2a", 3, seed + 6)
    for i in range(5):
        tx = x - r * 0.95 + i * r * 0.11
        out += ink([(tx, y + r * 0.52), (tx + 2, y + r * 0.68)], 3, seed + 10 + i, INK, opacity=0.7)
    out += ink([(x - r * 0.4, y + r * 0.28), (x - r * 0.05, y + r * 0.24), (x + r * 0.2, y + r * 0.4)], 4, seed + 16, INK, opacity=0.6)
    out += ink([(x - r * 0.1, y - r * 0.95), (x + r * 0.05, y - r * 0.5), (x + r * 0.3, y - r * 0.35)], 3, seed + 17, INK, opacity=0.4)
    entry = (x - r * 0.62, y + r * 0.34)
    exit_ = (x - r * 0.18, y - r * 1.06)
    if path:
        for k in range(8):
            t0, t1 = k / 8, k / 8 + 0.07
            out += ink([(entry[0] + (exit_[0] - entry[0]) * t0, entry[1] + (exit_[1] - entry[1]) * t0),
                        (entry[0] + (exit_[0] - entry[0]) * t1, entry[1] + (exit_[1] - entry[1]) * t1)], 7, seed + 20 + k, "#d43a4a", taper=False)
        ax, ay = exit_[0] + (exit_[0] - entry[0]) * 0.25, exit_[1] + (exit_[1] - entry[1]) * 0.25
        out += ink([exit_, (ax, ay)], 7, seed + 30, "#d43a4a", taper=False)
        out += ink([(ax - r * 0.12, ay + r * 0.06), (ax, ay), (ax + r * 0.08, ay + r * 0.12)], 7, seed + 31, "#d43a4a", taper=False)
    if rod:
        out += tamping_iron(x + r * 1.2, y + r * 1.4, x + r * 1.35, y - r * 1.5, seed + 40, w=r * 0.12)
    return out


def display_case(x, y, w, h, seed, inner=""):
    """Glass museum case on a wooden plinth; `inner` SVG is drawn inside before the glass."""
    out = blob(rect_pts(x - 20, y + h, w + 40, 300, 2), "#5a3424", 6, seed)
    out += poly([(x + w * 0.5, y + h), (x + w + 20, y + h), (x + w + 20, y + h + 300), (x + w * 0.7, y + h + 300)], "#3a2014", seed + 1, opacity=0.6)
    out += blob(rect_pts(x, y, w, h, 2), "#1e2a2e", 5, seed + 2)
    out += inner
    out += poly([(x, y), (x + w * 0.35, y), (x + w * 0.05, y + h), (x, y + h)], "#cfe8ee", seed + 3, opacity=0.16)
    out += ink([(x + w * 0.6, y + 30), (x + w * 0.85, y + 30)], 6, seed + 4, "#ffffff", opacity=0.5)
    out += blob(rect_pts(x + w * 0.3, y + h + 80, w * 0.4, 70, 1), "#e8b83a", 3, seed + 5)
    out += dash_rows(x + w * 0.33, y + h + 95, x + w * 0.67, y + h + 140, 2, seed + 6, 12, 8, 2.0, INK, 0.6)
    return out


# ---------------------------------------------------------------- h004 props (tickling)
def feather(x, y, length, angle, seed, color="#f4f0e6", vane2="#e46a8a"):
    """A long quill feather from the quill tip (x, y) along `angle` (radians)."""
    dx, dy = math.cos(angle), math.sin(angle)
    nx, ny = -dy, dx
    tip = (x + dx * length, y + dy * length)
    out = ""
    left, right = [], []
    for i in range(9):
        t = 0.1 + 0.9 * i / 8
        wdt = length * 0.085 * math.sin(math.pi * min(1, (t - 0.06) / 0.94)) ** 0.7 + 4
        px, py = x + dx * length * t, y + dy * length * t
        left.append((px + nx * wdt, py + ny * wdt))
        right.append((px - nx * wdt * 0.8, py - ny * wdt * 0.8))
    out += blob(left + [tip] + right[::-1], color, 4, seed)
    out += poly(left + [tip, (tip[0] - nx * 2, tip[1] - ny * 2)] + [(x + dx * length * 0.1, y + dy * length * 0.1)], vane2, seed + 1, opacity=0.45)
    for i in range(10):
        t = 0.28 + i * 0.07
        px, py = x + dx * length * t, y + dy * length * t
        for side in (1, -0.8):
            out += ink([(px, py), (px + side * nx * length * 0.07 + dx * 26, py + side * ny * length * 0.07 + dy * 26)], 2.0, seed + 10 + i, INK, opacity=0.5)
    for k in range(2):
        t = 0.45 + k * 0.25
        px, py = x + dx * length * t, y + dy * length * t
        out += poly([(px + nx * 3, py + ny * 3), (px + nx * length * 0.1 + dx * 8, py + ny * length * 0.1 + dy * 8),
                     (px + nx * length * 0.1 + dx * 22, py + ny * length * 0.1 + dy * 22)], "#2a1c14", seed + 40 + k, opacity=0.9)
    out += ink([(x - dx * 30, y - dy * 30), tip], 8, seed + 2, "#4a2a1e", taper=False)
    return out


def robot_arm(x, y, seed, a1=-1.2, a2=0.9, l1=300, l2=260, body="#e2e6ee", joint="#e8743a", pad="#ffd27a", s=1.0, flip=False):
    """Boxy 1990s lab manipulator: base block on the bench at (x, y), two segments, a soft pad on the end."""
    f = -1 if flip else 1
    l1, l2 = l1 * s, l2 * s
    out = blob(rect_pts(x - 110 * s, y - 90 * s, 220 * s, 90 * s, 2), "#4a4f60", 5, seed)
    out += dash_rows(x - 90 * s, y - 70 * s, x + 90 * s, y - 20 * s, 2, seed + 1, 14, 10, 2.0, "#e8e2d0", 0.5)
    out += blob(rect_pts(x - 50 * s, y - 160 * s, 100 * s, 80 * s, 2), body, 5, seed + 2)
    j0 = (x, y - 160 * s)
    j1 = (j0[0] + f * math.cos(a1) * l1, j0[1] + math.sin(a1) * l1)
    j2 = (j1[0] + f * math.cos(a1 + a2) * l2, j1[1] + math.sin(a1 + a2) * l2)
    for (pa, pb, w, sd) in ((j0, j1, 52 * s, 3), (j1, j2, 40 * s, 4)):
        ang = math.atan2(pb[1] - pa[1], pb[0] - pa[0])
        nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
        out += blob([(pa[0] + nx, pa[1] + ny), (pb[0] + nx, pb[1] + ny), (pb[0] - nx, pb[1] - ny), (pa[0] - nx, pa[1] - ny)], body, 5, seed + sd)
        out += poly([(pa[0] - nx * 0.2, pa[1] - ny * 0.2), (pb[0] - nx * 0.2, pb[1] - ny * 0.2), (pb[0] - nx, pb[1] - ny), (pa[0] - nx, pa[1] - ny)],
                    "#9aa2b8", seed + sd + 10, opacity=0.7)
    out += ink([j0, (j1[0] + 20 * s, j1[1] + 30 * s), (j2[0] + 10 * s, j2[1] + 20 * s)], 3 * s, seed + 20, "#d43a4a", opacity=0.8)
    for (jx, jy), r in ((j0, 38 * s), (j1, 32 * s)):
        out += blob(ellipse_pts(jx, jy, r, r, 12, seed + int(jx) % 97), joint, 4, seed + int(jy) % 89)
        out += f'<circle cx="{jx:.0f}" cy="{jy:.0f}" r="{r * 0.3:.0f}" fill="{INK}"/>'
    out += blob(ellipse_pts(j2[0], j2[1], 44 * s, 30 * s, 12, seed + 30, 0.15), pad, 4, seed + 31)
    out += dots(j2[0] - 30 * s, j2[1] - 18 * s, j2[0] + 30 * s, j2[1] + 18 * s, 14, seed + 32, 3 * s, "#c08a3a", 0.8)
    return out


def brain_diagram(x, y, r, seed, glow=True, paper=True, glow_color="#ffd166", arrow=False):
    """Side-view cartoon brain (front to the left) on paper; the cerebellum at the back-bottom is ribbed and can glow."""
    out = ""
    if paper:
        out += blob([(x - r * 1.75, y - r * 1.5), (x + r * 1.75, y - r * 1.55), (x + r * 1.8, y + r * 1.55), (x - r * 1.72, y + r * 1.5)], "#f4ead2", 5, seed)
        out += ticks(x - r * 1.6, y - r * 1.4, x + r * 1.6, y + r * 1.4, 26, seed + 1, 18, 2.0, INK, angle=0.4, opacity=0.16)
    cbx, cby = x + r * 0.62, y + r * 0.55
    if glow:
        out += blob(ellipse_pts(cbx, cby, r * 0.62, r * 0.48, 14, seed + 2, 0.1), glow_color, 0, seed + 2, opacity=0.55)
    # brainstem
    out += blob([(x + r * 0.15, y + r * 0.45), (x + r * 0.38, y + r * 0.42), (x + r * 0.34, y + r * 1.25), (x + r * 0.16, y + r * 1.28)], "#e98a8a", 4, seed + 3)
    # cerebellum: ribbed half-moon
    out += blob(ellipse_pts(cbx, cby, r * 0.42, r * 0.3, 14, seed + 4, 0.05), "#d8607a", 5, seed + 5)
    for k in range(5):
        yy = cby - r * 0.2 + k * r * 0.1
        out += ink([(cbx - r * 0.34, yy), (cbx, yy + r * 0.03), (cbx + r * 0.34, yy - r * 0.01)], 2.6, seed + 6 + k, INK, opacity=0.7)
    # cerebrum: big lumpy mass
    cr = ellipse_pts(x - r * 0.05, y - r * 0.2, r * 1.0, r * 0.72, 18, seed + 12, 0.06)
    out += blob(cr, "#f2a0a8", 6, seed + 13)
    out += poly([(x + r * 0.1, y - r * 0.9), (x + r * 0.95, y - r * 0.35), (x + r * 0.8, y + r * 0.35), (x + r * 0.2, y + r * 0.2)], "#e07f8e", seed + 14, opacity=0.6)
    rr = rng(seed + 15)
    for k in range(9):
        sx = x - r * 0.8 + rr.random() * r * 1.5
        sy = y - r * 0.7 + rr.random() * r * 0.9
        out += ink([(sx, sy), (sx + r * 0.12, sy - r * 0.08), (sx + r * 0.2, sy + r * 0.05), (sx + r * 0.32, sy - r * 0.02)], 3, seed + 16 + k, INK, opacity=0.55)
    out += ink([(x - r * 0.5, y + r * 0.15), (x - r * 0.1, y - r * 0.02), (x + r * 0.35, y + r * 0.12)], 4, seed + 30, INK, opacity=0.7)
    if arrow:
        out += ink([(cbx + r * 0.5, cby + r * 0.1), (cbx + r * 1.0, cby - r * 0.3)], 8, seed + 31, "#2b3f8f", taper=False)
        out += ink([(cbx + r * 0.62, cby + r * 0.0), (cbx + r * 0.5, cby + r * 0.1), (cbx + r * 0.62, cby + r * 0.2)], 8, seed + 32, "#2b3f8f", taper=False)
    return out


def stopwatch(x, y, r, seed, hand=0.4, face="#f6f0dc", rim="#c8ccd6", wedge=None):
    """Chunky stopwatch; `hand` is the fraction of a turn; `wedge` shades 0..wedge of the dial in red."""
    out = blob(rect_pts(x - r * 0.18, y - r * 1.32, r * 0.36, r * 0.3, 1), rim, 4, seed)
    out += blob(ellipse_pts(x, y - r * 1.38, r * 0.2, r * 0.1, 10, seed + 1), "#e8743a", 3, seed + 2)
    out += blob(ellipse_pts(x, y, r * 1.08, r * 1.08, 20, seed + 3), rim, 6, seed + 4)
    out += blob(ellipse_pts(x, y, r * 0.9, r * 0.9, 20, seed + 5), face, 4, seed + 6)
    if wedge:
        pts = [(x, y)] + [(x + math.sin(2 * math.pi * wedge * k / 10) * r * 0.86, y - math.cos(2 * math.pi * wedge * k / 10) * r * 0.86) for k in range(11)]
        out += poly(pts, "#e84a5a", seed + 7, opacity=0.6)
    for k in range(12):
        a = 2 * math.pi * k / 12
        out += ink([(x + math.sin(a) * r * 0.72, y - math.cos(a) * r * 0.72), (x + math.sin(a) * r * 0.84, y - math.cos(a) * r * 0.84)], 4, seed + 10 + k, INK)
    a = 2 * math.pi * hand
    out += ink([(x, y), (x + math.sin(a) * r * 0.7, y - math.cos(a) * r * 0.7)], 7, seed + 30, "#d43a4a")
    out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r * 0.08:.0f}" fill="{INK}"/>'
    out += glint(x - r * 0.45, y - r * 0.45, r * 0.16)
    return out


def armchair(x, y, seed, cover="#c0392b", dark="#8a2420", w=520):
    """Squashy wingback armchair, front view; (x, y) = floor line under its centre."""
    out = blob([(x - w * 0.5, y - 40), (x - w * 0.52, y - 640), (x - w * 0.3, y - 700), (x + w * 0.3, y - 700), (x + w * 0.52, y - 640), (x + w * 0.5, y - 40)], cover, 6, seed)
    out += poly([(x + w * 0.1, y - 700), (x + w * 0.52, y - 640), (x + w * 0.5, y - 40), (x + w * 0.2, y - 40)], dark, seed + 1, opacity=0.6)
    for side in (-1, 1):
        out += blob(ellipse_pts(x + side * w * 0.46, y - 330, w * 0.14, 150, 12, seed + 2 + side), cover if side < 0 else dark, 5, seed + 4 + side)
    out += blob([(x - w * 0.36, y - 300), (x + w * 0.36, y - 300), (x + w * 0.38, y - 160), (x - w * 0.38, y - 160)], "#e0584a", 5, seed + 6)
    out += dots(x - w * 0.4, y - 620, x + w * 0.4, y - 360, 12, seed + 7, 5, "#f4c95e", 0.9)
    for side in (-1, 1):
        out += blob(rect_pts(x + side * w * 0.38 - 18, y - 50, 36, 50, 1), "#3a2418", 3, seed + 8 + side)
    return out


# ---------------------------------------------------------------- h005 props (Marshall and H. pylori)

def spiral_bug(x, y, size, seed, angle=0.0, color="#3a8a3a", flagella=True):
    """Cartoon spiral (corkscrew) bacterium with whip tails at one end; size = body length."""
    ca, sa = math.cos(angle), math.sin(angle)
    pts = []
    n = 12
    for k in range(n + 1):
        t = k / n
        u = (t - 0.5) * size
        v = math.sin(t * math.pi * 3) * size * 0.14
        pts.append((x + u * ca - v * sa, y + u * sa + v * ca))
    out = ink(pts, size * 0.13, seed, INK, taper=False)
    out += ink(pts, size * 0.08, seed + 1, color, taper=False, wobble=0.3)
    if flagella:
        ex, ey = pts[-1]
        for k in (-1, 0, 1):
            out += ink([(ex, ey), (ex + (size * 0.2) * ca - k * size * 0.08 * sa, ey + size * 0.2 * sa + k * size * 0.08 * ca),
                        (ex + size * 0.34 * ca + k * size * 0.05 * sa, ey + size * 0.34 * sa - k * size * 0.04 * ca)], 2.2, seed + 3 + k, INK, opacity=0.8)
    return out


def broth_glass(x, y, h, seed, fill=0.8, broth="#d8c46a", bugs=True, tilt=0.0):
    """Straight drinking glass of cloudy broth; (x, y) = base centre; tilt in radians (towards +x tips the rim right)."""
    w = h * 0.36
    ct, st = math.cos(tilt), math.sin(tilt)

    def T(px, py):
        return (x + px * ct - py * st, y + px * st + py * ct)
    out = blob([T(-w, -h), T(w, -h), T(w * 0.82, 0), T(-w * 0.82, 0)], "#e8f4f4", 5, seed, opacity=0.75)
    fy = -h * fill
    out += blob([T(-w * (0.82 + 0.18 * fill) + 6, fy), T(w * (0.82 + 0.18 * fill) - 6, fy), T(w * 0.8 - 6, -6), T(-w * 0.8 + 6, -6)], broth, 3, seed + 1, opacity=0.95)
    out += dots(x - w * 0.6, y + fy + 10, x + w * 0.6, y - 12, 14, seed + 2, 3.0, "#fff6d0", 0.7)
    if bugs:
        rr = rng(seed + 3)
        for k in range(4):
            px, py = (rr.random() - 0.5) * w * 1.1, fy + 20 + rr.random() * (-fy - 40)
            out += spiral_bug(*T(px, py), h * 0.16, seed + 10 + k, angle=rr.random() * 3, color="#5aa04a", flagella=False)
    out += ink([T(-w * 0.7, -h * 0.9), T(-w * 0.6, -h * 0.2)], 7, seed + 20, "#ffffff", opacity=0.7)
    out += glint(*T(w * 0.5, -h * 0.85), 12)
    return out


def petri_dish(x, y, r, seed, colonies=12, colony="#e8d27a", agar="#d0603a"):
    """Petri dish seen from slightly above, blood-agar red with cream colonies (colonies=0 for an empty plate)."""
    out = blob(ellipse_pts(x, y + r * 0.08, r * 1.05, r * 0.5, 18, seed), "#cfe6e8", 5, seed + 1, opacity=0.9)
    out += blob(ellipse_pts(x, y, r * 0.92, r * 0.42, 18, seed + 2), agar, 3, seed + 3)
    rr = rng(seed + 4)
    for k in range(colonies):
        a, d = rr.random() * 6.283, rr.random() ** 0.5
        out += blob(ellipse_pts(x + math.cos(a) * d * r * 0.75, y + math.sin(a) * d * r * 0.32, 9 + rr.random() * 7, 5 + rr.random() * 3, 8, seed + 5 + k),
                    colony, 1.6, seed + 30 + k)
    out += ink([(x - r * 0.6, y - r * 0.3), (x - r * 0.1, y - r * 0.42)], 5, seed + 60, "#ffffff", opacity=0.6)
    return out


def microscope(x, y, s, seed, body="#2a3440", accent="#e8b83a"):
    """Chunky lab microscope; (x, y) = base centre on the bench."""
    out = blob([(x - 130 * s, y), (x + 130 * s, y), (x + 110 * s, y - 40 * s), (x - 110 * s, y - 40 * s)], body, 5, seed)
    out += blob([(x + 40 * s, y - 40 * s), (x + 90 * s, y - 40 * s), (x + 80 * s, y - 300 * s), (x + 30 * s, y - 280 * s)], body, 5, seed + 1)
    out += blob([(x - 80 * s, y - 110 * s), (x + 60 * s, y - 110 * s), (x + 60 * s, y - 90 * s), (x - 80 * s, y - 90 * s)], "#5a6a78", 4, seed + 2)
    out += blob([(x - 60 * s, y - 380 * s), (x - 10 * s, y - 400 * s), (x + 20 * s, y - 160 * s), (x - 20 * s, y - 150 * s)], "#3a4652", 5, seed + 3)
    out += blob(rect_pts(x - 80 * s, y - 440 * s, 60 * s, 60 * s, 1), "#3a4652", 4, seed + 4)
    out += blob(ellipse_pts(x + 75 * s, y - 180 * s, 26 * s, 26 * s, 10, seed + 5), accent, 4, seed + 6)
    out += blob(ellipse_pts(x - 15 * s, y - 135 * s, 12 * s, 22 * s, 8, seed + 7), "#c8ccd6", 3, seed + 8)
    out += glint(x - 50 * s, y - 425 * s, 10 * s)
    return out


def scope_view(x, y, r, seed, bugs=9, tissue="#f2a0b8"):
    """What the microscope shows: a bright circle of pink stomach lining with dark spiral bacteria on it."""
    out = blob(ellipse_pts(x, y, r * 1.12, r * 1.12, 24, seed), "#141018", 5, seed + 1)
    out += blob(ellipse_pts(x, y, r, r, 24, seed + 2), "#fbe8ee", 3, seed + 3)
    # wavy lining folds
    for k in range(4):
        yy = y - r * 0.55 + k * r * 0.36
        out += blob([(x - r * 0.9, yy), (x - r * 0.4, yy - r * 0.12), (x + r * 0.1, yy + r * 0.04), (x + r * 0.9, yy - r * 0.1),
                     (x + r * 0.9, yy + r * 0.14), (x - r * 0.9, yy + r * 0.2)], tissue, 2.5, seed + 4 + k, opacity=0.85)
    rr = rng(seed + 10)
    for k in range(bugs):
        a, d = rr.random() * 6.283, rr.random() ** 0.6 * 0.72
        out += spiral_bug(x + math.cos(a) * d * r, y + math.sin(a) * d * r, r * 0.26, seed + 20 + k, angle=rr.random() * 3, color="#3a6a2a")
    out += glint(x - r * 0.55, y - r * 0.55, r * 0.08)
    return out


def stomach_diagram(x, y, r, seed, inflamed=0.0, bugs=0, paper=True, arrow=False):
    """Textbook J-shaped stomach (oesophagus top-left, duodenum lower right). inflamed 0..1 adds red patches;
    bugs adds spiral bacteria on the lining."""
    out = ""
    if paper:
        out += blob([(x - r * 1.6, y - r * 1.6), (x + r * 1.6, y - r * 1.64), (x + r * 1.66, y + r * 1.5), (x - r * 1.6, y + r * 1.55)], "#f4ead2", 5, seed)
        out += ticks(x - r * 1.5, y - r * 1.5, x + r * 1.5, y + r * 1.4, 22, seed + 1, 18, 2.0, INK, angle=0.4, opacity=0.16)
    # oesophagus
    out += blob([(x - r * 0.55, y - r * 1.5), (x - r * 0.3, y - r * 1.5), (x - r * 0.15, y - r * 0.75), (x - r * 0.45, y - r * 0.7)], "#e98a8a", 4, seed + 2)
    body = [(x - r * 0.5, y - r * 0.8), (x - r * 0.05, y - r * 0.95), (x + r * 0.45, y - r * 0.8), (x + r * 0.7, y - r * 0.3),
            (x + r * 0.6, y + r * 0.45), (x + r * 0.95, y + r * 0.55), (x + r * 1.2, y + r * 0.45), (x + r * 1.25, y + r * 0.85),
            (x + r * 0.8, y + r * 1.05), (x + r * 0.2, y + r * 1.0), (x - r * 0.6, y + r * 0.6), (x - r * 0.85, y - r * 0.1)]
    out += blob(body, "#f2a0a8", 6, seed + 3)
    out += poly([(x + r * 0.2, y - r * 0.9), (x + r * 0.7, y - r * 0.3), (x + r * 0.6, y + r * 0.45), (x + r * 0.15, y + r * 0.55)], "#e07f8e", seed + 4, opacity=0.55)
    # rugae (lining folds)
    for k in range(5):
        yy = y - r * 0.5 + k * r * 0.25
        out += ink([(x - r * 0.6, yy + r * 0.1), (x - r * 0.25, yy - r * 0.04), (x + r * 0.05, yy + r * 0.06), (x + r * 0.4, yy - r * 0.02)],
                   3, seed + 5 + k, INK, opacity=0.45)
    # duodenum stub
    out += blob([(x + r * 1.15, y + r * 0.45), (x + r * 1.5, y + r * 0.5), (x + r * 1.5, y + r * 0.8), (x + r * 1.2, y + r * 0.85)], "#e98a8a", 4, seed + 12)
    if inflamed > 0:
        rr = rng(seed + 13)
        for k in range(int(3 + 6 * inflamed)):
            px, py = x - r * 0.5 + rr.random() * r * 1.1, y - r * 0.5 + rr.random() * r * 1.2
            out += blob(ellipse_pts(px, py, r * (0.1 + 0.08 * inflamed), r * 0.07, 10, seed + 14 + k, 0.25), "#d42a3a", 0, seed + 40 + k, opacity=0.45 + 0.4 * inflamed)
    if bugs:
        rr = rng(seed + 60)
        for k in range(bugs):
            px, py = x - r * 0.55 + rr.random() * r * 1.15, y - r * 0.55 + rr.random() * r * 1.25
            out += spiral_bug(px, py, r * 0.22, seed + 61 + k, angle=rr.random() * 3, color="#3a8a3a", flagella=False)
    if arrow:
        out += ink([(x - r * 1.4, y + r * 1.2), (x - r * 0.8, y + r * 0.55)], 9, seed + 90, "#2b3f8f", taper=False)
        out += ink([(x - r * 1.0, y + r * 0.55), (x - r * 0.8, y + r * 0.55), (x - r * 0.82, y + r * 0.75)], 9, seed + 91, "#2b3f8f", taper=False)
    out += glint(x - r * 0.3, y - r * 0.6, r * 0.07)
    return out


def alarm_clock(x, y, r, seed, hour=6, minute=0, body="#e84a3a"):
    """Twin-bell wind-up alarm clock; (x, y) = dial centre."""
    out = ""
    for side in (-1, 1):
        out += blob(ellipse_pts(x + side * r * 0.62, y - r * 0.92, r * 0.34, r * 0.24, 12, seed + side, 0, side * 0.5), "#e8b83a", 4, seed + 2 + side)
        out += ink([(x + side * r * 0.5, y + r * 0.8), (x + side * r * 0.75, y + r * 1.15)], 9, seed + 5 + side, INK, taper=False)
    out += blob(ellipse_pts(x, y, r, r, 20, seed + 8), body, 6, seed + 9)
    out += blob(ellipse_pts(x, y, r * 0.8, r * 0.8, 20, seed + 10), "#f6f0dc", 4, seed + 11)
    for k in range(12):
        a = 2 * math.pi * k / 12
        out += ink([(x + math.sin(a) * r * 0.62, y - math.cos(a) * r * 0.62), (x + math.sin(a) * r * 0.72, y - math.cos(a) * r * 0.72)], 4, seed + 12 + k, INK)
    ah = 2 * math.pi * ((hour % 12) + minute / 60) / 12
    am = 2 * math.pi * minute / 60
    out += ink([(x, y), (x + math.sin(ah) * r * 0.4, y - math.cos(ah) * r * 0.4)], 9, seed + 30, INK, taper=False)
    out += ink([(x, y), (x + math.sin(am) * r * 0.6, y - math.cos(am) * r * 0.6)], 6, seed + 31, INK, taper=False)
    out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r * 0.07:.0f}" fill="{INK}"/>'
    out += glint(x - r * 0.4, y - r * 0.4, r * 0.12)
    return out


def scope_monitor(x, y, w, seed, inflamed=True, bugs=True):
    """1980s endoscopy TV monitor on a cart, showing the pink stomach lining; (x, y) = top-left of the screen box."""
    h = w * 0.8
    out = blob(rect_pts(x - 20, y - 20, w + 40, h + 40, 2), "#3a3a42", 6, seed)
    out += blob(ellipse_pts(x + w / 2, y + h / 2, w * 0.46, h * 0.44, 18, seed + 1), "#f4a0a8", 4, seed + 2)
    for k in range(3):
        yy = y + h * (0.3 + k * 0.2)
        out += ink([(x + w * 0.15, yy), (x + w * 0.45, yy - 14), (x + w * 0.85, yy + 6)], 4, seed + 3 + k, "#b8506a", opacity=0.8)
    if inflamed:
        for k, (px, py) in enumerate(((0.35, 0.35), (0.62, 0.55), (0.42, 0.7))):
            out += blob(ellipse_pts(x + w * px, y + h * py, w * 0.08, h * 0.05, 10, seed + 10 + k, 0.2), "#d42a3a", 0, seed + 20 + k, opacity=0.7)
    if bugs:
        for k, (px, py) in enumerate(((0.3, 0.5), (0.6, 0.32), (0.7, 0.66))):
            out += spiral_bug(x + w * px, y + h * py, w * 0.12, seed + 30 + k, angle=k * 1.1, color="#3a8a3a", flagella=False)
    out += blob(rect_pts(x + w * 0.3, y + h + 20, w * 0.4, 60, 1), "#3a3a42", 4, seed + 40)
    out += blob(rect_pts(x - 10, y + h + 80, w + 20, 40, 1), "#5a5a66", 4, seed + 41)
    for dx in (0, w):
        out += ink([(x + dx, y + h + 120), (x + dx, y + h + 520)], 9, seed + 42 + dx, INK, taper=False)
    out += glint(x + 30, y + 30, 14)
    return out


def animal_cage(x, y, w, seed, critter="#f4f0e6"):
    """Wire lab cage with a small white guinea pig inside; (x, y) = bottom-left."""
    h = w * 0.55
    out = blob(rect_pts(x, y - h, w, h, 1), "#e8e4d8", 4, seed, opacity=0.5)
    out += blob(ellipse_pts(x + w * 0.5, y - h * 0.25, w * 0.2, h * 0.2, 14, seed + 1, 0.1), critter, 4, seed + 2)
    out += blob(ellipse_pts(x + w * 0.66, y - h * 0.32, w * 0.07, h * 0.1, 10, seed + 3), critter, 3, seed + 4)
    out += f'<circle cx="{x + w * 0.69:.0f}" cy="{y - h * 0.34:.0f}" r="5" fill="{INK}"/>'
    out += blob(ellipse_pts(x + w * 0.62, y - h * 0.44, 10, 8, 8, seed + 5), "#f2a0b8", 2, seed + 6)
    for k in range(9):
        xx = x + w * k / 8
        out += ink([(xx, y - h), (xx, y)], 3.4, seed + 10 + k, "#5a5f66", taper=False)
    out += ink([(x, y - h), (x + w, y - h)], 7, seed + 30, "#5a5f66", taper=False)
    out += blob(rect_pts(x - 10, y - 16, w + 20, 26, 1), "#3a5a6a", 4, seed + 31)
    return out


def stink_lines(x, y, h, seed, color="#8ab84a", n=3):
    """Wavy rising breath / smell lines from (x, y) upward."""
    out = ""
    for k in range(n):
        xx = x + (k - (n - 1) / 2) * 36
        pts = [(xx + math.sin(j * 1.4 + k) * 16, y - j * h / 6) for j in range(7)]
        out += ink(pts, 7, seed + k, color, opacity=0.85)
    return out


# ---------------------------------------------------------------- props added for h006 (Charles Osborne's hiccups)

def hog(x, y, s, seed, body="#f4a0a8", dark="#d0707e", flip=False, lifted=False):
    """Fat cartoon farm hog, side view, snout to the right (flip=True: left). (x, y) = ground under its belly.
    lifted=True draws it with its trotters dangling (being hoisted)."""
    f = -1 if flip else 1
    def P(px, py):
        return (x + f * px * s, y + py * s)
    out = ""
    leg_dy = 70 if lifted else 0
    for k, lx in enumerate((-150, -80, 90, 150)):
        out += blob([P(lx - 22, -60), P(lx + 22, -60), P(lx + 20, 10 + leg_dy), P(lx - 20, 10 + leg_dy)], dark, 4, seed + k)
        out += blob([P(lx - 22, 0 + leg_dy), P(lx + 22, 0 + leg_dy), P(lx + 22, 22 + leg_dy), P(lx - 22, 22 + leg_dy)], "#5a2a30", 3, seed + 10 + k)
    out += blob([P(*q) for q in ellipse_pts(0, -150, 240, 130, 18, 0, 0.0)], body, 6, seed + 20, wobble=0.9)
    out += poly([P(-60, -270), P(200, -230), P(220, -110), P(-20, -40)], "#ffd0d4", seed + 21, opacity=0.45)
    out += ticks(x - 200 * s, y - 250 * s, x + 200 * s, y - 60 * s, 12, seed + 22, 12 * s, 2.0, INK, opacity=0.3)
    # head + snout + ear + eye
    out += blob([P(*q) for q in ellipse_pts(225, -190, 95, 85, 14, 0, 0.05)], body, 6, seed + 23)
    out += blob([P(*q) for q in ellipse_pts(310, -170, 38, 44, 12, 0)], "#e88a96", 5, seed + 24)
    out += blob([P(*q) for q in ellipse_pts(316, -180, 7, 11, 6, 0)], "#5a2a30", 0, seed + 25)
    out += blob([P(*q) for q in ellipse_pts(304, -158, 7, 11, 6, 0)], "#5a2a30", 0, seed + 26)
    out += blob([P(190, -260), P(250, -320), P(260, -240)], dark, 4, seed + 27)
    out += blob([P(*q) for q in ellipse_pts(252, -215, 11, 13, 8, 0)], INK, 0, seed + 28)
    out += glint(*P(255, -220), 6 * s)
    # curly tail
    out += ink([P(-235, -190), P(-280, -230), P(-300, -190), P(-270, -170), P(-262, -210)], 6 * s, seed + 29, INK)
    return out


def _glyph(ch, x, y, h, seed, color, w):
    """Chunky hand-inked capital letters for sound effects (H, I, C, Z only)."""
    hw = h * 0.36
    if ch == "H":
        return ink([(x - hw, y - h / 2), (x - hw, y + h / 2)], w, seed, color, taper=False) + \
            ink([(x + hw, y - h / 2), (x + hw, y + h / 2)], w, seed + 1, color, taper=False) + \
            ink([(x - hw, y), (x + hw, y)], w, seed + 2, color, taper=False)
    if ch == "I":
        return ink([(x, y - h / 2), (x, y + h / 2)], w, seed, color, taper=False)
    if ch == "C":
        pts = [(x + hw * math.cos(a), y - h / 2 * math.sin(a)) for a in [0.7 + k * 0.48 for k in range(11)]]
        return ink(pts, w, seed, color, taper=False)
    if ch == "Z":
        return ink([(x - hw, y - h / 2), (x + hw, y - h / 2), (x - hw, y + h / 2), (x + hw, y + h / 2)], w, seed, color, taper=False)
    # letters added for h013 (CRACK, POP, L/R)
    if ch == "A":
        return ink([(x - hw, y + h / 2), (x, y - h / 2), (x + hw, y + h / 2)], w, seed, color, taper=False) + \
            ink([(x - hw * 0.55, y + h * 0.12), (x + hw * 0.55, y + h * 0.12)], w, seed + 1, color, taper=False)
    if ch == "K":
        return ink([(x - hw, y - h / 2), (x - hw, y + h / 2)], w, seed, color, taper=False) + \
            ink([(x + hw, y - h / 2), (x - hw * 0.8, y + h * 0.05)], w, seed + 1, color, taper=False) + \
            ink([(x - hw * 0.3, y - h * 0.08), (x + hw, y + h / 2)], w, seed + 2, color, taper=False)
    if ch == "L":
        return ink([(x - hw * 0.7, y - h / 2), (x - hw * 0.7, y + h / 2), (x + hw, y + h / 2)], w, seed, color, taper=False)
    if ch in ("P", "R"):
        bowl = [(x - hw, y - h / 2), (x + hw * 0.4, y - h / 2), (x + hw, y - h * 0.32), (x + hw, y - h * 0.12),
                (x + hw * 0.4, y + h * 0.04), (x - hw, y + h * 0.04)]
        out = ink([(x - hw, y - h / 2), (x - hw, y + h / 2)], w, seed, color, taper=False) + ink(bowl, w, seed + 1, color, taper=False)
        if ch == "R":
            out += ink([(x - hw * 0.1, y + h * 0.04), (x + hw, y + h / 2)], w, seed + 2, color, taper=False)
        return out
    if ch == "O":
        pts = [(x + hw * 1.05 * math.cos(a), y - h / 2 * math.sin(a)) for a in [k * math.pi / 8 for k in range(17)]]
        return ink(pts, w, seed, color, taper=False)
    return ""


def sfx(word, x, y, h, seed, color="#1d1a22", w=None, angle=0.0):
    """A hand-inked sound-effect word (letters from _glyph), centred at (x, y), slightly rotated."""
    w = w or h * 0.16
    out = ""
    step = h * 0.95
    x0 = x - step * (len(word) - 1) / 2
    for i, ch in enumerate(word):
        cx_, cy_ = x0 + i * step, y + (i - (len(word) - 1) / 2) * step * math.sin(angle)
        out += _glyph(ch, cx_, cy_, h * (1 - 0.06 * ((i + 1) % 2)), seed + i * 5, color, w)
    return out


def hic_burst(x, y, r, seed, fill="#fff04a", text="#d42a3a", crossed=False):
    """Jagged comic burst with a hand-inked HIC! in it. crossed=True strikes it through with a big red X."""
    pts = []
    rr = rng(seed)
    n = 18
    for k in range(n):
        a = 2 * math.pi * k / n
        rad = r * (1.0 if k % 2 == 0 else 0.68) * rr.uniform(0.9, 1.08)
        pts.append((x + math.cos(a) * rad * 1.25, y + math.sin(a) * rad * 0.85))
    out = blob(pts, fill, 6, seed, wobble=0.4)
    out += sfx("HIC", x - r * 0.2, y, r * 0.52, seed + 10, text, r * 0.12, angle=-0.12)
    out += ink([(x + r * 0.78, y - r * 0.3), (x + r * 0.76, y + r * 0.1)], r * 0.12, seed + 30, text, taper=False)
    out += blob(ellipse_pts(x + r * 0.76, y + r * 0.27, r * 0.065, r * 0.065, 8, seed + 31), text, 0, seed + 32)
    if crossed:
        out += ink([(x - r * 1.1, y - r * 0.8), (x + r * 1.1, y + r * 0.8)], r * 0.16, seed + 40, "#c0202a", taper=False)
        out += ink([(x + r * 1.1, y - r * 0.8), (x - r * 1.1, y + r * 0.8)], r * 0.16, seed + 41, "#c0202a", taper=False)
    return out


def hook_beam(x, y, seed, wood="#5a3418", chain_len=340):
    """Barn cross-beam across the top of the frame with a chain and butcher's hook hanging at x."""
    out = blob([(-60, y - 50), (1560, y - 70), (1570, y + 40), (-70, y + 60)], wood, 6, seed)
    out += ticks(0, y - 40, 1500, y + 40, 30, seed + 1, 30, 2.2, INK, angle=0.02, opacity=0.45)
    for k in range(int(chain_len / 40)):
        cy_ = y + 40 + k * 40
        out += blob(ellipse_pts(x, cy_ + 20, 12 if k % 2 else 6, 22, 10, seed + 2 + k), "none", 5, seed + 20 + k, line=True)
    hy = y + 40 + chain_len
    out += ink([(x, hy), (x, hy + 70), (x - 10, hy + 120), (x - 50, hy + 120), (x - 60, hy + 80)], 12, seed + 60, "#4a4a52", taper=False)
    return out


def diaphragm_diagram(x, y, r, seed, spasm=False, paper=True):
    """Textbook chest: two lungs above a dome-shaped diaphragm; spasm=True pulls the dome flat with jolt marks
    and snaps the vocal cords (a little V at the windpipe top) shut."""
    out = ""
    if paper:
        out += blob([(x - r * 1.6, y - r * 1.65), (x + r * 1.6, y - r * 1.62), (x + r * 1.64, y + r * 1.5), (x - r * 1.62, y + r * 1.55)], "#f4ead2", 5, seed)
        out += ticks(x - r * 1.5, y - r * 1.5, x + r * 1.5, y + r * 1.4, 22, seed + 1, 18, 2.0, INK, angle=0.4, opacity=0.16)
    # windpipe
    out += blob([(x - r * 0.1, y - r * 1.45), (x + r * 0.1, y - r * 1.45), (x + r * 0.1, y - r * 0.55), (x - r * 0.1, y - r * 0.55)], "#e8b0a0", 4, seed + 2)
    for k in range(5):
        yy = y - r * 1.35 + k * r * 0.16
        out += ink([(x - r * 0.1, yy), (x + r * 0.1, yy)], 2.6, seed + 3 + k, INK, opacity=0.6)
    # vocal cords
    if spasm:
        out += ink([(x - r * 0.16, y - r * 1.2), (x + r * 0.16, y - r * 1.2)], 7, seed + 10, "#d42a3a", taper=False)
        out += spark_burst(x, y - r * 1.2, r * 0.32, seed + 11, color="#ffd166")
    else:
        out += ink([(x - r * 0.16, y - r * 1.3), (x, y - r * 1.15), (x + r * 0.16, y - r * 1.3)], 5, seed + 10, INK)
    # lungs
    for side in (-1, 1):
        lp = [(x + side * r * 0.16, y - r * 0.9), (x + side * r * 0.55, y - r * 1.05), (x + side * r * 0.95, y - r * 0.4),
              (x + side * r * 1.0, y + r * 0.35), (x + side * r * 0.6, y + r * 0.2), (x + side * r * 0.2, y + r * 0.3)]
        out += blob(lp, "#f2a0b0", 6, seed + 20 + side)
        out += ink([(x + side * r * 0.12, y - r * 0.6), (x + side * r * 0.4, y - r * 0.3), (x + side * r * 0.55, y)], 3, seed + 24 + side, INK, opacity=0.5)
    # diaphragm dome
    dome = 0.15 if spasm else 0.55
    pts = [(x - r * 1.2, y + r * 0.65)] + [(x + r * 1.2 * math.cos(math.pi - math.pi * k / 10),
                                            y + r * 0.65 - r * dome * math.sin(math.pi * k / 10)) for k in range(11)]
    out += ink(pts, r * 0.11, seed + 30, "#c0392b", taper=False)
    if spasm:
        for k in range(3):
            xx = x - r * 0.7 + k * r * 0.7
            out += ink([(xx, y + r * 0.85), (xx, y + r * 1.25)], 9, seed + 40 + k, "#2b3f8f", taper=False)
            out += ink([(xx - r * 0.1, y + r * 0.98), (xx, y + r * 0.85), (xx + r * 0.1, y + r * 0.98)], 9, seed + 45 + k, "#2b3f8f", taper=False)
    return out


def suitcase(x, y, w, seed, body="#8a4a2a", strap="#3a2418"):
    """Battered travelling case held by its handle at (x, y) (handle top centre)."""
    h = w * 0.68
    out = ink([(x - w * 0.15, y + 30), (x - w * 0.12, y), (x + w * 0.12, y), (x + w * 0.15, y + 30)], 9, seed, INK, taper=False)
    out += blob(rect_pts(x - w / 2, y + 30, w, h, 2), body, 6, seed + 1)
    for dx in (-0.28, 0.28):
        out += blob(rect_pts(x + w * dx - 14, y + 30, 28, h, 1), strap, 3, seed + 2 + int(dx * 10))
    out += blob(ellipse_pts(x - w * 0.18, y + 30 + h * 0.4, w * 0.1, w * 0.07, 10, seed + 5), "#f4e0a0", 3, seed + 6)
    out += ticks(x - w * 0.45, y + 50, x + w * 0.45, y + h, 10, seed + 7, 14, 2.0, INK, opacity=0.4)
    return out


def mailbox(x, y, seed, body="#c8ccd6", flag="#d42a3a", post="#6a3a24"):
    """Rural tin mailbox on a post, door open; (x, y) = foot of the post."""
    out = blob(rect_pts(x - 22, y - 520, 44, 520, 1), post, 5, seed)
    out += blob([(x - 160, y - 520), (x + 160, y - 520), (x + 160, y - 640), (x + 120, y - 700), (x - 120, y - 700), (x - 160, y - 640)], body, 6, seed + 1)
    out += blob(ellipse_pts(x - 160, y - 610, 30, 90, 10, seed + 2), "#1d1a22", 4, seed + 3)
    out += ink([(x + 120, y - 640), (x + 120, y - 780)], 9, seed + 4, INK, taper=False)
    out += blob(rect_pts(x + 120, y - 780, 80, 50, 1), flag, 4, seed + 5)
    out += glint(x - 60, y - 670, 14)
    return out


def tally_marks(x, y, groups, seed, h=120, color="#f4ead2"):
    """Chalk tally marks scratched on a wall: `groups` bundles of five."""
    out = ""
    for g in range(groups):
        gx = x + (g % 5) * h * 1.15
        gy = y + (g // 5) * h * 1.4
        for k in range(4):
            out += ink([(gx + k * h * 0.2, gy), (gx + k * h * 0.2 + 4, gy + h)], h * 0.06, seed + g * 10 + k, color)
        out += ink([(gx - h * 0.12, gy + h * 0.75), (gx + h * 0.75, gy + h * 0.2)], h * 0.06, seed + g * 10 + 6, color)
    return out


def photo_wall(x, y, n, seed, frame="#c89a3a"):
    """A row of small framed family snapshots (abstract: coloured ovals, no faces)."""
    out = ""
    rr = rng(seed)
    cols = ("#f2a882", "#d9a07a", "#f6c0a0", "#c88a62", "#eaa07c")
    for i in range(n):
        px, py = x + (i % 4) * 150 + rr.uniform(-8, 8), y + (i // 4) * 170 + rr.uniform(-8, 8)
        out += blob(rect_pts(px, py, 120, 140, 1), frame, 5, seed + i)
        out += blob(rect_pts(px + 14, py + 14, 92, 112, 1), "#e8e0c8", 3, seed + 20 + i)
        out += blob(ellipse_pts(px + 60, py + 62, 24, 28, 10, seed + 40 + i), cols[i % len(cols)], 3, seed + 60 + i)
        out += blob([(px + 22, py + 126), (px + 60, py + 92), (px + 98, py + 126)], ("#3a6fb0", "#c0392b", "#3a8a5a", "#e8b83a")[i % 4], 3, seed + 80 + i)
    return out


def record_book(x, y, w, seed, cover="#e8b83a", band="#1d1a22"):
    """A fat gold record book standing upright, a dark band with a star across the cover."""
    h = w * 1.35
    out = blob(rect_pts(x - w / 2 + w * 0.08, y - h + 10, w, h, 2), "#8a6a1e", 5, seed)
    out += blob(rect_pts(x - w / 2, y - h, w, h, 2), cover, 6, seed + 1)
    out += blob(rect_pts(x - w / 2, y - h * 0.62, w, h * 0.22, 1), band, 3, seed + 2)
    star = [(x + w * 0.28 * math.cos(-math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else 0.45),
             y - h * 0.51 + w * 0.28 * math.sin(-math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else 0.45)) for k in range(10)]
    out += blob(star, "#fff4b0", 3, seed + 3, wobble=0.3)
    out += ticks(x - w * 0.45, y - h * 0.95, x + w * 0.45, y - h * 0.7, 6, seed + 4, 20, 3, "#8a6a1e", angle=0.0, opacity=0.6)
    out += glint(x - w * 0.3, y - h * 0.85, w * 0.08)
    return out


# ---------------------------------------------------------------- props added for h007 (swallowed gum)

GUM = "#ff7fb6"
GUM_DARK = "#d84a8a"


def gum_wad(x, y, r, seed, color=GUM, dark=GUM_DARK):
    """A chewed lump of bubblegum: lumpy pink blob with fold lines and a glint."""
    out = blob(ellipse_pts(x, y, r, r * 0.82, 12, seed, 0.18), color, max(3, r * 0.09), seed + 1)
    out += ink([(x - r * 0.5, y - r * 0.1), (x - r * 0.1, y + r * 0.15), (x + r * 0.35, y - r * 0.05)], max(2, r * 0.07), seed + 2, dark, opacity=0.8)
    out += ink([(x - r * 0.2, y + r * 0.45), (x + r * 0.3, y + r * 0.38)], max(2, r * 0.06), seed + 3, dark, opacity=0.7)
    out += glint(x - r * 0.4, y - r * 0.4, r * 0.22)
    return out


def gum_bubble(x, y, r, seed, color=GUM):
    """A big blown bubble (x, y = centre), thin ink rim, a soft inner ring and a highlight."""
    out = blob(ellipse_pts(x, y, r, r * 0.95, 20, seed), color, 5, seed + 1, wobble=0.5)
    out += blob(ellipse_pts(x + r * 0.08, y + r * 0.08, r * 0.8, r * 0.75, 18, seed + 2), "#ffa8d0", 0, seed + 3, opacity=0.6)
    out += ink([(x - r * 0.6, y - r * 0.2), (x - r * 0.45, y - r * 0.55), (x - r * 0.15, y - r * 0.72)], r * 0.07, seed + 4, "#fff4fa", opacity=0.9)
    out += glint(x - r * 0.45, y - r * 0.5, r * 0.14)
    return out


def gum_pack(x, y, seed, angle=-0.15, s=1.0, body="#2ab0a0", band="#fff04a"):
    """A pack of stick gum with one stick poking out; (x, y) = centre."""
    c, sn = math.cos(angle), math.sin(angle)
    def T(px, py):
        return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    out = blob([T(-60, -150), T(60, -150), T(60, -95), T(-60, -95)], "#f6f0e4", 4, seed)
    out += blob([T(-60, -130), T(60, -130), T(60, -110), T(-60, -110)], GUM, 0, seed + 1)
    out += blob([T(-90, -110), T(90, -110), T(90, 150), T(-90, 150)], body, 6, seed + 2)
    out += blob([T(-90, -10), T(90, -10), T(90, 50), T(-90, 50)], band, 3, seed + 3)
    out += blob(ellipse_pts(*T(0, 20), 34 * s, 22 * s, 12, seed + 4), GUM, 3, seed + 5)
    out += poly([T(20, -110), T(90, -110), T(90, 150), T(60, 150)], "#ffffff", seed + 6, opacity=0.18)
    out += glint(*T(-60, -80), 12 * s)
    return out


def _tube(path, w, seed, color, hi="#ffffff"):
    out = ink(path, w + 12, seed, INK, taper=False, wobble=0.4)
    out += ink(path, w, seed + 1, color, taper=False, wobble=0.3)
    out += ink([(px - w * 0.18, py - w * 0.18) for px, py in path], w * 0.18, seed + 2, hi, taper=False, wobble=0.3, opacity=0.45)
    return out


def _along(path, t):
    segs = [(path[i], path[i + 1], math.dist(path[i], path[i + 1])) for i in range(len(path) - 1)]
    total = sum(L for _, _, L in segs)
    d = max(0.0, min(1.0, t)) * total
    for a, b, L in segs:
        if d <= L:
            f = d / L if L else 0
            return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        d -= L
    return path[-1]


def gut_diagram(x, y, r, seed, gum=None, plug=False, paper=True, arrows=False):
    """Textbook gut on paper: oesophagus, stomach, coiled small intestine framed by the large intestine.
    gum = 0..1 places a pink gum lump along the route (mouth -> stomach -> small intestine -> large intestine -> exit),
    or an explicit (x, y) tuple.
    plug=True draws a big gum-and-stool plug lodged in the lower large intestine (no gore). arrows adds squeeze marks."""
    out = ""
    if paper:
        out += blob([(x - r * 1.55, y - r * 2.05), (x + r * 1.55, y - r * 2.1), (x + r * 1.6, y + r * 1.95), (x - r * 1.58, y + r * 1.9)], "#f4ead2", 6, seed)
        out += ticks(x - r * 1.45, y - r * 1.95, x + r * 1.45, y + r * 1.8, 26, seed + 1, 18, 2.0, INK, angle=0.4, opacity=0.14)
    oes = [(x - r * 0.25, y - r * 1.95), (x - r * 0.22, y - r * 1.6), (x - r * 0.2, y - r * 1.3)]
    large = [(x + r * 0.95, y + r * 0.95), (x + r * 1.0, y + r * 0.3), (x + r * 0.98, y - r * 0.4), (x + r * 0.85, y - r * 0.62),
             (x, y - r * 0.6), (x - r * 0.85, y - r * 0.62), (x - r * 0.98, y - r * 0.4), (x - r * 1.0, y + r * 0.4),
             (x - r * 0.95, y + r * 1.05), (x - r * 0.6, y + r * 1.3), (x - r * 0.15, y + r * 1.35), (x - r * 0.05, y + r * 1.75)]
    small = [(x + r * 0.45, y - r * 1.0), (x + r * 0.6, y - r * 0.75), (x + r * 0.55, y - r * 0.35)]
    rows = [-0.3, -0.05, 0.2, 0.45, 0.7]
    for i, ry in enumerate(rows):
        xs = (0.6, -0.6) if i % 2 == 0 else (-0.6, 0.6)
        small += [(x + r * xs[0], y + r * ry), (x + r * xs[1], y + r * ry)]
    small += [(x + r * 0.6, y + r * 0.9), (x + r * 0.95, y + r * 0.95)]
    out += _tube(large, r * 0.2, seed + 10, "#e89070", "#ffd0b0")
    out += _tube(small, r * 0.1, seed + 20, "#f6a8b0", "#ffe0e4")
    # stomach (J-shaped bag), drawn over the top of the coils
    st = [(x - r * 0.28, y - r * 1.35), (x + r * 0.05, y - r * 1.42), (x + r * 0.45, y - r * 1.3), (x + r * 0.62, y - r * 1.02),
          (x + r * 0.5, y - r * 0.86), (x + r * 0.1, y - r * 0.8), (x - r * 0.35, y - r * 0.92), (x - r * 0.48, y - r * 1.15)]
    out += blob(st, "#f2a0a8", 6, seed + 30)
    out += poly([(x + r * 0.15, y - r * 1.4), (x + r * 0.6, y - r * 1.05), (x + r * 0.45, y - r * 0.86), (x + r * 0.1, y - r * 0.82)], "#e07f8e", seed + 31, opacity=0.5)
    for k in range(3):
        yy = y - r * (1.25 - k * 0.13)
        out += ink([(x - r * 0.3, yy), (x, yy - r * 0.04), (x + r * 0.35, yy + r * 0.02)], 3, seed + 32 + k, INK, opacity=0.4)
    out += _tube(oes, r * 0.11, seed + 40, "#e98a8a", "#ffd0d0")
    if arrows:
        for k, (ax, ay) in enumerate(((0.6, -0.17), (-0.6, 0.33), (-1.0, 0.0), (1.0, 0.6))):
            px, py = x + r * ax, y + r * ay
            out += ink([(px - r * 0.12, py - r * 0.08), (px, py), (px - r * 0.12, py + r * 0.08)], r * 0.035, seed + 50 + k, "#2b3f8f", taper=False)
    if plug:
        px, py = x - r * 0.97, y + r * 0.75
        out += blob(ellipse_pts(px, py, r * 0.2, r * 0.32, 14, seed + 60, 0.2), "#9a6a4a", 5, seed + 61)
        out += gum_wad(px + r * 0.02, py - r * 0.05, r * 0.15, seed + 62)
        out += gum_wad(px - r * 0.04, py + r * 0.17, r * 0.1, seed + 63)
        for k in range(4):
            a = -0.6 + k * 0.4
            out += ink([(px + r * 0.28 * math.cos(a) + r * 0.05, py + r * 0.4 * math.sin(a)),
                        (px + r * 0.42 * math.cos(a) + r * 0.05, py + r * 0.55 * math.sin(a))], r * 0.04, seed + 64 + k, "#d42a3a", taper=False)
    if gum is not None:
        route = oes + [(x, y - r * 1.12), (x + r * 0.4, y - r * 1.05)] + small[1:] + large + [(x - r * 0.05, y + r * 1.95)]
        gx, gy = _along(route, gum) if not isinstance(gum, tuple) else gum
        out += gum_wad(gx, gy, r * 0.14, seed + 70)
    return out


def calendar(x, y, w, seed, crossed=3, header="#d42a3a", gum_day=None):
    """A wall calendar page: ring binding, red header band, 7 day boxes (4 + 3).
    The first `crossed` days get a red X; gum_day puts a little pink gum lump in that box."""
    h = w * 1.15
    out = blob(rect_pts(x - w / 2, y, w, h, 2), "#f8f2e2", 6, seed)
    out += blob(rect_pts(x - w / 2, y, w, h * 0.2, 1), header, 4, seed + 1)
    for k in range(5):
        rx = x - w * 0.36 + k * w * 0.18
        out += blob(ellipse_pts(rx, y + 4, w * 0.025, w * 0.045, 8, seed + 2 + k), "#c8ccd6", 3, seed + 10 + k)
    out += dash_rows(x - w * 0.4, y + h * 0.06, x + w * 0.4, y + h * 0.14, 1, seed + 20, w * 0.08, w * 0.05, 5, "#fff4d0", 0.9)
    bw = w * 0.2
    for i in range(7):
        col, row = (i % 4, i // 4)
        bx = x - w * 0.44 + col * (bw + w * 0.03) + (bw * 0.6 if row else 0)
        by = y + h * 0.26 + row * (bw * 1.25)
        out += blob(rect_pts(bx, by, bw, bw * 1.05, 1), "#ffffff", 3.5, seed + 30 + i)
        if i < crossed:
            out += ink([(bx + bw * 0.15, by + bw * 0.15), (bx + bw * 0.85, by + bw * 0.9)], bw * 0.12, seed + 40 + i, "#d42a3a", taper=False)
            out += ink([(bx + bw * 0.85, by + bw * 0.15), (bx + bw * 0.15, by + bw * 0.9)], bw * 0.12, seed + 50 + i, "#d42a3a", taper=False)
        if gum_day == i:
            out += gum_wad(bx + bw * 0.5, by + bw * 0.55, bw * 0.3, seed + 60)
    return out


def gum_pile(x, y, n, seed, plate="#e8eef4"):
    """A plate heaped with n chewed gum lumps; (x, y) = plate centre."""
    out = blob(ellipse_pts(x, y + 30, 230, 60, 18, seed), "#9aa4b4", 5, seed + 1)
    out += blob(ellipse_pts(x, y + 18, 220, 55, 18, seed + 2), plate, 5, seed + 3)
    rr = rng(seed + 4)
    for k in range(n):
        row = 0 if k < 4 else (1 if k < 7 else 2)
        idx = k - (0, 4, 7)[row]
        cnt = (4, 3, 2)[row]
        gx = x + (idx - (cnt - 1) / 2) * 90 + rr.uniform(-10, 10)
        gy = y - row * 62 + rr.uniform(-6, 6)
        out += gum_wad(gx, gy, 52, seed + 10 + k * 3)
    return out


# ---------------------------------------------------------------- props added for h008 (John Snow, Broad Street 1854)

def water_pump(x, y, seed, h=700, handle=True, body="#2f4f5a", lit="#6a9aa0", cap="#e8b83a", water=False, loose_handle=False):
    """Victorian cast-iron street pump. (x, y) = ground under its centre. Handle on the left, spout on the right.
    handle=False draws only the bare pivot bolt; loose_handle=True lays the removed handle on the ground."""
    top = y - h
    out = blob(rect_pts(x - 120, y - 70, 240, 76, 1), "#9a8a7a", 5, seed)                        # stone plinth
    out += ticks(x - 110, y - 64, x + 110, y - 4, 8, seed + 1, 14, 2.0, INK, opacity=0.4)
    col = [(x - 72, y - 66), (x + 72, y - 66), (x + 52, top + 150), (x - 52, top + 150)]
    out += blob(col, body, 6, seed + 2)
    out += poly([(x + 10, y - 66), (x + 72, y - 66), (x + 52, top + 150), (x + 8, top + 150)], lit, seed + 3, opacity=0.55)
    for k in (-1, 0, 1):
        out += ink([(x + k * 34, y - 90), (x + k * 26, top + 175)], 3, seed + 4 + k, INK, opacity=0.45)
    for yy in (y - 120, top + 190):
        out += blob(rect_pts(x - 82, yy - 14, 164, 28, 1), body, 4, seed + 8 + int(yy) % 7)
    out += blob(ellipse_pts(x, top + 140, 100, 60, 14, seed + 10), body, 5, seed + 11)        # dome cap
    out += blob(ellipse_pts(x, top + 104, 70, 36, 12, seed + 12), cap, 4, seed + 13)
    out += blob(ellipse_pts(x, top + 64, 26, 26, 10, seed + 14), cap, 4, seed + 15)            # finial
    out += glint(x + 30, top + 120, 16)
    # spout (right), bent down
    sy = y - h * 0.42
    out += blob([(x + 50, sy - 30), (x + 190, sy - 20), (x + 220, sy + 10), (x + 205, sy + 50), (x + 170, sy + 46),
                 (x + 170, sy + 18), (x + 50, sy + 20)], body, 5, seed + 16)
    if water:
        out += blob([(x + 172, sy + 50), (x + 204, sy + 50), (x + 214, y - 80), (x + 164, y - 80)], "#8fd0ec", 3, seed + 17, opacity=0.85)
        out += blob(ellipse_pts(x + 190, y - 70, 60, 16, 10, seed + 18), "#8fd0ec", 3, seed + 19, opacity=0.85)
    # pivot + handle (left)
    px, py = x - 60, top + 230
    if handle:
        hpts = [(px, py), (px - 90, py - 50), (px - 190, py - 60), (px - 270, py - 20)]
        out += ink(hpts, 30, seed + 20, INK, taper=False, wobble=0.3)
        out += ink(hpts, 20, seed + 21, body, taper=False, wobble=0.3)
        out += blob(ellipse_pts(px - 280, py - 16, 30, 30, 10, seed + 22), cap, 4, seed + 23)
    out += blob(ellipse_pts(px, py, 22, 22, 10, seed + 24), "#c8ccd6", 4, seed + 25)
    if loose_handle:
        hp = [(x - 340, y + 40), (x - 260, y + 10), (x - 160, y + 20), (x - 70, y + 50)]
        out += ink(hp, 30, seed + 26, INK, taper=False, wobble=0.3) + ink(hp, 20, seed + 27, body, taper=False, wobble=0.3)
        out += blob(ellipse_pts(x - 350, y + 44, 30, 30, 10, seed + 28), cap, 4, seed + 29)
    return out


MAP_PUMP = (0.08, 0.48)   # pump position on dot_map as a fraction of (w, h) from the top-left corner


def dot_map(x, y, w, seed, n=70, ring=False, paper="#f2e6c8", bar="#1d1a22", pump_col="#d42a3a"):
    """Snow-style death map: a paper street plan, black bars clustered on the Broad Street pump (red dot).
    (x, y) = top centre of the sheet. ring=True circles the cluster in red."""
    h = w * 1.1
    x0 = x - w / 2
    out = blob(rect_pts(x0 + 14, y + 14, w, h, 2), "#000000", 0, seed, line=False, opacity=0.2)
    out += blob(rect_pts(x0, y, w, h, 2), paper, 6, seed + 1)
    r = rng(seed + 2)
    streets = []
    for k in range(5):                                       # tilted "horizontal" streets
        yy = y + h * (0.14 + 0.18 * k) + r.uniform(-12, 12)
        streets.append(((x0 + 20, yy - 30), (x0 + w - 20, yy + 30)))
    for k in range(5):                                       # "vertical" streets
        xx = x0 + w * (0.12 + 0.19 * k) + r.uniform(-12, 12)
        streets.append(((xx + 30, y + 20), (xx - 30, y + h - 20)))
    for (a, b) in streets:
        out += ink([a, b], 5, seed + 10 + int(a[0] + a[1]) % 97, "#8a7a5a", taper=False, opacity=0.8)
    px, py = x0 + w * (0.5 + MAP_PUMP[0]), y + h * MAP_PUMP[1]
    for k in range(n):
        d = abs(r.gauss(0, w * 0.13)) + w * 0.02
        a = r.uniform(0, 2 * math.pi)
        bx, by = px + math.cos(a) * d, py + math.sin(a) * d * 0.9
        if x0 + 30 < bx < x0 + w - 40 and y + 30 < by < y + h - 30:
            out += blob(rect_pts(bx - w * 0.018, by - w * 0.007, w * 0.036, w * 0.014, 1), bar, 0, seed + 100 + k, line=False)
    out += blob(ellipse_pts(px, py, w * 0.03, w * 0.03, 10, seed + 3), pump_col, 3, seed + 4)
    if ring:
        pts = [(px + math.cos(a) * w * 0.24, py + math.sin(a) * w * 0.22) for a in [k * 0.4 for k in range(17)]]
        out += ink(pts, 9, seed + 5, pump_col, taper=True)
    return out


def map_pump_xy(x, y, w):
    """Where dot_map(x, y, w) draws the pump dot."""
    return (x - w / 2 + w * (0.5 + MAP_PUMP[0]), y + w * 1.1 * MAP_PUMP[1])


def beer_barrel(x, y, r, seed, wood="#a0602a", dark="#6a3a18", hoop="#3a3a44"):
    """Upright wooden barrel; (x, y) = ground under its centre, r = half width."""
    h = r * 2.5
    pts = [(x - r * 0.82, y), (x - r, y - h * 0.5), (x - r * 0.82, y - h), (x + r * 0.82, y - h), (x + r, y - h * 0.5), (x + r * 0.82, y)]
    out = blob(pts, wood, 5, seed)
    out += poly([(x + r * 0.2, y), (x + r * 0.82, y), (x + r, y - h * 0.5), (x + r * 0.82, y - h), (x + r * 0.3, y - h)], dark, seed + 1, opacity=0.45)
    for k in (-0.5, 0.0, 0.5):
        out += ink([(x + k * r * 0.9, y - 6), (x + k * r * 1.1, y - h * 0.5), (x + k * r * 0.9, y - h + 6)], 2.5, seed + 2 + int(k * 4), INK, opacity=0.4)
    for f in (0.14, 0.86):
        yy = y - h * f
        ww = r * (0.86 + 0.12 * math.sin(math.pi * f))
        out += ink([(x - ww, yy), (x, yy + 10), (x + ww, yy)], 14, seed + 10 + int(f * 10), hoop, taper=False)
    out += blob(ellipse_pts(x, y - h, r * 0.82, r * 0.18, 12, seed + 20), dark, 4, seed + 21)
    out += glint(x - r * 0.5, y - h * 0.7, r * 0.12)
    return out


def tankard(x, y, s, seed, body="#c8ccd6", beer="#e8a030", foam="#fff8e0"):
    """Pewter beer tankard with foam; (x, y) = base centre."""
    w, h = 70 * s, 130 * s
    out = ink([(x + w * 0.9, y - h * 0.8), (x + w * 1.5, y - h * 0.65), (x + w * 1.5, y - h * 0.3), (x + w * 0.9, y - h * 0.2)], 16 * s, seed, INK, taper=False)
    out += blob(rect_pts(x - w, y - h, 2 * w, h, 1), body, 5, seed + 1)
    out += blob(rect_pts(x - w * 0.86, y - h * 0.9, w * 1.72, h * 0.3, 1), beer, 0, seed + 2, line=False, opacity=0.5)
    out += blob([(x - w * 1.1, y - h), (x - w * 0.6, y - h - 34 * s), (x, y - h - 22 * s), (x + w * 0.6, y - h - 40 * s), (x + w * 1.1, y - h)], foam, 4, seed + 3)
    out += glint(x - w * 0.5, y - h * 0.6, 12 * s)
    return out


def miasma(x, y, r, seed, color="#9ac84a", swirl="#5a8a2a"):
    """A drifting cloud of 'bad air': translucent green lumpy cloud with swirl strokes."""
    out = blob(ellipse_pts(x, y, r * 1.3, r * 0.75, 16, seed, lump=0.25), color, 4, seed + 1, opacity=0.6, wobble=2.0)
    for k in range(3):
        a0 = k * 2.1
        pts = [(x + math.cos(a0 + j * 0.5) * r * (0.2 + j * 0.08), y + math.sin(a0 + j * 0.5) * r * (0.15 + j * 0.05)) for j in range(9)]
        out += ink(pts, 6, seed + 3 + k, swirl, opacity=0.8)
    return out


def deaths_chart(x, y, w, seed, marker=True, paper="#f2e6c8", bar="#1d1a22", mark="#d42a3a"):
    """Bar chart of new fatal cases per day, shaped like Snow's own table (28 Aug - 14 Sep 1854): a spike on 1 Sept,
    already falling well before the handle came off on 8 Sept (marker). No numbers are printed. (x, y) = top centre."""
    vals = [1, 1, 8, 56, 143, 116, 54, 46, 36, 20, 28, 12, 11, 5, 5, 1, 3, 0]   # Aug 28 .. Sep 14
    h = w * 0.8
    x0 = x - w / 2
    out = blob(rect_pts(x0 + 14, y + 14, w, h, 2), "#000000", 0, seed, line=False, opacity=0.2)
    out += blob(rect_pts(x0, y, w, h, 2), paper, 6, seed + 1)
    bx0, by0 = x0 + w * 0.1, y + h * 0.86
    out += ink([(bx0, y + h * 0.08), (bx0, by0), (x0 + w * 0.94, by0)], 6, seed + 2, INK, taper=False)
    step = w * 0.82 / len(vals)
    for i, v in enumerate(vals):
        bh = (h * 0.72) * v / 143
        if bh > 1:
            out += blob(rect_pts(bx0 + i * step + step * 0.15, by0 - bh, step * 0.7, bh, 1), bar, 2, seed + 10 + i)
    if marker:
        mx = bx0 + 11 * step + step * 0.5          # 8 September
        out += ink([(mx, by0 - h * 0.55), (mx, by0 - h * 0.12)], 8, seed + 40, mark)
        out += blob([(mx - 22, by0 - h * 0.16), (mx + 22, by0 - h * 0.16), (mx, by0 - h * 0.08)], mark, 3, seed + 41)
        out += blob(ellipse_pts(mx, by0 - h * 0.6, 26, 26, 10, seed + 42), mark, 4, seed + 43)
    return out


def well_diagram(x, y, w, seed, leak=True, paper="#f2e6c8"):
    """Cut-away of the Broad Street well: the pump at street level, a brick-lined shaft down to the water, and a house
    cesspool beside it leaking towards the well (brown drips + arrows). (x, y) = top centre of the sheet."""
    h = w * 1.15
    x0 = x - w / 2
    out = blob(rect_pts(x0 + 14, y + 14, w, h, 2), "#000000", 0, seed, line=False, opacity=0.2)
    out += blob(rect_pts(x0, y, w, h, 2), paper, 6, seed + 1)
    gy = y + h * 0.3                                                                 # street level
    out += blob(rect_pts(x0 + 20, gy, w - 40, h * 0.66, 1), "#b8885a", 3, seed + 2)   # soil
    out += dots(x0 + 30, gy + 20, x0 + w - 30, y + h - 30, 60, seed + 3, 4, "#7a5a3a", 0.7)
    out += ink([(x0 + 20, gy), (x0 + w - 20, gy)], 7, seed + 4, INK, taper=False)
    # house front (left) with its basement
    out += blob(rect_pts(x0 + 40, y + h * 0.06, w * 0.34, h * 0.24, 1), "#8a5a4a", 4, seed + 5)
    out += blob(rect_pts(x0 + 70, y + h * 0.12, w * 0.08, h * 0.08, 1), "#ffd88a", 3, seed + 6)
    out += blob(rect_pts(x0 + 70 + w * 0.14, y + h * 0.12, w * 0.08, h * 0.08, 1), "#ffd88a", 3, seed + 7)
    # cesspool
    cx_, cy_ = x0 + w * 0.26, gy + h * 0.2
    out += blob(rect_pts(cx_ - w * 0.12, cy_ - h * 0.08, w * 0.24, h * 0.2, 1), "#6a5a2a", 5, seed + 8)
    out += blob(rect_pts(cx_ - w * 0.1, cy_ + h * 0.02, w * 0.2, h * 0.08, 1), "#7a6a1e", 0, seed + 9, line=False)
    # well shaft (right)
    sx = x0 + w * 0.66
    for side in (-1, 1):
        bx = sx + side * w * 0.1
        out += blob(rect_pts(bx - w * 0.03, gy, w * 0.06, h * 0.6, 1), "#a8402a", 4, seed + 10 + side)
        out += dash_rows(bx - w * 0.03, gy + 10, bx + w * 0.03, gy + h * 0.6, 12, seed + 12 + side, 14, 10, 2.4, "#f2e6c8", 0.7)
    out += blob(rect_pts(sx - w * 0.07, gy + h * 0.42, w * 0.14, h * 0.18, 1), "#6ab8e0", 3, seed + 14)
    out += ink([(sx, gy - 4), (sx, gy + h * 0.5)], 6, seed + 15, "#3a3a44", taper=False)             # pump pipe
    out += water_pump(sx, gy, seed + 16, h=h * 0.2, handle=True)
    if leak:
        for k in range(4):
            t0 = k / 3.0
            px = cx_ + w * 0.12 + t0 * (sx - w * 0.13 - cx_ - w * 0.12)
            py = cy_ + h * 0.04 + t0 * h * 0.22
            out += blob([(px, py - 14), (px + 10, py + 4), (px, py + 12), (px - 10, py + 4)], "#5a4a1a", 2.5, seed + 20 + k)
        out += ink([(cx_ + w * 0.14, cy_ - h * 0.02), (sx - w * 0.16, cy_ + h * 0.2)], 7, seed + 30, "#d42a3a")
        ax, ay = sx - w * 0.16, cy_ + h * 0.2
        out += blob([(ax + 8, ay + 8), (ax - 34, ay - 4), (ax - 10, ay - 30)], "#d42a3a", 2, seed + 31)
    return out


# ---------------------------------------------------------------- props added for h009 (self-appendectomy, Antarctica 1961)

def polar_hut(x, y, w, seed, body="#c8402a", lit="#e86a4a", roof_snow="#f6faff", windows_lit=True):
    """A low prefab polar station hut seen from outside: red walls, snow piled on the roof, lit windows, a radio mast.
    (x, y) = bottom-left corner on the snow."""
    h = w * 0.42
    out = ink([(x + w * 0.82, y - h), (x + w * 0.86, y - h - w * 0.7)], 8, seed, INK, taper=False)
    for k in (-1, 1):
        out += ink([(x + w * 0.86, y - h - w * 0.7), (x + w * 0.86 + k * w * 0.18, y - h)], 2.4, seed + 1 + k, INK, taper=False, opacity=0.7)
    out += blob(rect_pts(x, y - h, w, h, 2), body, 6, seed + 3)
    out += poly([(x + w * 0.55, y - h), (x + w, y - h), (x + w, y)], lit, seed + 4, opacity=0.6)
    out += dash_rows(x + 10, y - h + 20, x + w - 10, y - 10, 6, seed + 5, 40, 30, 2.0, INK, 0.3)
    for k in range(3):
        wx = x + w * (0.12 + k * 0.3)
        out += blob(rect_pts(wx, y - h * 0.72, w * 0.14, h * 0.34, 1), "#ffd86a" if windows_lit else "#1b2250", 4, seed + 6 + k)
        if windows_lit:
            out += glint(wx + w * 0.04, y - h * 0.62, 10)
    out += blob([(x - 30, y - h + 10), (x + w * 0.2, y - h - 46), (x + w * 0.6, y - h - 30), (x + w + 30, y - h - 50), (x + w + 40, y - h + 14)],
                roof_snow, 5, seed + 10, wobble=1.6)
    out += blob([(x - 60, y + 10), (x - 20, y - h * 0.4), (x + w * 0.1, y - h * 0.2), (x + w * 0.15, y + 10)], roof_snow, 5, seed + 11, wobble=1.8)
    return out


def snow_drift(y, seed, color="#f2f7ff", shade="#b8cbe8"):
    """Lumpy snow bank along the bottom of the set (front layer)."""
    r = rng(seed)
    pts = [(-60, 2460)]
    for i in range(9):
        pts.append((-60 + i * 210, y - r.uniform(0, 90)))
    pts.append((1560, 2460))
    out = blob(pts, color, 6, seed, wobble=1.6)
    for i in range(5):
        x0 = 100 + i * 300
        out += poly([(x0, y + 20), (x0 + 160, y + 10), (x0 + 220, y + 120), (x0 + 40, y + 140)], shade, seed + 1 + i, opacity=0.5)
    return out


def radio_set(x, y, seed, body="#4a5a4a", face="#d8d0b0"):
    """A boxy valve radio transceiver with dials and a hand microphone on a cord. (x, y) = bottom-centre on a desk."""
    w, h = 420, 260
    out = blob(rect_pts(x - w / 2, y - h, w, h, 2), body, 6, seed)
    out += poly([(x + w * 0.1, y - h), (x + w / 2, y - h), (x + w / 2, y)], "#2e3a2e", seed + 1, opacity=0.5)
    out += blob(rect_pts(x - w * 0.42, y - h * 0.86, w * 0.5, h * 0.32, 1), face, 4, seed + 2)
    for k in range(7):
        out += ink([(x - w * 0.38 + k * 26, y - h * 0.82), (x - w * 0.38 + k * 26, y - h * 0.62)], 2.4, seed + 3 + k, INK, opacity=0.6)
    out += ink([(x - w * 0.2, y - h * 0.85), (x - w * 0.12, y - h * 0.58)], 4, seed + 12, "#d42a3a", taper=False)
    for k in range(3):
        cx_ = x - w * 0.3 + k * w * 0.22
        out += blob(ellipse_pts(cx_, y - h * 0.3, 30, 30, 12, seed + 20 + k), "#1d1a22", 4, seed + 23 + k)
        out += ink([(cx_, y - h * 0.3), (cx_ + 14, y - h * 0.3 - 20)], 3, seed + 26 + k, "#f4ead2", taper=False)
    out += blob(ellipse_pts(x + w * 0.32, y - h * 0.6, 22, 22, 10, seed + 30), "#ffd166", 3, seed + 31)
    out += glint(x + w * 0.3, y - h * 0.63, 10)
    out += ink([(x + w * 0.45, y - h * 0.3), (x + w * 0.62, y - h * 0.1), (x + w * 0.7, y - 40)], 4, seed + 32, INK, taper=False)
    out += blob(ellipse_pts(x + w * 0.72, y - 50, 30, 46, 10, seed + 33, 0, -0.3), "#2a2a2e", 4, seed + 34)
    return out


def polar_map(x, y, w, seed, paper="#f2e6c8", land="#e8f0fa", line="#d42a3a"):
    """Pinned map of Antarctica: a lumpy white continent on blue sea, a red dot for the new base, a black dot for the
    nearest station far along the coast, and a long dashed red line between them. (x, y) = top-centre."""
    h = w * 0.8
    out = blob(rect_pts(x - w / 2, y, w, h, 2), paper, 6, seed)
    out += poly(rect_pts(x - w * 0.44, y + h * 0.06, w * 0.88, h * 0.88, 1), "#8ab4d8", seed + 1)
    r = rng(seed)
    cx, cy = x, y + h * 0.5
    pts = []
    for k in range(16):
        a = 2 * math.pi * k / 16
        rad = w * 0.3 * r.uniform(0.82, 1.08) * (1.15 if 2.4 < a < 3.6 else 1.0)
        pts.append((cx + math.cos(a) * rad, cy + math.sin(a) * rad * 0.85))
    out += blob(pts, land, 5, seed + 2, wobble=1.4)
    nx, ny = cx - w * 0.02, cy - w * 0.25 * 0.85      # base on the Atlantic-side coast (top)
    mx, my = cx + w * 0.27, cy + w * 0.08            # nearest station far round the coast (right)
    path = [(nx, ny), (cx + w * 0.16, cy - w * 0.2), (cx + w * 0.26, cy - w * 0.08), (mx, my)]
    from kit import catmull
    sm = catmull(path, 8)
    for i in range(0, len(sm) - 1, 2):
        out += ink([sm[i], sm[i + 1]], 7, seed + 10 + i, line, taper=False)
    out += blob(ellipse_pts(nx, ny, 18, 18, 10, seed + 50), line, 4, seed + 51)
    out += blob(ellipse_pts(mx, my, 14, 14, 10, seed + 52), INK, 3, seed + 53)
    for px in (x - w * 0.46, x + w * 0.46):
        out += blob(ellipse_pts(px, y + 18, 12, 12, 8, seed + 60 + int(px)), "#d42a3a", 3, seed + 61)
    return out


def hand_mirror(x, y, r, seed, frame="#c8a050", glass="#cfe6f4", angle=0.0, reflect=""):
    """Round mirror on a short handle, glass with a hard diagonal sheen. reflect = optional SVG drawn inside."""
    c, s = math.cos(angle), math.sin(angle)
    hx, hy = x + s * r * 1.9, y + c * r * 1.9
    out = ink([(x + s * r, y + c * r), (hx, hy)], r * 0.22, seed, frame, taper=False)
    out += blob(ellipse_pts(x, y, r * 1.1, r * 1.1, 18, seed + 1), frame, 6, seed + 2)
    out += blob(ellipse_pts(x, y, r * 0.92, r * 0.92, 18, seed + 3), glass, 4, seed + 4)
    out += reflect
    out += poly([(x - r * 0.6, y - r * 0.5), (x - r * 0.2, y - r * 0.85), (x + r * 0.55, y + r * 0.55), (x + r * 0.15, y + r * 0.8)],
                "#ffffff", seed + 5, opacity=0.3)
    out += glint(x - r * 0.45, y - r * 0.45, r * 0.16)
    return out


def arrow(x0, y0, x1, y1, w, seed, color="#d42a3a"):
    """A fat hand-inked arrow from (x0, y0) to (x1, y1)."""
    a = math.atan2(y1 - y0, x1 - x0)
    hl = w * 3.2
    bx, by = x1 - math.cos(a) * hl, y1 - math.sin(a) * hl
    out = ink([(x0, y0), (bx, by)], w, seed, color, taper=False)
    px, py = -math.sin(a) * hl * 0.7, math.cos(a) * hl * 0.7
    out += blob([(x1, y1), (bx + px, by + py), (bx - px, by - py)], color, 4, seed + 1)
    return out


def appendix_diagram(x, y, r, seed, inflamed=True, paper=True, cut=False):
    """Textbook front view of the gut (gut_diagram, mirrored so the patient's right is on the viewer's left) with the
    appendix hanging from the start of the large intestine: swollen red with heat marks if inflamed. cut=True lifts the
    appendix away to the side, leaving a dashed outline where it was. No gore."""
    out = ""
    if paper:
        out += blob([(x - r * 1.55, y - r * 2.05), (x + r * 1.55, y - r * 2.1), (x + r * 1.6, y + r * 1.95), (x - r * 1.58, y + r * 1.9)], "#f4ead2", 6, seed)
        out += ticks(x - r * 1.45, y - r * 1.95, x + r * 1.45, y + r * 1.8, 26, seed + 1, 18, 2.0, INK, angle=0.4, opacity=0.14)
    out += f'<g transform="translate({2 * x:.1f},0) scale(-1,1)">' + gut_diagram(x, y, r, seed + 2, paper=False) + '</g>'
    ax, ay = x - r * 0.95, y + r * 1.02
    app = [(ax, ay), (ax + r * 0.04, ay + r * 0.22), (ax + r * 0.16, ay + r * 0.4), (ax + r * 0.32, ay + r * 0.46)]
    app_col = "#d42a3a" if inflamed else "#f2a090"
    w = r * (0.13 if inflamed else 0.08)
    if cut:
        for i in range(len(app) - 1):
            out += ink([app[i], app[i + 1]], 4, seed + 30 + i, INK, taper=False, opacity=0.5)
        lifted = [(px - r * 0.45, py + r * 0.3) for px, py in app]
        out += _tube(lifted, w, seed + 34, app_col, "#ff9a9a")
        lx, ly = lifted[2]
        out += speed_lines(lx + r * 0.35, ly - r * 0.25, lx + r * 0.08, ly - r * 0.04, 3, seed + 36, r * 0.1, "#1d1a22")
    else:
        out += _tube(app, w, seed + 34, app_col, "#ff9a9a")
        if inflamed:
            px, py = ax + r * 0.15, ay + r * 0.28
            for k in range(7):
                a = 0.4 + k * 0.5
                out += ink([(px + math.cos(a) * r * 0.3, py + math.sin(a) * r * 0.28), (px + math.cos(a) * r * 0.46, py + math.sin(a) * r * 0.42)],
                           r * 0.04, seed + 40 + k, "#ff7a2a", taper=False)
    return out


def drape_cot(x, y, w, seed, sheet="#eef4f2", frame="#5a6a74"):
    """Front of an iron cot with a white sheet hanging down: drawn over a seated actor so only the upper body shows.
    (x, y) = left end of the sheet top edge."""
    out = ink([(x + 30, y + 40), (x + 30, y + 420)], 12, seed, frame, taper=False)
    out += ink([(x + w - 30, y + 40), (x + w - 30, y + 420)], 12, seed + 1, frame, taper=False)
    out += blob([(x, y), (x + w * 0.5, y - 12), (x + w, y + 4), (x + w + 20, y + 300), (x + w * 0.5, y + 320), (x - 20, y + 296)], sheet, 6, seed + 2)
    for k in range(5):
        fx = x + w * (0.12 + k * 0.19)
        out += ink([(fx, y + 30), (fx + 10, y + 160), (fx - 6, y + 290)], 3, seed + 3 + k, INK, opacity=0.35)
    out += poly([(x + w * 0.55, y), (x + w, y + 4), (x + w + 20, y + 300), (x + w * 0.7, y + 310)], "#c4d0d4", seed + 9, opacity=0.6)
    return out


def kidney_dish(x, y, w, seed, metal="#c9d2d6"):
    """Steel kidney-shaped dish on a surface."""
    pts = [(x - w / 2, y), (x - w * 0.3, y - w * 0.22), (x, y - w * 0.12), (x + w * 0.3, y - w * 0.24), (x + w / 2, y - w * 0.02),
           (x + w * 0.3, y + w * 0.14), (x, y + w * 0.08), (x - w * 0.3, y + w * 0.14)]
    out = blob(pts, metal, 5, seed)
    out += poly([(x + w * 0.05, y - w * 0.1), (x + w * 0.45, y - w * 0.04), (x + w * 0.3, y + w * 0.12)], "#8a969c", seed + 1, opacity=0.5)
    out += glint(x - w * 0.25, y - w * 0.08, w * 0.05)
    return out


# ---------------------------------------------------------------- h010 (Tycho Brahe / holding your pee)

def goblet(x, y, s, seed, metal="#e8b83a", wine="#8a1a3a"):
    """Gilded Renaissance goblet; (x, y) = base centre."""
    out = blob([(x - 46 * s, y), (x + 46 * s, y), (x + 30 * s, y - 16 * s), (x - 30 * s, y - 16 * s)], metal, 4, seed)
    out += blob(rect_pts(x - 9 * s, y - 80 * s, 18 * s, 66 * s, 1), metal, 4, seed + 1)
    out += blob(ellipse_pts(x, y - 52 * s, 18 * s, 12 * s, 8, seed + 2), metal, 3, seed + 3)
    cup = [(x - 58 * s, y - 170 * s), (x + 58 * s, y - 170 * s), (x + 44 * s, y - 108 * s), (x, y - 80 * s), (x - 44 * s, y - 108 * s)]
    out += blob(cup, metal, 5, seed + 4)
    out += blob(ellipse_pts(x, y - 168 * s, 52 * s, 10 * s, 10, seed + 5), wine, 3, seed + 6)
    out += poly([(x + 10 * s, y - 166 * s), (x + 56 * s, y - 168 * s), (x + 42 * s, y - 108 * s), (x + 4 * s, y - 86 * s)], "#a87a1e", seed + 7, opacity=0.5)
    out += glint(x - 30 * s, y - 140 * s, 12 * s)
    return out


def roast(x, y, s, seed, meat="#b8602a", platter="#d8dce4"):
    """Roast bird on a pewter platter, with grapes; (x, y) = platter centre."""
    out = blob(ellipse_pts(x, y, 190 * s, 46 * s, 16, seed), platter, 5, seed + 1)
    out += blob(ellipse_pts(x, y - 50 * s, 120 * s, 76 * s, 14, seed + 2, 0.1), meat, 5, seed + 3)
    out += poly([(x + 10 * s, y - 120 * s), (x + 118 * s, y - 60 * s), (x + 80 * s, y - 2 * s), (x + 10 * s, y + 6 * s)], "#7a3a18", seed + 4, opacity=0.5)
    for side in (-1, 1):
        out += blob([(x + side * 90 * s, y - 70 * s), (x + side * 160 * s, y - 110 * s), (x + side * 176 * s, y - 92 * s), (x + side * 110 * s, y - 40 * s)],
                    meat, 4, seed + 5 + side)
        out += blob(ellipse_pts(x + side * 176 * s, y - 104 * s, 16 * s, 16 * s, 8, seed + 8 + side), "#f6efdc", 3, seed + 9 + side)
    out += glint(x - 50 * s, y - 90 * s, 16 * s)
    for k in range(7):
        gx, gy = x - 150 * s + (k % 4) * 22 * s, y - 12 * s - (k // 4) * 20 * s
        out += blob(ellipse_pts(gx, gy, 13 * s, 13 * s, 8, seed + 20 + k), "#6a2a7a", 2.5, seed + 30 + k)
    return out


def banquet_table(x, y, w, p, seed, cloth="#f4ecd8", runner="#b8283a", drop=220):
    """Long candle-lit banquet table with a white cloth, a red runner, food and goblets; (x, y) = top-left of the cloth.
    drop = how far the cloth hangs down (long enough to hide the legs of actors standing behind it)."""
    d = drop
    out = blob([(x, y), (x + w, y - 8), (x + w + 30, y + d), (x - 30, y + d + 8)], cloth, 6, seed)
    out += poly([(x + w * 0.55, y - 6), (x + w, y - 8), (x + w + 30, y + d), (x + w * 0.6, y + d + 4)], "#d8ccb0", seed + 1, opacity=0.6)
    for k in range(7):
        xx = x + 20 + k * (w - 40) / 6
        out += ink([(xx, y + 60), (xx - 6, y + d)], 3, seed + 2 + k, INK, opacity=0.35)
    out += blob([(x + w * 0.3, y - 4), (x + w * 0.45, y - 6), (x + w * 0.47, y + d + 6), (x + w * 0.28, y + d + 6)], runner, 4, seed + 10)
    out += roast(x + w * 0.5, y - 10, 0.75, seed + 20)
    out += goblet(x + w * 0.14, y - 6, 0.8, seed + 40)
    out += goblet(x + w * 0.86, y - 8, 0.8, seed + 50)
    out += candle(x + w * 0.28, y - 4, seed + 60) + candle(x + w * 0.72, y - 6, seed + 61)
    return out


def chamber_pot(x, y, s, seed, body="#eef2f4", rim="#2b5aa8"):
    """Glazed chamber pot with a blue rim; (x, y) = base centre."""
    out = ink([(x + 92 * s, y - 120 * s), (x + 150 * s, y - 110 * s), (x + 150 * s, y - 60 * s), (x + 88 * s, y - 50 * s)], 16 * s, seed, INK, taper=False)
    out += blob([(x - 110 * s, y - 130 * s), (x + 110 * s, y - 130 * s), (x + 96 * s, y - 20 * s), (x + 60 * s, y), (x - 60 * s, y), (x - 96 * s, y - 20 * s)],
                body, 5, seed + 1)
    out += blob(ellipse_pts(x, y - 132 * s, 120 * s, 20 * s, 14, seed + 2), rim, 4, seed + 3)
    out += dash_rows(x - 80 * s, y - 100 * s, x + 80 * s, y - 40 * s, 1, seed + 4, 14 * s, 10 * s, 4 * s, rim, 0.8)
    out += poly([(x + 20 * s, y - 128 * s), (x + 110 * s, y - 130 * s), (x + 96 * s, y - 20 * s), (x + 50 * s, y)], "#b8c4cc", seed + 5, opacity=0.5)
    out += glint(x - 60 * s, y - 90 * s, 14 * s)
    return out


def celestial_globe(x, y, r, seed, sphere="#2b3f8f", ring="#e8b83a"):
    """Brass armillary-style star globe on a stand; (x, y) = sphere centre."""
    out = blob(rect_pts(x - 14, y + r, 28, r * 0.7, 1), "#8a5a2a", 4, seed)
    out += blob(ellipse_pts(x, y + r * 1.72, r * 0.6, r * 0.14, 12, seed + 1), "#6a3a1e", 4, seed + 2)
    out += blob(ellipse_pts(x, y, r, r, 18, seed + 3), sphere, 5, seed + 4)
    out += poly([(x + r * 0.1, y - r), (x + r, y - r * 0.1), (x + r * 0.6, y + r * 0.8), (x, y + r)], "#1a2a66", seed + 5, opacity=0.6)
    rr = rng(seed + 6)
    for k in range(9):
        a, d = rr.uniform(0, 6.28), rr.uniform(0.1, 0.8) * r
        out += glint(x + math.cos(a) * d, y + math.sin(a) * d * 0.9, 7 + rr.random() * 6, "#fff6c8")
    out += ink([(x - r * 1.15, y + r * 0.3), (x, y + r * 0.55), (x + r * 1.15, y - r * 0.3)], 9, seed + 7, ring, taper=False)
    out += ink([(x - r * 0.25, y - r * 1.12), (x + r * 0.2, y), (x + r * 0.25, y + r * 1.12)], 9, seed + 8, ring, taper=False)
    out += glint(x - r * 0.45, y - r * 0.45, r * 0.12)
    return out


def bladder_diagram(x, y, r, seed, fill=0.5, sensors=False, swollen=False, blocked=False, kidneys=False, paper=True,
                    urine="#f2d24a", wall="#f2a0a8"):
    """Textbook bladder: a balloon-like sac with the two ureters coming in from the top and the urethra out the bottom.
    fill 0..1 = urine level; swollen = over-stretched (bigger, thinner wall, strain ticks); sensors = little blue stretch
    sensors in the wall with signal arrows up to the top edge; blocked = a red X at the outlet; kidneys = two kidneys
    drawn at the top ends of the ureters."""
    out = ""
    if paper:
        out += blob([(x - r * 1.7, y - r * 1.75), (x + r * 1.7, y - r * 1.8), (x + r * 1.74, y + r * 1.6), (x - r * 1.7, y + r * 1.65)], "#f4ead2", 5, seed)
        out += ticks(x - r * 1.6, y - r * 1.6, x + r * 1.6, y + r * 1.5, 22, seed + 1, 18, 2.0, INK, angle=0.4, opacity=0.16)
    k = 1.25 if swollen else 1.0
    if kidneys:
        for side in (-1, 1):
            kx, ky = x + side * r * 1.05, y - r * 1.35
            out += blob(ellipse_pts(kx, ky, r * 0.28, r * 0.4, 14, seed + 2 + side, 0.05), "#b8505a", 4, seed + 3 + side)
            out += glint(kx - r * 0.08, ky - r * 0.15, r * 0.06)
    for side in (-1, 1):
        out += ink([(x + side * r * 1.0, y - r * 1.1), (x + side * r * 0.85, y - r * 0.6), (x + side * r * 0.55 * k, y - r * 0.25)], r * 0.09, seed + 6 + side,
                   "#e98a8a", taper=False)
    sac = [(x - r * 0.75 * k, y - r * 0.35 * k), (x - r * 0.4 * k, y - r * 0.8 * k), (x, y - r * 0.88 * k), (x + r * 0.4 * k, y - r * 0.8 * k),
           (x + r * 0.75 * k, y - r * 0.35 * k), (x + r * 0.7 * k, y + r * 0.3 * k), (x + r * 0.3, y + r * 0.72), (x - r * 0.3, y + r * 0.72),
           (x - r * 0.7 * k, y + r * 0.3 * k)]
    out += blob(sac, wall, 8 if not swollen else 5, seed + 10)
    inner = [(px + (x - px) * 0.12, py + (y - py) * 0.12) for px, py in sac]
    out += blob(inner, "#fff0e8", 0, seed + 11, line=False)
    if fill > 0:
        top = y + r * 0.64 - fill * r * 1.38 * k
        lvl = [(px, max(py, top)) for px, py in inner]
        out += blob(lvl, urine, 0, seed + 12, line=False, opacity=0.95)
        out += ink([(x - r * 0.68 * k, top), (x, top + 4), (x + r * 0.68 * k, top)], 3, seed + 13, "#c8a020", taper=False, opacity=0.7)
    if swollen:
        for a in range(8):
            ang = a / 8 * 6.28
            px, py = x + math.cos(ang) * r * 0.86 * k, y + math.sin(ang) * r * 0.62 * k
            out += ink([(px, py), (px + math.cos(ang) * r * 0.16, py + math.sin(ang) * r * 0.16)], 5, seed + 20 + a, "#d42a3a", taper=False)
    # urethra out the bottom
    out += ink([(x, y + r * 0.72), (x, y + r * 1.3)], r * 0.1, seed + 30, "#e98a8a", taper=False)
    if blocked:
        bx, by = x, y + r * 0.95
        out += ink([(bx - r * 0.22, by - r * 0.18), (bx + r * 0.22, by + r * 0.18)], r * 0.08, seed + 31, "#d42a3a", taper=False)
        out += ink([(bx + r * 0.22, by - r * 0.18), (bx - r * 0.22, by + r * 0.18)], r * 0.08, seed + 32, "#d42a3a", taper=False)
    if sensors:
        for i, (sx, sy) in enumerate(((-0.62, -0.1), (0.62, -0.1), (-0.35, -0.6), (0.35, -0.6))):
            px, py = x + sx * r * k, y + sy * r * k
            out += blob(ellipse_pts(px, py, r * 0.08, r * 0.08, 8, seed + 40 + i), "#3a8ad8", 3, seed + 44 + i)
        out += ink([(x + r * 0.9, y - r * 0.4), (x + r * 1.25, y - r * 1.0), (x + r * 1.3, y - r * 1.45)], r * 0.06, seed + 50, "#3a8ad8", taper=False)
        out += ink([(x + r * 1.18, y - r * 1.3), (x + r * 1.3, y - r * 1.48), (x + r * 1.42, y - r * 1.3)], r * 0.06, seed + 51, "#3a8ad8", taper=False)
    out += glint(x - r * 0.35, y - r * 0.5 * k, r * 0.08)
    return out


def hair_vial(x, y, seed, h=280, liquid="#c8e8f0", strand="#d8b08a"):
    """Test tube in a little stand holding a strand of beard hair; (x, y) = tube base."""
    out = blob(rect_pts(x - 70, y - 40, 140, 50, 1), "#6a4a3a", 4, seed)
    out += blob([(x - 30, y - h), (x + 30, y - h), (x + 30, y - 30), (x, y - 6), (x - 30, y - 30)], "#e8f4f8", 4, seed + 1, opacity=0.9)
    out += blob([(x - 26, y - h * 0.45), (x + 26, y - h * 0.45), (x + 26, y - 32), (x, y - 12), (x - 26, y - 32)], liquid, 0, seed + 2, line=False)
    out += ink([(x - 6, y - h * 0.8), (x + 8, y - h * 0.6), (x - 4, y - h * 0.4), (x + 6, y - h * 0.2)], 4, seed + 3, strand)
    out += glint(x - 14, y - h * 0.7, 10)
    return out


def coffin_lid(x, y, w, seed, wood="#7a5238", lit="#a87a58"):
    """An old, plain coffin box seen at a slant, lid slid half aside (closed inside; nothing shown); (x, y) = top-left."""
    h = w * 0.34
    out = blob([(x, y + h * 0.3), (x + w, y), (x + w * 1.04, y + h), (x + w * 0.04, y + h * 1.3)], wood, 5, seed)
    out += poly([(x + w * 0.5, y + h * 0.15), (x + w, y), (x + w * 1.04, y + h), (x + w * 0.54, y + h * 1.15)], "#5a3a28", seed + 1, opacity=0.6)
    out += blob([(x + w * 0.25, y - h * 0.35), (x + w * 1.05, y - h * 0.6), (x + w * 1.1, y - h * 0.3), (x + w * 0.3, y - h * 0.05)], lit, 5, seed + 2)
    out += ticks(x + w * 0.1, y, x + w * 0.95, y + h, 18, seed + 3, 22, 2.0, INK, angle=-0.2, opacity=0.4)
    out += ink([(x + w * 0.6, y - h * 0.42), (x + w * 0.6, y - h * 0.18)], 6, seed + 4, "#e8b83a", taper=False)
    out += ink([(x + w * 0.52, y - h * 0.31), (x + w * 0.68, y - h * 0.32)], 6, seed + 5, "#e8b83a", taper=False)
    return out


def wc_door(x, y, w, h, seed, body="#3a6aa8", sign="#fff4d0", busy=True):
    """A modern restroom door with a little figure sign and an occupied/red indicator; (x, y) = top-left."""
    out = blob(rect_pts(x - 16, y - 16, w + 32, h + 16, 2), "#1f3a5a", 5, seed)
    out += blob(rect_pts(x, y, w, h, 2), body, 5, seed + 1)
    out += poly([(x + w * 0.6, y), (x + w, y), (x + w, y + h), (x + w * 0.75, y + h)], "#2a4a80", seed + 2, opacity=0.5)
    sx, sy = x + w / 2, y + h * 0.22
    out += blob(ellipse_pts(sx, sy, w * 0.2, w * 0.2, 12, seed + 3), sign, 4, seed + 4)
    out += blob(ellipse_pts(sx, sy - w * 0.08, w * 0.04, w * 0.04, 8, seed + 5), INK, 0, seed + 6)
    out += blob([(sx - w * 0.06, sy - w * 0.02), (sx + w * 0.06, sy - w * 0.02), (sx + w * 0.07, sy + w * 0.12), (sx - w * 0.07, sy + w * 0.12)], INK, 0, seed + 7)
    out += blob(rect_pts(x + w * 0.72, y + h * 0.5, w * 0.16, w * 0.08, 1), "#d42a3a" if busy else "#2a9a4a", 3, seed + 8)
    out += blob(ellipse_pts(x + w * 0.2, y + h * 0.52, 12, 12, 8, seed + 9), "#c8ccd6", 3, seed + 10)
    out += glint(x + w * 0.2 - 3, y + h * 0.52 - 3, 7)
    return out


# ---------------------------------------------------------------- h011 props (Ether Day, Boston 1846)

def ether_inhaler(x, y, s, seed, angle=0.0, liquid="#f0c060", glass="#cfeaf0"):
    """Morton's glass ether inhaler: a round flask with a soaked sponge and amber ether, a brass neck and a wooden
    mouthpiece pointing right (rotate with angle). (x, y) = centre of the globe."""
    out = f'<g transform="rotate({math.degrees(angle):.1f} {x:.1f} {y:.1f})">'
    r = 90 * s
    out += blob(ellipse_pts(x, y, r, r * 0.95, 18, seed, 0.03), glass, 5, seed, opacity=0.92)
    out += poly([(x - r * 0.9, y + r * 0.2), (x + r * 0.9, y + r * 0.2), (x + r * 0.6, y + r * 0.75), (x, y + r * 0.92),
                 (x - r * 0.6, y + r * 0.75)], liquid, seed + 1, opacity=0.9)
    out += blob(ellipse_pts(x - r * 0.1, y + r * 0.3, r * 0.45, r * 0.25, 10, seed + 2, 0.2), "#f4e6b0", 3, seed + 3)
    out += dots(x - r * 0.5, y + r * 0.15, x + r * 0.3, y + r * 0.45, 10, seed + 4, 3 * s, "#c89a3a", 0.8)
    # stopper on top
    out += blob(rect_pts(x - 18 * s, y - r - 34 * s, 36 * s, 40 * s, 1), "#a8703a", 4, seed + 5)
    # brass neck + valve + wooden mouthpiece
    out += blob([(x + r * 0.8, y - 22 * s), (x + r + 110 * s, y - 18 * s), (x + r + 110 * s, y + 18 * s), (x + r * 0.8, y + 22 * s)],
                "#e8b83a", 4, seed + 6)
    out += blob(ellipse_pts(x + r + 60 * s, y, 22 * s, 30 * s, 10, seed + 7), "#c8902a", 4, seed + 8)
    out += blob([(x + r + 105 * s, y - 26 * s), (x + r + 190 * s, y - 34 * s), (x + r + 196 * s, y + 34 * s), (x + r + 105 * s, y + 26 * s)],
                "#8a4a2a", 4, seed + 9)
    out += glint(x - r * 0.45, y - r * 0.45, 22 * s)
    out += glint(x + r + 40 * s, y - 10 * s, 8 * s)
    return out + "</g>"


def fumes(x, y, h, seed, color="#e8f4c8", n=4):
    """Wavy rising vapour wisps (ether fumes)."""
    out = ""
    for i in range(n):
        x0 = x + (i - (n - 1) / 2) * 34
        pts = [(x0 + 22 * math.sin(k * 1.3 + i), y - k * h / 6) for k in range(7)]
        out += ink(pts, 9, seed + i, color, opacity=0.7)
    return out


def tiers(p, seed, y0=760, rows=4, crowd=True, w=SET_W, palette=None):
    """Steep curved benches of a teaching amphitheatre rising behind the floor, packed with onlookers (simple heads,
    some in top hats) leaning on the rails. Draw into a set's back layer."""
    r = rng(seed)
    out = ""
    skins = ("#f2b89a", "#d89a74", "#a8705a", "#f4c8a8", "#c88a6a")
    coats = palette or ("#1d1a22", "#2a3450", "#4a2a3a", "#2f4a3a", "#3a2a22")
    rh = 150
    for k in range(rows):
        yt = y0 - (rows - k) * rh
        sag = 60 - k * 8
        # bench wall (front of the row) and rail
        if crowd:
            for j in range(11):
                hx = 60 + j * (w - 120) / 10 + r.uniform(-30, 30) + (40 if k % 2 else 0)
                if hx > w - 40:
                    continue
                hy = yt + sag * (1 - ((hx - w / 2) / (w / 2)) ** 2) + 40
                out += blob([(hx - 52, hy + 20), (hx + 52, hy + 20), (hx + 60, hy + 140), (hx - 60, hy + 140)], coats[(j + k) % len(coats)], 3, seed + 10 + k * 20 + j)
                out += blob(ellipse_pts(hx, hy - 10, 34, 40, 10, seed + 300 + k * 20 + j, 0.08), skins[(j * 3 + k) % len(skins)], 3, seed + 600 + k * 20 + j)
                hat = r.random()
                if hat < 0.3:
                    out += blob(rect_pts(hx - 30, hy - 100, 60, 64, 1), "#1d1a22", 3, seed + 900 + k * 20 + j)
                    out += blob(rect_pts(hx - 46, hy - 44, 92, 14, 1), "#1d1a22", 3, seed + 1200 + k * 20 + j)
                elif hat < 0.75:
                    out += blob([(hx - 36, hy - 10), (hx - 30, hy - 48), (hx + 30, hy - 50), (hx + 36, hy - 12), (hx, hy - 30)],
                                ("#3a2418", "#c8a050", "#1d1a22", "#8a3a1e")[j % 4], 3, seed + 1500 + k * 20 + j)
                out += dots(hx - 14, hy - 12, hx + 14, hy - 6, 2, seed + 1800 + k * 20 + j, 3.5, INK, 1.0)
        rail = [(x_, yt + rh * 0.62 + sag * (1 - ((x_ - w / 2) / (w / 2)) ** 2)) for x_ in range(-20, int(w) + 60, 80)]
        front = rail + [(w + 40, yt + rh + 80), (-20, yt + rh + 80)]
        out += blob(front, p["wood"], 5, seed + 2000 + k, wobble=0.6)
        out += ink(rail, 9, seed + 2100 + k, p["trim"], taper=False)
        out += dash_rows(0, yt + rh * 0.75, w, yt + rh, 2, seed + 2200 + k, 30, 40, 2.0, INK, 0.25)
    return out


def dome_skylight(cx, y, w, seed, glass="#cfe8f0", frame="#3a2a3a"):
    """Half-round skylight dome seen from inside: glass panes split by ribs, light pouring down."""
    h = w * 0.42
    pts = [(cx + w / 2 * math.cos(a), y - h * math.sin(a)) for a in [k * math.pi / 16 for k in range(17)]]
    out = blob(pts, glass, 6, seed)
    out += poly([(cx, y - h), (cx + w / 2, y), (cx + w * 0.15, y)], "#ffffff", seed + 1, opacity=0.35)
    for k in range(1, 8):
        a = k * math.pi / 8
        out += ink([(cx, y), (cx + w / 2 * math.cos(a), y - h * math.sin(a))], 8, seed + 2 + k, frame, taper=False)
    for f in (0.45, 0.75):
        arc = [(cx + w / 2 * f * math.cos(a), y - h * f * math.sin(a)) for a in [k * math.pi / 16 for k in range(17)]]
        out += ink(arc, 7, seed + 20 + int(f * 10), frame, taper=False)
    out += ink([(cx - w / 2 - 20, y), (cx + w / 2 + 20, y)], 14, seed + 30, frame, taper=False)
    out += glint(cx - w * 0.2, y - h * 0.6, 20)
    return out


def gas_bag(x, y, s, seed, body="#b8885a", dark="#8a5a3a"):
    """A rubber gas bag with a wooden tap and tube, the kind used for laughing-gas demonstrations. (x, y) = bag centre."""
    r = 110 * s
    out = blob(ellipse_pts(x, y, r, r * 0.8, 16, seed, 0.1), body, 5, seed)
    out += poly([(x + r * 0.1, y - r * 0.8), (x + r, y - r * 0.1), (x + r * 0.6, y + r * 0.7), (x + r * 0.2, y + r * 0.2)], dark, seed + 1, opacity=0.5)
    out += blob(rect_pts(x - r - 70 * s, y - 16 * s, 80 * s, 32 * s, 1), "#7a4a2a", 4, seed + 2)
    out += blob(rect_pts(x - r - 50 * s, y - 40 * s, 22 * s, 24 * s, 1), "#e8b83a", 3, seed + 3)
    out += glint(x - r * 0.4, y - r * 0.4, 18 * s)
    return out


def orange_fruit(x, y, r, seed):
    """A round orange with a leaf and pores."""
    out = blob(ellipse_pts(x, y, r, r * 0.95, 14, seed, 0.05), "#f08a1e", 4, seed)
    out += poly([(x + r * 0.1, y - r), (x + r, y - r * 0.1), (x + r * 0.5, y + r * 0.8), (x + r * 0.2, y + r * 0.2)], "#c8601a", seed + 1, opacity=0.55)
    out += dots(x - r * 0.6, y - r * 0.5, x + r * 0.5, y + r * 0.6, 14, seed + 2, 2.2, "#a84a12", 0.6)
    out += blob([(x, y - r * 0.9), (x + r * 0.5, y - r * 1.3), (x + r * 0.7, y - r * 1.05), (x + r * 0.2, y - r * 0.85)], "#3a8a3a", 3, seed + 3)
    out += glint(x - r * 0.4, y - r * 0.4, r * 0.18)
    return out


def patent_doc(x, y, w, seed, paper="#f4ead2", seal="#c8283a", ribbon="#2b3f8f"):
    """A big official patent document: heading bars, text lines, a ribbon and a wax seal. (x, y) = top-left."""
    h = w * 1.3
    out = blob([(x, y), (x + w, y - 8), (x + w + 10, y + h), (x - 6, y + h + 6)], paper, 6, seed)
    out += blob(rect_pts(x + w * 0.15, y + w * 0.08, w * 0.7, w * 0.09, 1), INK, 3, seed + 1)
    out += blob(rect_pts(x + w * 0.25, y + w * 0.22, w * 0.5, w * 0.05, 1), "#8a3a1e", 2, seed + 2)
    out += dash_rows(x + w * 0.1, y + w * 0.36, x + w * 0.9, y + h * 0.78, 9, seed + 3, 18, 10, 3.0, INK, 0.55)
    out += ink([(x + w * 0.55, y + h * 0.82), (x + w * 0.6, y + h + 120), ], 22, seed + 4, ribbon, taper=False)
    out += ink([(x + w * 0.75, y + h * 0.82), (x + w * 0.72, y + h + 130)], 22, seed + 5, ribbon, taper=False)
    out += blob(ellipse_pts(x + w * 0.66, y + h * 0.84, w * 0.13, w * 0.13, 14, seed + 6, 0.12), seal, 5, seed + 7)
    out += blob(ellipse_pts(x + w * 0.66, y + h * 0.84, w * 0.07, w * 0.07, 10, seed + 8), "#e85a5a", 2, seed + 9)
    out += glint(x + w * 0.62, y + h * 0.81, 10)
    return out


def newspaper(x, y, w, seed, angle=-0.06, paper="#ece4cc"):
    """A folded broadsheet: masthead, a big headline bar, columns of text and one engraving box. (x, y) = top-left."""
    h = w * 1.25
    out = f'<g transform="rotate({math.degrees(angle):.1f} {x + w / 2:.1f} {y + h / 2:.1f})">'
    out += blob([(x, y), (x + w, y + 6), (x + w - 6, y + h), (x + 4, y + h - 4)], paper, 6, seed)
    out += blob(rect_pts(x + w * 0.08, y + w * 0.05, w * 0.84, w * 0.1, 1), INK, 3, seed + 1)
    out += ink([(x + w * 0.06, y + w * 0.19), (x + w * 0.94, y + w * 0.19)], 4, seed + 2, INK, taper=False)
    out += blob(rect_pts(x + w * 0.1, y + w * 0.24, w * 0.8, w * 0.08, 1), "#8a1e1e", 3, seed + 3)
    out += blob(rect_pts(x + w * 0.1, y + w * 0.4, w * 0.42, w * 0.36, 1), "#c8bea0", 4, seed + 4)
    out += ink([(x + w * 0.16, y + w * 0.7), (x + w * 0.3, y + w * 0.5), (x + w * 0.46, y + w * 0.7)], 4, seed + 5, INK, opacity=0.7)
    out += blob(ellipse_pts(x + w * 0.3, y + w * 0.5, w * 0.05, w * 0.06, 8, seed + 6), "#f2b89a", 3, seed + 7)
    for col in range(3):
        cx0 = x + w * (0.1 + col * 0.28) if col else x + w * 0.1
        top = y + w * (0.82 if col == 0 else 0.4)
        if col == 0:
            out += dash_rows(cx0, top, cx0 + w * 0.42, y + h * 0.95, 4, seed + 10, 12, 6, 2.6, INK, 0.5)
        else:
            out += dash_rows(x + w * (0.58 + (col - 1) * 0.18), top, x + w * (0.72 + (col - 1) * 0.18), y + h * 0.95, 14, seed + 10 + col, 12, 6, 2.6, INK, 0.5)
    return out + "</g>"


def lap_sheet(x, y, w, seed, sheet="#efe6d2", shade="#c8bca0"):
    """A sheet thrown over a seated patient's lap, falling to the floor: covers the legs of an actor standing in front
    of a chair so he reads as seated. (x, y) = left end of the top edge."""
    out = blob([(x, y + 20), (x + w * 0.5, y), (x + w, y + 18), (x + w + 40, y + 520), (x + w * 0.5, y + 540), (x - 40, y + 520)], sheet, 6, seed)
    for k in range(6):
        fx = x + w * (0.08 + k * 0.17)
        out += ink([(fx, y + 50), (fx + 14, y + 260), (fx - 10, y + 510)], 3, seed + 1 + k, INK, opacity=0.3)
    out += poly([(x + w * 0.6, y + 10), (x + w, y + 18), (x + w + 40, y + 520), (x + w * 0.72, y + 530)], shade, seed + 9, opacity=0.6)
    return out


# --------------------------------------------------------------- h012 St. Martin props
def musket(x, y, seed, angle=0.0, s=1.0, wood="#8a4a22", metal="#4a4f58", fire=False):
    """A flintlock musket: long barrel, wooden stock, lock plate. (x, y) = butt end; points along `angle` (radians)."""
    out = f'<g transform="translate({x:.1f},{y:.1f}) rotate({math.degrees(angle):.1f}) scale({s:.3f})">'
    out += blob([(0, -34), (190, -22), (330, -14), (330, 14), (190, 18), (40, 40), (-6, 34)], wood, 5, seed)
    out += poly([(40, 8), (190, 6), (330, 6), (330, 14), (190, 18), (40, 40)], "#5a2e14", seed + 1, opacity=0.6)
    out += blob(rect_pts(300, -16, 620, 22, 2), metal, 5, seed + 2)
    out += ink([(310, -12), (910, -12)], 3, seed + 3, "#c8ccd6", taper=False, opacity=0.8)
    for bx in (420, 600, 780):
        out += blob(rect_pts(bx, -20, 18, 30, 1), "#c8a050", 3, seed + 4 + bx)
    out += blob([(220, -40), (280, -44), (290, -14), (220, -12)], metal, 4, seed + 8)
    out += blob([(250, -70), (268, -76), (276, -42), (258, -40)], INK, 2, seed + 9)
    out += ink([(200, 20), (230, 48), (270, 22)], 5, seed + 10, metal, taper=False)
    if fire:
        out += spark_burst(940, -5, 110, seed + 11, color="#ffd166")
        out += blob(ellipse_pts(1000, -10, 70, 40, 12, seed + 12, 0.25), "#e8e4dc", 4, seed + 13, opacity=0.9)
    out += "</g>"
    return out


def smoke_puff(x, y, r, seed, color="#e8e4dc", n=5):
    """A cartoon cloud of gun smoke: overlapping lumpy rounds."""
    rr = rng(seed)
    out = ""
    for k in range(n):
        px, py = x + rr.uniform(-r, r), y + rr.uniform(-r * 0.5, r * 0.5)
        rad = r * rr.uniform(0.45, 0.75)
        out += blob(ellipse_pts(px, py, rad, rad * 0.85, 12, seed + k, 0.15), color, 4, seed + 10 + k, opacity=0.92)
    out += ticks(x - r, y - r * 0.4, x + r, y + r * 0.4, 8, seed + 30, 16, 2.0, INK, opacity=0.3)
    return out


def fur_bales(x, y, n, seed, colors=("#7a4a2a", "#5a3420", "#a0703a", "#3a2a22")):
    """Stacked pelts tied in bales for the fur trade; (x, y) = bottom-left of the stack."""
    out = ""
    rr = rng(seed)
    for k in range(n):
        row, col = divmod(k, 3)
        bx, by = x + col * 170 + row * 60, y - row * 110
        c_ = colors[k % len(colors)]
        out += blob([(bx, by), (bx + 160, by - 6), (bx + 170, by - 110), (bx + 8, by - 104)], c_, 5, seed + k)
        out += ticks(bx + 10, by - 100, bx + 160, by - 6, 14, seed + 20 + k, 14, 2.2, INK, angle=1.2 + rr.random() * 0.4, opacity=0.5)
        out += ink([(bx + 50, by + 2), (bx + 56, by - 108)], 6, seed + 40 + k, "#e8d8a8", taper=False)
        out += ink([(bx + 118, by - 2), (bx + 122, by - 110)], 6, seed + 50 + k, "#e8d8a8", taper=False)
    return out


def belly_window(x, y, r, seed, skin="#e8b090", skin_dark="#b87a60", open_=True):
    """St. Martin's healed gastric fistula, drawn clinically: a round patch of bare skin where the shirt is pulled
    aside, a pink ring and a small dark opening (no blood). open_=False shows it covered by a folded linen compress.
    (x, y) = centre of the opening."""
    out = blob(ellipse_pts(x, y, r * 1.9, r * 1.7, 14, seed, 0.06), skin, 5, seed + 1)
    out += poly([(x + r * 0.5, y - r * 1.7), (x + r * 1.9, y - r * 0.5), (x + r * 1.6, y + r * 1.3), (x + r * 0.7, y + r * 1.6)],
                skin_dark, seed + 2, opacity=0.45)
    out += blob(ellipse_pts(x, y, r * 0.95, r * 0.85, 12, seed + 4, 0.1), "#e87a8a", 4, seed + 5)
    if open_:
        out += blob(ellipse_pts(x + r * 0.05, y + r * 0.05, r * 0.52, r * 0.46, 10, seed + 6, 0.1), "#4a0e1e", 2, seed + 7)
    else:
        out += blob(rect_pts(x - r * 1.2, y - r * 1.0, r * 2.4, r * 2.0, 2), "#f4f0e6", 4, seed + 7)
        out += dash_rows(x - r * 0.9, y - r * 0.7, x + r * 0.9, y + r * 0.7, 3, seed + 8, 8, 6, 1.8, INK, 0.35)
    out += ticks(x - r * 1.4, y - r * 1.3, x + r * 1.4, y + r * 1.3, 8, seed + 9, 8, 1.8, INK_RED, opacity=0.45)
    out += glint(x - r * 0.4, y - r * 0.4, r * 0.2)
    return out


def food_string(x0, y0, x1, y1, seed, food="beef", sag=40, s=1.0):
    """A silk thread from (x0, y0) (the doctor's fingers) to a morsel of food hanging at (x1, y1)."""
    mx, my = (x0 + x1) / 2, max(y0, y1) + sag
    out = ink([(x0, y0), (mx, my), (x1, y1)], 2.6 * s, seed, "#f4f0e6", taper=False, wobble=0.3)
    out += ink([(x0, y0 + 2), (mx, my + 2), (x1, y1 + 2)], 1.2 * s, seed + 1, INK, taper=False, wobble=0.3, opacity=0.5)
    out += food_morsel(x1, y1 + 30 * s, 34 * s, seed + 2, food)
    return out


def food_morsel(x, y, r, seed, food="beef", dissolve=0.0):
    """A chunk of beef / bread / cabbage leaf; dissolve 0..1 shrinks it and frays the edges."""
    k = 1 - 0.65 * dissolve
    if food == "bread":
        col, dark = "#e8b86a", "#b8803a"
    elif food == "cabbage":
        col, dark = "#9ad06a", "#5a9a3a"
    else:
        col, dark = "#c84a4a", "#8a2a2a"
    out = blob(ellipse_pts(x, y, r * k * 1.2, r * k, 10, seed, 0.25 + 0.3 * dissolve), col, 4, seed + 1)
    out += poly([(x, y - r * k), (x + r * k * 1.2, y), (x + r * k * 0.6, y + r * k), (x, y + r * k * 0.3)], dark, seed + 2, opacity=0.55)
    if food == "beef":
        out += ink([(x - r * k * 0.8, y - r * k * 0.2), (x, y + r * k * 0.1), (x + r * k * 0.7, y - r * k * 0.3)], 3, seed + 3, "#f4e0d0")
    elif food == "cabbage":
        out += ink([(x - r * k, y), (x + r * k, y)], 3, seed + 3, "#e8f8c8")
    else:
        out += dots(x - r * k * 0.8, y - r * k * 0.6, x + r * k * 0.8, y + r * k * 0.6, 6, seed + 3, 2.5, dark, 0.8)
    if dissolve > 0:
        out += dots(x - r * 1.6, y - r * 0.4, x + r * 1.6, y + r * 1.4, int(6 + 14 * dissolve), seed + 4, 3, col, 0.7)
    return out


def gastric_vial(x, y, h, seed, dissolve=0.0, liquid="#e8d870", glass="#cfeaf0", warm=True):
    """A corked glass vial of gastric juice with a piece of beef dissolving in it; (x, y) = bottom centre.
    warm=True adds little heat wavy lines (Beaumont kept the vials at body temperature)."""
    w = h * 0.34
    out = blob([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y - 20), (x, y), (x - w / 2, y - 20)], glass, 5, seed, opacity=0.9)
    out += blob([(x - w / 2 + 6, y - h * 0.62), (x + w / 2 - 6, y - h * 0.62), (x + w / 2 - 6, y - 22), (x, y - 6), (x - w / 2 + 6, y - 22)],
                liquid, 0, seed + 1, opacity=0.85)
    out += ink([(x - w / 2 + 6, y - h * 0.62), (x + w / 2 - 6, y - h * 0.62)], 3, seed + 2, INK, opacity=0.5)
    out += food_morsel(x, y - h * 0.3, w * 0.3, seed + 3, "beef", dissolve)
    out += blob(rect_pts(x - w * 0.42, y - h - 50, w * 0.84, 60, 1), "#a0703a", 4, seed + 4)
    out += glint(x - w * 0.25, y - h * 0.8, w * 0.12)
    if warm:
        for k in (-1, 1):
            xx = x + k * w * 0.9
            out += ink([(xx, y - h * 0.2), (xx + 12, y - h * 0.4), (xx - 8, y - h * 0.6), (xx + 6, y - h * 0.8)], 4, seed + 10 + k, "#e8743a", opacity=0.8)
    return out


def vial_rack(x, y, seed, n=4, dissolve=(0.0, 0.3, 0.6, 0.9), wood="#7a4426"):
    """A wooden rack of gastric-juice vials, the meat in each a little more dissolved; (x, y) = bottom-left."""
    out = ""
    for k in range(n):
        out += gastric_vial(x + 60 + k * 120, y - 40, 230, seed + k * 20, dissolve=dissolve[k % len(dissolve)], warm=False)
    out += blob(rect_pts(x, y - 120, n * 120 + 20, 26, 1), wood, 4, seed + 100)
    out += blob(rect_pts(x - 10, y - 40, n * 120 + 40, 44, 1), wood, 5, seed + 101)
    out += poly([(x - 10, y - 4), (x + n * 120 + 30, y - 4), (x + n * 120 + 30, y + 4), (x - 10, y + 4)], "#3a1e0e", seed + 102, opacity=0.6)
    return out


def shovel(x, y, seed, angle=0.15, s=1.0, wood="#8a5a30", metal="#7a828c"):
    """A spade stuck in the ground; (x, y) = blade tip."""
    out = f'<g transform="translate({x:.1f},{y:.1f}) rotate({math.degrees(angle):.1f}) scale({s:.3f})">'
    out += blob([(-60, -150), (60, -150), (58, -30), (0, 10), (-58, -30)], metal, 5, seed)
    out += poly([(10, -150), (60, -150), (58, -30), (10, 0)], "#4a525a", seed + 1, opacity=0.5)
    out += blob(rect_pts(-14, -620, 28, 480, 2), wood, 4, seed + 2)
    out += blob([(-60, -640), (60, -640), (50, -600), (-50, -600)], wood, 4, seed + 3)
    out += "</g>"
    return out


def grave_pit(x, y, w, seed, earth="#4a3020", dark="#24160e", mound="#5a3a24"):
    """A deep open grave seen from the front: a dark slot with earthen walls and a mound of dug soil beside it.
    (x, y) = centre of the top edge."""
    out = blob([(x - w / 2, y), (x + w / 2, y - 6), (x + w / 2 - 20, y + 120), (x - w / 2 + 20, y + 124)], dark, 5, seed)
    out += poly([(x - w / 2, y), (x - w / 2 + 70, y + 10), (x - w / 2 + 80, y + 122), (x - w / 2 + 20, y + 124)], earth, seed + 1)
    out += ticks(x - w / 2, y + 10, x + w / 2, y + 118, 14, seed + 2, 12, 2.0, "#8a6a4a", opacity=0.6)
    out += blob([(x + w / 2 + 10, y + 10), (x + w / 2 + 80, y - 120), (x + w / 2 + 220, y - 160), (x + w / 2 + 360, y - 60),
                 (x + w / 2 + 400, y + 20)], mound, 5, seed + 3)
    out += dots(x + w / 2 + 60, y - 130, x + w / 2 + 380, y + 10, 26, seed + 4, 4, "#2a1a10", 0.5)
    return out


def grave_cross(x, y, h, seed, wood="#e8e0cc", shade="#a8a090"):
    """A plain wooden churchyard cross; (x, y) = foot."""
    out = blob(rect_pts(x - 18, y - h, 36, h, 2), wood, 5, seed)
    out += blob(rect_pts(x - h * 0.3, y - h * 0.78, h * 0.6, 32, 2), wood, 5, seed + 1)
    out += poly([(x + 4, y - h), (x + 18, y - h), (x + 18, y), (x + 4, y)], shade, seed + 2, opacity=0.6)
    return out



# ---------------------------------------------------------------- props added for h013 (Donald Unger, knuckle cracking)

def big_hand(x, y, s, seed, skin="#f2c0a0", dark="#c48a72", light="#ffdcc4", side="left", curl=0.0, cuff="#f4f4ee",
             swollen=False):
    """A big cartoon hand seen from the back, fingers up, wrist at (x, y). side='left'|'right' puts the thumb on the
    correct side as seen by the viewer. curl 0..1 bends the fingers down so the knuckles bulge (cracking).
    swollen=True draws a red, puffy middle knuckle (for 'see a doctor' shots)."""
    m = 1 if side == "left" else -1        # back of a left hand: thumb on the viewer's right
    out = ""
    pw, ph = 300 * s, 300 * s
    top = y - ph - 60 * s
    # cuff / sleeve
    out += blob([(x - 130 * s, y - 40 * s), (x + 130 * s, y - 40 * s), (x + 150 * s, y + 260 * s), (x - 150 * s, y + 260 * s)], cuff, 6, seed)
    out += dash_rows(x - 120 * s, y + 10 * s, x + 120 * s, y + 220 * s, 3, seed + 1, 16, 20, 2.2, INK, 0.25)
    # palm (back of hand)
    palm = [(x - pw / 2, top + 30 * s), (x + pw / 2, top + 20 * s), (x + pw / 2 + 10 * s, y - 120 * s), (x + 110 * s, y),
            (x - 110 * s, y), (x - pw / 2 - 10 * s, y - 120 * s)]
    out += blob(palm, skin, 6, seed + 2)
    out += poly([(x + m * 20 * s, top + 30 * s), (x + m * pw / 2, top + 24 * s), (x + m * (pw / 2 + 10 * s), y - 120 * s), (x + m * 100 * s, y)],
                dark, seed + 3, opacity=0.55)
    # tendons
    for i in range(4):
        fx = x - pw * 0.375 + i * pw * 0.25
        out += ink([(fx, top + 50 * s), (x + (fx - x) * 0.4, y - 40 * s)], 2.4, seed + 10 + i, INK_RED, opacity=0.35)
    # fingers
    lens = (0.82, 1.0, 0.95, 0.7) if m == 1 else (0.7, 0.95, 1.0, 0.82)
    for i in range(4):
        fx = x - pw * 0.375 + i * pw * 0.25
        L = 250 * s * lens[i] * (1 - 0.55 * curl)
        fw = 34 * s
        k_y = top + 20 * s                       # knuckle line
        col = skin if (i - 1.5) * m < 0.6 else light
        out += blob([(fx - fw, k_y + 20 * s), (fx - fw * 0.9, k_y - L), (fx, k_y - L - fw * 0.8), (fx + fw * 0.9, k_y - L), (fx + fw, k_y + 20 * s)],
                    col, 5, seed + 20 + i)
        # nail (only when straight; curled fingers show the knuckle tops instead)
        if curl < 0.5:
            out += blob(ellipse_pts(fx, k_y - L + 4 * s, fw * 0.55, fw * 0.75, 10, seed + 30 + i), "#f8e0d0", 3, seed + 34 + i)
        # finger joint creases
        for j in (0.35, 0.7):
            yy = k_y - L * j
            out += ink([(fx - fw * 0.6, yy), (fx, yy - 5 * s), (fx + fw * 0.6, yy)], 2.4, seed + 40 + i * 3 + int(j * 10), INK_RED, opacity=0.7)
        # the big knuckle bump
        kr = fw * (1.0 + 0.4 * curl)
        kcol = "#e86a5a" if (swollen and i == 2) else light
        out += blob(ellipse_pts(fx, k_y + 6 * s, kr * (1.35 if (swollen and i == 2) else 1.0), kr * 0.7, 10, seed + 50 + i), kcol, 3.5, seed + 54 + i)
        out += ink([(fx - kr * 0.5, k_y + 2 * s), (fx, k_y - 6 * s), (fx + kr * 0.5, k_y + 2 * s)], 2.4, seed + 60 + i, INK_RED, opacity=0.7)
    # thumb
    tx = x + m * pw * 0.5
    out += blob([(tx - m * 10 * s, y - 170 * s), (tx + m * 50 * s, y - 230 * s), (tx + m * 120 * s, y - 330 * s * (1 - 0.3 * curl)),
                 (tx + m * 150 * s, y - 300 * s * (1 - 0.3 * curl)), (tx + m * 80 * s, y - 140 * s), (tx, y - 80 * s)], skin, 5, seed + 70)
    out += blob(ellipse_pts(tx + m * 128 * s, y - 300 * s * (1 - 0.3 * curl), 18 * s, 22 * s, 8, seed + 71), "#f8e0d0", 3, seed + 72)
    out += glint(x - m * 80 * s, top + 70 * s, 14 * s)
    return out


def crack_burst(x, y, r, seed, fill="#fff04a", text="#d42a3a", word="CRACK"):
    """Jagged comic burst with a hand-inked sound word (CRACK or POP)."""
    pts = []
    rr = rng(seed)
    n = 18
    for k in range(n):
        a = 2 * math.pi * k / n
        rad = r * (1.0 if k % 2 == 0 else 0.66) * rr.uniform(0.9, 1.08)
        pts.append((x + math.cos(a) * rad * 1.35, y + math.sin(a) * rad * 0.8))
    out = blob(pts, fill, 6, seed, wobble=0.4)
    h = r * (0.42 if len(word) > 3 else 0.6)
    out += sfx(word, x, y, h, seed + 10, text, h * 0.2, angle=-0.1)
    return out


def _bone(x0, y0, x1, y1, w, seed, color="#eef6ff"):
    """A finger bone: a shaft with knobbly ends."""
    out = ink([(x0, y0), (x1, y1)], w * 0.7, seed, color, taper=False, wobble=0.3)
    out += blob(ellipse_pts(x0, y0, w * 0.55, w * 0.45, 8, seed + 1), color, 0, seed + 2)
    out += blob(ellipse_pts(x1, y1, w * 0.55, w * 0.45, 8, seed + 3), color, 0, seed + 4)
    return out


def hands_xray(x, y, w, seed, film="#16201e", bone="#e4f4ff", glow="#bff0d8", ok=True):
    """An X-ray film with two hand skeletons side by side (left hand on the left, labelled L and R). Joint gaps are
    clean and even in both. ok=True adds a green tick under each hand. (x, y) = top-left."""
    h = w * 0.78
    out = blob(rect_pts(x - 20, y - 20, w + 40, h + 40, 2), glow, 0, seed, opacity=0.35)
    out += blob(rect_pts(x, y, w, h, 2), film, 6, seed + 1)
    for hi, (cx, m) in enumerate(((x + w * 0.27, 1), (x + w * 0.73, -1))):
        by = y + h * 0.88
        s = w / 1000
        # wrist / carpals
        for k in range(6):
            out += blob(ellipse_pts(cx - 50 * s + (k % 3) * 50 * s, by - 30 * s - (k // 3) * 40 * s, 22 * s, 18 * s, 8, seed + 10 + hi * 50 + k),
                        bone, 0, seed + 11 + hi * 50 + k, opacity=0.9)
        lens = (0.82, 1.0, 0.95, 0.72) if m == 1 else (0.72, 0.95, 1.0, 0.82)
        for i in range(4):
            fx0 = cx - 75 * s + i * 50 * s
            fx1 = cx - 115 * s + i * 76 * s
            ky = by - 230 * s
            out += _bone(fx0, by - 90 * s, fx1, ky, 30 * s, seed + 20 + hi * 50 + i, bone)
            L = 130 * s * lens[i]
            gap = 12 * s
            out += _bone(fx1 - (i - 1.5) * 4 * s, ky - gap - 14 * s, fx1 - (i - 1.5) * 10 * s, ky - gap - L, 24 * s, seed + 30 + hi * 50 + i, bone)
            out += _bone(fx1 - (i - 1.5) * 12 * s, ky - 2 * gap - L - 12 * s, fx1 - (i - 1.5) * 16 * s, ky - 2 * gap - L * 1.6, 20 * s,
                         seed + 40 + hi * 50 + i, bone)
        # thumb
        tx = cx + m * 110 * s
        out += _bone(cx + m * 60 * s, by - 70 * s, tx + m * 40 * s, by - 160 * s, 28 * s, seed + 48 + hi * 50, bone)
        out += _bone(tx + m * 50 * s, by - 180 * s, tx + m * 90 * s, by - 250 * s, 22 * s, seed + 49 + hi * 50, bone)
        out += sfx("L" if hi == 0 else "R", cx, y + h * 0.1, 50 * s * 2, seed + 90 + hi, "#fff04a", 12 * s * 2)
        if ok:
            out += ink([(cx - 50 * s, y + h * 0.97 - 40 * s), (cx - 10 * s, y + h * 0.97), (cx + 70 * s, y + h * 0.97 - 100 * s)],
                       18 * s * 1.6, seed + 95 + hi, "#5ad06a", taper=False)
    return out


def joint_diagram(x, y, r, seed, cavity=0.0, paper=True, fluid="#9ad8f0", bone="#f4ead2", cartilage="#c8e8ff"):
    """A finger joint in cross-section: bone ends from above and below, a capsule full of joint fluid.
    cavity 0..1 pulls the bones apart and grows a dark gas cavity in the fluid (the knuckle 'pop')."""
    out = ""
    if paper:
        out += blob(rect_pts(x - r * 1.15, y - r * 1.5, r * 2.3, r * 3.0, 2), "#f2e6c8", 6, seed)
    gap = r * (0.1 + 0.28 * cavity)
    # capsule
    out += blob(ellipse_pts(x, y, r * 0.95, r * (0.55 + 0.2 * cavity), 18, seed + 1), "#e8a0a8", 5, seed + 2)
    out += blob(ellipse_pts(x, y, r * 0.8, r * (0.42 + 0.2 * cavity), 18, seed + 3), fluid, 3, seed + 4)
    # bones
    bw = r * 0.62
    up = [(x - bw * 0.55, y - r * 1.4), (x + bw * 0.55, y - r * 1.4), (x + bw * 0.6, y - gap - r * 0.25), (x + bw * 0.4, y - gap),
          (x - bw * 0.4, y - gap), (x - bw * 0.6, y - gap - r * 0.25)]
    dn = [(x - bw * 0.62, y + r * 1.4), (x + bw * 0.62, y + r * 1.4), (x + bw * 0.66, y + gap + r * 0.3), (x + bw * 0.3, y + gap),
          (x - bw * 0.3, y + gap), (x - bw * 0.66, y + gap + r * 0.3)]
    out += blob(up, bone, 5, seed + 5) + blob(dn, bone, 5, seed + 6)
    out += ink([(x - bw * 0.42, y - gap - 6), (x, y - gap - 2), (x + bw * 0.42, y - gap - 6)], r * 0.07, seed + 7, cartilage, taper=False)
    out += ink([(x - bw * 0.32, y + gap + 6), (x, y + gap + 2), (x + bw * 0.32, y + gap + 6)], r * 0.07, seed + 8, cartilage, taper=False)
    out += dots(x - bw * 0.4, y - r * 1.3, x + bw * 0.4, y - r * 0.5, 7, seed + 9, 3, INK, 0.4)
    out += dots(x - bw * 0.4, y + r * 0.5, x + bw * 0.4, y + r * 1.3, 7, seed + 10, 3, INK, 0.4)
    if cavity > 0.25:
        cr = r * 0.26 * min(1.0, (cavity - 0.25) / 0.6)
        out += blob(ellipse_pts(x, y, cr * 1.5, cr * 0.75, 12, seed + 11), "#1d2a4a", 4, seed + 12)
        out += glint(x - cr * 0.6, y - cr * 0.3, cr * 0.4)
        # pull arrows
        out += ink([(x + r * 0.9, y - r * 0.9), (x + r * 0.9, y - r * 1.35)], r * 0.06, seed + 13, "#d42a3a", taper=False)
        out += blob([(x + r * 0.8, y - r * 1.3), (x + r * 1.0, y - r * 1.3), (x + r * 0.9, y - r * 1.45)], "#d42a3a", 2, seed + 14)
        out += ink([(x + r * 0.9, y + r * 0.9), (x + r * 0.9, y + r * 1.35)], r * 0.06, seed + 15, "#d42a3a", taper=False)
        out += blob([(x + r * 0.8, y + r * 1.3), (x + r * 1.0, y + r * 1.3), (x + r * 0.9, y + r * 1.45)], "#d42a3a", 2, seed + 16)
    return out


def mri_scanner(x, y, w, seed, body="#eef2f6", shade="#b8c4d0", accent="#3a8ab0", bed="#f4f4ee"):
    """A big MRI ring with a sliding bed in front, floor centre at (x, y)."""
    h = w * 0.95
    cy = y - h * 0.55
    out = blob([(x - w / 2, y), (x - w / 2, cy - h * 0.25), (x - w * 0.35, y - h), (x + w * 0.35, y - h), (x + w / 2, cy - h * 0.25),
                (x + w / 2, y)], body, 6, seed)
    out += poly([(x + w * 0.1, y - h), (x + w * 0.35, y - h), (x + w / 2, cy - h * 0.25), (x + w / 2, y), (x + w * 0.2, y)], shade, seed + 1, opacity=0.7)
    out += blob(ellipse_pts(x, cy, w * 0.3, w * 0.3, 20, seed + 2), "#2a3a4a", 5, seed + 3)
    out += blob(ellipse_pts(x, cy, w * 0.22, w * 0.22, 18, seed + 4), "#5a7a9a", 3, seed + 5)
    out += ink([(x - w * 0.42, y - h * 0.82), (x + w * 0.42, y - h * 0.82)], w * 0.03, seed + 6, accent, taper=False)
    out += blob([(x - w * 0.55, cy + w * 0.12), (x + w * 0.1, cy + w * 0.1), (x + w * 0.1, cy + w * 0.2), (x - w * 0.55, cy + w * 0.22)], bed, 5, seed + 7)
    out += blob(rect_pts(x - w * 0.45, cy + w * 0.21, w * 0.12, y - cy - w * 0.21, 1), shade, 4, seed + 8)
    out += glint(x - w * 0.3, y - h * 0.9, w * 0.03)
    return out


def bar_chart(x, y, w, seed, values=(18.1, 21.5), colors=("#d42a3a", "#2b6fd0"), paper="#f4ead2", icons=True):
    """A paper card with two bars of similar height (e.g. arthritis in knuckle-crackers vs non-crackers) and a
    small hand icon (curled = cracker, open = not) under each bar. (x, y) = top-left."""
    h = w * 1.05
    out = blob([(x, y), (x + w, y - 6), (x + w + 8, y + h), (x - 4, y + h + 4)], paper, 6, seed)
    base = y + h * 0.72
    out += ink([(x + w * 0.1, base), (x + w * 0.9, base)], 5, seed + 1, INK, taper=False)
    out += ink([(x + w * 0.1, base), (x + w * 0.1, y + h * 0.1)], 5, seed + 2, INK, taper=False)
    vmax = max(values) * 1.6
    for i, v in enumerate(values):
        bx = x + w * (0.22 + i * 0.36)
        bh = (base - y - h * 0.12) * v / vmax
        out += blob(rect_pts(bx, base - bh, w * 0.24, bh, 1), colors[i], 4, seed + 3 + i)
        if icons:
            hx, hy = bx + w * 0.12, base + h * 0.13
            out += blob(ellipse_pts(hx, hy, w * 0.07, w * 0.06, 10, seed + 10 + i), "#f2c0a0", 3, seed + 12 + i)
            for k in range(4):
                fl = w * (0.03 if i == 0 else 0.07)
                out += ink([(hx - w * 0.045 + k * w * 0.03, hy - w * 0.04), (hx - w * 0.045 + k * w * 0.03, hy - w * 0.04 - fl)],
                           w * 0.022, seed + 14 + i * 5 + k, "#f2c0a0", taper=False)
    # approx-equal sign between the bars
    for k in (-1, 1):
        out += ink([(x + w * 0.47, y + h * 0.3 + k * w * 0.025), (x + w * 0.55, y + h * 0.3 + k * w * 0.025 - 4)], w * 0.02, seed + 30 + k, INK, taper=False)
    return out


def grip_gauge(x, y, r, seed, level=0.35, body="#2a3a4a", face="#f6f0dc"):
    """A hand-grip strength meter: a dial on a D-shaped squeeze handle. level 0..1 = needle position."""
    out = blob([(x - r * 0.7, y + r * 0.6), (x + r * 0.7, y + r * 0.6), (x + r * 0.62, y + r * 1.9), (x - r * 0.62, y + r * 1.9)], body, 5, seed)
    out += blob([(x - r * 0.45, y + r * 0.9), (x + r * 0.45, y + r * 0.9), (x + r * 0.4, y + r * 1.6), (x - r * 0.4, y + r * 1.6)], "#f4ead2", 4, seed + 1)
    out += blob(ellipse_pts(x, y, r, r, 18, seed + 2), "#c8ccd6", 6, seed + 3)
    out += blob(ellipse_pts(x, y, r * 0.84, r * 0.84, 18, seed + 4), face, 3, seed + 5)
    for k in range(9):
        a = math.pi * (1.1 - 1.2 * k / 8)
        out += ink([(x + math.cos(a) * r * 0.62, y - math.sin(a) * r * 0.62), (x + math.cos(a) * r * 0.76, y - math.sin(a) * r * 0.76)], 3, seed + 10 + k)
    out += ink([(x + math.cos(-0.1) * r * 0.5, y - math.sin(-0.1) * r * 0.5), (x + math.cos(0.3) * r * 0.7, y - math.sin(0.3) * r * 0.7)],
               r * 0.1, seed + 20, "#d42a3a", taper=False, opacity=0.7)
    a = math.pi * (1.1 - 1.2 * level)
    out += ink([(x, y), (x + math.cos(a) * r * 0.7, y - math.sin(a) * r * 0.7)], r * 0.06, seed + 21, "#d42a3a")
    out += blob(ellipse_pts(x, y, r * 0.08, r * 0.08, 8, seed + 22), INK, 0, seed + 23)
    out += glint(x - r * 0.45, y - r * 0.45, r * 0.16)
    return out


def spotlight(x, y_top, w_top, w_bot, y_bot, seed, color="#fff4c0", opacity=0.28):
    """A soft stage-light cone from (x, y_top) down to the floor."""
    return poly([(x - w_top / 2, y_top), (x + w_top / 2, y_top), (x + w_bot / 2, y_bot), (x - w_bot / 2, y_bot)], color, seed, opacity=opacity)


def curtains(p, seed, color="#a8182a", dark="#6a0a16", gold="#e8b83a"):
    """Heavy stage curtains swagged at both sides with a scalloped pelmet across the top."""
    out = ""
    for side in (-1, 1):
        x0 = 0 if side < 0 else SET_W
        xi = 330 if side < 0 else SET_W - 330
        out += blob([(x0, 0), (xi, 0), (xi - side * 60, 900), (xi + side * 30, 1500), (x0, 1560)], color, 6, seed + side)
        for k in range(4):
            fx = x0 + (xi - x0) * (0.2 + k * 0.22)
            out += ink([(fx, 60), (fx - side * 20, 800), (fx + side * 10, 1450)], 6, seed + 10 + k + side * 5, dark, opacity=0.7)
        out += ink([(xi - side * 70, 880), (xi + side * 40, 940)], 22, seed + 30 + side, gold, taper=False)
    pel = [(0, 0), (SET_W, 0), (SET_W, 220)] + [(SET_W - k * 125, 220 + (70 if k % 2 else 10)) for k in range(1, 13)] + [(0, 220)]
    out += blob(pel, dark, 6, seed + 40)
    out += ink([(0, 200), (SET_W, 200)], 12, seed + 41, gold, taper=False)
    return out


# ---------------------------------------------------------------- props added for h014 (Lister, carbolic acid, 1865)

def bow_saw(x, y, seed, angle=0.0, s=1.0, wood="#6a3a1e", metal="#c8ccd6"):
    """A Victorian amputation saw: wooden pistol grip at (x, y), straight toothed blade along `angle`."""
    c, sn = math.cos(angle) * s, math.sin(angle) * s

    def T(px, py):
        return (x + px * c - py * sn, y + px * sn + py * c)
    out = blob([T(-20, -50), T(70, -40), T(90, 60), T(40, 110), T(-10, 100), T(10, 30)], wood, 5, seed)
    out += blob(ellipse_pts(*T(40, 30), 18 * s, 22 * s, 10, seed + 1), "#2a1810", 0, seed + 2, line=False)
    out += blob([T(80, -46), T(420, -34), T(420, 10), T(80, 14)], metal, 5, seed + 3)
    teeth = [T(80 + k * 17, 14 + (12 if k % 2 else 0)) for k in range(21)]
    out += ink(teeth, 3, seed + 4, INK, taper=False)
    out += ink([T(90, -36), T(410, -26)], 3, seed + 5, "#ffffff", opacity=0.6)
    out += glint(*T(300, -16), 14 * s)
    return out


def carbolic_bottle(x, y, seed, s=1.0, glass="#8a4a1e", liquid="#e8b040", tip=0.0, drops=False):
    """A squat brown chemist's bottle with a ribbed shoulder and a skull-free plain label; tip tilts it (radians)."""
    def R(px, py):
        c, sn = math.cos(tip), math.sin(tip)
        return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    out = blob([R(-70, 0), R(70, 0), R(74, -150), R(40, -190), R(-40, -190), R(-74, -150)], glass, 5, seed)
    out += blob([R(-60, -10), R(60, -10), R(64, -90), R(-64, -90)], liquid, 0, seed + 1, line=False, opacity=0.55)
    out += blob([R(-22, -190), R(22, -190), R(22, -240), R(-22, -240)], glass, 4, seed + 2)
    out += blob([R(-28, -236), R(28, -236), R(26, -268), R(-26, -268)], "#d8c0a0", 4, seed + 3)
    out += blob([R(-52, -40), R(52, -40), R(52, -120), R(-52, -120)], "#f4ead2", 4, seed + 4)
    for k in range(3):
        out += ink([R(-36, -66 - k * 20), R(36, -66 - k * 20)], 3, seed + 5 + k, INK_RED if k == 0 else INK, opacity=0.75)
    out += glint(*R(-46, -160), 14 * s)
    if drops:
        mx, my = R(0, -270)
        for k in range(3):
            out += blob(ellipse_pts(mx - 20 - k * 26, my + 50 + k * 60, 10, 15, 8, seed + 20 + k), liquid, 2.5, seed + 30 + k)
    return out


def big_bed(x, y, w, seed, blanket="#c8463a", sheet="#f4ecd8", frame="#2a2a34", part="front"):
    """A big side-view hospital cot to sit an actor in. part='back': iron head rail (behind the actor);
    part='front': pillow-less blanket roll + mattress + foot rail that hides the actor's legs. (x, y) = mattress left top."""
    if part == "back":
        out = ink([(x + 20, y + 330), (x + 20, y - 420)], 16, seed, frame, taper=False)
        out += ink([(x + 20, y - 420), (x + 120, y - 470), (x + 230, y - 420)], 14, seed + 1, frame, taper=False)
        out += ink([(x + 230, y - 420), (x + 230, y + 20)], 14, seed + 2, frame, taper=False)
        for k in range(3):
            out += ink([(x + 70 + k * 55, y - 440), (x + 70 + k * 55, y + 10)], 7, seed + 3 + k, frame, taper=False)
        out += blob(ellipse_pts(x + 210, y - 60, 140, 70, 12, seed + 6, 0.05, -0.15), "#fffaf0", 5, seed + 7)
        return out
    out = blob([(x - 30, y + 100), (x + w + 30, y + 110), (x + w + 20, y + 640), (x - 20, y + 640)], "#d8ccb0", 5, seed + 9)
    out += dash_rows(x, y + 200, x + w, y + 620, 5, seed + 18, 40, 30, 2.2, INK, 0.3)
    out += blob([(x, y), (x + w, y + 10), (x + w, y + 180), (x, y + 170)], "#d8ccb0", 5, seed + 10)
    out += blob([(x - 20, y - 60), (x + w * 0.45, y - 120), (x + w + 20, y - 40), (x + w + 30, y + 120), (x - 30, y + 110)],
                blanket, 6, seed + 11, wobble=1.0)
    out += blob([(x - 20, y - 60), (x + w * 0.45, y - 120), (x + w * 0.5, y - 84), (x, y - 26)], sheet, 4, seed + 12)
    out += dash_rows(x + 30, y - 40, x + w, y + 90, 4, seed + 13, 30, 24, 2.4, INK, 0.35)
    out += plaid(x + 20, y - 20, x + w, y + 100, seed + 14, step=60, color="#f4ead2", opacity=0.3, w=4)
    out += ink([(x + w + 40, y + 380), (x + w + 40, y - 220)], 16, seed + 15, frame, taper=False)
    out += ink([(x + w + 40, y - 220), (x + w - 60, y - 250), (x + w - 160, y - 200)], 12, seed + 16, frame, taper=False)
    out += ink([(x - 10, y + 160), (x - 10, y + 380)], 14, seed + 17, frame, taper=False)
    out += glint(x + w + 34, y - 160, 12)
    return out


def leg_dressing(x, y, w, seed, skin="#f2c0a0", skin_dark="#c48a72", splint="#b8844a", lint="#e0b050", foil=True,
                 healed=False):
    """Insert: a child's lower leg lying on a pillow, splinted, with Lister's dressing: lint soaked in carbolic acid
    (amber) and a sheet of tin foil over it. No wound is shown. healed=True: clean leg, no dressing. (x, y) = knee."""
    out = blob(ellipse_pts(x + w * 0.45, y + w * 0.14, w * 0.62, w * 0.12, 14, seed, 0.05), "#fffaf0", 5, seed + 1)
    if not healed:
        out += blob(rect_pts(x - w * 0.05, y + w * 0.02, w * 0.95, w * 0.06, 1), splint, 4, seed + 2)
    leg = [(x, y - w * 0.07), (x + w * 0.4, y - w * 0.06), (x + w * 0.72, y - w * 0.04), (x + w * 0.76, y + w * 0.03),
           (x + w * 0.4, y + w * 0.05), (x, y + w * 0.06)]
    out += blob(leg, skin, 5, seed + 3)
    out += blob([(x + w * 0.7, y - w * 0.05), (x + w * 0.8, y - w * 0.16), (x + w * 0.88, y - w * 0.14),
                 (x + w * 0.86, y + w * 0.04), (x + w * 0.72, y + w * 0.04)], skin, 5, seed + 4)
    out += ink([(x + w * 0.1, y + w * 0.045), (x + w * 0.6, y + w * 0.05)], 4, seed + 5, skin_dark, opacity=0.7)
    if healed:
        out += glint(x + w * 0.3, y - w * 0.03, w * 0.03)
        return out
    cx = x + w * 0.38
    out += blob(rect_pts(cx - w * 0.14, y - w * 0.085, w * 0.28, w * 0.16, 2), lint, 4, seed + 6)
    out += dots(cx - w * 0.12, y - w * 0.07, cx + w * 0.12, y + w * 0.06, 20, seed + 7, 3, "#a86a1e", 0.7)
    if foil:
        out += blob(rect_pts(cx - w * 0.09, y - w * 0.07, w * 0.18, w * 0.11, 2), "#d8dce4", 4, seed + 8)
        out += ink([(cx - w * 0.07, y - w * 0.05), (cx + w * 0.05, y + w * 0.02)], 3, seed + 9, "#ffffff", opacity=0.8)
        out += glint(cx + w * 0.04, y - w * 0.04, w * 0.03)
    for k in (-1, 1):
        bx = cx + k * w * 0.2
        out += blob(rect_pts(bx - w * 0.025, y - w * 0.09, w * 0.05, w * 0.18, 1), "#f8f4ea", 3.5, seed + 10 + k)
    return out


def sewer_outfall(x, y, seed, sludge="#7a6a2a", brick="#9a4a32"):
    """A brick sewer arch pouring a brown stream into a ditch; (x, y) = bottom of the arch mouth."""
    out = blob([(x - 220, y + 40), (x - 220, y - 260), (x - 120, y - 360), (x + 120, y - 360), (x + 220, y - 260),
                (x + 220, y + 40)], brick, 6, seed)
    out += dash_rows(x - 210, y - 340, x + 210, y + 30, 8, seed + 1, 40, 20, 2.4, INK, 0.45)
    out += blob([(x - 130, y), (x - 130, y - 200), (x, y - 270), (x + 130, y - 200), (x + 130, y)], "#1d1418", 4, seed + 2)
    out += blob([(x - 110, y - 10), (x + 110, y - 10), (x + 160, y + 160), (x + 60, y + 300), (x - 160, y + 300),
                 (x - 180, y + 160)], sludge, 5, seed + 3, wobble=1.6)
    out += blob(ellipse_pts(x - 10, y + 330, 380, 70, 14, seed + 4, 0.08), sludge, 5, seed + 5)
    out += dots(x - 300, y + 280, x + 300, y + 380, 30, seed + 6, 5, "#4a3a12", 0.7)
    return out


def germ_cloud(x, y, r, seed, n=14, colors=("#3a8a3a", "#c8402a", "#6a3aa0", "#2a7ab0")):
    """A loose swarm of cartoon germs (rods, cocci and corkscrews) around (x, y)."""
    rr = rng(seed)
    out = ""
    for k in range(n):
        a = rr.uniform(0, 2 * math.pi)
        d = r * rr.uniform(0.1, 1.0) ** 0.6
        gx, gy = x + math.cos(a) * d, y + math.sin(a) * d
        col = colors[k % len(colors)]
        kind = k % 3
        if kind == 0:
            out += spiral_bug(gx, gy, r * 0.28, seed + 10 + k, angle=rr.uniform(-1, 1), color=col)
        elif kind == 1:
            out += blob(ellipse_pts(gx, gy, r * 0.1, r * 0.05, 10, seed + 40 + k, 0.1, rr.uniform(0, 3)), col, 3, seed + 60 + k)
            out += glint(gx - r * 0.03, gy - r * 0.015, r * 0.02)
        else:
            for j in range(3):
                out += blob(ellipse_pts(gx + j * r * 0.07, gy + (j % 2) * r * 0.04, r * 0.04, r * 0.04, 8, seed + 80 + k * 3 + j),
                            col, 2.5, seed + 120 + k * 3 + j)
    return out


def carbolic_spray(x, y, seed, s=1.0, mist=True, brass="#d8a030", dark="#9a6a18", nozzle_dx=-1):
    """Lister's carbolic steam spray: brass boiler on a tripod over a spirit lamp, a long nozzle arm throwing a fan of
    mist. (x, y) = floor point under the tripod; the nozzle points left (nozzle_dx=-1) or right (+1)."""
    def X(px):
        return x + px * s * (-nozzle_dx)
    out = ""
    for lx in (-120, 0, 120):
        out += ink([(x, y - 420 * s), (x + lx * s, y)], 10 * s, seed + lx, "#2a2a34", taper=False)
    out += blob(ellipse_pts(x, y - 380 * s, 60 * s, 30 * s, 10, seed + 1), "#3a4a5a", 4, seed + 2)
    out += blob([(x - 18 * s, y - 400 * s), (x + 18 * s, y - 400 * s), (x + 8 * s, y - 440 * s), (x - 8 * s, y - 440 * s)],
                "#ffd166", 3, seed + 3)
    out += blob(ellipse_pts(x, y - 560 * s, 110 * s, 120 * s, 14, seed + 4), brass, 6, seed + 5)
    out += poly([(x + 20 * s, y - 670 * s), (x + 100 * s, y - 600 * s), (x + 80 * s, y - 470 * s), (x + 10 * s, y - 450 * s)],
                dark, seed + 6, opacity=0.5)
    out += blob(rect_pts(x - 20 * s, y - 720 * s, 40 * s, 60 * s, 1), dark, 4, seed + 7)
    out += glint(x - 50 * s, y - 610 * s, 18 * s)
    out += ink([(x, y - 700 * s), (X(80), y - 760 * s), (X(300), y - 800 * s), (X(420), y - 810 * s)], 14 * s, seed + 8, dark,
               taper=False)
    out += blob(ellipse_pts(X(430), y - 810 * s, 18 * s, 14 * s, 8, seed + 9), brass, 3, seed + 10)
    if mist:
        for k in range(7):
            px = X(470 + k * 70)
            py = y - 810 * s + (k * 18 - 40) * s
            rr = (40 + k * 22) * s
            out += blob(ellipse_pts(px, py, rr, rr * 0.7, 12, seed + 20 + k, 0.15), "#f4f8f4", 0, seed + 30 + k, line=False,
                        opacity=0.7 - k * 0.06)
        out += dots(X(460), y - 900 * s, X(900), y - 680 * s, 26, seed + 40, 3 * s, "#ffffff", 0.8) if nozzle_dx < 0 else \
            dots(X(900), y - 900 * s, X(460), y - 680 * s, 26, seed + 40, 3 * s, "#ffffff", 0.8)
    return out


def odds_card(x, y, w, seed, paper="#f4ead2", alive="#2b8a5a", dead="#5a5a66", mark="#d42a3a"):
    """Two rows of little patient figures: top row 1 of 2 grey with a red X ('nearly one in two'), bottom row 1 of 7
    ('about one in seven'), a big red arrow down between them. (x, y) = top-left; height = 1.1 w."""
    h = w * 1.1
    out = blob([(x, y), (x + w, y - 8), (x + w + 10, y + h), (x - 6, y + h + 6)], paper, 6, seed)

    def fig(fx, fy, sz, col, k, x_out):
        o = blob(ellipse_pts(fx, fy - sz * 0.95, sz * 0.3, sz * 0.3, 10, seed + 10 + k), col, 3, seed + 20 + k)
        o += blob([(fx - sz * 0.38, fy), (fx - sz * 0.3, fy - sz * 0.6), (fx + sz * 0.3, fy - sz * 0.6), (fx + sz * 0.38, fy)],
                  col, 3, seed + 40 + k)
        if x_out:
            o += ink([(fx - sz * 0.45, fy - sz * 1.25), (fx + sz * 0.45, fy + sz * 0.05)], sz * 0.12, seed + 60 + k, mark)
            o += ink([(fx + sz * 0.45, fy - sz * 1.25), (fx - sz * 0.45, fy + sz * 0.05)], sz * 0.12, seed + 70 + k, mark)
        return o
    sz = w * 0.2
    for i in range(2):
        out += fig(x + w * (0.33 + i * 0.34), y + h * 0.32, sz, dead if i == 0 else alive, i, i == 0)
    out += arrow(x + w * 0.5, y + h * 0.37, x + w * 0.5, y + h * 0.55, w * 0.04, seed + 90, color=mark)
    sz2 = w * 0.12
    for i in range(7):
        out += fig(x + w * (0.1 + i * 0.133), y + h * 0.88, sz2, dead if i == 3 else alive, 100 + i, i == 3)
    return out


def mouthwash_bottle(x, y, seed, s=1.0, glass="#d89a30", liquid="#f0b848", label="#f4ead2", band="#2a5a9a"):
    """A tall 1880s antiseptic bottle with a cork, a wide label and a blue band (no brand text). (x, y) = base centre."""
    out = blob([(x - 70 * s, y), (x + 70 * s, y), (x + 70 * s, y - 300 * s), (x + 30 * s, y - 360 * s),
                (x - 30 * s, y - 360 * s), (x - 70 * s, y - 300 * s)], glass, 5, seed)
    out += blob([(x - 60 * s, y - 10 * s), (x + 60 * s, y - 10 * s), (x + 60 * s, y - 220 * s), (x - 60 * s, y - 220 * s)],
                liquid, 0, seed + 1, line=False, opacity=0.6)
    out += blob(rect_pts(x - 24 * s, y - 430 * s, 48 * s, 72 * s, 1), glass, 4, seed + 2)
    out += blob(rect_pts(x - 28 * s, y - 470 * s, 56 * s, 44 * s, 1), "#a8743a", 4, seed + 3)
    out += blob(rect_pts(x - 60 * s, y - 230 * s, 120 * s, 150 * s, 2), label, 4, seed + 4)
    out += blob(rect_pts(x - 60 * s, y - 200 * s, 120 * s, 30 * s, 1), band, 3, seed + 5)
    for k in range(3):
        out += ink([(x - 40 * s, y - 150 * s + k * 20 * s), (x + 40 * s, y - 150 * s + k * 20 * s)], 3 * s, seed + 6 + k, INK, opacity=0.6)
    out += glint(x - 44 * s, y - 280 * s, 16 * s)
    return out


def open_journal(x, y, w, seed, paper="#f4ead2", cover="#8a2a2a", angle=-0.04):
    """An open medical journal: two text pages with a bold masthead bar on the left page. (x, y) = spine top."""
    c, sn = math.cos(angle), math.sin(angle)

    def T(px, py):
        return (x + px * c - py * sn, y + px * sn + py * c)
    h = w * 0.7
    out = blob([T(-w * 0.53, -10), T(w * 0.53, -10), T(w * 0.55, h + 20), T(-w * 0.55, h + 20)], cover, 5, seed)
    for side in (-1, 1):
        out += blob([T(0, 0), T(side * w * 0.5, -14), T(side * w * 0.5, h), T(0, h + 10)], paper, 4, seed + 1 + side)
        for k in range(12):
            yy = h * 0.2 + k * h * 0.06
            if side < 0 and k < 1:
                continue
            out += ink([T(side * w * 0.06, yy), T(side * w * 0.44, yy - 4)], 3, seed + 10 + k + side * 20, INK, opacity=0.55)
    out += blob([T(-w * 0.45, h * 0.05), T(-w * 0.06, h * 0.05), T(-w * 0.06, h * 0.15), T(-w * 0.45, h * 0.15)], INK, 0, seed + 50)
    out += ink([T(0, 0), T(0, h + 10)], 4, seed + 51, INK, opacity=0.7)
    return out
