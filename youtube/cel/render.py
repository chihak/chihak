"""Sketch Clinic cel-style renderer.

Usage: python3 youtube/cel/render.py youtube/cel/episodes/<id>.py [--preview] [--jobs 4]
Outputs to youtube/out/<id>/: <id>-en.mp4, <id>-en.srt, <id>-en-cover.png, contact.jpg

Pipeline (see README.md): SVG (kit/people/sets) -> rsvg-convert -> Pillow/numpy compositing with a
camera matrix per frame -> old-cartoon finish -> captions burned on top -> ffmpeg (libx264).
Voice: offline Kokoro TTS via ../engine/tts.py, one clip per script line.
"""
import hashlib
import importlib.util
import io
import json
import math
import os
import random
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from kit import svg as _svg  # noqa: E402
import people  # noqa: E402
import keys  # noqa: E402
import sets as setsmod  # noqa: E402

W, H, FPS = 1080, 1920, 30
SET_SCALE = 1.5          # sets rasterised at 1.5x
SPRITE_SCALE = 1.5
YELLOW = (255, 226, 26)
DARK = (23, 11, 8)
FONT_CAP = os.path.join(HERE, "fonts", "Nunito.ttf")
FONT_THUMB = os.path.join(HERE, "fonts", "Anton-Regular.ttf")
CACHE = os.path.join(tempfile.gettempdir(), "celcache")
os.makedirs(CACHE, exist_ok=True)
LINE_GAP = 0.12
WHIP = 4                 # frames of whip blur on each side of a cut


# ---------------------------------------------------------------- raster helpers

def raster(svg_text, scale, soften=True):
    key = hashlib.md5((svg_text + str(scale) + str(soften)).encode()).hexdigest()
    path = os.path.join(CACHE, key + ".png")
    if not os.path.exists(path):
        p = subprocess.run(["rsvg-convert", "-z", str(scale), "-f", "png"], input=svg_text.encode(), capture_output=True, check=True)
        im = Image.open(io.BytesIO(p.stdout)).convert("RGBA")
        if soften:
            rgb, a = im.convert("RGB"), im.getchannel("A")
            rgb = rgb.filter(ImageFilter.GaussianBlur(0.7)).filter(ImageFilter.UnsharpMask(5, 60, 0))
            im = Image.merge("RGBA", (*rgb.split(), a.filter(ImageFilter.GaussianBlur(0.5))))
        im.save(path)
    return Image.open(path)


