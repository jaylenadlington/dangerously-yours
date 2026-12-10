#!/usr/bin/env python3
"""Dangerously Yours studio: every technical step of making an episode, one command each.

Run from the project folder:  python3 dangerously-yours-tools/studio.py <command> <episode number> [...]

  new N "Title"            scaffold episode N (folders, status checklist, plan template)
  voice N part1.mp3 [...]  level each voiceover part to -16 LUFS, join with 1.2 s gaps, install it
  align N                  whisperX transcribe + force-align the script → dangerously-yours-epN-timings.json
  plan N                   run dangerously-yours-tools/epN_plan.py → plan.json + review plan .md
  fetch N status.json      download finished ElevenLabs generations named in dangerously-yours-tools/epN_jobs.txt
  sheet N                  contact sheets of every image the plan uses, labelled by ID (for review)
  storyboard N             render one still per line, tiled into review sheets (before the long render)
  stills N t1,t2,...       render full-size stills at given seconds
  preflight N              check every planned file exists (runs automatically before render)
  render N                 preflight, then render the 1080p master (about 40 min, run in the background)
  qc N                     glitch scan + patch until clean, loudness check, 720p preview, scan the preview
  compile NAME N1 N2 ...   stitch finished episodes into one compilation (with 1 s black between)
  short N NAME FIRST LAST "end card" ["hook / line"]   make a 9:16 Short from beats FIRST..LAST (plan .md numbers minus 1); the hook shows big at the top
  render-short N NAME      render a Short, then the same glitch/loudness QC → dangerously-yours-epN-shorts/
  thumbnail N              render src/dangerously-yours/epN/thumbnail.json → dangerously-yours-epN-thumbnail.jpg
  captions N               write dangerously-yours-epN-captions.srt (upload to YouTube as English subtitles)
  guide N                  from dangerously-yours-epN-publish.json: the big-text, click-by-click upload guide
                           (dangerously-yours-epN-upload-guide.html, Brisbane times, Copy buttons) + description .txt
  package N                one-file download: dangerously-yours-epN-package.zip (video, thumbnail, captions,
                           upload guide, description .txt, Shorts)
  library                  rebuild dangerously-yours-library.md: every reusable image and sound, with descriptions
  status N                 show the episode's checklist

Review files land in dangerously-yours-epN-review/. Rules: dangerously-yours.md and
dangerously-yours-production.md.
"""
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "dangerously-yours-tools")
PY = os.path.join(ROOT, "whisperx-env", "bin", "python")
os.chdir(ROOT)


def sh(cmd, **kw):
    print("$", cmd if isinstance(cmd, str) else " ".join(cmd), flush=True)
    return subprocess.run(cmd, shell=isinstance(cmd, str), check=True, **kw)


def slug(n):
    return f"dangerously-yours-ep{n}"


def review_dir(n):
    d = f"{slug(n)}-review"
    os.makedirs(d, exist_ok=True)
    return d


def load_plan(n):
    p = f"src/dangerously-yours/ep{n}/plan.json"
    if not os.path.exists(p):
        sys.exit(f"No plan yet: run `studio.py plan {n}` first.")
    return json.load(open(p))


# ------------------------------------------------------------------ new
STATUS_TEMPLATE = """# Dangerously Yours, Episode {n}: production checklist

**{title}**

Tick each box only when the user has approved it. Rules: dangerously-yours.md (style, render and quality check),
dangerously-yours-production.md (goals, budget, YouTube safety), dangerously-yours-script-rules.md (writing).

| # | Stage | Output | Approved |
|---|---|---|---|
| 1 | Concept: title, creature, setting, hook, twist, keyword check | this file, Concept section | [ ] |
| 2 | Script | {s}-script.md | [ ] |
| 3 | Voiceover | {s}-voiceover.mp3 | [ ] |
| 4 | Scene plan and image list (with credit estimate) | {s}-plan.md | [ ] |
| 5 | Character reference images | {s}-review/images-*.jpg | [ ] |
| 6 | All images | {s}-review/images-*.jpg | [ ] |
| 7 | Storyboard (one still per line) | {s}-review/storyboard-*.jpg | [ ] |
| 8 | Final video (rendered, glitch-scanned, previewed) | {s}-video/{s}-preview-720p.mp4 | [ ] |
| 9 | YouTube upload pack: title, description, chapters, tags, captions, thumbnail, settings | {s}-publish.json → {s}-upload-guide.html, {s}-thumbnail.jpg, {s}-captions.srt | [ ] |
| 10 | 3 Shorts with titles and descriptions | {s}-shorts/ | [ ] |

## Concept

## Credits used

| Stage | ElevenLabs | vidIQ |
|---|---|---|

## Notes
"""

