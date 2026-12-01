"""h011: Ether Day. The first public demonstration of surgical anaesthesia, Massachusetts General Hospital, Boston,
16 October 1846.

Stream A ("Medical History in 60 Seconds").

Facts checked against:
  - Date, place and people: 16 October 1846, the operating theatre of Massachusetts General Hospital (today's "Ether
    Dome"); the Boston dentist William T. G. Morton gave sulphuric ether; the surgeon John Collins Warren removed a
    (vascular) tumour from under the jaw/neck of Edward Gilbert Abbott, a young printer. Morton arrived late (accounts
    say from a few to about 20 minutes, after finishing his inhaler), so the script only says "late". Abbott said it
    felt as if his neck had been scratched.
    Massachusetts Historical Society, Object of the Month Oct 2016 https://masshist.org/object-of-the-month/october-2016 ;
    Mass Moments, "Boston Dentist Demonstrates Ether" https://massmoments.org/moment-details/boston-dentist-demonstrates-ether.html ;
    Harvard Gazette (2011) https://news.harvard.edu/gazette/story/2011/10/surgical-anesthesia ;
    Wood Library-Museum, famous patients: Gilbert Abbott https://www.woodlibrarymuseum.org/wp-content/uploads/famous-patients/abbott_16_.pdf ;
    MGH history, "Ether Dome" https://libguides.massgeneral.org/mghhistory/ethersites
    Abbott's age is given as 20 or 21 in different readings of the hospital record, so the script says "young".
  - "Gentlemen, this is no humbug": first documented in Rice's 1859 Morton biography, not in eyewitness reports, so its
    authenticity is doubted. The script says "Legend says ... Historians doubt it."
    Haridas RP, "Gentlemen! This Is No Humbug": Did John Collins Warren, M.D., Proclaim These Words on October 16, 1846,
    at Massachusetts General Hospital, Boston? Anesthesiology 2016;124:553-560 ;
    Niazi & Riggs, Hektoen International (2020) https://hekint.org/2020/11/23/gentlemen-this-is-no-humbug/
  - The earlier failure: Horace Wells, a Hartford dentist, tried a nitrous oxide ("laughing gas") demonstration in Boston
    in early 1845; the patient cried out and it was dismissed as a "humbug". He is not named in the script.
    Connecticut History, "Horace Wells" https://connecticuthistory.org/?p=8966 ; Wikipedia, Horace Wells ;
    HowStuffWorks, Nitrous oxide https://science.howstuffworks.com/nitrous-oxide.htm
  - London: Robert Liston operated under ether at University College Hospital on 21 December 1846 ("by Christmas").
    UCL Bloomsbury Project https://www.ucl.ac.uk/bloomsbury-project/articles/individuals/liston_robert.htm ;
    RCSEd archive https://archiveandlibrary.rcsed.ac.uk/surgeon/3770447-robert-liston
  - Crawford Long removed a neck tumour from James Venable under ether in Jefferson, Georgia, on 30 March 1842, but did
    not publish until 1849 (Southern Medical and Surgical Journal).
    The Conversation (2019) https://theconversation.com/the-surprising-and-long-story-of-the-first-use-of-ether-in-surgery-113340 ;
    Smithsonian Magazine https://www.smithsonianmag.com/science-nature/ether-went-from-recreational-frolic-drug-first-surgery-anesthetic-180971820/ ;
    University of Georgia, Crawford W. Long https://www.psychology.uga.edu/sites/default/files/inline-files/LongEther16March2016.pdf
  - Letheon and the patent: Morton disguised his ether with oil of orange and called it "Letheon"; he filed for a patent
    on 12 November 1846 ("An improvement in surgical operations").
    Wood Library-Museum, "Letheon ad by Morton" https://www.woodlibrarymuseum.org/wp-content/uploads/reflections/009_Letheon_Ad_by_Morton_Bause_GS.pdf ;
    Wellcome Collection, Commissioner of Patents statement on Morton's patent https://wellcomecollection.org/works/fn29h8h3
Care: Abbott, Warren, Morton and Long are drawn as caricatures of the historical figures; the 1845 dentist, his patient
and the students are generic. The operation is shown without any wound or blood (a scalpel near the jaw, then the
sleeping patient and a calm crowd).
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, street, PALETTES, table, lamp, bottle, armchair, scalpel, instrument_tray, journal, strap,
                  speed_lines, spark_burst, ether_inhaler, fumes, tiers, dome_skylight, gas_bag, orange_fruit, patent_doc,
                  newspaper, lap_sheet, stopwatch)
from kit import blob, ink, ellipse_pts, rect_pts, glint, poly, dash_rows, INK

CAST = {
    # Gilbert Abbott, the young printer: thin, long narrow head, a big shaggy chestnut mop (his feature), small bulb nose,
    # rolled shirt sleeves under a printer's apron, mustard waistcoat.
    "abbott": C(seed=211, build="thin", head_w=0.86, head_h=1.15, jaw=0.25, lump=0.05, hair="mop", hair_color="#8a4a22",
                nose="bulb", nose_size=0.85, age=0.05, coat="#d8a23a", coat_dark="#a8781e", shirt="#f4ecd8",
                collar="apron", trousers="#4a3a5a", skin="#f4c0a0", skin_dark="#c88a70", skin_light="#ffdcc4"),
    # John Collins Warren, 68: tall-thin, old, bald dome with white side tufts, a huge hook nose (his feature), black frock
    # coat, high white cravat.
    "warren": C(seed=212, build="thin", head_w=0.95, head_h=1.2, jaw=0.4, lump=0.1, hair="sides", hair_color="#eeeae0",
                nose="hook", nose_size=1.55, age=0.9, coat="#1f1c26", coat_dark="#121018", shirt="#f4f0e6",
                collar="cravat", collar_color="#f4f0e6", trousers="#26222e",
                skin="#f0c4a8", skin_dark="#c08a74", skin_light="#ffe0cc"),
    # William Morton, 27: short and stocky, square jaw, thick black side-whiskers (his feature), slicked black hair,
    # plum coat, red plaid waistcoat front, green cravat.
    "morton": C(seed=213, build="short", head_w=1.12, head_h=0.98, jaw=0.85, lump=0.07, hair="slick", hair_color="#1a1418",
                facial="sideburns", facial_color="#1a1418", nose="bulb", nose_size=1.05, age=0.2, coat="#6a2a5a",
                coat_dark="#4a1a3e", shirt="#f4ecd8", pattern="plaid", pattern_color="#c8283a", collar="cravat",
                collar_color="#2a8a5a", trousers="#2a2a3a", ring=True,
                skin="#e8a888", skin_dark="#b87460", skin_light="#ffc8aa"),
    # generic 1845 dentist with the gas bag: normal build, ginger long hair, goatee, long nose, teal coat
    "dentist45": C(seed=214, build="normal", head_w=0.98, head_h=1.05, jaw=0.35, lump=0.05, hair="long", hair_color="#c8642a",
                   facial="goatee", facial_color="#c8642a", nose="long", nose_size=1.1, age=0.25, coat="#2a7a7a",
                   coat_dark="#1a5454", shirt="#f4ecd8", collar="cravat", collar_color="#e8b83a", trousers="#2a2a3a",
                   skin="#f4c8a8", skin_dark="#c8907a", skin_light="#ffe0c8"),
    # generic 1845 patient: short, bald with black side tufts, bushy black beard, hook nose, brown coat
    "pt45": C(seed=217, build="short", head_w=1.15, head_h=0.95, jaw=0.6, lump=0.1, hair="sides", hair_color="#1d1a22",
              facial="beard", facial_color="#1d1a22", nose="hook", nose_size=1.2, age=0.45, coat="#6a4a2a",
              coat_dark="#4a3018", shirt="#f4ecd8", collar="none", trousers="#3a2c26",
              skin="#e8a888", skin_dark="#b87460", skin_light="#ffc8aa"),
    # generic student: huge build, big round head, round glasses, brown brim hat, mustard plaid
    "student": C(seed=215, build="huge", head_w=1.25, head_h=0.95, jaw=0.6, lump=0.08, hair="sides", hair_color="#3a2418",
                 hat="top", hat_color="#3a2a4a", glasses="round", glasses_color="#3a2418", nose="bulb", nose_size=1.3,
                 age=0.15, coat="#3a6a9a", coat_dark="#264a70", shirt="#f4ecd8", collar="cravat", collar_color="#c8283a",
                 trousers="#3a2c26", skin="#a8705a", skin_dark="#7a4c3c", skin_light="#c8907a"),
    # Crawford Long, 26 in 1842: normal build, chin beard, straw planter's hat (his feature), cream linen coat
    "long": C(seed=216, build="normal", head_w=1.0, head_h=1.08, jaw=0.45, lump=0.06, hair="sides", hair_color="#6a3a1e",
              facial="beard", facial_color="#6a3a1e", hat="brim", hat_color="#e8c870", hat_band="#2a5a30", nose="long",
              nose_size=0.95, age=0.25, coat="#efe2c0", coat_dark="#c8b890", shirt="#ffffff", collar="cravat",
              collar_color="#1d1a22", trousers="#c8b890", skin="#f2b89a", skin_dark="#c4806a", skin_light="#ffd4bc"),
}

ED = PALETTES["etherdome"]
H45 = PALETTES["hall1845"]
GA = PALETTES["georgia"]
PR = PALETTES["patentroom"]

CHX, CHY = 760, 2000          # armchair floor point (chair back top ~ y 1300)
AX, AY, AS = 760, 2200, 0.78  # Abbott seated in it


# --- sets ------------------------------------------------------------------
def dome():
    """The MGH operating theatre: raspberry walls, steep tiers packed with onlookers, the skylight dome, a red armchair."""
    back = dome_skylight(750, 600, 980, 1101) + tiers(ED, 1102, y0=1300, rows=4)
    mid = armchair(CHX, CHY, 1103, cover="#c0392b", dark="#8a2420", w=560) \
        + table(1150, 1700, 300, ED, 1104, top="#c8ccd6") + instrument_tray(1300, 1680, 1105)
    return interior("etherdome", 1106, windows=(), floor_y=1350, extras_back=back, extras_mid=mid)


def hall45():
    """1845: a grey-blue lecture hall, the same steep tiers, a plain wooden chair. Different palette, no dome."""
    back = tiers(H45, 1110, y0=1300, rows=4, palette=("#1d1a22", "#2a2a3a", "#3a3a4a", "#4a3a3a"))
    mid = armchair(CHX, CHY, 1111, cover="#6a5a4a", dark="#4a3a2e", w=480)
    return interior("hall1845", 1112, windows=((60, 200, 200, 300), (1240, 200, 200, 300)), floor_y=1350,
                    extras_back=back, extras_mid=mid)


def stair():
    """Corridor outside the theatre: Morton running in late. A tall door, a clock on the wall."""
    back = stopwatch(1150, 520, 120, 1120, hand=0.15, face="#f6f0dc", rim="#e8b83a")
    return interior("etherdome", 1121, windows=((120, 300, 240, 420),), doors=((560, 520, 380, 830, True),), extras_back=back)


def georgia():
    """Crawford Long's country office, Jefferson, Georgia, 1842: green walls, sunny window, an ether bottle on the desk."""
    mid = table(860, 1640, 560, GA, 1130, top="#9a5a30") + bottle(1000, 1490, 1131, glass="#c8e8e0") \
        + journal(1200, 1560, 1132, angle=-0.05)
    return interior("georgia", 1133, windows=((180, 360, 300, 420),), extras_mid=mid)


