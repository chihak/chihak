"""h017: Leonard Thompson, the first person treated with insulin. Toronto General Hospital, January 1922.

Stream A ("Medical History in 60 Seconds").

Facts checked against:
  - Leonard Thompson (born 17 July 1908, died 1935) was admitted to Toronto General Hospital weighing about 65 lb,
    near diabetic coma. Sources give his age as 13 or 14 (born July 1908 -> 13 in January 1922), so the script just says
    "a teenage boy". First injection of Banting and Best's pancreatic extract on 11 January 1922: little effect, and an
    impurity caused a reaction. Second injection on 23 January 1922 of the extract purified by J. B. Collip: dramatic
    success, blood and urine glucose fell. He lived until 1935 (bronchopneumonia), i.e. about 13 more years.
    University of Toronto, "The Discovery and Early Development of Insulin" (https://collections.library.utoronto.ca/explore/insulin/about/patients) ;
    PBS NewsHour, "How a dying boy became the first to beat diabetes" (https://www.pbs.org/newshour/health/how-a-dying-boy-became-the-first-to-beat-diabetes) ;
    Science Museum Group, "Leonard Thompson 1908-1935" (https://collection.sciencemuseumgroup.org.uk/people/cp167047/leonard-thompson) ;
    Ohio State Origins, "The First Insulin Injection as a Treatment for Diabetes" (https://origins.osu.edu/read/first-insulin-injection-treatment-diabetes) ;
    Nature Milestones (https://www.nature.com/articles/d42859-021-00004-3.pdf).
  - Before insulin, type 1 diabetes was effectively fatal; the best treatment was severe calorie restriction
    ("starvation diets", F. M. Allen) that extended life by months to a year or two.
    Nobel Prize outreach, "The miracle discovery that reversed the diabetes death sentence" (https://www.nobelprize.org/the-miracle-discovery-that-reversed-the-diabetes-death-sentence/) ;
    Mayo Clinic News Network, "A line in the sand" (https://newsnetwork.mayoclinic.org/discussion/a-line-in-the-sand-mayo-clinics-role-in-insulin-research-2/).
  - Frederick Banting (a young surgeon) and student assistant Charles Best began experiments in J. J. R. Macleod's
    University of Toronto lab on 17 May 1921; their pancreatic extract kept diabetic dogs alive; biochemist James
    Collip then purified it for human use.
    The Canadian Encyclopedia, "The Discovery of Insulin" (https://www.thecanadianencyclopedia.ca/en/article/the-discovery-of-insulin) ;
    Science History Institute, "Frederick Banting, Charles Best, James Collip, and John Macleod" (https://sciencehistory.org/education/scientific-biographies/frederick-banting-charles-best-james-collip-and-john-macleod/).
  - Banting, Best and Collip assigned the Canadian patent to the University of Toronto for $1 each (signed 19 Dec
    1922, recorded Jan 1923). The popular quote "Insulin belongs to the world" has no verified source (Snopes), so the
    script does not use it. Nobel Prize 1923 to Banting and Macleod (not used in the script).
    Snopes fact check via Yahoo News (https://ca.news.yahoo.com/fact-check-claim-scientist-sold-130000852.html) ;
    University of Toronto Insulin 100 ; Canadian Encyclopedia (as above).
  - The popular "Christmas ward of comatose children" story is unverified and is not used.

Budget: 3 character sheets + 1 thumbnail (Pro) + 10 shot images (Flash).
"""

LINES = [
    "Toronto, January 1922. A teenage boy weighs just sixty-five pounds, and he is dying.",
    "His name is Leonard Thompson. He has diabetes.",
    "Back then, that was a death sentence.",
    "The best treatment was a near-starvation diet that bought months, maybe a year or two.",
    "But at the University of Toronto, young surgeon Frederick Banting and student Charles Best have a bold idea.",
    "Pull the missing hormone out of the pancreas, and inject it.",
    "In their lab, it kept diabetic dogs alive.",
    "On January eleventh, Leonard becomes their first patient.",
    "It barely works. The extract is too impure, and he has a bad reaction.",
    "So biochemist James Collip works night after night to purify it.",
    "Twelve days later, they try again.",
    "This time, Leonard's blood sugar falls sharply, and he starts getting stronger.",
    "He lives thirteen more years.",
    "Banting, Best and Collip then sell the patent to their university, for one dollar each.",
    "Today, insulin keeps millions of people alive.",
    "A death sentence became a daily injection, and it started with one boy.",
]