PLAN_TEMPLATE = '''"""Dangerously Yours, Episode {n}: scene-by-scene plan (data only; the logic is in planlib.py).

Run:  python3 dangerously-yours-tools/studio.py plan {n}
Budget: about 40 new images. Reuse library images (status "library") and framings first.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planlib import Episode, dark, breath, frost, vignette, glow, heartbeat, warm, flashback, shiver

ep = Episode({n}, {title!r})
beat, img, g = ep.beat, ep.img, ep.g

# ---------------------------------------------------------------- images
# ID: (status, prompt, refs). status "new" = generate; "library" = already in
# public/dangerously-yours-library/img/. Prompts get the house prefix from dangerously-yours.md.
# refs: HER = heroine reference, HIM = this episode's crush reference.
ep.images = {{
}}

# ---------------------------------------------------------------- beats
# beat(sentence index, visual, at=[(word, visual, "full"|"inset"|"wide")], sfx=[(word, name, volume)],
#      accent=[crimson words], note=..., layout=None|"wide"|"inset"|"reveal")

# ---------------------------------------------------------------- effects (by sentence)
ep.fx({{
}})

ep.sfx_labels = {{}}

# ---------------------------------------------------------------- episode settings
ep.settings(
    endscreen={{"seconds": 15, "prompt": ""}},  # the closing question, shown under YouTube's end-screen boxes
    outdoor=[],          # image IDs that are exteriors (louder ambience)
    snow=[],             # image IDs that get falling snow streaks
    plates={{}},          # lettering drawn in code over an image: {{"N05": [{{"left":..,"top":..,"w":..,"h":..,"text":"9"}}]}}
    sound={{
        "ambience": {{"name": "wind", "outdoor": 0.26, "indoor": 0.07}},
        "beds": [],      # {{"name": "fire-bed", "volume": 0.16, "ranges": [[(sentence, word), (sentence, word)]]}}
        "silence": [],   # [(sentence, word), (sentence, word)]: drop the beds for a beat
        "alias": {{}},    # planned sound name -> existing library sound
        "bed_markers": [],
    }},
)

ep.write()
'''


def cmd_new(n, title):
    s = slug(n)
    os.makedirs(f"public/{s}/img", exist_ok=True)
    os.makedirs(f"{s}-audio-parts", exist_ok=True)
    review_dir(n)
    if not os.path.exists(f"{s}-status.md"):
        open(f"{s}-status.md", "w").write(STATUS_TEMPLATE.format(n=n, title=title, s=s))
    p = os.path.join(TOOLS, f"ep{n}_plan.py")
    if not os.path.exists(p):
        open(p, "w").write(PLAN_TEMPLATE.format(n=n, title=title))
    j = os.path.join(TOOLS, f"ep{n}_jobs.txt")
    if not os.path.exists(j):
        open(j, "w").write(f"# Episode {n}: image ID or sfx:name -> ElevenLabs session id, one per line\n")
    print(f"Episode {n} scaffolded: {s}-status.md, dangerously-yours-tools/ep{n}_plan.py, public/{s}/")


# ------------------------------------------------------------------ voice
def cmd_voice(n, parts):
    s = slug(n)
    tmp = f"{s}-audio-parts/_levelled"
    os.makedirs(tmp, exist_ok=True)
    lev = []
    for i, p in enumerate(parts):
        out = f"{tmp}/{i}.wav"
        sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", p, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", "-ac", "1", out])
        lev.append(out)
    inputs, filt = [], []
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "1.2", f"{tmp}/gap.wav"])
    seq = []
    for i, p in enumerate(lev):
        seq += [p] + ([f"{tmp}/gap.wav"] if i < len(lev) - 1 else [])
    for p in seq:
        inputs += ["-i", p]
    filt = "".join(f"[{i}:a]" for i in range(len(seq))) + f"concat=n={len(seq)}:v=0:a=1[a]"
    out = f"{s}-voiceover.mp3"
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs, "-filter_complex", filt, "-map", "[a]", "-b:a", "192k", out])
    os.makedirs(f"public/{s}", exist_ok=True)
    shutil.copy(out, f"public/{s}/voiceover.mp3")
    shutil.rmtree(tmp)
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip()
    print(f"{out}: {float(dur) // 60:.0f}:{float(dur) % 60:04.1f}, installed for Remotion")


