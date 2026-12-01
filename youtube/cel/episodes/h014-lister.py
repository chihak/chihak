"""h014: Joseph Lister, carbolic acid and James Greenlees. Glasgow Royal Infirmary, 12 August 1865.

Stream A ("Medical History in 60 Seconds").

Facts checked against:
  - James Greenlees, aged 11, was admitted to Glasgow Royal Infirmary on 12 August 1865 with a compound (open) fracture
    of the left lower leg after a cart ran over it. Lister dressed the wound with lint soaked in carbolic acid (phenol);
    the dressing was renewed repeatedly; the boy was discharged after six weeks, healed. Compound fractures then often
    meant amputation.
    Royal College of Physicians and Surgeons of Glasgow, Lister exhibition, "Lister's antiseptic practice"
    https://heritage.rcpsg.ac.uk/exhibits/show/lister-exhibition/lister-antiseptic-practice ;
    History Today, "Lister pioneers antiseptic surgery in Glasgow" https://www.historytoday.com/node/53700 ;
    Hektoen International (2017), "Joseph Lister and the story of antiseptic surgery"
    https://hekint.org/2017/01/22/joseph-lister-and-the-story-of-antiseptic-surgery/ ;
    Lister J. On a new method of treating compound fracture, abscess, etc. Lancet 1867;89:326-329 (first of a series,
    March-July 1867). Sources differ on "cart" vs "wagon wheel"; the script says "cart".
  - Pasteur and Carlisle: in 1864-65 Lister's Glasgow colleague, the chemistry professor Thomas Anderson, drew his
    attention to Louis Pasteur's work on fermentation and putrefaction by living micro-organisms; Lister's 1867 paper
    says he was struck by reports of carbolic acid's effect on the sewage of Carlisle.
    Lister J. On the antiseptic principle in the practice of surgery. Lancet 1867 (Fordham Modern History Sourcebook
    https://sourcebooks.web.fordham.edu/mod/1867lister.asp) ; BMJ obituary 1912 https://www.bmj.com/content/2/2189/1844.full.pdf.
  - Amputation mortality on Lister's Glasgow wards (his 1870 Lancet paper): 16 deaths in 35 amputations before
    antisepsis (1864-66) vs 6 in 40 after (1867-69), i.e. about 45% -> 15% ("nearly one in two" -> "about one in seven").
    Contemporaries disputed his statistics; the script says many surgeons scoffed.
    Troehler U. Statistics and the British controversy about the effects of Joseph Lister's system of antisepsis for
    surgery, 1867-1890. J R Soc Med 2015;108(7):280-287 (PMC4530413), James Lind Library
    https://www.jameslindlibrary.org/articles/statistics-and-the-british-controversy-about-the-effects-of-joseph-listers-system-of-antisepsis-for-surgery-1867-1890/
  - Pre-Lister surgery: surgeons operated in old frock coats stiff with blood and pus; pus was widely called
    "laudable". RCS England library blog "Frock coats to scrubs"
    https://www.rcseng.ac.uk/library-and-publications/library/blog/frock-coats-to-scrubs ;
    Science History Institute, Distillations, "From barbers and butchers to modern surgeons"
    https://www.sciencehistory.org/stories/magazine/from-barbers-and-butchers-to-modern-surgeons
  - The carbolic spray (used from about 1871): at a congress in Berlin in 1890 Lister said, "As regards the spray, I
    feel ashamed that I should ever have recommended it." Hektoen International (above); Pennington TH, Listerism, its
    decline and its persistence, Med Hist 1995;39:35-60 (Cambridge Core).
  - Listerine: formulated in St Louis in 1879 by Dr Joseph Lawrence as a surgical antiseptic and named in Lister's
    honour; later licensed to Jordan Wheat Lambert and sold as a mouthwash. Smithsonian NMAH object record
    https://www.si.edu/object/listerine:nmah_1170944 ; Grace's Guide https://gracesguide.co.uk/Listerine ;
    Mental Floss, "10 intriguing facts about Joseph Lister".
Care: Lister and Anderson are drawn as caricatures of the historical figures; James is drawn as a generic boy in a
flat cap (no portrait exists). The injury is never shown: a falling boy and a cart, then a clean dressing on a
splinted leg. The pre-Lister surgeon, the nurse and the London sceptic are generic. No blood anywhere.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, street, outdoor, PALETTES, table, lamp, candle, window, door, journal, microscope, petri_dish,
                  oxcart, horse, speed_lines, instrument_tray, op_table, calendar, stink_lines, spark_burst,
                  bow_saw, carbolic_bottle, big_bed, leg_dressing, sewer_outfall, germ_cloud, carbolic_spray, odds_card,
                  mouthwash_bottle, open_journal, letters)
from kit import blob, ink, ellipse_pts, rect_pts, glint, poly, dots, INK

CAST = {
    # Joseph Lister, 38: tall-thin, long face, a long straight nose (his feature) framed by dark brown mutton-chop
    # side-whiskers, slicked hair, bottle-green frock coat, black cravat.
    "lister": C(seed=241, build="thin", head_w=0.9, head_h=1.2, jaw=0.45, lump=0.04, hair="slick", hair_color="#4a2a1a",
                facial="sideburns", facial_color="#4a2a1a", nose="long", nose_size=1.4, age=0.35, coat="#2a5a3a",
                coat_dark="#1a3e26", shirt="#f8f4ea", collar="cravat", collar_color="#1d1a22", trousers="#3a3a44",
                skin="#f4c4a8", skin_dark="#c48a74", skin_light="#ffe0cc"),
    # James Greenlees, 11 (generic boy, no portrait): short, round head, ginger hair under a grey tweed flat cap (his
    # feature), small button nose, blue jacket, brown trousers.
    "james": C(seed=242, build="short", head_w=1.1, head_h=0.98, jaw=0.2, lump=0.03, hair="sides", hair_color="#d0642a",
               hat="cap", hat_color="#6a6a5a", nose="bulb", nose_size=0.75, age=0.0, coat="#3a5aa0", coat_dark="#264080",
               shirt="#f4ecd8", collar="none", trousers="#6a4a2a",
               skin="#f6ccb0", skin_dark="#d09478", skin_light="#ffe4d0"),
    # pre-Lister surgeon (generic): huge build, bald with grey tufts, a white walrus moustache (his feature), red bulb
    # nose, old brown frock coat.
    "oldsurg": C(seed=243, build="huge", head_w=1.2, head_h=0.95, jaw=0.7, lump=0.09, hair="sides", hair_color="#9a968e",
                 facial="big_mustache", facial_color="#f2eee6", nose="bulb", nose_size=1.45, age=0.75, coat="#4a3222",
                 coat_dark="#2e1e14", shirt="#d8ccb0", collar="cravat", collar_color="#6a2a1a", trousers="#2a2420",
                 skin="#e8a088", skin_dark="#b86c58", skin_light="#ffc0a8"),
    # Thomas Anderson, chemist: normal build, white beard, round spectacles (his feature), hook nose, plum coat.
    "anderson": C(seed=244, build="normal", head_w=1.02, head_h=1.08, jaw=0.5, lump=0.06, hair="sides", hair_color="#e8e4dc",
                  facial="beard", facial_color="#eeeae2", nose="hook", nose_size=1.15, age=0.6, glasses="round",
                  glasses_color="#3a2418", coat="#7a3a6a", coat_dark="#54244a", shirt="#f4ecd8", collar="cravat",
                  collar_color="#e8b83a", trousers="#2a2a34", skin="#f0c0a0", skin_dark="#c48a72", skin_light="#ffdcc4"),
    # ward nurse (generic): normal build, black hair under a white bonnet, long nose, navy dress, white apron.
    "nurse": C(seed=245, build="normal", head_w=0.96, head_h=1.06, jaw=0.3, lump=0.04, hair="bonnet_hair", hair_color="#1d1a22",
               hat="bonnet", hat_color="#f8f4ea", nose="long", nose_size=1.05, age=0.3, coat="#2a3a6a", coat_dark="#1a2648",
               shirt="#f8f4ea", collar="apron", trousers="#1a2648",
               skin="#b87a5a", skin_dark="#8a5240", skin_light="#d8987a"),
    # London sceptic (generic): tall-thin, black top hat (his feature), goatee, square specs, mustard waistcoat plaid.
    "sceptic": C(seed=246, build="thin", head_w=0.88, head_h=1.12, jaw=0.3, lump=0.05, hair="slick", hair_color="#2a1a14",
                 hat="top", hat_color="#1d1a22", facial="goatee", facial_color="#2a1a14", nose="hook", nose_size=1.3,
                 age=0.5, glasses="square", glasses_color="#1d1a22", coat="#1f2a3a", coat_dark="#121a26", shirt="#f4ecd8",
                 pattern="plaid", pattern_color="#e8b83a", collar="cravat", collar_color="#a8182a", trousers="#2a2a34",
                 skin="#f2c4a4", skin_dark="#c48a72", skin_light="#ffdcc4"),
}

GL = PALETTES["glasgow1865"]
OT = PALETTES["oldtheatre"]
LS = PALETTES["listerstudy"]
LW = PALETTES["listerward"]
SR = PALETTES["sprayroom"]
LC = PALETTES["lancetclub"]

BX, BY, BW = 220, 1790, 640       # big bed: mattress left-top and width
JX, JY, JS = 520, 2160, 0.78      # James sitting up in it
BED_FRONT = big_bed(BX, BY, BW, 1400, blanket="#c8463a")


# --- sets ------------------------------------------------------------------
def glasgow():
    """A Glasgow street, 1865: sandstone tenements, a cart and horse."""
    mid = oxcart(1080, 1900, 1410, GL, ox=False) + horse(700, 1900, 1411, coat="#4a3226", s=0.9)
    return street("glasgow1865", 1412, extras_mid=mid)


def oldtheatre():
    """Pre-Lister operating room: dim brown walls, a scrubbed wooden table, a bucket of sawdust, instruments."""
    mid = op_table(560, 1700, 620, OT, 1420, sheet="#c8b890") + instrument_tray(1180, 1660, 1421)
    back = lamp(760, 420, 1422)
    return interior("oldtheatre", 1423, windows=((1150, 260, 220, 380),), extras_back=back, extras_mid=mid)


def study():
    """Lister's study at night: a desk lamp, microscope and papers."""
    mid = table(780, 1640, 600, LS, 1430, top="#7a4426") + microscope(1180, 1600, 0.7, 1431) \
        + candle(860, 1640, 1433)
    return interior("listerstudy", 1434, windows=((120, 300, 260, 380),), night=True, extras_mid=mid)


