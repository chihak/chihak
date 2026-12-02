"""h006: Charles Osborne, the Iowa farmer who hiccuped for 68 years (1922-1990).

Stream C ("Strange Medical Cases").

Facts checked against:
  - Guinness World Records, "Longest attack of hiccups" (Charles Osborne, USA, hiccuped from 1922 to February 1990;
    estimated 430 million hiccups): https://www.guinnessworldrecords.com/world-records/longest-attack-of-hiccups
  - Guinness World Records news (July 2023), "Extreme measures person with 68-year attack of hiccups took to try and
    stop them" (1922 accident while handling a hog; doctors in several states; thousands of letters with cures):
    https://www.guinnessworldrecords.com/news/2023/7/extreme-measures-person-with-68-year-attack-of-hiccups-took-to-try-and-stop-them-754877
  - Smithsonian Magazine (2024), "The Curious Case of Charles Osborne, Who Hiccuped for 68 Years Straight"
    (an estimated 430 million hiccups; died May 1991 aged 97):
    https://www.smithsonianmag.com/history/the-curious-case-of-charles-osborne-who-hiccuped-for-68-years-straight-180980232/
  - People magazine interview (March 1982), quoted by the sources above and by Little Village, "Lifting a heavy hog led
    to 68 years of hiccups for one long-suffering Iowan": https://littlevillagemag.com/peak-iowa-longest-hiccups/
    ("I was hanging a 350-pound hog for butchering ... I fell down"; a doctor later told him he had burst a blood vessel
    "the size of a pin" in his brain; a breathing technique made the hiccups less noticeable; about 40 a minute at
    first, later about 20; married twice, eight children).
  - NHS, "Hiccups" (most stop within a few minutes; see a GP if they last longer than 48 hours):
    https://www.nhs.uk/conditions/hiccups/
  - Mayo Clinic, "Hiccups: symptoms and causes" (diaphragm contracts involuntarily; the vocal cords close, making the
    "hic"; see a doctor if they last more than 48 hours): https://www.mayoclinic.org/diseases-conditions/hiccups/symptoms-causes/syc-20352613
Wording care: sources disagree on his birth year (1893/1894), the month the hiccups stopped (February or June 1990)
and his age at death (97/98), so the script says only "in 1990" and "in his late nineties". The brain-vessel idea is
one doctor's explanation, never proven; the script says so. The exact cure attempts (e.g. a gas mixture) vary between
retellings and are left out. His wives and children are not drawn or named; the family is shown only as abstract
framed snapshots. The neighbour, doctors, postman, reporter and the modern clinic scene are invented, generic figures.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, outdoor, PALETTES, table, lamp, bottle, letters, speed_lines, spark_burst, brain_diagram,
                  stopwatch, hog, hic_burst, sfx, hook_beam, diaphragm_diagram, suitcase, mailbox, tally_marks, photo_wall,
                  record_book, armchair)
from kit import blob, ink, ellipse_pts, rect_pts, glint, ticks, dots, poly, dash_rows, INK

CAST = {
    # lead: Charles Osborne at about 28. Huge farmer, wide head, ruddy cheeks, slick straw-blond hair and a big
    # straw-blond walrus mustache (his recognisable feature), denim work coat over a mustard plaid shirt.
    "osb": C(seed=71, build="huge", head_w=1.3, head_h=0.95, jaw=0.75, lump=0.08, hair="slick", hair_color="#d8b050",
             facial="big_mustache", facial_color="#d8b050", nose="bulb", nose_size=1.3, age=0.2,
             coat="#3d6fb0", coat_dark="#284c80", shirt="#f0c85a", pattern="plaid", pattern_color="#b0402a",
             collar="none", trousers="#2a3e6a", skin="#f29a7a", skin_dark="#c86a52", skin_light="#ffc0a2"),
    # middle-aged Charles: same face, grey-blond, mustard work coat
    "osb_mid": C(seed=71, build="huge", head_w=1.3, head_h=0.95, jaw=0.75, lump=0.08, hair="slick", hair_color="#b8a88a",
                 facial="big_mustache", facial_color="#c8b898", nose="bulb", nose_size=1.35, age=0.5,
                 coat="#c8902a", coat_dark="#946618", shirt="#f4ecd8", pattern="plaid", pattern_color="#3a6a8a",
                 collar="none", trousers="#3a2c26", skin="#ee9676", skin_dark="#c2664e", skin_light="#ffbc9e"),
    # old Charles (1980s): white side hair, white walrus mustache, square glasses, plum cardigan
    "osb_old": C(seed=71, build="huge", head_w=1.3, head_h=0.95, jaw=0.75, lump=0.08, hair="sides", hair_color="#f0ece4",
                 facial="big_mustache", facial_color="#f4f0e8", nose="bulb", nose_size=1.4, age=0.9, glasses="square",
                 coat="#7a3a5a", coat_dark="#54253e", shirt="#f4ecd8", collar="cravat", collar_color="#2a6a5a",
                 trousers="#3a3a4a", skin="#eaa080", skin_dark="#bc6c52", skin_light="#ffbea0"),
    # invented neighbour: short, orange bonnet, long nose, olive dress with a white apron
    "nb": C(seed=72, build="short", head_w=1.0, head_h=1.08, jaw=0.25, hair="long", hair_color="#6a3a1e", hat="bonnet",
            hat_color="#e07a3a", nose="long", nose_size=1.2, age=0.4, coat="#6a8a3a", coat_dark="#4a6226", collar="apron",
            collar_color="#f4ecd8", trousers="#4a6226", skin="#f4b090", skin_dark="#c8806a", skin_light="#ffd0b4"),
    # invented 1920s doctor: very thin, tall egg head, bald with dark sideburns, round glasses, long nose, cream coat
    "doc": C(seed=73, build="thin", head_w=0.88, head_h=1.28, jaw=0.3, hair="bald", facial="sideburns", facial_color="#5a3a28",
             glasses="round", nose="long", nose_size=1.45, age=0.6, coat="#efe8d4", coat_dark="#c4b898", shirt="#f8f4ea",
             collar="cravat", collar_color="#2a6a9a", trousers="#3a3a4a", skin="#e8a888", skin_dark="#ba7a60", skin_light="#ffc8aa"),
    # invented mail carrier: lumpy head, navy cap, black mustache, big bulb nose, slate-blue jacket
    "post": C(seed=74, build="normal", head_w=1.12, head_h=1.0, jaw=0.55, lump=0.12, hair="sides", hair_color="#1d1410",
              hat="cap", hat_color="#2a3a6a", facial="mustache", facial_color="#1d1410", nose="bulb", nose_size=1.55, age=0.45,
              coat="#4a5a8a", coat_dark="#323e64", collar="none", shirt="#e8dcc0", trousers="#2a3050",
              skin="#c88a62", skin_dark="#98603e", skin_light="#e8aa80"),
    # invented 1980s reporter: thin, black mop, square glasses, tan jacket, blue tie
    "rep": C(seed=75, build="thin", head_w=0.95, head_h=1.12, jaw=0.35, hair="mop", hair_color="#1d1410", glasses="square",
             nose="hook", nose_size=1.0, age=0.3, coat="#c07a2a", coat_dark="#8a5218", shirt="#f4ecd8", collar="cravat",
             collar_color="#2a4a8a", trousers="#3a3020", skin="#a8704e", skin_dark="#7a4c32", skin_light="#c8906a"),
    # invented modern doctor: auburn hair, small nose, white coat, teal tie
    "doc2": C(seed=76, build="normal", head_w=1.0, head_h=1.05, jaw=0.2, hair="long", hair_color="#8a3a1a", nose="long",
              nose_size=0.8, age=0.3, coat="#f4f4ee", coat_dark="#c8ccc4", shirt="#9fd0f0", collar="cravat", collar_color="#2aa09a",
              trousers="#2a3a5a", skin="#f6c0a0", skin_dark="#cc8e70", skin_light="#ffd8c0"),
    # invented modern patient: a kid with an orange mop and a pink hoodie
    "kid": C(seed=77, build="short", head_w=1.15, head_h=1.0, jaw=0.2, hair="mop", hair_color="#e0803a", nose="bulb",
             nose_size=0.8, age=0.0, coat="#e84a7a", coat_dark="#b02a56", collar="none", trousers="#2a3e6a",
             skin="#d89a72", skin_dark="#a86a4c", skin_light="#f4b892"),
}

BP = PALETTES["barn"]
FP = PALETTES["prairie"]
SP = PALETTES["surgery"]
OP = PALETTES["porch"]
KP = PALETTES["kitchen"]


# --- sets ------------------------------------------------------------------
def _boards(seed, color=INK, op=0.3, x0=0, x1=1500, y1=1300, step=120):
    return "".join(ink([(x, 0), (x + 6, y1)], 3, seed + i, color, taper=False, opacity=op) for i, x in enumerate(range(x0 + step, x1, step)))


def _straw(seed, y0=1500, y1=2400, n=120):
    return ticks(0, y0, 1500, y1, n, seed, 40, 3.0, "#ffd86a", opacity=0.75) + ticks(0, y0, 1500, y1, n // 2, seed + 1, 30, 2.4, INK, opacity=0.3)


def barn():
    """1922 Iowa barn: oxblood boards, straw-gold shaft from a high window, beam with a butcher's hook."""
    back = _boards(3000) + blob(rect_pts(60, 900, 260, 360, 1), "#5a3418", 5, 3001) + ticks(70, 910, 310, 1250, 20, 3002, 30, 3, "#ffd86a", opacity=0.8)
    return interior("barn", 3003, windows=((1040, 300, 240, 300),), extras_back=back + _straw(3004),
                    extras_mid=hook_beam(980, 260, 3005, chain_len=300))