# ------------------------------------------------------------------ align
def cmd_align(n):
    s = slug(n)
    audio = f"{s}-voiceover.mp3"
    env = dict(os.environ, PYANNOTE_METRICS_ENABLED="0", NLTK_ALLOW_PROXIED_URLOPEN="1")
    sh(["./transcribe.sh", audio], env=env)
    os.replace(f"{s}-voiceover.json", f"{s}-transcript.json")
    sh([PY, os.path.join(TOOLS, "align_script.py"), f"{s}-script.md", audio, f"{s}-transcript.json", f"{s}-timings.json"], env=env)
    t = json.load(open(f"{s}-timings.json"))
    print(f"{len(t['sentences'])} sentences, {sum(len(x['words']) for x in t['sentences'])} words aligned")


# ------------------------------------------------------------------ plan
def cmd_plan(n):
    sh([sys.executable, os.path.join(TOOLS, f"ep{n}_plan.py")])
    reg = "src/dangerously-yours/episodes.tsx"
    src = open(reg).read()
    if f"./ep{n}/plan.json" not in src:
        src = src.replace('import ep1Plan from "./ep1/plan.json";', f'import ep1Plan from "./ep1/plan.json";\nimport ep{n}Plan from "./ep{n}/plan.json";')
        src = re.sub(r"const PLANS: Plan\[\] = \[(.*?)\];", lambda m: f"const PLANS: Plan[] = [{m.group(1)}, ep{n}Plan as unknown as Plan];", src)
        open(reg, "w").write(src)
        print(f"Registered dangerously-yours-ep{n} in {reg}")


# ------------------------------------------------------------------ fetch
def cmd_fetch(n, status_path):
    s = slug(n)
    jobs = {}
    for line in open(os.path.join(TOOLS, f"ep{n}_jobs.txt")):
        if line.startswith("#") or not line.strip():
            continue
        name, sess = line.split()
        jobs[sess] = name
    d = json.load(open(status_path))
    done, pending, failed, procs = 0, [], [], []
    for g in d.get("generations", []):
        url = g.get("content_url")
        sess = url.split("/content_generation/")[1].split("/")[0] if url else None
        if g["status"] != "completed" or not url:
            (failed if g["status"] == "failed" else pending).append(jobs.get(sess, g["id"]))
            continue
        name = jobs.get(sess)
        if not name:
            print("unknown session", sess)
            continue
        out = f"public/{s}/img/{name}.png" if not name.startswith("sfx:") else f"public/dangerously-yours-library/sfx/{name[4:]}.mp3"
        done += 1
        if os.path.exists(out) and os.path.getsize(out) > 1000:
            continue
        procs.append(subprocess.Popen(["curl", "-sSf", "--retry", "3", "-o", out, url]))
    for p in procs:
        p.wait()
    print({"done": done, "pending": pending, "failed": failed})


# ------------------------------------------------------------------ review sheets
def _tile(images, labels, out_prefix, cols=4, w=480):
    """Tile images into labelled sheets of cols x 4."""
    per = cols * 4
    sheets = []
    for k in range(0, len(images), per):
        chunk, lab = images[k:k + per], labels[k:k + per]
        inputs, f = [], []
        for i, (p, l) in enumerate(zip(chunk, lab)):
            inputs += ["-i", p]
            l = l.replace("'", "’").replace(":", "\\:").replace(",", "\\,")
            f.append(f"[{i}:v]scale={w}:{w * 9 // 16}:force_original_aspect_ratio=decrease,pad={w}:{w * 9 // 16}:(ow-iw)/2:(oh-ih)/2,"
                     f"drawtext=text='{l}':x=8:y=h-34:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=6[v{i}]")
        while len(chunk) % cols:
            inputs += ["-f", "lavfi", "-i", f"color=c=0x0b0b0b:s={w}x{w * 9 // 16}:d=1"]
            f.append(f"[{len(chunk)}:v]null[v{len(chunk)}]")
            chunk = chunk + [None]
        rows = len(chunk) // cols
        f.append("".join(f"[v{i}]" for i in range(len(chunk))) + f"xstack=inputs={len(chunk)}:layout=" +
                 "|".join(f"{(i % cols) * w}_{(i // cols) * (w * 9 // 16)}" for i in range(len(chunk))) + "[out]")
        out = f"{out_prefix}-{k // per + 1}.jpg"
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(f),
                        "-map", "[out]", "-frames:v", "1", "-q:v", "3", out], check=True)
        sheets.append(out)
    return sheets


