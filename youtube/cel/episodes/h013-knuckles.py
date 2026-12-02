"""h013: Donald Unger, the California allergist who cracked the knuckles of only his left hand for fifty years to test
the warning that knuckle cracking causes arthritis; plus what the "pop" actually is.

Stream B ("Why Does My Body Do That?"): "Does cracking your knuckles cause arthritis?" is one of the most-searched
everyday body questions, and knuckle/neck cracking is among our best-performing Short topics
(youtube/trends/2026-12-01.md). The sketch episode ep04-knuckle-cracking covered the mechanism only; this one tells
Unger's one-man experiment as the story.

Facts checked against:
  - The experiment: for 50 years he cracked the knuckles of his left hand at least twice a day and rarely or never
    the right, which served as the control: "at least 36,500 times". No arthritis in either hand and no apparent
    difference between them. His mother, several aunts and later his mother-in-law had warned him it would cause
    arthritis.
    Unger DL. Does knuckle cracking lead to arthritis of the fingers? Arthritis Rheum. 1998;41(5):949-950.
    doi:10.1002/1529-0131(199805)41:5<949::AID-ART36>3.0.CO;2-3 ;
    Live Science, "Knuckle-Cracking Gets (Ig) Nobel Prize" https://www.livescience.com/9729-knuckle-cracking-ig-nobel-prize.html ;
    Medical Daily https://www.medicaldaily.com/doctor-cracked-one-hand-knuckles-50-years-arthritis-480656 ;
    McGill Office for Science and Society https://www.mcgill.ca/oss/node/9278
    (Later reports of the 2009 prize say "more than sixty years", because he kept going after the 1998 letter; the
    script uses the fifty years of the letter.)
  - He was an allergist in Thousand Oaks, California; 2009 Ig Nobel Prize in Medicine (Sanders Theatre, Harvard),
    aged 83; his acceptance speech opened "Mother, you were wrong!" (wording varies slightly between reports).
    The Tech (MIT), 2 Oct 2009 https://thetech.com/2009/10/02/ignobels-v129-n41 ;
    UPI, 2 Oct 2009 https://www.upi.com/Odd_News/2009/10/02/Ig-Nobel-Prizes-honor-unusual-science/86731254515402/ ;
    Live Science (above)
  - The pop: Kawchuk GN et al. Real-time visualization of joint cavitation. PLoS One. 2015;10(4):e0119470.
    doi:10.1371/journal.pone.0119470 (cine MRI of fingers pulled by a cable: the crack coincides with a gas cavity
    forming in the joint fluid as the joint surfaces separate). Later modelling argued partial bubble collapse makes
    the sound (Chandran Suja V, Barakat AI. Sci Rep. 2018;8:4600. doi:10.1038/s41598-018-22664-4), so the script
    says the exact source of the sound is still debated.
    University of Alberta release https://www.ualberta.ca/rehabilitation/news-and-events/news/2015/april/pull-my-finger-say-scientists-who-solve-knuckle-cracking-riddle.html
  - 2011 study: deWeber K, Olszewski M, Ortolano R. Knuckle cracking and hand osteoarthritis. J Am Board Fam Med.
    2011;24(2):169-174. doi:10.3122/jabfm.2011.02.100156 (215 people aged 50-89; hand OA 18.1% in crackers vs
    21.5% in non-crackers, no association).
  - Older study: Castellanos J, Axelrod D. Effect of habitual knuckle cracking on hand function. Ann Rheum Dis.
    1990;49(5):308-309. doi:10.1136/ard.49.5.308 (300 people; crackers more likely to have hand swelling and lower
    grip strength).
  - Advice: Harvard Health Publishing, "Knuckle cracking: annoying and harmful, or just annoying?"
    https://www.health.harvard.edu/blog/knuckle-cracking-annoying-and-harmful-or-just-annoying-2018051413797 and
    "Are cracking joints a sign of arthritis?" https://www.health.harvard.edu/staying-healthy/are-cracking-joints-a-sign-of-arthritis
    (no arthritis link; see a doctor if cracking comes with pain, swelling or limited motion); Cleveland Clinic,
    "Why do my joints make noise?" https://health.clevelandclinic.org/why-do-my-joints-make-noise-clicking-and-popping
Care: Unger told this story himself in a journal and on stage; he is drawn as a gentle caricature (big pink nose,
tall bald dome, teal tie). His mother and aunt, the prize-night host, the scientists, the GP and the patient are
generic and not named or drawn after real people.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import (interior, PALETTES, table, bottle, basin, window, calendar, tally_marks, journal, light_box, tiers,
                  big_hand, crack_burst, hands_xray, joint_diagram, mri_scanner, bar_chart, grip_gauge, spotlight, curtains,
                  speed_lines, arrow, patent_doc, letters)
from kit import blob, ink, ellipse_pts, rect_pts, glint, poly, dash_rows, INK

UNG = dict(skin="#f4c4a4", skin_dark="#c88e74", skin_light="#ffdcc8")

CAST = {
    # Donald Unger, allergist (1990s-2009): thin, tall bald dome with white side tufts, big pink bulb nose (his
    # feature), round dark glasses, white coat, teal tie.
    "unger": C(seed=231, build="thin", head_w=0.92, head_h=1.24, jaw=0.32, lump=0.04, hair="sides", hair_color="#f2eee6",
               nose="bulb", nose_size=1.55, age=0.8, glasses="round", glasses_color="#1d1a22", coat="#f2f2ec",
               coat_dark="#c4c8cc", shirt="#bfe0f0", collar="cravat", collar_color="#1f8a7a", trousers="#3a3a4a", **UNG),
    # Unger as a boy: short build, brown mop, same big nose, striped jumper
    "kid": C(seed=231, build="short", head_w=1.08, head_h=1.02, jaw=0.2, lump=0.03, hair="mop", hair_color="#6a3a1e",
             nose="bulb", nose_size=1.2, age=0.0, coat="#e8743a", coat_dark="#b04a1e", shirt="#f4ecd8", pattern="stripes",
             pattern_color="#2b6fd0", collar="none", trousers="#2a3a5a", **UNG),
    # his mother (generic, not a portrait): huge build, auburn hair, hook nose, teal dress under a kitchen apron
    "mother": C(seed=232, build="huge", head_w=1.12, head_h=1.0, jaw=0.55, lump=0.07, hair="long", hair_color="#8a3a22",
                nose="hook", nose_size=1.15, age=0.45, coat="#2f8a6a", coat_dark="#1f5e48", shirt="#f4ecd8", collar="apron",
                trousers="#1f5e48", skin="#f2b894", skin_dark="#c4826a", skin_light="#ffd4bc"),
    # an aunt (generic): thin, very long nose, black hair, mustard beret, purple gown
    "aunt": C(seed=233, build="thin", head_w=0.86, head_h=1.14, jaw=0.25, hair="long", hair_color="#1a1418", hat="beret",
              hat_color="#e8b83a", nose="long", nose_size=1.45, age=0.5, coat="#6a3aa0", coat_dark="#46246e", collar="gown",
              trousers="#46246e", skin="#e8b090", skin_dark="#b87a60", skin_light="#ffd0b0"),
    # prize-night host (generic): huge, ginger mop, sideburns, navy tux with a gold bow
    "host": C(seed=234, build="huge", head_w=1.18, head_h=0.96, jaw=0.7, lump=0.08, hair="mop", hair_color="#d0642a",
              facial="sideburns", nose="bulb", nose_size=1.0, age=0.35, coat="#22246a", coat_dark="#14164a", shirt="#f8f4ea",
              collar="cravat", collar_color="#e8b83a", trousers="#14164a", skin="#f6c8a8", skin_dark="#c8907a", skin_light="#ffe0cc"),
    # MRI scientist (generic): normal, long blond hair, square glasses, teal scrubs and cap
    "sci": C(seed=235, build="normal", head_w=0.98, head_h=1.08, jaw=0.4, hair="long", hair_color="#e8c86a", hat="surgcap",
             hat_color="#2a9a9a", nose="long", nose_size=1.1, age=0.3, glasses="square", glasses_color="#2a2a3a",
             coat="#2a9a9a", coat_dark="#1c6a6a", shirt="#2a9a9a", collar="none", trousers="#1c6a6a",
             skin="#c88a62", skin_dark="#9a6244", skin_light="#e8aa82"),
    # second scientist (generic): short, black stubble, slicked hair, maroon jumper
    "sci2": C(seed=236, build="short", head_w=1.15, head_h=1.0, jaw=0.75, hair="slick", hair_color="#1a1418",
              facial="stubble", nose="hook", nose_size=1.3, age=0.4, coat="#8a2a3a", coat_dark="#5a1a26", shirt="#f4ecd8",
              collar="none", trousers="#2a2a3a", skin="#a8704e", skin_dark="#7a4a32", skin_light="#c88e6a"),
    # family doctor (generic): normal build, grey beard, brown brim hat? no: bald-ish sides, green coat
    "gp": C(seed=237, build="normal", head_w=1.04, head_h=1.1, jaw=0.5, hair="sides", hair_color="#8a8680", facial="beard",
            facial_color="#a8a49c", nose="hook", nose_size=1.0, age=0.6, coat="#3a7a4a", coat_dark="#265432",
            shirt="#f8f4ea", collar="cravat", collar_color="#c8283a", trousers="#2a2a34",
            skin="#f0c0a0", skin_dark="#c48a72", skin_light="#ffdcc4"),
}

AL = PALETTES["allergist"]
MK = PALETTES["momkitchen"]
IG = PALETTES["igstage"]
MR = PALETTES["mriroom"]
SH = PALETTES["studyhall"]


# --- sets ------------------------------------------------------------------
def frames_wall(x, y, seed):
    """Two framed diplomas on the office wall."""
    out = ""
    for i in range(2):
        fx = x + i * 230
        out += blob(rect_pts(fx, y, 190, 150, 1), "#c89a3a", 5, seed + i)
        out += blob(rect_pts(fx + 16, y + 16, 158, 118, 1), "#f8f2e2", 3, seed + 10 + i)
        out += dash_rows(fx + 34, y + 40, fx + 156, y + 110, 3, seed + 20 + i, 14, 8, 2.4, INK, 0.5)
    return out


def office():
    """Unger's allergist office: tangerine walls, teal floor, diplomas, a wall calendar, a desk with bottles."""
    back = frames_wall(120, 560, 1301) + calendar(1180, 560, 220, 1302, crossed=5, header="#2b6fd0")
    mid = table(860, 1660, 560, AL, 1303, top="#6a3a2a") + bottle(960, 1610, 1304, glass="#bfe8f0") \
        + bottle(1080, 1616, 1305, glass="#f0d0a0") + letters(1220, 1600, 3, 1306)
    return interior("allergist", 1307, windows=((620, 360, 300, 380),), extras_back=back, extras_mid=mid)


