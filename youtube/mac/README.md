# Sketch Clinic production on the Mac (moved from the cloud, 2026-12-02)

Uploads already run on this Mac (Aside, logged-in YouTube). The user asked to move production here too, so that one machine makes and uploads each Short right away. YouTube API uploads from the cloud would be locked to Private until a Google API audit passes.

## Already installed (2026-12-02, by the cloud session via Remote Control, no admin password)
- Repo: `~/Downloads/sketch-clinic` (branch claude/vibrant-mayer-8ogz3v). It **cannot push** yet because there is no GitHub login on this Mac. Commit locally. Pushing is optional; see the end.
- `~/.local/bin/uv`, Python 3.12 venv at `~/Downloads/sketch-clinic/.venv` (pillow, numpy, soundfile, kokoro-onnx, misaki + unidic-lite, static-ffmpeg).
- `~/.local/bin/ffmpeg`, `~/.local/bin/ffprobe` (ffmpeg 7, arm64), `~/.local/node` (Node LTS), Playwright Chromium for the whiteboard engine (`youtube/engine/node_modules`).
- Kokoro fallback voice: `~/.cache/kokoro`.
- Not installed: `rsvg-convert`. It's only needed by the old code-drawn cel episodes; the Gemini "gen" engine doesn't use it.

Every shell must start with:
```
export PATH="$HOME/.local/bin:$HOME/.local/node/bin:$PATH" KOKORO_DIR="$HOME/.cache/kokoro"
cd ~/Downloads/sketch-clinic && source .venv/bin/activate
```

## Step 1 (the user, once): put the two API keys in the macOS Keychain
In Terminal, run each line. It asks for the key; paste it and press Enter. Nothing is shown or saved to a file.
```
security add-generic-password -U -s sketchclinic-elevenlabs -a "$USER" -w
security add-generic-password -U -s sketchclinic-gemini -a "$USER" -w
```
The engines read them through `youtube/cel/keys.py`. Never put keys in files, chat or git.

## Step 2 (a local Claude Code session opened in ~/Downloads/sketch-clinic)
Tell it: `youtube/mac/README.md 읽고 이사 마무리해`. It should then do the following:
1. Run `git pull --ff-only`. Run the export/activate lines above.
2. Test the keys: `python3 -c "import sys;sys.path.insert(0,'youtube/cel');import keys;print(keys.gemini()!='proxy-injected', keys.elevenlabs()!='proxy-injected')"` should print `True True`.
3. Test render without new image cost: copy the cached cloud stills? (none on Mac). Instead render the next real cel episode (Task 1) once by hand and check `youtube/out/<id>/contact.jpg`.
4. Create three local scheduled tasks in the Claude app on this Mac (the app must stay open; "컴퓨터 절전 모드 방지" is already on):
   - **Sketch Clinic cel story**: every 4 h, prompt `youtube/mac/prompt-cel.md`
   - **Sketch Clinic whiteboard**: every 6 h, prompt `youtube/mac/prompt-whiteboard.md`
   - **Sketch Clinic upload catch-up**: every 2 h. Compare the English sections of `youtube/release/UPLOAD_PLAN.md` with `youtube/mac/uploaded.md` and the live channel, then upload anything missing as Public with Aside. Send the user a short Korean daily report.
5. Tell the user in Korean that the Mac is producing. The cloud routines ("Sketch Clinic cel story (6/day)", "Sketch Clinic whiteboard episode (4/day)") must then be turned off: the user asks the cloud session "유튜브 sketch clinic" or turns them off under 예약됨. Otherwise both make episodes.

## Optional: pushing from the Mac
Install GitHub CLI or set a git credential (a personal access token with repo scope for chihak/chihak, saved in the Keychain by git's osxkeychain helper on the first `git push`). Until then, the Mac is the source of truth and cloud sessions won't see new episodes.