def cmd_sheet(n):
    plan = load_plan(n)
    files = plan["episode"]["imageFiles"]
    imgs = plan.get("images", {})
    order = sorted(files, key=lambda k: (imgs.get(k, {}).get("status") != "new", k))
    sheets = _tile([f"public/{files[k]}" for k in order],
                   [f"{k}{'' if imgs.get(k, {}).get('status') == 'new' else ' (reused)'}" for k in order],
                   f"{review_dir(n)}/images")
    print("\n".join(sheets))


def _stills(n, times, out_dir, scale):
    _stills_id(slug(n), times, out_dir, scale)


def _stills_id(comp_id, times, out_dir, scale):
    sh(["node", os.path.join(TOOLS, "check-frames.mjs"), comp_id, out_dir, ",".join(f"{t:.3f}" for t in times), str(scale)],
       stdout=subprocess.DEVNULL)


def cmd_storyboard(n):
    plan = load_plan(n)
    beats = plan["beats"]
    # sample about 1 s into each line, but never during a panel's slam flash
    slams = sorted([b["start"] for b in beats] + [c["time"] for b in beats for c in b["cuts"]])
    times = []
    for b in beats:
        # take the longest stretch between slams inside the line and sample just after its slam,
        # so short lines never land on a panel's white slam flash
        marks = sorted({b["start"], *[e for e in slams if b["start"] < e < b["end"]], b["end"]})
        a, z = max(zip(marks, marks[1:]), key=lambda ab: ab[1] - ab[0])
        t = min(a + 1.0, a + 0.6 * (z - a)) if z - a > 0.5 else (a + z) / 2
        times.append(round(t, 3))
    d = os.path.join(review_dir(n), "_frames")
    shutil.rmtree(d, ignore_errors=True)
    _stills(n, times, d, 0.25)
    files = sorted(os.listdir(d), key=lambda f: float(f[1:-4]))
    labels = [f"{i + 1}. {int(b['start'] // 60)}:{b['start'] % 60:04.1f}" for i, b in enumerate(beats)]
    sheets = _tile([os.path.join(d, f) for f in files], labels, f"{review_dir(n)}/storyboard", cols=4, w=480)
    shutil.rmtree(d)
    print("\n".join(sheets))


def cmd_stills(n, times):
    d = os.path.join(review_dir(n), "stills")
    _stills(n, [float(t) for t in times.split(",")], d, 1)
    print(d)


# ------------------------------------------------------------------ preflight / render
def cmd_preflight(n):
    plan = load_plan(n)
    missing = list(plan.get("missing", []))
    ep = plan["episode"]
    for rel in list(ep["imageFiles"].values()) + list(ep["sfxFiles"].values()) + [ep["sound"]["voiceover"], "dangerously-yours-library/sfx/panel-slam.mp3"]:
        if not os.path.exists(f"public/{rel}"):
            missing.append(rel)
    if missing:
        sys.exit("Missing, fix before rendering:\n  " + "\n  ".join(sorted(set(missing))))
    print("Pre-flight OK: every planned image and sound is present.")


def master(n):
    return f"{slug(n)}-video/{slug(n)}.mp4"


def cmd_render(n):
    cmd_preflight(n)
    os.makedirs(f"{slug(n)}-video", exist_ok=True)
    sh(["npx", "remotion", "render", slug(n), master(n), "--video-bitrate=8M", "--concurrency=4", "--log=error"])


# ------------------------------------------------------------------ qc
def scan(path):
    r = subprocess.run([PY, os.path.join(TOOLS, "find-glitch-frames.py"), path], capture_output=True, text=True, check=True)
    print(r.stdout.strip())
    return [int(m) for m in re.findall(r"^frame (\d+)", r.stdout, re.M)]


def cmd_qc(n, fps=30):
    qc_file(master(n), slug(n), review_dir(n), fps)


