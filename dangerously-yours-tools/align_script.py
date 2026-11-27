"""Force-align a script to its voiceover with whisperX.

Usage: whisperx-env/bin/python dangerously-yours-tools/align_script.py <script.md> <voiceover.mp3> <whisper.json> <out.json>

The whisperX speech-to-text pass (whisper.json) gives rough timings, but it can
mishear words and skip whispers. This aligns the *script text itself* to the
audio, sentence by sentence, so every word is spelled as written and timed.
"""
import difflib
import json
import re
import sys

import whisperx

script_path, audio_path, whisper_path, out_path = sys.argv[1:5]

# ---- 1. split the script into sentences ----
text = open(script_path).read().strip()
PROTECT = {"a.m.": "a․m․"}  # stop "1 a.m." from ending a sentence
for k, v in PROTECT.items():
    text = text.replace(k, v)
sentences = []
for para_i, para in enumerate(p for p in text.split("\n\n") if p.strip()):
    # re-attach a closing quote that the split may have left on the next part
    fixed = []
    for part in re.split(r'(?<=[.!?]["”])\s+|(?<=[.!?])\s+(?=["“A-Z0-9])', para.strip()):
        if part:
            fixed.append(part)
    for s in fixed:
        for k, v in PROTECT.items():
            s = s.replace(v, k)
        sentences.append({"text": s, "para": para_i})

def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))

# ---- 2. rough sentence bounds from the whisper words ----
wjson = json.load(open(whisper_path))
heard = [w for s in wjson["segments"] for w in s.get("words", []) if "start" in w]
heard_norm = [norm(w["word"]) for w in heard]
script_tokens = []  # (sentence index, token)
for si, s in enumerate(sentences):
    for tok in s["text"].split():
        script_tokens.append((si, norm(tok)))
sm = difflib.SequenceMatcher(None, [t for _, t in script_tokens], heard_norm, autojunk=False)
tok_time = {}
for a, b, size in sm.get_matching_blocks():
    for k in range(size):
        tok_time[a + k] = (heard[b + k]["start"], heard[b + k]["end"])
for si, s in enumerate(sentences):
    idx = [i for i, (sj, _) in enumerate(script_tokens) if sj == si]
    times = [tok_time[i] for i in idx if i in tok_time]
    s["rough_start"] = times[0][0] if times else None
    s["rough_end"] = times[-1][1] if times else None
    # whisper missed the first / last words (often whispers): widen to the neighbours
    s["open_start"] = bool(idx) and idx[0] not in tok_time
    s["open_end"] = bool(idx) and idx[-1] not in tok_time
# runs of sentences whisper missed entirely: share the gap between neighbours by length
si = 0
while si < len(sentences):
    if sentences[si]["rough_start"] is not None:
        si += 1
        continue
    run_end = si
    while run_end + 1 < len(sentences) and sentences[run_end + 1]["rough_start"] is None:
        run_end += 1
    prev_end = sentences[si - 1]["rough_end"] if si else 0.0
    next_start = sentences[run_end + 1]["rough_start"] if run_end + 1 < len(sentences) else prev_end + 2
    lengths = [len(sentences[k]["text"]) for k in range(si, run_end + 1)]
    t = prev_end
    for k, L in zip(range(si, run_end + 1), lengths):
        share = (next_start - prev_end) * L / sum(lengths)
        sentences[k]["rough_start"], sentences[k]["rough_end"] = t, t + share
        sentences[k]["missed_by_whisper"] = True
        sentences[k]["open_start"] = sentences[k]["open_end"] = False
        t += share
    si = run_end + 1

# ---- 3. force-align each sentence's real text (with a little padding) ----
audio = whisperx.load_audio(audio_path)
duration = len(audio) / 16000
model_a, meta = whisperx.load_align_model(language_code="en", device="cpu")
segs = []
for si, s in enumerate(sentences):
    prev_end = sentences[si - 1]["rough_end"] if si else 0.0
    nxt = sentences[si + 1]["rough_start"] if si + 1 < len(sentences) else duration
    start = prev_end + 0.02 if s.get("open_start") else max(prev_end, s["rough_start"] - 0.25)
    if s.get("open_end"):
        end = nxt - 0.02
    else:
        end = min(nxt, s["rough_end"] + 0.25) if nxt > s["rough_end"] else s["rough_end"] + 0.1
    segs.append({"text": s["text"], "start": max(0.0, start), "end": min(duration, max(end, start + 0.3))})
aligned = whisperx.align(segs, model_a, meta, audio, "cpu", return_char_alignments=False)

# ---- 4. attach words to sentences; fill any untimed word (e.g. digits) by interpolation ----
# whisperX may re-split a segment into several sentences, so don't pair segments
# one-to-one: flatten every aligned word and hand them back in script order.
flat = [w for seg in aligned["segments"] for w in seg.get("words", [])]
need = sum(len(s["text"].split()) for s in sentences)
assert len(flat) == need, f"aligned {len(flat)} words but script has {need}"
cursor = 0
out = []
for si, s in enumerate(sentences):
    n = len(s["text"].split())
    words = [dict(word=w["word"], start=w.get("start"), end=w.get("end")) for w in flat[cursor:cursor + n]]
    cursor += n
    for i, w in enumerate(words):
        if w["start"] is None:
            prev = next((words[j]["end"] for j in range(i - 1, -1, -1) if words[j]["end"] is not None), segs[si]["start"])
            nxt = next((words[j]["start"] for j in range(i + 1, len(words)) if words[j]["start"] is not None), segs[si]["end"])
            w["start"], w["end"], w["interpolated"] = round(prev + 0.02, 3), round(max(prev + 0.1, nxt - 0.02), 3), True
    out.append({
        "index": si,
        "para": s["para"],
        "text": s["text"],
        "start": words[0]["start"] if words else segs[si]["start"],
        "end": words[-1]["end"] if words else segs[si]["end"],
        "missed_by_whisper": s.get("missed_by_whisper", False),
        "words": words,
    })
json.dump({"audio": audio_path, "duration": duration, "sentences": out}, open(out_path, "w"), indent=1)
print(f"{len(out)} sentences, {sum(len(s['words']) for s in out)} words, "
      f"{sum(1 for s in out for w in s['words'] if w.get('interpolated'))} interpolated, duration {duration:.2f}s")
