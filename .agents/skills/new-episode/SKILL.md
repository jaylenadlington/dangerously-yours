---
name: new-episode
description: Produce the next Dangerously Yours episode end to end (concept, script, voiceover, plan, images, storyboard, render, quality check, YouTube upload pack, thumbnail, captions, Shorts), stopping for the user's approval at every creative checkpoint. Use when the user types /new-episode, asks for "the next episode", or wants to resume an episode in progress.
---

# /new-episode: the Dangerously Yours studio

You run the whole production. The user only reviews creative work at the **checkpoints** (🛑) and says yes, or what to change. Everything technical between checkpoints is yours: do it, check it, fix it, and never hand the user a problem you could have caught.

## Before anything else
1. Read `CLAUDE.md`, `dangerously-yours.md` (style: **never change it**), `dangerously-yours-production.md` (goals, budget, YouTube safety), `dangerously-yours-script-rules.md`, `dangerously-yours-series-plan.md` and `dangerously-yours-library.md`.
2. **Resume, don't restart.** If `dangerously-yours-epN-status.md` exists with unticked stages, continue from the first unticked stage. Otherwise the new episode is the next number, and its default concept is that row of the season table in the series plan.
3. Check credits: ElevenLabs `account_get_usage`, vidIQ `vidiq_balance`. A lean episode needs about 15,000–18,000 ElevenLabs credits plus about 7,000 for the voiceover. If the balance can't cover it, say so at checkpoint 1.

All technical steps go through `python3 dangerously-yours-tools/studio.py <command> N` (run with `--help` to list commands). Tick each stage in the status file the moment the user approves it, and log the credits each stage used.

## Stages

### 1. Concept 🛑
- Pull the episode's title and keywords from the season table, then check them with vidIQ `vidiq_keyword_research` (about 5 credits a term; keep it to 1–3 terms).
- **Keyword bar: the episode's main search phrase (its theme) must score an overall 70 or higher** in `vidiq_keyword_research`, checked live, because scores move. Report each term's searches, competition and overall score in the concept.
  - If the planned phrase scores under 70, don't use it as is: research 2–3 close variants or a different scenario phrase, and propose the best one that scores 70+. The creature can stay; the phrase it's paired with changes.
  - Secondary keywords (the creature, e.g. "demon romance") may score lower, but say so.
  - If nothing reaches 70 within about 30 vidIQ credits, show the user the best options found and let them decide.
- Propose a one-screen concept: title, the creature, the setting, the "you" situation, the hook in the first 15 seconds, the escalation, the twist, the ending, and why it's **genuinely different** from every earlier episode (the inauthentic-content rule): a new setting, a new creature mechanic and a new twist.
- **Pick the setting from the rotation** in `dangerously-yours-production.md` ("Settings rotation and the shared world"): never the previous episode's setting, and a returning setting must look different (season, weather, time of day, room). Say which establishing shots come from the library; everything else is new. Every story is set in Vesper County.
- Add a budget forecast: credits per stage and what the library already covers.
- **Stop for approval.** Then run `studio.py new N "Title"` and write the approved concept into the status file.

### 2. Script 🛑
- Write it to `dangerously-yours-script-rules.md`: **at least 8:00 of narration: about 1,300–1,350 words** (Rosie reads about 153 words a minute; episode 2 was 1,151 words for 7:31, which was too short), narrator words only, second person. Everyone is an adult, the spice stays implied, and the heroine's face is never described as seen in full.
- **Fact-check** every real-world fact (web search) and list the sources at checkpoint.
- Save it as `dangerously-yours-epN-script.md`, then show it in full. **Stop for approval.**

