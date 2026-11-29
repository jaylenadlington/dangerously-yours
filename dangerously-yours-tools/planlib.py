"""Shared planner for Dangerously Yours episodes.

An episode's plan file (dangerously-yours-tools/epN_plan.py) only holds data:

    from planlib import Episode
    ep = Episode(2, "What If Your Crush Was a Succubus?")
    img, g = ep.img, ep.g
    ep.images = {"N01": ("new", "prompt…", "HER"), "L03": ("library", "inn lobby at night", "")}
    ep.beat(0, img("N01"), at=[(4, g("clock", "4:12"), "inset")], sfx=[(4, "clock", 0.35)], accent=["4:12"])
    ...
    ep.fx({5: [vignette()], 9: [breath()]})
    ep.settings(outdoor=[...], snow=[...], plates={...}, sound={...})
    ep.write()

write() turns it into:
  dangerously-yours-epN-plan.json   (copied to src/dangerously-yours/epN/plan.json for Remotion)
  dangerously-yours-epN-plan.md     (the human review document: every line, visual, sound, effect)
and reports missing image or sound files plus an ElevenLabs credit estimate.

Beat fields: one entry per sentence index in dangerously-yours-epN-timings.json. A sentence
with no entry is merged into the previous beat. `at` = extra visuals cut in on a word:
(word index, visual, "full" | "inset" | "wide"). `sfx` = (word index, sound name, volume).
Visuals: img(ID, framing) with framing "full" | "close" | "close:x,y" (x, y = focus 0..1), or
g(kind, value) for code-drawn ink graphics (see GRAPHICS below).
Layouts: None (full page) | "wide" | "inset" | "reveal".
Times in settings may be seconds or (sentence, word) pairs, resolved to that word's start.
"""
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIBRARY = "dangerously-yours-library"  # shared images and sounds, under public/

# ElevenLabs credit costs measured on episode 1
COST_IMAGE = 265        # GPT Image, 1280x720, no reference
COST_IMAGE_REF = 37     # extra per reference image
COST_SFX = 17           # Sound Effects v3, one take
COST_VOICE_PER_CHAR = 1  # Eleven v4

GRAPHICS = {
    "clock": "clock face showing a time, e.g. g('clock', '4:12')",
    "thermo": "thermometer, e.g. g('thermo', -12)",
    "title": "chapter title card, e.g. g('title', 'NIGHT ONE')",
    "num": "huge number, e.g. g('num', '412')",
    "tally": "chalk tally marks, e.g. g('tally', 3)",
    "year": "year stamp, e.g. g('year', '1897')",
    "book": "ledger page being written: [heading, line, line...]; '~~x~~' strikes a line, '!!x' is a big crimson scrawl",
    "bookflip": "ledger pages flipping: {'years': [...], 'lines': [...]}",
    "bookrepeat": "one entry repeated down the years: {'text': ..., 'years': [...]}",
    "bookclerks": "entries in different handwriting: {'rows': [[year, text, hand 0-3], ...]}",
    "bookline": "one handwritten line, big, e.g. g('bookline', 'Shift ended.')",
    "bookblank": "empty ledger page after a last line: {'text': ...}",
    "split": "two images side by side: g('split', ['N57', 'N26'])",
    "calendar": "tear-off calendar page: {'month': 'AUGUST', 'day': 9, 'left': '5 days left'}",
    "onair": "recording-booth ON AIR sign: 'on' (buzzes on), 'off', 'flicker' (turns on by itself)",
    "waveform": "voice waveform on a dark recording screen: loudness 0..1 (0 = flat line)",
    "monitor": "sleep-lab heart monitor: {'label': 'ROOM 4 · ECG', 'lines': [{'name': 'HR', 'bpm': 52}, {'name': 'ARTIFACT', 'bpm': 78, 'offbeat': True, 'crimson': True}]}; flat: True draws a flat line",
    "phone": "phone notification: {'app': 'Mail', 'from': 'Dana, producer', 'text': '...', 'kind': 'call'|'review'}",
}