def kitchen():
    """A 1930s family kitchen: rose walls, olive floor, a checked tablecloth, a basin."""
    mid = table(860, 1660, 520, MK, 1310, top="#a0602a", cloth="#f4ead2") + basin(1060, 1620, 1311, liquid="#cfeaf0")
    return interior("momkitchen", 1312, windows=((160, 340, 320, 380),), extras_mid=mid)


def stage():
    """Prize night: red curtains, a packed audience in tiers behind, a spotlight on the floor."""
    back = tiers(IG, 1320, y0=1150, rows=3, palette=("#1d1a22", "#3a2a5a", "#5a1a2a", "#1f3a4a")) + curtains(IG, 1321)
    mid = spotlight(750, 0, 260, 900, 2400, 1322)
    return interior("igstage", 1323, windows=(), extras_back=back, extras_mid=mid)


def mri():
    """2015 imaging room: cyan walls, violet floor, the scanner on the right."""
    mid = mri_scanner(1060, 1700, 720, 1330)
    return interior("mriroom", 1331, windows=((140, 380, 260, 300),), extras_mid=mid)


def study():
    """A study room for the papers: green walls, a long table with journals."""
    back = frames_wall(900, 540, 1340)
    mid = table(120, 1660, 640, SH, 1341, top="#7a4a2a") + letters(360, 1590, 4, 1342)
    return interior("studyhall", 1343, windows=((380, 340, 300, 380),), extras_back=back, extras_mid=mid)