CAST_SHEETS = {
    "leo": "Leonard Thompson, a teenage boy of 1922 (gentle caricature, respectful): very thin pale face, hollow cheeks, "
           "big sad hazel eyes, short sandy-brown hair parted to one side, protruding ears, wearing plain white cotton "
           "hospital pyjamas.",
    "bant": "Frederick Banting aged 30 in 1922 (caricature): Canadian surgeon, long rectangular face, strong square jaw, "
            "dark-brown hair slicked back with a side parting, heavy dark eyebrows, intense serious eyes, tall and broad "
            "shouldered, white lab coat over a grey waistcoat and dark tie.",
    "best": "Charles Best aged 22 in 1922 (caricature): Canadian medical student, boyish round face, wavy fair blond hair, "
            "bright blue eyes, eager grin, slim build, rolled-up shirt sleeves, white lab coat, bow tie.",
}

IMAGES = {
    "ward": dict(cast=["leo"], prompt="Winter 1922, Toronto General Hospital children's ward, cold blue window light and one warm "
                 "lamp. The reference boy lies very thin and exhausted in a white iron hospital bed, his worried mother in a "
                 "1920s cloche hat and wool coat sits beside him holding his hand, medium-wide shot. Tasteful and respectful."),
    "boy_close": dict(cast=["leo"], prompt="Close-up of the reference boy's tired thin face on a white pillow, half-closed eyes, "
                      "pale skin, frost on the window behind him out of focus, soft cold morning light. Tasteful, gentle."),
    "diet": dict(cast=["leo"], prompt="1921 home kitchen table: the reference boy, very thin, sits staring sadly at a nearly empty "
                 "white plate holding only a few lettuce leaves and one boiled egg, a nurse-like aunt measuring food on a small "
                 "brass scale beside him, dim lamp light, medium shot."),
    "lab": dict(cast=["bant", "best"], prompt="1921 University of Toronto physiology lab, summer sunlight through tall windows, "
                "glass flasks, test tubes and a Bunsen burner. The reference surgeon and the reference blond student lean over "
                "a bench together, excited, the student holding up a flask of cloudy pale-yellow liquid, the surgeon pointing "
                "at it, a friendly mixed-breed dog with a wagging tail sitting on the floor beside them, wide shot."),
    "dog": dict(cast=["best"], prompt="Close-up insert: the reference blond student kneels and happily pats a lively, healthy "
                "mixed-breed dog with a bandage on its belly, the dog licking his hand, warm sunlit 1921 lab behind. Cheerful."),
    "first_shot": dict(cast=["leo", "bant"], prompt="Toronto General Hospital 1922, by the bed: a young house doctor in a white coat "
                       "gives the reference thin boy an injection in the arm with an old glass syringe, the reference surgeon "
                       "watching tensely from the foot of the bed, arms folded, cold blue light, medium shot. No blood."),
    "fail": dict(cast=["bant"], prompt="Night, 1922 lab: the reference surgeon sits slumped at a bench with his head in his hands, "
                 "a flask of murky brown cloudy extract in front of him, one green-shaded lamp, deep cobalt shadows."),
    "collip": dict(prompt="Night, 1922 biochemistry lab: an original caricature biochemist of 1922 (James Collip), lean, oval face, "
                   "round wire spectacles, short neat dark hair, rolled sleeves and waistcoat, carefully pours a glowing clear "
                   "liquid between glass flasks, rows of bottles and a clock showing late night, warm lamp light and steam."),
    "recovery": dict(cast=["leo"], prompt="Bright late-winter sunlight in a 1922 hospital ward: the reference boy, still thin but "
                     "with colour in his cheeks, sits up in his iron bed eating a bowl of porridge and smiling, a nurse in a "
                     "1920s white cap laughs beside him, golden light shafts and dust motes."),
    "dollar": dict(cast=["bant", "best"], prompt="1922 university office, warm lamp light: the reference surgeon and the reference "
                   "blond student, and a third man with round wire spectacles, stand at a wooden desk; on the desk lies a "
                   "single large silver one-dollar coin beside a fountain pen and a document with a red wax seal. No legible "
                   "writing anywhere. Medium shot, proud quiet smiles."),
}

