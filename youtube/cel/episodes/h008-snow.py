"""h008: John Snow and the Broad Street pump, Soho, London, 1854 (stream A, "Medical History in 60 Seconds").

Facts checked against:
  - Snow J. On the Mode of Communication of Cholera, 2nd ed. London: John Churchill, 1855 (Broad Street chapter:
    "upwards of five hundred fatal attacks of cholera in ten days" within ~250 yards of Cambridge St / Broad St;
    he got the list of deaths from the General Register Office; met the Board of Guardians of St James's parish on
    the evening of 7 Sept and the handle was removed the next day; Poland Street workhouse with its own pump-well,
    535 inmates, 5 deaths; Broad Street brewery, ~70 workmen who drank malt liquor or the brewery's own well water,
    none suffered severely; the widow at West End, Hampstead, who had Broad Street water fetched daily, died 2 Sept;
    Snow himself wrote that the attacks had much diminished before the handle came off; his own table of fatal
    attacks by day peaks on 1 Sept). Text at UCLA Dept of Epidemiology: https://epi-snow.ph.ucla.edu/
  - UCLA Fielding SPH, John Snow site, Broad Street pump outbreak pages:
    https://epi-snow.ph.ucla.edu/Stream2_BSPoutbreak_a.html and _e.html
  - Brody H, Rip MR, Vinten-Johansen P, Paneth N, Rachman S. Map-making and myth-making in Broad Street: the London
    cholera epidemic, 1854. Lancet 2000;356(9223):64-68. doi:10.1016/S0140-6736(00)02442-9
  - CDC MMWR 2004;53(34):783, "150th Anniversary of John Snow and the Pump Handle" (handle removed 8 Sept 1854):
    https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5334a1.htm
  - Michigan State University, "John Snow Archive and Research Companion" (Snow & the pump handle; epidemic already
    subsiding before the pump was disabled; Whitehead's inquiry; Board of Health committee rejected Snow's view):
    https://johnsnow.matrix.msu.edu/broadstpump/snow-the-pump-handle/
  - Chave SPW. Henry Whitehead and cholera in Broad Street. Med Hist 1958;2(2):92-108. doi:10.1017/S0025727300023504
    (the curate's 1855 inquiry; the infant at 40 Broad Street whose nappy-washing water went into the cesspool by the well)
  - Royal College of Surgeons of England library blog, "Mapping disease: John Snow and cholera" (Snow d. 16 June 1858).
  - Paneth N. Assessing the contributions of John Snow to epidemiology: 150 years after removal of the Broad Street
    pump handle. Epidemiology 2004;15(5):514-516. doi:10.1097/01.ede.0000135915.94799.00
Myth care: Snow did not yank the handle off himself (the parish board had it removed), and removing it did not end
the outbreak (deaths were already falling; Snow said so). The famous dot map came out after the outbreak, in the
1855 edition. The deaths chart prop follows the shape of Snow's daily table without printing numbers.
Snow, the curate (Henry Whitehead) and the board are drawn as caricatures; the widow, neighbour, pauper and brewer
are invented generic figures (no real likeness).
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, street, PALETTES, table, candle, letters, journal, bottle, armchair, bed, door, broth_glass,
                  water_pump, dot_map, map_pump_xy, beer_barrel, tankard, miasma, deaths_chart, well_diagram,
                  spark_burst, speed_lines, stink_lines, photo_wall)
from kit import blob, ink, ellipse_pts, rect_pts, glint, ticks, dots, poly, INK

CAST = {
    # John Snow, 41: thin and tall, long narrow head, black slicked hair with dark side-whiskers, long nose,
    # bottle-green frock coat and a mustard cravat (his recognisable feature).
    "snow": C(seed=91, build="thin", head_w=0.9, head_h=1.2, jaw=0.35, lump=0.05, hair="slick", hair_color="#16120e",
              facial="sideburns", facial_color="#16120e", nose="long", nose_size=1.25, age=0.42,
              coat="#1f6a4a", coat_dark="#144a32", shirt="#f6eedc", collar="cravat", collar_color="#e8b83a",
              trousers="#2a2630", skin="#f4b494", skin_dark="#c88466", skin_light="#ffd4b8"),
    # Parish board chairman: huge, wide head, bald under a very tall top hat, ginger walrus moustache, crimson coat.
    "board": C(seed=92, build="huge", head_w=1.3, head_h=0.95, jaw=0.85, lump=0.1, hair="bald", facial="big_mustache",
               facial_color="#d0682a", nose="bulb", nose_size=1.45, hat="top", hat_color="#2a1a2e", age=0.7,
               coat="#a02a3a", coat_dark="#701a28", shirt="#f4ecd8", collar="cravat", collar_color="#1d1a22", ring=True,
               trousers="#2a2030", skin="#f08a6e", skin_dark="#c0604a", skin_light="#ffb39a"),
    # Miasma doctor: normal build, grey mop, white beard, giant hook nose, wide-brim hat, plum coat.
    "miasma_doc": C(seed=93, build="normal", head_w=1.05, head_h=1.08, jaw=0.6, lump=0.14, hair="mop", hair_color="#b8b4ac",
                    facial="beard", facial_color="#eeeae2", nose="hook", nose_size=1.7, hat="brim", hat_color="#3a2a4a",
                    age=0.8, coat="#6a4a8a", coat_dark="#4a3266", collar="cravat", collar_color="#e8e0c8",
                    trousers="#3a3040", skin="#f2b090", skin_dark="#c47e62", skin_light="#ffd0b4"),
    # Curate Henry Whitehead, 29: short, round glasses, sandy hair, small nose, black coat with white clerical bands.
    "curate": C(seed=94, build="short", head_w=1.12, head_h=1.0, jaw=0.25, hair="sides", hair_color="#c89a4a",
                nose="bulb", nose_size=0.8, glasses="round", age=0.2, coat="#1d1a26", coat_dark="#0e0c14",
                shirt="#f4f0ea", collar="cravat", collar_color="#f4f0ea", trousers="#1d1a26",
                skin="#f6c2a2", skin_dark="#cc9072", skin_light="#ffdcc4"),
    # Soho neighbour (invented): normal build, black hair under a white cap-bonnet, teal dress, apron.
    "neighbour": C(seed=95, build="normal", head_w=1.0, head_h=1.05, jaw=0.3, hair="long", hair_color="#1a1210",
                   nose="bulb", nose_size=0.9, hat="bonnet", hat_color="#f6f0e0", age=0.3, coat="#2a8a8a",
                   coat_dark="#1a6060", collar="apron", trousers="#3a2a2a",
                   skin="#c07a52", skin_dark="#90543a", skin_light="#e09a70"),
    # Hampstead widow (invented figure for the documented case): short, grey hair, lilac bonnet, black mourning shawl.
    "widow": C(seed=96, build="short", head_w=1.05, head_h=1.0, jaw=0.5, lump=0.08, hair="long", hair_color="#c8c4be",
               nose="hook", nose_size=1.0, hat="bonnet", hat_color="#c8a0e0", age=0.9, coat="#2a2430", coat_dark="#16121a",
               collar="gown", trousers="#2a2430", skin="#f2b8a0", skin_dark="#c48a72", skin_light="#ffd8c4"),
    # Workhouse pauper (invented): thin, grey stubble, flat cap, patched brown coat.
    "pauper": C(seed=97, build="thin", head_w=0.95, head_h=1.1, jaw=0.7, hair="sides", hair_color="#8a8680",
                facial="stubble", facial_color="#6a6660", nose="long", nose_size=1.1, hat="cap", hat_color="#5a4a3a",
                age=0.75, coat="#7a5a3a", coat_dark="#5a3e26", collar="none", trousers="#4a4a50",
                skin="#e8a88a", skin_dark="#b87a5e", skin_light="#ffc8aa"),
    # Brewery drayman (invented): huge, red beard and hair, leather apron over a striped shirt.
    "brewer": C(seed=98, build="huge", head_w=1.2, head_h=1.0, jaw=0.9, lump=0.08, hair="sides", hair_color="#c0502a",
                facial="beard", facial_color="#c0502a", nose="bulb", nose_size=1.3, age=0.45,
                coat="#8a5a2a", coat_dark="#5e3a18", shirt="#f0e8d0", pattern="plaid", pattern_color="#2a6a8a",
                collar="apron", trousers="#3a2a20", skin="#f08a6e", skin_dark="#c0604a", skin_light="#ffb39a"),
}

SP = PALETTES["soho"]
NP = PALETTES["sohonight"]
RP = PALETTES["snowroom"]
VP = PALETTES["vestry"]
WP = PALETTES["workhouse"]
BP = PALETTES["brewery"]
HP = PALETTES["hampstead"]

PUMP_X, PUMP_Y = 760, 2060


# --- sets ------------------------------------------------------------------
def soho():
    """Broad Street by day: the pump in the middle of the cobbles."""
    return street("soho", 801, extras_mid=water_pump(PUMP_X, PUMP_Y, 802, h=760))


def soho_bare():
    """Broad Street after 8 Sept: the pump without its handle, the handle lying on the cobbles."""
    return street("soho", 801, extras_mid=water_pump(PUMP_X, PUMP_Y, 802, h=760, handle=False, loose_handle=True))


def soho_fog():
    """A Soho side street full of 'bad air' clouds."""
    fog = miasma(420, 1500, 200, 803) + miasma(1080, 1260, 240, 804) + miasma(760, 1820, 160, 805)
    return street("soho", 806, extras_front=fog)


def soho_night():
    """Broad Street at night, pump in silhouette."""
    return street("sohonight", 807, extras_mid=water_pump(PUMP_X, PUMP_Y, 808, h=760, body="#1e2a3a", lit="#4a5a7a",
                                                           handle=False))


MAP_X, MAP_Y, MAP_W = 760, 420, 640


def study():
    """Snow's study: the death map pinned on the terracotta wall, desk with a candle and papers."""
    back = dot_map(MAP_X, MAP_Y, MAP_W, 810)
    mid = table(200, 1680, 1100, RP, 811, top="#5a3020") + letters(560, 1630, 5, 812) + candle(1180, 1670, 813) \
        + broth_glass(900, 1680, 150, 814, fill=0.75, broth="#b8c890", bugs=False)
    return interior("snowroom", 815, windows=((1120, 380, 260, 380),), extras_back=back, extras_mid=mid)


