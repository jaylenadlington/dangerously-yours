"""Beginner-friendly YouTube upload guide for a Dangerously Yours episode.

Source of truth: dangerously-yours-epN-publish.json (titles, description, tags, schedule in Brisbane time,
pinned comment, Shorts). From it this writes:
  dangerously-yours-epN-upload-guide.html   big text, numbered click-by-click steps, a Copy button on every
                                            paste box, tick-boxes that remember progress (open in any browser)
  dangerously-yours-epN-description.txt     the same paste boxes as plain text
All times are Australia/Brisbane (AEST, UTC+10, no daylight saving).

Run through studio.py:  python3 dangerously-yours-tools/studio.py guide N
"""
import html
import json
import os
from datetime import datetime, timedelta, timezone

BRISBANE = timezone(timedelta(hours=10), "AEST")


def _us_eastern(dt):
    """US Eastern for the reference note: EDT (UTC-4) from the 2nd Sunday of March to the 1st Sunday of November."""
    utc = dt.astimezone(timezone.utc)
    y = utc.year
    mar = datetime(y, 3, 8, 7, tzinfo=timezone.utc)
    mar += timedelta(days=(6 - mar.weekday()) % 7)
    nov = datetime(y, 11, 1, 6, tzinfo=timezone.utc)
    nov += timedelta(days=(6 - nov.weekday()) % 7)
    off = -4 if mar <= utc < nov else -5
    return utc.astimezone(timezone(timedelta(hours=off), "EDT" if off == -4 else "EST"))


def when(s):
    dt = datetime.fromisoformat(s).replace(tzinfo=BRISBANE)
    return dt


def fmt_day(dt):
    return f"{dt:%A} {dt.day} {dt:%B %Y}"


def fmt_time(dt):
    h = dt.hour % 12 or 12
    return f"{h}:{dt:%M} {'am' if dt.hour < 12 else 'pm'}"


def fmt_full(dt):
    return f"{fmt_day(dt)} at {fmt_time(dt)} (Brisbane time)"


# ---------------------------------------------------------------- plain text
def description_txt(d):
    s = f"dangerously-yours-ep{d['episode']}"
    blocks = [("EPISODE TITLE", d["title"]), ("EPISODE DESCRIPTION", d["description"]), ("EPISODE TAGS", d["tags"]),
              ("EPISODE SCHEDULE", fmt_full(when(d["schedule_brisbane"]))), ("PINNED COMMENT", d["pinned_comment"])]
    for i, sh in enumerate(d["shorts"], 1):
        blocks += [(f"SHORT {i} ({sh['name']}): TITLE", sh["title"]), (f"SHORT {i} ({sh['name']}): DESCRIPTION", sh["description"]),
                   (f"SHORT {i} ({sh['name']}): SCHEDULE", fmt_full(when(sh["schedule_brisbane"])))]
    bar = "=" * 60
    return f"DANGEROUSLY YOURS, EPISODE {d['episode']}: EVERYTHING TO COPY AND PASTE\n\n" + "\n".join(f"{bar}\n{k}\n{bar}\n{v}\n" for k, v in blocks)