SHOTS = [
    dict(line=0, frac=1.0, img="ward", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.55), c1=(0.5, 0.5)), life="dust"),
    dict(line=0, frac=0.8, img="boy_close", cam=dict(z=(1.05, 1.22), c0=(0.5, 0.6), c1=(0.48, 0.63))),
    dict(line=1, img="ward", cam=dict(z=(1.6, 1.75), c0=(0.42, 0.5), c1=(0.45, 0.48))),
    dict(line=2, img="boy_close", cam=dict(z=(1.3, 1.5), c0=(0.48, 0.66), c1=(0.48, 0.64)), life="dust"),
    dict(line=3, img="diet", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.55), c1=(0.48, 0.5)), life="dust"),
    dict(line=3, frac=0.6, img="diet", cam=dict(z=(1.7, 1.9), c0=(0.45, 0.65), c1=(0.5, 0.68))),
    dict(line=4, img="lab", cam=dict(z=(1.0, 1.12), c0=(0.5, 0.5), c1=(0.52, 0.47)), life="dust"),
    dict(line=4, frac=0.6, img="lab", cam=dict(z=(1.6, 1.75), c0=(0.38, 0.52), c1=(0.6, 0.52))),
    dict(line=5, img="lab", cam=dict(z=(1.9, 2.1), c0=(0.52, 0.6), c1=(0.54, 0.62))),
    dict(line=6, img="dog", cam=dict(z=(1.0, 1.18), c0=(0.5, 0.55), c1=(0.5, 0.5)), life="dust"),
    dict(line=7, img="first_shot", cam=dict(z=(1.0, 1.12), c0=(0.5, 0.5), c1=(0.5, 0.48)), life="dust"),
    dict(line=7, frac=0.6, img="first_shot", cam=dict(z=(1.8, 2.0), c0=(0.45, 0.55), c1=(0.47, 0.55)), shake=2),
    dict(line=8, img="fail", cam=dict(z=(1.0, 1.18), c0=(0.5, 0.5), c1=(0.5, 0.45)), life="dust"),
    dict(line=8, frac=0.6, img="boy_close", cam=dict(z=(1.5, 1.7), c0=(0.46, 0.66), c1=(0.48, 0.65)), shake=2),
    dict(line=9, img="collip", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.55, 0.48)), life="dust"),
    dict(line=9, frac=0.6, img="collip", cam=dict(z=(1.8, 2.0), c0=(0.5, 0.55), c1=(0.52, 0.55))),
    dict(line=10, img="first_shot", cam=dict(z=(1.3, 1.45), c0=(0.6, 0.4), c1=(0.4, 0.45))),
    dict(line=11, img="recovery", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.55), c1=(0.5, 0.5)), life="dust"),
    dict(line=11, frac=0.6, img="recovery", cam=dict(z=(1.7, 1.9), c0=(0.45, 0.45), c1=(0.45, 0.42))),
    dict(line=12, img="ward", cam=dict(z=(1.3, 1.15), c0=(0.5, 0.5), c1=(0.5, 0.52)), life="dust"),
    dict(line=13, img="dollar", cam=dict(z=(1.0, 1.12), c0=(0.5, 0.45), c1=(0.5, 0.48)), life="dust"),
    dict(line=13, frac=0.6, img="dollar", cam=dict(z=(1.9, 2.15), c0=(0.5, 0.72), c1=(0.5, 0.72))),
    dict(line=14, img="recovery", cam=dict(z=(1.35, 1.15), c0=(0.5, 0.45), c1=(0.5, 0.5)), life="dust"),
    dict(line=15, img="boy_close", cam=dict(z=(1.0, 1.2), c0=(0.5, 0.55), c1=(0.48, 0.62)), life="dust"),
]

EPISODE = dict(
    id="h017-insulin",
    engine="gen",
    title="How a Dying Boy Got the First Insulin Shot",
    lines=LINES,
    cast={},
    sets={},
    cast_sheets=CAST_SHEETS,
    images=IMAGES,
    shots=SHOTS,
    thumbnail=dict(word="LAST HOPE", color="#f2c14e", word_y=60, cast=["leo"],
                   img_prompt="Thumbnail close-up: the reference very thin boy in a hospital bed, eyes wide with fear and hope, "
                              "staring at an old glass syringe of pale-yellow liquid held up in a doctor's hand in the foreground, "
                              "cold blue light and one warm lamp. Leave the top fifth of the frame as plain dark wall (for a title "
                              "word added later). Tasteful, no blood."),
)
