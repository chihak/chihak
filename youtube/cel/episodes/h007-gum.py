"""h007: What happens if you swallow gum? (stream B, "Why Does My Body Do That?")

A mini-story with invented characters (Pip, his grandpa and his big sister Tess) and the real facts.

Facts checked against:
  - Mayo Clinic, Expert answers, "Swallowing gum: Is it harmful?" (generally not harmful; the seven-year idea is not
    true, gum does not stay in the stomach; on very rare occasions large amounts of swallowed gum combined with
    constipation have blocked intestines in children, so don't swallow gum often):
    https://www.mayoclinic.org/digestive-system/expert-answers/faq-20058446
  - Mayo Clinic News Network, "Mayo Clinic Minute: Does gum get stuck in your stomach?" (gastroenterologist: gum lingering
    up to seven years is simply not true): https://newsnetwork.mayoclinic.org/discussion/mayo-clinic-minute-does-gum-get-stuck-in-your-stomach/
  - Scientific American, "Fact or Fiction?: Chewing Gum Takes Seven Years to Digest" (paediatric gastroenterologist
    David Milov, Nemours: the gum base is largely indigestible while sweeteners are broken down; it moves through and out;
    colonoscopies and capsule endoscopy turn up no years-old gum):
    https://www.scientificamerican.com/article/fact-or-fiction-chewing-gum-takes-seven-years-to-digest/
  - Live Science, "Does gum really take 7 years to digest?" (passes through like food, out in the stool; ~40 hours):
    https://www.livescience.com/health/does-gum-really-take-7-years-to-digest
  - Milov DE, Andres JM, Erhart NA, Bailey DJ. Chewing gum bezoars of the gastrointestinal tract. Pediatrics
    1998;102(2):e22. doi:10.1542/peds.102.2.e22, PMID 9685468 (three children with intestinal or oesophageal obstruction
    from swallowed gum; the first, a 4 1/2-year-old boy with two years of constipation, always swallowed his gum after
    chewing five to seven pieces a day; conclusion: gum should not be swallowed or given to children too young to
    understand that). Case details cross-checked in Nautilus, "The Case for Common-Sense Gum Control"
    (https://nautil.us/the-case-for-common-sense-gum_control-235749) and Improbable Research (2017).
  - Nemours KidsHealth, "Swallowed gum" (for parents): https://kidshealth.org/en/parents/swallowed-gum.html
  - NHS, "Bowel obstruction" (symptoms include tummy pain, being sick and being unable to poo; get help):
    https://www.nhs.uk/conditions/intestinal-obstruction/
Wording care: "usually within a few days" (sources give ~40 hours up to about a week). The 1998 report is described
only as "three children" + the one documented detail (five to seven pieces a day); the third case's coins are left out.
Pip, Grandpa, Tess and the clinic doctor are invented; no real person is drawn.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, PALETTES, table, lamp, bed, armchair, photo_wall, alarm_clock, journal, scope_monitor,
                  speed_lines, spark_burst, gum_wad, gum_bubble, gum_pack, gut_diagram, calendar, gum_pile, door)
from kit import blob, ink, ellipse_pts, rect_pts, glint, ticks, dots, poly, INK

CAST = {
    # lead: Pip, about 9. Short, huge round head, bright teal cap (his recognisable feature), lime hoodie, purple trousers.
    "pip": C(seed=81, build="short", head_w=1.22, head_h=1.02, jaw=0.15, lump=0.05, hair="sides", hair_color="#1d1410",
             hat="cap", hat_color="#1fb0a8", nose="bulb", nose_size=0.75, age=0.0, coat="#8ad03a", coat_dark="#5a9a1e",
             collar="none", shirt="#fff4dc", trousers="#5a3a8a", skin="#c07a52", skin_dark="#90543a", skin_light="#e09a70"),
    # Grandpa: normal build, lumpy head, wild white mop, white beard and a giant hook nose; maroon cardigan, mustard plaid.
    "gramps": C(seed=82, build="normal", head_w=1.1, head_h=1.12, jaw=0.6, lump=0.16, hair="mop", hair_color="#f2eee6",
                facial="beard", facial_color="#f4f0ea", nose="hook", nose_size=1.7, age=0.9, coat="#8a2a4a",
                coat_dark="#5e1a32", shirt="#e8c050", pattern="plaid", pattern_color="#8a2a4a", collar="none",
                trousers="#3a3a4a", skin="#f2b090", skin_dark="#c47e62", skin_light="#ffd0b4"),
    # Tess, Pip's big sister: thin and tall, black long hair, square glasses, long nose, tomato-red jumper.
    "tess": C(seed=83, build="thin", head_w=0.92, head_h=1.18, jaw=0.2, hair="long", hair_color="#14100e", glasses="square",
              nose="long", nose_size=1.0, age=0.15, coat="#e8503a", coat_dark="#b0321e", collar="none", shirt="#fff4dc",
              trousers="#2a3e6a", skin="#c07a52", skin_dark="#90543a", skin_light="#e09a70"),
    # invented 1990s children's doctor: huge, wide head, slick grey hair, black mustache, white coat, cobalt bow tie.
    "doc": C(seed=84, build="huge", head_w=1.3, head_h=0.94, jaw=0.7, lump=0.07, hair="slick", hair_color="#8a8a92",
             facial="mustache", facial_color="#1d1a22", nose="bulb", nose_size=1.35, age=0.55, coat="#f4f4ee", coat_dark="#c8ccc4",
             shirt="#bfe0f8", collar="cravat", collar_color="#2a4ac0", trousers="#2a2a3a",
             skin="#f6c2a2", skin_dark="#cc9072", skin_light="#ffdcc4"),
}

DP = PALETTES["den"]
MP = PALETTES["moonroom"]
CP = PALETTES["clinic98"]


# --- sets ------------------------------------------------------------------
def den():
    """Grandpa's living room: olive wingback, standard lamp, a side table with a gum pack, family snapshots."""
    mid = armchair(330, 1880, 701, cover="#6a8a3a", dark="#4a6226", w=480) + lamp(1260, 1080, 702) \
        + table(900, 1660, 300, DP, 703, top="#6a3a4a") + gum_pack(1000, 1520, 704, angle=0.2, s=0.6)
    back = photo_wall(560, 520, 3, 705, frame="#f2c14e")
    return interior("den", 706, windows=((1080, 360, 280, 400),), extras_back=back, extras_mid=mid)