def barn_wall():
    """Close barn wall with a pitchfork and chalk tally marks (few)."""
    back = _boards(3010) + ink([(260, 250), (300, 1300)], 12, 3011, "#a0602a", taper=False) \
        + "".join(ink([(240 + k * 30, 120), (250 + k * 30, 260)], 7, 3012 + k, "#8a8a92") for k in range(3)) \
        + tally_marks(980, 380, 2, 3015, h=110)
    return interior("barn", 3016, windows=(), extras_back=back + _straw(3017, 1400, 2400, 90))


def tally_wall():
    """Insert: the same wall covered in tally marks."""
    back = _boards(3020) + tally_marks(150, 300, 25, 3021, h=120)
    return interior("barn", 3022, windows=(), extras_back=back)


def farm():
    """Open Iowa farmland at golden hour: violet ridges, a red barn, a rail fence, gold corn rows."""
    barn_ = blob([(950, 1250), (950, 930), (1110, 820), (1270, 930), (1270, 1250)], "#b0302a", 6, 3030) \
        + blob(rect_pts(1060, 1060, 100, 190, 1), "#4a1816", 4, 3031) + ink([(950, 930), (1110, 820), (1270, 930)], 10, 3032, "#f4ecd8", taper=False)
    fence = "".join(ink([(x, 1330), (x + 4, 1470)], 10, 3040 + x, "#6a3a24", taper=False) for x in range(40, 1500, 180)) \
        + ink([(0, 1370), (1500, 1360)], 9, 3060, "#6a3a24", taper=False) + ink([(0, 1430), (1500, 1420)], 9, 3061, "#6a3a24", taper=False)
    corn = "".join(ink([(x, 1300), (x - 10, 1180)], 6, 3070 + x, "#8a7a1e", taper=False) for x in range(20, 900, 46))
    return outdoor("prairie", 3080, horizon=1260, ridges=2, sun=(420, 560), extras_back=barn_ + corn + fence)