def study_night():
    """The same study at night: empty desk, low candle, the map."""
    back = dot_map(MAP_X, MAP_Y, MAP_W, 810)
    mid = table(200, 1680, 1100, RP, 811, top="#5a3020") + letters(560, 1630, 3, 816) + candle(760, 1670, 817)
    return interior("snowroom", 818, windows=((1120, 380, 260, 380),), night=True, extras_back=back, extras_mid=mid)


def death_list(x, y, w, seed):
    """Snow's evidence as a long handwritten list of the dead, pinned to the easel (the map came later, in 1855)."""
    h = w * 1.35
    out = blob(rect_pts(x - w / 2, y, w, h, 2), "#f2e6c8", 6, seed)
    for k in range(14):
        yy = y + 40 + k * (h - 80) / 14
        out += ink([(x - w * 0.38, yy), (x + w * (0.2 + 0.18 * ((k * 7) % 5) / 4), yy + 3)], 4, seed + 1 + k, INK, opacity=0.7)
        out += ink([(x - w * 0.44, yy - 8), (x - w * 0.44 + 10, yy + 6)], 4, seed + 40 + k, "#d42a3a", opacity=0.9)
    return out


def vestry():
    """St James's parish board room: green panels, long table, Snow's list of deaths on an easel."""
    easel = ink([(1150, 1900), (1220, 900)], 14, 820, "#5a3020", taper=False) + ink([(1380, 1900), (1300, 900)], 14, 821, "#5a3020", taper=False)
    mid = table(120, 1700, 760, VP, 822, top="#7a4a2a", cloth="#8a2a3a") + easel + death_list(1260, 820, 340, 823)
    return interior("vestry", 824, windows=((520, 340, 300, 440),), doors=((1080, 600, 280, 740, False),), extras_mid=mid)


