"""h002: Werner Forssmann — the trainee who pushed a catheter into his own heart (1929).

Facts checked against:
  - Nobel Prize biography, "Werner Forssmann – Biographical" (Nobel Prize in Physiology or Medicine 1956):
    https://www.nobelprize.org/prizes/medicine/1956/forssmann/biographical/
  - Humboldt-Universität zu Berlin, Nobel laureates: Werner Forssmann:
    https://www.hu-berlin.de/en/about/history/nobel-laureates/forssmann
  - Werner Forssmann and catheterization of the heart, 1929. Ann Thorac Surg 1990;49(3):497-9.
    doi:10.1016/0003-4975(90)90272-8 (PMID 2178572)
  - Encyclopaedia Britannica, "Werner Forssmann": https://www.britannica.com/biography/Werner-Forssmann
  - Cournand A. et al. history review: Am J Physiol Lung 2017, "The beginnings of cardiac catheterization and the
    resulting impact on pulmonary medicine", doi:10.1152/ajplung.00133.2017
Key facts: born Berlin 1904 (so 25 in 1929); surgical trainee at the Auguste-Viktoria hospital in Eberswalde;
his chief refused permission for the experiment; operating-room nurse Gerda Ditzen controlled the sterile kit;
accounts differ on her role (Forssmann's own later account: she volunteered, he strapped her to the table and used
his own arm) — so the script attributes it to "his own later account"; he numbed his elbow region and passed a
urinary/ureteral catheter (~60-65 cm; sources give both) through an arm vein, walked to the X-ray department and
was X-rayed with the tip in the right side of the heart (right atrium); published in Klinische Wochenschrift,
Nov 1929; Ferdinand Sauerbruch at the Charité dismissed it and Forssmann had to leave the Charité; he later
practised as a urologist (Bad Kreuznach from 1950); Nobel Prize 1956 shared with André Cournand and Dickinson
Richards (Columbia University / Bellevue Hospital, New York), who developed the technique for studying the heart.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, street, table, lamp, bottle, door, PALETTES, catheter, xray_film, light_box, op_table,
                  strap, instrument_tray, syringe, medal, journal, letters, candle)
from kit import blob, ink, ellipse_pts, rect_pts, glint, ticks, dots, poly, INK

CAST = {
    # lead: lanky, slicked blond hair, long sharp nose, pale-mint surgical coat with a green tie
    "fors": C(seed=31, build="thin", head_h=1.15, head_w=0.92, jaw=0.3, hair="slick", hair_color="#d9b25a", nose="long",
              nose_size=1.3, age=0.15, coat="#dfe9e2", coat_dark="#9fb3a9", collar_color="#2f6b4f", trousers="#2c3a33",
              skin="#f3a07e", skin_dark="#c96f54", skin_light="#ffc3a4"),
    "fors_old": C(seed=32, build="normal", head_h=1.1, head_w=0.98, jaw=0.45, hair="sides", hair_color="#cfc6b2", nose="long",
                  nose_size=1.35, age=0.7, coat="#6a4a6e", coat_dark="#47304b", pattern="plaid", pattern_color="#e8b83a",
                  collar_color="#2f6b4f", skin="#ea9378", skin_dark="#bd654f", skin_light="#ffbca2"),
    # nurse: short and round, white cap, crimson dress with apron
    "nurse": C(seed=33, build="short", head_w=1.18, jaw=0.25, hair="long", hair_color="#1c1410", nose="bulb", nose_size=0.75,
               age=0.2, coat="#b8324a", coat_dark="#86223a", collar="apron", hat="bonnet", hat_color="#f7f3ea",
               skin="#f6ab8e", skin_dark="#d27a60", skin_light="#ffcfb6"),
    # chief at Eberswalde: huge, grey beard, purple-blue suit, big bulb nose
    "chief": C(seed=34, build="huge", head_w=1.3, jaw=0.9, hair="sides", hair_color="#9a9086", facial="beard", facial_color="#b9b2a6",
               nose="bulb", nose_size=1.45, age=0.75, coat="#3b4a8b", coat_dark="#283366", collar_color="#e8b83a",
               skin="#e8806a", skin_dark="#b85a48"),
    # Sauerbruch: tall dome head, bald, dark mustache, hooked nose, white surgeon's coat, signet ring
    "sauer": C(seed=35, build="normal", head_h=1.28, head_w=1.0, jaw=0.7, hair="bald", facial="mustache", facial_color="#2a1c14",
               nose="hook", nose_size=1.4, age=0.6, coat="#efeee6", coat_dark="#b9b8ae", collar_color="#1d1a22", ring=True,
               trousers="#1d1a22", skin="#e9967c", skin_dark="#b9664f"),
    # radiographer: small, ginger mop, flat cap, olive apron
    "tech": C(seed=36, build="short", head_w=1.05, hair="mop", hair_color="#c0462a", hat="cap", hat_color="#2c3a33", nose="bulb",
              nose_size=1.2, facial="stubble", age=0.35, coat="#7a7a3a", coat_dark="#56562a", collar="apron",
              skin="#f0a27e", skin_dark="#c56f52"),
    # two New York physicians, 1956
    "ny1": C(seed=37, build="thin", head_h=1.1, hair="slick", hair_color="#3b2a1e", nose="long", nose_size=1.0, facial="mustache",
             age=0.6, coat="#4a5a6e", coat_dark="#33404f", collar_color="#b8324a"),
    "ny2": C(seed=38, build="huge", head_w=1.15, hair="bald", nose="bulb", nose_size=1.1, age=0.65, coat="#8a6a3a",
             coat_dark="#5f4826", collar_color="#2b3f8f"),
}


# --- episode-local props ---------------------------------------------------
SKIN = "#f3a07e"


def arm_insert(cx=750, cy=1500, seed=400, tube_in=1.0):
    """Big forearm lying on a sheet, catheter entering the crook of the elbow (no gore)."""
    out = blob([(cx - 700, cy - 250), (cx + 700, cy - 270), (cx + 700, cy + 300), (cx - 700, cy + 320)], "#e8efe8", 4, seed)
    out += ticks(cx - 650, cy - 220, cx + 650, cy + 260, 30, seed + 1, 30, 2.4, INK, angle=0.3, opacity=0.25)
    # sleeve
    out += blob([(cx - 720, cy - 150), (cx - 300, cy - 170), (cx - 260, cy + 110), (cx - 720, cy + 140)], "#dfe9e2", 6, seed + 2)
    out += ticks(cx - 700, cy - 120, cx - 320, cy + 100, 12, seed + 3, 26, 2.4, INK, angle=1.2, opacity=0.4)
    # forearm
    out += blob([(cx - 300, cy - 120), (cx + 40, cy - 110), (cx + 420, cy - 70), (cx + 560, cy - 60), (cx + 560, cy + 50),
                 (cx + 420, cy + 60), (cx + 40, cy + 100), (cx - 300, cy + 90)], SKIN, 6, seed + 4)
    out += poly([(cx - 300, cy + 20), (cx + 420, cy + 10), (cx + 420, cy + 60), (cx - 300, cy + 90)], "#c96f54", seed + 5, opacity=0.55)
    # hand
    out += blob(ellipse_pts(cx + 600, cy, 90, 75, 12, seed + 6, 0.1), SKIN, 6, seed + 7)
    for i in range(4):
        out += ink([(cx + 640, cy - 50 + i * 30), (cx + 720, cy - 56 + i * 32)], 18, seed + 8 + i, "#c96f54", taper=False)
    # vein
    out += ink([(cx - 280, cy - 30), (cx - 80, cy - 40), (cx + 200, cy - 20), (cx + 480, cy - 10)], 6, seed + 20, "#6a7fc0", opacity=0.55)
    # gauze + iodine stain at the elbow crook
    out += blob(ellipse_pts(cx - 140, cy - 20, 90, 60, 12, seed + 21, 0.15), "#d89a3a", 0, seed + 22, opacity=0.55)
    out += blob(rect_pts(cx - 200, cy + 30, 130, 50, 1), "#f7f3ea", 4, seed + 23)
    # catheter: enters at the crook, trails off the left (towards the heart, under the sleeve) and loops out bottom-right
    L = [(cx - 140, cy - 30), (cx - 60, cy + 40), (cx + 40, cy + 180), (cx + 260, cy + 240), (cx + 520, cy + 200), (cx + 700, cy + 260)]
    n = max(2, int(len(L) * tube_in))
    out += catheter(L[:n], seed + 30, w=12)
    out += ink([(cx - 140, cy - 30), (cx - 220, cy - 40), (cx - 300, cy - 50)], 6, seed + 31, "#b5532c", taper=True, opacity=0.35)
    out += glint(cx - 120, cy - 40, 14)
    return out


def held_tube(x, y, s, seed, flip=False):
    """Catheter in the hands of a standing actor in the 'hold' pose: from the hands up into the opposite elbow crook,
    with a loose loop hanging below."""
    k = -1 if flip else 1
    pts = [(x - k * 130 * s, y - 700 * s), (x - k * 60 * s, y - 640 * s), (x + k * 10 * s, y - 575 * s), (x + k * 60 * s, y - 555 * s),
           (x + k * 90 * s, y - 470 * s), (x + k * 40 * s, y - 360 * s), (x - k * 60 * s, y - 380 * s), (x - k * 120 * s, y - 300 * s)]
    return catheter(pts, seed, w=10)


def heart_sketch(x, y, seed):
    """A doctor's pencil sketch: arm outline, a blue vein running up to a red heart, and an arrow."""
    out = blob([(x - 300, y - 200), (x + 300, y - 214), (x + 312, y + 210), (x - 296, y + 220)], "#f4ead2", 5, seed)
    out += ink([(x - 270, y + 150), (x - 150, y + 60), (x - 40, y - 20), (x + 40, y - 70)], 5, seed + 1, INK, opacity=0.7)
    out += ink([(x - 260, y + 200), (x - 120, y + 120), (x - 20, y + 40), (x + 60, y - 10)], 5, seed + 2, INK, opacity=0.7)
    out += ink([(x - 255, y + 175), (x - 135, y + 90), (x - 30, y + 10), (x + 60, y - 40), (x + 110, y - 60)], 8, seed + 3, "#3a5fc0")
    out += blob([(x + 150, y - 120), (x + 190, y - 160), (x + 240, y - 140), (x + 250, y - 80), (x + 180, y + 10), (x + 110, y - 60), (x + 110, y - 120)],
                "#d43a4a", 5, seed + 4)
    out += ink([(x + 110, y - 60), (x + 160, y - 80)], 10, seed + 5, "#b5532c", taper=False)
    out += ink([(x - 200, y - 120), (x - 40, y - 150), (x + 80, y - 150)], 4, seed + 6, INK)
    out += ink([(x + 50, y - 175), (x + 80, y - 150), (x + 50, y - 125)], 4, seed + 7, INK)
    out += glint(x + 170, y - 120, 12)
    return out


