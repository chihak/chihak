"""Gemini image generation for cel-story episodes (engine "gen").

The Google AI Studio key is injected by the cloud environment's network proxy as the
`x-goog-api-key` header for generativelanguage.googleapis.com, so no key lives in code or env.

Budget plan (2026-12-01, the user chose the savings plan): ~12 images per episode.
  - Pro model (character sheets + thumbnail): MODEL_PRO
  - Flash model (shot images, with the sheets as references): MODEL_FLASH
Images are cached on disk (out/<id>/gen/<key>.png), so re-renders cost nothing.
"""
import base64
import json
import os
import time
import urllib.request

import keys

MODEL_PRO = "gemini-3-pro-image"
MODEL_FLASH = "gemini-3.1-flash-image"
API = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

HOUSE_STYLE = (
    "Vertical 9:16 frame from an animated short. Style: old hand-inked 2D cartoon cel, thin sepia-black dip-pen ink lines "
    "that swell and taper, flat colour fills with no gradients, two-tone hard-edged lighting with diagonal shadow edges, "
    "short tick-mark and dot texture on skin and cloth, slight film grain. Characters are caricatures with big lumpy heads, "
    "small features crowded in the middle, expressive faces and hands. Cinematic composition with depth, a foreground, "
    "midground and background. No text, no letters, no captions, no logos, no watermarks."
)


def _post(model, parts, aspect, size=None, retries=3):
    cfg = {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": aspect}}
    if size:
        cfg["imageConfig"]["imageSize"] = size
    body = json.dumps({"contents": [{"parts": parts}], "generationConfig": cfg}).encode()
    last = None
    for k in range(retries):
        req = urllib.request.Request(API.format(model=model), data=body,
                                     headers={"Content-Type": "application/json", "x-goog-api-key": keys.gemini()})
        try:
            with urllib.request.urlopen(req, timeout=240) as r:
                d = json.loads(r.read())
            for p in d["candidates"][0]["content"]["parts"]:
                if "inlineData" in p:
                    return base64.b64decode(p["inlineData"]["data"])
            last = RuntimeError("no image in response: " + json.dumps(d)[:300])
        except Exception as e:  # noqa: BLE001
            last = e
        time.sleep(5 * (k + 1))
    raise last


def generate(prompt, out_path, refs=(), model=MODEL_FLASH, aspect="9:16", size=None, style=HOUSE_STYLE, usage=None):
    """Generate one image (cached). refs: paths of reference images (character sheets)."""
    if os.path.exists(out_path):
        return out_path
    parts = []
    for r in refs:
        mime = "image/png" if r.endswith(".png") else "image/jpeg"
        parts.append({"inlineData": {"mimeType": mime, "data": base64.b64encode(open(r, "rb").read()).decode()}})
    text = style + "\n\n" + prompt
    if refs:
        text += ("\n\nThe attached image(s) are character reference sheets: draw these characters with exactly the same "
                 "face, hair, facial hair, build, clothing and colours. Do not copy the sheet layout.")
    parts.append({"text": text})
    data = _post(model, parts, aspect, size)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp = out_path + ".tmp"
    open(tmp, "wb").write(data)
    from PIL import Image
    Image.open(tmp).convert("RGB").save(out_path)
    os.remove(tmp)
    if usage is not None:
        usage[model] = usage.get(model, 0) + 1
    return out_path


def build_assets(ep, gendir, workers=4):
    """Character sheets (Pro) -> shot images (Flash, with sheet refs) -> thumbnail (Pro). Returns usage counts."""
    from concurrent.futures import ThreadPoolExecutor
    usage = {}
    sheets = {}
    def sheet(item):
        cid, desc = item
        p = os.path.join(gendir, f"sheet-{cid}.png")
        generate("Character design reference sheet on a plain cream background: the same character shown full body front view, "
                 "and three head close-ups (neutral, shock, anger). " + desc, p, model=MODEL_PRO, aspect="16:9", size="2K", usage=usage)
        return cid, p
    with ThreadPoolExecutor(workers) as ex:
        for cid, p in ex.map(sheet, ep.get("cast_sheets", {}).items()):
            sheets[cid] = p

    def shot_img(item):
        key, spec = item
        refs = [sheets[c] for c in spec.get("cast", []) if c in sheets]
        model = MODEL_PRO if spec.get("pro") else MODEL_FLASH
        return generate(spec["prompt"], os.path.join(gendir, f"{key}.png"), refs, model=model,
                        size="2K" if model == MODEL_PRO else None, usage=usage)
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(shot_img, ep["images"].items()))
    th = ep.get("thumbnail", {})
    if "img_prompt" in th:
        refs = [sheets[c] for c in th.get("cast", []) if c in sheets]
        generate(th["img_prompt"], os.path.join(gendir, "thumb.png"), refs, model=MODEL_PRO, size="2K", usage=usage)
    return usage