def workhouse():
    """Poland Street workhouse yard: slate walls and its own pump-well."""
    mid = water_pump(1120, 2000, 830, h=640, body="#4a4a5a", lit="#8a8aa0", cap="#c8a060", water=True)
    return interior("workhouse", 831, windows=((180, 380, 220, 340), (520, 380, 220, 340)), extras_mid=mid)


def brewery():
    """Broad Street brewery: stacked barrels, warm amber light."""
    mid = beer_barrel(180, 1900, 120, 840) + beer_barrel(430, 1900, 120, 841) + beer_barrel(300, 1600, 115, 842) \
        + beer_barrel(1300, 1880, 120, 843) + beer_barrel(1180, 1590, 110, 844)
    return interior("brewery", 845, windows=((620, 340, 300, 420),), extras_mid=mid)


def parlour():
    """Hampstead parlour: armchair, side table with the stoneware water jar."""
    back = photo_wall(220, 520, 3, 850, frame="#e8b83a")
    mid = armchair(560, 2000, 851, cover="#c05a7a", dark="#8a3a56", w=500) + table(950, 1720, 320, HP, 852, top="#8a4a3a") \
        + bottle(1100, 1560, 853, glass="#a8d8e8")
    return interior("hampstead", 854, windows=((1040, 360, 300, 440),), extras_back=back, extras_mid=mid)


