#!/bin/bash
# Sketch Clinic: one-time setup on the user's Mac (moved from the cloud on 2026-12-02).
# Usage (in Terminal):  bash ~/sketch-clinic/youtube/mac/setup_mac.sh
# Installs tools, Python/Node deps and the Kokoro fallback voice, then stores the API keys in the macOS Keychain.
set -e
ROOT="$HOME/sketch-clinic"
cd "$ROOT"

if ! command -v brew >/dev/null; then
  echo "Homebrew가 없습니다. https://brew.sh 의 설치 명령을 먼저 실행하세요."; exit 1
fi
brew install ffmpeg librsvg python@3.12 node git >/dev/null || true

# Python venv for the engines
PY="$(brew --prefix)/bin/python3.12"
[ -d "$ROOT/.venv" ] || "$PY" -m venv "$ROOT/.venv"
source "$ROOT/.venv/bin/activate"
pip install -q --upgrade pip
pip install -q pillow numpy soundfile kokoro-onnx misaki fugashi jaconv mojimoji pyopenjtalk-plus
# unidic-lite dictionary (its setup.py fails on new setuptools; copy the package by hand)
python - <<'PY'
import importlib.util, subprocess, sys, tempfile, glob, shutil, os, site
if importlib.util.find_spec("unidic_lite") is None:
    d = tempfile.mkdtemp()
    subprocess.run([sys.executable, "-m", "pip", "download", "-q", "unidic-lite", "--no-deps", "--no-binary", ":all:", "-d", d], check=True)
    subprocess.run(["tar", "xzf", glob.glob(d + "/unidic-lite-*.tar.gz")[0], "-C", d], check=True)
    src = glob.glob(d + "/unidic-lite-*/unidic_lite")[0]
    shutil.copytree(src, os.path.join(site.getsitepackages()[0], "unidic_lite"), dirs_exist_ok=True)
print("python deps ok")
PY

# Node + Playwright for the whiteboard engine
cd "$ROOT/youtube/engine"
[ -f package.json ] || npm init -y >/dev/null
npm install --silent playwright
npx playwright install chromium
cd "$ROOT"

# Kokoro fallback voice model
mkdir -p "$HOME/.cache/kokoro"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -f "$HOME/.cache/kokoro/$f" ] || curl -sL -o "$HOME/.cache/kokoro/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done

# API keys -> macOS Keychain (typed here, never stored in files or git)
for pair in "sketchclinic-elevenlabs:ElevenLabs API 키" "sketchclinic-gemini:Google AI Studio(Gemini) API 키"; do
  svc="${pair%%:*}"; label="${pair#*:}"
  if security find-generic-password -s "$svc" -w >/dev/null 2>&1; then
    echo "$label: 이미 키체인에 있음"
  else
    read -r -s -p "$label 를 붙여넣고 Enter: " KEY; echo
    security add-generic-password -U -s "$svc" -a "$USER" -w "$KEY"
    unset KEY
  fi
done

# Smoke tests (no image generation, a few ElevenLabs characters only)
python - <<'PY'
import sys, json, urllib.request
sys.path.insert(0, "youtube/cel")
import keys
r = urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": keys.elevenlabs()}), timeout=30)
print("ElevenLabs:", json.loads(r.read()).get("tier"))
r = urllib.request.urlopen(urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models?pageSize=5", headers={"x-goog-api-key": keys.gemini()}), timeout=30)
print("Gemini: ok", len(json.loads(r.read()).get("models", [])), "models")
PY
echo "설치 완료. Claude Code에서 이 폴더를 열고 'youtube/mac/README.md 읽고 이사 마무리해' 라고 하세요."