### 3. Voiceover 🛑
- Write `dangerously-yours-epN-voiceover-text.txt`: the script plus Eleven v4 delivery tags (`[softly]`, `[whispers]`, etc.), used sparingly.
- Voice: **Rosie** (`V1sMnmZsNBJuEOA7aVqB`), model `eleven_v4`, `generations_count: 1`. Requests must be under 5,000 characters, so split at a natural paragraph break. Run `estimate_only` first and quote the cost.
- Create the ElevenLabs flow `Dangerously Yours - Ep N` (`creative_create_flow`) and use it for every generation in this episode.
- Generate **once** (never re-call to retry). Poll `creative_get_flow_run_status`, then download the parts into `dangerously-yours-epN-audio-parts/`.
- Run `studio.py voice N part1.mp3 part2.mp3`: each part is levelled to −16 LUFS and joined with 1.2 s gaps.
- Send `dangerously-yours-epN-voiceover.mp3` with `SendUserFile`. **Stop for approval.** A redo costs credits, so ask first.

### 4. Scene plan 🛑
- Run `studio.py align N` (whisperX plus forced alignment, about 3 minutes). Check the sentence and word counts match the script.
- Write `dangerously-yours-tools/epN_plan.py` (the template is already there; `ep1_plan.py` is the full worked example):
  - A new panel on every line, cut on the first word, with extra cut-ins on key words. Sound effects land on the word they belong to, and so does an effect (frost, vignette, lights dying…).
  - **Budget: about 40 new images.** Get the variety from framings (`close:x,y`, insets, wide, split panels), code graphics (clocks, ledgers, numbers, titles) and library images (`img("ep1/N15")` with status `"library"`). Reuse sounds from the library; plan no more than 3–5 new ones (add an `alias` to reuse an existing sound).
  - Lettering (room numbers, signs) is never asked of the image model; it goes in `plates`.
- Run `studio.py plan N`. It writes `dangerously-yours-epN-plan.md` with the credit estimate, missing files and the list of images to generate, and registers the episode in Remotion.
- Send the plan .md and summarise it: line count, new images versus reused, new sounds, credit estimate, and the effects and moments to look out for. **Stop for approval.**

### 5. Character reference 🛑
- In the episode flow, attach the standing references with `creative_attach_reference_file`:
  - Heroine: `https://ai-thumbnails.s3.amazonaws.com/editor/624d39de-5cb9-4e96-9c08-508475858c75/ee1fedbb-f34f-4199-8b5a-7b7813582fa7.jpeg` (name "REF heroine")
  - Style: `https://ai-thumbnails.s3.amazonaws.com/editor/624d39de-5cb9-4e96-9c08-508475858c75/ea29687e-1099-49a7-944f-1d0878d79ae8.jpeg` (name "REF style")
  - If a URL has expired, upload `public/dangerously-yours-ep1/img/E3.jpg` (heroine) or `E1.jpg` (style) with the asset-upload tools.
- Generate **this episode's crush** once, connected to the style reference: full figure, face partly in shadow, clearly adult, one crimson detail, no text. Show it and **stop for approval**. Then pin the approved generation with `creative_add_flow_asset_node` and call it "REF HIM".

### 6. Images 🛑
- For each image the plan lists to generate, use `creative_generate_in_flow` with `node_type: "image-generation"`, `model_id: "gpt-image-2.6-sunburst"` and `generations_count: 1`. Set `connect_from` to the reference nodes named in its refs: HER means the heroine node, HIM means the crush node, and none means the style node. Prompt:
  > Black and white ink noir comic panel, bold brush inks, heavy black shadows, halftone dot shading and cross-hatching, high contrast, the only colour is a single small accent of deep crimson red. Graphic novel style, 16:9, no text, no letters, no numbers, no speech bubbles. Use the reference image only to match [the woman's / the man's] appearance ([description]) and the ink drawing style; draw a completely new scene. SCENE: [prompt], [the crimson accent].