def den_wall():
    """Tighter den wall for close-ups: snapshots and the window."""
    back = photo_wall(220, 600, 4, 710, frame="#f2c14e")
    return interior("den", 711, windows=((1000, 340, 320, 460),), extras_back=back)


def bedroom():
    """Pip's bedroom at night: moonlit window, bed, the alarm clock on a stool."""
    mid = bed(860, 1560, MP, 720, sheet="#d8e0ff", blanket="#1fb0a8") \
        + blob(rect_pts(240, 1520, 200, 40, 1), MP["wood"], 5, 721) \
        + ink([(260, 1560), (255, 1780)], 10, 722, INK, taper=False) + ink([(420, 1560), (425, 1780)], 10, 723, INK, taper=False) \
        + alarm_clock(340, 1420, 80, 724, hour=3, minute=10, body="#e84a8a")
    return interior("moonroom", 725, windows=((880, 360, 340, 440),), night=True, doors=((120, 640, 300, 720, True),), extras_mid=mid)


def gutwall():
    """Explainer wall with the big gut chart pinned up."""
    back = gut_diagram(760, 880, 330, 730)
    return interior("gutwall", 731, windows=(), extras_back=back)


def clinic():
    """1990s children's clinic: endoscopy monitor on a cart, desk with the journal, small gut poster."""
    back = gut_diagram(330, 700, 110, 740)
    mid = table(700, 1640, 560, CP, 741, top="#8a4a2a") + journal(980, 1540, 742, angle=-0.05) \
        + scope_monitor(80, 1060, 300, 743, inflamed=False, bugs=False)
    return interior("clinic98", 744, windows=((1060, 340, 300, 400),), extras_back=back, extras_mid=mid)


SETS = dict(den=den, wall=den_wall, bedroom=bedroom, gut=gutwall, clinic=clinic)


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


def thought(x, y, r, seed, inner=""):
    """Thought cloud (bumpy white cloud + two trailing puffs), with `inner` drawn inside."""
    import math
    pts = []
    n = 14
    for k in range(n):
        a = 2 * math.pi * k / n
        rad = r * (1.0 if k % 2 == 0 else 0.86)
        pts.append((x + math.cos(a) * rad * 1.2, y + math.sin(a) * rad * 0.9))
    out = blob(pts, "#fffaf0", 6, seed, wobble=0.6)
    out += blob(ellipse_pts(x - r * 0.9, y + r * 1.15, r * 0.16, r * 0.13, 10, seed + 1), "#fffaf0", 4, seed + 2)
    out += blob(ellipse_pts(x - r * 1.15, y + r * 1.45, r * 0.09, r * 0.08, 8, seed + 3), "#fffaf0", 3, seed + 4)
    return out + inner


