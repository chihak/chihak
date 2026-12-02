# Sketch Clinic production on the Mac (moved from the cloud, 2026-12-02)

Why: uploads already run on the Mac (Aside, logged-in YouTube). The user asked to move production there too, so that one machine makes and uploads each Short right away. YouTube API uploads from the cloud would be locked to Private until a Google API audit passes.

## One-time setup (user)
```bash
git clone --branch claude/vibrant-mayer-8ogz3v https://github.com/chihak/chihak.git ~/sketch-clinic
bash ~/sketch-clinic/youtube/mac/setup_mac.sh
```
- The setup script installs Homebrew packages (ffmpeg, librsvg, python 3.12, node), a Python venv at `~/sketch-clinic/.venv`, Playwright Chromium and the Kokoro fallback voice.
- It also stores the two API keys in the macOS Keychain (`sketchclinic-elevenlabs`, `sketchclinic-gemini`). The engines read them through `youtube/cel/keys.py`. Never put keys in files or git.
- Keep the Mac awake: System Settings → Battery/Energy → "Prevent automatic sleeping when the display is off" (on power adapter). Add the Claude app to Login Items.

## Then, in a Claude Code session opened in ~/sketch-clinic ("Sketch Clinic 제작+업로드")
Tell it: `youtube/mac/README.md 읽고 이사 마무리해`. It should then do the following:
1. `source .venv/bin/activate`. Run `python3 youtube/cel/render.py youtube/cel/episodes/h001-semmelweis.py --preview`: a code-drawn episode, only ElevenLabs characters, no image cost. Check `youtube/out/h001-semmelweis/contact.jpg`.
2. Create three **local scheduled tasks** in the Claude app on this Mac, using the prompts below.
3. Make the first run of each task now and check it.
4. Tell the cloud session ("유튜브 sketch clinic") or the user that the Mac is producing, so the cloud routines can be paused. Don't run both in parallel for more than a day, or episodes will be duplicated. The topic claims in STORIES.md/TOPICS.md prevent exact duplicates.

### Task 1: cel story, every 4 h (6/day)
Use the prompt of the cloud routine "Sketch Clinic cel story (6/day)", copied into `youtube/mac/prompt-cel.md`. Change only these points:
- Work in `~/sketch-clinic` with the `.venv` activated.
- Skip the apt/pip setup steps.
- After pushing, upload the new episode right away with Aside: Public, title/description/tags from its UPLOAD_PLAN.md section, `<id>-en.srt` as English subtitles, `<id>-en-cover.png` as the custom thumbnail, and the right playlist. Log it in `youtube/mac/uploaded.md`.

### Task 2: whiteboard episode, every 6 h (4/day)
Use `youtube/mac/prompt-whiteboard.md` with the same changes.

### Task 3: upload catch-up, every 2 h
Run `git pull`. Compare the English sections of `youtube/release/UPLOAD_PLAN.md` with `youtube/mac/uploaded.md` and the live channel, then upload anything missing as Public with Aside. Once a day, send the user a short Korean report.
