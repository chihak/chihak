"""h009: Leonid Rogozov removes his own appendix at Novolazarevskaya Station, Antarctica, 1961.

Stream C ("Strange Medical Cases").

Facts checked against:
  - Rogozov V, Bermel N. Auto-appendectomy in the Antarctic: case report. BMJ 2009;339:b4965.
    doi:10.1136/bmj.b4965 (PMID 20008968). Written by his son with translated diary and operation notes:
    the sixth Soviet Antarctic Expedition; Rogozov, 27, the only doctor at the new Novolazarevskaya base; on the
    morning of 29 April 1961 weakness, nausea and moderate fever, then pain in the right iliac region; no aircraft
    could come (other stations had none, and the weather ruled flying out); local anaesthesia; a meteorologist handed
    instruments, a second colleague held the mirror and adjusted the table lamp, the station chief stood by; he briefed
    them on injections and artificial ventilation in case he lost consciousness; the mirror reversed the image, so he
    worked largely by touch, without gloves; about 1 h 45 min; stitches out after a week; back to duties in two weeks.
  - Rogozov LI. Self-operation. Soviet Antarctic Expedition Information Bulletin 1964;4:223-224.
  - Wikipedia / LITFL "Leonid Rogozov" (https://litfl.com/leonid-rogozov/): born 14 March 1934, died 2000 in
    Saint Petersburg; Mirny, the nearest Soviet station, was more than 1,600 km away; afterwards extensive health checks
    became mandatory for personnel sent on Soviet Antarctic expeditions.
  - Amundsen-Scott South Pole Station history pages, "That self-appendectomy"
    (https://www.southpolestation.com/trivia/igy1/appendix.html): local anaesthetic, a mirror, about two hours,
    wires/stitches removed after seven days.
Wording care: sources disagree on the operation date (night of 30 April or 1 May) and the team size (12 or 13), so the
script says only "1961" and "a new Soviet base". Duration is said as "nearly two hours" (1 h 45 min in the BMJ report,
"about two hours" elsewhere). Popular retellings add diary quotes and a "burst within a day" line that we could not
confirm in two sources, so they are left out. The operation is shown only from the chest up behind a white sheet:
no incision, no blood. The two helpers and the station chief are invented, generic caricatures (not likenesses, not
named); Rogozov is drawn as a caricature of the historical figure.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, outdoor, PALETTES, table, lamp, letters, instrument_tray, syringe, scalpel, stopwatch,
                  speed_lines, spark_burst, journal, polar_hut, snow_drift, radio_set, polar_map, hand_mirror, arrow,
                  appendix_diagram, drape_cot, kidney_dish)
from kit import blob, ink, ellipse_pts, rect_pts, glint, poly, INK

SKIN = dict(skin="#f4b896", skin_dark="#c8866a", skin_light="#ffd6bc")
CAST = {
    # Leonid Rogozov, 27: normal build, tall head with a big square jaw, thick dark-chestnut mop, long straight nose.
    # Recognisable feature: the navy-and-white sailor-striped undershirt, under a teal wool jacket.
    "rog": C(seed=101, build="normal", head_w=1.0, head_h=1.18, jaw=0.8, lump=0.04, hair="mop", hair_color="#3a2418",
             nose="long", nose_size=1.05, age=0.12, coat="#2e6a5a", coat_dark="#1e4a3e", shirt="#f6f6f0",
             pattern="stripes", pattern_color="#1f3a7a", collar="none", trousers="#2a2e3a", **SKIN),
    # the same man scrubbed for surgery: white cotton cap, white gown, stripes still showing at the neck
    "rog_op": C(seed=101, build="normal", head_w=1.0, head_h=1.18, jaw=0.8, lump=0.04, hair="slick", hair_color="#3a2418",
                hat="surgcap", hat_color="#f4f6f2", nose="long", nose_size=1.05, age=0.12, coat="#eef2ee",
                coat_dark="#c4ccc8", shirt="#f6f6f0", pattern="stripes", pattern_color="#1f3a7a", collar="none",
                trousers="#2a2e3a", **SKIN),
    # outdoors: navy ushanka with cream fur and a red-orange expedition parka
    "rog_out": C(seed=101, build="normal", head_w=1.0, head_h=1.18, jaw=0.8, lump=0.04, hair="slick", hair_color="#3a2418",
                 hat="ushanka", hat_color="#2a3a5a", hat_fur="#efe4cc", nose="long", nose_size=1.05, age=0.12,
                 coat="#d8572a", coat_dark="#a43a18", shirt="#f6f6f0", pattern="stripes", pattern_color="#1f3a7a",
                 collar="none", trousers="#2a2e3a", **SKIN),
    # invented weatherman: short, huge round head, bushy ginger beard, round glasses, bulb nose, mustard knit jumper
    "met": C(seed=102, build="short", head_w=1.28, head_h=0.92, jaw=0.4, lump=0.1, hair="sides", hair_color="#c8582a",
             facial="beard", facial_color="#c8582a", glasses="round", nose="bulb", nose_size=1.35, age=0.35,
             coat="#d8a83a", coat_dark="#a87a1e", shirt="#7a2a2a", collar="none", trousers="#3a3040",
             skin="#f2a486", skin_dark="#c47458", skin_light="#ffc4aa"),
    # invented mechanic (holds the mirror and lamp): huge, bald, giant black moustache, hook nose, olive padded jacket
    "mech": C(seed=103, build="huge", head_w=1.15, head_h=1.05, jaw=0.9, lump=0.14, hair="bald", facial="big_mustache",
              facial_color="#1a1410", nose="hook", nose_size=1.5, age=0.45, coat="#6a7a3a", coat_dark="#4a5626",
              shirt="#3a3a44", collar="none", trousers="#2a2a30", skin="#d89a74", skin_dark="#a86a4c", skin_light="#f4b892"),
    # invented station chief: thin, tall egg head, grey slick hair and sideburns, square glasses, maroon jumper
    "chief": C(seed=104, build="thin", head_w=0.86, head_h=1.3, jaw=0.35, lump=0.05, hair="slick", hair_color="#a8a49c",
               facial="sideburns", facial_color="#a8a49c", glasses="square", nose="long", nose_size=1.4, age=0.65,
               coat="#8a2a40", coat_dark="#601a2c", shirt="#e8e0d0", collar="none", trousers="#2a2a3a",
               skin="#f0b49a", skin_dark="#c2846a", skin_light="#ffd2bc"),
}

HP = PALETTES["polarhut"]
OP = PALETTES["polarop"]


# --- sets ------------------------------------------------------------------
def hut():
    """Living hut at night: blue plank walls, dark blizzard windows, a table with the diary and a hanging lamp."""
    mid = table(780, 1700, 560, HP, 901, top="#8a5a34") + journal(1000, 1650, 902) + lamp(1060, 760, 903)
    return interior("polarhut", 904, windows=((180, 420, 260, 360),), night=True, extras_mid=mid)


def radio_room():
    """Radio corner: the Antarctic map pinned to the wall, the transceiver on a desk."""
    back = polar_map(980, 300, 620, 905)
    mid = table(620, 1700, 760, HP, 906, top="#6a4a2a") + radio_set(1000, 1690, 907) + lamp(560, 700, 908)
    return interior("polarhut", 909, windows=((140, 440, 240, 340),), night=True, extras_back=back, extras_mid=mid)


def op_room():
    """The improvised operating room: teal walls, a bright lamp over the cot, a side table with the instrument tray."""
    mid = lamp(760, 820, 910) + table(1110, 1720, 340, OP, 911, top="#c9d2d4") + instrument_tray(1280, 1680, 912) \
        + kidney_dish(1180, 1690, 150, 913)
    return interior("polarop", 914, windows=((160, 420, 220, 320),), night=True, extras_mid=mid)


def blizzard():
    """Outside in the storm: the red station hut half-buried, snow banks in front."""
    return outdoor("polar", 915, horizon=1300, ridges=2, extras_back=polar_hut(260, 1520, 980, 916),
                   extras_front=snow_drift(2240, 917))


def thaw():
    """Outside on a calm, bright day: low sun, the hut, softer drifts."""
    return outdoor("polar", 918, horizon=1300, ridges=3, sun=(1180, 420), extras_back=polar_hut(180, 1540, 900, 919),
                   extras_front=snow_drift(2280, 920))


SETS = dict(hut=hut, radio=radio_room, op=op_room, blizzard=blizzard, thaw=thaw)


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


# the patient-surgeon sits up on the cot; the sheet hides everything below the chest
RX, RY, RS = 720, 2250, 0.84


def cot(x=RX, y=RY, s=RS):
    return drape_cot(x - 380 * s / 0.84, y - 400 * s / 0.84, 760 * s / 0.84, 930)


def mirror_for(x, y, s, angle=0.5, reflect=""):
    """Hand mirror held up at the hands of an actor in the 'hold' pose (feet at x, y)."""
    return hand_mirror(x, y - 560 * s - 70, 88, 931, angle=angle, reflect=reflect)


# mirror insert: what he sees vs. what his hand does
MX, MY = 860, 1380
MIRROR_INSERT = hand_mirror(MX, MY, 300, 932, reflect=arrow(MX + 160, MY, MX - 170, MY, 34, 933, "#d42a3a")) \
    + arrow(MX - 260, MY + 560, MX + 200, MY + 560, 34, 934, "#1f8a3a")

LINES = [
    "Antarctica, 1961. A surgeon is about to cut open his own belly.",
    "Leonid Rogozov is twenty-seven, the only doctor at a new Soviet base.",
    "One April morning, he feels weak and feverish. Then pain settles low on his right side.",
    "Appendicitis. If it bursts, it can kill him.",
    "No plane can reach him, and the nearest Soviet station is over sixteen hundred kilometres away.",
    "So he picks the only surgeon available. Himself.",
    "A weatherman hands him the instruments. A colleague holds a mirror and a lamp.",
    "He even teaches them what to do if he faints.",
    "He numbs his belly with local anaesthetic, and makes the cut.",
    "The twist? The mirror shows everything backwards, so he works mostly by touch, without gloves.",
    "The appendix is badly inflamed. Out it comes.",
    "Nearly two hours later, he stitches himself closed.",
    "A week later, the stitches come out. Within two weeks, he's back at work.",
    "Afterwards, Soviet polar crews faced much stricter health checks.",
    "Sometimes the only doctor within reach is also the patient.",
]

SHOTS = [
    # 0 hook: Rogozov sits up behind the sheet, scalpel at hand, the weatherman frozen beside him; then the tray insert
    dict(line=0, set="op", frac=1, cam=wide(760, 1560, 0.95, 1.06), life="flurry",
         actors=[A("rog_op", RX, RY, RS, expr=[(0, "neutral"), (0.45, "angry")], pose="hold", nod=1),
                 A("met", 1180, 2280, 0.74, expr=[(0, "shock"), (0.5, "fear")], pose="hold", flip=True, shake=2)],
         props=cot()),
    dict(line=0, set="op", frac=0.6, cam=dict(z=(2.3, 2.6), c0=(1240, 1700), c1=(1260, 1690)), life="flurry",
         props=scalpel(1090, 1712, 940, -0.08, False) + speed_lines(1120, 1610, 1380, 1600, 3, 941, 40)),
    # 1 who: outside in the blizzard, then a close-up of the young doctor
    dict(line=1, set="blizzard", frac=1, cam=dict(z=(0.92, 1.02), c0=(820, 1500), c1=(700, 1480)), life="snow",
         actors=[A("rog_out", 1080, 2260, 0.8, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", move=(-260, 0), flip=True,
                   tilt=0.04)]),
    dict(line=1, set="hut", frac=0.8, cam=close(620, 2240, 0.84, 1.7, dx=20), life="dust",
         actors=[A("rog", 620, 2240, 0.84, expr=[(0, "joy"), (0.55, "smug")], pose="point", nod=1)]),
    # 2 symptoms: wide in the hut, chief notices; then close, the pain lands
    dict(line=2, set="hut", frac=1, cam=wide(760, 1540, 0.9, 1.0), life="dust",
         actors=[A("rog", 520, 2240, 0.82, expr=[(0, "neutral"), (0.45, "grief")], pose=[(0, "stand"), (0.45, "slump")]),
                 A("chief", 1120, 2250, 0.78, expr=[(0, "neutral"), (0.6, "fear")], pose="hold", flip=True)]),
    dict(line=2, set="hut", frac=0.7, cam=close(700, 2240, 0.84, 1.75, dx=-15), life="dust",
         actors=[A("rog", 700, 2240, 0.84, expr=[(0, "grief"), (0.5, "shock")], pose="hold", shake=3)]),
    # 3 appendicitis: textbook insert, then the chief's reaction
    dict(line=3, set="hut", frac=1, cam=dict(z=(1.1, 1.5), c0=(700, 1400), c1=(580, 1660)), back_depth=1.0, life="dust",
         props=appendix_diagram(760, 1250, 300, 943, inflamed=True)),
    dict(line=3, set="hut", frac=0.8, cam=close(860, 2250, 0.8, 1.75, dx=15), life="dust",
         actors=[A("chief", 860, 2250, 0.8, expr=[(0, "shock"), (0.5, "fear")], pose="arms_up", shake=2)]),
    # 4 trapped: blizzard wide, radio room with the chief, map insert along the dashed line
    dict(line=4, set="blizzard", frac=0.8, cam=dict(z=(1.0, 0.9), c0=(760, 1400), c1=(760, 1460)), life="snow"),
    dict(line=4, set="radio", frac=0.9, cam=dict(z=(0.95, 1.05), c0=(800, 1500), c1=(840, 1460)), life="dust",
         actors=[A("chief", 560, 2250, 0.8, expr=[(0, "neutral"), (0.5, "grief")], pose="point"),
                 A("rog", 1180, 2240, 0.72, expr=[(0, "fear"), (0.6, "grief")], pose="slump", flip=True)]),
    dict(line=4, set="radio", frac=1, cam=dict(z=(1.8, 2.15), c0=(960, 470), c1=(1130, 600)), back_depth=1.0, life="dust"),
    # 5 decision: Rogozov close, steels himself; then wide, the others gape
    dict(line=5, set="hut", frac=1, cam=close(760, 2240, 0.84, 1.8, dx=15), life="dust",
         actors=[A("rog", 760, 2240, 0.84, expr=[(0, "grief"), (0.4, "angry")], pose=[(0, "slump"), (0.4, "point")], nod=1)]),
    dict(line=5, set="hut", frac=0.8, cam=wide(760, 1540, 0.88, 0.98), life="dust",
         actors=[A("met", 330, 2280, 0.72, expr="shock", pose="arms_up", shake=2),
                 A("rog", 760, 2240, 0.8, expr="smug", pose="point", flip=True),
                 A("mech", 1190, 2270, 0.8, expr=[(0, "neutral"), (0.3, "shock")], pose="hold", flip=True)]),
    # 6 the team: wide in the op room, then the mechanic close with the mirror
    dict(line=6, set="op", frac=1, cam=wide(760, 1560, 0.92, 1.0), life="flurry",
         actors=[A("met", 330, 2280, 0.72, expr=[(0, "fear"), (0.5, "neutral")], pose="hold"),
                 A("rog_op", RX, RY, RS, expr=[(0, "neutral"), (0.5, "angry")], pose="hold"),
                 A("mech", 1230, 2270, 0.8, expr=[(0, "neutral"), (0.55, "fear")], pose="hold", flip=True)],
         props=cot() + instrument_tray(330, 1790, 944) + mirror_for(1230, 2270, 0.8, angle=0.5)),
    dict(line=6, set="op", frac=0.8, cam=close(1000, 2270, 0.82, 1.6, dx=-15), life="flurry",
         actors=[A("mech", 1000, 2270, 0.82, expr=[(0, "fear"), (0.5, "shock")], pose="hold", flip=True, shake=2)],
         props=mirror_for(1000, 2270, 0.82, angle=0.3)),
    # 7 the briefing: Rogozov stern, syringe insert, weatherman terrified
    dict(line=7, set="op", frac=1, cam=close(RX, RY, RS, 1.75, dx=15), life="flurry",
         actors=[A("rog_op", RX, RY, RS, expr=[(0, "angry"), (0.6, "neutral")], pose="point", nod=1)],
         props=cot()),
    dict(line=7, set="op", frac=0.6, cam=dict(z=(2.3, 2.6), c0=(1240, 1620), c1=(1220, 1610)), life="flurry",
         props=syringe(1180, 1600, 945, angle=-0.2, length=300)),
    dict(line=7, set="op", frac=0.7, cam=close(800, 2280, 0.78, 1.8, dx=-10), life="flurry",
         actors=[A("met", 800, 2280, 0.78, expr=[(0, "fear"), (0.5, "shock")], pose="arms_up", shake=3)]),
    # 8 the cut: wide over the cot with both helpers, then the lamp/scalpel glint insert
    dict(line=8, set="op", frac=1, cam=dict(z=(1.05, 1.2), c0=(760, 1600), c1=(740, 1560)), life="flurry",
         actors=[A("met", 300, 2280, 0.7, expr=[(0, "fear"), (0.5, "shock")], pose="hold"),
                 A("rog_op", RX, RY, RS, expr=[(0, "fear"), (0.45, "angry")], pose="hold", shake=2),
                 A("mech", 1200, 2270, 0.78, expr="fear", pose="hold", flip=True)],
         props=cot() + mirror_for(1200, 2270, 0.78, angle=0.5)),
    dict(line=8, set="op", frac=0.6, cam=dict(z=(2.1, 2.4), c0=(760, 1000), c1=(770, 1030)), life="flurry",
         props=scalpel(620, 1120, 946, -0.45, False) + glint(840, 1000, 46) + speed_lines(560, 960, 900, 900, 3, 952, 50)),
    # 9 the twist: mirror insert (reflection points the wrong way), then Rogozov close, then the chief at the door
    dict(line=9, set="op", frac=1, cam=dict(z=(1.25, 1.4), c0=(860, 1500), c1=(860, 1540)), back_depth=1.0, life="flurry",
         props=MIRROR_INSERT),
    dict(line=9, set="op", frac=0.9, cam=close(RX, RY, RS, 1.7, dx=-15), life="flurry",
         actors=[A("rog_op", RX, RY, RS, expr=[(0, "shock"), (0.4, "angry")], pose="hold", shake=2)],
         props=cot()),
    dict(line=9, set="op", frac=0.6, cam=close(1080, 2250, 0.8, 1.7, dx=15), life="flurry",
         actors=[A("chief", 1080, 2250, 0.8, expr=[(0, "neutral"), (0.4, "shock")], pose="hold", flip=True)]),
    # 10 out it comes: the diagram with the appendix lifted away, then the helpers cheer
    dict(line=10, set="op", frac=1, cam=dict(z=(1.2, 1.35), c0=(620, 1700), c1=(580, 1760)), back_depth=1.0, life="flurry",
         props=appendix_diagram(800, 1280, 300, 947, inflamed=True, cut=True)),
    dict(line=10, set="op", frac=0.8, cam=wide(760, 1560, 0.95, 1.02), life="flurry",
         actors=[A("met", 330, 2280, 0.72, expr="joy", pose="arms_up"),
                 A("mech", 1190, 2270, 0.8, expr=[(0, "shock"), (0.35, "joy")], pose="arms_up", flip=True)],
         props=kidney_dish(760, 1960, 260, 948)),
    # 11 two hours: stopwatch insert, then the exhausted surgeon
    dict(line=11, set="hut", frac=0.6, cam=dict(z=(2.0, 2.2), c0=(760, 1300), c1=(760, 1280)), back_depth=1.0, life="dust",
         props=stopwatch(760, 1300, 220, 949, hand=0.8, wedge=0.8)),
    dict(line=11, set="op", frac=1, cam=close(RX, RY, RS, 1.6, dx=20), life="flurry",
         actors=[A("rog_op", RX, RY, RS, expr=[(0, "grief"), (0.6, "smug")], pose=[(0, "hold"), (0.6, "slump")], nod=1)],
         props=cot()),
    # 12 recovery: back at the radio, then outside shovelling snow with the mechanic
    dict(line=12, set="radio", frac=0.9, cam=dict(z=(1.0, 1.1), c0=(820, 1520), c1=(780, 1480)), life="dust",
         actors=[A("rog", 760, 2240, 0.8, expr=[(0, "neutral"), (0.5, "joy")], pose="point", flip=True),
                 A("chief", 360, 2250, 0.76, expr=[(0, "shock"), (0.5, "smug")], pose="hold")]),
    dict(line=12, set="thaw", frac=1, cam=dict(z=(0.92, 1.0), c0=(700, 1520), c1=(800, 1500)), life="flurry",
         actors=[A("rog_out", 560, 2280, 0.8, expr="joy", pose="arms_up", tilt=0.05),
                 A("mech", 1100, 2290, 0.78, expr=[(0, "shock"), (0.5, "joy")], pose="hold", flip=True)]),
    # 13 the rule change: the doctor checks the weatherman before the next season
    dict(line=13, set="hut", frac=1, cam=wide(760, 1540, 0.92, 1.0), life="dust",
         actors=[A("met", 500, 2280, 0.74, expr=[(0, "fear"), (0.5, "smug")], pose="hold"),
                 A("rog_op", 1060, 2250, 0.8, expr=[(0, "neutral"), (0.4, "smug")], pose="point", flip=True, nod=1)]),
    # 14 closing: close on Rogozov, then pull back to the hut in the snow
    dict(line=14, set="thaw", frac=0.7, cam=close(760, 2280, 0.84, 1.7, dx=-15), life="flurry",
         actors=[A("rog_out", 760, 2280, 0.84, expr=[(0, "neutral"), (0.4, "smug")], pose="point", nod=1)]),
    dict(line=14, set="thaw", frac=1, cam=dict(z=(1.15, 0.88), c0=(760, 1600), c1=(760, 1520)), life="flurry",
         actors=[A("rog_out", 980, 2280, 0.78, expr="joy", pose="arms_up", flip=True),
                 A("met", 480, 2290, 0.7, expr="joy", pose="hold")]),
]

EPISODE = dict(
    id="h009-rogozov",
    title="He Cut Out His Own Appendix in Antarctica",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="op", word="HIMSELF", color="#ff5a2a", z=1.55, c=(RX, 1430), word_y=60,
                   actors=[A("rog_op", RX, RY, RS, expr="shock", pose="hold")],
                   props=cot() + scalpel(RX + 70, 1800, 951, -1.15, False)),
)