def qc_file(src, comp_id, review, fps=30, preview=True):
    for attempt in range(4):
        bad = scan(src)
        if not bad:
            break
        d = os.path.join(review, "_patch")
        shutil.rmtree(d, ignore_errors=True)
        times = [f / fps for f in bad]
        _stills_id(comp_id, times, d, 1)
        files = sorted(os.listdir(d), key=lambda f: float(f[1:-4]))
        inputs, chain, last = [], [], "0:v"
        for i, (fr, f) in enumerate(zip(sorted(bad), files)):
            inputs += ["-i", os.path.join(d, f)]
            chain.append(f"[{last}][{i + 1}:v]overlay=enable='eq(n,{fr})'[p{i}]")
            last = f"p{i}"
        out = src.replace(".mp4", "-patched.mp4")
        sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src, *inputs, "-filter_complex", ";".join(chain),
            "-map", f"[{last}]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-b:v", "8M", "-maxrate", "12M",
            "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out])
        os.replace(out, src)
        shutil.rmtree(d)
    else:
        sys.exit("Glitch frames remain after 4 patch passes; inspect manually.")
    # loudness: stacked slams can push the true peak over 0 dBFS, which clips after YouTube's
    # re-encode. If so, a transparent limiter on the audio only (the video stream is copied).
    def measure():
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
        return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)[-1])
    I, peak = measure()
    if peak > -1.0:
        print(f"True peak {peak} dBFS is too hot; limiting the audio to -1.5 dBFS")
        out = src.replace(".mp4", "-limited.mp4")
        sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src, "-c:v", "copy",
            "-af", "alimiter=limit=0.84:level=false:attack=1:release=50,aresample=48000", "-c:a", "aac", "-b:a", "256k",
            "-movflags", "+faststart", out])
        os.replace(out, src)
        I, peak = measure()
    print(f"Loudness {I} LUFS integrated, true peak {peak} dBFS (target -14 to -16 LUFS, peak at most -1)")
    if not preview:
        print(f"QC passed.\n  file: {src}")
        return
    # preview
    prev = src.replace(".mp4", "-preview-720p.mp4")
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src, "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "medium",
        "-b:v", "1500k", "-maxrate", "2500k", "-bufsize", "4000k", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", prev])
    if scan(prev):
        sys.exit("The preview shows glitch frames that the master doesn't; inspect manually.")
    print(f"QC passed.\n  master:  {src}\n  preview: {prev}")


# ------------------------------------------------------------------ compile
def cmd_compile(name, eps):
    files = [master(e) for e in eps]
    for f in files:
        if not os.path.exists(f):
            sys.exit(f"Missing {f}")
    os.makedirs("dangerously-yours-compilations", exist_ok=True)
    out = f"dangerously-yours-compilations/dangerously-yours-{name}.mp4"
    inputs, gaps, seq = [], [], ""
    for i, f in enumerate(files):
        inputs += ["-i", f]
        seq += f"[{i}:v][{i}:a]"
        if i < len(files) - 1:  # one second of black between episodes
            gaps.append(f"color=c=black:s=1920x1080:r=30:d=1,format=yuv420p[gv{i}];anullsrc=r=48000:cl=stereo,atrim=0:1[ga{i}]")
            seq += f"[gv{i}][ga{i}]"
    filt = ";".join(gaps + [seq + f"concat=n={len(files) * 2 - 1}:v=1:a=1[v][a]"])
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs, "-filter_complex", filt, "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-preset", "medium", "-b:v", "8M", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
    print(out)


# ------------------------------------------------------------------ shorts, thumbnail, captions
EXTRAS = "src/dangerously-yours/extras.generated.tsx"


