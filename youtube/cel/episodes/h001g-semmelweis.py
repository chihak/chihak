"""h001g: Semmelweis remade with the "gen" engine (Gemini images + ElevenLabs), as the template for image-based cel stories.

Facts as in h001-semmelweis.py (Best & Neuhauser 2004, doi:10.1136/qhc.13.3.233; Britannica).
Budget: 3 character sheets + 1 thumbnail (Pro) + 13 shot images (Flash) ≈ US$1.
"""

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

CAST_SHEETS = {
    "semm": "Ignaz Semmelweis aged 29 in 1847 (caricature): Hungarian doctor, big round lumpy head, receding dark-brown hair with "
            "thick sides, bushy dark moustache, small hooded eyes, rosy salmon skin, stocky build, dark cobalt-blue frock coat, "
            "cream waistcoat, dark red cravat.",
    "prof": "An original caricature senior Viennese professor of 1847: very tall and thin, long hooked nose, bald with white mutton-chop "
            "sideburns, tiny eyes, smug expression, black tall top hat, black frock coat, gold watch chain, gold ring.",
    "kolle": "An original caricature young doctor of 1847, Semmelweis's friend Jakob Kolletschka: curly ginger hair, short ginger beard, "
             "friendly round face, slim build, bottle-green frock coat, rolled sleeves, white apron.",
}

IMAGES = {
    "asylum": dict(cast=["semm"], prompt="Night, 1865, a gloomy asylum corridor lit by moonlight through barred windows (cobalt shadows, "
                   "pink-lit surfaces). Two huge burly guards in grey uniforms drag the same man as the reference, now 18 years older with "
                   "grey hair and grey moustache, struggling and terrified, wide shot."),
    "asylum_close": dict(cast=["semm"], prompt="Extreme close-up of the reference man aged 47, grey hair and grey moustache, face of pure shock, "
                         "huge eyes with pinprick pupils, guard's huge hand gripping his shoulder, moonlit asylum bars behind, out of focus."),
    "hands_basin": dict(prompt="Close-up insert: a pair of 19th-century doctor's hands with frock-coat cuffs held over a white enamel basin of "
                        "pale green chlorine water, dramatic warm lamp light, a stoneware bottle beside it, hospital 1847."),
    "smug_doctors": dict(cast=["prof"], prompt="1847 Vienna lecture hall, daylight shaft from a tall window. The reference professor and two other "
                         "senior doctors in top hats stand together laughing smugly, one pointing dismissively, medium-wide shot."),
    "ward_semm": dict(cast=["semm"], prompt="1847 Vienna General Hospital maternity ward, long room with rows of iron beds and pale mothers, sour "
                      "green-grey light. The reference young doctor stands in the aisle looking worried, medium shot."),
    "two_wards": dict(prompt="Split composition down the middle: left half a gloomy crowded maternity ward of doctors and students with "
                      "feverish pale mothers in iron beds and cold blue shadows; right half a bright, warm midwives' ward with calm mothers "
                      "holding babies and a midwife in a white bonnet. 1847."),
    "street": dict(prompt="Night, rain, 1847 Vienna cobblestone street under a gas lamp: a young pregnant woman wrapped in a shawl sits on a "
                   "doorstep, frightened but determined, looking toward a huge dark hospital building in the distance. Tasteful, no gore."),
    "autopsy": dict(cast=["kolle"], prompt="1847 dissecting room lit by one hanging oil lamp. The reference ginger-haired doctor flinches, clutching "
                    "his finger, as a clumsy medical student pulls back a scalpel; a body fully covered by a white sheet lies on the table "
                    "(no gore, nothing visible under the sheet)."),
    "grief": dict(cast=["semm", "kolle"], prompt="Night, a small hospital room: the reference ginger-haired doctor lies pale and feverish in an iron bed; "
                  "the reference young dark-moustached doctor sits beside him holding his hand, head down in grief, candle light."),
    "corpses_to_mothers": dict(cast=["prof"], prompt="Wide shot of an 1847 hospital corridor: a door on the left marked by darkness leads from the "
                               "dissecting room; the reference professor and a line of students in frock coats walk straight out of it toward a "
                               "maternity ward on the right, their hands visibly unwashed and stained. Ominous cobalt shadows."),
    "orders": dict(cast=["semm"], prompt="1847 hospital ward entrance: the reference young doctor, angry and determined, points firmly at a white basin "
                   "of chlorine water on a stand while three surprised medical students in frock coats hold up their hands, dynamic low angle."),
    "mothers_live": dict(prompt="Warm morning sunlight in an 1847 maternity ward: smiling mothers sitting up in iron beds holding healthy newborns, "
                         "a midwife in a white bonnet laughing, golden light shafts and dust motes."),
    "letters": dict(cast=["semm"], prompt="Night, a cramped study lit by one candle: the reference man, now older with greying hair, hunched over a desk "
                    "piled with letters, writing furiously with a quill, veins on his forehead, crumpled papers everywhere."),
}

