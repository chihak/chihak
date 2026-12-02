"""h016: Can stress turn your hair white overnight? Marie Antoinette's legend, and what greying really is.

Stream B ("Why Does My Body Do That?"): "why does hair turn grey" / "can stress turn your hair grey" are evergreen
body questions; told through the Marie Antoinette legend ("Marie Antoinette syndrome", canities subita).

Facts checked against:
  - The legend: after the royal family's failed flight was stopped at Varennes (June 1791) and they were brought back
    to Paris, the Queen showed Madame Campan hair that had turned white; she sent the Princesse de Lamballe a ring with
    a lock of it inscribed "Blanchis par le malheur". Biographer Antonia Fraser thinks it had probably been greying
    already. Popular retellings also place it on the night before her execution (16 Oct 1793). Born 2 Nov 1755, so
    she was 35 in June 1791.
    Campan, Memoirs of the Court of Marie Antoinette (Project Gutenberg #3891, "The Queen's hair turns white from
    grief"); Fraser A., Marie Antoinette: The Journey (2001); Royal Central, "The hair of Marie Antoinette"
    https://royalcentral.co.uk/features/the-hair-of-marie-antoinette-128754/ ; Britannica, "Marie-Antoinette".
  - Medicine is sceptical; the hair shaft is dead keratin and cannot change colour once grown; the leading
    explanation for "overnight whitening" is a sudden (diffuse) alopecia areata that sheds pigmented hairs and leaves
    the grey/white ones. Nahm M, Navarini AA, Kelly EW. Canities subita: a reappraisal of evidence based on 196 case
    reports. Int J Trichology. 2013;5(2):63-68. PMC3877474 ; Navarini AA, Nobbe S, Trüeb RM. Marie Antoinette
    syndrome. Arch Dermatol. 2009;145(6):656. PMID 19528420 ; Healthline "Marie Antoinette syndrome".
  - Pigment and ageing: colour is made at the root by melanocytes replenished from melanocyte stem cells; with age the
    stem cells are depleted and new hairs grow in grey/white. Harvard Stem Cell Institute news (Jan 2020).
  - Stress study: Zhang B, ... Hsu Y-C. Hyperactivation of sympathetic nerves drives depletion of melanocyte stem
    cells. Nature. 2020;577:676-681. doi:10.1038/s41586-020-1935-3 (mice; resiniferatoxin pain injection; sympathetic
    nerves release noradrenaline, stem cells activate and are permanently depleted; new hair grows white).
    Harvard Health blog "Can stress really make hair (or fur) turn gray?" (cautions it is a mouse model).
  - Reversal: Rosenberg AM, ... Picard M. Quantitative mapping of human hair greying and reversal in relation to life
    stress. eLife. 2021;10:e67437. doi:10.7554/eLife.67437 (some grey hairs regained colour when stress eased);
    Columbia University Irving Medical Center news, 22 Jun 2021.
  - When to check: premature greying is mostly genetic, but can be linked to thyroid disease and vitamin B12
    deficiency; sudden patchy hair loss (alopecia areata) needs a doctor. Columbia "Go Ask Alice" (premature gray);
    University of Utah Health "Gray hairs in my 20s"; NHS "Alopecia areata".
Care: Marie Antoinette (died 1793) is drawn as a gentle caricature; the maid, scientist, patient and doctor are
generic originals.
Budget: 3 character sheets + 1 thumbnail (Pro) + 10 shot images (Flash).
"""

LINES = [
    "Paris, 1791. A queen pulls off her cap, and her hair has turned white.",
    "Marie Antoinette is thirty-five. Her family's escape has just failed at Varennes.",
    "Legend says the fear turned her hair white overnight.",
    "Her biographer thinks it was already greying. And doctors are sceptical.",
    "A hair is dead once it grows out. It can't change colour.",
    "Colour is added at the root, by pigment cells refilled from stem cells.",
    "With age, those stem cells run out, so new hairs grow in grey.",
    "So can stress do it? In 2020, Harvard scientists gave mice a painful injection.",
    "Their stress nerves burned through the pigment stem cells for good. The new fur grew in white.",
    "In 2021, a Columbia study found some grey hairs regained colour when stress eased.",
    "And overnight whitening? A likely answer: sudden hair loss that takes the dark hairs first.",
    "Most greying is genes and age. But very early greying, or hair falling out in patches, deserves a doctor's check.",
]