def carlisle():
    """Carlisle, 1864: a sewer arch draining into a ditch beside green fields."""
    mid = sewer_outfall(520, 1500, 1440) + stink_lines(520, 1180, 220, 1441, color="#8ab84a", n=4)
    return outdoor("carlisle", 1442, horizon=1150, ridges=2, sun=(1180, 300), extras_mid=mid)


def ward():
    """Lister's ward at Glasgow Royal Infirmary: blue walls, tall windows, a big iron cot."""
    mid = big_bed(BX, BY, BW, 1450, part="back") + table(1080, 1680, 260, LW, 1451, top="#e8e4dc") \
        + carbolic_bottle(1200, 1680, 1452, s=0.7)
    return interior("listerward", 1453, windows=((80, 260, 220, 420), (1180, 260, 220, 420)),
                    doors=((640, 560, 340, 790, False),), extras_mid=mid)


def sprayroom():
    """Lister's operating room in the 1870s: coral walls, the carbolic spray on its tripod hissing mist."""
    mid = op_table(560, 1720, 620, SR, 1460, sheet="#eef4f2") + carbolic_spray(1180, 1900, 1461, s=1.15)
    return interior("sprayroom", 1462, windows=((180, 260, 240, 380),), extras_mid=mid)


def club():
    """A London medical society room: dark walls, a portrait frame, journals on the table."""
    back = blob(rect_pts(560, 300, 380, 460, 2), "#c89a3a", 6, 1470) + blob(rect_pts(600, 340, 300, 380, 2), "#5a4a3a", 4, 1471)
    mid = table(380, 1680, 740, LC, 1472, top="#6a3a20", cloth="#2a5a3a") + open_journal(760, 1570, 300, 1473)
    return interior("lancetclub", 1474, windows=((1180, 260, 220, 380),), extras_back=back, extras_mid=mid)