def write_extras():
    """Regenerate the registry of Shorts and thumbnails for Remotion."""
    import glob
    shorts = sorted(glob.glob("src/dangerously-yours/ep*/shorts/*.json"))
    thumbs = sorted(glob.glob("src/dangerously-yours/ep*/thumbnail.json"))
    var = lambda p: re.sub(r"[^A-Za-z0-9]", "_", p.split("src/dangerously-yours/")[1][:-5])
    imports = [f'import {var(p)} from "./{p.split("src/dangerously-yours/")[1]}";' for p in shorts + thumbs]
    src = f"""// Generated by dangerously-yours-tools/studio.py (short / thumbnail). Do not edit by hand.
import {{ Episode }} from "./engine/Episode";
import {{ durationInFrames, Plan }} from "./engine/model";
import {{ Thumbnail, ThumbSpec }} from "./engine/Thumbnail";
{chr(10).join(imports)}

const SHORT_PLANS: Plan[] = [{", ".join(f"{var(p)} as unknown as Plan" for p in shorts)}];
const THUMB_SPECS: ThumbSpec[] = [{", ".join(f"{var(p)} as unknown as ThumbSpec" for p in thumbs)}];

export const SHORTS = SHORT_PLANS.map((plan) => ({{
  id: plan.episode.id,
  durationInFrames: durationInFrames(plan),
  Component: () => <Episode plan={{plan}} />,
}}));
export const THUMBNAILS = THUMB_SPECS.map((spec) => ({{ id: spec.id, Component: () => <Thumbnail spec={{spec}} /> }}));
"""
    open(EXTRAS, "w").write(src)


def cmd_short(n, name, first, last, end_card, hook=""):
    """Cut beats first..last (0-based) out of the episode plan into a 9:16 Short plan."""
    plan = load_plan(n)
    beats = plan["beats"][first:last + 1]
    t0 = max(0.0, beats[0]["start"] - 0.3)  # a Short that starts with the episode can't lead in before 0
    last_word = beats[-1]["words"][-1]["end"]
    nxt = plan["beats"][last + 1]["start"] if last + 1 < len(plan["beats"]) else last_word + 1
    audio_end = min(last_word + 0.35, nxt - 0.03)
    sh_ = lambda t: round(t - t0, 3)
    out_beats = []
    for b in beats:
        b = json.loads(json.dumps(b))
        b["start"], b["end"] = sh_(b["start"]), sh_(b["end"])
        for w in b["words"]:
            w["start"], w["end"] = sh_(w["start"]), sh_(w["end"])
        for c in b["cuts"]:
            c["time"] = sh_(c["time"])
        for x in b["sfx"]:
            x["time"] = sh_(x["time"])
        out_beats.append(b)
    # A small code graphic (calendar, clock...) normally sits as an inset over the previous panel.
    # A Short has no previous panel, so give its first beat the next image as a background.
    first_b = out_beats[0]
    if first_b["visual"][0] == "g" and first_b["visual"][1] in ("clock", "thermo", "tally", "year", "calendar", "onair"):
        base = next((b["visual"] for b in out_beats[1:] if b["visual"][0] == "img"), None)
        if base:
            first_b["cuts"].insert(0, {"word": 0, "time": first_b["start"], "visual": first_b["visual"], "mode": "inset"})
            first_b["visual"] = base
    out_beats[-1]["end"] = sh_(last_word + 0.4)
    duration = sh_(last_word) + 2.2  # line, then the end card
    ep = json.loads(json.dumps(plan["episode"]))
    clip_ranges = lambda rs: [[max(0, sh_(a)), min(duration, sh_(b))] for a, b in rs if sh_(b) > 0 and sh_(a) < duration]
    for bed in ep["sound"]["beds"]:
        bed["ranges"] = clip_ranges(bed["ranges"])
    ep["sound"]["silence"] = clip_ranges(ep["sound"]["silence"])
    ep.update(id=f"{slug(n)}-short-{name}", duration=round(duration, 2),
              clip={"audioStart": round(t0, 3), "audioEnd": round(audio_end, 3), "endCard": end_card, "episodeTitle": plan["episode"]["title"], "hook": hook})
    d = f"src/dangerously-yours/ep{n}/shorts"
    os.makedirs(d, exist_ok=True)
    json.dump({"episode": ep, "beats": out_beats, "source": {"first": first, "last": last}}, open(f"{d}/{name}.json", "w"), indent=1)
    write_extras()
    print(f"{ep['id']}: beats {first + 1}-{last + 1}, {duration:.1f} s ({int(t0 // 60)}:{t0 % 60:04.1f} in the episode)")


def cmd_render_short(n, name):
    cmd_preflight(n)
    cid = f"{slug(n)}-short-{name}"
    out_dir = f"{slug(n)}-shorts"
    os.makedirs(out_dir, exist_ok=True)
    out = f"{out_dir}/{cid}.mp4"
    sh(["npx", "remotion", "render", cid, out, "--video-bitrate=10M", "--concurrency=4", "--log=error"])
    qc_file(out, cid, review_dir(n), preview=False)


