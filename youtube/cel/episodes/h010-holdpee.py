"""h010: What happens if you hold your pee? Told through Tycho Brahe's last banquet, Prague, 1601.

Stream B ("Why Does My Body Do That?").

Facts checked against:
  - Tycho Brahe's final illness, from Kepler's account (journal of Tycho's illness, written within days): at a dinner in
    Prague on 13 October 1601 Tycho held his urine longer than courtesy demanded; back home he could hardly pass urine;
    sleepless nights, painful urination, fever, delirium; died 24 October 1601 (eleven days later), aged 54.
    LiveScience, "Tycho Brahe Died from Pee, Not Poison" (2012) https://www.livescience.com/24835-astronomer-tycho-brahe-death.html
    Scientific American blog, "Cold Case Files: Tycho Brahe Not Poisoned After All"
    https://www.scientificamerican.com/blog/cocktail-party-physics/cold-case-files-tycho-brahe-not-poisoned-after-all/
    Atlas of Science, "A famous astronomer, a full bladder, and the heavens revealed" (summary of Wyner LM, Urologic demise
    of astronomer Tycho Brahe: a cosmic case of urinary retention. Urology 2015; PMID 26548950)
    https://atlasofscience.org/a-famous-astronomer-a-full-bladder-and-the-heavens-revealed/
  - The 2010 exhumation (Czech-Danish team, Jens Vellev; analyses by Kaare Lund Rasmussen): mercury in bones and beard hair
    was not high enough to have killed him, undercutting the poisoning rumour that started after the 1901 exhumation.
    AP via Phys.org (Nov 2010) https://phys.org/news/2010-11-danish-astronomer.pdf ; NBC News / LiveScience (2012) above.
  - Cause today: "burst bladder" is a legend that appeared later and is doubted (bladder rupture is rare); the accepted
    picture is acute urinary retention leading to kidney failure (uraemia), probably on top of an existing problem
    (infection, or something blocking the outlet such as an enlarged prostate; Wyner 2015 / Atlas of Science; Vellev
    called it essentially a urinary infection). The script therefore says "most likely", "like an infection or a blocked
    outlet", and flags the burst bladder as legend. The host is not named (sources differ on how they describe him);
    Kepler is shown only at the sick-bed, not at the banquet.
  - Bladder physiology: first urge at about 150-200 mL; typical adult capacity about 400-500 mL (some sources up to 600).
    Indiana University Human Physiology, "Micturition" https://iu.pressbooks.pub/humanphys/chapter/micturition/ ;
    Visible Body, "Urine storage and elimination" https://www.visiblebody.com/learn/urinary/urine-storage-and-elimination
  - Holding it: occasional holding is harmless in healthy adults; habitually delaying can over-stretch and weaken the
    bladder muscle and raise urinary infection risk; being unable to urinate with a full, painful bladder (acute urinary
    retention) is a medical emergency. NIDDK, "Urinary Retention"
    https://www.niddk.nih.gov/health-information/urologic-diseases/urinary-retention/symptoms-causes ;
    Healthdirect Australia, "Urinary retention" https://www.healthdirect.gov.au/urinary-retention ;
    Henry Ford Health, "How your bladder habits affect your health" (2024)
    https://www.henryford.com/blog/2024/01/how-your-bladder-habits-affect-your-health
Care: Tycho and Kepler are drawn as caricatures of the historical figures (Tycho's metal nose prosthesis, ruff and
moustache); the host, the doctor and the modern patient are invented, generic characters. His death is shown only as
an empty bed with Kepler grieving; the exhumation shows a closed coffin and a hair sample, never remains.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, street, PALETTES, table, lamp, candle, bed, journal, calendar, microscope, stopwatch,
                  speed_lines, spark_burst, goblet, roast, banquet_table, chamber_pot, celestial_globe, bladder_diagram,
                  hair_vial, coffin_lid, wc_door, drape_cot, stagecoach, horse, arrow, sfx, stink_lines)
from kit import blob, ink, ellipse_pts, rect_pts, glint, poly, dash_rows, INK

CAST = {
    # Tycho Brahe, 54: huge build, wide round head, balding ginger-blond sides, a giant droopy handlebar moustache, a
    # broad bulb nose with a BRASS nose plate over the bridge (his recognisable feature), white millstone ruff, bottle-green
    # doublet with gold trim colours.
    "tycho": C(seed=201, build="huge", head_w=1.22, head_h=1.0, jaw=0.55, lump=0.08, hair="sides", hair_color="#d89a4a",
               facial="big_mustache", facial_color="#e0a850", nose="bulb", nose_size=1.25, nose_metal=True, age=0.55,
               coat="#2f6a3e", coat_dark="#1e4a2a", shirt="#e8b83a", collar="ruff", collar_color="#f6f2e6",
               trousers="#3a2230", skin="#f4b092", skin_dark="#c87a62", skin_light="#ffd0b8"),
    # the same man ill in bed-clothes: linen nightshirt, no ruff
    "tycho_ill": C(seed=201, build="huge", head_w=1.22, head_h=1.0, jaw=0.55, lump=0.08, hair="sides", hair_color="#d89a4a",
                   facial="big_mustache", facial_color="#e0a850", nose="bulb", nose_size=1.25, nose_metal=True, age=0.6,
                   coat="#eae2cc", coat_dark="#c4b896", shirt="#f4ecd8", collar="none", trousers="#c4b896",
                   skin="#e8b8a0", skin_dark="#b88470", skin_light="#fcd8c4"),
    # Johannes Kepler, 29: thin, narrow tall head, slick black hair, pointed goatee + moustache, long nose, black doublet
    # with a small ruff.
    "kepler": C(seed=202, build="thin", head_w=0.84, head_h=1.22, jaw=0.3, lump=0.05, hair="slick", hair_color="#1f1a1e",
                facial="goatee", facial_color="#1f1a1e", nose="long", nose_size=1.2, age=0.25, coat="#2a2436",
                coat_dark="#18141f", shirt="#c8ccd6", collar="ruff", collar_color="#efe8d8", trousers="#1f1a24",
                skin="#f0c0a0", skin_dark="#c08a70", skin_light="#ffdcc4"),
    # invented host: short, huge round head, big square jaw, hook nose, crimson plumed beret, violet velvet, gold ring
    "host": C(seed=203, build="short", head_w=1.3, head_h=0.95, jaw=0.85, lump=0.12, hair="sides", hair_color="#5a3420",
              facial="sideburns", facial_color="#5a3420", hat="beret", hat_color="#b8283a", hat_feather="#f4f0e6",
              nose="hook", nose_size=1.5, age=0.5, coat="#5a2a7a", coat_dark="#3a1a52", shirt="#f4ecd8", collar="ruff",
              collar_color="#f4ecd8", trousers="#2a1a30", ring=True, skin="#e89a7a", skin_dark="#b86a54", skin_light="#ffbea0"),
    # invented modern doctor: normal build, oval head, red curly mop, round glasses, white coat over a teal top
    "doc": C(seed=204, build="normal", head_w=0.95, head_h=1.1, jaw=0.35, lump=0.04, hair="mop", hair_color="#c8402a",
             glasses="round", glasses_color="#2a3a5a", nose="long", nose_size=0.9, age=0.3, coat="#f4f6f2",
             coat_dark="#c8d0cc", shirt="#2aa0a0", collar="none", trousers="#2a3a5a",
             skin="#a8705a", skin_dark="#7a4c3c", skin_light="#c8907a"),
    # invented modern "you": short, wide flat head, black flat-top, bulb nose, mustard hoodie with a plaid shirt, cap
    "you": C(seed=205, build="short", head_w=1.25, head_h=0.88, jaw=0.5, lump=0.06, hair="slick", hair_color="#1a1a22",
             hat="cap", hat_color="#2a8a5a", nose="bulb", nose_size=1.1, age=0.1, coat="#e8a830", coat_dark="#b87a1e",
             shirt="#f4ecd8", pattern="plaid", pattern_color="#d42a3a", collar="none", trousers="#2a3a6a",
             skin="#d89a74", skin_dark="#a86a4c", skin_light="#f4b892"),
}

BQ = PALETTES["banquet"]
BC = PALETTES["bedchamber"]
CR = PALETTES["crypt"]
CL = PALETTES["clinic10"]


# --- sets ------------------------------------------------------------------
def hall():
    """Banquet hall at night: crimson walls, tall windows, a gold-framed portrait shape, candle light."""
    back = blob(rect_pts(560, 260, 380, 460, 2), "#e8b83a", 6, 1001) + blob(rect_pts(600, 300, 300, 380, 2), "#3a2a4a", 4, 1002) \
        + blob(ellipse_pts(750, 450, 70, 90, 12, 1003), "#c89070", 3, 1004)
    return interior("banquet", 1005, windows=((130, 380, 220, 420), (1150, 380, 220, 420)), night=True, extras_back=back)


def prague():
    """Prague street at night; the coach takes him home."""
    return street("night", 1010, extras_mid=stagecoach(820, 1720, 1011, body="#2f6a3e", trim="#e8b83a")
                  + horse(340, 1720, 1012, coat="#4a2a1e", s=1.0, phase=0.3))


def chamber():
    """Tycho's bed-chamber: teal walls, the star globe, a bed, a candle on a side table."""
    back = celestial_globe(1200, 760, 130, 1020)
    mid = table(80, 1500, 300, BC, 1021, top="#6a3a24") + candle(230, 1500, 1022)
    return interior("bedchamber", 1024, windows=((560, 360, 240, 340),), night=True, extras_back=back, extras_mid=mid)