SETS = dict(glasgow=glasgow, oldtheatre=oldtheatre, study=study, carlisle=carlisle, ward=ward, sprayroom=sprayroom,
            club=club)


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


def insert(x, y, z0=2.2, z1=2.5, dx=20, dy=-20):
    return dict(z=(z0, z1), c0=(x, y), c1=(x + dx, y + dy))


LINES = [
    "Glasgow, 1865. A cart rolls over an eleven-year-old's leg. The broken bone pokes through the skin.",
    "That usually means the saw. Nearly half of Lister's amputation patients died.",
    "Surgeons wore old coats crusted with blood. Pus was called laudable.",
    "Professor Joseph Lister suspects something invisible.",
    "A chemist friend shows him Louis Pasteur's work: living germs make things rot.",
    "And the town of Carlisle had tamed its sewage stink with carbolic acid.",
    "So for the boy, James Greenlees, Lister tries it: lint soaked in carbolic acid.",
    "The dressing is changed again and again. No rot. No fever.",
    "Six weeks later, James walks out on both legs.",
    "In 1867, Lister publishes. Many surgeons scoff.",
    "But his amputation deaths fall from nearly one in two to about one in seven.",
    "His carbolic spray? He later said he was ashamed he'd ever recommended it.",
    "The twist? In 1879, an antiseptic was named after him: Listerine.",
    "Clean hands, clean tools, clean wounds: modern surgery starts with Lister.",
]