def report_page(x, y, seed):
    """Covers the journal's right page with a plain case-report page: text lines and a little sketch of gum lumps."""
    out = blob([(x + 30, y - 150), (x + 250, y - 165), (x + 258, y + 160), (x + 30, y + 175)], "#f4ead2", 0, seed)
    for k in range(4):
        out += ink([(x + 50, y - 120 + k * 30), (x + 230, y - 124 + k * 30)], 3, seed + 1 + k, INK, opacity=0.55)
    out += blob(rect_pts(x + 60, y + 10, 170, 130, 1), "#fffaf0", 3, seed + 10)
    out += gum_wad(x + 110, y + 70, 30, seed + 11) + gum_wad(x + 175, y + 85, 26, seed + 12) + gum_wad(x + 145, y + 50, 22, seed + 13)
    return out


GX, GY, GR = 760, 880, 330          # gut chart on the explainer wall
PX, PY, PS = 760, 2240, 0.86        # Pip, centre stage


def gut_insert(t=None, plug=False, arrows=False, seed=750):
    return gut_diagram(GX, GY, GR, seed, gum=t, plug=plug, arrows=arrows)


LINES = [
    "Gulp. A boy just swallowed his gum, and Grandpa says it will stay in his belly for seven years.",
    "This is Pip. He has spent all night picturing a pink lump stuck inside him.",
    "So, is Grandpa right?",
    "Not quite. Gum is made of a rubbery base your body can't digest.",
    "The sugar and flavour get absorbed. The rubbery part doesn't.",
    "But your gut doesn't need to digest something to move it.",
    "Muscle waves squeeze everything along, digestible or not.",
    "Usually within a few days, the gum comes out when you poo.",
    "Doctors who look inside guts with tiny cameras don't find years-old gum.",
    "There is one catch.",
    "In 1998, doctors described three children whose swallowed gum had built up into a blockage.",
    "One little boy swallowed five to seven pieces, every single day.",
    "Lots of gum, plus constipation, can glue together into a plug.",
    "So one swallowed piece? No problem. Just don't make it a habit, and keep gum away from little kids.",
    "Tummy pain, vomiting, or no poo after swallowing a lot? See a doctor.",
]