def crypt():
    """2010: the church crypt turned into a lab: violet stone, cool light, a lamp, a closed coffin."""
    back = dash_rows(0, 100, 1500, 1200, 12, 1030, 90, 30, 3.0, INK, 0.25)
    mid = lamp(760, 700, 1031) + table(880, 1640, 520, CR, 1032, top="#c8ccd6") + microscope(1180, 1640, 0.9, 1033)
    return interior("crypt", 1034, windows=(), night=True, extras_back=back, extras_mid=mid)


def clinic():
    """Modern clinic: coral wall, a bladder chart on the wall, a desk."""
    back = bladder_diagram(1060, 620, 170, 1040, fill=0.6, sensors=True)
    mid = table(120, 1620, 420, CL, 1041, top="#e8eef4")
    return interior("clinic10", 1042, windows=((140, 360, 260, 340),), extras_back=back, extras_mid=mid)


def corridor():
    """Modern corridor with the one restroom door: busy."""
    back = wc_door(560, 520, 380, 820, 1050, busy=True)
    return interior("clinic10", 1051, windows=(), extras_back=back)


SETS = dict(hall=hall, prague=prague, chamber=chamber, crypt=crypt, clinic=clinic, corridor=corridor)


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


# the banquet table hides everyone from the waist down
TABLE = banquet_table(120, 1740, 1260, BQ, 1060, drop=640)