def load_episode(path):
    spec = importlib.util.spec_from_file_location("ep", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.EPISODE


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def spring(t, k=0.25):
    """Snap with overshoot: 0 -> 1 over ~k seconds."""
    if t <= 0:
        return 0.0
    if t >= k * 2.5:
        return 1.0
    x = t / k
    return 1 - math.exp(-3.2 * x) * math.cos(4.2 * x)


# ---------------------------------------------------------------- audio

EL_VOICE = "JBFqnCBsd6RMkjVDRZzb"   # ElevenLabs "George" — warm British storyteller (default narrator)
EL_MODEL = "eleven_multilingual_v2"


def tts_elevenlabs(ep, outdir):
    """ElevenLabs TTS with per-character timestamps (key is injected by the environment's network proxy).
    Returns jobs (with word timings) and durations, or None if the API is unavailable."""
    import base64
    import urllib.request
    voice = ep.get("el_voice", EL_VOICE)
    vs = dict(stability=0.45, similarity_boost=0.8, style=0.35, use_speaker_boost=True, speed=ep.get("el_speed", 1.15))
    tdir = os.path.join(outdir, "tts")
    os.makedirs(tdir, exist_ok=True)
    jobs, durs = [], []
    prev = None
    for i, line in enumerate(ep["lines"]):
        key = hashlib.md5(json.dumps([voice, EL_MODEL, vs, line, prev]).encode()).hexdigest()[:12]
        base = os.path.join(tdir, f"el-{i:02d}-{key}")
        if not os.path.exists(base + ".json"):
            body = dict(text=line, model_id=EL_MODEL, voice_settings=vs)
            if prev:
                body["previous_text"] = prev
            nxt = ep["lines"][i + 1] if i + 1 < len(ep["lines"]) else None
            if nxt:
                body["next_text"] = nxt
            req = urllib.request.Request(
                f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128",
                data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "xi-api-key": keys.elevenlabs()})
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    d = json.loads(r.read())
            except Exception as e:  # noqa: BLE001
                print("ElevenLabs unavailable, falling back to Kokoro:", e, flush=True)
                return None
            open(base + ".mp3", "wb").write(base64.b64decode(d["audio_base64"]))
            json.dump(d.get("alignment") or d.get("normalized_alignment"), open(base + ".json", "w"))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", base + ".mp3", "-ar", "24000", "-ac", "1", base + ".wav"], check=True)
        al = json.load(open(base + ".json"))
        # words from character alignment
        words, cur, ws, we = [], "", None, None
        for ch, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
            if ch.isspace():
                if cur:
                    words.append((cur, ws, we))
                cur, ws = "", None
                continue
            if ws is None:
                ws = a
            cur += ch
            we = b
        if cur:
            words.append((cur, ws, we))
        import soundfile as sf
        dur = sf.info(base + ".wav").duration
        if words:
            dur = min(dur, words[-1][2] + 0.06)   # trim trailing silence
        jobs.append(dict(text=line, out=base + ".wav", words=words))
        durs.append(dur)
        prev = line
    return jobs, durs


def tts(ep, outdir):
    if ep.get("tts", "elevenlabs") == "elevenlabs" and os.environ.get("CEL_TTS", "") != "kokoro":
        r = tts_elevenlabs(ep, outdir)
        if r:
            return r
    jobs = []
    for i, line in enumerate(ep["lines"]):
        jobs.append(dict(lang="en", text=line, voice=ep.get("voice", "af_heart"), speed=ep.get("speed", 1.12),
                         out=os.path.join(outdir, "tts", f"cel-{i:02d}.wav")))
    os.makedirs(os.path.join(outdir, "tts"), exist_ok=True)
    jf = os.path.join(outdir, "tts", "cel-jobs.json")
    json.dump(jobs, open(jf, "w"))
    r = subprocess.run([sys.executable, os.path.join(HERE, "..", "engine", "tts.py"), jf], capture_output=True, text=True, check=True)
    durs = json.loads(r.stdout.strip().split("\n")[-1])
    return jobs, durs


def whoosh(sr=24000, dur=0.3, seed=0):
    rnd = np.random.default_rng(seed)
    n = int(sr * dur)
    x = rnd.standard_normal(n)
    # crude band-pass: difference of moving averages
    a = np.convolve(x, np.ones(8) / 8, "same") - np.convolve(x, np.ones(60) / 60, "same")
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return (a * env * 0.25).astype(np.float32)


def mix_audio(jobs, starts, cut_times, total, out_wav):
    import soundfile as sf
    sr = 24000
    buf = np.zeros(int(total * sr) + sr, np.float32)
    for j, st in zip(jobs, starts):
        x, sr_ = sf.read(j["out"], dtype="float32")
        if x.ndim > 1:
            x = x.mean(1)
        i = int(st * sr)
        buf[i:i + len(x)] += x[: len(buf) - i]
    for k, t in enumerate(cut_times):
        w = whoosh(sr, 0.28, k)
        i = max(0, int((t - 0.14) * sr))
        buf[i:i + len(w)] += w[: len(buf) - i] * 0.35
    buf = buf[: int(total * sr)]
    raw = out_wav + ".raw.wav"
    sf.write(raw, buf, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000",
                    "-ac", "2", out_wav], check=True)


# ---------------------------------------------------------------- timeline

