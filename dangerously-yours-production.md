# Dangerously Yours: production goals and rules

How we plan, budget and publish. **The look never changes:** every video follows the ink-noir rules in `dangerously-yours.md`. This file is about doing it sustainably and staying monetisable.

## Goals
- **Monetisation first.** YouTube's Partner Programme needs **1,000 subscribers and 4,000 watch hours** in 12 months. That's about **30,000 full views** of 8-minute episodes, which is very doable in a few months at 3 a week.
- **Long term ($500 a day ≈ $15k a month):** at vidIQ's estimate of about $0.85–$2.30 earned per 1,000 views (midpoint about $1.40) for long-form US entertainment, that needs about **10M views a month** (6.6M–17.5M). That takes break-out hits plus a deep back catalogue, not just more uploads. Judge progress on click-through and retention per episode, not upload count.

## Cadence
- **3 episodes a week** (about 8 minutes each) **plus 1 compilation a week.**
- **Compilations:** 4–6 episodes stitched together, **30–60 minutes**. This is the length that wins in this niche (the outlier median was about 31 min), and longer videos carry more mid-roll ads, so they earn more per view.
- **Shorts:** cut 2–3 vertical clips from every episode for discovery. They cost no credits.

## Channel-safety rules (non-negotiable)
- **YouTube's "inauthentic content" rule** demonetises mass-produced, repetitive AI channels. Every episode needs a **genuinely different story and script**: a new crush, setting, twist and ending. Never publish near-copies, re-skins or template stories with swapped names. Reused art and sound must support a new story, never replace one.
- **Sexual themes get limited ads.** Titles and thumbnails stay **suggestive, not sexual**: danger plus intimacy (a hand on a wrist, a bite mark, a look), never nudity, explicit wording or sexual poses. The spice stays implied, and everyone is an adult.
- **Keyword bar:** every episode's main search phrase (its theme) scores an **overall 70+** in vidIQ keyword research, checked live at the concept stage. Under 70, find a better phrase before writing anything.
- Keep following `dangerously-yours-script-rules.md` and fact-check every real fact.

## Settings rotation and the shared world
Every story happens somewhere in **Vesper County**, one fictional county that runs from snowy mountains to a foggy coast. Viewers start to recognise its places, which builds loyalty and lets us hide easter eggs (a Room 9 key, a red On Air light) for regular viewers. Never name a real town.

| # | Setting | Where in Vesper County | Feel | Used in |
|---|---|---|---|---|
| 1 | The Larkspur Inn | The mountain pass | Isolation, winter, candlelight | Episode 1 |
| 2 | The Marlow building | Vesper City | Heat, neon, rooftops | Episode 2 |
| 3 | The Gull Point Sleep Clinic | The coast | Fog, night shifts, the sea | Planned for episode 3 |
| 4 | The Vesper College archive | The college town | Old books, candlelight, secrets | Not yet used |
| 5 | Ashmere | The lake town | Autumn, water, the past | Not yet used |

Rules:
1. **Never the same setting two episodes in a row.** Rotate through the list; a setting returns at most every 4th episode.
2. **Every return looks different:** a new season, weather, time of day or part of the building. For example, the Larkspur Inn in summer fog, not another blizzard.
3. **Only establishing shots are reused** (exteriors, hallways, skylines, signs). Every character moment, key beat and reveal is drawn new, as the inauthentic-content rule requires.
4. **Each crush belongs to one episode.** Places recur; men don't, unless the user asks for a sequel.
5. New settings can be added to the table (keep it to about 5 in use at once). Update the "Used in" column at each episode's wrap-up.

## Budget (ElevenLabs credits)
Episode 1 cost about **35,000 credits**: roughly 26,500 for 97 images, 7,000 for the voiceover and 700 for 47 sound effects. Images are three-quarters of the cost. **Target from episode 2 on: about 15,000–18,000 credits per episode.**

1. **About 40 new images per episode, not 100.** The Remotion framings (close crops, split panels, insets, push-ins) let one image carry 2–3 panels, so plan each new image to be used that way. The pacing rule (a new panel per beat) stays; what changes is how many images we generate. This alone saves about 15,000 credits.
2. **Series library: reuse before generating.**
   - **Always reusable:** the code graphics (clocks, thermometer, ledger pages, tallies, years, numbers), atmosphere shots (blizzard exteriors, candles, fire, snow, dark hallways), objects and textures.
   - **Reusable when the story returns there:** location art such as the inn, front desk, hallway and suite.
   - **Always new:** each episode's crush, its key moments and its reveal, so every story looks like its own.
   - **`dangerously-yours-library.md`** indexes every image (with what it shows) and every sound; rebuild it with `studio.py library` after each episode. Reuse another episode's image in a plan as `img("ep1/N15")` with status `"library"`, with no copying needed.
3. **Sound effects are mostly paid for.** Reuse the 47-sound library in `public/dangerously-yours-library/sfx/`. Expect only **3–5 new sounds** per episode. If a planned sound is missing, alias it to a close library sound first (the `alias` setting in the episode plan).
4. **Voiceover:** Rosie on Eleven v4, about 7,000 credits for 8 minutes. Keep each request under 5,000 characters (split at a natural break, join with a 1.2 s gap, and level both parts to −16 LUFS).
5. **Compilations and Shorts cost no credits.** They're built from finished episodes in Remotion.
6. **One take per generation**, and never re-call a generation to retry it.

## Subscriptions (as of 27 Nov 2026)
- **ElevenLabs Creator** (121K credits a month, annual billing) covers about **6–7 lean episodes a month**. Upgrade to **Pro** (about 500K a month) only once episodes 1–4 show traction and we move to 3 a week (about 12 episodes a month, about 200K credits). Check current prices before upgrading.
- **vidIQ** (2,000 credits a month) is enough. Each new episode needs about 50–100 credits for keywords and titles.

## Production quality
Run the full **Render and quality check** in `dangerously-yours.md` on every video, compilations and Shorts included. In particular, run the pre-flight check before rendering and the glitch scan and patch after, so the user never sees a broken frame.
