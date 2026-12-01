# Sketch Clinic, cel-style engine (story Shorts)

These are story-driven Shorts that look like an old hand-inked cartoon cel, drawn fully in code. There are no AI image generators, stock art or photos. The style is inspired by the "2.5D old cartoon" genre. The cast, palettes and sets are always our own originals: never copy another channel's characters or look-alike designs.

```bash
python3 youtube/cel/render.py youtube/cel/episodes/<id>.py --preview   # contact sheet + cover only
python3 youtube/cel/render.py youtube/cel/episodes/<id>.py --jobs 4    # full render
python3 youtube/make_release.py                                        # copies to youtube/release/<id>/
```

Outputs go to `youtube/out/<id>/`: `<id>-en.mp4`, `<id>-en.srt`, `<id>-en-cover.png` (the custom thumbnail) and `contact.jpg` (one still per shot).

## Dependencies
- `rsvg-convert` (`apt-get install -y librsvg2-bin`) and `ffmpeg`
- Python packages: `pillow`, `numpy`, `soundfile`
- The Kokoro TTS setup from `../engine/README.md`. The voice comes from `../engine/tts.py`; an episode can set `voice` and `speed`.
- Fonts are bundled in `fonts/` under the SIL Open Font License: Nunito for captions, Anton for the thumbnail word.

## Files
- `kit.py`: the ink kit. Every line is a filled variable-width polygon (Catmull-Rom smoothing, pressure, tapered ends, wobble) and never an SVG stroke. It also provides ticks, dots, dash rows, cracks, plaid and glints. Random seeds are fixed, so a part redraws the same way on every frame.
- `people.py`: parametric caricature characters, built with `C(**params)`.
  - Head shape: `head_w`, `head_h`, `jaw`, `lump`.
  - Face and hair: `nose`, `hair`, `facial`, `hat`, `age`.
  - Body and clothes: `build` (huge/thin/short/normal), `coat`, `collar` (cravat/apron/gown/none), `pattern`, `ring`.
  - Expressions: neutral, blink, angry, joy, smug, shock, fear, grief.
  - Poses: stand, point, arms_up, hold, slump.
- `sets.py`: set builders, `interior(palette, …)` and `street(…)`, using the palettes night/day/interior/ward. Props: bed, table, lamp, basin, bottle, scalpel, letters, candle, door, window. Light is always two flat tones split by hard diagonal edges.
- `render.py`: the renderer.
  1. TTS, one clip per script line.
  2. Word timing.
  3. Shots: camera push, drift and parallax, actor pop-in springs, breathing, blinks, expression and pose schedules, shake, moves.
  4. Whip blur and a whoosh at every cut.
  5. Old-cartoon finish: soften plus unsharp on sprites, 2 px colour off-register, mottling, warm tone, lifted blacks, vignette, grain.
  6. Yellow word captions (1–3 words) burned on after the finish, each dim for 3 frames before going full.
  7. Loudness normalised to −14 LUFS.

## Writing an episode (`episodes/<id>.py`)
Use `h001-semmelweis.py` as the template. It defines `EPISODE` with:
- `id`, `lines`: the script, one TTS clip per line. Use short sentences and about 3.5 words per second. Open in the middle of the worst or strangest moment, in present tense.
- `cast`: a dict of `C(...)`. Give each lead one recognisable feature, and vary the builds across the cast.
- `sets`: a dict of functions returning `{"back","mid","front"}`.
- `shots`: a list with `line`, optional `frac`, `set`, `cam` (`z`, `c0`, `c1`), `actors` (via `A(...)`), `props` (SVG), `life` (dust/rain/embers/smoke) and `focus_blur`.
  - Cycle close-up → wide → prop insert → reaction.
  - Never repeat the same framing twice in a row.
  - Show a second character reacting in at least a quarter of the shots.
- `thumbnail`: `set`, `actors`, `word` (one big word), `color`, `z` and `c`.

A `<id>.meta.json` next to it holds `langs` (["en"]), `series` (playlist), `thumbnail` and the `en` title, description and tags.

For true stories, every fact must be checked. Put the sources in the module docstring and in a "Sources:" line of the description, and avoid myths.

## Engine "gen": Gemini images + ElevenLabs (default since 2026-12-01)
Set `engine="gen"` in the episode. Template: `episodes/h001g-semmelweis.py`.
- `cast_sheets`: {id: description}, a character sheet per lead, generated with the Pro image model. Max 3 per episode.
- `images`: {key: dict(prompt=..., cast=[ids])}, about 9–10 shot stills generated with the Flash image model. Each shot gets its character sheets as references, so faces stay the same from shot to shot. Reuse each still for 2–3 shots with different camera moves.
- `shots`: dict(line, frac, img=key, cam=dict(z=(z0,z1), c0=(x,y), c1=(x,y)) with normalised centres, life, shake).
- `thumbnail`: dict(word, color, word_y, cast, img_prompt) generated with Pro. The prompt keeps the top fifth plain so the word fits.
- The budget the user chose ("savings plan"): at most 4 Pro + 10 Flash images per episode (≈ US$0.75–1). Images are cached in `out/<id>/gen/`.
- Keys are injected by the cloud environment's network proxy: `x-goog-api-key` for generativelanguage.googleapis.com and `xi-api-key` for api.elevenlabs.io. Never put keys in code.
- Narration uses ElevenLabs "George" (`EL_VOICE`) with word-level caption timing. It falls back to Kokoro if the API fails.
- Never ask for real living people's likeness; historical figures are drawn as caricatures. Avoid text in images (models may add signs; reroll a still if it shows misleading text).