def road():
    """Long dirt road to the railway, flat land."""
    road_ = poly([(640, 1260), (860, 1260), (1500, 2400), (0, 2400)], "#d8a860", 3090, opacity=0.8)
    poles = "".join(ink([(x, 1260 - (x - 700) * 0.3 if x > 700 else 1260), (x, 900 + abs(x - 750) * 0.2)], 8, 3091 + x, "#4a2a1e", taper=False)
                    for x in (1100, 1300))
    return outdoor("prairie", 3095, horizon=1260, ridges=3, sun=(1180, 480), extras_back=road_ + poles)


def surgery():
    """1920s doctor's office: olive walls, eye chart, medicine shelf, desk lamp."""
    chart = blob(rect_pts(980, 360, 280, 420, 1), "#f4ead2", 5, 3100)
    for k in range(6):
        w = 200 - k * 30
        chart += dash_rows(1120 - w / 2, 400 + k * 60, 1120 + w / 2, 430 + k * 60, 1, 3101 + k, 14 + 4 * (5 - k), 10, 6 - k * 0.7, INK, 0.85)
    shelf = ink([(140, 700), (620, 696)], 14, 3110, SP["trim"], taper=False) + "".join(
        bottle(190 + k * 110, 556, 3111 + k, glass=("#9ec7b4", "#d6c38c", "#8a5a2a", "#c9a46a")[k]) for k in range(4))
    mid = table(220, 1640, 1060, SP, 3120, top="#6a3a24") + lamp(1060, 1240, 3121)
    return interior("surgery", 3122, windows=(), extras_back=chart + shelf, extras_mid=mid)