def clinic():
    """A family doctor's room (allergist set re-dressed with the blue door side): tangerine walls, no calendar."""
    mid = table(80, 1660, 460, AL, 1350, top="#6a3a2a") + bottle(180, 1610, 1351, glass="#c8f0d0")
    return interior("allergist", 1352, windows=((1050, 380, 280, 360),), extras_mid=mid)


SETS = dict(office=office, kitchen=kitchen, stage=stage, mri=mri, study=study, clinic=clinic)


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


def insert(cx, cy, z0, z1, dx=0, dy=0):
    return dict(z=(z0, z1), c0=(cx - dx, cy - dy), c1=(cx + dx, cy + dy))


UX, UY, US = 520, 2200, 0.82          # Unger, standing left
RX, RY, RS = 1080, 2220, 0.8          # second character, right, flipped

SKN = dict(skin=UNG["skin"], dark=UNG["skin_dark"], light=UNG["skin_light"])
# the two hands side by side for inserts (left hand on the viewer's left)
LH = (500, 1900)
RH = (1000, 1900)


def two_hands(curl_left=0.8, burst=True, tick=False, seed=1360):
    out = big_hand(LH[0], LH[1], 1.05, seed, side="left", curl=curl_left, **SKN) \
        + big_hand(RH[0], RH[1], 1.05, seed + 100, side="right", curl=0.0, **SKN)
    if burst:
        out += crack_burst(LH[0] - 20, LH[1] - 690, 130, seed + 200)
    if tick:
        out += ink([(RH[0] - 70, RH[1] - 760), (RH[0] - 20, RH[1] - 700), (RH[0] + 90, RH[1] - 840)], 26, seed + 201, "#3ac05a", taper=False)
    return out