# --- sets ------------------------------------------------------------------
def theatre():
    p = PALETTES["theatre"]
    tiles = ""
    for i in range(1, 9):
        tiles += ink([(0, 160 * i), (1500, 160 * i + 4)], 2.2, 500 + i, INK, taper=False, opacity=0.22)
    stuff = op_table(260, 1640, 820, p, 501) + instrument_tray(1180, 1520, 502) + table(1040, 1560, 300, p, 503, top="#8a9a9e") \
        + lamp(700, 900, 504)
    return interior("theatre", 505, windows=((1060, 320, 320, 460),), doors=((140, 660, 300, 680, False),), extras_back=tiles,
                    extras_mid=stuff)


def chief_office():
    p = PALETTES["day"]
    stuff = table(220, 1620, 1060, p, 510, top="#6b3a2a") + bottle(1100, 1470, 511, glass="#c9a46a") + letters(560, 1580, 3, 512)
    return interior("day", 513, windows=((160, 300, 300, 460), (1040, 300, 300, 460)), extras_mid=stuff)


def corridor():
    p = PALETTES["xray"]
    lamps = lamp(380, 640, 520) + lamp(1120, 640, 521)
    return interior("xray", 522, windows=(), doors=((120, 640, 280, 720, False), (1100, 640, 280, 720, True)),
                    extras_back=lamps)