def sickbed(x, y, s):
    """Blanket of the sick-bed drawn over an actor standing in the 'slump'/'hold' pose so only the chest up shows."""
    return drape_cot(x - 380 * s / 0.84, y - 640 * s, 760 * s / 0.84, 1070, sheet="#8a3a4a", frame="#3a2418")


def sweat(x, y, k=1.0, seed=1090):
    """Three blue sweat drops flying off a worried head."""
    out = ""
    for i, (dx, dy, r) in enumerate(((0, 0, 1.0), (-40, 70, 0.7), (380, 30, 0.85))):
        px, py, rr = x + dx * k, y + dy * k, 16 * r * k
        out += blob([(px, py - rr * 2.2), (px + rr, py), (px, py + rr), (px - rr, py)], "#7ac8f4", 3.5, seed + i)
        out += glint(px - rr * 0.3, py - rr * 0.2, rr * 0.5)
    return out

TX, TY, TS = 760, 2260, 0.82      # Tycho at the table

LINES = [
    "Prague, 1601. Europe's most famous astronomer is bursting to pee, and he won't leave the table.",
    "Tycho Brahe, the man with the metal nose, is a banquet guest.",
    "Leaving the table would be rude. So he holds it. And holds it.",
    "Back home, he can barely pee at all.",
    "Eleven days of pain, fever and delirium later, he is dead.",
    "Legend says his bladder burst. Doctors doubt it.",
    "Poison, people whispered. But 2010 tests on his remains found too little mercury to kill him.",
    "Most likely, an infection or a blockage was already there. Holding it tipped him into urinary retention, "
    "and his kidneys failed.",
    "So what does holding it do to you? Your bladder stretches like a balloon.",
    "About two hundred millilitres in, stretch sensors nudge your brain. Most adults hold four to five hundred.",
    "Now and then, that's fine. As a habit, it can weaken the bladder and invite infections.",
    "But suddenly can't pee at all, with a painful, swollen belly? That's an emergency.",
    "So when you need to go, go. And if you can't go, get medical help right away.",
]

