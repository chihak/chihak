"""h004: Why can't you tickle yourself? (stream B, "Why Does My Body Do That?")

A mini-story with an invented character (Otto, the most ticklish man on his street) and the real experiments.

Facts checked against:
  - Blakemore SJ, Wolpert DM, Frith CD. Central cancellation of self-produced tickle sensation. Nat Neurosci
    1998;1(7):635-640. doi:10.1038/2870 (self-produced touch rated less tickly than the same touch made externally;
    less somatosensory and anterior cingulate activity; the cerebellum implicated in predicting the touch).
  - Blakemore SJ, Frith CD, Wolpert DM. Spatio-temporal prediction modulates the perception of self-produced stimuli.
    J Cogn Neurosci 1999;11(5):551-559. doi:10.1162/089892999563607 (Wellcome Dept of Cognitive Neurology / Institute of
    Neurology, UCL, London; subjects moved one robot's arm with the LEFT hand and a second robot delivered the touch to
    the RIGHT palm; delays of 0, 100, 200 and 300 ms; tickliness ratings rose progressively as the delay grew from 0 to
    200 ms, and with trajectory rotation; subjects were generally unaware of the delays).
  - Blakemore SJ, Wolpert D, Frith C. Why can't you tickle yourself? Neuroreport 2000;11(11):R11-16.
    PMID 10943682 (review: the cerebellum predicts the sensory consequences of movement and this prediction is used to
    attenuate the response to self-produced touch).
  - UCL News, "Why can't I tickle myself?" (2016): https://www.ucl.ac.uk/news/headlines/2016/sep/why-cant-i-tickle-myself
  - NHS, "Pins and needles" (see a GP if it keeps coming back or doesn't go away; sudden numbness on one side of the
    body is an emergency): https://www.nhs.uk/conditions/pins-and-needles/
Wording care: the script says the delayed touch felt "more ticklish" (ratings rose), not that it became as ticklish
as someone else's touch. "A fifth of a second" = the 200 ms condition. Otto and his sister are invented; the lab
researcher and volunteer are invented, generic figures (no real scientist is drawn).
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, PALETTES, table, lamp, window, feather, robot_arm, brain_diagram, stopwatch, armchair,
                  speed_lines, spark_burst, letters)
from kit import blob, ink, ellipse_pts, rect_pts, glint, ticks, dots, poly, INK

CAST = {
    # lead: huge, round, bald, with an enormous ginger walrus mustache; tangerine cardigan over a green plaid shirt.
    # Recognisable feature: the walrus mustache.
    "otto": C(seed=51, build="huge", head_w=1.22, head_h=0.95, jaw=0.75, lump=0.1, hair="bald", facial="big_mustache",
              facial_color="#d0642a", nose="bulb", nose_size=1.45, age=0.5, coat="#ec8a2e", coat_dark="#b0601c",
              shirt="#3f8f5a", pattern="plaid", pattern_color="#f4e2a8", collar="none", trousers="#3a3f6e",
              skin="#f4b08a", skin_dark="#c97d5e", skin_light="#ffd0b0"),
    # his little sister: short, long jet-black hair, long pointy nose, sunflower dress with an apron
    "lotte": C(seed=52, build="short", head_w=0.92, head_h=1.12, jaw=0.15, hair="long", hair_color="#14100e", nose="long",
               nose_size=1.1, age=0.2, coat="#f2c230", coat_dark="#c0921a", collar="none", shirt="#fff4dc",
               trousers="#7a3b4a", skin="#e8a07a", skin_dark="#b8704f", skin_light="#ffc49e"),
    # invented lab researcher: tall and thin, tall head, red bob, white lab coat with a teal collar tie
    "sci": C(seed=53, build="thin", head_w=0.9, head_h=1.2, jaw=0.25, hair="mop", hair_color="#c0392b", nose="hook",
             nose_size=1.0, age=0.3, coat="#eef0ea", coat_dark="#b8c0c8", collar="cravat", collar_color="#1f8f8a",
             shirt="#cfe0f5", trousers="#3f3a6e", skin="#f6c0a0", skin_dark="#cc8f70", skin_light="#ffdcc4"),
    # invented volunteer: normal build, slick black hair, stubble, cobalt jumper
    "vol": C(seed=54, build="normal", head_w=1.05, head_h=1.0, jaw=0.55, hair="slick", hair_color="#1d1a22", facial="stubble",
             nose="bulb", nose_size=0.9, age=0.25, coat="#2f4ac0", coat_dark="#1f3088", collar="none", shirt="#f4ecd8",
             trousers="#2c2a33", skin="#b07250", skin_dark="#84503a", skin_light="#d0926a"),
}

PP = PALETTES["parlour"]
LP = PALETTES["lab"]


# --- sets ------------------------------------------------------------------
def parlour():
    """Otto's sitting room: tomato wingback chair, standard lamp, a window and family letters on the side table."""
    mid = armchair(760, 1900, 900) + table(1110, 1640, 300, PP, 901, top="#8a3f2a") + letters(1260, 1610, 2, 902) \
        + lamp(330, 1080, 903)
    return interior("parlour", 904, windows=((1000, 380, 300, 420),), extras_mid=mid)


