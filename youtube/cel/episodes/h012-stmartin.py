"""h012: Alexis St. Martin, the young fur-trade worker who lived with an opening into his stomach, and William Beaumont,
the army surgeon who used it to study digestion (Mackinac Island, 1822 - Saint-Thomas, Quebec, 1880).

Stream C ("Strange Medical Cases").

Facts checked against:
  - The accident: 6 June 1822, American Fur Company post on Mackinac Island (Michigan); a gun (described as a musket or a
    shotgun loaded with duck shot / buckshot) went off by accident at close range and tore into his left side and
    stomach. Sources call it musket or shotgun, so the script only says "a gun". His age is given as 18, 19 or 20
    (birth year disputed: 1802 or 1794), so the script says "young".
    Wikipedia, "Alexis St. Martin" https://en.wikipedia.org/wiki/Alexis_St._Martin ;
    Smithsonian Magazine (2017) https://www.smithsonianmag.com/smart-news/grisly-story-human-guinea-pig-alexis-st-martin-180963520/ ;
    Britannica, "William Beaumont" https://www.britannica.com/biography/William-Beaumont ;
    Mental Floss, "The Man With a Window Into His Stomach" https://www.mentalfloss.com/science/medicine/man-window-his-stomach
  - Beaumont, US Army surgeon at Fort Mackinac, did not expect him to live; the wound healed except for a fistula into the
    stomach that never fully closed.
    Britannica (above); Cal Lutheran, "The Man with a Hole in His Stomach"
    https://earth.callutheran.edu/Academic_Programs/Departments/Biology/Anatomy/hole_in_stomach.html
  - Experiments: began in 1825 (Beaumont's own preface: "commenced in 1825 ... continued, with various interruptions,
    to the present time (1833)"); food such as raw salted beef, stale bread and cabbage was tied to silk string,
    put through the opening and pulled out at intervals to check digestion; gastric juice drawn out digested food in a
    vial, but only when kept warm (cold juice had no effect); chemists found free hydrochloric acid in the juice.
    Britannica (above); Beaumont W. Experiments and Observations on the Gastric Juice and the Physiology of Digestion.
    Plattsburgh: F. P. Allen, 1833 (NLM digital copy https://collections.nlm.nih.gov/ocr/nlm:nlmuid-2543009R-bk) ;
    SooToday, "Happy birthday Dr. Beaumont" https://www.sootoday.com/local-news/happy-birthday-dr-beaumont-totally-disgusting-content-177218
  - Ethics: St. Martin signed contracts as Beaumont's servant that allowed the experiments; some were reportedly
    painful; the arrangement is widely discussed as exploitative. He went back to Canada in 1825 against Beaumont's
    wishes, married (Marie Joly) and started a family; in 1829, living in poverty near Montreal, he came back for more
    experiments; he left for good in 1834. The script says "more servant than patient" rather than dating the contracts.
    Smithsonian (above); Washington University Becker Library, "William Beaumont's momentous and unethical experiments"
    https://becker.wustl.edu/news/william-beaumonts-momentous-and-unethical-experiments/ ; Wikipedia (above)
  - Beaumont's book: Plattsburgh, 1833 (NLM catalogue, above). Beaumont died in St. Louis on 25 April 1853 (after a fall
    on icy steps). St. Martin died in 1880 in Saint-Thomas (Joliette), Quebec: 27 years later.
    Britannica (above); Wikipedia, "William Beaumont" https://en.wikipedia.org/wiki/William_Beaumont
  - Burial: his family delayed the burial until the body had begun to decompose and buried him in a deeper than usual
    grave (often given as 8 feet), so that doctors (William Osler among those who wanted an autopsy) could not take it.
    Wikipedia (above) ; WDIV ClickOnDetroit (2025)
    https://www.clickondetroit.com/features/2025/06/06/how-a-near-fatal-shooting-on-mackinac-island-changed-medical-knowledge-forever/ ;
    Mysteries of Canada, "Alexis St. Martin" https://mysteriesofcanada.com/quebec/alexis-st-martin-bidagan
Care: Alexis and Beaumont are drawn as caricatures of the historical figures; the trader, the chemist, Alexis's wife and
son and the 1880 doctor are generic and not named. The wound is never shown: a puff of smoke, then a bandage; the opening
is drawn clinically (a small pink ring, no blood). The closing line names the consent problem plainly.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, outdoor, PALETTES, table, bottle, basin, candle, stopwatch, stomach_diagram, patent_doc,
                  record_book, lap_sheet, speed_lines, spark_burst, musket, smoke_puff, fur_bales, belly_window, food_string,
                  food_morsel, gastric_vial, vial_rack, shovel, grave_pit, grave_cross, arrow)
from kit import blob, ink, ellipse_pts, rect_pts, glint, poly, dash_rows, INK

SKIN = dict(skin="#e8b090", skin_dark="#b87a60", skin_light="#ffd0b0")

CAST = {
    # Alexis St. Martin, young voyageur: normal build, wide round face, black curly mop under a long red knitted tuque
    # (his feature), blue capote, woven red-and-gold sash.
    "alexis": C(seed=221, build="normal", head_w=1.1, head_h=0.98, jaw=0.3, lump=0.05, hair="mop", hair_color="#1a1210",
                nose="bulb", nose_size=0.8, age=0.05, hat="tuque", hat_color="#d42a3a", hat_band="#1f3a6a",
                coat="#2a6a9a", coat_dark="#1c4a70", shirt="#f4ecd8", collar="none", sash="#c8283a", sash2="#e8b83a",
                trousers="#4a3a2a", **SKIN),
    # Alexis in old age (1870s): same face and tuque (faded), grey hair and beard
    "alexis_old": C(seed=221, build="normal", head_w=1.1, head_h=0.98, jaw=0.3, lump=0.08, hair="sides", hair_color="#dcd8d0",
                    facial="beard", facial_color="#dcd8d0", nose="bulb", nose_size=0.9, age=0.85, hat="tuque",
                    hat_color="#a83a3a", hat_band="#2a3a5a", coat="#3a5a7a", coat_dark="#26405a", shirt="#f4ecd8",
                    collar="none", sash="#a8383a", sash2="#c8a050", trousers="#4a3a2a", **SKIN),
    # William Beaumont, army surgeon: huge build, big square jutting jaw (his feature), long nose, slicked brown hair,
    # small gold square spectacles, army-blue coat with a white stock.
    "beaumont": C(seed=222, build="huge", head_w=1.16, head_h=1.08, jaw=0.98, lump=0.08, hair="slick", hair_color="#6a4a30",
                  nose="long", nose_size=1.35, age=0.45, glasses="square", glasses_color="#c8a050", coat="#1f2f5a",
                  coat_dark="#141f40", shirt="#f8f4ea", collar="cravat", collar_color="#f8f4ea", trousers="#c8c0a8",
                  skin="#f2c0a0", skin_dark="#c48a72", skin_light="#ffdcc4"),
    # generic fur trader holding the gun: normal build, ginger, huge mustache, green cap, brown jacket
    "trader": C(seed=226, build="normal", head_w=1.0, head_h=1.12, jaw=0.6, lump=0.1, hair="sides", hair_color="#c8642a",
                facial="big_mustache", hat="cap", hat_color="#3a5a2a", nose="hook", nose_size=1.2, age=0.4,
                coat="#7a4a2a", coat_dark="#5a3418", shirt="#f4ecd8", pattern="stripes", pattern_color="#c8283a",
                collar="none", trousers="#3a3a4a", skin="#f0b898", skin_dark="#c08066", skin_light="#ffd4bc"),
    # generic chemist: thin, very tall narrow head, long white hair, goatee, round gold glasses, green coat and apron
    "chemist": C(seed=223, build="thin", head_w=0.82, head_h=1.25, jaw=0.2, lump=0.05, hair="long", hair_color="#eeeae0",
                 facial="goatee", nose="hook", nose_size=1.3, age=0.75, glasses="round", glasses_color="#c8a050",
                 coat="#3a7a3a", coat_dark="#265426", collar="apron", trousers="#2a2a3a",
                 skin="#f0c8b0", skin_dark="#c4927a", skin_light="#ffe0cc"),
    # Alexis's wife (not named on screen): short, bonnet, plum gown
    "wife": C(seed=224, build="short", head_w=1.05, head_h=1.0, jaw=0.35, hair="long", hair_color="#6a3a1e", hat="bonnet",
              hat_color="#f4ead2", nose="bulb", nose_size=0.75, age=0.1, coat="#8a2a5a", coat_dark="#5a1a3a", collar="gown",
              trousers="#5a1a3a", skin="#f2c0a0", skin_dark="#c48a72", skin_light="#ffdcc4"),
    # their grown son, 1880: short and broad, black beard, felt brim hat, green plaid
    "son": C(seed=225, build="short", head_w=1.2, head_h=0.95, jaw=0.7, lump=0.08, hair="sides", hair_color="#1a1418",
             facial="beard", hat="brim", hat_color="#5a4a3a", hat_band="#c8283a", nose="bulb", nose_size=1.1, age=0.3,
             coat="#8a5a2a", coat_dark="#5a3a18", pattern="plaid", pattern_color="#2a8a5a", collar="none",
             trousers="#2a2a3a", **SKIN),
    # generic 1880 doctor hoping for an autopsy: thin, top hat, droopy mustache, very long nose, grey coat
    "doc1880": C(seed=227, build="thin", head_w=0.92, head_h=1.15, jaw=0.4, lump=0.05, hair="sides", hair_color="#8a8680",
                 facial="mustache", hat="top", hat_color="#1d1a22", nose="long", nose_size=1.55, age=0.6, coat="#4a4a5a",
                 coat_dark="#30303e", collar="cravat", collar_color="#1d1a22", trousers="#2a2a34",
                 skin="#f4c8b0", skin_dark="#c8907a", skin_light="#ffe0cc"),
}

FP = PALETTES["furpost"]
FR = PALETTES["fortroom"]
CL = PALETTES["candlelab"]
CH = PALETTES["chemroom"]


# --- sets ------------------------------------------------------------------
def post():
    """1822: the American Fur Company post. Rust walls, bales of pelts, a plank counter."""
    back = fur_bales(40, 1330, 6, 1201) + fur_bales(1040, 1330, 3, 1202)
    mid = table(980, 1660, 460, FP, 1203, top="#7a4426")
    return interior("furpost", 1204, windows=((620, 300, 300, 360),), extras_back=back, extras_mid=mid)


def fort():
    """Beaumont's surgery at Fort Mackinac: slate-blue walls, a lake-blue window, basin and bottles."""
    mid = table(980, 1650, 440, FR, 1210, top="#8a5030") + basin(1120, 1620, 1211) + bottle(1300, 1600, 1212, glass="#b8d8c8")
    return interior("fortroom", 1213, windows=((140, 340, 300, 380),), extras_mid=mid)