def cmd_thumbnail(n):
    spec_path = f"src/dangerously-yours/ep{n}/thumbnail.json"
    spec = json.load(open(spec_path))
    write_extras()
    d = os.path.join(review_dir(n), "_thumb")
    shutil.rmtree(d, ignore_errors=True)
    _stills_id(spec["id"], [0], d, 1)
    png = os.path.join(d, os.listdir(d)[0])
    out = f"{slug(n)}-thumbnail.jpg"
    for q in (2, 3, 4, 5, 6):  # YouTube's limit is 2 MB
        sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", png, "-q:v", str(q), out])
        if os.path.getsize(out) < 1_900_000:
            break
    shutil.rmtree(d)
    print(f"{out}: 1280x720, {os.path.getsize(out) / 1e6:.2f} MB")


def cmd_captions(n, max_chars=42, max_dur=5.5):
    """SRT subtitles from the aligned script words: exact spelling, two lines of at most 42 characters."""
    plan = load_plan(n)
    cues = []
    for b in plan["beats"]:
        cur = []
        ws = b["words"]
        for k, w in enumerate(ws):
            text = " ".join(x["word"] for x in cur + [w])
            tail = len(ws) - k  # never strand the last word or two of a line in their own cue
            too_long = len(text) > max_chars * 2 or w["end"] - cur[0]["start"] > max_dur if cur else False
            if too_long and (tail > 2 or len(text) > max_chars * 2 + 14):
                cues.append(cur)
                cur = []
            cur.append(w)
        if cur:
            cues.append(cur)

    def fmt(t):
        h, r = divmod(max(0, t), 3600)
        m, s_ = divmod(r, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s_):02d},{int(round((s_ - int(s_)) * 1000)) % 1000:03d}"

    def wrap(words):
        text = " ".join(words)
        if len(text) <= max_chars:
            return text
        best = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
        return " ".join(words[:best]) + "\n" + " ".join(words[best:])

    out = []
    for i, c in enumerate(cues):
        start = c[0]["start"]
        end = c[-1]["end"] + 0.25
        if i + 1 < len(cues):
            end = min(end, cues[i + 1][0]["start"] - 0.02)
        out.append(f"{i + 1}\n{fmt(start)} --> {fmt(end)}\n{wrap([w['word'] for w in c])}\n")
    path = f"{slug(n)}-captions.srt"
    open(path, "w").write("\n".join(out))
    print(f"{path}: {len(cues)} cues")


def cmd_guide(n):
    sys.path.insert(0, TOOLS)
    import guide
    h, t = guide.build(n, ROOT)
    print(f"{os.path.relpath(h, ROOT)}\n{os.path.relpath(t, ROOT)}")


def cmd_package(n):
    """Zip everything needed to publish episode N into one file (stored, not compressed: videos don't shrink)."""
    import zipfile
    s = slug(n)
    cmd_guide(n)  # always rebuild the guide from the publish data
    files = {
        f"{s}.mp4": master(n),
        f"{s}-thumbnail.jpg": f"{s}-thumbnail.jpg",
        f"{s}-captions.srt": f"{s}-captions.srt",
        f"{s}-upload-guide.html": f"{s}-upload-guide.html",
        f"{s}-description.txt": f"{s}-description.txt",
    }
    import glob
    for f in sorted(glob.glob(f"{s}-shorts/*.mp4")):
        files[f"shorts/{os.path.basename(f)}"] = f
    missing = [v for v in files.values() if not os.path.exists(v)]
    if missing:
        sys.exit("Missing, make these first:\n  " + "\n  ".join(missing))
    if not glob.glob(f"{s}-shorts/*.mp4"):
        sys.exit(f"No Shorts in {s}-shorts/; render them first (studio.py render-short).")
    readme = f"""DANGEROUSLY YOURS, EPISODE {n}: UPLOAD PACKAGE

Open {s}-upload-guide.html (double-click it; it opens in your web browser) and follow it step by step.
It has a Copy button for every title, description and tag list, and all times are Brisbane time.
{s}-description.txt has the same text to copy, in case you prefer a plain file.
"""
    out = f"{s}-package.zip"
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_STORED) as z:
        root = f"{s}-package/"
        z.writestr(root + "READ-ME-FIRST.txt", readme)
        for name, src in files.items():
            z.write(src, root + name)
    with zipfile.ZipFile(out) as z:
        bad = z.testzip()
        names = z.namelist()
    if bad:
        sys.exit(f"Zip check failed on {bad}")
    print(f"{out}: {os.path.getsize(out) / 1e6:.0f} MB, {len(names)} files")
    for nm in names:
        print("  " + nm)
    print(f"Download link once pushed: https://github.com/jaylenadlington/dangerously-yours/blob/main/{out}")