def parlour_wall():
    """Tighter wall with a framed picture: background for close-ups at home."""
    back = blob(rect_pts(260, 640, 300, 380, 2), "#8a3f2a", 6, 910) + blob(rect_pts(290, 670, 240, 320, 2), "#f4ead2", 4, 911)
    back += blob(ellipse_pts(410, 800, 60, 70, 12, 912), "#ec8a2e", 4, 913) + blob(ellipse_pts(410, 900, 80, 40, 10, 914), "#3f8f5a", 4, 915)
    return interior("parlour", 916, windows=((980, 340, 320, 460),), extras_back=back)


def diagram():
    """Home blackboard-easel style: the brain diagram pinned on the wall."""
    back = brain_diagram(760, 900, 300, 920, glow=False)
    return interior("parlour", 921, windows=(), extras_back=back)


def lab():
    """1990s neuroscience lab: long bench, two robot arms, a computer box, a poster of the brain."""
    back = brain_diagram(1200, 620, 120, 930, glow=True) + blob(rect_pts(180, 420, 360, 260, 2), "#2a2440", 6, 931) \
        + poly(rect_pts(205, 445, 310, 210, 1), "#7fe0c0", 932, opacity=0.8) + dash_rows_line(220, 480, 480, 620, 933)
    return interior("lab", 934, windows=(), doors=((620, 640, 300, 700, False),), extras_back=back)


def dash_rows_line(x0, y0, x1, y1, seed):
    from kit import dash_rows
    return dash_rows(x0, y0, x1, y1, 5, seed, 18, 10, 3.0, "#1d4a3a", 0.8)


SETS = dict(parlour=parlour, wall=parlour_wall, diagram=diagram, lab=lab)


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


def bench(y=1760):
    """Lab bench in front of the volunteer, with the two robots on it (left robot moved by the left hand)."""
    top = blob([(-40, y), (1540, y - 10), (1560, y + 70), (-60, y + 80)], "#5a4a7a", 6, 940)
    top += poly([(-40, y + 40), (1540, y + 30), (1560, y + 70), (-60, y + 80)], "#3a3266", 941, opacity=0.7)
    top += blob(rect_pts(-40, y + 70, 1600, 600, 1), "#4a3f70", 6, 942)
    top += ticks(0, y + 120, 1500, y + 600, 30, 943, 20, 2.0, INK, angle=0.05, opacity=0.3)
    return top


def bench_robots(y=1760, a=0.0, x1=330, x2=1180):
    """Robot 1 (left, handle for the left hand) and robot 2 (right, pad on the right palm)."""
    r1 = robot_arm(x1, y + 10, 950, a1=-1.25 + 0.15 * a, a2=1.1, l1=200, l2=170, s=1.0)
    r2 = robot_arm(x2, y + 10, 960, a1=-1.6, a2=-1.0 + 0.1 * a, l1=220, l2=180, s=1.0, flip=False, joint="#2b9a8a")
    return r1 + r2