def xray_room():
    glow = light_box(420, 300, 660, 820, 530)
    film = xray_film(420, 300, 660, 820, 531)
    machine = blob(rect_pts(80, 900, 220, 700, 2), "#4a5a52", 6, 532) + blob(ellipse_pts(190, 900, 150, 80, 12, 533), "#6a7a72", 5, 534) \
        + ink([(190, 0), (190, 820)], 10, 535, INK, taper=False)
    return interior("xray", 536, windows=(), doors=(), extras_back=glow + film + machine)


def lecture_hall():
    p = PALETTES["interior"]
    stuff = table(300, 1640, 900, p, 540, top="#5a3a2a") + journal(750, 1540, 541)
    benches = "".join(ink([(0, 980 + i * 90), (1500, 980 + i * 90)], 24, 542 + i, "#2b2f55", taper=False) for i in range(3))
    return interior("interior", 545, windows=((1060, 260, 300, 520),), doors=((150, 640, 300, 700, False),), extras_back=benches,
                    extras_mid=stuff)


def clinic():
    p = PALETTES["ward"]
    stuff = table(200, 1640, 1100, p, 550, top="#8b5a3c") + bottle(400, 1490, 551) + bottle(560, 1500, 552, glass="#d6c38c") \
        + letters(1000, 1590, 2, 553)
    return interior("ward", 554, windows=((560, 320, 380, 440),), extras_mid=stuff)