CAST_SHEETS = {
    "queen": "Marie Antoinette aged 35 in 1791 (gentle caricature): tall oval face, long elegant nose, small pursed lips, pale "
             "porcelain skin with pink cheeks, big tired blue eyes, slim neck; plain dark-grey silk travelling dress with a white "
             "fichu, a simple white linen cap. Show her hair both ways: piled-up ash-blonde hair, and the same hairstyle turned "
             "white.",
    "sci": "An original caricature modern lab scientist: woman in her 40s, round face, warm brown skin, big curly black hair tied "
           "back, round red glasses, wide expressive eyebrows, white lab coat over a mustard jumper, blue nitrile gloves.",
    "pat": "An original caricature modern man in his mid-30s: lanky, long chin, big ears, olive skin, messy dark-brown hair with "
           "a few grey streaks at the temples, thick eyebrows, teal hoodie.",
}

IMAGES = {
    "cap": dict(cast=["queen"], prompt="1791, a candle-lit palace room with faded blue-and-gold panelling: the reference queen, "
                "exhausted and haunted, lifts off her white linen cap to reveal piled hair that is completely white; a young "
                "lady's maid in a plain brown dress (generic) gasps with hands over her mouth on the right. Medium-wide shot."),
    "queen_close": dict(cast=["queen"], prompt="Close-up of the reference queen with completely white piled hair, wide frightened "
                        "eyes, trembling lip, holding her linen cap to her chest, warm candlelight on one side, cobalt shadow on the "
                        "other, a dark window behind."),
    "coach": dict(cast=["queen"], prompt="Night, 1791, a country road lined with angry villagers holding torches and National "
                  "Guard soldiers in blue coats with muskets surrounding a big dark-green travelling coach; through the coach window "
                  "the reference queen (blonde hair, cap) looks out in fear. Wide shot, orange torchlight and blue night."),
    "root": dict(prompt="A clean, friendly cartoon cutaway diagram of skin with one hair follicle under it: at the bulb at the "
                 "bottom, little round glowing pigment cells pass dark-brown colour into the growing hair, and a small cluster "
                 "of sleepy round stem cells waits beside them; the hair shaft rises out of the skin above. Warm pink skin layers, "
                 "no labels, no text."),
    "mirror": dict(cast=["pat"], prompt="Modern small bathroom, morning light: the reference man leans close to the mirror, "
                   "eyebrows raised in dismay, pinching a single grey hair at his temple; his reflection shows grey streaks. "
                   "Medium shot over his shoulder."),
    "lab": dict(cast=["sci"], prompt="A bright modern biology lab with rows of clean mouse cages: the reference scientist gently "
                "holds a small black lab mouse in her gloved hands and looks at it with concern and curiosity; a colleague in a "
                "lab coat in the background at a microscope. Medium shot, cool daylight."),
    "mice": dict(prompt="Close-up of two cute cartoon lab mice in a clean cage on wood shavings: one has a glossy all-black coat, "
                 "the other's black coat is now covered in big patches of pure white fur; both healthy and calm, soft lab light. "
                 "No text."),
    "calm": dict(cast=["pat"], prompt="The reference man relaxing on a sunny beach chair, eyes closed, peaceful smile, sea and "
                 "sky behind, golden afternoon light; his hair at the temples looks darker than before. Medium-wide shot."),
    "brush": dict(cast=["queen"], prompt="1791, candle-lit dressing table with an oval mirror: the reference queen, her remaining "
                  "hair snow-white, stares in shock at a silver hairbrush she holds up, which is full of fallen DARK golden-brown "
                  "hairs (clearly darker than the white hair on her head); more dark golden-brown strands lie on the table. "
                  "Medium shot, no gore."),
    "doctor": dict(cast=["pat"], prompt="A friendly modern GP clinic room: a kind middle-aged doctor (generic original, grey "
                   "beard, green cardigan, stethoscope) examines the scalp of the seated reference man with a small light, while "
                   "the man looks relieved; a blood-test tube rack on the desk. Medium shot, warm daylight."),
}