def ox_feather(x, y, seed, angle=-1.0):
    """Feather held in Otto's right hand (x, y = hand), brushing up along his side towards the ribs."""
    return feather(x, y, 340, angle, seed)


VX, VY, VS = 760, 2260, 0.82     # volunteer behind the bench
OX, OY, OS = 760, 2220, 0.84     # Otto in front of his chair

LINES = [
    "A grown man is tickling his own ribs. Nothing. Not one giggle.",
    "This is Otto, the most ticklish man on his street.",
    "One poke from his little sister, and he howls.",
    "So why can't he tickle himself?",
    "Because his brain sees his own touch coming.",
    "Every time you move, the cerebellum, at the back of your brain, predicts what it will feel like.",
    "Then your brain turns that expected feeling down.",
    "No surprise. No tickle.",
    "In 1999, scientists in London tested this with robots.",
    "Volunteers moved one robot arm with their left hand. A second robot stroked their right palm.",
    "In perfect sync, it barely tickled.",
    "Then the team slipped in a tiny delay. Just a fifth of a second.",
    "And the touch felt more ticklish.",
    "The prediction no longer matched, so the brain treated it more like someone else's touch.",
    "So if you can't tickle yourself, your brain is doing its job.",
    "But if part of your body suddenly goes numb, or tingles and won't stop, get it checked by a doctor.",
]