def surgery_wall():
    """Close wall behind the doctor with the shelf of bottles."""
    shelf = ink([(140, 760), (760, 756)], 14, 3130, SP["trim"], taper=False) + "".join(
        bottle(190 + k * 110, 616, 3131 + k, glass=("#d6c38c", "#9ec7b4", "#c9a46a", "#8a5a2a", "#9ec7b4")[k]) for k in range(5))
    return interior("surgery", 3136, windows=((1040, 320, 260, 340),), extras_back=shelf)


def porch():
    """Farmhouse porch: robin's-egg boards, a screen door and the tin mailbox."""
    back = _boards(3140, op=0.25, step=90)
    return interior("porch", 3141, windows=((860, 360, 300, 340),), doors=((160, 640, 280, 700, False),), extras_back=back,
                    extras_mid=mailbox(1300, 1720, 3142))


def mailbox_bg():
    """Insert: mailbox up close against the sky, letters spilling."""
    return outdoor("porch", 3150, horizon=1600, ridges=1, sun=(300, 400))


def kitchen():
    """1980s farmhouse kitchen: mint walls, peach light, family snapshots, a gingham table."""
    back = photo_wall(160, 360, 8, 3160) + dash_rows(0, 1080, 1500, 1290, 4, 3161, 30, 30, 4, "#f4ecd8", 0.5)
    mid = table(260, 1700, 980, KP, 3162, top="#d84a4a") + dash_rows(260, 1700, 1240, 1750, 2, 3163, 24, 24, 6, "#f4ecd8", 0.8)
    return interior("kitchen", 3164, windows=((1000, 340, 300, 360),), extras_back=back, extras_mid=mid)


def kitchen_wall():
    """Close kitchen wall (photos out of frame) for close-ups."""
    back = dash_rows(0, 1080, 1500, 1290, 4, 3170, 30, 30, 4, "#f4ecd8", 0.5) + armchair(1250, 1500, 3171, cover="#d84a4a", dark="#9a2a2a", w=380)
    return interior("kitchen", 3172, windows=((300, 360, 300, 360),), extras_back=back)


def paper_bg():
    """Plain desk top for diagram inserts."""
    return interior("surgery", 3180, windows=(), extras_back=blob(rect_pts(0, 0, 1500, 2400, 1), "#3a2c2a", 0, 3181)
                    + ticks(0, 0, 1500, 2400, 60, 3182, 40, 3, "#5a443a", angle=0.05, opacity=0.6))


def dusk():
    """The farm at sunset: low sun behind the red barn, one lit window, long violet shadows."""
    barn_ = blob([(560, 1300), (560, 900), (760, 760), (960, 900), (960, 1300)], "#7a2026", 6, 3191) \
        + blob(rect_pts(820, 980, 70, 80, 1), "#ffd86a", 3, 3192) + ink([(560, 900), (760, 760), (960, 900)], 10, 3193, "#f4ecd8", taper=False)
    fence = "".join(ink([(x, 1380), (x + 4, 1520)], 10, 3194 + x, "#3a2440", taper=False) for x in range(40, 1500, 180)) \
        + ink([(0, 1420), (1500, 1410)], 9, 3195, "#3a2440", taper=False)
    return outdoor("prairie", 3190, horizon=1300, ridges=3, sun=(1120, 980), extras_back=barn_ + fence)


def clinic():
    """Modern clinic: calm ward palette, a diaphragm poster on the wall, a desk."""
    back = diaphragm_diagram(1110, 620, 150, 3200)
    mid = table(200, 1660, 1080, PALETTES["ward"], 3201, top="#8b5a3c")
    return interior("ward", 3202, windows=((220, 320, 300, 420),), extras_back=back, extras_mid=mid)


