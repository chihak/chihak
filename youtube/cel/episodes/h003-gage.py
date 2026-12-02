"""h003: Phineas Gage — the railway foreman who survived an iron rod through his skull (1848), and the recovery
the textbooks left out.

Facts checked against:
  - Encyclopaedia Britannica, "Phineas Gage" (accident on the afternoon of 13 September 1848 near Cavendish, Vermont;
    skull and tamping iron at Harvard's Warren Anatomical Museum): https://www.britannica.com/print/article/1940849
  - Harvard Countway Library / Warren Anatomical Museum FAQ (13-pound tamping iron; Rutland & Burlington Railroad; seizures
    from February 1860, death 21 May 1860; exhumed 1867, skull and iron to Harlow; donated to the museum 1868):
    https://asklib.hms.harvard.edu/faq/153359
  - Harlow JM. Passage of an iron rod through the head. Boston Med Surg J 1848;39:389-393. Reprinted J Neuropsychiatry
    Clin Neurosci 1999;11(2), https://neuro.psychiatryonline.org/doi/10.1176/jnp.11.2.280
  - Harlow JM. Recovery from the passage of an iron bar through the head. Publ Mass Med Soc 1868;2:327-347
    ("his friends and acquaintances said he was 'no longer Gage'"; Chile with a man starting a coach line at Valparaíso).
  - Macmillan M, Lena ML. Rehabilitating Phineas Gage. Neuropsychol Rehabil 2010;20(5):641-658,
    doi:10.1080/09602011003760527 (stagecoach driver in Chile c.1852-1859, Valparaíso-Santiago route, coach and six
    horses; "social recovery"; popular accounts exaggerate a permanent personality change).
  - Macmillan M, Kihlstrom JF (2019 encyclopedia entry, Berkeley PDF); BPS Research Digest "What the textbooks don't
    tell you about Phineas Gage"; NPR (2017) "Why brain scientists are still obsessed with the curious case of
    Phineas Gage"; Vermont Historical Society marker (rod 3 ft 7 in, 1 1/4 in across, about 13 1/4 lb).
Key facts used: born July 1823 (25 at the accident); foreman of a blasting crew cutting the railway bed; the iron
tamped powder in drilled holes; a spark set off the charge; the rod entered under the left cheekbone, passed behind
the left eye and out of the top of the skull, landing well behind him; he spoke within minutes and rode sitting
upright in an ox cart to his lodgings in Cavendish; treated by Dr Edward Williams and Dr John Martyn Harlow (weeks of
infection); blind in the left eye; Harlow (1868) records friends saying he was "no longer Gage"; c.1852-1859 driving
stagecoaches in Chile (dates vary slightly between Harlow and Macmillan, so the script says "about seven years");
died 21 May 1860 in/near San Francisco after epileptic seizures, aged 36; skull and iron at Harvard.
Respect: no wound is drawn. The rod is shown flying, and the path is shown on a parchment skull diagram only.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, outdoor, PALETTES, rails, tamping_iron, spark_burst, speed_lines, boulder, powder_flask, oxcart,
                  horse, stagecoach, skull_diagram, display_case, bed, table, candle, bottle, basin, letters)
from kit import blob, ink, ellipse_pts, rect_pts, glint, ticks, dots, poly, INK

CAST = {
    # lead: square-jawed young foreman, dark curly mop, wide straw hat with a red band, red plaid flannel shirt,
    # mustard waistcoat. Recognisable feature: the huge straw brim.
    "gage": C(seed=41, build="normal", head_w=1.06, head_h=1.0, jaw=0.85, hair="mop", hair_color="#3a2418", nose="bulb",
              nose_size=0.95, age=0.15, hat="brim", hat_color="#e9c46a", hat_band="#c0392b", coat="#d2a43a", coat_dark="#9c7424",
              shirt="#d9523f", pattern="plaid", pattern_color="#5a1a1a", collar="none", trousers="#34405e",
              skin="#f2a383", skin_dark="#c87459", skin_light="#ffc7aa"),
    "gage_band": C(seed=41, build="normal", head_w=1.06, head_h=1.0, jaw=0.85, hair="mop", hair_color="#3a2418", nose="bulb",
                   nose_size=0.95, age=0.15, hat="bandage", coat="#d2a43a", coat_dark="#9c7424", shirt="#d9523f", pattern="plaid",
                   pattern_color="#5a1a1a", collar="none", trousers="#34405e", skin="#eea083", skin_dark="#c87459", skin_light="#ffc7aa"),
    # Gage in Chile: same face, sun-darkened, black hat, stubble, teal driver's coat with a yellow scarf
    "gage_chile": C(seed=41, build="normal", head_w=1.06, head_h=1.0, jaw=0.85, hair="mop", hair_color="#3a2418", nose="bulb",
                    nose_size=0.95, age=0.35, facial="stubble", hat="brim", hat_color="#1d1a22", hat_band="#e8b83a", coat="#1f7a78",
                    coat_dark="#14524f", shirt="#f4ecd8", collar="cravat", collar_color="#f2c230", trousers="#3a2c26",
                    skin="#d98a68", skin_dark="#a95f45", skin_light="#f0aa86"),
    # Dr John Harlow: tall and thin, egg-dome head, hooked nose, mutton-chop sideburns, black frock coat, green cravat
    "harlow": C(seed=42, build="thin", head_h=1.25, head_w=0.9, jaw=0.35, hair="sides", hair_color="#6b4a2e", facial="sideburns",
                nose="hook", nose_size=1.35, age=0.45, coat="#2a2433", coat_dark="#17131d", collar_color="#2f8f5b", trousers="#2a2433",
                skin="#f0b090", skin_dark="#c47e62"),
    # blasting crew: a huge ginger-bearded driller in a flat cap, and a short bald man with a big mustache
    "crew1": C(seed=43, build="huge", head_w=1.25, jaw=0.7, hair="sides", hair_color="#c0562a", facial="beard", facial_color="#c0562a",
               nose="bulb", nose_size=1.4, age=0.4, hat="cap", hat_color="#3b4a8b", coat="#4a6fa8", coat_dark="#30507e", collar="none",
               shirt="#efe2c4", trousers="#3a2c26", skin="#f0a07c", skin_dark="#c06a50"),
    "crew2": C(seed=44, build="short", head_w=1.12, jaw=0.4, hair="bald", facial="big_mustache", facial_color="#2a1c14", nose="long",
               nose_size=1.25, age=0.55, coat="#7a3a5a", coat_dark="#55263f", collar="apron", trousers="#2c3a33",
               skin="#e58c70", skin_dark="#b35e48"),
    # coach passenger in Chile: woman with long black hair and a lilac shawl
    "pass": C(seed=45, build="short", head_w=1.0, head_h=1.05, jaw=0.2, hair="long", hair_color="#120c0a", nose="long", nose_size=0.8,
              age=0.25, coat="#9a6ac0", coat_dark="#6e4890", collar="none", shirt="#f4e2c8", skin="#c98a64", skin_dark="#9a6046",
              skin_light="#e8a882"),
    # modern museum visitor (anonymous, invented): tall, ginger mop, green jacket
    "visitor": C(seed=46, build="thin", head_w=0.95, head_h=1.1, jaw=0.3, hair="slick", hair_color="#d07a2a", nose="bulb", nose_size=1.1,
                 age=0.2, coat="#3f8f4a", coat_dark="#2a6234", collar="none", shirt="#f4ecd8", trousers="#2b3f8f",
                 skin="#f3b393", skin_dark="#cf8467"),
}

# --- sets ------------------------------------------------------------------
QP = PALETTES["quarry"]
VP = PALETTES["vermont"]
AP = PALETTES["andes"]


def cut():
    """Railway rock cut, late afternoon: steep plum walls, rails, a boulder with a drilled hole."""
    mid = rails(1700, 600) + boulder(1180, 1640, 190, 120, QP, 601, hole=True) + powder_flask(330, 1720, 602)
    return outdoor("quarry", 603, horizon=1250, ridges=2, rock_walls=True, sun=(760, 520), extras_mid=mid)


def cut_close():
    """Tighter set-up in the cut: the boulder with the drill hole front and centre."""
    mid = boulder(760, 1560, 330, 190, QP, 610, hole=True)
    return outdoor("quarry", 611, horizon=1200, ridges=2, rock_walls=True, sun=(1100, 420), extras_mid=mid)


def valley():
    """Cavendish road: autumn hills, a few orange trees, the village in the distance."""
    back = ""
    for i, (tx, ty) in enumerate(((180, 1180), (420, 1210), (1160, 1190), (1340, 1220))):
        back += ink([(tx, ty), (tx + 4, ty + 140)], 16, 620 + i, "#4a2a1a", taper=False)
        back += blob(ellipse_pts(tx, ty - 40, 110, 120, 14, 625 + i, 0.2), "#d9642a" if i % 2 else "#e89a2a", 5, 630 + i)
    for i in range(4):
        hx = 560 + i * 120
        back += blob(rect_pts(hx, 1130, 100, 110, 1), "#f4ead2", 4, 640 + i)
        back += blob([(hx - 14, 1134), (hx + 50, 1080), (hx + 114, 1134)], "#8a2a2a", 4, 645 + i)
    back += blob(rect_pts(818, 990, 30, 140, 1), "#f4ead2", 3, 650) + blob([(808, 995), (833, 930), (858, 995)], "#8a2a2a", 3, 651)
    return outdoor("vermont", 652, horizon=1250, ridges=3, sun=(1180, 360), extras_back=back)


def lodging():
    """Gage's room at the inn, night: bed, candle, basin."""
    p = PALETTES["night"]
    stuff = bed(160, 1520, p, 660, blanket="#b8324a") + table(1000, 1600, 340, p, 661, top="#7d3f39") \
        + candle(1080, 1590, 662) + basin(1240, 1560, 663) + bottle(1150, 1450, 664, glass="#c9a46a")
    return interior("night", 665, windows=((980, 380, 300, 420),), night=True, extras_mid=stuff)


