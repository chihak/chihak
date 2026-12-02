# Local scheduled task on the Mac: Sketch Clinic whiteboard episode (every 6 hours, ~4/day)

You produce ONE new whiteboard episode per run for "Sketch Clinic": a ~60-second hand-drawn medical explainer Short in en/es/fr/ja with spoken narration and subtitles. Work in `~/Downloads/sketch-clinic` on the user's Mac (branch claude/vibrant-mayer-8ogz3v), then upload the English version as PUBLIC with Aside.

1. `export PATH="$HOME/.local/bin:$HOME/.local/node/bin:$PATH" KOKORO_DIR="$HOME/.cache/kokoro"; cd ~/Downloads/sketch-clinic && source .venv/bin/activate && git checkout claude/vibrant-mayer-8ogz3v && (git pull --ff-only || true)`. Set `export KOKORO_DIR=~/.cache/kokoro`.
2. Trends first: run `python3 youtube/trends/analyze.py` (reuse today's report if one exists). Prefer the topics and title styles that work on our channel.
   - TOPIC SCOPE (from 12-02): everyday "why does my body do that?" curiosities and practical first aid only. Medical HISTORY now belongs to the cel-story task, so don't make history topics here, and don't duplicate any story in `youtube/cel/episodes/`.
3. Pick N = highest epNN in `youtube/episodes/` + 1. Choose a `todo` in `youtube/TOPICS.md` or add a new one. Never repeat a topic already covered. Mark `in progress: epNN-<slug>`, commit at once to claim it (push only if credentials exist).
4. Make the episode exactly like the recent ones:
   - Fixed style: cream background, black hand-drawn strokes, red #e63946 accents, the same caption box.
   - HOOK: scene 1 (≤ 3 s) states the most surprising true claim in the first words, as big red label text. Keep one open loop mid-video.
   - THUMBNAIL: set `coverTime` to the most striking frame, and put `"thumbnailTime"` in the meta.json.
   - Files: `youtube/episodes/epNN-<slug>.json` and `.meta.json`.
     - Per-language titles ending in #Shorts.
     - The translated disclaimer: "Educational only - not medical advice. If you have symptoms, see a healthcare professional."
     - ~10 tags.
   - Medical content follows NHS / Mayo Clinic / AHA–Red Cross guidance. Say when to seek care.
5. Render all four languages with `node youtube/engine/render.js youtube/episodes/epNN-<slug>.json` (Kokoro voices offline). Preview first and fix clipped labels. Check the English MP4 has narration from the first second, synced captions, an `.srt`, and is ≤ 60 s.
6. Run `python3 youtube/make_release.py`. Check the release folder and the English UPLOAD_PLAN section (Public), and that `git status` shows no changes to other episodes' release files. Mark the topic done. Commit ("Add epNN-<slug>"); push only if credentials exist; never force-push.
7. UPLOAD NOW with Aside:
   - Upload `youtube/release/epNN-<slug>/epNN-<slug>-en.mp4` as PUBLIC, with title/description/tags from the plan.
   - Attach the English `.srt`.
   - Set the thumbnail frame to `thumbnailTime`.
   - Add it to the playlist "Why Does My Body Do That?" or "First Aid in 60 Seconds", plus "All Sketch Clinic Shorts".
   - Log it in `youtube/mac/uploaded.md` and commit.
   - Stop and ask the user on any password, verification or payment prompt.
8. End with one line: topic, hook, id, title, commit hash, YouTube URL.