SETS = dict(barn=barn, barnwall=barn_wall, tally=tally_wall, farm=farm, road=road, surgery=surgery, surgwall=surgery_wall,
            porch=porch, mailbg=mailbox_bg, kitchen=kitchen, kitwall=kitchen_wall, paper=paper_bg, dusk=dusk, clinic=clinic)


# --- shot helpers ------------------------------------------------------------
def A(cid, x=750, y=2150, s=0.75, **kw):
    d = dict(id=cid, x=x, y=y, s=s)
    d.update(kw)
    return d


def head_y(y, s):
    return y - 1120 * s


def close(x, y, s, z=1.7, dx=0):
    return dict(z=(z, z * 1.08), c0=(x - dx, head_y(y, s) + 60), c1=(x + dx, head_y(y, s) + 40))


def wide(cx=750, cy=1500, z0=0.86, z1=0.95):
    return dict(z=(z0, z1), c0=(cx - 40, cy), c1=(cx + 40, cy - 30))


def hic_at(x, y, s, seed, side=1, r=72):
    """A small HIC! burst just above and to the side of an actor's head."""
    return hic_burst(x + side * 240 * s, head_y(y, s) - 270 * s, r, seed)


def envelope(x, y, w, seed, angle=0.0, paper="#f4ead2", stamp="#d43a4a"):
    """A small posted envelope: flap V, a stamp and two address lines."""
    import math
    c, s_ = math.cos(angle), math.sin(angle)
    h = w * 0.62
    def T(px, py):
        return (x + px * c - py * s_, y + px * s_ + py * c)
    out = blob([T(-w / 2, -h / 2), T(w / 2, -h / 2), T(w / 2, h / 2), T(-w / 2, h / 2)], paper, 4, seed, wobble=0.5)
    out += ink([T(-w / 2, -h / 2), T(0, h * 0.08), T(w / 2, -h / 2)], 3, seed + 1, INK, opacity=0.8)
    out += blob([T(w * 0.28, -h * 0.4), T(w * 0.44, -h * 0.4), T(w * 0.44, -h * 0.14), T(w * 0.28, -h * 0.14)], stamp, 2, seed + 2)
    for k in range(2):
        out += ink([T(-w * 0.25, h * (0.18 + k * 0.14)), T(w * 0.2, h * (0.18 + k * 0.14))], 3, seed + 3 + k, "#2b3f8f", taper=False, opacity=0.7)
    return out


def mail_pile(x, y, n, seed, w=110, spread=220):
    import random
    r = random.Random(seed)
    return "".join(envelope(x + r.uniform(-spread, spread), y + r.uniform(-spread * 0.5, spread * 0.5), w, seed + 10 * i,
                            angle=r.uniform(-0.5, 0.5), stamp=r.choice(("#d43a4a", "#2b8f5b", "#2b3f8f", "#e8a03a"))) for i in range(n))


LINES = [
    "A farmer hiccups forty times a minute. He won't stop for sixty-eight years.",
    "Iowa, 1922. Charles Osborne hoists a 350-pound hog for butchering, and falls.",
    "He feels no pain. But he can't stop hiccuping.",
    "A hiccup is a spasm of your diaphragm. Your vocal cords snap shut. Hic!",
    "Most bouts end in minutes. His lasts days, then months, then years.",
    "He sees doctors in other states. Thousands of strangers mail him cures. Nothing works.",
    "One doctor thinks the fall burst a tiny blood vessel in his brain. It's never proven.",
    "So he gets on with life. A breathing trick hides the noise.",
    "He marries twice and raises eight children, hiccuping all the way.",
    "Slowly, the hiccups ease, from forty a minute to about twenty.",
    "Guinness World Records calls it the longest attack of hiccups ever.",
    "In 1990, they simply stop. An estimated four hundred and thirty million hiccups.",
    "He dies the following year, in his late nineties.",
    "Most hiccups stop on their own. But if yours last more than two days, see a doctor.",
]

OX, OY, OS = 760, 2230, 0.8     # Charles standing, centre
HIC = 1.5                         # forty a minute
HIC_SLOW = 3.0                    # about twenty a minute

