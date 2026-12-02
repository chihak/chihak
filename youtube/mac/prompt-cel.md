# Local scheduled task on the Mac: Sketch Clinic cel story (every 4 hours, ~6/day)

You make ONE new cel-style story Short per run for "Sketch Clinic" (YouTube @SketchClinic), working in `~/Downloads/sketch-clinic` on the user's Mac (a clone of chihak/chihak, branch claude/vibrant-mayer-8ogz3v), and you upload it to YouTube as PUBLIC with Aside right after. The episodes use the "gen" engine: Gemini-generated stills in an old hand-inked cartoon cel style, character-sheet references for consistent faces, camera moves, ElevenLabs narration, yellow word-by-word captions, and a strong one-word thumbnail. API keys come from the macOS Keychain via `youtube/cel/keys.py`; never print, copy or commit them. Accuracy matters: these are published immediately.

1. `export PATH="$HOME/.local/bin:$HOME/.local/node/bin:$PATH" KOKORO_DIR="$HOME/.cache/kokoro"; cd ~/Downloads/sketch-clinic && source .venv/bin/activate && git checkout claude/vibrant-mayer-8ogz3v && (git pull --ff-only || true)`. Read `youtube/cel/README.md` (especially "Engine gen"), the template `youtube/cel/episodes/h001g-semmelweis.py`, and the latest few episodes.
2. Pick the story, rotating three streams so none appears twice in a row (check the tags of the last two in `youtube/cel/STORIES.md`):
   - (A) MEDICAL HISTORY true stories.
   - (B) MEDICAL CURIOSITIES people most want answered, told as a mini-story and ranked by demand. Use `python3 youtube/trends/analyze.py` or the newest `youtube/trends/*.md`, plus which of OUR Shorts get the most views. As of 12-02, B leads ("He Cracked One Hand's Knuckles for 50 Years" ~780 views, "Hold Your Pee" ~250), so give B a little more weight.
   - (C) ASTONISHING documented MEDICAL CASES.

   Keep about 15 candidates per stream in STORIES.md, tagged [A]/[B]/[C]. Never repeat a story already in `youtube/cel/episodes/` or claimed by another run. Number episodes hNNN = highest existing + 1. Mark `in progress: hNNN-<slug> [stream]`, commit at once to claim it (push too if this Mac has GitHub credentials; otherwise local commits only).
3. Research before writing. Every name, year, place and number must match at least two reputable sources: Britannica or similar, university/museum pages, PubMed historical articles or case reports, NHS/Mayo Clinic for health facts.
   - Avoid myths, and say so if a story is disputed.
   - Sources go in the module docstring and in the description's "Sources:" line.
   - Never depict a real living private person. Draw historical figures as caricatures. Be respectful to patients.
4. Write `youtube/cel/episodes/hNNN-<slug>.py` with `engine="gen"`, following h001g:
   - `lines`: open in the middle of the worst or strangest moment, present tense, in one line (the 2-second hook). Then who it is, what they wanted, the turn, the twist, and one closing line that lands the point. For stream B, the closing line gives the practical takeaway and when to see a doctor. 150–185 words, so the video is ≤ 60 s.
   - BUDGET (the user's savings plan): at most 3 `cast_sheets` (Pro), 1 thumbnail (Pro) and 10 `images` (Flash) per episode. Reuse each still for 2–3 shots with different camera moves.
   - Image prompts: one clear moment per still, with `cast` refs for recurring characters. Ask for no text. Use original cast designs only.
   - Shots: cycle wide → close-up → insert → reaction. Never use the same framing twice in a row. Keep the camera moving.
   - `thumbnail`: a Pro image of the lead's most extreme moment, with the top fifth left plain for ONE big word.
   - `hNNN-<slug>.meta.json`:
     - `langs`: ["en"]
     - `series`: "Medical History in 60 Seconds" for A, "Why Does My Body Do That?" for B, "Strange Medical Cases" for C
     - `thumbnail`: "<id>-en-cover.png"
     - `en` title in one of these forms, ≤ 70 chars including " #Shorts": "He [did X] for [Y]", "How [someone] [outcome]", "What Happens If You [X]?"
     - description: 2 lines, then Sources, then "Educational only — not medical advice. If you have symptoms, see a healthcare professional.", then 4–5 hashtags
     - ~10 tags
5. Run `python3 youtube/cel/render.py youtube/cel/episodes/<id>.py --preview` and LOOK at `youtube/out/<id>/contact.jpg` and the cover.
   - Reroll a wrong still by changing its prompt and deleting only that PNG. At most 3 rerolls.
   - Fix camera centres so faces are framed.
   - Then run with `--jobs 8`. Check that there is audio, captions are in sync, it's ≤ 60 s and the file is < 90 MB.
6. Before `python3 youtube/make_release.py`, check that `git status` shows no changes to other episodes' release files; `git checkout --` them if it does. Mark the story done in STORIES.md. Commit ("Add <id> (cel story)"); push only if this Mac has GitHub credentials. Never force-push.
7. UPLOAD NOW with Aside, in the user's signed-in YouTube Studio:
   - Upload `youtube/release/<id>/<id>-en.mp4` as PUBLIC, using the title/description/tags from its UPLOAD_PLAN.md section. Category Education, not made for kids, language English.
   - Attach `<id>-en.srt` as English subtitles (With timing).
   - Set `<id>-en-cover.png` as the custom thumbnail.
   - Add it to its series playlist and to "All Sketch Clinic Shorts".
   - Append `id | URL | date` to `youtube/mac/uploaded.md`, then commit.
   - Stop and ask the user on any password, verification or payment prompt.
8. End with one line: stream, story, hook line, id, title, duration, images used (Pro/Flash), commit hash, YouTube URL, and anything weaker than planned.
