"""Dangerously Yours, Episode 3: scene-by-scene plan (data only; the logic is in planlib.py).

Run:  python3 dangerously-yours-tools/studio.py plan 3
Budget: about 40 new images. Reuse library images (status "library") and framings first.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planlib import Episode, dark, breath, frost, vignette, glow, heartbeat, warm, flashback, shiver

ep = Episode(3, 'What If Your Crush Could Feel Everything You Do… and He Was an Incubus?')
beat, img, g = ep.beat, ep.img, ep.g

# ---------------------------------------------------------------- images
# ID: (status, prompt, refs). status "new" = generate; "library" = already in
# public/dangerously-yours-library/img/. Prompts get the house prefix from dangerously-yours.md.
# refs: HER = heroine reference, HIM = this episode's crush reference.
ep.images = {
}

# ---------------------------------------------------------------- beats
# beat(sentence index, visual, at=[(word, visual, "full"|"inset"|"wide")], sfx=[(word, name, volume)],
#      accent=[crimson words], note=..., layout=None|"wide"|"inset"|"reveal")

# ---------------------------------------------------------------- effects (by sentence)
ep.fx({
})

ep.sfx_labels = {}

# ---------------------------------------------------------------- episode settings
ep.settings(
    endscreen={"seconds": 15, "prompt": ""},  # the closing question, shown under YouTube's end-screen boxes
    outdoor=[],          # image IDs that are exteriors (louder ambience)
    snow=[],             # image IDs that get falling snow streaks
    plates={},          # lettering drawn in code over an image: {"N05": [{"left":..,"top":..,"w":..,"h":..,"text":"9"}]}
    sound={
        "ambience": {"name": "wind", "outdoor": 0.26, "indoor": 0.07},
        "beds": [],      # {"name": "fire-bed", "volume": 0.16, "ranges": [[(sentence, word), (sentence, word)]]}
        "silence": [],   # [(sentence, word), (sentence, word)]: drop the beds for a beat
        "alias": {},    # planned sound name -> existing library sound
        "bed_markers": [],
    },
)

ep.write()