LX, LY, LSC = 1150, 2240, 0.8     # Lister standing right of the bed, facing it (flip)

SHOTS = [
    # 0 hook: the street, James knocked down by the cart; close on his face; insert of the cart wheel
    dict(line=0, set="glasgow", frac=1, cam=wide(760, 1450, 0.9, 1.0), life="dust",
         actors=[A("james", 540, 2200, 0.72, expr=[(0, "neutral"), (0.35, "shock"), (0.7, "fear")], pose="arms_up",
                   shake=4, tilt=0.06, lean=-0.12)],
         props=speed_lines(800, 1500, 1350, 1520, 4, 1480, 80) + spark_burst(680, 1900, 120, 1481, color="#fff04a")),
    dict(line=0, set="glasgow", frac=0.8, cam=close(560, 2200, 0.78, 1.75, dx=15), life="dust",
         actors=[A("james", 560, 2200, 0.78, expr=[(0, "shock"), (0.5, "fear")], pose="arms_up", shake=5, lean=-0.06)]),
    dict(line=0, set="glasgow", frac=0.6, cam=insert(1250, 1780, 2.1, 2.4, dx=-30, dy=-10), life="dust"),
    # 1 the saw insert in the old theatre; wide with the old surgeon and the nurse recoiling
    dict(line=1, set="oldtheatre", frac=0.7, cam=insert(760, 1640, 1.7, 1.9, dx=30, dy=-10), life="dust",
         props=instrument_tray(760, 1700, 1502) + bow_saw(520, 1650, 1482, angle=-0.05, s=1.1)),
    dict(line=1, set="oldtheatre", frac=1, cam=wide(760, 1480, 0.92, 1.0), life="dust",
         actors=[A("oldsurg", 980, 2250, 0.82, expr=[(0, "smug"), (0.6, "joy")], pose="hold", flip=True),
                 A("nurse", 380, 2240, 0.76, expr=[(0, "neutral"), (0.5, "grief")], pose="slump")],
         props=bow_saw(1120, 1720, 1483, angle=-1.2, s=0.8)),
    # 2 coats crusted with blood: old surgeon close (stains on the coat); Lister's disgusted reaction
    dict(line=2, set="oldtheatre", frac=1, cam=close(760, 2260, 0.86, 1.6, dx=-15), life="dust",
         actors=[A("oldsurg", 760, 2260, 0.86, expr=[(0, "joy"), (0.5, "smug")], pose="point", nod=1)],
         props=dots(560, 1700, 960, 2000, 26, 1484, 14, "#5a1a14", 0.55)),
    dict(line=2, set="oldtheatre", frac=0.8, cam=close(460, 2240, 0.8, 1.75, dx=15), life="dust",
         actors=[A("lister", 460, 2240, 0.8, expr=[(0, "neutral"), (0.4, "shock"), (0.75, "angry")], pose="hold")]),
    # 3 Lister in his study at night, thinking; then the microscope insert
    dict(line=3, set="study", frac=1, cam=wide(700, 1450, 0.92, 1.0), life="dust",
         actors=[A("lister", 520, 2240, 0.8, expr=[(0, "neutral"), (0.5, "angry"), (0.85, "smug")], pose="hold", nod=1)]),
    dict(line=3, set="study", frac=0.7, cam=insert(1180, 1470, 1.9, 2.15, dx=-20, dy=10), life="dust"),
    # 4 Anderson shows him Pasteur; germ swarm insert; Lister's reaction
    dict(line=4, set="study", frac=1, cam=close(1020, 2240, 0.8, 1.6, dx=15), life="dust",
         actors=[A("anderson", 1020, 2240, 0.8, expr=[(0, "smug"), (0.5, "joy")], pose="point", flip=True, nod=1)],
         props=open_journal(640, 1640, 340, 1485, angle=0.1)),
    dict(line=4, set="study", frac=0.8, cam=insert(760, 1300, 2.0, 2.3, dx=20, dy=-20), life="dust",
         props=blob(ellipse_pts(760, 1300, 330, 330, 18, 1486), "#f4ead2", 6, 1487)
         + petri_dish(760, 1380, 200, 1488, colonies=6) + germ_cloud(760, 1240, 260, 1489, n=16)),
    dict(line=4, set="study", frac=0.8, cam=wide(780, 1450, 0.95, 1.03), life="dust",
         actors=[A("lister", 480, 2240, 0.8, expr=[(0, "shock"), (0.5, "joy")], pose="arms_up"),
                 A("anderson", 1080, 2240, 0.8, expr=[(0, "joy"), (0.5, "smug")], pose="hold", flip=True)]),
    # 5 Carlisle sewer (prop wide, the stink), then the brown bottle tipping in, then Lister smug
    dict(line=5, set="carlisle", frac=1, cam=dict(z=(1.15, 1.3), c0=(650, 1500), c1=(620, 1460)), life="dust",
         props=carbolic_bottle(900, 1500, 1490, s=1.3, tip=-0.9, drops=True)),
    dict(line=5, set="ward", frac=0.8, cam=close(LX, LY, LSC, 1.75, dx=-15), life="dust",
         actors=[A("lister", LX, LY, LSC, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", flip=True, nod=1)],
         props=carbolic_bottle(LX - 230, 1820, 1491, s=0.8)),
    # 6 James in the bed with Lister and the nurse; dressing insert; James close
    dict(line=6, set="ward", frac=1, cam=wide(760, 1500, 0.9, 0.98), life="dust",
         actors=[A("james", JX, JY, JS, expr=[(0, "fear"), (0.6, "neutral")], pose="slump"),
                 A("lister", LX, LY, LSC, expr=[(0, "neutral"), (0.5, "smug")], pose="point", flip=True)],
         props=BED_FRONT),
    dict(line=6, set="ward", frac=0.9, cam=insert(740, 1680, 1.45, 1.6, dx=20, dy=-10), life="dust",
         props=blob(rect_pts(250, 1450, 1000, 520, 2), "#e8dcc4", 6, 1492)
         + leg_dressing(380, 1700, 760, 1493, foil=False) + carbolic_bottle(1180, 1640, 1494, s=0.55, tip=-0.7, drops=True)),
    dict(line=6, set="ward", frac=0.7, cam=close(JX, JY, JS, 1.9, dx=10), life="dust",
         actors=[A("james", JX, JY, JS, expr=[(0, "fear"), (0.5, "blink"), (0.8, "neutral")], pose="slump")],
         props=BED_FRONT),
    # 7 day after day: calendar insert, foil dressing insert, nurse close smiling
    dict(line=7, set="ward", frac=0.8, cam=insert(400, 1120, 1.8, 2.0, dx=20, dy=10), life="dust",
         props=calendar(380, 900, 360, 1495, crossed=6, header="#2a4a6a")),
    dict(line=7, set="ward", frac=0.8, cam=insert(740, 1680, 1.5, 1.65, dx=-20, dy=-10), life="dust",
         props=blob(rect_pts(250, 1450, 1000, 520, 2), "#e8dcc4", 6, 1496) + leg_dressing(380, 1700, 760, 1497, foil=True)),
    dict(line=7, set="ward", frac=1, cam=close(1060, 2240, 0.8, 1.7, dx=15), life="dust",
         actors=[A("nurse", 1060, 2240, 0.8, expr=[(0, "neutral"), (0.4, "smug"), (0.75, "joy")], pose="hold", flip=True, nod=1)]),
    # 8 six weeks later: James walks out past Lister; close on his grin
    dict(line=8, set="ward", frac=1, cam=wide(800, 1480, 0.92, 1.0), life="dust",
         actors=[A("james", 520, 2200, 0.74, expr=[(0, "smug"), (0.4, "joy")], pose="arms_up", move=(260, 0)),
                 A("lister", 1160, 2240, 0.8, expr=[(0, "smug"), (0.5, "joy")], pose="hold", flip=True),
                 A("nurse", 220, 2260, 0.72, expr="joy", pose="hold")]),
    dict(line=8, set="ward", frac=0.7, cam=close(700, 2200, 0.78, 1.8, dx=-15), life="dust",
         actors=[A("james", 700, 2200, 0.78, expr=[(0, "joy"), (0.6, "smug")], pose="arms_up", nod=1)]),
    # 9 The Lancet insert; the London sceptic laughing with the old surgeon
    dict(line=9, set="club", frac=0.7, cam=insert(760, 1640, 1.7, 1.9, dx=20, dy=-10), life="dust",
         props=open_journal(760, 1440, 520, 1498)),
    dict(line=9, set="club", frac=1, cam=wide(760, 1480, 0.92, 1.0), life="dust",
         actors=[A("sceptic", 480, 2240, 0.8, expr=[(0, "smug"), (0.5, "joy")], pose="point"),
                 A("oldsurg", 1080, 2260, 0.82, expr=[(0, "joy"), (0.6, "smug")], pose="arms_up", flip=True)]),
    # 10 the numbers card; then the sceptic's jaw drops
    dict(line=10, set="ward", frac=1, cam=insert(750, 1460, 1.35, 1.45, dx=0, dy=-20), life="dust",
         props=odds_card(440, 920, 620, 1499)),
    dict(line=10, set="club", frac=0.8, cam=close(560, 2240, 0.8, 1.75, dx=15), life="dust",
         actors=[A("sceptic", 560, 2240, 0.8, expr=[(0, "smug"), (0.4, "shock")], pose="arms_up", shake=3)]),
    # 11 the spray: wide in the coral theatre, mist hissing; Lister close, sheepish
    dict(line=11, set="sprayroom", frac=1, cam=wide(780, 1450, 0.9, 1.0), life="dust",
         actors=[A("lister", 420, 2240, 0.8, expr=[(0, "smug"), (0.6, "joy")], pose="point"),
                 A("nurse", 760, 2260, 0.72, expr=[(0, "neutral"), (0.5, "blink")], pose="hold")]),
    dict(line=11, set="sprayroom", frac=0.8, cam=close(560, 2240, 0.8, 1.75, dx=-15), life="dust",
         actors=[A("lister", 560, 2240, 0.8, expr=[(0, "neutral"), (0.35, "grief"), (0.75, "blink")], pose="slump")]),
    # 12 the twist: the bottle insert; Lister's shocked reaction
    dict(line=12, set="study", frac=0.9, cam=insert(760, 1420, 2.0, 2.25, dx=-20, dy=-20), life="dust",
         props=spark_burst(760, 1400, 420, 1501, color="#fff04a") + mouthwash_bottle(760, 1680, 1500, s=1.05)),
    dict(line=12, set="study", frac=0.8, cam=close(620, 2240, 0.8, 1.8, dx=15), life="dust",
         actors=[A("lister", 620, 2240, 0.8, expr=[(0, "neutral"), (0.35, "shock"), (0.8, "joy")], pose="arms_up", shake=2)]),
    # 13 closing: Lister close in the ward, then pull back to the whole ward with everyone
    dict(line=13, set="ward", frac=0.8, cam=close(LX, LY, LSC, 1.6, dx=15), life="dust",
         actors=[A("lister", LX, LY, LSC, expr=[(0, "smug"), (0.5, "joy")], pose="point", flip=True, nod=1)]),
    dict(line=13, set="ward", frac=1, cam=dict(z=(1.05, 0.86), c0=(760, 1450), c1=(760, 1320)), life="dust",
         actors=[A("james", 560, 2200, 0.74, expr="joy", pose="arms_up"),
                 A("lister", 1120, 2240, 0.8, expr="smug", pose="hold", flip=True),
                 A("nurse", 220, 2260, 0.72, expr="joy", pose="hold")]),
]

EPISODE = dict(
    id="h014-lister",
    title="How a Sewage Chemical Saved a Boy's Leg",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.2,
    tail=0.7,
    thumbnail=dict(set="oldtheatre", word="GERMS!", color="#7dff5a", z=1.85, c=(760, 1330), word_y=60,
                   actors=[A("lister", 760, 2240, 0.8, expr="shock", pose="arms_up", shake=3)],
                   props=germ_cloud(290, 1300, 250, 1510, n=12) + germ_cloud(1230, 1280, 250, 1511, n=12)
                   + germ_cloud(560, 1900, 200, 1512, n=8)),
)