SHOTS = [
    # 0 hook: Pip's gulp in close-up, then wide with Grandpa pointing
    dict(line=0, set="wall", frac=0.55, cam=close(PX, PY, PS, 1.75, dx=20), life="dust",
         actors=[A("pip", PX, PY, PS, expr=[(0, "neutral"), (0.25, "shock")], pose="hold", shake=4, tilt=0.04)],
         props=speed_lines(700, 1300, 720, 1380, 3, 760, 40) + gum_wad(PX, 1425, 24, 761)),
    dict(line=0, set="den", frac=1, cam=wide(760, 1520, 0.9, 1.0), life="dust",
         actors=[A("gramps", 470, 2230, 0.8, expr=[(0, "smug"), (0.5, "angry")], pose="point"),
                 A("pip", 1080, 2260, 0.72, expr=[(0, "shock"), (0.55, "fear")], pose="arms_up", flip=True, shake=2)]),
    # 1 who: Pip awake at night, then clock insert with the thought cloud
    dict(line=1, set="bedroom", frac=1, cam=dict(z=(0.95, 1.08), c0=(700, 1540), c1=(740, 1480)), life="dust",
         actors=[A("pip", 620, 2240, 0.8, expr=[(0, "fear"), (0.5, "blink"), (0.6, "fear")], pose="slump")],
         props=thought(1050, 1050, 170, 762, gum_wad(1050, 1050, 80, 763))),
    dict(line=1, set="bedroom", frac=0.6, cam=dict(z=(2.1, 2.35), c0=(360, 1420), c1=(350, 1410)), life="dust"),
    # 2 the question: Tess in the doorway, sceptical close-up
    dict(line=2, set="bedroom", frac=1, cam=close(320, 2220, 0.78, 1.7, dx=-15), life="dust",
         actors=[A("tess", 320, 2220, 0.78, expr=[(0, "neutral"), (0.45, "smug")], pose="hold", nod=1)]),
    # 3 not quite: gum pack insert, then Tess at the chart with Pip
    dict(line=3, set="gut", frac=0.5, cam=dict(z=(1.9, 2.2), c0=(760, 1500), c1=(740, 1480)), life="dust",
         props=gum_pack(640, 1500, 764, angle=-0.25, s=1.3) + gum_wad(930, 1560, 90, 765)),
    dict(line=3, set="gut", frac=1, cam=wide(760, 1450, 0.9, 1.0), back_depth=1.0, life="dust",
         actors=[A("tess", 400, 2240, 0.8, expr=[(0, "neutral"), (0.5, "smug")], pose="point"),
                 A("pip", 1130, 2280, 0.72, expr=[(0, "fear"), (0.6, "neutral")], pose="hold", flip=True)]),
    # 4 sugar absorbed: stomach insert with sparkles, Pip close
    dict(line=4, set="gut", frac=0.7, cam=dict(z=(1.6, 1.85), c0=(GX + 40, GY - 330), c1=(GX + 60, GY - 350)), back_depth=1.0,
         props=gut_insert(t=(GX + 20, GY - 1.1 * GR)) + spark_burst(GX + 180, GY - 450, 60, 766, color="#fff04a")
         + spark_burst(GX - 170, GY - 300, 45, 767, color="#fff04a")),
    dict(line=4, set="wall", frac=0.6, cam=close(PX, PY, PS, 1.7, dx=-20), life="dust",
         actors=[A("pip", PX, PY, PS, expr=[(0, "neutral"), (0.5, "shock")], pose="hold")]),
    # 5 gut doesn't need to digest it: wide at the chart, Tess pointing up at it, Pip surprised
    dict(line=5, set="gut", frac=1, cam=dict(z=(1.0, 1.1), c0=(820, 1380), c1=(760, 1340)), back_depth=1.0, life="dust",
         actors=[A("tess", 1120, 2260, 0.78, expr=[(0, "smug"), (0.5, "joy")], pose="point", flip=True),
                 A("pip", 430, 2290, 0.7, expr=[(0, "neutral"), (0.55, "shock")], pose="hold")]),
    # 6 muscle waves: two inserts as the gum lump travels, Pip relieved close
    dict(line=6, set="gut", frac=0.5, cam=dict(z=(1.3, 1.45), c0=(GX, GY), c1=(GX - 20, GY + 20)), back_depth=1.0,
         props=gut_insert(t=0.42, arrows=True)),
    dict(line=6, set="gut", frac=0.5, cam=dict(z=(1.45, 1.6), c0=(GX - 120, GY + 200), c1=(GX - 140, GY + 240)), back_depth=1.0,
         props=gut_insert(t=0.8, arrows=True) + speed_lines(GX - 380, GY + 100, GX - 320, GY - 20, 3, 768, 30)),
    dict(line=6, set="den", frac=0.6, cam=close(PX, PY, PS, 1.65, dx=20), life="dust",
         actors=[A("pip", PX, PY, PS, expr=[(0, "shock"), (0.45, "joy")], pose="arms_up", shake=2)]),
    # 7 a few days: calendar insert, Grandpa's reaction
    dict(line=7, set="wall", frac=0.7, cam=dict(z=(1.75, 1.95), c0=(760, 1250), c1=(770, 1230)), life="dust",
         props=calendar(760, 980, 520, 769, crossed=3, gum_day=3)),
    dict(line=7, set="den", frac=0.8, cam=close(560, 2240, 0.82, 1.7, dx=15), life="dust",
         actors=[A("gramps", 560, 2240, 0.82, expr=[(0, "smug"), (0.4, "shock")], pose="hold", shake=2)]),
    # 8 cameras: clinic wide with the monitor, then doctor close
    dict(line=8, set="clinic", frac=1, cam=dict(z=(0.92, 1.02), c0=(700, 1500), c1=(760, 1460)), life="dust",
         actors=[A("doc", 820, 2240, 0.8, expr=[(0, "neutral"), (0.5, "smug")], pose="point", flip=True)]),
    dict(line=8, set="clinic", frac=0.5, cam=dict(z=(1.9, 2.1), c0=(230, 1180), c1=(240, 1170)), life="dust"),
    # 9 one catch: Pip freezes; Tess beside
    dict(line=9, set="wall", frac=1, cam=dict(z=(1.25, 1.35), c0=(720, 1360), c1=(740, 1340)), life="dust",
         actors=[A("tess", 1100, 2240, 0.78, expr=[(0, "neutral"), (0.4, "grief")], pose="hold", flip=True),
                 A("pip", 520, 2260, 0.8, expr=[(0, "joy"), (0.35, "fear")], pose="hold", shake=3)]),
    # 10 1998 report: journal insert, then the doctor at the clinic
    dict(line=10, set="clinic", frac=0.7, cam=dict(z=(2.0, 2.25), c0=(980, 1550), c1=(960, 1540)), life="dust",
         props=report_page(980, 1540, 772)),
    dict(line=10, set="clinic", frac=1, cam=close(760, 2240, 0.82, 1.6, dx=-20), life="dust",
         actors=[A("doc", 760, 2240, 0.82, expr=[(0, "neutral"), (0.5, "grief")], pose="hold", nod=1)]),
    # 11 five to seven a day: gum pile insert, then Pip and Tess react wide
    dict(line=11, set="den", frac=0.6, cam=dict(z=(1.9, 2.15), c0=(760, 1540), c1=(780, 1520)), life="dust",
         props=gum_pile(760, 1600, 7, 770)),
    dict(line=11, set="den", frac=1, cam=wide(760, 1500, 0.92, 1.02), life="dust",
         actors=[A("pip", 480, 2260, 0.78, expr=[(0, "neutral"), (0.35, "shock")], pose="arms_up", shake=3),
                 A("tess", 1110, 2240, 0.78, expr=[(0, "neutral"), (0.5, "shock")], pose="hold", flip=True)]),
    # 12 plug: gut insert with the plug, Grandpa smug close
    dict(line=12, set="gut", frac=0.8, cam=dict(z=(1.55, 1.75), c0=(GX - 250, GY + 220), c1=(GX - 280, GY + 250)), back_depth=1.0,
         props=gut_insert(plug=True)),
    dict(line=12, set="wall", frac=0.6, cam=close(760, 2240, 0.82, 1.7, dx=20), life="dust",
         actors=[A("gramps", 760, 2240, 0.82, expr=[(0, "neutral"), (0.4, "smug")], pose="point", nod=1)]),
    # 13 takeaway: Pip blows a bubble (no swallowing), then wide with Tess taking the pack
    dict(line=13, set="wall", frac=0.8, cam=close(PX, PY, PS, 1.6, dx=-20), life="dust",
         actors=[A("pip", PX, PY, PS, expr=[(0, "smug"), (0.5, "joy")], pose="hold", nod=1)],
         props=gum_bubble(PX + 25, 1440, 115, 771)),
    dict(line=13, set="den", frac=1, cam=wide(760, 1500, 0.9, 1.0), life="dust",
         actors=[A("gramps", 420, 2240, 0.78, expr=[(0, "shock"), (0.5, "joy")], pose="hold"),
                 A("tess", 1100, 2240, 0.78, expr=[(0, "smug"), (0.5, "joy")], pose="arms_up", flip=True)]),
    # 14 when to see a doctor: doctor close, then pull-out on the family
    dict(line=14, set="clinic", frac=0.8, cam=close(760, 2240, 0.82, 1.65, dx=15), life="dust",
         actors=[A("doc", 760, 2240, 0.82, expr=[(0, "neutral"), (0.5, "smug")], pose="point", nod=1)]),
    dict(line=14, set="den", frac=1, cam=dict(z=(1.1, 0.9), c0=(760, 1460), c1=(760, 1520)), life="dust",
         actors=[A("gramps", 360, 2240, 0.76, expr="joy", pose="hold"),
                 A("pip", 760, 2270, 0.72, expr="joy", pose="arms_up"),
                 A("tess", 1150, 2240, 0.76, expr="joy", pose="hold", flip=True)]),
]

EPISODE = dict(
    id="h007-gum",
    title="What Happens If You Swallow Gum?",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="wall", word="7 YEARS?", color="#fff04a", z=1.6, c=(760, 1330), word_y=60,
                   actors=[A("pip", 760, 2240, 0.84, expr="shock", pose="hold")],
                   props=thought(990, 1075, 70, 790, gum_wad(990, 1075, 42, 791))),
)