SHOTS = [
    # 0 hook
    dict(line=0, frac=1.0, img="cap", cam=dict(z=(1.05, 1.2), c0=(0.45, 0.5), c1=(0.42, 0.42)), life="dust"),
    dict(line=0, frac=0.8, img="queen_close", cam=dict(z=(1.1, 1.3), c0=(0.5, 0.42), c1=(0.5, 0.38)), shake=2),
    # 1 who
    dict(line=1, frac=0.6, img="cap", cam=dict(z=(1.8, 2.0), c0=(0.78, 0.45), c1=(0.75, 0.42))),
    dict(line=1, frac=1.0, img="coach", cam=dict(z=(1.0, 1.15), c0=(0.4, 0.5), c1=(0.6, 0.5)), life="embers"),
    # 2 legend
    dict(line=2, frac=0.6, img="coach", cam=dict(z=(1.8, 2.0), c0=(0.5, 0.45), c1=(0.52, 0.42)), shake=2),
    dict(line=2, frac=1.0, img="queen_close", cam=dict(z=(1.3, 1.1), c0=(0.5, 0.35), c1=(0.5, 0.45)), life="dust"),
    # 3 doubt
    dict(line=3, frac=1.0, img="brush", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.55), c1=(0.48, 0.48)), life="dust"),
    dict(line=3, frac=0.6, img="cap", cam=dict(z=(1.6, 1.8), c0=(0.3, 0.4), c1=(0.33, 0.37))),
    # 4 dead hair
    dict(line=4, frac=1.0, img="root", cam=dict(z=(1.6, 1.4), c0=(0.5, 0.3), c1=(0.5, 0.35))),
    dict(line=4, frac=0.6, img="mirror", cam=dict(z=(1.7, 1.9), c0=(0.55, 0.38), c1=(0.55, 0.35))),
    # 5 the root
    dict(line=5, frac=1.0, img="root", cam=dict(z=(1.15, 1.6), c0=(0.5, 0.55), c1=(0.5, 0.72)), life="dust"),
    # 6 ageing
    dict(line=6, frac=1.0, img="mirror", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.52, 0.45)), life="dust"),
    dict(line=6, frac=0.6, img="root", cam=dict(z=(1.9, 2.1), c0=(0.55, 0.78), c1=(0.5, 0.78))),
    # 7 Harvard
    dict(line=7, frac=1.0, img="lab", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.48, 0.45)), life="dust"),
    dict(line=7, frac=0.7, img="lab", cam=dict(z=(1.7, 1.9), c0=(0.5, 0.55), c1=(0.5, 0.58))),
    # 8 white fur
    dict(line=8, frac=1.0, img="mice", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.5, 0.5)), life="dust"),
    dict(line=8, frac=0.8, img="mice", cam=dict(z=(1.6, 1.8), c0=(0.62, 0.52), c1=(0.6, 0.5))),
    dict(line=8, frac=0.6, img="lab", cam=dict(z=(1.8, 2.0), c0=(0.5, 0.3), c1=(0.5, 0.28)), shake=1),
    # 9 Columbia
    dict(line=9, frac=1.0, img="calm", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.55), c1=(0.5, 0.5)), life="dust"),
    dict(line=9, frac=0.6, img="calm", cam=dict(z=(1.8, 2.0), c0=(0.5, 0.4), c1=(0.52, 0.38))),
    # 10 overnight
    dict(line=10, frac=0.6, img="queen_close", cam=dict(z=(1.6, 1.8), c0=(0.5, 0.25), c1=(0.5, 0.22))),
    dict(line=10, frac=1.0, img="brush", cam=dict(z=(1.6, 1.8), c0=(0.33, 0.5), c1=(0.38, 0.48)), life="dust"),
    dict(line=10, frac=0.6, img="brush", cam=dict(z=(1.7, 1.9), c0=(0.56, 0.42), c1=(0.53, 0.4))),
    # 11 takeaway
    dict(line=11, frac=1.0, img="doctor", cam=dict(z=(1.0, 1.12), c0=(0.5, 0.5), c1=(0.5, 0.45)), life="dust"),
    dict(line=11, frac=0.7, img="doctor", cam=dict(z=(1.7, 1.9), c0=(0.6, 0.4), c1=(0.58, 0.38))),
    dict(line=11, frac=0.8, img="cap", cam=dict(z=(1.35, 1.05), c0=(0.42, 0.4), c1=(0.5, 0.5)), life="dust"),
]

EPISODE = dict(
    id="h016-greyhair",
    engine="gen",
    title="Can Stress Turn Your Hair White Overnight?",
    lines=LINES,
    cast={},
    sets={},
    cast_sheets=CAST_SHEETS,
    images=IMAGES,
    shots=SHOTS,
    thumbnail=dict(word="OVERNIGHT?", color="#fff04a", word_y=60, cast=["queen"],
                   img_prompt="Thumbnail close-up: the reference queen with completely white piled-up hair, face of pure shock, "
                              "mouth open, both hands raised to her white hair, candlelight, deep cobalt background. Leave the "
                              "top fifth of the frame as plain dark wall (for a title word added later)."),
)