SETS = dict(soho=soho, soho_bare=soho_bare, fog=soho_fog, night=soho_night, study=study, study_night=study_night,
            vestry=vestry, workhouse=workhouse, brewery=brewery, parlour=parlour)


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


MPX, MPY = map_pump_xy(MAP_X, MAP_Y, MAP_W)

LINES = [
    "Soho, 1854. Cholera kills over five hundred people in ten days, and one doctor blames a water pump.",
    "Everyone else blames miasma: poisonous bad air.",
    "But Doctor John Snow suspects the water.",
    "So he collects the addresses of the dead.",
    "The deaths cluster around one pump on Broad Street.",
    "Then come the strange exceptions.",
    "A nearby workhouse has its own well. Of five hundred and thirty-five people, only five die.",
    "Brewery workers drink beer or their own well water. None die.",
    "And a widow miles away dies. She had Broad Street water carried to her.",
    "On September seventh, Snow takes his evidence to the parish board.",
    "The next day, the pump handle comes off.",
    "The twist? Deaths were already falling. Snow admitted it.",
    "And an official inquiry rejected his water theory.",
    "A local curate later traced the likely source: a sick baby's nappy water, tipped into a cesspool by the well.",
    "Snow died in 1858, before most doctors believed him.",
    "His lesson stuck: to stop a disease, first find where it lives.",
]