def words_timing(text, start, dur):
    words = text.split()
    wts = [len(w) + 1.5 + (2.5 if w[-1] in ",.;:?!—" else 0) for w in words]
    tot = sum(wts)
    t = start
    out = []
    for w, k in zip(words, wts):
        d = dur * k / tot
        out.append((w, t, t + d))
        t += d
    return out


def chunk_words(wt):
    chunks, cur = [], []
    for w, a, b in wt:
        cur.append((w, a, b))
        if len(cur) >= 3 or w[-1] in ",.;:?!—" or sum(len(x[0]) for x in cur) > 13:
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    return [(" ".join(x[0] for x in c), c[0][1], c[-1][2]) for c in chunks]


def build_timeline(ep, durs, jobs=None):
    starts, t = [], 0.25
    for d in durs:
        starts.append(t)
        t += d + LINE_GAP
    total = t + ep.get("tail", 0.9)
    # shots: each shot has line index and optional frac (share of that line); consecutive shots of a line split it
    shots = ep["shots"]
    by_line = {}
    for s in shots:
        by_line.setdefault(s["line"], []).append(s)
    timed = []
    for li in range(len(durs)):
        group = by_line.get(li, [])
        ls = starts[li] if li > 0 else 0.0
        le = starts[li + 1] if li + 1 < len(durs) else total
        fr = [g.get("frac", 1.0) for g in group]
        tot = sum(fr) or 1
        a = ls
        for g, f in zip(group, fr):
            b = a + (le - ls) * f / tot
            timed.append(dict(g, t0=a, t1=b))
            a = b
    caps = []
    for li, (line, st, d) in enumerate(zip(ep["lines"], starts, durs)):
        wt = (jobs[li].get("words") if jobs else None)
        caps += chunk_words([(w, st + a, st + b) for w, a, b in wt] if wt else words_timing(line, st, d))
    return starts, total, timed, caps


# ---------------------------------------------------------------- frame renderer