SHOTS = [
    dict(line=0, frac=1.2, img="asylum", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.55), c1=(0.52, 0.5)), life="dust"),
    dict(line=0, frac=0.8, img="asylum_close", cam=dict(z=(1.05, 1.2), c0=(0.5, 0.45), c1=(0.5, 0.42)), shake=3),
    dict(line=1, img="hands_basin", cam=dict(z=(1.0, 1.25), c0=(0.5, 0.55), c1=(0.5, 0.5)), life="dust"),
    dict(line=2, img="smug_doctors", cam=dict(z=(1.15, 1.0), c0=(0.45, 0.45), c1=(0.5, 0.5)), life="dust"),
    dict(line=3, img="ward_semm", cam=dict(z=(1.0, 1.12), c0=(0.5, 0.6), c1=(0.5, 0.5)), life="dust"),
    dict(line=3, frac=0.6, img="ward_semm", cam=dict(z=(1.6, 1.75), c0=(0.47, 0.62), c1=(0.47, 0.6))),
    dict(line=4, img="two_wards", cam=dict(z=(1.5, 1.6), c0=(0.27, 0.5), c1=(0.3, 0.5))),
    dict(line=5, img="two_wards", cam=dict(z=(1.5, 1.6), c0=(0.73, 0.5), c1=(0.7, 0.5)), life="dust"),
    dict(line=6, img="street", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.6), c1=(0.48, 0.55)), life="rain"),
    dict(line=7, img="autopsy", cam=dict(z=(1.0, 1.1), c0=(0.5, 0.5), c1=(0.5, 0.45)), life="dust"),
    dict(line=7, frac=0.7, img="autopsy", cam=dict(z=(1.7, 1.9), c0=(0.45, 0.55), c1=(0.45, 0.52)), shake=2),
    dict(line=8, img="grief", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.55, 0.45)), life="dust"),
    dict(line=9, frac=0.6, img="ward_semm", cam=dict(z=(1.8, 2.0), c0=(0.47, 0.6), c1=(0.47, 0.58))),
    dict(line=9, img="corpses_to_mothers", cam=dict(z=(1.25, 1.3), c0=(0.35, 0.5), c1=(0.65, 0.5))),
    dict(line=10, img="corpses_to_mothers", cam=dict(z=(1.9, 2.1), c0=(0.5, 0.62), c1=(0.52, 0.6))),
    dict(line=11, img="orders", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.47, 0.45)), life="dust"),
    dict(line=11, frac=0.6, img="hands_basin", cam=dict(z=(1.4, 1.6), c0=(0.5, 0.6), c1=(0.5, 0.62))),
    dict(line=12, img="mothers_live", cam=dict(z=(1.0, 1.12), c0=(0.5, 0.55), c1=(0.5, 0.5)), life="dust"),
    dict(line=13, img="smug_doctors", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.5, 0.45)), life="dust"),
    dict(line=13, frac=0.6, img="orders", cam=dict(z=(1.8, 1.95), c0=(0.45, 0.3), c1=(0.45, 0.28)), shake=2),
    dict(line=14, img="letters", cam=dict(z=(1.0, 1.18), c0=(0.5, 0.55), c1=(0.5, 0.48)), life="dust"),
    dict(line=14, frac=0.6, img="letters", cam=dict(z=(1.8, 2.0), c0=(0.5, 0.7), c1=(0.55, 0.7))),
    dict(line=15, img="asylum", cam=dict(z=(1.2, 1.35), c0=(0.5, 0.5), c1=(0.5, 0.45)), life="dust", shake=2),
    dict(line=15, frac=0.8, img="asylum_close", cam=dict(z=(1.3, 1.5), c0=(0.5, 0.4), c1=(0.5, 0.38))),
    dict(line=16, img="mothers_live", cam=dict(z=(1.4, 1.2), c0=(0.5, 0.45), c1=(0.5, 0.5)), life="dust"),
    dict(line=17, img="hands_basin", cam=dict(z=(1.15, 1.35), c0=(0.5, 0.5), c1=(0.5, 0.55)), life="dust"),
]

EPISODE = dict(
    id="h001g-semmelweis",
    engine="gen",
    title="He Was Locked Up For Telling Doctors To Wash Their Hands",
    lines=LINES,
    cast={},
    sets={},
    cast_sheets=CAST_SHEETS,
    images=IMAGES,
    shots=SHOTS,
    thumbnail=dict(word="UNWASHED", color="#f2c14e", word_y=60, cast=["semm"],
                   img_prompt="Thumbnail close-up: the reference man aged 47 with grey hair and grey moustache, face of pure terror, "
                              "both hands raised in front of him, dragged by a huge guard's hand, moonlit asylum bars behind. Leave the "
                              "top fifth of the frame as plain dark wall (for a title word added later)."),
)