def patentroom():
    """Morton's office: warm ochre walls, the patent on the wall, oranges and the inhaler on the desk."""
    back = patent_doc(980, 300, 300, 1140)
    mid = table(120, 1640, 560, PR, 1141, top="#6a3a22") + orange_fruit(260, 1580, 50, 1142) + orange_fruit(360, 1590, 44, 1143) \
        + ether_inhaler(520, 1540, 0.55, 1144)
    return interior("patentroom", 1145, windows=((140, 340, 260, 360),), extras_back=back, extras_mid=mid)


def london():
    """London at night: the news has crossed the Atlantic."""
    return street("night", 1150)


SETS = dict(dome=dome, hall45=hall45, stair=stair, georgia=georgia, patentroom=patentroom, london=london)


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


LAP = lap_sheet(AX - 230, 1880, 460, 1160)


def held_inhaler(mx, my, s=0.6, seed=1170):
    """The inhaler held up with its mouthpiece tip at (mx, my), globe to the right (mirrored so the liquid stays down)."""
    gx = mx + (90 + 196) * s
    return f'<g transform="translate({2 * gx:.1f},0) scale(-1,1)">' + ether_inhaler(gx, my, s, seed) + '</g>'


MOUTH = (AX, 1452)            # Abbott's mouth in set coords