SHOTS = [
    # 0 hook: close on Otto, feather at his ribs, a dead-pan face; then wide with the sister peeking in
    dict(line=0, set="wall", frac=0.6, cam=close(OX, OY, OS, 1.6, dx=20), life="dust",
         actors=[A("otto", OX, OY, OS, expr=[(0, "neutral"), (0.5, "blink"), (0.6, "neutral")], pose="hold", tilt=0.03)],
         props=ox_feather(805, 1772, 970, -1.05) + speed_lines(560, 1500, 640, 1420, 4, 971, 30)),
    dict(line=0, set="parlour", frac=1, cam=wide(760, 1520, 0.9, 1.0), life="dust",
         actors=[A("otto", OX, OY, OS, expr=[(0, "neutral"), (0.55, "angry")], pose="hold", shake=2),
                 A("lotte", 1220, 2240, 0.62, expr=[(0, "neutral"), (0.5, "smug")], pose="stand", flip=True)],
         props=ox_feather(805, 1772, 972, -0.95)),
    # 1 who: Otto intro, proud
    dict(line=1, set="parlour", frac=0.6, cam=dict(z=(1.05, 1.18), c0=(700, 1560), c1=(760, 1480)), life="dust",
         actors=[A("otto", OX, OY, OS, expr=[(0, "neutral"), (0.4, "joy")], pose="arms_up")]),
    dict(line=1, set="wall", frac=1, cam=close(OX, OY, OS, 1.75), life="dust",
         actors=[A("otto", OX, OY, OS, expr=[(0, "joy"), (0.55, "smug")], pose="stand", nod=1)]),
    # 2 the poke: sister jabs, Otto howls
    dict(line=2, set="parlour", frac=0.8, cam=dict(z=(1.0, 1.12), c0=(820, 1520), c1=(760, 1500)), life="dust",
         actors=[A("lotte", 420, 2240, 0.66, expr=[(0, "smug"), (0.4, "joy")], pose="point", move=(80, 0)),
                 A("otto", 900, OY, OS, expr=[(0, "neutral"), (0.35, "shock"), (0.55, "joy")], pose=[(0, "stand"), (0.35, "arms_up")],
                   shake=5, tilt=0.06)],
         props=spark_burst(700, 1530, 70, 973, color="#fff2b8")),
    dict(line=2, set="wall", frac=0.7, cam=close(OX, OY, OS, 1.85, dx=-25),
         actors=[A("otto", OX, OY, OS, expr="joy", pose="arms_up", shake=6, tilt=0.08)]),
    # 3 the question: sister puzzled close-up; feather insert
    dict(line=3, set="wall", frac=0.6, cam=close(600, 2240, 0.72, 1.8, dx=15),
         actors=[A("lotte", 600, 2240, 0.72, expr=[(0, "neutral"), (0.5, "shock")], pose="hold")]),
    dict(line=3, set="parlour", frac=0.5, cam=dict(z=(2.0, 2.3), c0=(760, 1620), c1=(740, 1600)), life="dust",
         props=feather(520, 1720, 460, -0.45, 974)),
    # 4 the brain sees it coming: diagram insert, Otto peering
    dict(line=4, set="diagram", frac=0.55, cam=dict(z=(1.25, 1.45), c0=(760, 960), c1=(740, 920)), back_depth=1.0, life="dust"),
    dict(line=4, set="diagram", frac=0.8, cam=dict(z=(0.95, 1.05), c0=(760, 1350), c1=(780, 1320)), back_depth=1.0, life="dust",
         actors=[A("otto", 1180, 2260, 0.72, expr=[(0, "neutral"), (0.5, "shock")], pose="point", flip=True)]),
    # 5 cerebellum predicts: glowing cerebellum, arrow; Otto close reacting
    dict(line=5, set="diagram", frac=1, cam=dict(z=(1.55, 1.9), c0=(820, 980), c1=(940, 1040)), back_depth=1.0, life="dust",
         props=brain_diagram(760, 900, 300, 920, glow=True, paper=False, arrow=True) + glint(1000, 1020, 26)),
    dict(line=5, set="wall", frac=0.5, cam=close(OX, OY, OS, 1.7, dx=20), life="dust",
         actors=[A("otto", OX, OY, OS, expr=[(0, "shock"), (0.5, "smug")], pose="point", nod=1)]),
    # 6 turns it down: wide, Otto tickles himself, sister bored
    dict(line=6, set="parlour", frac=1, cam=wide(760, 1500, 0.92, 1.02), life="dust",
         actors=[A("otto", 600, OY, OS, expr=[(0, "neutral"), (0.4, "blink"), (0.5, "neutral")], pose="hold"),
                 A("lotte", 1150, 2240, 0.66, expr=[(0, "neutral"), (0.6, "smug")], pose="stand", flip=True)],
         props=ox_feather(645, 1772, 976, -1.0)),
    # 7 no surprise, no tickle: sister close, Otto close
    dict(line=7, set="wall", frac=0.5, cam=close(620, 2240, 0.72, 1.8),
         actors=[A("lotte", 620, 2240, 0.72, expr="smug", pose="hold")]),
    dict(line=7, set="parlour", frac=0.6, cam=close(OX, OY, OS, 1.6, dx=-20),
         actors=[A("otto", OX, OY, OS, expr=[(0, "grief"), (0.6, "blink")], pose="slump")]),
    # 8 1999 London lab: wide, researcher presents the robots
    dict(line=8, set="lab", frac=1, cam=dict(z=(0.9, 1.0), c0=(700, 1500), c1=(780, 1460)), back_depth=0.9, life="dust",
         actors=[A("sci", 760, 2240, 0.8, expr=[(0, "neutral"), (0.45, "joy")], pose="arms_up", flip=True)],
         props=bench() + bench_robots()),
    # 9 volunteer at the bench, then robot insert
    dict(line=9, set="lab", frac=0.9, cam=dict(z=(1.05, 1.15), c0=(760, 1560), c1=(740, 1540)), life="dust",
         actors=[A("vol", VX, VY, VS, expr=[(0, "neutral"), (0.6, "smug")], pose="hold"),
                 A("sci", 1330, 2260, 0.74, expr=[(0, "neutral"), (0.5, "smug")], pose="point", flip=True)],
         props=bench() + bench_robots(a=0.5, x1=300, x2=1060)),
    dict(line=9, set="lab", frac=0.8, cam=dict(z=(1.7, 1.95), c0=(1100, 1620), c1=(1140, 1600)), life="dust",
         props=bench() + bench_robots(a=1.0) + speed_lines(1250, 1560, 1340, 1500, 3, 977, 20)),
    # 10 in sync: barely tickles — volunteer dead-pan close, researcher reaction
    dict(line=10, set="lab", frac=0.6, cam=close(VX, VY, VS, 1.75, dx=20),
         actors=[A("vol", VX, VY, VS, expr=[(0, "neutral"), (0.5, "blink"), (0.6, "neutral")], pose="hold")],
         props=bench()),
    dict(line=10, set="lab", frac=0.5, cam=close(1000, 2240, 0.78, 1.7, dx=-20), life="dust",
         actors=[A("sci", 1000, 2240, 0.78, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", flip=True)]),
    # 11 the delay: stopwatch insert with a fifth of the dial shaded, then researcher pointing
    dict(line=11, set="lab", frac=0.7, cam=dict(z=(1.65, 1.85), c0=(760, 1250), c1=(760, 1230)), life="dust",
         props=stopwatch(760, 1260, 230, 980, hand=0.2, wedge=0.2)),
    dict(line=11, set="lab", frac=0.8, cam=dict(z=(1.0, 1.12), c0=(800, 1520), c1=(760, 1500)), life="dust",
         actors=[A("sci", 1180, 2240, 0.78, expr=[(0, "smug"), (0.5, "joy")], pose="point", flip=True),
                 A("vol", 520, VY, VS, expr=[(0, "neutral"), (0.6, "shock")], pose="hold")],
         props=bench() + bench_robots(a=1.5, x1=200, x2=880)),
    # 12 more ticklish: volunteer laughing close, then wide with both laughing
    dict(line=12, set="lab", frac=0.6, cam=close(VX, VY, VS, 1.85, dx=-20),
         actors=[A("vol", VX, VY, VS, expr=[(0, "shock"), (0.3, "joy")], pose="arms_up", shake=5, tilt=0.07)],
         props=bench()),
    dict(line=12, set="lab", frac=0.6, cam=wide(760, 1500, 0.95, 1.05), life="dust",
         actors=[A("vol", 560, VY, VS, expr="joy", pose="arms_up", shake=4),
                 A("sci", 1220, 2240, 0.76, expr=[(0, "shock"), (0.5, "joy")], pose="hold", flip=True)],
         props=bench() + bench_robots(a=2.0, x1=220, x2=900)),
    # 13 the prediction missed: brain poster insert, then researcher close
    dict(line=13, set="lab", frac=0.6, cam=dict(z=(2.0, 2.4), c0=(1200, 640), c1=(1210, 650)), back_depth=1.0, life="dust",
         props=stopwatch(1370, 500, 60, 981, hand=0.2, wedge=0.2)),
    dict(line=13, set="lab", frac=1, cam=close(900, 2240, 0.8, 1.65, dx=25), life="dust",
         actors=[A("sci", 900, 2240, 0.8, expr=[(0, "neutral"), (0.55, "smug")], pose="point", nod=1)]),
    # 14 your brain is doing its job: back home, sister pokes, Otto laughs
    dict(line=14, set="parlour", frac=1, cam=dict(z=(0.92, 1.05), c0=(760, 1540), c1=(740, 1480)), life="dust",
         actors=[A("lotte", 420, 2240, 0.66, expr="joy", pose="point"),
                 A("otto", 900, OY, OS, expr=[(0, "smug"), (0.4, "joy")], pose="arms_up", shake=3)]),
    # 15 closing takeaway: Otto calm close, then wide pull-out with both smiling
    dict(line=15, set="wall", frac=0.8, cam=close(OX, OY, OS, 1.6, dx=-15), life="dust",
         actors=[A("otto", OX, OY, OS, expr=[(0, "neutral"), (0.5, "smug")], pose="point", nod=1)]),
    dict(line=15, set="parlour", frac=1, cam=dict(z=(1.1, 0.92), c0=(760, 1460), c1=(760, 1520)), life="dust",
         actors=[A("otto", 600, OY, OS, expr="joy", pose="stand"),
                 A("lotte", 1080, 2240, 0.66, expr="joy", pose="hold", flip=True)]),
]

EPISODE = dict(
    id="h004-tickle",
    title="Why Can't You Tickle Yourself?",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="wall", word="TICKLE?", color="#ff3fa4", z=1.6, c=(760, 1330), word_y=60,
                   actors=[A("otto", 760, 2200, 0.82, expr="shock", pose="hold")],
                   props=feather(805, 1755, 400, -1.0, 990)),
)
