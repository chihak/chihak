"""h005: Barry Marshall drinks a broth of Helicobacter pylori to prove a bacterium inflames the stomach (Perth, 1984).

Stream A ("Medical History in 60 Seconds").

Facts checked against:
  - Marshall BJ, Armstrong JA, McGechie DB, Glancy RJ. Attempt to fulfil Koch's postulates for pyloric Campylobacter.
    Med J Aust 1985;142(8):436-439. doi:10.5694/j.1326-5377.1985.tb113443.x (PMID 3982345): a volunteer with normal
    gastric mucosa swallowed the organism; a mild illness lasting 14 days; histologically proven gastritis on the
    tenth day.
  - Nobel Prize in Physiology or Medicine 2005, Barry J. Marshall and J. Robin Warren, "for their discovery of the
    bacterium Helicobacter pylori and its role in gastritis and peptic ulcer disease"; presentation speech
    (Easter 1982: culture plates left in the incubator over the holiday grew colonies):
    https://www.nobelprize.org/prizes/medicine/2005/summary/
  - Lasker Foundation, "Gut feeling": https://laskerfoundation.org/gut-feeling/ (July 1984, 32-year-old doctor at
    Fremantle Hospital; Warren, pathologist at Royal Perth Hospital, saw the spiral bacterium in inflamed stomach
    biopsies; the bacterium would not grow in guinea pigs, rabbits, mice or piglets; Marshall did not clear the
    experiment with hospital superiors or tell his wife; putrid breath and morning vomiting; no ulcer developed;
    antibiotics taken to clear any remaining infection).
  - The Scientist, "Testing the most curious subject -- oneself": https://www.the-scientist.com/testing-the-most-curious-subject----oneself-58213
  - Scientific American guest blog, "When scientists experiment on themselves: H. pylori and ulcers":
    https://www.scientificamerican.com/blog/guest-blog/when-scientists-experiment-on-themselves-h-pylori-and-ulcers/
  - Van der Weyden MB, Armstrong RM, Gregory AT. The 2005 Nobel Prize in physiology or medicine.
    Med J Aust 2005;183(11):612-614: https://www.mja.com.au/journal/2005/183/11/2005-nobel-prize-physiology-or-medicine
Wording care: he got gastritis, NOT an ulcer, and the script says so. Sources differ on the day vomiting began
(roughly day 5-8), so the script says "within days". The day-10 endoscopy and the 14-day illness come from the 1985
paper. Marshall and Warren are public figures who told this story themselves; they are drawn as respectful
caricatures. His wife is mentioned only as not told (his own account) and is not drawn or named. The endoscopist
and the two sceptical doctors are invented, generic figures.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, PALETTES, table, lamp, bottle, door, basin, bed, medal, journal, speed_lines, spark_burst,
                  spiral_bug, broth_glass, petri_dish, microscope, scope_view, stomach_diagram, alarm_clock, scope_monitor,
                  animal_cage, stink_lines, catheter)
from kit import blob, ink, ellipse_pts, rect_pts, glint, ticks, dots, poly, dash_rows, INK

CAST = {
    # lead: young Marshall. Recognisable feature: big round glasses under a brown mop of hair.
    "marsh": C(seed=61, build="normal", head_w=1.08, head_h=1.02, jaw=0.4, lump=0.05, hair="mop", hair_color="#5a3418",
               glasses="round", nose="bulb", nose_size=1.15, age=0.25, coat="#f4efe2", coat_dark="#c2b8a0", shirt="#9fd0f0",
               collar="cravat", collar_color="#e0752a", trousers="#5a4030",
               skin="#f2a882", skin_dark="#c87a5a", skin_light="#ffc8a8"),
    # Marshall in 2005, older, greying, in a dinner suit
    "marsh_old": C(seed=62, build="normal", head_w=1.1, head_h=1.02, jaw=0.5, hair="sides", hair_color="#c8c0b4",
                   glasses="round", nose="bulb", nose_size=1.2, age=0.6, coat="#1d1f3a", coat_dark="#12142a", shirt="#f8f4ea",
                   collar="cravat", collar_color="#1d1a22", trousers="#1d1f3a",
                   skin="#f0a07a", skin_dark="#c47052", skin_light="#ffc0a0"),
    # Robin Warren, pathologist: tall and thin, tall head, grey side hair, grey mustache, hooked nose, maroon cardigan
    "warren": C(seed=63, build="thin", head_w=0.9, head_h=1.2, jaw=0.3, hair="sides", hair_color="#a8a090", facial="mustache",
                facial_color="#b8b0a0", nose="hook", nose_size=1.2, age=0.55, coat="#8a2a3a", coat_dark="#5e1a28", shirt="#efe6c8",
                collar="cravat", collar_color="#2a6a5a", trousers="#3a3a4a",
                skin="#eaa07c", skin_dark="#bb6f52", skin_light="#ffbe9c"),
    "warren_old": C(seed=64, build="thin", head_w=0.9, head_h=1.2, jaw=0.3, hair="sides", hair_color="#ece8e0", facial="mustache",
                    facial_color="#f0ece4", nose="hook", nose_size=1.25, age=0.8, coat="#1d1f3a", coat_dark="#12142a",
                    shirt="#f8f4ea", collar="cravat", collar_color="#1d1a22", trousers="#1d1f3a",
                    skin="#e8987a", skin_dark="#b86a50", skin_light="#ffb898"),
    # invented sceptic 1: huge, dark side hair, long nose, navy three-piece, gold tie
    "doc1": C(seed=65, build="huge", head_w=1.25, head_h=0.95, jaw=0.8, hair="sides", facial="none",
              hair_color="#3a2418", nose="long", nose_size=1.35, age=0.7, coat="#2a3470", coat_dark="#1a2250",
              shirt="#f4ecd8", collar="cravat", collar_color="#c8a030", trousers="#2a3470",
              skin="#e88a70", skin_dark="#b85e4a", skin_light="#ffb090"),
    # invented sceptic 2: short, black beard, huge bulb nose, olive suit, red tie
    "doc2": C(seed=66, build="short", head_w=1.15, head_h=1.0, jaw=0.6, hair="sides", hair_color="#1d1410", facial="beard",
              facial_color="#1d1410", nose="bulb", nose_size=1.55, age=0.5, coat="#6a7a3a", coat_dark="#4a5626",
              shirt="#f0e8d0", collar="cravat", collar_color="#c0392b", trousers="#3a3020",
              skin="#c88a62", skin_dark="#98603e", skin_light="#e8aa80"),
    # invented endoscopist: long auburn hair under a teal theatre cap, teal gown
    "endo": C(seed=67, build="normal", head_w=0.95, head_h=1.08, jaw=0.2, hair="long", hair_color="#a8401e", hat="bonnet",
              hat_color="#3aa09a", nose="long", nose_size=0.85, age=0.3, coat="#3a9a8a", coat_dark="#26706a", collar="gown",
              trousers="#26706a", skin="#f6b898", skin_dark="#cc8a6c", skin_light="#ffd4ba"),
}

PP = PALETTES["perth"]
HP = PALETTES["patho"]
DP = PALETTES["dawn"]
EP = PALETTES["endo"]
LP = PALETTES["hall"]
GP = PALETTES["gala"]


# --- episode-local props ------------------------------------------------------
def drink_glass(x, y, s, seed, fill=0.6, flip=False):
    """Glass held to the mouth by an actor in the 'drink' pose at (x, y, s)."""
    f = -1 if flip else 1
    return broth_glass(x + f * 100 * s, y - 850 * s, 190 * s, seed, fill=fill, tilt=-0.6 * f)


def held_glass(x, y, s, seed, fill=0.85):
    """Glass held in both hands by an actor in the 'hold' pose."""
    return broth_glass(x, y - 470 * s, 200 * s, seed, fill=fill)


def held_pills(x, y, s, seed):
    return bottle(x, y - 640 * s, seed, glass="#e8a03a") + blob(rect_pts(x - 30, y - 640 * s + 40, 60, 50, 1), "#f6f0dc", 3, seed + 9)


def bench(y=1800, top="#7a3f22", face="#5a2e18"):
    """Lab bench across the bottom of the frame (in front of the actors' legs)."""
    out = blob([(-60, y), (1560, y - 12), (1570, y + 60), (-70, y + 70)], top, 6, 1100)
    out += blob(rect_pts(-60, y + 60, 1640, 700, 1), face, 6, 1101)
    out += ticks(0, y + 100, 1500, y + 600, 26, 1102, 22, 2.0, INK, angle=0.05, opacity=0.3)
    return out


def bench_stuff(y=1800):
    return petri_dish(300, y - 20, 90, 1110) + petri_dish(520, y - 10, 80, 1111, colonies=7) + bottle(1240, y - 150, 1112, glass="#9ec7b4") \
        + broth_glass(1060, y - 6, 150, 1113, fill=0.0, bugs=False)


def big_glass(seed, fill=0.85):
    """Insert: the glass on the bench, huge, with a magnified bug floating beside it."""
    out = blob([(-60, 1680), (1560, 1670), (1570, 2400), (-70, 2400)], "#7a3f22", 6, seed)
    out += broth_glass(760, 1700, 620, seed + 1, fill=fill)
    out += blob(ellipse_pts(1170, 1050, 190, 190, 20, seed + 2), "#fff6dc", 7, seed + 3, opacity=0.9)
    out += spiral_bug(1170, 1050, 260, seed + 4, angle=0.4, color="#4a9a3a")
    out += ink([(1030, 1180), (900, 1330)], 12, seed + 5, INK, taper=False)
    return out


def calendar(x, y, w, seed, day=10):
    """Desk calendar with the day circled in red."""
    out = blob(rect_pts(x, y, w, w * 1.05, 2), "#f6f0dc", 5, seed)
    out += blob(rect_pts(x, y, w, w * 0.22, 1), "#d43a4a", 4, seed + 1)
    for r_ in range(4):
        for c_ in range(5):
            cx_, cy_ = x + w * (0.14 + c_ * 0.18), y + w * (0.36 + r_ * 0.17)
            out += blob(rect_pts(cx_ - 8, cy_ - 8, 16, 16, 1), "#3a3a4a", 0, seed + 2 + r_ * 5 + c_, opacity=0.5)
    cx_, cy_ = x + w * (0.14 + 4 * 0.18), y + w * (0.36 + 1 * 0.17)
    out += ink([(cx_ - 30, cy_), (cx_, cy_ - 28), (cx_ + 30, cy_), (cx_, cy_ + 28), (cx_ - 34, cy_ - 4)], 7, seed + 40, "#d43a4a")
    return out


# --- sets ------------------------------------------------------------------
def lab():
    """Perth hospital lab, 1984: mustard walls, sunny window, shelves of reagent bottles, an incubator."""
    shelf = ink([(120, 760), (640, 756)], 14, 1200, PP["trim"], taper=False)
    for k in range(5):
        shelf += bottle(170 + k * 100, 610, 1201 + k, glass=("#9ec7b4", "#d6c38c", "#c9a46a", "#9ec7b4", "#e8a03a")[k])
    incub = blob(rect_pts(1080, 880, 320, 420, 2), "#d8dcd0", 6, 1210) + blob(rect_pts(1110, 910, 260, 300, 1), "#a8b8b0", 4, 1211) \
        + blob(ellipse_pts(1340, 1250, 16, 16, 8, 1212), "#e84a3a", 3, 1213) + glint(1140, 930, 12)
    return interior("perth", 1214, windows=((720, 300, 300, 400),), extras_back=shelf + incub)


def lab_wall():
    """Tighter lab wall for close-ups: a poster of the stomach and a shelf of bottles."""
    back = stomach_diagram(1120, 640, 150, 1220, inflamed=0.0, bugs=0)
    for k in range(4):
        back += bottle(220 + k * 110, 640, 1230 + k, glass=("#d6c38c", "#9ec7b4", "#e8a03a", "#c9a46a")[k])
    back += ink([(160, 800), (660, 796)], 14, 1235, PP["trim"], taper=False)
    return interior("perth", 1236, windows=(), extras_back=back)


def patho():
    """Royal Perth pathology lab: plum walls, a desk lamp's lime light, a microscope and slide boxes."""
    mid = table(240, 1600, 1020, HP, 1300, top="#6a3a2a") + microscope(560, 1600, 1.1, 1301) + lamp(980, 1180, 1302) \
        + blob(rect_pts(1000, 1500, 200, 100, 1), "#2a1438", 4, 1303) + dash_rows(1010, 1515, 1190, 1590, 3, 1304, 10, 8, 3.0, "#d8f08a", 0.7)
    return interior("patho", 1305, windows=((1080, 320, 280, 380),), extras_mid=mid)


def scope_wall():
    """Black field behind the microscope view insert."""
    return interior("patho", 1310, windows=(), extras_back=blob(rect_pts(0, 0, 1500, 2400, 1), "#1a0e22", 0, 1311))


def bathroom():
    """Home bathroom at dawn: blue tiles, peach window, pedestal basin, mirror, clock on the shelf."""
    tiles = "".join(ink([(0, 140 * i), (1500, 140 * i + 4)], 2.4, 1400 + i, INK, taper=False, opacity=0.25) for i in range(1, 10))
    tiles += "".join(ink([(140 * i, 0), (140 * i + 4, 1350)], 2.4, 1420 + i, INK, taper=False, opacity=0.2) for i in range(1, 11))
    mirror = blob(ellipse_pts(420, 760, 170, 210, 18, 1440), "#c8e4f0", 7, 1441) + ink([(330, 650), (400, 590)], 10, 1442, "#ffffff", opacity=0.7)
    shelf = ink([(980, 1060), (1340, 1056)], 14, 1443, DP["trim"], taper=False) + alarm_clock(1160, 960, 80, 1444)
    return interior("dawn", 1445, windows=((900, 300, 320, 400),), extras_back=tiles + mirror + shelf)


def clock_wall():
    """Insert background for the alarm clock."""
    tiles = "".join(ink([(0, 140 * i), (1500, 140 * i + 4)], 2.4, 1450 + i, INK, taper=False, opacity=0.25) for i in range(1, 10))
    return interior("dawn", 1460, windows=((180, 260, 300, 420),), extras_back=tiles)


def endo_room():
    """Endoscopy suite: salmon walls, a trolley bed and the scope's TV monitor."""
    mid = scope_monitor(1060, 620, 300, 1500) + calendar(220, 520, 220, 1501)
    return interior("endo", 1502, windows=(), doors=((140, 760, 260, 600, False),), extras_back=mid)


def hall():
    """Medical-conference hall: green walls, brass light, a lectern and a stomach poster."""
    back = stomach_diagram(1040, 560, 170, 1600, inflamed=0.0) + lamp(400, 520, 1601)
    benches = "".join(ink([(0, 1000 + i * 100), (1500, 1000 + i * 100)], 26, 1602 + i, "#3a1a1a", taper=False) for i in range(3))
    return interior("hall", 1605, windows=(), doors=((120, 640, 260, 700, False),), extras_back=back + benches)


def gala():
    """Prize-ceremony stage: royal-blue curtains, gold light, red carpet."""
    back = ""
    for k in range(7):
        x0 = k * 220 - 40
        back += blob([(x0, 0), (x0 + 220, 0), (x0 + 200, 1360), (x0 + 20, 1360)], "#2a3890" if k % 2 else "#1d2870", 4, 1700 + k)
    back += blob(ellipse_pts(750, 520, 260, 260, 24, 1710), "#ffd86a", 0, 1711, opacity=0.35)
    back += dots(0, 0, 1500, 1300, 40, 1712, 4, "#ffe9a0", 0.8)
    return interior("gala", 1713, windows=(), extras_back=back)


def clinic():
    """Modern clinic: calm ward palette, desk with a pill packet and the stomach chart."""
    back = stomach_diagram(1080, 620, 150, 1800, inflamed=0.0)
    mid = table(200, 1640, 1080, PALETTES["ward"], 1801, top="#8b5a3c")
    return interior("ward", 1802, windows=((240, 320, 300, 420),), extras_back=back, extras_mid=mid)


SETS = dict(lab=lab, labwall=lab_wall, patho=patho, scopebg=scope_wall, bath=bathroom, clockbg=clock_wall, endo=endo_room,
            hall=hall, gala=gala, clinic=clinic)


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


LINES = [
    "A young doctor gulps down a glass of broth, swarming with stomach bacteria.",
    "On purpose. Perth, Australia, 1984.",
    "Barry Marshall is thirty-two. Every doctor knows ulcers come from stress and stomach acid.",
    "But pathologist Robin Warren keeps finding spiral bacteria in inflamed stomachs.",
    "Marshall is sure the bug is the cause. Almost nobody believes him.",
    "The bacteria won't take hold in lab animals, and he can't test it on patients.",
    "So he tests it on himself. He doesn't ask the hospital. He doesn't even tell his wife.",
    "Within days, he's vomiting every morning, and his breath is foul.",
    "On day ten, a scope down his throat finds his stomach inflamed, and full of the same bacteria.",
    "He never gets an ulcer. Antibiotics clear the infection.",
    "But he's shown the bug can inflame a healthy stomach, the first step towards an ulcer.",
    "Many doctors stay sceptical for years.",
    "In 2005, Marshall and Warren share the Nobel Prize.",
    "Today, most stomach ulcers can be cured with antibiotics, not a lifetime of antacids.",
]

MX, MY, MS = 760, 2220, 0.82      # Marshall standing, centre
WX, WY, WS = 760, 2240, 0.84      # Warren standing, centre

SHOTS = [
    # 0 hook: close on Marshall gulping, then the magnified glass insert
    dict(line=0, set="labwall", frac=0.55, cam=close(MX, MY, MS, 1.55, dx=20), life="dust",
         actors=[A("marsh", MX, MY, MS, expr=[(0, "blink"), (0.55, "shock")], pose="drink", tilt=0.04)],
         props=drink_glass(MX, MY, MS, 2000, fill=0.55) + speed_lines(560, 1300, 600, 1200, 3, 2001, 30)),
    dict(line=0, set="lab", frac=0.6, cam=dict(z=(1.0, 1.2), c0=(760, 1500), c1=(800, 1400)), life="dust",
         props=big_glass(2010)),
    # 1 on purpose: wide lab, Marshall slams the empty glass down, smug
    dict(line=1, set="lab", frac=1, cam=wide(760, 1520, 0.9, 1.0), life="dust",
         actors=[A("marsh", MX, MY, MS, expr=[(0, "shock"), (0.3, "smug"), (0.7, "joy")], pose=[(0, "drink"), (0.35, "point")], nod=1)],
         props=bench() + bench_stuff()),
    # 2 who + belief: close Marshall, then wide hall with two sceptics lecturing at the stomach poster
    dict(line=2, set="labwall", frac=0.4, cam=close(MX, MY, MS, 1.7, dx=-15), life="dust",
         actors=[A("marsh", MX, MY, MS, expr=[(0, "joy"), (0.6, "neutral")], pose="stand")]),
    dict(line=2, set="hall", frac=1, cam=dict(z=(0.92, 1.04), c0=(760, 1480), c1=(720, 1450)), back_depth=0.95, life="dust",
         actors=[A("doc1", 470, 2220, 0.8, expr=[(0, "neutral"), (0.5, "smug")], pose="point"),
                 A("doc2", 1120, 2230, 0.74, expr="smug", pose="hold", flip=True, nod=1)]),
    # 3 Warren: wide at the microscope, then the microscope view insert, then Warren close
    dict(line=3, set="patho", frac=0.45, cam=dict(z=(0.95, 1.08), c0=(700, 1520), c1=(760, 1480)), life="dust",
         actors=[A("warren", 980, WY, WS, expr=[(0, "neutral"), (0.5, "shock")], pose="point", flip=True)]),
    dict(line=3, set="scopebg", frac=0.75, cam=dict(z=(1.5, 1.75), c0=(760, 1200), c1=(780, 1180)), life="dust",
         props=scope_view(760, 1200, 380, 2020)),
    dict(line=3, set="patho", frac=1, cam=close(WX, WY, WS, 1.75, dx=15), life="dust",
         actors=[A("warren", WX, WY, WS, expr=[(0, "shock"), (0.5, "smug")], pose="stand", nod=1)]),
    # 4 Marshall sure; nobody believes: close pointing, then reaction: sceptics laughing
    dict(line=4, set="patho", frac=0.5, cam=dict(z=(1.0, 1.12), c0=(760, 1500), c1=(720, 1480)), life="dust",
         actors=[A("marsh", 520, MY, MS, expr=[(0, "neutral"), (0.4, "joy")], pose="point"),
                 A("warren", 1140, WY, 0.78, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", flip=True)]),
    dict(line=4, set="hall", frac=1, cam=dict(z=(1.15, 1.3), c0=(800, 1420), c1=(760, 1400)), life="dust",
         actors=[A("doc1", 560, 2220, 0.8, expr=[(0, "smug"), (0.4, "joy")], pose="arms_up", shake=3),
                 A("doc2", 1080, 2230, 0.74, expr="joy", pose="arms_up", flip=True, shake=4)]),
    # 5 animals and patients: cage insert, then Marshall grief close
    dict(line=5, set="lab", frac=0.55, cam=dict(z=(1.6, 1.8), c0=(760, 1620), c1=(720, 1600)), life="dust",
         props=bench(1880) + animal_cage(440, 1880, 560, 2030) + petri_dish(1180, 1860, 120, 2031, colonies=0)),
    dict(line=5, set="labwall", frac=1, cam=close(MX, MY, MS, 1.75, dx=20), life="dust",
         actors=[A("marsh", MX, MY, MS, expr=[(0, "grief"), (0.6, "neutral")], pose="slump")]),
    # 6 tests on himself: glass held up close, then wide sneaking past the closed door
    dict(line=6, set="lab", frac=0.45, cam=dict(z=(1.25, 1.4), c0=(760, 1560), c1=(760, 1520)), life="dust",
         actors=[A("marsh", MX, MY, MS, expr=[(0, "neutral"), (0.4, "smug")], pose="hold")],
         props=held_glass(MX, MY, MS, 2040) + bench(1950)),
    dict(line=6, set="hall", frac=1, cam=dict(z=(0.92, 1.0), c0=(600, 1500), c1=(900, 1480)), life="dust",
         actors=[A("marsh", 380, MY, MS, expr=[(0, "smug"), (0.6, "blink"), (0.7, "smug")], pose="hold", move=(700, 0))],
         props=""),
    # 7 sick at dawn: wide bathroom slumped over the basin, clock insert, close with foul breath
    dict(line=7, set="bath", frac=0.45, cam=wide(760, 1520, 0.92, 1.02), life="dust",
         actors=[A("marsh", 680, MY, MS, expr=[(0, "blink"), (0.4, "grief")], pose="slump", shake=3, tilt=0.05)],
         props=blob(rect_pts(1000, 1700, 80, 560, 1), "#e8eef0", 5, 2051) + basin(1040, 1620, 2050, liquid="#cfe0c8")),
    dict(line=7, set="clockbg", frac=0.65, cam=dict(z=(1.7, 1.95), c0=(760, 1180), c1=(760, 1160)), life="dust",
         props=alarm_clock(760, 1180, 260, 2052) + speed_lines(420, 900, 480, 840, 3, 2053, 40) + speed_lines(1100, 900, 1040, 840, 3, 2054, 40)),
    dict(line=7, set="bath", frac=1, cam=close(MX, MY, MS, 1.75, dx=-15), life="dust",
         actors=[A("marsh", MX, MY, MS, expr=[(0, "grief"), (0.5, "fear")], pose="stand", shake=2)],
         props=stink_lines(MX + 10, MY - 760 * MS, 220, 2055)),
    # 8 day ten: calendar insert, wide endoscopy room, monitor insert, reaction close of the endoscopist
    dict(line=8, set="endo", frac=0.3, cam=dict(z=(1.9, 2.1), c0=(330, 640), c1=(340, 630)), back_depth=1.0, life="dust"),
    dict(line=8, set="endo", frac=0.6, cam=dict(z=(0.92, 1.02), c0=(760, 1500), c1=(800, 1470)), back_depth=0.95, life="dust",
         actors=[A("marsh", 480, MY, MS, expr=[(0, "fear"), (0.5, "neutral")], pose="stand"),
                 A("endo", 1050, 2230, 0.8, expr=[(0, "neutral"), (0.6, "shock")], pose="hold", flip=True)],
         props=catheter([(1050, 2230 - 470 * 0.8), (940, 2230 - 420 * 0.8), (820, 2230 - 560 * 0.8), (700, 2230 - 760 * 0.8)], 2060,
                        color="#1d1a22", w=12)),
    dict(line=8, set="endo", frac=0.85, cam=dict(z=(1.75, 1.95), c0=(1210, 860), c1=(1220, 850)), back_depth=1.0, life="dust"),
    dict(line=8, set="endo", frac=1, cam=close(1000, 2230, 0.8, 1.7, dx=-15),
         actors=[A("endo", 1000, 2230, 0.8, expr=[(0, "shock"), (0.6, "joy")], pose="hold", flip=True)]),
    # 9 no ulcer; antibiotics: Marshall close with the pill bottle
    dict(line=9, set="labwall", frac=0.5, cam=close(MX, MY, MS, 1.6, dx=15), life="dust",
         actors=[A("marsh", MX, MY, MS, expr=[(0, "neutral"), (0.4, "joy")], pose="hold", nod=1)],
         props=held_pills(MX, MY, MS, 2070)),
    dict(line=9, set="lab", frac=1, cam=wide(760, 1520, 0.9, 1.0), life="dust",
         actors=[A("marsh", 560, MY, MS, expr="joy", pose="arms_up", shake=2),
                 A("warren", 1100, WY, 0.8, expr=[(0, "shock"), (0.5, "joy")], pose="stand", flip=True)],
         props=bench() + bench_stuff()),
    # 10 proof: stomach diagram insert (inflamed + bugs + arrow), then both cheering in the pathology lab
    dict(line=10, set="labwall", frac=0.6, cam=dict(z=(1.15, 1.35), c0=(760, 1100), c1=(760, 1060)), back_depth=1.0, life="dust",
         props=stomach_diagram(760, 1100, 330, 2080, inflamed=0.9, bugs=7, arrow=True)),
    dict(line=10, set="patho", frac=1, cam=close(WX, WY, WS, 1.65, dx=-20), life="dust",
         actors=[A("warren", WX, WY, WS, expr=[(0, "neutral"), (0.4, "joy")], pose="arms_up", nod=1)]),
    # 11 sceptical for years: wide hall, Marshall points, sceptics smug; then close on a sceptic
    dict(line=11, set="hall", frac=0.6, cam=dict(z=(0.92, 1.04), c0=(760, 1500), c1=(720, 1470)), life="dust",
         actors=[A("marsh", 420, MY, 0.78, expr=[(0, "joy"), (0.6, "angry")], pose="point"),
                 A("doc1", 1080, 2230, 0.8, expr="smug", pose="stand", flip=True)]),
    dict(line=11, set="hall", frac=1, cam=close(1080, 2230, 0.8, 1.7, dx=15), life="dust",
         actors=[A("doc1", 1080, 2230, 0.8, expr=[(0, "smug"), (0.6, "blink"), (0.7, "smug")], pose="stand", flip=True)]),
    # 12 Nobel: wide stage, then medal insert
    dict(line=12, set="gala", frac=0.65, cam=wide(760, 1480, 0.9, 1.02), life="embers",
         actors=[A("marsh_old", 500, MY, 0.8, expr=[(0, "shock"), (0.4, "joy")], pose="arms_up"),
                 A("warren_old", 1040, WY, 0.82, expr="joy", pose="stand", flip=True, nod=1)]),
    dict(line=12, set="gala", frac=1, cam=dict(z=(1.8, 2.05), c0=(760, 1300), c1=(760, 1280)), back_depth=1.0, life="embers",
         props=spark_burst(760, 1300, 300, 2091) + medal(760, 1300, 180, 2090)),
    # 13 today: clinic, healthy stomach chart insert, then Marshall-and-pills pull-out
    dict(line=13, set="clinic", frac=0.35, cam=dict(z=(1.7, 1.9), c0=(1080, 640), c1=(1060, 620)), back_depth=1.0, life="dust"),
    dict(line=13, set="clinic", frac=0.7, cam=close(MX, MY, MS, 1.6, dx=-15), life="dust",
         actors=[A("marsh", MX, MY, MS, expr=[(0, "smug"), (0.5, "joy")], pose="hold", nod=1)],
         props=held_pills(MX, MY, MS, 2100)),
    dict(line=13, set="clinic", frac=1, cam=dict(z=(1.1, 0.92), c0=(760, 1460), c1=(760, 1520)), life="dust",
         actors=[A("marsh", 520, MY, MS, expr="joy", pose="point"),
                 A("warren", 1100, WY, 0.8, expr="joy", pose="stand", flip=True)]),
]

EPISODE = dict(
    id="h005-marshall",
    title="He Drank Bacteria to Prove Doctors Wrong",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="labwall", word="GERMS", color="#7dff4a", z=1.55, c=(760, 1330), word_y=60,
                   actors=[A("marsh", 760, 2200, 0.82, expr="shock", pose="hold")],
                   props=held_glass(760, 2200, 0.82, 2990) + spiral_bug(480, 1380, 120, 2991, angle=-0.5, color="#5ad04a")
                   + spiral_bug(1040, 1300, 130, 2992, angle=0.6, color="#5ad04a") + spiral_bug(1030, 1720, 105, 2993, angle=2.6, color="#5ad04a")),
)