# effects, keyed by sentence via Episode.fx()
def dark(word, amount=0.82): return {"kind": "dark", "word": word, "amount": amount}
def breath(): return {"kind": "breath"}
def frost(word): return {"kind": "frost", "word": word}
def vignette(): return {"kind": "vignette"}
def glow(x, y): return {"kind": "glow", "x": x, "y": y}
def heartbeat(word): return {"kind": "heartbeat", "word": word}
def warm(): return {"kind": "warm"}
def flashback(): return {"kind": "flashback"}
def shiver(amp=3): return {"kind": "shiver", "amp": amp}
FX_LABEL = {"dark": "lights die", "breath": "breath clouds", "frost": "frost grows", "vignette": "crimson vignette",
            "glow": "crimson glow", "heartbeat": "heartbeat ring", "warm": "warm tint", "flashback": "flashback grain",
            "shiver": "panel shivers"}


class Episode:
    def __init__(self, n, title):
        self.n, self.title = n, title
        self.slug = f"dangerously-yours-ep{n}"
        self.T = json.load(open(os.path.join(ROOT, f"{self.slug}-timings.json")))
        self.S = self.T["sentences"]
        self.B, self.images, self.FX = {}, {}, {}
        self.sfx_labels = {}
        self.cfg = dict(outdoor=[], snow=[], plates={}, sound={}, endscreen={"seconds": 15, "prompt": ""})

    img = staticmethod(lambda i, f="full": ("img", i, f))
    g = staticmethod(lambda k, val=None: ("g", k, val))

    def beat(self, i, v, at=None, sfx=None, accent=None, note=None, layout=None):
        assert 0 <= i < len(self.S), f"sentence {i} out of range"
        self.B[i] = dict(v=v, at=at or [], sfx=sfx or [], accent=accent, note=note, layout=layout)

    def fx(self, mapping):
        for si, lst in mapping.items():
            self.FX.setdefault(si, []).extend(lst)

    def settings(self, **kw):
        self.cfg.update(kw)

    # ------------------------------------------------------------ helpers
    def word_time(self, si, wi):
        return self.S[si]["words"][wi]["start"]

    def _t(self, x):
        return self.word_time(*x) if isinstance(x, (list, tuple)) else x

    def _image_file(self, i):
        # "ep1/N15" reuses another episode's image without copying it
        if "/" in i:
            ep, i2 = i.split("/", 1)
            for ext in (".png", ".jpg", ".jpeg", ".webp"):
                rel = f"dangerously-yours-{ep}/img/{i2}{ext}"
                if os.path.exists(os.path.join(ROOT, "public", rel)):
                    return rel
            return None
        for d in (self.slug, LIBRARY):
            for ext in (".png", ".jpg", ".jpeg", ".webp"):
                rel = f"{d}/img/{i}{ext}"
                if os.path.exists(os.path.join(ROOT, "public", rel)):
                    return rel
        return None

    def _sfx_file(self, name):
        name = self.cfg["sound"].get("alias", {}).get(name, name)
        for d in (self.slug, LIBRARY):
            rel = f"{d}/sfx/{name}.mp3"
            if os.path.exists(os.path.join(ROOT, "public", rel)):
                return rel
        return None

    def describe(self, v):
        if v[0] == "img":
            kind, desc, ref = self.images.get(v[1], ("?", "(not in image list)", ""))
            fr = "" if v[2] == "full" else f" ({'close-up' if str(v[2]).startswith('close') else v[2]})"
            return f"{v[1]}{fr}: {desc}"
        k, val = v[1], v[2]
        if k == "book":
            return "G ledger: " + " / ".join(x.replace("~~", "").replace("!!", "") for x in val if x)
        if k == "split":
            return f"G split panel: {val[0]} | {val[1]}"
        if isinstance(val, dict):
            return f"G {k}: " + ", ".join(f"{a}={b}" for a, b in val.items())
        return f"G {k} {val if val is not None else ''}".rstrip()

    # ------------------------------------------------------------ build
    def write(self):
        S, B = self.S, self.B
        snd = self.cfg["sound"]
        bed_markers = set(snd.get("bed_markers", []))
        beats, used, sfx_used = [], set(), set()
        md = []
        for si, s in enumerate(S):
            if si not in B:
                continue
            b = B[si]
            nxt = next((j for j in range(si + 1, len(S)) if j in B), None)
            end = S[nxt]["words"][0]["start"] if nxt is not None else self.T["duration"]
            merged = [si] + [j for j in range(si + 1, nxt if nxt is not None else len(S))]
            text = " ".join(S[j]["text"] for j in merged)
            words = text.split()
            e = {"sentence": si, "text": text, "start": s["words"][0]["start"], "end": end,
                 "visual": list(b["v"]), "layout": b["layout"], "accent": b["accent"] or [], "note": b["note"],
                 "fx": self.FX.get(si, []), "cuts": [], "sfx": [],
                 "words": [w for j in merged for w in S[j]["words"]]}
            for (wi, v, mode) in b["at"]:
                e["cuts"].append({"word": wi, "time": self.word_time(si, wi), "visual": list(v), "mode": mode})
            for (wi, name, vol) in b["sfx"]:
                e["sfx"].append({"word": wi, "time": self.word_time(si, wi), "name": name, "volume": vol})
                if name not in bed_markers and vol > 0:
                    sfx_used.add(name)
            beats.append(e)
            for v in [b["v"]] + [c[1] for c in b["at"]]:
                if v[0] == "img":
                    used.add(v[1])
                if v[0] == "g" and v[1] == "split":
                    used.update(v[2])
            # review row
            bw = lambda i: words[i] if i < len(words) else f"word {i}"
            vis = self.describe(b["v"]) + "".join(
                f"<br>on **{bw(c['word'])}** → {'inset ' if c['mode'] == 'inset' else ''}{self.describe(c['visual'])}" for c in e["cuts"])
            if e["fx"]:
                vis += "<br>FX: " + ", ".join(FX_LABEL[f["kind"]] + (f" on **{bw(f['word'])}**" if "word" in f else "") for f in e["fx"])
            if b["note"]:
                vis += f"<br>*{b['note']}*"
            sounds = ", ".join(f"{self.sfx_labels.get(x['name'], x['name'])} on **{bw(x['word'])}**" for x in e["sfx"] if x["volume"] > 0)
            acc = ", ".join(a.strip('",.?') for a in e["accent"])
            mm, ss = divmod(e["start"], 60)
            md.append(f"| {len(beats)} | {int(mm)}:{ss:05.2f} | {text} | {vis} | {acc} | {sounds} |")

        # resolve files
        image_files, missing = {}, []
        for i in sorted(used):
            f = self._image_file(i)
            if f:
                image_files[i] = f
            else:
                missing.append(f"image {i}")
        sfx_files = {}
        for name in sorted(sfx_used | {snd.get("ambience", {}).get("name", "")} | {x["name"] for x in snd.get("beds", [])} - {""}):
            if not name:
                continue
            f = self._sfx_file(name)
            if f:
                sfx_files[name] = f
            else:
                missing.append(f"sound {name}")
        if not os.path.exists(os.path.join(ROOT, "public", self.slug, "voiceover.mp3")):
            missing.append("voiceover.mp3")

        episode = {
            "id": self.slug, "title": self.title,
            # story, a beat of black, then the YouTube end-screen hold (next video + subscribe boxes go there)
            "duration": round(self.T["duration"] + 1.1 + self.cfg["endscreen"]["seconds"], 2),
            "endscreen": self.cfg["endscreen"],
            "outdoor": self.cfg["outdoor"], "snow": self.cfg["snow"], "plates": self.cfg["plates"],
            "sound": {
                "voiceover": f"{self.slug}/voiceover.mp3",
                "ambience": snd.get("ambience"),
                "beds": [{**x, "ranges": [[self._t(a), self._t(c)] for a, c in x["ranges"]]} for x in snd.get("beds", [])],
                "silence": [[self._t(a), self._t(c)] for a, c in snd.get("silence", [])],
                "bed_markers": sorted(bed_markers),
            },
            "imageFiles": image_files, "sfxFiles": sfx_files,
        }
        plan = {"episode": episode, "sfxLabels": self.sfx_labels,
                "images": {k: {"status": v[0], "prompt": v[1], "refs": v[2].split()} for k, v in self.images.items()},
                "beats": beats, "unused_images": sorted(k for k in self.images if k not in used), "missing": missing}

        out_json = os.path.join(ROOT, f"{self.slug}-plan.json")
        json.dump(plan, open(out_json, "w"), indent=1)
        src_dir = os.path.join(ROOT, "src", "dangerously-yours", f"ep{self.n}")
        os.makedirs(src_dir, exist_ok=True)
        shutil.copy(out_json, os.path.join(src_dir, "plan.json"))

        # credits
        new_imgs = [k for k, v in self.images.items() if v[0] == "new" and k in used]
        to_make = [k for k in new_imgs if k not in image_files]
        img_cost = sum(COST_IMAGE + COST_IMAGE_REF * len(self.images[k][2].split()) for k in to_make)
        sfx_new = [m[6:] for m in missing if m.startswith("sound ")]
        reused = sorted(k for k in used if self.images.get(k, ("",))[0] in ("library", "existing"))
        head = [f"# Dangerously Yours, Episode {self.n}: video plan", "", f"**{self.title}**", "",
                "## Summary", "",
                f"- **Length:** {int(self.T['duration'] // 60)}:{self.T['duration'] % 60:04.1f}, {len(beats)} lines with their own panel plus "
                f"{sum(len(b['cuts']) for b in beats)} extra cut-ins on key words.",
                f"- **Images:** {len(new_imgs)} new ({len(to_make)} still to generate), {len(reused)} reused from the library; the rest are framings or code-drawn ink graphics.",
                f"- **Sound effects:** {len(sfx_used)} kinds, {len(sfx_new)} new to generate.",
                f"- **Credit estimate for what's left:** about {img_cost + COST_SFX * len(sfx_new):,} ElevenLabs credits "
                f"({len(to_make)} images ≈ {img_cost:,}, {len(sfx_new)} sounds ≈ {COST_SFX * len(sfx_new)}).",
                "- **Always on:** panel slam on every cut, typed caption box for every line, halftone, snow streaks outdoors.", ""]
        if missing:
            head += ["**Missing files:** " + ", ".join(missing), ""]
        if plan["unused_images"]:
            head += ["**Listed but unused images:** " + ", ".join(plan["unused_images"]), ""]
        head += ["## Scene by scene", "", "Every row starts on the first word of its line; extra cuts, sounds and effects land on the word in **bold**. "
                 "G = ink graphic drawn in code.", "",
                 "| # | Time | Line (caption) | Visual | Crimson words | Sound effects |", "|---|---|---|---|---|---|"]
        imgs = ["", "## Images to generate", "", "| ID | Prompt | Character refs |", "|---|---|---|"]
        imgs += [f"| {k} | {self.images[k][1]} | {self.images[k][2] or '—'} |" for k in to_make]
        open(os.path.join(ROOT, f"{self.slug}-plan.md"), "w").write("\n".join(head + md + imgs) + "\n")
        print(f"{len(beats)} beats; {len(new_imgs)} new images ({len(to_make)} to generate); credits ≈ {img_cost + COST_SFX * len(sfx_new):,}")
        print("missing:", ", ".join(missing) if missing else "none")
        return plan
