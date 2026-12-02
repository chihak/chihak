"""h015: The Dancing Plague of Strasbourg (1518), cel story, stream C ("Strange Medical Cases"), engine "gen".

Facts (each checked against at least two sources):
- July 1518, Strasbourg: a woman recorded as Frau Troffea starts dancing in the street and keeps going for days;
  others join; within about a month chroniclers put the number at around 400 (Britannica; National Geographic;
  Waller, Lancet 2009).
- Physicians blamed natural causes ("hot blood"); the authorities answered with more dancing: halls / the grain
  market cleared, a stage built, musicians hired (National Geographic; Smithsonian; Public Domain Review).
- Some dancers reportedly died; the number is not established and is disputed (Britannica; Public Domain Review).
- The council then banned public dancing and music, and sent the dancers to a shrine of St Vitus near Saverne,
  after which the outbreak ended (Waller 2009; National Geographic; Public Domain Review).
- Explanation: ergot poisoning is considered unlikely (it causes convulsions, not days of coordinated dancing);
  historian John Waller argues for mass psychogenic illness in a city hit by famine and disease, with belief in
  St Vitus's curse (Waller J. "A forgotten plague: making sense of dancing mania", Lancet 2009;373:624-625;
  Britannica).
Sources: https://www.britannica.com/event/dancing-plague-of-1518 ·
https://www.nationalgeographic.com/history/article/dancing-plague-of-1518-strasbourg-choreomania ·
https://publicdomainreview.org/essay/the-dancing-plague-of-1518/ ·
https://www.smithsonianmag.com/smart-news/strange-case-dancing-mania-struck-germany-six-centuries-ago-today-180959549/ ·
Waller J. Lancet 2009;373(9664):624-625.
Budget: 3 cast sheets + 1 thumbnail (Pro) + 10 stills (Flash).
"""

LINES = [
    "Strasbourg, July 1518. A woman is dancing in the street, and she cannot stop.",
    "The records call her Frau Troffea.",
    "She dances for days. She collapses, gets up, and dances again.",
    "Then a neighbour joins her. Then another.",
    "Within a month, chroniclers count about four hundred dancers.",
    "The city's doctors blame hot blood.",
    "Their cure? More dancing.",
    "So the council builds a stage and hires musicians to keep them going.",
    "It backfires. Some dancers reportedly collapse and die. How many is disputed.",
    "Panicked, the council bans music and public dancing.",
    "The dancers are taken to a shrine of Saint Vitus near Saverne, and prayed over.",
    "Slowly, the dancing stops.",
    "So what was it? Probably not poisoned bread. Ergot causes convulsions, not dancing.",
    "Historian John Waller points to a city crushed by famine and disease,",
    "and a deep fear of Saint Vitus's curse.",
    "Desperate minds, one terrifying belief, spreading person to person.",
    "Today we call it a mass psychogenic illness.",
    "Fear is contagious. And sometimes, it dances.",
]

CAST_SHEETS = {
    "troffea": "An original caricature Alsatian townswoman of 1518 (Frau Troffea): about 35, long thin face, big tired eyes with dark "
               "circles, sharp nose, wisps of brown hair escaping a white linen coif, ochre-yellow woollen dress with laced bodice, "
               "faded red apron, worn brown leather shoes, slim wiry build.",
    "doctor": "An original caricature physician of 1518 Strasbourg: short and round, puffy red cheeks, small round spectacles, grey "
              "pointed beard, long black scholar's gown with fur collar, floppy black cap, holding a urine flask, pompous expression.",
    "council": "An original caricature Strasbourg city councillor of 1518: tall, gaunt, long grey face, heavy eyebrows, worried frown, "
               "deep crimson robe with gold chain of office, black flat velvet cap.",
}

IMAGES = {
    "troffea_street": dict(cast=["troffea"], prompt="Hot July day 1518, a narrow cobbled Strasbourg street of half-timbered houses, dusty golden "
                           "light. The reference woman dances alone in the middle of the street, arms flung up, skirt swirling, face exhausted "
                           "and frightened; townsfolk lean out of windows and doorways staring in shock. Wide shot."),
    "troffea_close": dict(cast=["troffea"], prompt="Close-up of the reference woman mid-dance, sweat on her brow, hair coming loose from her coif, "
                          "wide desperate tearful eyes, mouth open gasping, arms still raised, blurred half-timbered houses behind, harsh "
                          "golden sun."),
    "feet": dict(prompt="Close-up insert at ground level: many pairs of worn 16th-century leather shoes and bare dusty feet stamping and dancing "
                 "on sunlit cobblestones, swirling hems of woollen skirts and hose, dust kicked up. No faces."),
    "crowd": dict(cast=["troffea"], prompt="Wide high-angle shot of a crowded market square in 1518 Strasbourg with the cathedral spire behind: "
                  "dozens of ordinary townspeople, men and women, dancing wildly and exhaustedly in the sun, some stumbling, the reference "
                  "woman at the centre; onlookers crowd the edges."),
    "doctors": dict(cast=["doctor", "council"], prompt="Interior of a 1518 council chamber with dark wood panelling and leaded windows: the reference "
                    "physician raises a urine flask and lectures importantly while the reference councillor listens, worried, stroking his "
                    "chin. Medium shot, warm candle and window light."),
    "stage": dict(prompt="1518 Strasbourg square: a rough wooden stage built for dancers, with hired musicians in colourful hose playing drums, "
                  "fifes and bagpipes with puffed cheeks, while exhausted townspeople dance on and around the stage; banners and dust in the "
                  "afternoon sun. Wide shot."),
    "collapse": dict(prompt="Tasteful, no gore: in the 1518 square at dusk, an exhausted dancer lies collapsed on the cobblestones while two "
                     "townswomen kneel beside him in alarm, one fanning him; blurred dancers still moving behind; long orange shadows."),
    "ban": dict(cast=["council"], prompt="1518 Strasbourg square at dusk: the reference councillor stands on steps with one hand raised sternly "
                "to stop; startled musicians lower their drums and fifes; town guards with halberds hold back the crowd. Low angle."),
    "shrine": dict(cast=["troffea"], prompt="A small hillside rock grotto shrine in a forest near Saverne, 1518, glowing with many candles: a "
                   "priest in white and gold vestments prays over the reference woman and other exhausted dancers who kneel quietly, calm at "
                   "last, soft shafts of light through the trees."),
    "famine": dict(prompt="Grim winter 1517 in Strasbourg: thin, hungry townspeople queue by an empty grain store with empty baskets, a sick "
                   "child wrapped in a blanket in a mother's arms, grey cold light, a wooden statue of a saint in a wall niche watching. "
                   "Respectful, no gore."),
}

