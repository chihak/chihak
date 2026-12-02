"""h001: Ignaz Semmelweis — the doctor who told doctors to wash their hands.

Facts checked against:
  - Best M, Neuhauser D. Ignaz Semmelweis and the birth of infection control. Qual Saf Health Care 2004;13:233-4. doi:10.1136/qhc.13.3.233
  - Encyclopaedia Britannica, "Ignaz Semmelweis": https://www.britannica.com/biography/Ignaz-Semmelweis
  - Atalić B. Acta Med Hist Adriat 2018;16(1):9-18 (200th anniversary review)
Key facts: First Obstetric Clinic (doctors/students) had far higher puerperal fever mortality than the
Second (midwives); 1847 Kolletschka died after a scalpel cut at autopsy; chlorinated lime hand-washing
cut deaths to ~1-2%; idea rejected; his post was not renewed; open letters (1861-62) called opponents
murderers; committed to an asylum in Vienna (Döbling) in July 1865, beaten, died ~2 weeks later
(13 Aug 1865) aged 47 of sepsis from a wound; vindicated by germ theory (Pasteur, Lister).
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from people import C
from sets import interior, street, bed, table, lamp, basin, bottle, scalpel, letters, candle, door, SET_W
from kit import blob, ink, ellipse_pts, rect_pts, glint, INK

CAST = {
    "semm": C(seed=3, hair="sides", hair_color="#3b2a1e", facial="mustache", nose="bulb", age=0.45, jaw=0.45,
              coat="#2f4aa8", coat_dark="#1f2f73", collar_color="#7a1e1e"),
    "semm_old": C(seed=4, hair="sides", hair_color="#8a8076", facial="mustache", facial_color="#9a9086", nose="bulb", age=0.85, jaw=0.45,
                  coat="#5b5f7a", coat_dark="#3e4158", collar="none", skin="#e88a74", skin_dark="#b85e4c"),
    "guard": C(seed=7, build="huge", head_w=1.25, jaw=0.95, hair="slick", facial="stubble", nose="bulb", nose_size=1.3, age=0.6,
               coat="#6b6f4a", coat_dark="#4a4d33", collar="none", skin="#e9775f", skin_dark="#b9533f"),
    "prof": C(seed=11, build="thin", head_h=1.15, nose="long", nose_size=1.4, hair="bald", facial="sideburns", facial_color="#d8d2c8",
              hat="top", age=0.85, coat="#1d1a22", coat_dark="#0f0d12", ring=True),
    "fat_doc": C(seed=13, build="huge", head_w=1.15, jaw=0.7, hair="bald", facial="big_mustache", facial_color="#5a3a24", nose="bulb",
                 nose_size=1.2, age=0.55, coat="#7a4a2e", coat_dark="#55331f", collar_color="#2b3f8f"),
    "kolle": C(seed=17, build="normal", hair="mop", hair_color="#c98a2b", facial="beard", facial_color="#b07422", nose="hook",
               age=0.35, coat="#2f6b4f", coat_dark="#1f4a36"),
    "mother": C(seed=21, build="short", hair="long", hair_color="#5a2a1a", nose="bulb", nose_size=0.8, age=0.2, jaw=0.2,
                skin="#f5a08a", skin_dark="#d1735f", skin_light="#ffc4b0", coat="#c96a8a", coat_dark="#9a4a66", collar="gown",
                hat="bonnet", hat_color="#f3e6c8"),
    "midwife": C(seed=23, build="short", head_w=1.1, hair="long", hair_color="#2a1c14", nose="bulb", age=0.6, jaw=0.6,
                 coat="#4f7fb0", coat_dark="#365a80", collar="apron", hat="bonnet", hat_color="#ffffff"),
}

PATIENT = dict(skin="#f2a58c", hair="#4a2a1a")


def asylum():
    return interior("night", 101, windows=((980, 380, 300, 420),), doors=((200, 700, 340, 660, True),), night=True)


def ward_doc():
    beds = "".join(bed(100 + (i % 2) * 760, 1520 + (i // 2) * 360, None, 200 + i, occupant=PATIENT) for i in range(4))
    return interior("ward", 102, windows=((180, 360, 240, 360), (1080, 360, 240, 360)), extras_mid=beds)


def ward_mid():
    beds = "".join(bed(100 + (i % 2) * 760, 1520 + (i // 2) * 360, None, 300 + i, occupant=PATIENT) for i in range(4))
    return interior("day", 103, windows=((560, 340, 380, 420),), extras_mid=beds)


def night_street():
    return street("night", 104)


def autopsy():
    body = blob([(420, 1560), (1100, 1540), (1120, 1640), (400, 1660)], "#e9e2d2", 5, 105)  # covered body, no gore
    tbl = table(380, 1640, 760, None, 106, top="#6d6a78") if False else ""
    from sets import PALETTES
    p = PALETTES["night"]
    tbl = table(380, 1640, 760, p, 106, top="#6d6a78")
    return interior("night", 107, windows=(), doors=((1100, 700, 300, 640, False),), extras_mid=tbl + body + lamp(760, 980, 108))


def scrub_room():
    from sets import PALETTES
    p = PALETTES["ward"]
    stuff = table(300, 1560, 900, p, 109, top="#9a8a6a") + basin(600, 1450, 110) + bottle(1000, 1360, 111)
    return interior("ward", 112, windows=((560, 340, 380, 420),), extras_mid=stuff)


def lecture():
    return interior("interior", 113, windows=((1000, 300, 320, 520),), doors=((150, 650, 320, 700, False),))


def study():
    from sets import PALETTES
    p = PALETTES["night"]
    stuff = table(200, 1650, 1100, p, 114, top="#5a3a2a") + letters(700, 1600, 7, 115) + candle(1150, 1640, 116)
    return interior("night", 117, windows=((900, 420, 300, 380),), night=True, extras_mid=stuff)


SETS = dict(asylum=asylum, ward_doc=ward_doc, ward_mid=ward_mid, street=night_street, autopsy=autopsy,
            scrub=scrub_room, lecture=lecture, study=study)


# --- shot helpers -------------------------------------------------------
def A(cid, x=750, y=2150, s=0.75, **kw):
    d = dict(id=cid, x=x, y=y, s=s)
    d.update(kw)
    return d


def head_y(y, s):
    return y - 1120 * s


def close(x, y, s, z=1.7):
    return dict(z=(z, z * 1.08), c0=(x, head_y(y, s) + 60), c1=(x, head_y(y, s) + 40))


def wide(cx=750, cy=1500, z0=0.86, z1=0.95):
    return dict(z=(z0, z1), c0=(cx - 40, cy), c1=(cx + 40, cy - 30))


LINES = [
    "Vienna, 1865. A doctor is being dragged into an asylum.",
    "Eighteen years earlier, he told doctors to wash their hands.",
    "And they never forgave him.",
    "It's 1847. Ignaz Semmelweis works in Vienna's giant maternity hospital.",
    "In the ward run by doctors, almost one mother in ten dies of fever.",
    "In the ward run by midwives, far fewer do.",
    "Some women would rather give birth in the street.",
    "Then his friend Kolletschka is cut by a student's scalpel during an autopsy,",
    "and dies of the very same fever.",
    "Semmelweis sees it. Doctors walk straight from the corpses to the mothers.",
    "Their hands are carrying death.",
    "So he makes everyone scrub in chlorine.",
    "Deaths in his ward drop to about one in a hundred.",
    "But senior doctors refuse to believe they are the problem.",
    "He loses his post, and writes furious letters calling them murderers.",
    "In the asylum, guards beat him. Two weeks later, he dies at forty-seven, of an infected wound.",
    "Within decades, germ theory proved him right.",
    "Every time you wash your hands, you are finishing his argument.",
]

SHOTS = [
    # 0 hook: dragged in
    dict(line=0, set="asylum", frac=1.2, cam=dict(z=(0.95, 1.12), c0=(600, 1500), c1=(560, 1380)), life="dust",
         actors=[A("guard", 420, 2180, 0.8, expr="angry", pose="hold"), A("semm_old", 820, 2160, 0.72, expr=[(0, "fear"), (0.5, "shock")], pose="arms_up", shake=6, lean=0.08)]),
    dict(line=0, set="asylum", frac=0.8, cam=close(820, 2160, 0.72, 1.75), actors=[A("semm_old", 820, 2160, 0.72, expr="shock", pose="arms_up", shake=4)]),
    # 1
    dict(line=1, set="scrub", frac=1, cam=dict(z=(1.5, 1.8), c0=(620, 1460), c1=(640, 1430)), life="dust"),
    # 2 reaction: smug professors
    dict(line=2, set="lecture", frac=1, cam=wide(750, 1500, 0.9, 1.0), life="dust",
         actors=[A("prof", 520, 2150, 0.78, expr="smug", pose="stand"), A("fat_doc", 1010, 2170, 0.74, expr=[(0, "neutral"), (0.4, "smug")], pose="hold")]),
    # 3 young Semmelweis intro
    dict(line=3, set="ward_doc", frac=1, cam=dict(z=(0.88, 1.0), c0=(750, 1550), c1=(760, 1500)), life="dust",
         actors=[A("semm", 760, 2200, 0.8, expr=[(0, "neutral"), (0.55, "joy")], pose="stand")]),
    dict(line=3, set="ward_doc", frac=0.7, cam=close(760, 2200, 0.8, 1.6), actors=[A("semm", 760, 2200, 0.8, expr="joy", pose="stand")]),
    # 4 doctors' ward deaths
    dict(line=4, set="ward_doc", frac=1, cam=dict(z=(1.0, 1.25), c0=(450, 1650), c1=(500, 1600)), life="dust",
         actors=[A("prof", 1150, 2200, 0.7, expr="neutral", pose="stand", flip=True)]),
    dict(line=4, set="ward_doc", frac=0.8, cam=close(760, 2200, 0.8, 1.7), actors=[A("semm", 760, 2200, 0.8, expr="grief", pose="slump")]),
    # 5 midwives ward
    dict(line=5, set="ward_mid", frac=1, cam=dict(z=(0.9, 1.05), c0=(700, 1600), c1=(780, 1560)), life="dust",
         actors=[A("midwife", 780, 2180, 0.8, expr=[(0, "neutral"), (0.5, "joy")], pose="hold")]),
    # 6 street
    dict(line=6, set="street", frac=1, cam=dict(z=(0.95, 1.15), c0=(700, 1500), c1=(720, 1420)), life="rain",
         actors=[A("mother", 720, 2150, 0.8, expr=[(0, "fear"), (0.6, "grief")], pose="hold")]),
    # 7 Kolletschka autopsy
    dict(line=7, set="autopsy", frac=1, cam=dict(z=(0.95, 1.05), c0=(750, 1550), c1=(740, 1500)), life="smoke",
         actors=[A("kolle", 560, 2150, 0.78, expr="neutral", pose="hold"), A("fat_doc", 1060, 2170, 0.7, expr="neutral", pose="hold", flip=True)]),
    dict(line=7, set="autopsy", frac=0.8, cam=dict(z=(2.1, 2.4), c0=(760, 1600), c1=(770, 1590)),
         props=scalpel(600, 1610, 120, -0.3, True) + blob(ellipse_pts(980, 1640, 60, 50, 10, 121), "#f08a6e", 4, 122)),
    dict(line=7, set="autopsy", frac=0.7, cam=close(560, 2150, 0.78, 1.7), actors=[A("kolle", 560, 2150, 0.78, expr="shock", pose="hold", shake=3)]),
    # 8 Kolletschka dies
    dict(line=8, set="ward_doc", frac=1, cam=dict(z=(1.2, 1.45), c0=(420, 1560), c1=(400, 1520)), life="dust",
         props=blob(ellipse_pts(260, 1490, 60, 22, 10, 123), "#c98a2b", 3, 124),
         actors=[A("semm", 1000, 2200, 0.78, expr="grief", pose="slump", flip=True)]),
    # 9 realisation
    dict(line=9, set="lecture", frac=0.8, cam=close(760, 2180, 0.8, 1.8), actors=[A("semm", 760, 2180, 0.8, expr=[(0, "neutral"), (0.3, "shock")], pose="stand", nod=1)]),
    dict(line=9, set="autopsy", frac=1, cam=dict(z=(0.9, 1.0), c0=(900, 1500), c1=(600, 1500)), life="smoke",
         actors=[A("prof", 1150, 2160, 0.74, expr="smug", pose="hold", move=(-620, 0), flip=True)]),
    dict(line=9, set="ward_doc", frac=0.9, cam=dict(z=(0.95, 1.05), c0=(1000, 1550), c1=(700, 1550)), life="dust",
         actors=[A("prof", 1250, 2200, 0.74, expr="smug", pose="hold", move=(-500, 0), flip=True)]),
    # 10 hands carrying death (insert)
    dict(line=10, set="ward_doc", frac=1, cam=dict(z=(1.9, 2.3), c0=(1060, 1220), c1=(1060, 1200)), focus_blur=0,
         actors=[A("prof", 1150, 2100, 0.9, expr="neutral", pose="hold", flip=True)]),
    # 11 scrub in chlorine
    dict(line=11, set="scrub", frac=1, cam=dict(z=(0.95, 1.1), c0=(750, 1500), c1=(700, 1450)), life="dust",
         actors=[A("semm", 760, 2200, 0.8, expr="angry", pose="point")]),
    dict(line=11, set="scrub", frac=0.8, cam=dict(z=(1.7, 2.0), c0=(950, 1400), c1=(1000, 1380)),
         actors=[A("fat_doc", 1100, 2200, 0.7, expr="angry", pose="hold", flip=True)]),
    # 12 deaths drop
    dict(line=12, set="ward_mid", frac=1, cam=dict(z=(0.95, 1.1), c0=(750, 1600), c1=(750, 1550)), life="dust",
         actors=[A("semm", 760, 2200, 0.8, expr=[(0, "neutral"), (0.4, "joy")], pose="arms_up")]),
    # 13 rejection
    dict(line=13, set="lecture", frac=1, cam=wide(750, 1500, 0.92, 1.05), life="dust",
         actors=[A("prof", 470, 2150, 0.78, expr="smug", pose="point"), A("fat_doc", 1050, 2170, 0.74, expr=[(0, "smug"), (0.5, "joy")], pose="hold")]),
    dict(line=13, set="lecture", frac=0.7, cam=close(760, 2180, 0.8, 1.7), actors=[A("semm", 760, 2180, 0.8, expr="angry", pose="stand", shake=2)]),
    # 14 letters
    dict(line=14, set="study", frac=1, cam=dict(z=(1.0, 1.2), c0=(750, 1500), c1=(720, 1430)), life="dust",
         actors=[A("semm", 520, 2150, 0.8, expr=[(0, "angry"), (0.5, "shock"), (0.75, "angry")], pose="point", shake=2)]),
    dict(line=14, set="study", frac=0.6, cam=dict(z=(2.0, 2.3), c0=(720, 1580), c1=(700, 1570))),
    # 15 asylum death
    dict(line=15, set="asylum", frac=1, cam=dict(z=(1.0, 1.15), c0=(650, 1500), c1=(620, 1460)), life="dust",
         actors=[A("guard", 420, 2180, 0.8, expr="angry", pose="point"), A("semm_old", 900, 2160, 0.72, expr="fear", pose="slump", shake=3)]),
    dict(line=15, set="asylum", frac=1, cam=dict(z=(1.15, 1.35), c0=(1150, 700), c1=(1150, 650)), life="dust"),
    # 16 vindicated
    dict(line=16, set="ward_mid", frac=1, cam=dict(z=(0.9, 1.0), c0=(750, 1600), c1=(760, 1560)), life="dust",
         actors=[A("midwife", 520, 2180, 0.76, expr="joy", pose="hold"), A("mother", 1000, 2180, 0.76, expr="joy", pose="hold", flip=True)]),
    # 17 closing: hands + basin
    dict(line=17, set="scrub", frac=1, cam=dict(z=(1.3, 1.7), c0=(620, 1450), c1=(610, 1420)), life="dust"),
]

EPISODE = dict(
    id="h001-semmelweis",
    title="He Was Locked Up For Telling Doctors To Wash Their Hands",
    lines=LINES,
    cast=CAST,
    sets=SETS,
    shots=SHOTS,
    voice="af_heart",
    speed=1.12,
    thumbnail=dict(set="asylum", word="UNWASHED", color="#f2c14e", z=1.55, c=(760, 1330), word_y=60,
                   actors=[A("semm_old", 760, 2160, 0.8, expr="shock", pose="arms_up")]),
)