def cmd_library():
    """Index every image (by episode) and every library sound, so new plans can reuse them."""
    import glob
    md = ["# Dangerously Yours: asset library", "",
          "Reuse before generating (dangerously-yours-production.md). In an episode plan, refer to another episode's image as",
          "`img(\"ep1/N15\")` with status \"library\"; images in public/dangerously-yours-library/img/ by their plain ID.",
          "Sounds in public/dangerously-yours-library/sfx/ are used by name. Rebuilt by `studio.py library`.", ""]
    labels = {}
    for pj in sorted(glob.glob("src/dangerously-yours/ep*/plan.json")):
        plan = json.load(open(pj))
        labels.update(plan.get("sfxLabels", {}))
        ep = pj.split("/")[-2]
        md += [f"## Images from {ep}: {plan['episode']['title']}", "", "| Use as | Shows | Characters |", "|---|---|---|"]
        for k, v in sorted(plan.get("images", {}).items()):
            if "/" in k or v["status"] == "library":
                continue
            md.append(f"| `{ep}/{k}` | {v['prompt']} | {' '.join(v['refs']) or '—'} |")
        md.append("")
    lib_imgs = sorted(glob.glob("public/dangerously-yours-library/img/*"))
    if lib_imgs:
        md += ["## Shared library images", ""] + [f"- `{os.path.splitext(os.path.basename(f))[0]}`" for f in lib_imgs] + [""]
    md += ["## Sounds", "", "| Name | Sound |", "|---|---|"]
    for f in sorted(glob.glob("public/dangerously-yours-library/sfx/*.mp3")):
        name = os.path.basename(f)[:-4]
        md.append(f"| `{name}` | {labels.get(name, '')} |")
    md += ["", "## Code-drawn graphics (free)", "", "Clock, thermometer, title card, big number, tally, year stamp, ledger page, ledger flip, "
           "repeated entries, clerks' handwriting, single handwritten line, blank page, split panel. See GRAPHICS in planlib.py.", ""]
    open("dangerously-yours-library.md", "w").write("\n".join(md))
    print("dangerously-yours-library.md")


def cmd_status(n):
    print(open(f"{slug(n)}-status.md").read())


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help", "help"):
        print(__doc__)
        sys.exit(0)
    c = a[0]
    if c == "new":
        cmd_new(int(a[1]), a[2])
    elif c == "voice":
        cmd_voice(int(a[1]), a[2:])
    elif c == "align":
        cmd_align(int(a[1]))
    elif c == "plan":
        cmd_plan(int(a[1]))
    elif c == "fetch":
        cmd_fetch(int(a[1]), a[2])
    elif c == "sheet":
        cmd_sheet(int(a[1]))
    elif c == "storyboard":
        cmd_storyboard(int(a[1]))
    elif c == "stills":
        cmd_stills(int(a[1]), a[2])
    elif c == "preflight":
        cmd_preflight(int(a[1]))
    elif c == "render":
        cmd_render(int(a[1]))
    elif c == "qc":
        cmd_qc(int(a[1]))
    elif c == "compile":
        cmd_compile(a[1], [int(x) for x in a[2:]])
    elif c == "short":
        cmd_short(int(a[1]), a[2], int(a[3]), int(a[4]), a[5], a[6] if len(a) > 6 else "")
    elif c == "render-short":
        cmd_render_short(int(a[1]), a[2])
    elif c == "thumbnail":
        cmd_thumbnail(int(a[1]))
    elif c == "captions":
        cmd_captions(int(a[1]))
    elif c == "guide":
        cmd_guide(int(a[1]))
    elif c == "package":
        cmd_package(int(a[1]))
    elif c == "library":
        cmd_library()
    elif c == "status":
        cmd_status(int(a[1]))
    else:
        sys.exit(f"Unknown command {c}\n{__doc__}")