class Stage:
    def __init__(self, ep):
        self.ep = ep
        self.sets = {}
        self.sprites = {}
        self.vign = self._vignette()
        rnd = np.random.default_rng(7)
        self.grain = [rnd.normal(0, 4.0, (H, W)).astype(np.float32) for _ in range(6)]
        small = [rnd.normal(0, 1, (24, 14)).astype(np.float32) for _ in range(2)]
        self.mottle = [np.array(Image.fromarray(((m - m.min()) / (m.max() - m.min()) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC),
                                np.float32) / 255 - 0.5 for m in small]
        self.font_cap = ImageFont.truetype(FONT_CAP, 96)
        try:
            self.font_cap.set_variation_by_name("Black")
        except Exception:
            pass

    def _vignette(self):
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
        return np.clip(1 - 0.32 * np.clip(d - 0.55, 0, None) ** 1.5, 0.6, 1)[..., None]

    def set_layers(self, name):
        if name not in self.sets:
            spec = self.ep["sets"][name]
            layers = spec() if callable(spec) else spec
            self.sets[name] = {k: raster(_svg(setsmod.SET_W, setsmod.SET_H, v), SET_SCALE) for k, v in layers.items() if v}
        return self.sets[name]

    def sprite(self, kind, cid, var):
        key = (kind, cid, var)
        if key not in self.sprites:
            c = self.ep["cast"][cid]
            if kind == "head":
                s = _svg(people.HEAD_W, people.HEAD_H, people.head_svg(c, var))
            else:
                s = _svg(people.BODY_W, people.BODY_H, people.body_svg(c, var))
            self.sprites[key] = raster(s, SPRITE_SCALE)
        return self.sprites[key]

    def props_layer(self, shot):
        p = shot.get("props")
        if not p:
            return None
        return raster(_svg(setsmod.SET_W, setsmod.SET_H, p), SET_SCALE)

    @staticmethod
    def _place(canvas, img, M):
        """Paste img onto canvas using affine M mapping canvas px -> img px."""
        tr = img.transform((W, H), Image.AFFINE, M, Image.BILINEAR)
        canvas.alpha_composite(tr)

    def camera(self, shot, u):
        cam = shot.get("cam", {})
        z0, z1 = cam.get("z", (1.0, 1.1))
        c0 = cam.get("c0", (setsmod.SET_W / 2, setsmod.SET_H / 2))
        c1 = cam.get("c1", c0)
        e = ease(u)
        z = z0 + (z1 - z0) * e
        cx = c0[0] + (c1[0] - c0[0]) * e
        cy = c0[1] + (c1[1] - c0[1]) * e
        # minimum zoom so the frame never shows past the set edge
        zmin = max(W / setsmod.SET_W, H / setsmod.SET_H)
        z = max(z, zmin * 1.02)
        hw, hh = W / 2 / z, H / 2 / z
        cx = min(max(cx, hw), setsmod.SET_W - hw)
        cy = min(max(cy, hh), setsmod.SET_H - hh)
        return z, cx, cy

    def layer_matrix(self, z, cx, cy, depth, scale):
        # parallax: deeper layers move less around the set centre
        pcx = setsmod.SET_W / 2 + (cx - setsmod.SET_W / 2) * depth
        pcy = setsmod.SET_H / 2 + (cy - setsmod.SET_H / 2) * depth
        zz = 1 + (z - 1) * depth
        a = 1 / zz * scale
        return (a, 0, (pcx - W / 2 / zz) * scale, 0, a, (pcy - H / 2 / zz) * scale)

    def actor(self, canvas, shot, act, t_abs, u, z, cx, cy, frame_idx):
        cid = act["id"]
        lt = t_abs - shot["t0"]
        # expression schedule
        expr = act.get("expr", "neutral")
        if isinstance(expr, list):
            cur = expr[0][1]
            for (fu, e) in expr:
                if u >= fu:
                    cur = e
            expr = cur
        # auto blink
        if expr in ("neutral", "smug", "angry", "grief"):
            r = random.Random(hash((cid, int(t_abs / 2.7))))
            bt = int(t_abs / 2.7) * 2.7 + r.uniform(0.4, 2.0)
            if 0 <= t_abs - bt < 0.12:
                expr = "blink"
        pose = act.get("pose", "stand")
        if isinstance(pose, list):
            cur = pose[0][1]
            for (fu, p) in pose:
                if u >= fu:
                    cur = p
            pose = cur
        body = self.sprite("body", cid, pose)
        head = self.sprite("head", cid, expr)
        x0, y0 = act.get("x", 750), act.get("y", 2100)
        if "move" in act:
            dx, dy = act["move"]
            x0 += dx * ease(u)
            y0 += dy * ease(u)
        s = act.get("s", 1.0)
        pop = spring(lt, 0.22)
        s_pop = s * (0.94 + 0.06 * pop)
        breath = 1 + 0.008 * math.sin(2 * math.pi * 0.35 * t_abs + hash(cid) % 7)
        shake = act.get("shake", 0)
        sx = shake * math.sin(t_abs * 53) if shake else 0
        sy = shake * math.cos(t_abs * 47) if shake else 0
        hic = act.get("hic", 0)      # hiccup jolt every `hic` seconds (h006): a sharp hop that decays fast
        if hic:
            ph = ((lt + (hash(cid) % 10) * 0.05) % hic) / 0.18
            j = math.exp(-ph * 3.0) * math.sin(min(ph, 1.0) * math.pi) if ph < 3 else 0.0
            sy -= 34 * s * j
            breath *= 1 + 0.03 * j
        flip = -1 if act.get("flip") else 1
        tilt = act.get("tilt", 0.0) * math.sin(lt * 2.2) + act.get("lean", 0.0)
        depth = act.get("depth", 1.0)
        pcx = setsmod.SET_W / 2 + (cx - setsmod.SET_W / 2) * depth
        pcy = setsmod.SET_H / 2 + (cy - setsmod.SET_H / 2) * depth
        zz = 1 + (z - 1) * depth

        def to_screen(X, Y):
            return ((X - pcx) * zz + W / 2, (Y - pcy) * zz + H / 2)

        # body: feet at (x0, y0) in set coords; body canvas feet at (BODY_W/2, BODY_H)
        def blit(img, ax, ay, X, Y, sc, sy_=1.0, rot=0.0):
            # maps sprite px -> set coords: X + flip*(px/SS - ax)*sc ..., then set->screen
            k = zz * sc / SPRITE_SCALE
            c, sn = math.cos(rot), math.sin(rot)
            ox, oy = to_screen(X + sx, Y + sy)
            # forward: screen = o + R * diag(flip*k, k*sy_) * (p - a*SS)
            A = np.array([[c * flip * k, -sn * k * sy_], [sn * flip * k, c * k * sy_]])
            Ai = np.linalg.inv(A)
            off = np.array([ax * SPRITE_SCALE, ay * SPRITE_SCALE]) - Ai @ np.array([ox, oy])
            M = (Ai[0, 0], Ai[0, 1], off[0], Ai[1, 0], Ai[1, 1], off[1])
            self._place(canvas, img, M)

        bx, by = people.BODY_W / 2, people.BODY_H
        blit(body, bx, by, x0, y0, s_pop, breath, tilt * 0.3)
        # neck position in set coords
        nx = x0 + flip * (people.BODY_NECK[0] - bx) * s_pop
        ny = y0 + (people.BODY_NECK[1] - by) * s_pop * breath + 40 * s_pop
        hs = s_pop * act.get("head", 1.0)
        nod = act.get("nod", 0) * math.sin(lt * 9) * 6
        blit(head, people.HEAD_NECK[0], people.HEAD_NECK[1], nx, ny + nod, hs, 1.0, tilt)

    def life(self, canvas, kind, t, seed=1):
        if not kind:
            return
        d = ImageDraw.Draw(canvas, "RGBA")
        r = random.Random(seed)
        if kind == "dust":
            for i in range(40):
                x0, y0, sp = r.uniform(0, W), r.uniform(0, H), r.uniform(8, 30)
                x = (x0 + math.sin(t * 0.7 + i) * 30) % W
                y = (y0 - t * sp) % H
                a = int(90 + 80 * math.sin(t * 2 + i))
                d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 240, 200, max(a, 0)))
        elif kind == "embers":
            for i in range(30):
                x0, sp = r.uniform(0, W), r.uniform(60, 140)
                x = x0 + math.sin(t * 1.3 + i) * 40
                y = H - ((t * sp + r.uniform(0, H)) % H)
                d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 170, 80, 180))
        elif kind == "rain":
            for i in range(90):
                x0 = r.uniform(0, W + 300)
                y = (r.uniform(0, H) + t * 1400) % H
                x = x0 - (y * 0.25)
                d.line([x, y, x - 10, y + 40], fill=(200, 210, 255, 110), width=3)
        elif kind == "snow":
            # blizzard (h009): big soft flakes driven hard sideways, with a few long streaks
            for i in range(110):
                x0, y0, sp = r.uniform(0, W + 600), r.uniform(0, H), r.uniform(500, 1100)
                x = (x0 - t * sp) % (W + 600) - 300
                y = (y0 + t * sp * 0.35 + math.sin(t * 3 + i) * 20) % H
                rr = 3 + (i % 4) * 2
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(250, 252, 255, 150 + (i % 3) * 30))
                if i % 6 == 0:
                    d.line([x, y, x + 60, y - 20], fill=(240, 246, 255, 90), width=3)
        elif kind == "flurry":
            # gentle snow seen through/near a window (h009)
            for i in range(50):
                x0, y0, sp = r.uniform(0, W), r.uniform(0, H), r.uniform(60, 160)
                x = (x0 + math.sin(t * 1.1 + i) * 40 - t * 50) % W
                y = (y0 + t * sp) % H
                d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(245, 250, 255, 140))
        elif kind == "smoke":
            for i in range(10):
                y = (H * 0.7 - t * 40 - i * 120) % H
                x = W * 0.5 + math.sin(t + i) * 80
                rr = 18 + i * 3
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(230, 220, 240, 14))

    def finish(self, im, t, frame_idx):
        a = np.asarray(im.convert("RGB"), np.float32)
        # colour channels off-register by 2px
        out = a.copy()
        out[:, 2:, 0] = a[:, :-2, 0]
        out[:, :-2, 2] = a[:, 2:, 2]
        # slow mottling on flat fills
        m = self.mottle[0] * (0.5 + 0.5 * math.sin(t * 0.6)) + self.mottle[1] * (0.5 - 0.5 * math.sin(t * 0.6))
        out *= (1 + 0.05 * m)[..., None]
        # warm tone, lifted blacks, bloom-ish lift
        out = out * np.array([1.03, 1.0, 0.95], np.float32) * 0.93 + np.array([20, 11, 6], np.float32)
        out *= self.vign
        out += self.grain[frame_idx % len(self.grain)][..., None]
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

    def caption(self, im, text, alpha):
        d = ImageDraw.Draw(im, "RGBA")
        f = self.font_cap
        tw = d.textlength(text, font=f)
        size = 96
        while tw > W - 120 and size > 50:
            size -= 6
            f = ImageFont.truetype(FONT_CAP, size)
            try:
                f.set_variation_by_name("Black")
            except Exception:
                pass
            tw = d.textlength(text, font=f)
        x, y = (W - tw) / 2, 1290
        a = int(255 * alpha)
        d.text((x, y), text, font=f, fill=(*YELLOW, a), stroke_width=10, stroke_fill=(*DARK, a))

    def gen_image(self, key):
        if key not in self.sprites:
            path = os.path.join(HERE, "..", "out", self.ep["id"], "gen", f"{key}.png")
            self.sprites[key] = Image.open(path).convert("RGBA")
        return self.sprites[key]

    def image_layer(self, canvas, shot, u, t):
        """Generated still as a full-frame layer with a camera move. cam c0/c1 are normalised (0..1) image centres."""
        img = self.gen_image(shot["img"])
        iw, ih = img.size
        cam = shot.get("cam", {})
        z0, z1 = cam.get("z", (1.0, 1.12))
        c0 = cam.get("c0", (0.5, 0.5))
        c1 = cam.get("c1", c0)
        e = ease(u)
        z = z0 + (z1 - z0) * e
        cx = c0[0] + (c1[0] - c0[0]) * e + 0.002 * math.sin(t * 1.7)   # slight handheld drift
        cy = c0[1] + (c1[1] - c0[1]) * e + 0.002 * math.cos(t * 1.3)
        sh = shot.get("shake", 0)
        if sh:
            cx += sh * 0.001 * math.sin(t * 53)
            cy += sh * 0.001 * math.cos(t * 47)
        s0 = max(W / iw, H / ih) * max(z, 1.0)
        hw, hh = W / 2 / s0 / iw, H / 2 / s0 / ih
        cx = min(max(cx, hw), 1 - hw)
        cy = min(max(cy, hh), 1 - hh)
        a = 1 / s0
        M = (a, 0, cx * iw - W / 2 * a, 0, a, cy * ih - H / 2 * a)
        canvas.alpha_composite(img.transform((W, H), Image.AFFINE, M, Image.BICUBIC))

    def render_frame(self, shot, t, frame_idx, caps, prev_next=None):
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        u = (t - shot["t0"]) / max(1e-3, shot["t1"] - shot["t0"])
        if "img" in shot:
            self.image_layer(canvas, shot, u, t)
            return self._post(canvas, shot, t, frame_idx, caps, shot["img"])
        z, cx, cy = self.camera(shot, u)
        L = self.set_layers(shot["set"])
        if "back" in L:
            self._place(canvas, L["back"], self.layer_matrix(z, cx, cy, shot.get("back_depth", 0.85), SET_SCALE))
        if "mid" in L:
            self._place(canvas, L["mid"], self.layer_matrix(z, cx, cy, 0.95, SET_SCALE))
        pl = self.props_layer(shot)
        for act in shot.get("actors", []):
            if act.get("behind_props") and pl is not None:
                pass
        acts = sorted(shot.get("actors", []), key=lambda a: a.get("y", 2100))
        for act in acts:
            self.actor(canvas, shot, act, t, u, z, cx, cy, frame_idx)
        if pl is not None:
            self._place(canvas, pl, self.layer_matrix(z, cx, cy, 1.0, SET_SCALE))
        if "front" in L:
            self._place(canvas, L["front"], self.layer_matrix(z, cx, cy, 1.15, SET_SCALE))
        return self._post(canvas, shot, t, frame_idx, caps, shot["set"])

    def _post(self, canvas, shot, t, frame_idx, caps, seed_key):
        if shot.get("focus_blur"):
            canvas = canvas.filter(ImageFilter.GaussianBlur(shot["focus_blur"]))
        self.life(canvas, shot.get("life", self.ep.get("life_default")), t, hash(seed_key) % 1000)
        im = self.finish(canvas, t, frame_idx)
        # whip blur near cuts
        k = shot.get("_whip", 0)
        if k:
            arr = np.asarray(im, np.float32)
            n = int(k)
            cs = np.cumsum(np.pad(arr, ((0, 0), (n, n), (0, 0)), mode="edge"), axis=1)
            arr = (cs[:, 2 * n:, :] - cs[:, :-2 * n, :])[:, :W, :] / (2 * n)
            im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        for text, a, b in caps:
            if a <= t < b:
                dim = (t - a) * FPS < 3
                self.caption(im, text, 0.55 if dim else 1.0)
                break
        return im