# ---------------------------------------------------------------- html
CSS = """
:root { --ink:#141414; --paper:#f7f2e6; --card:#ffffff; --crimson:#b3121d; --muted:#5b5348; --line:#d9cfbb; }
* { box-sizing: border-box; }
html { font-size: 21px; }
body { margin: 0; background: var(--paper); color: var(--ink); font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height: 1.6; }
main { max-width: 860px; margin: 0 auto; padding: 24px 18px 80px; }
h1 { font-size: 1.75rem; line-height: 1.25; margin: 0 0 6px; }
h2 { font-size: 1.45rem; margin: 52px 0 6px; padding-top: 18px; border-top: 4px solid var(--ink); }
.sub { color: var(--muted); margin: 0 0 18px; }
.brand { color: var(--crimson); letter-spacing: .18em; font-weight: 700; font-size: .8rem; }
.when { background: var(--ink); color: #fff; border-radius: 14px; padding: 16px 20px; margin: 14px 0; font-size: 1.05rem; }
.when b { color: #ffd7d9; }
.step { scroll-margin-top: 70px; background: var(--card); border: 2px solid var(--line); border-radius: 16px; padding: 18px 20px 14px; margin: 18px 0; }
.step.done { opacity: .55; }
.step h3 { margin: 0 0 8px; font-size: 1.2rem; display: flex; gap: 14px; align-items: flex-start; }
.num { flex: none; background: var(--crimson); color: #fff; border-radius: 50%; width: 2.1em; height: 2.1em; display: inline-flex; align-items: center; justify-content: center; font-size: .9em; }
.step p, .step li { margin: 6px 0; }
.step ol, .step ul { padding-left: 1.3em; margin: 6px 0; }
.btn-name { font-weight: 700; background: #efe7d6; border: 1px solid var(--line); border-radius: 6px; padding: 0 .35em; white-space: nowrap; }
.file { font-family: ui-monospace, Menlo, Consolas, monospace; font-size: .85em; background: #efe7d6; padding: 0 .3em; border-radius: 5px; word-break: break-all; }
.paste { margin: 12px 0; }
.paste .label { font-weight: 700; font-size: .85rem; color: var(--muted); text-transform: uppercase; letter-spacing: .06em; }
.paste pre { white-space: pre-wrap; word-wrap: break-word; background: #fffdf8; border: 2px dashed var(--line); border-radius: 12px; padding: 14px; margin: 6px 0; font-family: inherit; font-size: .95rem; max-height: 340px; overflow: auto; }
button.copy { font-size: 1rem; font-weight: 700; background: var(--crimson); color: #fff; border: 0; border-radius: 12px; padding: 12px 22px; cursor: pointer; min-height: 52px; }
button.copy.ok { background: #1d6b35; }
.tip { background: #fff4d6; border-left: 6px solid #e0a800; border-radius: 10px; padding: 10px 14px; margin: 10px 0; font-size: .95rem; }
.check { display: flex; gap: 12px; align-items: center; margin-top: 12px; padding-top: 10px; border-top: 1px solid var(--line); font-weight: 700; cursor: pointer; }
.check input { width: 30px; height: 30px; accent-color: #1d6b35; }
.files { width: 100%; border-collapse: collapse; margin: 8px 0; font-size: .95rem; }
.files td { border-bottom: 1px solid var(--line); padding: 8px 6px; vertical-align: top; }
.progress { position: sticky; top: 0; background: var(--paper); padding: 10px 0; border-bottom: 2px solid var(--line); font-weight: 700; z-index: 2; }
"""

JS = """
const KEY = 'dy-guide-' + document.body.dataset.ep;
let state = {};
try { state = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
function refresh() {
  const boxes = [...document.querySelectorAll('.check input')];
  boxes.forEach(b => b.closest('.step').classList.toggle('done', b.checked));
  const n = boxes.filter(b => b.checked).length;
  document.getElementById('prog').textContent = n + ' of ' + boxes.length + ' steps done';
}
document.querySelectorAll('.check input').forEach(b => {
  b.checked = !!state[b.id];
  b.addEventListener('change', () => { state[b.id] = b.checked; save(); refresh(); });
});
refresh();
function fallbackCopy(text) {
  const t = document.createElement('textarea'); t.value = text; document.body.appendChild(t);
  t.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (e) {} t.remove(); return ok;
}
document.querySelectorAll('button.copy').forEach(btn => btn.addEventListener('click', async () => {
  const text = document.getElementById(btn.dataset.target).innerText;
  let ok = false;
  try { await navigator.clipboard.writeText(text); ok = true; } catch (e) { ok = fallbackCopy(text); }
  const old = btn.textContent; btn.textContent = ok ? 'Copied ✓  now paste it' : 'Select the text and copy it';
  btn.classList.toggle('ok', ok); setTimeout(() => { btn.textContent = old; btn.classList.remove('ok'); }, 2600);
}));
"""