def study():
    """Harlow's study (day): desk with letters and a notebook."""
    p = PALETTES["interior"]
    stuff = table(200, 1640, 1100, p, 670, top="#5a3424") + letters(760, 1600, 3, 671) + candle(1180, 1630, 672)
    return interior("interior", 673, windows=((180, 300, 300, 480),), extras_mid=stuff)


def andes():
    return outdoor("andes", 680, horizon=1300, ridges=3, sun=(300, 360))


def sf_room():
    p = PALETTES["day"]
    stuff = bed(860, 1560, p, 690, blanket="#2b3f8f") + table(140, 1620, 360, p, 691, top="#b0603e") + bottle(300, 1470, 692)
    return interior("day", 693, windows=((260, 320, 300, 440),), extras_mid=stuff)


def museum():
    inner = skull_diagram(760, 900, 170, 700, path=False, paper=False) + tamping_iron(1000, 1260, 1040, 560, 701, w=26)
    stuff = display_case(480, 520, 600, 780, 702, inner=inner)
    return interior("museum", 703, windows=(), doors=((90, 640, 260, 700, False),), extras_back=stuff)


SETS = dict(cut=cut, cutc=cut_close, valley=valley, lodging=lodging, study=study, andes=andes, sf=sf_room, museum=museum)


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


