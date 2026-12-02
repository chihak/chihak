"""API keys for the cel engine.

Cloud: the environment's network proxy injects the real keys, so the placeholder is sent.
Mac: keys come from the environment (GEMINI_API_KEY / ELEVENLABS_API_KEY) or the macOS Keychain
(service names "sketchclinic-gemini" / "sketchclinic-elevenlabs", saved by youtube/mac/setup_mac.sh).
Never write keys into code, files or git.
"""
import os
import shutil
import subprocess


def _keychain(service):
    if shutil.which("security"):
        r = subprocess.run(["security", "find-generic-password", "-s", service, "-w"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    return None


def gemini():
    return os.environ.get("GEMINI_API_KEY") or _keychain("sketchclinic-gemini") or "proxy-injected"


def elevenlabs():
    return os.environ.get("ELEVENLABS_API_KEY") or _keychain("sketchclinic-elevenlabs") or "proxy-injected"