# ---------------------------------------------------------------- segment workers

_STAGE = None


def _init(ep_path):
    global _STAGE
    _STAGE = Stage(load_episode(ep_path))


def render_shot(args):
    idx, shot, caps, out_path, f0, f1, cut_prev, cut_next = args
    st = _STAGE
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out_path],
                          stdin=subprocess.PIPE)
    for f in range(f0, f1):
        t = f / FPS
        sh = dict(shot)
        fi = f - f0
        fl = f1 - 1 - f
        if cut_prev and fi < WHIP:
            sh["_whip"] = (WHIP - fi) * 14
        elif cut_next and fl < WHIP:
            sh["_whip"] = (WHIP - fl) * 14
        im = st.render_frame(sh, t, f, caps)
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    ff.wait()
    return idx


def render_cover(ep, stage, out_png):
    th = ep["thumbnail"]
    shot = dict(th, t0=0, t1=1, line=0)
    if "img_prompt" in th:
        shot["img"] = "thumb"
        shot["cam"] = th.get("cam", {"z": (1.0, 1.0), "c0": (0.5, 0.5)})
    shot.setdefault("cam", {"z": (th.get("z", 1.4), th.get("z", 1.4)), "c0": th.get("c", (750, 1300))})
    im = stage.render_frame(shot, th.get("t", 0.6), 0, [])
    d = ImageDraw.Draw(im)
    word = th["word"]
    size = 300
    f = ImageFont.truetype(FONT_THUMB, size)
    while d.textlength(word, font=f) > W - 80:
        size -= 10
        f = ImageFont.truetype(FONT_THUMB, size)
    tw = d.textlength(word, font=f)
    col = tuple(int(th.get("color", "#f2c14e")[i:i + 2], 16) for i in (1, 3, 5))
    d.text(((W - tw) / 2, th.get("word_y", 70)), word, font=f, fill=col, stroke_width=8, stroke_fill=DARK)
    im.save(out_png)