def flying_rod(x, y, seed):
    """The rod streaking up out of frame, point first, with speed lines and a blast star below."""
    return speed_lines(x - 220, y + 520, x - 30, y + 60, 9, seed, 50) + tamping_iron(x - 120, y + 300, x + 60, y - 220, seed + 20, w=26)


def coach_team(x, y, seed, phase=0.0):
    """Stagecoach with two of its six horses drawn in front (the rest are off-frame left)."""
    return horse(x - 900, y, seed + 1, coat="#5a3020", s=0.95, phase=phase) + horse(x - 640, y, seed + 2, coat="#8a5a34", s=0.95, phase=phase + 1.3) \
        + ink([(x - 500, y - 420), (x - 780, y - 360), (x - 1000, y - 330)], 4, seed + 3, "#2a1c14") + stagecoach(x, y, seed + 10)


LINES = [
    "Vermont, 1848. An iron rod has just shot clean through a man's head.",
    "And he is sitting up. Talking.",
    "Phineas Gage is twenty-five, foreman of a railway blasting crew.",
    "His job: tamp gunpowder into rock with a heavy iron rod.",
    "A spark. The powder blows. The rod enters under his left cheekbone and exits through the top of his skull.",
    "Minutes later, he rides into town, sitting upright in an ox cart.",
    "Doctor John Harlow treats him for weeks. Gage lives, blind in his left eye.",
    "Years later, Harlow writes that his friends said he was no longer Gage.",
    "Impatient. Rude. Textbooks made him the man who lost his personality.",
    "But historians found the rest of the story.",
    "In Chile, for about seven years, he drives a six-horse stagecoach on mountain roads.",
    "That takes planning, patience and self-control.",
    "Seizures end his life in San Francisco in 1860. He is thirty-six.",
    "His skull and the rod now sit side by side at Harvard.",
    "A brain can be badly broken, and still find a way back.",
]