SHOTS = [
    # 0 hook: Snow points at the pump, a frightened neighbour clutches her bucket; then Snow close, furious
    dict(line=0, set="soho", frac=1, cam=wide(760, 1540, 0.9, 1.02), life="dust",
         actors=[A("neighbour", 470, 2220, 0.76, expr=[(0, "fear"), (0.5, "shock")], pose="hold", shake=2),
                 A("snow", 1090, 2230, 0.8, expr=[(0, "neutral"), (0.4, "angry")], pose="point", flip=True)]),
    dict(line=0, set="soho", frac=0.7, cam=close(1000, 2230, 0.82, 1.75, dx=20), life="dust",
         actors=[A("snow", 1000, 2230, 0.82, expr=[(0, "angry"), (0.6, "shock")], pose="point", flip=True, shake=2)]),
    # 2 miasma: insert on the green cloud, then the doctor close, then neighbour reacting
    dict(line=1, set="fog", frac=0.6, cam=dict(z=(1.5, 1.7), c0=(1000, 1360), c1=(960, 1320)), life="smoke",
         props=stink_lines(1080, 1700, 380, 860, color="#7ab83a", n=4)),
    dict(line=1, set="fog", frac=0.7, cam=close(760, 2220, 0.8, 1.75, dx=-15), life="smoke",
         actors=[A("miasma_doc", 760, 2220, 0.8, expr=[(0, "smug"), (0.5, "angry")], pose="point", nod=1)]),
    # 3 Snow suspects water: study wide, then glass insert
    dict(line=2, set="study", frac=1, cam=dict(z=(0.92, 1.02), c0=(760, 1420), c1=(720, 1380)), back_depth=1.0, life="dust",
         actors=[A("snow", 440, 2230, 0.82, expr=[(0, "neutral"), (0.5, "smug")], pose="hold")]),
    dict(line=2, set="study", frac=0.6, cam=dict(z=(2.3, 2.6), c0=(900, 1600), c1=(905, 1590)), life="dust",
         props=speed_lines(780, 1460, 820, 1500, 3, 861, 30)),
    # 4 door to door: Snow walks the street with his notes; neighbour answers; then letters insert
    dict(line=3, set="soho", frac=1, cam=dict(z=(0.95, 1.05), c0=(1000, 1520), c1=(640, 1520)), life="dust",
         actors=[A("snow", 1300, 2230, 0.8, expr="neutral", pose="hold", move=(-640, 0), flip=True),
                 A("neighbour", 260, 2220, 0.74, expr=[(0, "fear"), (0.6, "grief")], pose="hold")]),
    dict(line=3, set="study", frac=0.6, cam=dict(z=(2.0, 2.25), c0=(560, 1610), c1=(580, 1600)), life="dust"),
    # 5 the cluster: push in on the map to the pump dot; Snow close realising
    dict(line=4, set="study", frac=1, cam=dict(z=(1.6, 2.6), c0=(MAP_X, MAP_Y + 360), c1=(MPX, MPY)), back_depth=1.0, life="dust"),
    dict(line=4, set="study", frac=0.6, cam=close(600, 2230, 0.82, 1.7, dx=15), back_depth=1.0, life="dust",
         actors=[A("snow", 600, 2230, 0.82, expr=[(0, "neutral"), (0.35, "shock")], pose="arms_up", shake=2)]),
    # 6 exceptions: Snow smug with the map behind him
    dict(line=5, set="study", frac=1, cam=dict(z=(1.05, 1.15), c0=(820, 1200), c1=(780, 1160)), back_depth=1.0, life="dust",
         actors=[A("snow", 1060, 2230, 0.82, expr=[(0, "neutral"), (0.5, "smug")], pose="point", flip=True, nod=1)]),
    # 7 workhouse: pauper drinks from the yard pump; insert on the flowing spout
    dict(line=6, set="workhouse", frac=1, cam=wide(760, 1500, 0.9, 1.0), life="dust",
         actors=[A("pauper", 560, 2230, 0.8, expr=[(0, "neutral"), (0.55, "joy")], pose="drink")]),
    dict(line=6, set="workhouse", frac=0.7, cam=dict(z=(1.9, 2.1), c0=(1260, 1760), c1=(1280, 1800)), life="dust"),
    # 8 brewery: brewer raises a tankard, Snow taking notes; brewer close
    dict(line=7, set="brewery", frac=1, cam=dict(z=(0.92, 1.02), c0=(760, 1520), c1=(800, 1480)), life="dust",
         actors=[A("brewer", 900, 2240, 0.8, expr=[(0, "neutral"), (0.4, "joy")], pose="drink", flip=True),
                 A("snow", 420, 2230, 0.76, expr=[(0, "neutral"), (0.5, "shock")], pose="hold")]),
    dict(line=7, set="brewery", frac=0.6, cam=close(820, 2240, 0.82, 1.7, dx=-15), life="dust",
         actors=[A("brewer", 820, 2240, 0.82, expr=[(0, "joy"), (0.6, "smug")], pose="hold", nod=1)],
         props=tankard(1080, 1900, 1.3, 862)),
    # 9 Hampstead widow: parlour, then the water bottle insert, then Snow's reaction
    dict(line=8, set="parlour", frac=1, cam=dict(z=(0.95, 1.08), c0=(700, 1500), c1=(740, 1450)), life="dust",
         actors=[A("widow", 560, 2160, 0.74, expr=[(0, "joy"), (0.6, "neutral")], pose="drink")]),
    dict(line=8, set="parlour", frac=0.6, cam=dict(z=(2.2, 2.45), c0=(1100, 1580), c1=(1090, 1570)), life="dust"),
    dict(line=8, set="study", frac=0.6, cam=close(760, 2230, 0.82, 1.75, dx=20), back_depth=1.0, life="dust",
         actors=[A("snow", 760, 2230, 0.82, expr=[(0, "shock"), (0.5, "angry")], pose="point", shake=2)]),
    # 10 parish board: Snow at the easel, board chairman smug -> shock
    dict(line=9, set="vestry", frac=1, cam=wide(760, 1480, 0.9, 1.0), life="dust",
         actors=[A("board", 430, 2240, 0.8, expr=[(0, "smug"), (0.55, "shock")], pose="hold"),
                 A("snow", 1020, 2230, 0.78, expr=[(0, "neutral"), (0.3, "angry")], pose="point", flip=False)]),
    dict(line=9, set="vestry", frac=0.6, cam=close(430, 2240, 0.82, 1.7, dx=15), life="dust",
         actors=[A("board", 430, 2240, 0.82, expr=[(0, "shock"), (0.5, "fear")], pose="arms_up", shake=2)]),
    # 11 handle off: insert on the handle, then the bare pump with the neighbour and Snow
    dict(line=10, set="soho", frac=0.5, cam=dict(z=(2.0, 2.2), c0=(560, 1560), c1=(540, 1550)), life="dust",
         props=spark_burst(700, 1530, 70, 863, color="#fff04a")),
    dict(line=10, set="soho_bare", frac=1, cam=dict(z=(1.1, 0.95), c0=(760, 1600), c1=(760, 1560)), life="dust",
         actors=[A("snow", 1100, 2230, 0.8, expr=[(0, "neutral"), (0.4, "joy")], pose="arms_up", flip=True),
                 A("neighbour", 440, 2220, 0.74, expr=[(0, "shock"), (0.6, "neutral")], pose="hold")],
         props=spark_burst(420, 2080, 60, 864, color="#fff04a")),
    # 12 twist: deaths chart insert, then Snow close, honest
    dict(line=11, set="study", frac=1, cam=dict(z=(1.3, 1.42), c0=(760, 1080), c1=(760, 1060)), back_depth=1.0, life="dust",
         props=deaths_chart(760, 780, 860, 865)),
    dict(line=11, set="study", frac=0.7, cam=close(560, 2230, 0.82, 1.7, dx=-15), back_depth=1.0, life="dust",
         actors=[A("snow", 560, 2230, 0.82, expr=[(0, "grief"), (0.5, "neutral")], pose="slump", nod=1)]),
    # 13 inquiry rejects him: board + miasma doctor gloat, wide
    dict(line=12, set="vestry", frac=1, cam=dict(z=(0.95, 1.08), c0=(700, 1500), c1=(760, 1460)), life="dust",
         actors=[A("board", 420, 2240, 0.8, expr=[(0, "smug"), (0.5, "joy")], pose="point"),
                 A("miasma_doc", 1040, 2230, 0.78, expr=[(0, "neutral"), (0.4, "smug")], pose="hold", flip=True)]),
    # 14 the curate and the cesspool: curate close, well cut-away insert, Snow reaction
    dict(line=13, set="soho", frac=0.8, cam=close(560, 2260, 0.76, 1.75, dx=15), life="dust",
         actors=[A("curate", 560, 2260, 0.76, expr=[(0, "neutral"), (0.4, "shock")], pose="point", nod=1)]),
    dict(line=13, set="study", frac=1, cam=dict(z=(1.12, 1.24), c0=(760, 1190), c1=(770, 1210)), back_depth=1.0, life="dust",
         props=well_diagram(760, 640, 760, 866)),
    dict(line=13, set="soho", frac=0.6, cam=wide(760, 1540, 0.92, 1.0), life="dust",
         actors=[A("curate", 470, 2260, 0.74, expr=[(0, "shock"), (0.5, "grief")], pose="hold"),
                 A("neighbour", 1080, 2220, 0.74, expr=[(0, "neutral"), (0.4, "fear")], pose="hold", flip=True)]),
    # 15 Snow died: empty study at night, then the night pump with the curate
    dict(line=14, set="study_night", frac=1, cam=dict(z=(1.0, 1.2), c0=(760, 1350), c1=(760, 1300)), back_depth=1.0, life="dust"),
    dict(line=14, set="night", frac=0.8, cam=dict(z=(1.15, 1.25), c0=(700, 1560), c1=(740, 1520)), life="rain",
         actors=[A("curate", 400, 2260, 0.76, expr=[(0, "neutral"), (0.4, "grief")], pose="slump")]),
    # 16 closing: Snow close by his pump, then pull-out with the neighbour drinking safely
    dict(line=15, set="soho_bare", frac=0.7, cam=close(1100, 2230, 0.82, 1.7, dx=-20), life="dust",
         actors=[A("snow", 1100, 2230, 0.82, expr=[(0, "neutral"), (0.4, "smug")], pose="point", flip=True, nod=1)]),
    dict(line=15, set="soho_bare", frac=1, cam=dict(z=(1.15, 0.9), c0=(760, 1500), c1=(760, 1540)), life="dust",
         actors=[A("snow", 1080, 2230, 0.78, expr="joy", pose="arms_up", flip=True),
                 A("curate", 450, 2260, 0.72, expr="joy", pose="hold")]),
]

EPISODE = dict(
    id="h008-snow",
    title="How a Map Found the Pump That Was Killing Soho",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="soho", word="CHOLERA", color="#b8ff3a", z=1.55, c=(900, 1330), word_y=60,
                   actors=[A("snow", 1000, 2230, 0.84, expr="shock", pose="point", flip=True)]),
)
