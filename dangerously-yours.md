# Dangerously Yours: video style rules

Every episode uses the **ink-noir motion comic** style. The reference implementation is `src/dangerously-yours/ep1-tests/InkNoirComic.tsx`; copy its values, don't reinvent them.

## Format
- 1920×1080, 30 fps, MP4. Built in Remotion.
- Script rules: `dangerously-yours-script-rules.md`. Voiceover: Rosie on Eleven v4.

## Animation style
- Every shot is a **comic panel** of a black-and-white ink illustration, slammed onto a near-black page.
- Images: generated, black-and-white ink with bold brushwork, heavy shadows, halftone dots and cross-hatching, in a graphic-novel look. **No text, numbers or speech bubbles inside the image.** Any lettering we need (a room number, a name) is added in code.
- Prompt base: *"Black and white ink noir comic panel, bold brush inks, heavy black shadows, halftone dot shading and cross-hatching, high contrast, the only colour is a single accent of deep crimson red [on X]. Graphic novel style, no text, no speech bubbles."*
- Never use flat cartoon figures, anime, or photo-realistic images.

## Characters
Name them the same way in every prompt:
- **"You" (the heroine):** a woman in her late twenties with dark wavy hair in a loose bun, in a wool cardigan or coat. Always seen from behind, from a three-quarter back view, or with her face in shadow. **Never show her full face**, so the viewer can picture themselves.
- **The crush (this episode: Silas):** a tall, pale man with long dark hair and a long black coat, his face mostly in shadow. Show the full face only at the reveal. Hint that he isn't human with one detail (eyes, frost, a shadow that doesn't match), never gore.
- Everyone is clearly an adult. No school settings.
- From episode 2 on, pass the previous character image as a reference image to keep faces and clothes consistent.

## Colours
| Use | Colour |
|---|---|
| Page and ink | `#0b0b0b` |
| Paper, borders and caption boxes | cream `#f1e8d2` / `#efe8d2` |
| The single accent | crimson `#b3121d` |

- **One crimson element per panel at most:** the thing the viewer should notice (a window, lamp, tag, door number, eyes).
- Everything else stays black, white and grey. No other colours.

## Text
- Narration appears in **cream caption boxes**: a 5 px black border, an 8 px hard black shadow and a 1° tilt. A box sits in a top corner and alternates left and right between panels.
- Font: **Special Elite** (a typewriter face), 46 px, black.
- **Each word is typed letter by letter as it's spoken**, timed to the voiceover word timings (whisperX, using the script's spelling).
- One caption box per panel, containing that panel's narration only.
- Key words (numbers, names, the one thing that matters) are crimson and bold, at one to three per panel.
- No other on-screen text, except lettering drawn into the scene in code (like "9").

## Movement
- **Panel entrance:** the panel slams in over 0.2 s, from 1.35× scale and a ±6° tilt down to its resting size and angle.
- **Impact:** a white flash fading over 3 frames, then a 14 px screen shake fading over 0.22 s.
- **Inside the panel:** a slow push-in from 1.03× to 1.13× across the shot. Nothing else moves except the effects below.
- **Panel stack:** old panels stay underneath, rotated −2.5° to +2.5° at varied sizes, and darken to 35% brightness when covered. Keep **at most two** panels underneath (more causes rendering glitches), and never use CSS blur or filters on panels.
- **Effects:**
  - white ink snow streaks, outdoors only
  - a crimson vignette bleeding in at reveals and horror beats
  - a constant halftone dot overlay over the whole frame (9 px grid, 18% opacity)
- Panel look: a 10 px black border, a 5 px cream outline and an 18/22 px hard drop shadow.

## Pacing
- **One panel per narration beat:** a sentence, or the clause that carries the new image.
- Panels last 2–4 seconds, about 15–25 per minute. Cut on the first word of the new beat.
- Use a wide letterbox panel (about 1840×580) for scale and isolation shots, a tall panel for close-ups and objects, and a full-page panel for reveals.
- Slow down at the climax and twist: longer panels and the crimson vignette. Speed up in the escalation rounds.

## Sound
- **Voiceover** at about −16 LUFS, peaks at −1.5 dB. It's always the loudest thing.
- **Ambience bed** under everything, matched to the location (e.g. blizzard). Louder outdoors (around 0.28), muffled indoors (around 0.1), fading in and out at the start and end.
- **Event effects** land on what is *said or shown* (a bell on "front desk", a clang on "closed"), at volumes of 0.3–0.55, starting about 0.1 s before the word.
- **Panel slam** on every cut (volume 0.42, 0.12 s before the cut). It's the series' signature sound.
- **Reveals** get a low drone or creak sting.
- Generate effects with ElevenLabs Sound Effects v3, **one take each**, and reuse a library across episodes.
- No music under narration for now.

## Checks before delivering
- Watch frames from every panel. Look for text or numbers in images that contradict the script (episode 1's door said "7", not "9"), and fix them with a code overlay.
- Check that captions match the script exactly, including whispered lines whisperX missed.
- Check that the spice stays implied and everyone reads as an adult.
- Name files `dangerously-yours-epX-…`.

## Render and quality check (every episode, in this order)
Production goals, cadence and budget rules are in `dangerously-yours-production.md`. The whole pipeline, with its approval checkpoints, is the `/new-episode` command (`.claude/skills/new-episode/SKILL.md`); every technical step is a `studio.py` command.

1. **Pre-flight, before rendering:** `python3 dangerously-yours-tools/studio.py preflight N` (`render` runs it automatically). Every image and sound the plan uses must exist. Prefer reusing a library sound (an `alias` in the plan's sound settings, e.g. `paper-slide → page-turn`) over generating a new one.
2. **Storyboard before the long render:** `studio.py storyboard N` renders one still per line. Check every sheet for captions covering faces, insets landing on subjects, wrong text and mismatched pictures, and fix them in the plan first. Judge caption text at full size (`studio.py stills N t1,t2`), because sheet labels can hide it.
3. **Render** in the background (about 40 min for 8 min): `studio.py render N`.
4. **Quality check, always:** `studio.py qc N`. Chromium randomly captures the odd frame as a 3×3 grid of small copies, which shows up as a one-frame flash (Ep 1 had 9 of these in 14,652 frames). Re-rendering just moves them somewhere else, so `qc`:
   - scans every frame for the grid signature (glitch frames score under 0.15, normal frames over 0.9; **a brightness check isn't enough**, because it misses glitches inside slam flashes)
   - renders a clean still for each bad frame and overlays it in one pass
   - rescans until the result is clean
   - checks loudness (about −14 to −16 LUFS integrated, no clipping)
   - makes the 720p preview and scans that too
5. **Deliver:** the 1080p master is about 500 MB, too big to send in chat. Send the 720p preview (about 100 MB).

**Remotion Studio** dies at the 2-hour background-task limit, so restart it when the user wants to watch. Its link only works inside the cloud machine; the preview MP4 is what the user actually watches.