GX, GY, GS = 760, 2180, 0.8   # Gage standing, mid stage

SHOTS = [
    # 0 hook: blast in the cut, the rod streaking skyward, crew recoiling
    dict(line=0, set="cut", frac=0.55, cam=dict(z=(1.0, 1.22), c0=(760, 1300), c1=(780, 1120)), life="dust",
         props=spark_burst(740, 1480, 260, 800) + flying_rod(860, 820, 810)),
    dict(line=0, set="cut", frac=1.0, cam=dict(z=(0.92, 1.02), c0=(760, 1480), c1=(720, 1450)), life="dust",
         actors=[A("crew1", 330, 2200, 0.78, expr=[(0, "shock"), (0.5, "fear")], pose="arms_up", shake=4),
                 A("crew2", 1180, 2200, 0.7, expr=[(0, "fear"), (0.45, "shock")], pose="arms_up", flip=True, shake=3)],
         props=spark_burst(760, 1640, 170, 801) + speed_lines(760, 1500, 820, 300, 7, 812, 40)),
    # 1 sitting up, talking (seated behind a boulder)
    dict(line=1, set="cutc", frac=1, cam=dict(z=(1.2, 1.3), c0=(740, 1640), c1=(780, 1600)), life="dust",
         actors=[A("gage", 760, 2240, 0.82, expr=[(0, "shock"), (0.55, "smug")], pose="point", nod=1, behind_props=True)],
         props=boulder(760, 2060, 460, 200, QP, 820)),
    # 2 who: wide intro, crew either side
    dict(line=2, set="cut", frac=1, cam=wide(760, 1500, 0.9, 1.0), life="dust",
         actors=[A("crew1", 330, 2200, 0.74, expr="neutral", pose="hold"),
                 A("gage", GX, GY, GS, expr=[(0, "neutral"), (0.4, "joy")], pose="point"),
                 A("crew2", 1180, 2200, 0.68, expr=[(0, "neutral"), (0.5, "joy")], pose="stand", flip=True)]),
    dict(line=2, set="cut", frac=0.6, cam=close(GX, GY, GS, 1.75),
         actors=[A("gage", GX, GY, GS, expr=[(0, "joy"), (0.5, "smug")], pose="stand")]),
    # 3 the job: rod insert at the hole, then Gage tamping
    dict(line=3, set="cutc", frac=0.5, cam=dict(z=(1.9, 2.2), c0=(700, 1430), c1=(700, 1400)), life="dust",
         props=powder_flask(480, 1530, 830) + tamping_iron(700, 900, 690, 1440, 831, w=30) + glint(690, 1440, 22)),
    dict(line=3, set="cut", frac=1, cam=dict(z=(1.15, 1.3), c0=(900, 1550), c1=(860, 1500)), life="dust",
         actors=[A("gage", 900, 2200, 0.8, expr=[(0, "neutral"), (0.6, "smug")], pose="hold", flip=True, nod=1, behind_props=True),
                 A("crew2", 420, 2200, 0.7, expr=[(0, "neutral"), (0.5, "fear")], pose="stand")],
         props=tamping_iron(960, 1560, 900, 2190, 832, w=24)),
    # 4 spark, blow, path on the skull diagram
    dict(line=4, set="cutc", frac=0.4, cam=dict(z=(2.2, 2.6), c0=(700, 1400), c1=(700, 1380)), life="dust",
         props=spark_burst(690, 1430, 160, 840, color="#ffe066")),
    dict(line=4, set="cut", frac=0.65, cam=close(760, 2200, 0.74, 1.7),
         actors=[A("crew1", 760, 2200, 0.74, expr=[(0, "shock"), (0.4, "fear")], pose="arms_up", shake=5)]),
    dict(line=4, set="study", frac=1, cam=dict(z=(1.55, 1.8), c0=(760, 1180), c1=(760, 1120)), life="dust",
         props=skull_diagram(760, 1150, 300, 850)),
    # 5 ox cart into town
    dict(line=5, set="valley", frac=1, cam=dict(z=(0.92, 1.02), c0=(620, 1600), c1=(880, 1580)), life="dust",
         actors=[A("gage", 900, 1960, 0.66, expr=[(0, "neutral"), (0.5, "smug")], pose="stand", behind_props=True),
                 A("crew2", 1300, 2240, 0.66, expr=[(0, "shock"), (0.6, "fear")], pose="point", flip=True)],
         props=oxcart(920, 2120, 860, VP)),
    dict(line=5, set="valley", frac=0.6, cam=close(900, 1960, 0.66, 1.9),
         actors=[A("gage", 900, 1960, 0.66, expr=[(0, "smug"), (0.5, "joy")], pose="point", behind_props=True, nod=1)],
         props=oxcart(920, 2120, 860, VP, ox=False)),
    # 6 Harlow treats him; bandaged head; blind in the left eye
    dict(line=6, set="lodging", frac=0.7, cam=wide(760, 1520, 0.92, 1.02), life="dust",
         actors=[A("harlow", 1060, 2200, 0.82, expr=[(0, "neutral"), (0.5, "angry")], pose="hold", flip=True),
                 A("gage_band", 520, 2200, 0.76, expr=[(0, "grief"), (0.6, "neutral")], pose="slump")]),
    dict(line=6, set="lodging", frac=1, cam=close(520, 2200, 0.76, 1.8),
         actors=[A("gage_band", 520, 2200, 0.76, expr=[(0, "neutral"), (0.4, "blink"), (0.5, "neutral"), (0.75, "joy")], pose="stand")]),
    # 7 Harlow writes "no longer Gage"
    dict(line=7, set="study", frac=0.5, cam=dict(z=(1.7, 1.95), c0=(760, 1560), c1=(780, 1540)), life="dust",
         props=letters(760, 1580, 4, 870)),
    dict(line=7, set="study", frac=1, cam=close(700, 2200, 0.8, 1.6, dx=-20), life="dust",
         actors=[A("harlow", 700, 2200, 0.8, expr=[(0, "neutral"), (0.55, "grief")], pose="hold")]),
    # 8 impatient, rude, restless
    dict(line=8, set="cut", frac=0.5, cam=close(GX, GY, GS, 1.8),
         actors=[A("gage_band", GX, GY, GS, expr=[(0, "angry")], pose="point", shake=3)]),
    dict(line=8, set="cut", frac=1, cam=dict(z=(0.95, 1.08), c0=(700, 1500), c1=(800, 1480)), life="dust",
         actors=[A("gage_band", 600, 2200, 0.8, expr=[(0, "angry"), (0.5, "smug")], pose="arms_up", shake=2),
                 A("crew1", 1130, 2200, 0.74, expr=[(0, "shock"), (0.6, "angry")], pose="stand", flip=True)]),
    # 9 historians dig up the rest
    dict(line=9, set="study", frac=1, cam=dict(z=(1.2, 1.45), c0=(760, 1580), c1=(720, 1540)), life="dust",
         props=letters(760, 1580, 5, 880) + skull_diagram(980, 1400, 110, 881, path=True)),
    # 10 Chile, stagecoach
    dict(line=10, set="andes", frac=0.6, cam=dict(z=(0.9, 0.98), c0=(620, 1600), c1=(900, 1560)), life="dust",
         actors=[A("gage_chile", 860, 1780, 0.5, expr=[(0, "neutral"), (0.5, "joy")], pose="hold", flip=True, behind_props=True)],
         props=coach_team(1260, 2140, 890)),
    dict(line=10, set="andes", frac=1, cam=close(760, 2200, 0.82, 1.65, dx=30), life="dust",
         actors=[A("gage_chile", 760, 2200, 0.82, expr=[(0, "smug"), (0.5, "joy")], pose="hold", nod=1)]),
    # 11 planning, patience, self-control: passenger reaction
    dict(line=11, set="andes", frac=0.55, cam=close(500, 2200, 0.72, 1.75),
         actors=[A("pass", 500, 2200, 0.72, expr=[(0, "fear"), (0.5, "joy")], pose="stand")]),
    dict(line=11, set="andes", frac=1, cam=dict(z=(0.98, 1.1), c0=(760, 1520), c1=(740, 1480)), life="dust",
         actors=[A("pass", 1080, 2200, 0.7, expr="joy", pose="hold", flip=True),
                 A("gage_chile", 560, 2200, 0.8, expr=[(0, "neutral"), (0.4, "smug")], pose="point")]),
    # 12 seizures, San Francisco 1860
    dict(line=12, set="sf", frac=1, cam=dict(z=(1.0, 1.15), c0=(760, 1560), c1=(800, 1520)), life="dust",
         actors=[A("gage_chile", 560, 2200, 0.78, expr=[(0, "grief"), (0.6, "blink")], pose="slump")]),
    # 13 museum: case insert, then visitor reaction
    dict(line=13, set="museum", frac=0.55, cam=dict(z=(1.6, 1.85), c0=(780, 900), c1=(780, 880)), back_depth=1.0, life="dust"),
    dict(line=13, set="museum", frac=1, cam=dict(z=(0.95, 1.05), c0=(760, 1380), c1=(760, 1340)), back_depth=1.0, life="dust",
         actors=[A("visitor", 1080, 2220, 0.72, expr=[(0, "neutral"), (0.4, "shock")], pose="arms_up", flip=True)]),
    # 14 closing: Gage on the coach box, sunset, smiling
    dict(line=14, set="andes", frac=0.55, cam=close(760, 2200, 0.82, 1.7),
         actors=[A("gage_chile", 760, 2200, 0.82, expr=[(0, "neutral"), (0.45, "joy")], pose="arms_up")]),
    dict(line=14, set="andes", frac=1, cam=dict(z=(1.0, 0.9), c0=(700, 1600), c1=(760, 1500)), life="dust",
         actors=[A("gage_chile", 860, 1780, 0.5, expr="joy", pose="point", flip=True, behind_props=True)],
         props=coach_team(1260, 2140, 895, phase=0.8)),
]

EPISODE = dict(
    id="h003-gage",
    title="How a Man Survived an Iron Rod Through His Skull",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="cut", word="SURVIVED", color="#36e0ff", z=1.6, c=(760, 1330), word_y=60,
                   actors=[A("gage", 760, 2200, 0.82, expr="shock", pose="arms_up")],
                   props=speed_lines(920, 1350, 1010, 900, 7, 898, 40) + tamping_iron(960, 1240, 1060, 780, 899, w=30)),
)