- For the heroine, write "seen from behind", "three-quarter back view" or "face in shadow" **into every prompt**.
- Log each `ID session_id` line in `dangerously-yours-tools/epN_jobs.txt` as you go (sounds as `sfx:name`).
- Generate the new sounds with `node_type: "sfx"` and `model_id: "eleven_text_to_sound_v3"`, one take each. They go into the shared library.
- Poll the run status. Large results are saved to a file, so pass that file to `studio.py fetch N <file>`. Repeat until everything is downloaded. A failed generation counts as a miss: report it, and don't silently regenerate.
- Run `studio.py plan N` again (it should report no missing files), then `studio.py sheet N`.
- **Review every sheet yourself before the user sees it:**
  - the heroine's full face showing (fix with a `close:x,y` crop that hides it)
  - text or numbers in an image (cover them with a plate or crop them out)
  - more than one crimson element
  - anyone who could read as under 18
  - a crush who doesn't match his reference
  - Fix what can be fixed in the plan. Anything that needs a new generation goes on a list for the user, with its cost.
- Send the sheets with the redo list. **Stop for approval.** Regenerate only what the user agrees to, one take each.

### 7. Storyboard 🛑
- Run `studio.py storyboard N`: one still per line, about 3 minutes.
- **Check every sheet yourself:**
  - captions covering a face or key detail
  - insets landing on top of the subject
  - wrong text or numbers
  - plates out of position
  - a line whose picture doesn't match the words
  - Fix these in `epN_plan.py` (framings, layouts, plates), re-run `plan` and `storyboard`, and repeat until clean.
- Send the sheets. **Stop for approval.** This is the user's last cheap moment to change visuals.

### 8. Render and quality check 🛑
- Run `studio.py render N` with `run_in_background: true` and `timeout: 7200000` (about 40 min). It runs the pre-flight check first.
- When it finishes, run `studio.py qc N`. It scans for the Chromium tiling glitch, patches and rescans until clean, checks loudness, makes the 720p preview and scans that too. The output must say "QC passed".
- Spot-check about 10 frames of the preview yourself.
- Send the preview (`SendUserFile`; the 1080p master is too big to send). Remotion Studio only runs inside the cloud machine, so mention it only if asked. **Stop for approval.**
- If the user spots something, fix it in the plan, then re-render or patch just that section, and rerun `qc`.