SHOTS = [
    # 0 hook: close on Charles mid-hiccup, then the tally wall insert
    dict(line=0, set="barnwall", frac=0.5, cam=close(OX, OY, OS, 1.6, dx=20), life="dust",
         actors=[A("osb", OX, OY, OS, expr=[(0, "shock"), (0.45, "fear")], pose="stand", hic=HIC)],
         props=hic_at(OX, OY, OS, 4000) + hic_at(OX, OY, OS, 4001, side=-1, r=70)),
    dict(line=0, set="tally", frac=1, cam=dict(z=(1.05, 1.3), c0=(760, 900), c1=(780, 820)), back_depth=1.0, life="dust",
         props=hic_burst(1100, 1500, 150, 4002)),
    # 1 Iowa 1922: wide farm with the hog, then the barn hoist with the neighbour watching, then the fall insert
    dict(line=1, set="farm", frac=0.35, cam=wide(760, 1560, 0.88, 0.98), life="dust",
         actors=[A("osb", 480, OY, 0.74, expr=[(0, "neutral"), (0.5, "joy")], pose="point")],
         props=hog(1000, 2140, 0.95, 4010, flip=True)),
    dict(line=1, set="barn", frac=0.72, cam=dict(z=(0.95, 1.05), c0=(760, 1420), c1=(780, 1380)), life="dust",
         actors=[A("osb", 700, OY, 0.78, expr=[(0, "angry"), (0.6, "shock")], pose="arms_up", shake=3, tilt=0.05),
                 A("nb", 1200, 2250, 0.7, expr=[(0, "neutral"), (0.5, "shock")], pose="hold", flip=True)],
         props=hog(700, 2230 - 1240 * 0.78, 0.72, 4011, lifted=True)),
    dict(line=1, set="barn", frac=1, cam=dict(z=(1.45, 1.7), c0=(760, 1900), c1=(740, 2000)), life="dust",
         props=speed_lines(560, 1300, 600, 1800, 7, 4012, 60) + hog(760, 2160, 0.95, 4013, lifted=True)
         + spark_burst(760, 2230, 220, 4014, color="#ffd86a")),
    # 2 no pain, but hiccups: Charles sits in the straw (close), then the neighbour reacts
    dict(line=2, set="barnwall", frac=0.5, cam=close(OX, OY + 120, OS, 1.6, dx=-15), life="dust",
         actors=[A("osb", OX, OY + 120, OS, expr=[(0, "blink"), (0.25, "neutral"), (0.6, "shock")], pose="slump", hic=HIC)],
         props=hic_at(OX, OY + 120, OS, 4020)),
    dict(line=2, set="barn", frac=1, cam=dict(z=(1.2, 1.32), c0=(820, 1400), c1=(860, 1380)), life="dust",
         actors=[A("osb", 560, OY + 80, 0.76, expr="fear", pose="slump", hic=HIC),
                 A("nb", 1080, 2250, 0.72, expr=[(0, "shock"), (0.6, "fear")], pose="arms_up", flip=True, shake=2)],
         props=hic_at(560, OY + 80, 0.76, 4021, side=-1, r=80)),
    # 3 the biology: diaphragm insert, Charles hiccups (close), spasm insert
    dict(line=3, set="paper", frac=0.45, cam=dict(z=(1.05, 1.2), c0=(760, 1200), c1=(760, 1160)), back_depth=1.0,
         props=diaphragm_diagram(760, 1200, 330, 4030)),
    dict(line=3, set="kitwall", frac=0.72, cam=close(OX, OY, OS, 1.75, dx=15), life="dust",
         actors=[A("osb", OX, OY, OS, expr=[(0, "neutral"), (0.4, "shock")], pose="stand", hic=0.9)],
         props=hic_at(OX, OY, OS, 4031, r=110)),
    dict(line=3, set="paper", frac=1, cam=dict(z=(1.35, 1.6), c0=(760, 1000), c1=(760, 960)), back_depth=1.0,
         props=diaphragm_diagram(760, 1200, 330, 4032, spasm=True) + hic_burst(1060, 720, 110, 4033)),
    # 4 days, months, years: wide porch with the neighbour, then the tally wall
    dict(line=4, set="porch", frac=0.5, cam=wide(760, 1500, 0.9, 1.0), life="dust",
         actors=[A("osb", 560, OY, 0.78, expr=[(0, "grief"), (0.6, "neutral")], pose="slump", hic=HIC),
                 A("nb", 1000, 2250, 0.7, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", flip=True)],
         props=hic_at(560, OY, 0.78, 4040, side=-1, r=80)),
    dict(line=4, set="tally", frac=1, cam=dict(z=(1.6, 1.0), c0=(860, 900), c1=(760, 1000)), back_depth=1.0, life="dust"),
    # 5 doctors and letters: road with suitcase, doctor's office, mailbox insert, postman reaction
    dict(line=5, set="road", frac=0.3, cam=dict(z=(0.92, 1.0), c0=(620, 1520), c1=(900, 1500)), life="dust",
         actors=[A("osb", 640, OY, 0.74, expr=[(0, "neutral"), (0.6, "blink"), (0.7, "neutral")], pose="slump", hic=HIC)],
         props=suitcase(640 + 250 * 0.74, OY - 330 * 0.74, 230, 4049)),
    dict(line=5, set="surgery", frac=0.55, cam=dict(z=(0.95, 1.06), c0=(760, 1480), c1=(720, 1460)), life="dust",
         actors=[A("osb", 470, OY, 0.78, expr="fear", pose="stand", hic=HIC),
                 A("doc", 1100, 2250, 0.8, expr=[(0, "neutral"), (0.5, "shock")], pose="point", flip=True)],
         props=hic_at(470, OY, 0.78, 4050, side=-1, r=80)),
    dict(line=5, set="mailbg", frac=0.8, cam=dict(z=(1.0, 1.12), c0=(760, 1560), c1=(760, 1520)), back_depth=1.0, life="dust",
         props=mailbox(760, 2300, 4051) + mail_pile(760, 1520, 9, 4052, w=120, spread=260) + mail_pile(760, 2050, 8, 4053, w=120, spread=300)),
    dict(line=5, set="porch", frac=1, cam=close(760, 2240, 0.8, 1.6, dx=-15), life="dust",
         actors=[A("post", 760, 2240, 0.8, expr=[(0, "shock"), (0.6, "grief")], pose="hold", shake=2)],
         props=mail_pile(760, 2240 - 520 * 0.8, 10, 4055, w=95, spread=110)),
    # 6 the blood-vessel theory: doctor close, brain insert, Charles reaction
    dict(line=6, set="surgwall", frac=0.45, cam=close(760, 2250, 0.8, 1.65, dx=15), life="dust",
         actors=[A("doc", 760, 2250, 0.8, expr=[(0, "smug"), (0.6, "neutral")], pose="point", nod=1)]),
    dict(line=6, set="paper", frac=0.8, cam=dict(z=(1.1, 1.28), c0=(760, 1200), c1=(780, 1170)), back_depth=1.0,
         props=brain_diagram(760, 1200, 320, 4060, glow=True, glow_color="#ff5a5a", arrow=True)),
    dict(line=6, set="surgery", frac=1, cam=close(OX, OY, OS, 1.7, dx=-15), life="dust",
         actors=[A("osb", OX, OY, OS, expr=[(0, "neutral"), (0.4, "grief")], pose="slump", hic=HIC)],
         props=hic_at(OX, OY, OS, 4061, r=80)),
    # 7 life goes on: wide farm working with the neighbour, then close with the quiet breathing trick
    dict(line=7, set="farm", frac=0.5, cam=wide(760, 1540, 0.9, 1.0), life="dust",
         actors=[A("osb", 520, OY, 0.76, expr=[(0, "neutral"), (0.4, "joy")], pose="point", hic=HIC),
                 A("nb", 1080, 2250, 0.68, expr="joy", pose="stand", flip=True, nod=1)],
         props=hog(1180, 2060, 0.55, 4070, flip=True)),
    dict(line=7, set="kitwall", frac=1, cam=close(OX, OY, OS, 1.65, dx=20), life="dust",
         actors=[A("osb_mid", OX, OY, OS, expr=[(0, "blink"), (0.3, "smug"), (0.75, "joy")], pose="hold", hic=HIC)],
         props=sfx("HIC", OX + 330, head_y(OY, OS) - 100, 60, 4071, "#3a7a62", 9)),
    # 8 family: photo-wall insert, then wide kitchen
    dict(line=8, set="kitchen", frac=0.5, cam=dict(z=(1.55, 1.75), c0=(390, 560), c1=(420, 540)), back_depth=1.0, life="dust"),
    dict(line=8, set="kitchen", frac=1, cam=wide(760, 1500, 0.88, 0.98), life="dust",
         actors=[A("osb_mid", 600, OY, 0.78, expr=[(0, "joy"), (0.6, "smug")], pose="arms_up", hic=HIC)],
         props=hic_at(600, OY, 0.78, 4080, r=80)),
    # 9 slowing down: stopwatch insert, close on old Charles with slower hops
    dict(line=9, set="paper", frac=0.5, cam=dict(z=(1.35, 1.5), c0=(760, 1200), c1=(760, 1180)), back_depth=1.0,
         props=stopwatch(760, 1240, 300, 4090, hand=0.5, wedge=0.5) + hic_burst(1000, 880, 70, 4091) + hic_burst(530, 900, 58, 4092)),
    dict(line=9, set="kitwall", frac=1, cam=close(OX, OY, OS, 1.7, dx=-15), life="dust",
         actors=[A("osb_old", OX, OY, OS, expr=[(0, "neutral"), (0.5, "smug")], pose="stand", hic=HIC_SLOW)]),
    # 10 the record: gold book insert, then the reporter in the kitchen
    dict(line=10, set="kitwall", frac=0.5, cam=dict(z=(1.5, 1.7), c0=(760, 1300), c1=(760, 1270)), back_depth=1.0, life="embers",
         props=spark_burst(760, 1250, 360, 4100, color="#fff4b0") + record_book(760, 1600, 400, 4101)),
    dict(line=10, set="kitchen", frac=1, cam=dict(z=(0.95, 1.05), c0=(760, 1480), c1=(800, 1460)), life="dust",
         actors=[A("osb_old", 500, OY, 0.78, expr=[(0, "neutral"), (0.5, "joy")], pose="stand", hic=HIC_SLOW),
                 A("rep", 1080, 2250, 0.8, expr=[(0, "shock"), (0.5, "joy")], pose="point", flip=True)]),
    # 11 1990, they stop: close old Charles, then the crossed-out burst
    dict(line=11, set="kitwall", frac=0.45, cam=close(OX, OY, OS, 1.75, dx=15), life="dust",
         actors=[A("osb_old", OX, OY, OS, expr=[(0, "neutral"), (0.35, "shock"), (0.75, "joy")], pose="arms_up")]),
    dict(line=11, set="paper", frac=1, cam=dict(z=(1.2, 1.4), c0=(760, 1200), c1=(760, 1170)), back_depth=1.0, life="embers",
         props=hic_burst(760, 1200, 330, 4110, crossed=True)),
    # 12 the following year: the empty farm at sunset
    dict(line=12, set="dusk", frac=1, cam=dict(z=(1.0, 0.9), c0=(760, 1300), c1=(760, 1340)), life="dust"),
    # 13 takeaway: modern doctor close, then the kid in the clinic
    dict(line=13, set="clinic", frac=0.5, cam=close(760, 2250, 0.8, 1.6, dx=15), life="dust",
         actors=[A("doc2", 760, 2250, 0.8, expr=[(0, "smug"), (0.5, "joy")], pose="point", nod=1)]),
    dict(line=13, set="clinic", frac=1, cam=dict(z=(1.1, 0.95), c0=(760, 1460), c1=(760, 1500)), life="dust",
         actors=[A("kid", 500, 2240, 0.8, expr=[(0, "shock"), (0.5, "joy")], pose="stand", hic=1.2),
                 A("doc2", 1080, 2250, 0.8, expr="joy", pose="point", flip=True)],
         props=hic_at(500, 2240, 0.8, 4130, side=-1, r=70)),
]

EPISODE = dict(
    id="h006-hiccups",
    title="He Hiccuped for 68 Years",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="barnwall", word="68 YEARS", color="#ffe14a", z=1.5, c=(760, 1330), word_y=60,
                   actors=[A("osb", 760, 2230, 0.82, expr="shock", pose="stand")],
                   props=hic_burst(530, 1030, 78, 4990) + hic_burst(1000, 990, 86, 4991)),
)