def lab():
    """The candlelit experiment room: plum walls, night window, a clock for timing digestion, candles."""
    back = stopwatch(330, 560, 110, 1220, hand=0.3, face="#f6f0dc", rim="#e8b83a")
    mid = table(1000, 1660, 440, CL, 1221, top="#7a4426") + candle(1120, 1640, 1222) + candle(1360, 1636, 1223)
    return interior("candlelab", 1224, windows=((1060, 300, 260, 340),), night=True, extras_back=back, extras_mid=mid)


def chem():
    """A chemist's room: mustard walls, bottles and a rack of vials."""
    mid = table(120, 1660, 600, CH, 1230, top="#6a3a22") + bottle(220, 1610, 1231, glass="#c8e8e0") \
        + bottle(330, 1618, 1232, glass="#e8c8a0") + vial_rack(420, 1650, 1233, n=2, dissolve=(0.2, 0.7))
    return interior("chemroom", 1234, windows=((1050, 360, 260, 340),), extras_mid=mid)


def quebec():
    """Quebec farmland at sunset."""
    return outdoor("quebec", 1240, horizon=1250, ridges=2, sun=(1120, 760))


def churchyard():
    """1880 churchyard at night: moon, wooden crosses, a deep grave and a mound of soil."""
    back = grave_cross(180, 1330, 260, 1250) + grave_cross(420, 1300, 200, 1251) + grave_cross(1340, 1320, 240, 1252)
    mid = grave_pit(640, 1720, 380, 1253) + shovel(1040, 1640, 1254, angle=0.2, s=0.9)
    return outdoor("churchyard", 1255, horizon=1250, ridges=2, sun=(1150, 420), extras_back=back, extras_mid=mid)