def new_york():
    return street("day", 560)


def study_night():
    p = PALETTES["night"]
    stuff = table(200, 1650, 1100, p, 570, top="#5a3a2a") + candle(1150, 1640, 571) + journal(520, 1560, 572, angle=-0.05)
    return interior("night", 573, windows=((900, 400, 320, 400),), night=True, extras_mid=stuff)


SETS = dict(theatre=theatre, office=chief_office, corridor=corridor, xray=xray_room, lecture=lecture_hall, clinic=clinic,
            ny=new_york, study=study_night)


# --- shot helpers ------------------------------------------------------------
def A(cid, x=750, y=2150, s=0.75, **kw):
    d = dict(id=cid, x=x, y=y, s=s)
    d.update(kw)
    return d


def head_y(y, s):
    return y - 1120 * s


def close(x, y, s, z=1.7):
    return dict(z=(z, z * 1.08), c0=(x, head_y(y, s) + 60), c1=(x, head_y(y, s) + 40))


def wide(cx=750, cy=1500, z0=0.86, z1=0.95):
    return dict(z=(z0, z1), c0=(cx - 40, cy), c1=(cx + 40, cy - 30))


LINES = [
    "Germany, 1929. A young doctor is pushing a thin tube into his own heart.",
    "Through a vein in his arm.",
    "Werner Forssmann is twenty-five, a trainee surgeon in Eberswalde.",
    "He believes a tube could reach a living heart, safely, through the veins.",
    "His boss says no. Far too dangerous.",
    "So he turns to nurse Gerda Ditzen. She controls the sterile instruments.",
    "By his own later account, she offers to be the guinea pig.",
    "He straps her to the table, then numbs his own arm instead.",
    "He feeds in a urinary catheter, about sixty centimetres of it.",
    "Then he walks, tube still inside him, to the X-ray room.",
    "The film shows its tip inside the right side of his heart.",
    "He publishes the picture. The surgical elite is not impressed.",
    "In Berlin, the famous surgeon Ferdinand Sauerbruch dismisses it, and Forssmann is pushed out.",
    "He gives up on the heart, and becomes a urologist.",
    "In 1956, two New York doctors who built on his idea share the Nobel Prize with him.",
    "Every heart catheter today began with that one stubborn arm.",
]

# stage positions
FX, FY, FS = 760, 2200, 0.8       # Forssmann standing
NX, NY_, NS = 430, 2180, 0.72     # nurse (left of table)