class Page:
    def __init__(self):
        self.parts, self.n, self.ids = [], 0, 0

    def add(self, h):
        self.parts.append(h)

    def paste(self, label, text):
        self.ids += 1
        pid = f"p{self.ids}"
        return (f'<div class="paste"><div class="label">{html.escape(label)}</div>'
                f'<pre id="{pid}">{html.escape(text)}</pre>'
                f'<button class="copy" data-target="{pid}">Copy {html.escape(label.lower())}</button></div>')

    def step(self, title, body, sid=None):
        self.n += 1
        sid = sid or f"s{self.n}"
        self.add(f'<section class="step"><h3><span class="num">{self.n}</span><span>{title}</span></h3>{body}'
                 f'<label class="check"><input type="checkbox" id="{sid}"> Done</label></section>')


def B(x):
    return f'<span class="btn-name">{html.escape(x)}</span>'


def F(x):
    return f'<span class="file">{html.escape(x)}</span>'


def build_html(d):
    ep = d["episode"]
    s = f"dangerously-yours-ep{ep}"
    pub = when(d["schedule_brisbane"])
    us = _us_eastern(pub)
    P = Page()
    P.add(f'<p class="brand">DANGEROUSLY YOURS · EPISODE {ep}</p><h1>Upload guide</h1>'
          f'<p class="sub">{html.escape(d["title"])}</p>'
          f'<div class="progress" id="prog"></div>'
          f'<div class="when">The episode goes live <b>{fmt_full(pub)}</b>.<br>'
          f'That is {us:%A} {fmt_time(us)} in New York, when the US evening audience is settling in with a story.</div>'
          '<p>Work through the steps in order. Each has a <b>Copy</b> button: press it, then click into the YouTube box and paste '
          '(<b>Ctrl+V</b> on Windows, <b>⌘+V</b> on Mac, or press-and-hold → Paste on a phone). Tick <b>Done</b> as you go; '
          'this page remembers your ticks. Button names are shown like this: ' + B("NEXT") + '. YouTube changes its wording '
          'now and then, so if a button is named slightly differently, look for the closest match.</p>')

    P.add('<h2>Part 1 · Get ready</h2>')
    P.step("Use a computer and unzip the package",
           f"<p>YouTube Studio's upload screen is much easier on a computer than a phone.</p>"
           f"<p>Unzip {F(s + '-package.zip')} (double-click it on Mac; on Windows right-click → <b>Extract All</b>). "
           f"You'll get a folder with these files:</p>"
           f'<table class="files"><tr><td>{F(s + ".mp4")}</td><td>the episode</td></tr>'
           f'<tr><td>{F(s + "-thumbnail.jpg")}</td><td>the thumbnail</td></tr>'
           f'<tr><td>{F(s + "-captions.srt")}</td><td>the subtitles</td></tr>'
           f'<tr><td>{F("shorts/")}</td><td>the 3 Shorts</td></tr>'
           f'<tr><td>{F(s + "-upload-guide.html")}</td><td>this guide</td></tr></table>')
    P.step("Open YouTube Studio on the right channel",
           f"<ol><li>Go to <b>studio.youtube.com</b>.</li>"
           f"<li>Look at the round picture in the <b>top-right corner</b>. It must be the <b>crimson heart</b> (Dangerously Yours).</li>"
           f"<li>If it's NASHVAR instead: click the round picture → {B('Switch account')} → choose <b>Dangerously Yours</b>.</li></ol>")

    P.add(f'<h2>Part 2 · Upload and schedule the episode</h2><p class="sub">About 10 minutes. Do this any time before {fmt_full(pub)}.</p>')
    P.step("Start the upload",
           f"<ol><li>Click {B('CREATE')} in the top-right corner (a camera icon with a +).</li>"
           f"<li>Click {B('Upload videos')}, then {B('SELECT FILES')}.</li>"
           f"<li>Choose {F(s + '.mp4')} from the unzipped folder.</li></ol>"
           f'<div class="tip">The file uploads while you fill in the next steps. Keep this browser tab open until the end.</div>')
    P.step("Title",
           f"<p>Click into the <b>Title</b> box. It already contains the file name: select it all and delete it. Then paste:</p>"
           + P.paste("Title", d["title"]))
    P.step("Description", "<p>Click into the <b>Description</b> box and paste:</p>" + P.paste("Description", d["description"]))
    P.step("Thumbnail",
           f"<p>Under <b>Thumbnail</b>, click {B('Upload file')} and choose {F(s + '-thumbnail.jpg')}.</p>"
           f'<div class="tip">If it\'s greyed out or asks you to verify: the channel needs phone verification first. Open '
           f'<b>youtube.com/verify</b> in a new tab, verify, then come back and try again.</div>')
    P.step("Playlist",
           f"<ol><li>Under <b>Playlists</b>, click {B('Select')}.</li>"
           f"<li><b>First episode only:</b> click {B('New playlist')}, paste the name below, set visibility to <b>Public</b>, click {B('Create')}.</li>"
           f"<li>Tick the playlist, then click {B('Done')}.</li></ol>"
           + P.paste("Playlist name", "Dangerously Yours: What If Your Crush Was…"))
    P.step("Audience",
           f"<ol><li>Under <b>Audience</b>, choose <b>No, it's not made for kids</b> (it may already be selected).</li>"
           f"<li>Leave <b>Age restriction</b> on <b>No</b>.</li></ol>")
    P.step("Tags and settings",
           f"<ol><li>Scroll down and click {B('SHOW MORE')}.</li>"
           f"<li>Find the <b>Tags</b> box, click into it and paste:</li></ol>" + P.paste("Tags", d["tags"]) +
           f"<p>While you're in this section, check these say:</p><ul><li><b>Altered content:</b> No</li>"
           f"<li><b>Language:</b> English</li><li><b>Category:</b> Film &amp; Animation</li>"
           f"<li><b>Comments:</b> On, Hold potentially inappropriate comments for review</li></ul>"
           f'<div class="tip">If you set your channel\'s upload defaults, these are already right. Just glance at them.</div>'
           f"<p>Click {B('NEXT')} (bottom right).</p>")
    P.step("Subtitles",
           f"<p>You're now on the <b>Video elements</b> page.</p><ol>"
           f"<li>Next to <b>Add subtitles</b>, click {B('ADD')}.</li>"
           f"<li>Choose {B('Upload file')}, then <b>With timing</b>, then {B('CONTINUE')}.</li>"
           f"<li>Choose {F(s + '-captions.srt')}, then click {B('DONE')} (or {B('SAVE')}).</li></ol>")
    endscreen_first = ep == 1
    P.step("End screen (the clickable boxes in the last 15 seconds)",
           (f"<ol><li>Next to <b>Add an end screen</b>, click {B('ADD')}.</li>"
            f"<li>Pick the template with <b>1 video and 1 subscribe</b> (a rectangle and a circle).</li>"
            f"<li>In the preview you'll see our end screen: an empty box on the left and a circle on the right. "
            f"<b>Drag the rectangle</b> onto our left box and <b>the circle</b> onto our circle.</li>"
            f"<li>Click the rectangle and choose <b>Best for viewer</b>.</li>"
            f"<li>Click {B('SAVE')}. They show automatically from {d['end_screen_from']} to the end.</li></ol>")
           if endscreen_first else
           (f"<ol><li>Next to <b>Add an end screen</b>, click {B('IMPORT FROM VIDEO')}.</li>"
            f"<li>Choose the previous episode. Its layout lines up with this episode's end screen.</li>"
            f"<li>Click {B('SAVE')}.</li></ol>"))
    P.step("Checks",
           f"<p>Click {B('NEXT')}. On <b>Checks</b>, wait for <b>No issues found</b> (the copyright check can take a few minutes, "
           f"and you can carry on while it runs). Click {B('NEXT')}.</p>")
    P.step("Schedule it",
           f"<ol><li>On <b>Visibility</b>, choose <b>Schedule</b> (not Save or Publish).</li>"
           f"<li>Set the date to <b>{fmt_day(pub)}</b> and the time to <b>{fmt_time(pub)}</b>.</li>"
           f"<li>Check the time zone says <b>Brisbane</b> (GMT+10). If it doesn't, click it and choose Brisbane.</li>"
           f"<li>Click {B('SCHEDULE')}.</li></ol>"
           f'<div class="tip">To check it worked: in Studio click <b>Content</b> on the left. The episode shows as <b>Scheduled</b>.</div>')

    P.add(f'<h2>Part 3 · When it goes live</h2><p class="sub">{fmt_full(pub)}</p>')
    P.step("Post and pin the comment",
           f"<ol><li>Open the video on YouTube (in Studio: <b>Content</b> → click the video → copy the <b>Video link</b> and open it).</li>"
           f"<li>Scroll down to the comments, click <b>Add a comment</b>, paste, then click {B('Comment')}.</li>"
           f"<li>Click the <b>⋮</b> (three dots) next to your comment → {B('Pin')} → {B('Pin')}.</li></ol>"
           + P.paste("Pinned comment", d["pinned_comment"]) +
           '<div class="tip">Replying to comments in the first hour helps YouTube show the video to more people.</div>')

    P.add('<h2>Part 4 · The Shorts</h2><p class="sub">Do these after the episode is live, so each Short can link to it. '
          'You can upload and schedule all three in one sitting.</p>')
    for i, sh in enumerate(d["shorts"], 1):
        t = when(sh["schedule_brisbane"])
        P.step(f"Short {i}: “{html.escape(sh['name'])}” ({sh['length']})",
               f"<p>{html.escape(sh['about'])}. Goes live <b>{fmt_full(t)}</b>.</p><ol>"
               f"<li>{B('CREATE')} → {B('Upload videos')} → choose {F('shorts/' + sh['file'])}. "
               f"YouTube sees it's vertical and makes it a Short automatically.</li>"
               f"<li>Replace the title with:</li></ol>" + P.paste(f"Short {i} title", sh["title"]) +
               "<ol start=\"3\"><li>Paste the description:</li></ol>" + P.paste(f"Short {i} description", sh["description"]) +
               f"<ol start=\"4\"><li>No thumbnail needed (Shorts use a frame from the video).</li>"
               f"<li>Audience: <b>No, it's not made for kids</b>.</li>"
               f"<li>Find <b>Related video</b> (on the same Details page) → click it → choose <b>the full episode</b>. "
               f"This puts a link to the episode on the Short.</li>"
               f"<li>Click {B('NEXT')} → {B('NEXT')} → {B('NEXT')}.</li>"
               f"<li>Choose <b>Schedule</b>: <b>{fmt_day(t)}</b> at <b>{fmt_time(t)}</b> (Brisbane) → {B('SCHEDULE')}.</li>"
               f"<li>When it's live, post and pin the same comment as the episode.</li></ol>", sid=f"short{i}")

    P.add('<h2>You\'re done</h2><p>Check Studio → <b>Content</b>: the episode and the Shorts should all show as '
          '<b>Scheduled</b> (or Public once their time has passed).</p>')
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Dangerously Yours ep {ep}: upload guide</title><style>{CSS}</style></head>'
            f'<body data-ep="{ep}"><main>{"".join(P.parts)}</main><script>{JS}</script></body></html>')


def build(n, root="."):
    s = f"dangerously-yours-ep{n}"
    d = json.load(open(os.path.join(root, f"{s}-publish.json")))
    html_path = os.path.join(root, f"{s}-upload-guide.html")
    txt_path = os.path.join(root, f"{s}-description.txt")
    open(html_path, "w").write(build_html(d))
    open(txt_path, "w").write(description_txt(d))
    return html_path, txt_path