SETS = dict(post=post, fort=fort, lab=lab, chem=chem, quebec=quebec, churchyard=churchyard)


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


AX, AY, AS = 560, 2200, 0.82          # Alexis, standing left
BX, BY, BS = 1080, 2220, 0.8          # Beaumont, right, flipped, "point" pose
WIN = (AX + 70 * AS, AY - 610 * AS)   # the opening on Alexis's upper left belly (set coords)
HAND = (BX - 477 * BS, BY - 950 * BS + 10)   # Beaumont's raised (pointing) hand


def window_on(x=AX, y=AY, s=AS, seed=1260, open_=True):
    return belly_window(x + 70 * s, y - 610 * s, 40 * s, seed, open_=open_, **{k: SKIN[k] for k in ("skin", "skin_dark")})


def string_in(food="beef", seed=1262):
    return food_string(HAND[0], HAND[1], WIN[0] + 4, WIN[1] - 78, seed, food=food, sag=10) \
        + ink([(WIN[0] + 4, WIN[1] - 40), (WIN[0] + 4, WIN[1])], 2.6, seed + 9, "#f4f0e6", taper=False)


def bandage(x=AX, y=AY, s=AS, seed=1264):
    """Linen dressing wrapped round the left side after the accident (no wound shown)."""
    cx, cy = x + 40 * s, y - 600 * s
    out = blob([(cx - 170 * s, cy - 70 * s), (cx + 170 * s, cy - 90 * s), (cx + 180 * s, cy + 70 * s), (cx - 170 * s, cy + 80 * s)],
               "#f4eedf", 4, seed)
    out += dash_rows(cx - 150 * s, cy - 60 * s, cx + 150 * s, cy + 60 * s, 3, seed + 1, 14, 16, 2.0, INK, 0.3)
    return out