SHOTS = [
    # 0 hook: in theatre, tube going in; nurse strapped behind
    dict(line=0, set="theatre", frac=1.0, cam=dict(z=(0.95, 1.12), c0=(760, 1520), c1=(800, 1420)), life="dust",
         actors=[A("nurse", 380, 2120, 0.68, expr=[(0, "shock"), (0.5, "fear")], pose="arms_up", shake=3),
                 A("fors", 960, 2200, 0.8, expr=[(0, "neutral"), (0.6, "smug")], pose="hold", flip=True)],
         props=strap(240, 1560, 520, 1580, 590) + held_tube(960, 2200, 0.8, 591, flip=True)),
    dict(line=0, set="theatre", frac=0.7, cam=dict(z=(1.45, 1.6), c0=(960, 1500), c1=(960, 1440)),
         actors=[A("fors", 960, 2200, 0.8, expr=[(0, "smug"), (0.5, "joy")], pose="hold", flip=True, nod=1)],
         props=held_tube(960, 2200, 0.8, 591, flip=True)),
    # 1 arm insert
    dict(line=1, set="theatre", frac=1, cam=dict(z=(1.25, 1.5), c0=(760, 1520), c1=(700, 1500)), life="dust",
         props=arm_insert(750, 1520, 410)),
    # 2 who: wide, Forssmann intro in theatre corridor of the provincial hospital
    dict(line=2, set="office", frac=1, cam=wide(750, 1520, 0.9, 1.02), life="dust",
         actors=[A("fors", FX, FY, FS, expr=[(0, "neutral"), (0.5, "joy")], pose="stand")]),
    dict(line=2, set="office", frac=0.6, cam=close(FX, FY, FS, 1.65),
         actors=[A("fors", FX, FY, FS, expr="joy", pose="stand")]),
    # 3 belief: journal insert (diagram)
    dict(line=3, set="study", frac=0.8, cam=dict(z=(1.0, 1.12), c0=(760, 1500), c1=(800, 1460)), life="dust",
         actors=[A("fors", 900, 2200, FS, expr=[(0, "neutral"), (0.45, "smug")], pose="hold", flip=True)],
         props=held_tube(900, 2200, FS, 595, flip=True)),
    dict(line=3, set="study", frac=1, cam=dict(z=(1.8, 2.05), c0=(720, 1460), c1=(760, 1440)),
         props=heart_sketch(740, 1450, 594)),
    # 4 boss says no
    dict(line=4, set="office", frac=1, cam=dict(z=(0.95, 1.08), c0=(760, 1500), c1=(720, 1460)), life="dust",
         actors=[A("chief", 480, 2200, 0.8, expr=[(0, "neutral"), (0.3, "angry")], pose="point", shake=2),
                 A("fors", 1060, 2200, 0.76, expr=[(0, "joy"), (0.4, "shock")], pose="stand", flip=True)]),
    dict(line=4, set="office", frac=0.7, cam=close(480, 2200, 0.8, 1.75),
         actors=[A("chief", 480, 2200, 0.8, expr="angry", pose="point", shake=3)]),
    # 5 nurse
    dict(line=5, set="theatre", frac=1, cam=dict(z=(0.95, 1.1), c0=(800, 1520), c1=(840, 1480)), life="dust",
         actors=[A("nurse", 1150, 2180, 0.74, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", flip=True),
                 A("fors", 560, 2200, 0.8, expr="smug", pose="point")]),
    dict(line=5, set="theatre", frac=0.6, cam=dict(z=(2.0, 2.3), c0=(1180, 1530), c1=(1200, 1520)),
         props=syringe(1150, 1470, 596, -0.2)),
    # 6 she volunteers
    dict(line=6, set="theatre", frac=0.9, cam=close(700, 2180, 0.76, 1.7),
         actors=[A("nurse", 700, 2180, 0.76, expr=[(0, "neutral"), (0.35, "joy")], pose="arms_up")]),
    dict(line=6, set="theatre", frac=0.6, cam=close(FX, FY, FS, 1.7),
         actors=[A("fors", FX, FY, FS, expr=[(0, "neutral"), (0.5, "smug")], pose="stand", nod=1)]),
    # 7 straps her down, numbs own arm
    dict(line=7, set="theatre", frac=1, cam=dict(z=(0.92, 1.05), c0=(700, 1500), c1=(760, 1480)), life="dust",
         actors=[A("nurse", 380, 2120, 0.68, expr=[(0, "joy"), (0.35, "shock")], pose="arms_up", shake=2),
                 A("fors", 900, 2200, 0.8, expr=[(0, "smug"), (0.6, "joy")], pose="hold", flip=True, move=(80, 0))],
         props=strap(240, 1560, 520, 1580, 590)),
    dict(line=7, set="theatre", frac=0.7, cam=dict(z=(1.6, 1.9), c0=(820, 1500), c1=(760, 1500)),
         props=arm_insert(750, 1520, 420, tube_in=0.1) + syringe(860, 1420, 597, 2.6, 300)),
    # 8 catheter fed in
    dict(line=8, set="theatre", frac=1, cam=dict(z=(1.35, 1.7), c0=(1100, 1700), c1=(800, 1560)),
         props=arm_insert(750, 1520, 430)),
    dict(line=8, set="theatre", frac=0.7, cam=close(380, 2120, 0.68, 1.8),
         actors=[A("nurse", 380, 2120, 0.68, expr=[(0, "fear"), (0.5, "shock")], pose="arms_up", shake=4)],
         props=strap(240, 1560, 520, 1580, 590)),
    # 9 walk to X-ray
    dict(line=9, set="corridor", frac=1, cam=dict(z=(0.9, 1.0), c0=(500, 1520), c1=(1000, 1500)), life="dust",
         actors=[A("fors", 300, 2200, 0.8, expr=[(0, "smug"), (0.5, "joy")], pose="hold", move=(760, 0))],
         props=""),
    dict(line=9, set="xray", frac=0.8, cam=dict(z=(1.0, 1.1), c0=(900, 1520), c1=(860, 1480)), life="dust",
         actors=[A("tech", 1120, 2180, 0.72, expr=[(0, "neutral"), (0.4, "shock")], pose="arms_up", flip=True, shake=3)]),
    # 10 film reveal
    dict(line=10, set="xray", frac=1, cam=dict(z=(1.55, 1.95), c0=(750, 740), c1=(720, 720)), back_depth=1.0, life="dust"),
    dict(line=10, set="xray", frac=0.7, cam=dict(z=(1.0, 1.12), c0=(760, 1400), c1=(760, 1360)), back_depth=1.0, life="dust",
         actors=[A("fors", 620, 2200, 0.8, expr=[(0, "shock"), (0.5, "joy")], pose="arms_up"),
                 A("tech", 1080, 2180, 0.7, expr="shock", pose="hold", flip=True)]),
    # 11 publishes; elite not impressed
    dict(line=11, set="lecture", frac=0.8, cam=dict(z=(1.8, 2.1), c0=(760, 1520), c1=(740, 1500)), life="dust"),
    dict(line=11, set="lecture", frac=1, cam=wide(750, 1500, 0.9, 1.0), life="dust",
         actors=[A("sauer", 520, 2160, 0.8, expr=[(0, "neutral"), (0.4, "smug")], pose="stand"),
                 A("chief", 1040, 2180, 0.72, expr="smug", pose="hold", flip=True)]),
    # 12 Sauerbruch dismisses, pushed out
    dict(line=12, set="lecture", frac=0.8, cam=close(520, 2160, 0.8, 1.75),
         actors=[A("sauer", 520, 2160, 0.8, expr=[(0, "smug"), (0.5, "angry")], pose="point")]),
    dict(line=12, set="lecture", frac=1, cam=dict(z=(0.95, 1.08), c0=(700, 1500), c1=(560, 1480)), life="dust",
         actors=[A("sauer", 1050, 2160, 0.8, expr="angry", pose="point", flip=True),
                 A("fors", 600, 2200, 0.78, expr=[(0, "shock"), (0.5, "grief")], pose="slump", move=(-320, 0))]),
    # 13 urologist
    dict(line=13, set="clinic", frac=1, cam=dict(z=(0.95, 1.1), c0=(760, 1550), c1=(740, 1500)), life="dust",
         actors=[A("fors_old", 760, 2200, 0.8, expr=[(0, "grief"), (0.6, "neutral")], pose="slump")]),
    # 14 Nobel
    dict(line=14, set="ny", frac=0.8, cam=wide(750, 1520, 0.9, 1.0), life="dust",
         actors=[A("ny1", 480, 2180, 0.78, expr=[(0, "neutral"), (0.5, "joy")], pose="point"),
                 A("ny2", 1040, 2180, 0.78, expr="joy", pose="arms_up", flip=True)]),
    dict(line=14, set="study", frac=0.8, cam=dict(z=(1.8, 2.1), c0=(760, 1460), c1=(760, 1440)),
         props=medal(760, 1460, 140, 598)),
    dict(line=14, set="clinic", frac=0.9, cam=close(760, 2200, 0.8, 1.7),
         actors=[A("fors_old", 760, 2200, 0.8, expr=[(0, "shock"), (0.4, "joy")], pose="arms_up", nod=1)]),
    # 15 closing
    dict(line=15, set="theatre", frac=1, cam=dict(z=(1.2, 1.55), c0=(760, 1560), c1=(720, 1500)), life="dust",
         props=arm_insert(750, 1520, 440)),
]

EPISODE = dict(
    id="h002-forssmann",
    title="He Pushed a Tube Into His Own Heart, and Got Pushed Out",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="theatre", word="HEART", color="#ff3b4a", z=1.55, c=(760, 1330), word_y=60,
                   actors=[A("fors", 760, 2200, 0.82, expr="shock", pose="hold")],
                   props=held_tube(760, 2200, 0.82, 599)),
)