SHOTS = [
    dict(line=0, frac=1.1, img="troffea_street", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.55), c1=(0.5, 0.5)), life="dust"),
    dict(line=0, frac=0.9, img="troffea_close", cam=dict(z=(1.05, 1.2), c0=(0.5, 0.45), c1=(0.5, 0.42)), shake=3),
    dict(line=1, img="troffea_street", cam=dict(z=(1.7, 1.9), c0=(0.5, 0.45), c1=(0.5, 0.42)), life="dust"),
    dict(line=2, img="feet", cam=dict(z=(1.0, 1.2), c0=(0.5, 0.6), c1=(0.5, 0.55)), life="dust", shake=2),
    dict(line=2, frac=0.6, img="troffea_close", cam=dict(z=(1.35, 1.5), c0=(0.5, 0.4), c1=(0.52, 0.38))),
    dict(line=3, img="troffea_street", cam=dict(z=(1.3, 1.35), c0=(0.3, 0.45), c1=(0.7, 0.45)), life="dust"),
    dict(line=4, img="crowd", cam=dict(z=(1.25, 1.0), c0=(0.5, 0.5), c1=(0.5, 0.5)), life="dust"),
    dict(line=4, frac=0.6, img="feet", cam=dict(z=(1.4, 1.6), c0=(0.4, 0.6), c1=(0.6, 0.6))),
    dict(line=5, img="doctors", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.45, 0.45)), life="dust"),
    dict(line=6, img="doctors", cam=dict(z=(1.6, 1.8), c0=(0.35, 0.4), c1=(0.35, 0.38))),
    dict(line=7, img="stage", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.55), c1=(0.5, 0.5)), life="dust"),
    dict(line=7, frac=0.6, img="stage", cam=dict(z=(1.7, 1.9), c0=(0.35, 0.45), c1=(0.6, 0.45))),
    dict(line=8, img="collapse", cam=dict(z=(1.0, 1.2), c0=(0.5, 0.55), c1=(0.5, 0.6)), life="dust"),
    dict(line=8, frac=0.6, img="crowd", cam=dict(z=(1.6, 1.8), c0=(0.5, 0.55), c1=(0.5, 0.5)), shake=2),
    dict(line=9, img="ban", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.5, 0.42)), life="dust"),
    dict(line=9, frac=0.6, img="ban", cam=dict(z=(1.7, 1.9), c0=(0.3, 0.32), c1=(0.3, 0.3)), shake=2),
    dict(line=10, img="shrine", cam=dict(z=(1.0, 1.15), c0=(0.5, 0.5), c1=(0.5, 0.45)), life="embers"),
    dict(line=11, img="shrine", cam=dict(z=(1.5, 1.7), c0=(0.5, 0.55), c1=(0.5, 0.55)), life="embers"),
    dict(line=12, img="famine", cam=dict(z=(1.15, 1.0), c0=(0.5, 0.5), c1=(0.5, 0.5)), life="dust"),
    dict(line=12, frac=0.6, img="feet", cam=dict(z=(1.2, 1.4), c0=(0.5, 0.5), c1=(0.5, 0.55))),
    dict(line=13, img="famine", cam=dict(z=(1.5, 1.7), c0=(0.35, 0.5), c1=(0.6, 0.5)), life="dust"),
    dict(line=14, img="troffea_close", cam=dict(z=(1.2, 1.4), c0=(0.5, 0.42), c1=(0.5, 0.4))),
    dict(line=15, img="crowd", cam=dict(z=(1.0, 1.2), c0=(0.5, 0.5), c1=(0.5, 0.45)), life="dust"),
    dict(line=16, img="troffea_street", cam=dict(z=(1.15, 1.0), c0=(0.5, 0.5), c1=(0.5, 0.5)), life="dust"),
    dict(line=17, img="feet", cam=dict(z=(1.0, 1.25), c0=(0.5, 0.55), c1=(0.5, 0.6)), life="dust"),
]

EPISODE = dict(
    id="h015-dancing",
    engine="gen",
    title="She Danced for Days and Couldn't Stop",
    lines=LINES,
    cast={},
    sets={},
    cast_sheets=CAST_SHEETS,
    images=IMAGES,
    shots=SHOTS,
    thumbnail=dict(word="DANCING", color="#f2c14e", word_y=60, cast=["troffea"],
                   img_prompt="Thumbnail close-up: the reference woman mid-dance, arms flung up, face of exhausted terror with huge "
                              "tearful eyes, hair flying loose, swirling skirt, blurred dancing crowd behind in harsh sun. Leave the top "
                              "fifth of the frame as plain pale sky (for a title word added later)."),
)