LINES = [
    "Boston, 1846. The patient is in the chair, the knife is ready, and the man with the gas is late.",
    "Back then, surgery meant being held down, wide awake.",
    "He's Gilbert Abbott, a young printer with a tumour under his jaw.",
    "The surgeon, John Collins Warren, will try something new.",
    "In 1845, a laughing-gas demo in Boston flopped. Humbug, the crowd jeered.",
    "Then the late man rushes in: dentist William Morton, with a glass ether inhaler.",
    "Abbott breathes it in. Within minutes, he's asleep.",
    "Warren cuts. No scream. No struggle.",
    "Abbott wakes and says it felt like his neck had been scratched.",
    "Legend says Warren declared, \"Gentlemen, this is no humbug.\" Historians doubt it.",
    "By Christmas, London surgeons are using it too.",
    "The twist? Crawford Long, in Georgia, used ether in 1842, but didn't publish until 1849.",
    "Morton disguised his ether with orange oil, called it Letheon, and filed a patent.",
    "A secret helps a few. Shown in public, it changed surgery forever.",
]

WX, WY, WS = 1130, 2250, 0.8      # Warren standing right of the chair (flipped, facing the patient)

SHOTS = [
    # 0 hook: wide on the packed theatre, Abbott waiting, Warren with the knife; then close on Abbott; then the clock
    dict(line=0, set="dome", frac=1, cam=wide(760, 1450, 0.88, 0.98), life="dust",
         actors=[A("abbott", AX, AY, AS, expr=[(0, "neutral"), (0.5, "fear")], pose="hold", shake=2),
                 A("warren", 1220, WY, WS, expr=[(0, "neutral"), (0.6, "angry")], pose="hold", flip=True)],
         props=LAP + scalpel(1220, 1830, 1171, angle=-1.35, blood=False, length=0.9)),
    dict(line=0, set="dome", frac=0.8, cam=close(AX, AY, AS, 1.8, dx=15), life="dust",
         actors=[A("abbott", AX, AY, AS, expr=[(0, "fear"), (0.6, "shock")], pose="hold", shake=4)], props=LAP),
    dict(line=0, set="stair", frac=0.6, cam=dict(z=(2.0, 2.3), c0=(1150, 560), c1=(1150, 520)), back_depth=1.0, life="dust"),
    # 1 before anaesthesia: straps on the chair arms, crowd close-up of the student wincing
    dict(line=1, set="dome", frac=1, cam=dict(z=(1.5, 1.65), c0=(AX, 1650), c1=(AX, 1600)), life="dust",
         actors=[A("abbott", AX, AY, AS, expr=[(0, "fear"), (0.5, "shock")], pose="hold", shake=5)],
         props=LAP + strap(AX - 260, 1760, AX - 60, 1790, 1172) + strap(AX + 60, 1790, AX + 260, 1760, 1173)),
    dict(line=1, set="dome", frac=0.8, cam=close(380, 2300, 0.8, 1.65, dx=-15), life="dust",
         actors=[A("student", 380, 2300, 0.8, expr=[(0, "neutral"), (0.4, "fear"), (0.8, "shock")], pose="hold", shake=2)]),
    # 2 Abbott: close, then wide with Warren examining
    dict(line=2, set="dome", frac=1, cam=dict(z=(2.3, 2.55), c0=(AX, head_y(AY, AS) + 60), c1=(AX + 10, head_y(AY, AS) + 50)),
         life="dust", actors=[A("abbott", AX, AY, AS, expr=[(0, "neutral"), (0.5, "fear")], pose="hold", nod=1)], props=LAP),
    dict(line=2, set="dome", frac=0.7, cam=wide(900, 1500, 0.95, 1.02), life="dust",
         actors=[A("abbott", AX, AY, AS, expr=[(0, "fear"), (0.6, "neutral")], pose="hold"),
                 A("warren", WX, WY, WS, expr=[(0, "neutral"), (0.5, "smug")], pose="point", flip=True, nod=1)], props=LAP),
    # 3 Warren close; instrument insert
    dict(line=3, set="dome", frac=1, cam=close(WX, WY, WS, 1.7, dx=15), life="dust",
         actors=[A("warren", WX, WY, WS, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", nod=1, flip=True)]),
    # 4 1845 flop: dentist with the gas bag and a patient crying out; then the student jeers
    dict(line=4, set="hall45", frac=1, cam=wide(760, 1500, 0.9, 1.0), life="dust",
         actors=[A("pt45", AX, AY, AS, expr=[(0, "neutral"), (0.5, "shock")], pose="arms_up", shake=5),
                 A("dentist45", 1140, 2250, 0.78, expr=[(0, "smug"), (0.5, "fear")], pose="hold", flip=True)],
         props=LAP + gas_bag(1140, 1720, 0.7, 1174)),
    dict(line=4, set="hall45", frac=0.8, cam=close(420, 2300, 0.8, 1.7, dx=15), life="dust",
         actors=[A("student", 420, 2300, 0.8, expr=[(0, "joy"), (0.5, "angry")], pose="arms_up", shake=2)]),
    dict(line=4, set="hall45", frac=0.7, cam=close(1000, 2250, 0.8, 1.75, dx=-15), life="dust",
         actors=[A("dentist45", 1000, 2250, 0.8, expr=[(0, "fear"), (0.5, "grief")], pose="slump", flip=True)]),
    # 5 Morton rushes in through the door; close; inhaler insert
    dict(line=5, set="stair", frac=0.8, cam=wide(760, 1500, 0.92, 1.0), life="dust",
         actors=[A("morton", 420, 2260, 0.8, expr=[(0, "fear"), (0.5, "joy")], pose="hold", move=(520, 0), shake=2)],
         props=ether_inhaler(860, 1720, 0.6, 1175) + speed_lines(150, 1500, 300, 1500, 4, 1176, 90)),
    dict(line=5, set="dome", frac=0.8, cam=close(1100, 2260, 0.8, 1.7, dx=15), life="dust",
         actors=[A("morton", 1100, 2260, 0.8, expr=[(0, "joy"), (0.5, "smug")], pose="point", flip=True, nod=1)]),
    dict(line=5, set="dome", frac=0.7, cam=dict(z=(2.6, 2.9), c0=(760, 1500), c1=(780, 1480)), life="dust",
         props=ether_inhaler(700, 1500, 1.0, 1177) + fumes(700, 1380, 220, 1178)),
    # 6 breathes: Morton holds the inhaler to Abbott; Abbott's eyes close; Warren watches
    dict(line=6, set="dome", frac=1, cam=dict(z=(1.55, 1.75), c0=(900, 1520), c1=(880, 1480)), life="dust",
         actors=[A("abbott", AX, AY, AS, expr=[(0, "fear"), (0.45, "neutral"), (0.8, "blink")], pose=[(0, "hold"), (0.7, "slump")]),
                 A("morton", 1100, 2260, 0.8, expr=[(0, "neutral"), (0.6, "smug")], pose="point", flip=True)],
         props=LAP + held_inhaler(*MOUTH, s=0.55) + fumes(860, 1400, 160, 1179)),
    dict(line=6, set="dome", frac=0.8, cam=close(WX + 60, WY, WS, 1.7, dx=-15), life="dust",
         actors=[A("warren", WX + 60, WY, WS, expr=[(0, "neutral"), (0.6, "shock")], pose="hold", flip=True)]),
    # 7 cuts: wide with the scalpel near the jaw (no wound); then the crowd close, silent
    dict(line=7, set="dome", frac=1, cam=wide(900, 1480, 1.05, 1.15), life="dust",
         actors=[A("abbott", AX, AY, AS, expr="blink", pose="slump"),
                 A("warren", 1250, WY, WS, expr=[(0, "angry"), (0.6, "neutral")], pose="point", flip=True)],
         props=LAP + scalpel(935, 1478, 1180, angle=3.05, blood=False, length=0.38)),
    dict(line=7, set="dome", frac=0.8, cam=close(AX, AY, AS, 1.9, dx=10), life="dust",
         actors=[A("abbott", AX, AY, AS, expr="blink", pose="slump", tilt=0.04)], props=LAP),
    dict(line=7, set="dome", frac=0.7, cam=dict(z=(1.2, 1.3), c0=(520, 1600), c1=(560, 1560)), life="dust",
         actors=[A("student", 380, 2300, 0.8, expr=[(0, "fear"), (0.5, "shock")], pose="hold")]),
    # 8 wakes: Abbott close, sleepy then joy; Warren leans in
    dict(line=8, set="dome", frac=1, cam=close(AX, AY, AS, 1.8, dx=-15), life="dust",
         actors=[A("abbott", AX, AY, AS, expr=[(0, "blink"), (0.35, "neutral"), (0.7, "joy")], pose=[(0, "slump"), (0.5, "hold")])],
         props=LAP),
    dict(line=8, set="dome", frac=0.8, cam=wide(900, 1480, 1.0, 1.08), life="dust",
         actors=[A("abbott", AX, AY, AS, expr=[(0, "joy"), (0.6, "smug")], pose="hold"),
                 A("warren", WX, WY, WS, expr=[(0, "shock"), (0.5, "joy")], pose="arms_up", flip=True)], props=LAP),
    # 9 legend line: Warren addresses the tiers; then a sceptical historian-ish student
    dict(line=9, set="dome", frac=1, cam=dict(z=(1.0, 1.12), c0=(900, 1380), c1=(980, 1420)), life="dust",
         actors=[A("warren", 1000, 2250, 0.82, expr=[(0, "smug"), (0.5, "joy")], pose="arms_up", flip=True)]),
    dict(line=9, set="dome", frac=0.8, cam=close(420, 2300, 0.8, 1.75, dx=15), life="dust",
         actors=[A("student", 420, 2300, 0.8, expr=[(0, "joy"), (0.5, "smug")], pose="point", nod=1)]),
    # 10 London: the newspaper insert, then the night street
    dict(line=10, set="london", frac=1, cam=dict(z=(1.5, 1.7), c0=(760, 1500), c1=(760, 1460)), life="dust",
         props=newspaper(500, 1150, 520, 1181)),
    # 11 the twist: Long in Georgia; the closed notebook insert; Morton's shock
    dict(line=11, set="georgia", frac=1, cam=close(560, 2250, 0.82, 1.7, dx=15), life="dust",
         actors=[A("long", 560, 2250, 0.82, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", nod=1)]),
    dict(line=11, set="georgia", frac=0.8, cam=dict(z=(2.1, 2.35), c0=(1100, 1560), c1=(1120, 1540)), life="dust"),
    dict(line=11, set="patentroom", frac=0.7, cam=close(800, 2260, 0.8, 1.75, dx=-15), life="dust",
         actors=[A("morton", 800, 2260, 0.8, expr=[(0, "neutral"), (0.4, "shock")], pose="arms_up", shake=3)]),
    # 12 Letheon: wide in Morton's office, orange insert, patent insert
    dict(line=12, set="patentroom", frac=1, cam=wide(760, 1500, 0.9, 0.98), life="dust",
         actors=[A("morton", 900, 2260, 0.8, expr=[(0, "smug"), (0.6, "joy")], pose="point", flip=True)]),
    dict(line=12, set="patentroom", frac=0.7, cam=dict(z=(2.5, 2.8), c0=(400, 1560), c1=(420, 1540)), life="dust"),
    dict(line=12, set="patentroom", frac=0.8, cam=dict(z=(1.7, 1.9), c0=(1130, 600), c1=(1130, 580)), back_depth=1.0, life="dust"),
    # 13 closing: Abbott and Warren in the theatre, then pull back to the whole dome
    dict(line=13, set="dome", frac=0.8, cam=close(AX, AY, AS, 1.6, dx=15), life="dust",
         actors=[A("abbott", AX, AY, AS, expr=[(0, "smug"), (0.5, "joy")], pose="hold", nod=1)], props=LAP),
    dict(line=13, set="dome", frac=1, cam=dict(z=(1.05, 0.84), c0=(760, 1450), c1=(760, 1300)), life="dust",
         actors=[A("abbott", AX, AY, AS, expr="joy", pose="arms_up"),
                 A("warren", WX, WY, WS, expr="smug", pose="hold", flip=True),
                 A("morton", 350, 2260, 0.8, expr="joy", pose="point")], props=LAP),
]

EPISODE = dict(
    id="h011-ether",
    title="How a Late Dentist Changed Surgery Forever",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.16,
    tail=0.7,
    thumbnail=dict(set="dome", word="HUMBUG?", color="#fff04a", z=1.6, c=(AX + 60, 1400), word_y=60,
                   actors=[A("abbott", AX, AY, AS, expr="shock", pose="hold", shake=3)],
                   props=LAP + scalpel(AX + 470, 1500, 1190, angle=3.05, blood=False, length=0.8)
                   + speed_lines(470, 1100, 470, 1450, 3, 1191, 60) + speed_lines(1050, 1100, 1050, 1450, 3, 1192, 60)),
)