LAP = lap_sheet(AX - 220, 1900, 440, 1266)


LINES = [
    "A doctor lowers beef on a silk string, through a hole, into a living man's stomach.",
    "Mackinac Island, 1822. In a fur trading post, a gun fires by accident.",
    "It tears into young Alexis St. Martin's side and stomach.",
    "Army surgeon William Beaumont expects him to die.",
    "He survives. But one hole never fully closes.",
    "Beaumont sees a chance: to watch digestion, live.",
    "From 1825, he dangles food inside on strings, then checks it.",
    "In a warm vial, juice from his stomach dissolves meat on its own.",
    "Chemists find hydrochloric acid. Digestion is chemistry, not just grinding.",
    "But Alexis is more servant than patient, and some tests hurt.",
    "He slips home to Canada and marries. Years later, broke, he returns.",
    "Beaumont's 1833 book makes him famous.",
    "The twist? Alexis outlives his doctor by twenty-seven years.",
    "In 1880, his family lets his body decay, then buries it extra deep, so no doctor gets his stomach.",
    "We learned how we digest from a man who rarely got to say no.",
]

SHOTS = [
    # 0 hook: the string goes in; extreme insert on the opening; Alexis's face
    dict(line=0, set="lab", frac=1, cam=dict(z=(1.25, 1.4), c0=(820, 1560), c1=(780, 1600)), life="dust",
         actors=[A("alexis", AX, AY, AS, expr=[(0, "neutral"), (0.5, "fear")], pose="stand"),
                 A("beaumont", BX, BY, BS, expr=[(0, "neutral"), (0.55, "smug")], pose="point", flip=True)],
         props=window_on() + string_in("beef")),
    dict(line=0, set="lab", frac=0.8, cam=dict(z=(3.0, 3.4), c0=(WIN[0] + 20, WIN[1] - 60), c1=(WIN[0], WIN[1] - 20)), life="dust",
         actors=[A("alexis", AX, AY, AS, expr="fear", pose="stand")],
         props=window_on() + string_in("beef")),
    dict(line=0, set="lab", frac=0.7, cam=close(AX, AY, AS, 1.9, dx=15), life="dust",
         actors=[A("alexis", AX, AY, AS, expr=[(0, "fear"), (0.5, "shock")], pose="stand", shake=3)]),
    # 1 rewind: the fur post, trader with the gun; insert of the gun going off
    dict(line=1, set="post", frac=1, cam=wide(760, 1500, 0.9, 1.0), life="dust",
         actors=[A("alexis", 420, 2200, 0.8, expr=[(0, "joy"), (0.6, "neutral")], pose="hold", nod=1),
                 A("trader", 1080, 2230, 0.8, expr=[(0, "neutral"), (0.6, "fear")], pose="hold", flip=True)],
         props=musket(1180, 1740, 1270, angle=3.4, s=0.6)),
    dict(line=1, set="post", frac=0.8, cam=dict(z=(2.2, 2.5), c0=(760, 1560), c1=(700, 1540)), life="smoke",
         props=musket(1180, 1640, 1271, angle=3.25, s=0.75, fire=True) + smoke_puff(400, 1520, 130, 1272)
         + speed_lines(250, 1300, 250, 1800, 4, 1273, 80)),
    # 2 the blast hits Alexis: close shock, then wide with smoke and the trader horrified
    dict(line=2, set="post", frac=1, cam=close(420, 2200, 0.8, 1.85, dx=-15), life="smoke",
         actors=[A("alexis", 420, 2200, 0.8, expr=[(0, "shock"), (0.5, "fear")], pose="arms_up", shake=6)],
         props=smoke_puff(640, 1500, 120, 1274)),
    dict(line=2, set="post", frac=0.8, cam=wide(760, 1480, 0.95, 1.05), life="smoke",
         actors=[A("alexis", 420, 2200, 0.8, expr=[(0, "fear"), (0.6, "grief")], pose="slump", tilt=0.06),
                 A("trader", 1080, 2230, 0.8, expr=[(0, "shock"), (0.5, "fear")], pose="arms_up", flip=True, shake=3)],
         props=smoke_puff(760, 1450, 150, 1275) + musket(1120, 2100, 1276, angle=3.0, s=0.55)),
    # 3 Beaumont: close grim; wide with Alexis bandaged and seated, Beaumont shaking his head
    dict(line=3, set="fort", frac=1, cam=close(BX, BY, BS, 1.75, dx=15), life="dust",
         actors=[A("beaumont", BX, BY, BS, expr=[(0, "neutral"), (0.5, "grief")], pose="hold", flip=True)]),
    dict(line=3, set="fort", frac=0.8, cam=wide(800, 1500, 0.92, 1.0), life="dust",
         actors=[A("alexis", AX, AY, AS, expr="blink", pose="slump", tilt=0.04),
                 A("beaumont", BX, BY, BS, expr=[(0, "grief"), (0.6, "fear")], pose="hold", flip=True, tilt=0.05)],
         props=bandage() + LAP),
    # 4 survives: Alexis close waking to joy; insert on the healed opening
    dict(line=4, set="fort", frac=1, cam=close(AX, AY, AS, 1.85, dx=-15), life="dust",
         actors=[A("alexis", AX, AY, AS, expr=[(0, "blink"), (0.3, "neutral"), (0.6, "joy")], pose=[(0, "slump"), (0.5, "arms_up")])]),
    dict(line=4, set="fort", frac=0.8, cam=dict(z=(2.6, 2.9), c0=(WIN[0], WIN[1] - 40), c1=(WIN[0] - 20, WIN[1] - 10)), life="dust",
         actors=[A("alexis", AX, AY, AS, expr="neutral", pose="stand")], props=window_on(seed=1268)),
    # 5 Beaumont sees the chance: close smug-to-joy; insert of the stomach diagram
    dict(line=5, set="fort", frac=1, cam=close(BX, BY, BS, 1.7, dx=-15), life="dust",
         actors=[A("beaumont", BX, BY, BS, expr=[(0, "shock"), (0.5, "joy")], pose="arms_up", flip=True)]),
    dict(line=5, set="fort", frac=0.8, cam=dict(z=(1.9, 2.1), c0=(760, 1060), c1=(760, 1030)), back_depth=1.0, life="dust",
         props=stomach_diagram(760, 1040, 200, 1280, paper=True, arrow=True)),
    # 6 the experiments: wide in the candlelit lab with the string; three foods on strings; Alexis's reaction
    dict(line=6, set="lab", frac=1, cam=wide(820, 1500, 0.92, 1.02), life="dust",
         actors=[A("alexis", AX, AY, AS, expr=[(0, "neutral"), (0.6, "fear")], pose="stand"),
                 A("beaumont", BX, BY, BS, expr=[(0, "smug"), (0.6, "joy")], pose="point", flip=True, nod=1)],
         props=window_on() + string_in("bread", 1282)),
    dict(line=6, set="lab", frac=0.8, cam=dict(z=(1.55, 1.7), c0=(760, 1300), c1=(740, 1280)), life="dust",
         props=ink([(380, 1060), (1120, 1060)], 14, 1283, "#7a4426", taper=False)
         + food_string(500, 1060, 520, 1380, 1284, "bread", sag=0) + food_string(750, 1060, 760, 1440, 1285, "cabbage", sag=0)
         + food_string(1000, 1060, 990, 1360, 1286, "beef", sag=0)),
    dict(line=6, set="lab", frac=0.7, cam=close(AX, AY, AS, 1.8, dx=15), life="dust",
         actors=[A("alexis", AX, AY, AS, expr=[(0, "fear"), (0.5, "grief")], pose="stand", tilt=0.03)]),
    # 7 the vials: pan across the rack as the meat dissolves; Beaumont delighted
    dict(line=7, set="lab", frac=1, cam=dict(z=(2.1, 2.2), c0=(560, 1420), c1=(980, 1420)), life="dust",
         props=vial_rack(400, 1640, 1290, n=4)
         + ink([(380, 1660), (1020, 1660)], 10, 1291, "#e8743a", taper=False, opacity=0.6)),
    dict(line=7, set="lab", frac=0.8, cam=close(BX, BY, BS, 1.75, dx=15), life="dust",
         actors=[A("beaumont", BX, BY, BS, expr=[(0, "shock"), (0.45, "joy")], pose="hold", flip=True, nod=1)],
         props=gastric_vial(BX - 10, BY - 590 * BS, 200, 1292, dissolve=0.7)),
    # 8 chemists: close on the chemist; wide with Beaumont bringing the vial
    dict(line=8, set="chem", frac=1, cam=close(520, 2240, 0.8, 1.75, dx=-15), life="dust",
         actors=[A("chemist", 520, 2240, 0.8, expr=[(0, "neutral"), (0.5, "shock")], pose="hold")],
         props=gastric_vial(510, 2240 - 590 * 0.8, 200, 1293, dissolve=0.5, warm=False)),
    dict(line=8, set="chem", frac=0.8, cam=wide(760, 1500, 0.9, 1.0), life="dust",
         actors=[A("chemist", 520, 2240, 0.8, expr=[(0, "shock"), (0.5, "joy")], pose="point"),
                 A("beaumont", 1100, 2230, 0.8, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", flip=True)],
         props=gastric_vial(1090, 2230 - 590 * 0.8, 200, 1294, dissolve=0.8, warm=False)),
    # 9 the hard part: servant contract insert; Alexis close, hurting
    dict(line=9, set="lab", frac=1, cam=dict(z=(1.8, 2.0), c0=(760, 1100), c1=(760, 1060)), back_depth=1.0, life="dust",
         props=patent_doc(600, 860, 320, 1295, seal="#2b3f8f", ribbon="#c8283a")),
    dict(line=9, set="lab", frac=0.9, cam=close(AX, AY, AS, 1.9, dx=15), life="dust",
         actors=[A("alexis", AX, AY, AS, expr=[(0, "fear"), (0.4, "grief")], pose="slump", shake=3)]),
    dict(line=9, set="lab", frac=0.6, cam=close(BX, BY, BS, 1.6, dx=-15), life="dust",
         actors=[A("beaumont", BX, BY, BS, expr=[(0, "neutral"), (0.5, "angry")], pose="point", flip=True)]),
    # 10 Canada: walking off with his wife; then back, broke
    dict(line=10, set="quebec", frac=1, cam=wide(760, 1480, 0.9, 1.0), life="dust",
         actors=[A("alexis", 360, 2200, 0.8, expr=[(0, "neutral"), (0.4, "joy")], pose="stand", move=(240, 0)),
                 A("wife", 760, 2230, 0.8, expr=[(0, "joy"), (0.6, "smug")], pose="hold", flip=True, move=(160, 0))]),
    dict(line=10, set="fort", frac=0.8, cam=close(AX, AY, AS, 1.8, dx=-15), life="dust",
         actors=[A("alexis", AX, AY, AS, expr=[(0, "grief"), (0.6, "neutral")], pose="slump")]),
    # 11 the book
    dict(line=11, set="lab", frac=1, cam=wide(900, 1480, 0.95, 1.05), life="dust",
         actors=[A("beaumont", 820, 2230, 0.82, expr=[(0, "smug"), (0.5, "joy")], pose="hold")],
         props=record_book(820, 2230 - 600 * 0.82, 220, 1296, cover="#1f6a4a", band="#e8b83a")),
    # 12 the twist: old Alexis close, grinning; Beaumont's cross
    dict(line=12, set="quebec", frac=1, cam=close(700, 2220, 0.84, 1.75, dx=15), life="dust",
         actors=[A("alexis_old", 700, 2220, 0.84, expr=[(0, "neutral"), (0.4, "smug"), (0.75, "joy")], pose="stand", nod=1)]),
    dict(line=12, set="churchyard", frac=0.7, cam=dict(z=(2.0, 2.2), c0=(420, 1200), c1=(430, 1170)), back_depth=1.0, life="dust"),
    # 13 the burial: wide churchyard with the family and the deep grave, a doctor at the edge; insert of the pit; the
    # doctor foiled
    dict(line=13, set="churchyard", frac=1, cam=wide(760, 1500, 0.9, 1.0), life="dust",
         actors=[A("son", 1060, 2230, 0.8, expr=[(0, "angry"), (0.6, "smug")], pose="hold", flip=True),
                 A("wife", 430, 2240, 0.72, expr=[(0, "grief"), (0.6, "neutral")], pose="hold")]),
    dict(line=13, set="churchyard", frac=0.8, cam=dict(z=(1.45, 1.6), c0=(760, 1660), c1=(740, 1700)), life="dust",
         props=shovel(560, 1700, 1297, angle=-0.35, s=0.8)),
    dict(line=13, set="churchyard", frac=0.8, cam=close(380, 2240, 0.8, 1.75, dx=15), life="dust",
         actors=[A("doc1880", 380, 2240, 0.8, expr=[(0, "smug"), (0.4, "shock"), (0.75, "angry")], pose="hold")]),
    # 14 closing: Alexis in the lab, then pull back
    dict(line=14, set="lab", frac=0.8, cam=close(AX, AY, AS, 1.8, dx=-15), life="dust",
         actors=[A("alexis", AX, AY, AS, expr=[(0, "neutral"), (0.5, "grief")], pose="stand")]),
    dict(line=14, set="lab", frac=1, cam=dict(z=(1.15, 0.9), c0=(800, 1520), c1=(780, 1420)), life="dust",
         actors=[A("alexis", AX, AY, AS, expr="neutral", pose="stand"),
                 A("beaumont", BX, BY, BS, expr="smug", pose="hold", flip=True)],
         props=window_on(open_=False)),
]

EPISODE = dict(
    id="h012-stmartin",
    title="He Lived With a Hole in His Stomach for 58 Years",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.2,
    tail=0.5,
    thumbnail=dict(set="lab", word="HOLE?!", color="#fff04a", z=1.55, c=(AX + 140, 1420), word_y=60,
                   actors=[A("alexis", AX, AY, AS, expr="shock", pose="stand", shake=3)],
                   props=window_on() + string_in("beef", 1298)
                   + speed_lines(250, 1050, 250, 1450, 3, 1299, 60) + speed_lines(1150, 1050, 1150, 1450, 3, 1300, 60)),
)
