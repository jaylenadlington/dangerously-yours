# Dangerously Yours (YouTube channel)

Spicy-but-implied supernatural horror romance, "What If Your Crush Was…" episodes, told to a female audience. Built in Remotion.

**To make an episode, use `/new-episode`** (`.claude/skills/new-episode/SKILL.md`). It runs the whole pipeline and stops for the user's approval at every creative checkpoint: concept, script, voiceover, plan, character reference, images, storyboard, final video and publish pack.

Before working on any episode, compilation, Short, script or asset, read and follow:
- `dangerously-yours.md`: the ink-noir video style (**never change it**) and the render and quality-check routine.
- `dangerously-yours-production.md`: goals, cadence (3 episodes plus 1 compilation a week), YouTube safety rules (inauthentic content, limited ads) and the credit budget (about 40 new images per episode, reuse the library).
- `dangerously-yours-script-rules.md`: how scripts are written. `dangerously-yours-series-plan.md`: the season's episodes.
- `dangerously-yours-library.md`: every reusable image and sound.

How it's built:
- `src/dangerously-yours/engine/`: one Remotion engine for every episode. It's driven entirely by each episode's `plan.json` and registered in `src/dangerously-yours/episodes.tsx`.
- `dangerously-yours-tools/studio.py`: every technical step (`new`, `voice`, `align`, `plan`, `fetch`, `sheet`, `storyboard`, `stills`, `preflight`, `render`, `qc`, `compile`, `library`, `status`).
- `dangerously-yours-tools/epN_plan.py`: an episode's plan as data. `planlib.py` holds the logic, and `ep1_plan.py` is the worked example.
- whisperX and numpy are in `whisperx-env/` (Python 3.12).

File naming: whole-series files are `dangerously-yours-…`; episode files are `dangerously-yours-epX-…`.