def main():
    ep_path = os.path.abspath(sys.argv[1])
    preview = "--preview" in sys.argv
    jobs_n = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else os.cpu_count() or 2
    ep = load_episode(ep_path)
    root = os.path.abspath(os.path.join(HERE, ".."))
    outdir = os.path.join(root, "out", ep["id"])
    os.makedirs(outdir, exist_ok=True)
    jobs, durs = tts(ep, outdir)
    starts, total, shots, caps = build_timeline(ep, durs, jobs)
    print(f"{ep['id']}: {len(ep['lines'])} lines, {len(shots)} shots, {total:.1f}s", flush=True)
    if ep.get("engine") == "gen":
        import genimg
        usage = genimg.build_assets(ep, os.path.join(outdir, "gen"))
        print("generated images:", usage or "all cached", flush=True)
    stage = Stage(ep)
    render_cover(ep, stage, os.path.join(outdir, f"{ep['id']}-en-cover.png"))
    # contact sheet: one still per shot
    thumbs = []
    for s in shots:
        tm = s["t0"] + (s["t1"] - s["t0"]) * 0.6
        im = stage.render_frame(s, tm, int(tm * FPS), caps)
        thumbs.append(im.resize((216, 384)))
    cols = 7
    rows = math.ceil(len(thumbs) / cols)
    sheet = Image.new("RGB", (cols * 216, rows * 384), (0, 0, 0))
    for i, th in enumerate(thumbs):
        sheet.paste(th, ((i % cols) * 216, (i // cols) * 384))
    sheet.save(os.path.join(outdir, "contact.jpg"), quality=88)
    if preview:
        print("preview written:", os.path.join(outdir, "contact.jpg"))
        return
    segdir = os.path.join(outdir, "seg")
    os.makedirs(segdir, exist_ok=True)
    tasks = []
    for i, s in enumerate(shots):
        f0, f1 = int(round(s["t0"] * FPS)), int(round(s["t1"] * FPS))
        if f1 <= f0:
            continue
        tasks.append((i, s, caps, os.path.join(segdir, f"{i:03d}.mp4"), f0, f1, i > 0, i < len(shots) - 1))
    with ProcessPoolExecutor(jobs_n, initializer=_init, initargs=(ep_path,)) as ex:
        for done in ex.map(render_shot, tasks):
            print(f"  shot {done + 1}/{len(shots)}", flush=True)
    lst = os.path.join(segdir, "list.txt")
    with open(lst, "w") as fh:
        for t in tasks:
            fh.write(f"file '{t[3]}'\n")
    video = os.path.join(outdir, "video.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video], check=True)
    wav = os.path.join(outdir, "tts", "cel-mix.wav")
    mix_audio(jobs, starts, [s["t0"] for s in shots[1:]], total, wav)
    out = os.path.join(outdir, f"{ep['id']}-en.mp4")
    # final delivery encode keeps files small enough for git (< ~50 MB per minute)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-c:v", "libx264", "-preset", "slow", "-crf", "26",
                    "-tune", "grain", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    for f in os.listdir(segdir):
        os.remove(os.path.join(segdir, f))
    os.remove(video)
    # srt per line
    def ts(x):
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    with open(os.path.join(outdir, f"{ep['id']}-en.srt"), "w") as fh:
        for i, (line, st, d) in enumerate(zip(ep["lines"], starts, durs)):
            fh.write(f"{i + 1}\n{ts(st)} --> {ts(st + d)}\n{line}\n\n")
    print(f"{out}  ({total:.1f}s){'  WARNING: over 60 s' if total > 60 else ''}")


if __name__ == "__main__":
    main()