### 9. YouTube upload pack 🛑
Write `dangerously-yours-epN-publish.json` (copy `dangerously-yours-ep1-publish.json`'s shape) and run `studio.py guide N`. That builds `dangerously-yours-epN-upload-guide.html`, the user's step-by-step guide, plus a plain-text copy file.
- **The user is new to YouTube Studio.** The guide must stay beginner-clear, with large text, numbered click-by-click steps, a Copy button per paste box and tick-boxes. Change the template in `dangerously-yours-tools/guide.py`, never hand-write a pack.
- **Times are always Brisbane time** (AEST, UTC+10, no daylight saving): `schedule_brisbane` fields like `2026-12-04T10:00`. The default slot is Thursday 7 pm US Eastern, which is **Friday 10:00 am Brisbane** while the US is on standard time (Nov–Mar) and **9:00 am** while it's on daylight time (Mar–Nov). The guide prints the matching New York time.
- Shorts go live 1, 3 and 5 days after the episode, at the same Brisbane time.
- **Title:** the series formula first. Score it and 2 backups with `vidiq_score_title` (5 credits each), and keep the best at 90 or above.
- **Description:** the first two lines are the hook (they show above "more"). Then the chapters, a "real folklore in this story" section with the fact-checked facts from stage 2, a subscribe line, "This is a work of fiction. All characters are adults.", and 3 hashtags (the first 3 show above the title).
- **Chapters:** taken from the plan's story sections. They start at 0:00, there are at least 3, each is at least 10 s long, and the names avoid spoilers.
- **Tags:** at most 500 characters. Base them on one `vidiq_keyword_research` call (5 credits) and the season plan's keywords. Never use "smut" or "erotic".
- **Captions:** `studio.py captions N` writes `dangerously-yours-epN-captions.srt` from the exact script timings.
- **Thumbnail:**
  - Generate one ink-noir image (one take, about 340 credits) with the HER and HIM references. The subjects go on one half and the other half stays dark for text; the heroine's face is hidden; danger next to intimacy; one crimson element. Save it as `public/dangerously-yours-epN/img/T01.png` and log it in the jobs file.
  - Write `src/dangerously-yours/epN/thumbnail.json` with 3–5 words that add to the title rather than repeat it, then run `studio.py thumbnail N`.
  - Check it at phone size (about 246×138) and make sure no text touches the subject.
- **Settings:** not made for kids · no age restriction · altered content No (stylised art) · Film & Animation · English with captions · comments held for review · Shorts remixing allowed · playlist "Dangerously Yours: What If Your Crush Was…".
- **End screen:** every episode ends with a 15 s hold (the `endscreen` setting: seconds plus the closing question). The pack says where to place the video and subscribe elements.
- **Pinned comment:** the closing question, as a YES/NO, plus a tease of the next crush.
- **Schedule:** Thursday or Friday at 7 pm US Eastern until Analytics shows the real best time.
- Send the thumbnail, the captions and the upload guide (.html). **Stop for approval.**

### 10. Shorts 🛑
- Pick 3 moments of **20–35 s** each (Shorts of 45–55 s lost most viewers before halfway; the 33 s one held 90%). Each must open on its strongest image or line, not on set-up, and end on a cliffhanger or punchline. The three should show different sides of the story (the hook, the banter or rules, the spicy moment). **Never spoil the twist.**
- Every Short gets a **hook title**: 2 short lines, at most about 6 words each, shown big at the top from the first frame. It says the danger plainly ("I only THOUGHT it. / He answered."). The last line is drawn in crimson.
- The engine draws Shorts full-screen: every panel is a tall crop of the art (no black bars), insets and graphics sit as cards in the upper middle, and captions sit in the lower third, clear of YouTube's buttons. Don't change this layout: the letterboxed version was swiped away by 77–84% of viewers.
- For each one, run `studio.py short N NAME FIRST LAST "The full story is on the channel." "Hook line one / hook line two"`, using beat numbers from the plan .md minus 1. Render stills to check the 9:16 layout, then run `studio.py render-short N NAME` (render plus QC, a few minutes each).
- Add each Short's title (with `#shorts`; score it with `vidiq_score_title type=short`), description with hashtags and `schedule_brisbane` to the `shorts` list in the publish JSON, then re-run `studio.py guide N`.
- Send the 3 Shorts. **Stop for approval.**
- **Uploading:** the user uploads in YouTube Studio themselves; vidIQ is connected to another channel (NASHVAR), so never upload or schedule through vidIQ unless the user says Dangerously Yours has been connected (check with `vidiq_user_channels`). The upload guide must therefore be complete enough for a first-timer.

### 11. Wrap up
- Update the "Used in" column of the settings rotation table in `dangerously-yours-production.md`.
- Tick every stage and log the credits in the status file.
- Run `studio.py library` so the next episode can reuse this one's images.
- If there are 4–6 finished episodes since the last compilation, offer one: `studio.py compile NAME N1 N2 …`.
- **Download package:** run `studio.py package N`. It builds `dangerously-yours-epN-package.zip`, one file holding:
  - the 1080p master, thumbnail and captions
  - `dangerously-yours-epN-upload-guide.html` and `dangerously-yours-epN-description.txt` (rebuilt from the publish JSON automatically)
  - the 3 Shorts
- Commit everything and push to `origin main` (GitHub: jaylenadlington/dangerously-yours).
  - The zip is tracked by Git LFS and is the **only** stored copy of the videos: master and Shorts folders are git-ignored, so videos are never stored twice. `.lfsconfig` keeps the zip out of normal clones.
  - Give the user the single link: `https://github.com/jaylenadlington/dangerously-yours/blob/main/dangerously-yours-epN-package.zip`.
  - If the push is refused for lack of LFS storage, tell the user; don't delete anything to make room.

## Rules that never bend
- One take per generation, and never re-call a generation to retry. Quote costs before anything big.
- The ink-noir style in `dangerously-yours.md` never changes.
- Every story is genuinely new. Reused art and sound support a story; they never replace one.
- Titles and thumbnails are suggestive, not sexual. Everyone is an adult, and the heroine's face is never shown in full.
- Name files `dangerously-yours-epN-…`.
- Keep the user's personal details out of every external request.