SHOTS = [
    # 0 hook: Tycho squirms at the table while the host toasts; close-up; goblet insert
    dict(line=0, set="hall", frac=1, cam=wide(760, 1560, 0.94, 1.04), life="embers",
         actors=[A("tycho", TX, TY, TS, expr=[(0, "fear"), (0.5, "shock")], pose="hold", shake=3),
                 A("host", 1220, 2250, 0.72, expr=[(0, "joy"), (0.6, "smug")], pose="arms_up", flip=True)],
         props=TABLE + sweat(600, 1200, 0.8)),
    dict(line=0, set="hall", frac=0.8, cam=close(TX, TY, TS, 1.75, dx=15), life="embers",
         actors=[A("tycho", TX, TY, TS, expr=[(0, "fear"), (0.4, "angry"), (0.8, "fear")], pose="hold", shake=4)],
         props=TABLE + sweat(560, 1220, 1.0)),
    # 1 who: close on the brass nose, then the star globe insert, then wide with the host
    dict(line=1, set="hall", frac=1, cam=dict(z=(2.4, 2.7), c0=(TX, head_y(TY, TS) + 50), c1=(TX + 10, head_y(TY, TS) + 40)),
         life="embers", actors=[A("tycho", TX, TY, TS, expr=[(0, "neutral"), (0.5, "smug")], pose="point", nod=1)], props=TABLE),
    dict(line=1, set="chamber", frac=0.7, cam=dict(z=(2.0, 2.3), c0=(1200, 800), c1=(1180, 760)), back_depth=1.0, life="dust"),
    dict(line=1, set="hall", frac=0.8, cam=wide(760, 1540, 0.9, 0.98), life="embers",
         actors=[A("host", 1230, 2250, 0.72, expr=[(0, "smug"), (0.5, "joy")], pose="point", flip=True),
                 A("tycho", 560, TY, TS, expr=[(0, "joy"), (0.6, "fear")], pose="hold")],
         props=TABLE),
    # 2 he holds it: the host close, then Tycho clenched, then the roast insert
    dict(line=2, set="hall", frac=0.8, cam=close(980, 2250, 0.8, 1.75, dx=-15), life="embers",
         actors=[A("host", 980, 2250, 0.8, expr=[(0, "joy"), (0.5, "smug")], pose="arms_up", flip=True)], props=TABLE),
    dict(line=2, set="hall", frac=1, cam=close(TX, TY, TS, 1.6, dx=20), life="embers",
         actors=[A("tycho", TX, TY, TS, expr=[(0, "angry"), (0.5, "fear"), (0.8, "shock")], pose="hold", shake=5)],
         props=TABLE),
    dict(line=2, set="hall", frac=0.6, cam=dict(z=(2.2, 2.5), c0=(760, 1700), c1=(740, 1690)), life="embers",
         props=TABLE + stopwatch(930, 1560, 100, 1081, hand=0.9, wedge=0.9)),
    # 3 back home: the coach, then the chamber pot insert, then Tycho in bed
    dict(line=3, set="prague", frac=0.8, cam=dict(z=(0.95, 1.05), c0=(900, 1450), c1=(650, 1460)), life="dust"),
    dict(line=3, set="chamber", frac=0.6, cam=dict(z=(2.1, 2.3), c0=(1080, 1900), c1=(1100, 1880)), life="dust",
         props=chamber_pot(1100, 2060, 1.3, 1082)),
    dict(line=3, set="chamber", frac=1, cam=close(820, 2240, 0.8, 1.65, dx=15), life="dust",
         actors=[A("tycho_ill", 820, 2240, 0.8, expr=[(0, "fear"), (0.5, "grief")], pose=[(0, "hold"), (0.5, "slump")], shake=2)],
         props=sickbed(820, 2240, 0.8)),
    # 4 eleven days: calendar insert, Kepler at the bedside, then grief over the empty bed
    dict(line=4, set="chamber", frac=0.8, cam=dict(z=(1.7, 1.9), c0=(760, 900), c1=(760, 880)), back_depth=1.0, life="dust",
         props=calendar(760, 640, 520, 1083, crossed=7, header="#2a5a5e")),
    dict(line=4, set="chamber", frac=1, cam=wide(760, 1540, 0.9, 0.98), life="dust",
         actors=[A("tycho_ill", 520, 2240, 0.78, expr=[(0, "grief"), (0.5, "blink")], pose="slump"),
                 A("kepler", 1140, 2250, 0.8, expr=[(0, "fear"), (0.5, "grief")], pose="hold", flip=True)],
         props=sickbed(520, 2240, 0.78)),
    dict(line=4, set="chamber", frac=0.8, cam=close(1000, 2250, 0.82, 1.7, dx=-15), life="dust",
         actors=[A("kepler", 1000, 2250, 0.82, expr="grief", pose="slump", flip=True)]),
    # 5 legend: diagram of a swollen bladder, then the doctor shaking her head
    dict(line=5, set="chamber", frac=1, cam=dict(z=(1.2, 1.35), c0=(760, 1300), c1=(760, 1260)), back_depth=1.0, life="dust",
         props=bladder_diagram(760, 1300, 300, 1084, fill=0.95, swollen=True)),
    dict(line=5, set="clinic", frac=0.8, cam=close(760, 2250, 0.82, 1.7, dx=15), life="dust",
         actors=[A("doc", 760, 2250, 0.82, expr=[(0, "smug"), (0.5, "neutral")], pose="point", nod=1)]),
    # 6 poison: the 2010 crypt-lab wide with the coffin, the hair-vial insert, a scientist's reaction
    dict(line=6, set="crypt", frac=1, cam=wide(760, 1560, 0.9, 1.0), life="dust",
         actors=[A("doc", 480, 2260, 0.76, expr=[(0, "neutral"), (0.5, "smug")], pose="hold")],
         props=coffin_lid(180, 1980, 620, 1085)),
    dict(line=6, set="crypt", frac=0.7, cam=dict(z=(2.3, 2.6), c0=(1020, 1480), c1=(1040, 1460)), life="dust",
         props=hair_vial(1020, 1640, 1086, h=300) + glint(1060, 1300, 30)),
    dict(line=6, set="crypt", frac=0.8, cam=close(900, 2260, 0.8, 1.7, dx=-15), life="dust",
         actors=[A("doc", 900, 2260, 0.8, expr=[(0, "shock"), (0.5, "smug")], pose="point", flip=True)]),
    # 7 most likely: blocked-outlet diagram with kidneys, then Kepler writing it all down, then the doctor explains
    dict(line=7, set="clinic", frac=1, cam=dict(z=(1.15, 1.3), c0=(760, 1250), c1=(760, 1300)), back_depth=1.0, life="dust",
         props=bladder_diagram(760, 1300, 260, 1087, fill=0.9, swollen=True, blocked=True, kidneys=True)),
    dict(line=7, set="chamber", frac=0.8, cam=dict(z=(1.05, 1.15), c0=(560, 1560), c1=(620, 1520)), life="dust",
         actors=[A("kepler", 640, 2250, 0.8, expr=[(0, "grief"), (0.6, "neutral")], pose="point", nod=1)]),
    # 8 you: the corridor, the busy restroom door, you squirm; then a balloon-bladder insert
    dict(line=8, set="corridor", frac=1, cam=wide(760, 1540, 0.9, 1.0), life="dust",
         actors=[A("you", 1120, 2270, 0.8, expr=[(0, "neutral"), (0.4, "fear")], pose="hold", shake=3, flip=True)]),
    dict(line=8, set="clinic", frac=0.8, cam=dict(z=(1.3, 1.5), c0=(760, 1300), c1=(760, 1280)), back_depth=1.0, life="dust",
         props=bladder_diagram(760, 1300, 260, 1089, fill=0.6)),
    # 9 numbers: the sensor chart on the wall (doctor points), then you, close, shock
    dict(line=9, set="clinic", frac=0.7, cam=close(620, 2250, 0.82, 1.6, dx=15), life="dust",
         actors=[A("doc", 620, 2250, 0.82, expr=[(0, "neutral"), (0.5, "smug")], pose="point", nod=1)]),
    dict(line=9, set="clinic", frac=1, cam=dict(z=(1.75, 1.95), c0=(1040, 680), c1=(1060, 640)), back_depth=1.0, life="dust"),
    dict(line=9, set="corridor", frac=1, cam=close(760, 2270, 0.84, 1.75, dx=-15), life="dust",
         actors=[A("you", 760, 2270, 0.84, expr=[(0, "fear"), (0.5, "shock")], pose="hold", shake=4)]),
    # 10 habit: you relieved (door free), then the doctor warns, the habit insert
    dict(line=10, set="corridor", frac=0.8, cam=wide(760, 1540, 0.95, 0.88), life="dust",
         actors=[A("you", 420, 2270, 0.8, expr=[(0, "joy"), (0.6, "smug")], pose="arms_up")]),
    dict(line=10, set="clinic", frac=1, cam=close(760, 2250, 0.82, 1.7, dx=15), life="dust",
         actors=[A("doc", 760, 2250, 0.82, expr=[(0, "neutral"), (0.4, "angry")], pose="point", nod=1)]),
    # 11 emergency: swollen blocked bladder insert, then you in pain
    dict(line=11, set="clinic", frac=0.8, cam=dict(z=(1.25, 1.45), c0=(760, 1300), c1=(760, 1300)), back_depth=1.0, life="dust",
         props=bladder_diagram(760, 1300, 260, 1090, fill=1.0, swollen=True, blocked=True)
         + spark_burst(1050, 1010, 80, 1091, color="#d42a3a")),
    dict(line=11, set="clinic", frac=1, cam=wide(760, 1540, 0.92, 1.0), life="dust",
         actors=[A("you", 520, 2270, 0.8, expr=[(0, "fear"), (0.5, "shock")], pose="slump", shake=3),
                 A("doc", 1120, 2250, 0.78, expr=[(0, "shock"), (0.5, "angry")], pose="point", flip=True)]),
    # 12 closing: Tycho, close, raising his goblet; then pull back from the hall
    dict(line=12, set="hall", frac=0.8, cam=close(TX, TY, TS, 1.7, dx=-15), life="embers",
         actors=[A("tycho", TX, TY, TS, expr=[(0, "smug"), (0.5, "joy")], pose="point", nod=1)], props=TABLE),
    dict(line=12, set="corridor", frac=1, cam=dict(z=(1.1, 0.88), c0=(760, 1600), c1=(760, 1520)), life="dust",
         actors=[A("you", 980, 2270, 0.8, expr="joy", pose="arms_up", flip=True),
                 A("doc", 420, 2250, 0.76, expr="smug", pose="point")]),
]

EPISODE = dict(
    id="h010-holdpee",
    title="What Happens If You Hold Your Pee Too Long?",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="hall", word="BURSTING", color="#fff04a", z=1.55, c=(TX, 1430), word_y=60,
                   actors=[A("tycho", TX, TY, TS, expr="shock", pose="hold", shake=3)],
                   props=TABLE + sweat(560, 1220, 1.0) + speed_lines(420, 1060, 420, 1420, 3, 1092, 60)
                   + speed_lines(1100, 1060, 1100, 1420, 3, 1093, 60)),
)