LINES = [
    "Crack. Crack. A doctor cracks every knuckle on his left hand, never his right.",
    "His mother and aunts warned him as a boy: that habit will give you arthritis.",
    "Donald Unger, a California allergist, decides to test it on himself.",
    "At least twice a day, he cracks only his left hand. The right hand is his control.",
    "He keeps going for fifty years: at least thirty-six thousand five hundred cracks.",
    "Then he compares both hands. No arthritis in either. No difference.",
    "In 1998, he reports it to a rheumatology journal.",
    "In 2009, it wins him an Ig Nobel Prize. On stage, he says: Mother, you were wrong!",
    "So what is the pop? In 2015, an MRI filmed fingers being pulled.",
    "As the joint pulls apart, a gas cavity suddenly forms in its fluid. Experts still debate the exact sound.",
    "A 2011 study of 215 people found no link with hand arthritis either.",
    "But one man isn't proof, and an older study linked the habit to weaker grip.",
    "So cracking is usually harmless. If a joint hurts, swells or gets stiff, see a doctor.",
]

SHOTS = [
    # 0 hook: insert on the cracking left hand; Unger's grin; the untouched right hand
    dict(line=0, set="office", frac=1, cam=insert(560, 1500, 1.35, 1.55, dx=-20, dy=10), life="dust",
         props=two_hands(0.85, burst=True, seed=1360)),
    dict(line=0, set="office", frac=0.8, cam=close(UX, UY, US, 1.8, dx=15), life="dust",
         actors=[A("unger", UX, UY, US, expr=[(0, "smug"), (0.5, "joy")], pose="arms_up", nod=1)],
         props=crack_burst(UX - 170, UY - 1330 * US, 70, 1371)),
    dict(line=0, set="office", frac=0.7, cam=insert(RH[0] - 60, 1520, 1.6, 1.75, dx=20), life="dust",
         props=two_hands(0.0, burst=False, tick=False, seed=1372)),
    # 1 the warning: wide kitchen, mother wagging, aunt nodding, the boy; close on mother
    dict(line=1, set="kitchen", frac=1, cam=wide(760, 1520, 0.9, 1.0), life="dust",
         actors=[A("kid", 470, 2230, 0.72, expr=[(0, "joy"), (0.55, "fear")], pose="hold"),
                 A("mother", 1050, 2230, 0.8, expr=[(0, "neutral"), (0.4, "angry")], pose="point", flip=True),
                 A("aunt", 780, 2180, 0.66, expr=[(0, "smug"), (0.6, "angry")], pose="hold", nod=1)],
         props=crack_burst(420, 1560, 60, 1373, word="POP")),
    dict(line=1, set="kitchen", frac=0.8, cam=close(1050, 2230, 0.8, 1.8, dx=-15), life="dust",
         actors=[A("mother", 1050, 2230, 0.8, expr=[(0, "angry"), (0.5, "smug")], pose="point", flip=True, shake=2)]),
    # 2 Unger now: close, chin up; then the plan insert (left hand, right hand, arrow)
    dict(line=2, set="office", frac=1, cam=close(UX, UY, US, 1.75, dx=-15), life="dust",
         actors=[A("unger", UX, UY, US, expr=[(0, "neutral"), (0.45, "smug")], pose="stand")]),
    dict(line=2, set="office", frac=0.8, cam=wide(760, 1500, 0.92, 1.0), life="dust",
         actors=[A("unger", UX, UY, US, expr=[(0, "smug"), (0.5, "joy")], pose="point"),
                 A("gp", RX, RY, RS, expr=[(0, "neutral"), (0.5, "shock")], pose="hold", flip=True)]),
    # 3 the method: insert both hands (left cracking, right with a tick), then a reaction close on the GP colleague
    dict(line=3, set="office", frac=1, cam=insert(750, 1450, 1.0, 1.12, dx=20), life="dust",
         props=two_hands(0.85, burst=True, tick=True, seed=1380)),
    dict(line=3, set="office", frac=0.8, cam=close(UX, UY, US, 1.7, dx=15), life="dust",
         actors=[A("unger", UX, UY, US, expr=[(0, "joy"), (0.5, "smug")], pose="point", nod=1)],
         props=crack_burst(UX + 300, UY - 1250 * US, 60, 1381)),
    # 4 fifty years: calendar and a wall of tally marks; Unger grown old, beaming
    dict(line=4, set="office", frac=1, cam=insert(1200, 760, 2.1, 2.3, dx=30), back_depth=1.0, life="dust",
         props=tally_marks(1000, 960, 2, 1382, h=110, color="#2a1a14")),
    dict(line=4, set="office", frac=0.9, cam=dict(z=(1.25, 1.4), c0=(760, 1180), c1=(640, 1180)), life="dust",
         props=tally_marks(330, 640, 25, 1383, h=150, color="#2a1a14")),
    dict(line=4, set="office", frac=0.7, cam=wide(760, 1520, 0.92, 1.0), life="dust",
         actors=[A("unger", UX, UY, US, expr=[(0, "neutral"), (0.5, "joy")], pose="arms_up"),
                 A("gp", RX, RY, RS, expr=[(0, "shock"), (0.55, "joy")], pose="hold", flip=True)]),
    # 5 the check: X-ray insert of both hands; close on Unger delighted
    dict(line=5, set="office", frac=1, cam=insert(750, 1060, 1.5, 1.65, dx=-20), back_depth=1.0, life="dust",
         props=light_box(260, 700, 980, 760, 1384) + hands_xray(260, 700, 980, 1385)),
    dict(line=5, set="office", frac=0.8, cam=close(RX, RY, RS, 1.75, dx=-15), life="dust",
         actors=[A("gp", RX, RY, RS, expr=[(0, "neutral"), (0.4, "shock"), (0.75, "joy")], pose="arms_up", flip=True)]),
    # 6 the letter: wide study with Unger at the journal; insert on the journal
    dict(line=6, set="study", frac=1, cam=insert(670, 1300, 1.9, 2.1, dx=20), life="dust",
         props=patent_doc(560, 1120, 220, 1386, seal="#1f8a7a", ribbon="#e8743a")),
    dict(line=6, set="study", frac=0.8, cam=wide(760, 1500, 0.92, 1.02), life="dust",
         actors=[A("unger", 1000, 2220, 0.82, expr=[(0, "neutral"), (0.5, "smug")], pose="hold", flip=True, nod=1)],
         props=patent_doc(1000 - 110, 2220 - 760 * 0.82, 220, 1387, seal="#1f8a7a", ribbon="#e8743a")),
    # 7 prize night: wide stage in the spotlight, host clapping; close on Unger shouting to the sky; host reaction
    dict(line=7, set="stage", frac=1, cam=wide(750, 1500, 0.9, 1.0), life="dust",
         actors=[A("unger", 700, 2200, 0.82, expr=[(0, "smug"), (0.5, "joy")], pose="hold"),
                 A("host", 1140, 2230, 0.78, expr=[(0, "joy"), (0.6, "smug")], pose="arms_up", flip=True)],
         props=patent_doc(700 - 100, 2200 - 760 * 0.82, 200, 1388, seal="#e8b83a", ribbon="#c8283a")),
    dict(line=7, set="stage", frac=1, cam=close(700, 2200, 0.82, 1.75, dx=15), life="dust",
         actors=[A("unger", 700, 2200, 0.82, expr=[(0, "joy"), (0.4, "shock"), (0.7, "joy")], pose="arms_up", shake=2)]),
    dict(line=7, set="stage", frac=0.6, cam=close(1140, 2230, 0.78, 1.7, dx=-15), life="dust",
         actors=[A("host", 1140, 2230, 0.78, expr=[(0, "shock"), (0.5, "joy")], pose="hold", flip=True, nod=1)]),
    # 8 the pop: wide MRI room; insert of the joint at rest
    dict(line=8, set="mri", frac=1, cam=wide(760, 1500, 0.9, 1.0), life="dust",
         actors=[A("sci", 460, 2220, 0.8, expr=[(0, "neutral"), (0.5, "smug")], pose="point"),
                 A("sci2", 860, 2240, 0.74, expr=[(0, "neutral"), (0.5, "shock")], pose="hold")]),
    dict(line=8, set="mri", frac=0.8, cam=insert(750, 1200, 1.5, 1.65, dy=-10), back_depth=1.0, life="dust",
         props=joint_diagram(750, 1200, 300, 1390, cavity=0.0)),
    # 9 the cavity forms (POP); the two scientists arguing
    dict(line=9, set="mri", frac=1, cam=insert(750, 1200, 1.55, 1.75, dy=10), back_depth=1.0, life="dust",
         props=joint_diagram(750, 1200, 300, 1391, cavity=1.0) + crack_burst(930, 700, 90, 1392, word="POP")),
    dict(line=9, set="mri", frac=0.9, cam=wide(700, 1520, 0.92, 1.0), life="dust",
         actors=[A("sci", 420, 2220, 0.8, expr=[(0, "smug"), (0.5, "angry")], pose="point"),
                 A("sci2", 860, 2240, 0.74, expr=[(0, "angry"), (0.55, "smug")], pose="point", flip=True, shake=2)]),
    # 10 the 2011 study: bar chart insert; close on sci2 nodding
    dict(line=10, set="study", frac=1, cam=insert(750, 1100, 1.6, 1.75, dx=-20), back_depth=1.0, life="dust",
         props=bar_chart(470, 800, 560, 1393)),
    dict(line=10, set="study", frac=0.7, cam=close(1000, 2220, 0.82, 1.75, dx=15), life="dust",
         actors=[A("unger", 1000, 2220, 0.82, expr=[(0, "neutral"), (0.4, "joy")], pose="hold", flip=True, nod=1)]),
    # 11 the caveat: grip gauge insert; Unger's face falls a little
    dict(line=11, set="study", frac=1, cam=wide(760, 1500, 0.92, 1.0), life="dust",
         actors=[A("unger", 1000, 2220, 0.82, expr=[(0, "joy"), (0.5, "grief")], pose="slump", flip=True),
                 A("sci2", 460, 2240, 0.74, expr=[(0, "neutral"), (0.45, "smug")], pose="point")]),
    dict(line=11, set="study", frac=0.9, cam=insert(750, 1150, 1.8, 2.0, dx=15), back_depth=1.0, life="dust",
         props=grip_gauge(750, 1080, 200, 1394, level=0.32)),
    # 12 takeaway: GP with a patient (Unger as the patient? no: generic clinic) -> swollen-hand insert -> Unger's
    # final grin and pull back
    dict(line=12, set="clinic", frac=1, cam=insert(750, 1500, 1.35, 1.5, dy=-10), life="dust",
         props=big_hand(750, 1900, 1.05, 1395, side="left", curl=0.0, swollen=True, **SKN)
         + arrow(1180, 1080, 900, 1300, 22, 1396)),
    dict(line=12, set="clinic", frac=0.8, cam=close(1000, 2220, 0.8, 1.7, dx=-15), life="dust",
         actors=[A("gp", 1000, 2220, 0.8, expr=[(0, "neutral"), (0.5, "smug")], pose="point", flip=True, nod=1)]),
    dict(line=12, set="office", frac=1, cam=dict(z=(1.35, 0.95), c0=(UX + 60, 1360), c1=(760, 1460)), life="dust",
         actors=[A("unger", UX, UY, US, expr=[(0, "smug"), (0.5, "joy")], pose="arms_up", nod=1),
                 A("gp", RX, RY, RS, expr=[(0, "neutral"), (0.6, "joy")], pose="hold", flip=True)],
         props=crack_burst(UX - 150, UY - 1330 * US, 60, 1397)),
]

EPISODE = dict(
    id="h013-knuckles",
    title="He Cracked One Hand's Knuckles for 50 Years",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.2,
    tail=0.5,
    thumbnail=dict(set="stage", word="CRACK!", color="#fff04a", z=1.75, c=(640, 1430), word_y=60,
                   actors=[A("unger", UX, UY, US, expr="shock", pose="stand", shake=3)],
                   props=big_hand(830, 1900, 0.55, 1398, side="left", curl=0.85, **SKN)
                   + speed_lines(900, 1180, 900, 1420, 3, 1400, 50)),
)
