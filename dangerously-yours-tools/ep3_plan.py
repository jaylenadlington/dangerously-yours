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
# HER = heroine (always from behind / three-quarter back / face in shadow), dark hair in a loose bun, navy scrubs.
# HIM = Lucan Ashby: mid-thirties, tall, black hair, a thin scar through one eyebrow, dark T-shirt, electrode wires.
IMAGES = {
    "N01": ("new", "A sleep clinic night technician's desk in the dark: a wall of six glowing monitors showing grainy infrared views of sleeping patients and brainwave traces, a woman with dark hair in a loose bun and navy scrubs seen from behind in a desk chair; the only crimson is one small recording light on the desk", "HER"),
    "N02": ("new", "Grainy infrared night-vision security camera view from a high corner of a dark sleep lab bedroom: a man lying on his back in a narrow bed, electrode wires running from his scalp and chest to a bedside box, eyes closed; the only crimson is a tiny standby light on the bedside box", "HIM"),
    "N03": ("new", "Grainy infrared night-vision camera view of a man lying in a sleep lab bed covered in electrode wires, eyes closed, one hand raised to the side of his own neck, fingers pressing there; the only crimson is a tiny standby light on the bedside box", "HIM"),
    "N04": ("new", "Grainy infrared night-vision close-up of a man in a sleep lab bed with electrode wires on his scalp, head turned to stare straight up into the camera lens, eyes catching the light and glinting crimson, unsettling", "HIM"),
    "N05": ("new", "From behind, a woman with dark hair in a loose bun rubbing a knot at the side of her neck with one hand, sitting at a glowing monitor desk at night, navy scrubs; a crimson hair tie in her bun", "HER"),
    "N06": ("new", "Exterior of a low modern sleep clinic on a cliff above the sea at night, thick rolling fog, a distant lighthouse beam cutting through it, the ocean black below; one window glowing crimson", ""),
    "N07": ("new", "Close-up of a woman's careful hands pressing small round electrode discs onto a man's bare collarbone and the side of his neck, wires trailing, clinical and intimate; one electrode wire is crimson", "HER HIM"),
    "N08": ("new", "A tall man in his mid-thirties with black hair and a thin scar through one eyebrow, wearing a dark T-shirt, sitting on the edge of a sleep lab bed with electrode wires trailing from his scalp, looking at the viewer with unsettling calm; one crimson wire", "HIM"),
    "N09": ("new", "Close-up portrait of a man in his mid-thirties, black hair falling over his forehead, a thin pale scar cutting through one eyebrow, face half in shadow, a slow knowing look; the only crimson is a faint glint in his eyes", "HIM"),
    "N10": ("new", "Close-up of a woman's finger pressing the talk button on an old desk intercom speaker at night, the button glowing crimson", "HER"),
    "N11": ("new", "Seen from behind a woman with dark hair in a loose bun standing at a large observation window in a dark corridor, looking into a dim sleep lab bedroom where a man sits up in bed watching her; crimson standby light inside", "HER HIM"),
    "N12": ("new", "Close-up of two hands pressed flat on either side of a pane of glass, palm to palm, a woman's small hand and a man's larger hand, a soft bloom of fog spreading on the glass around his palm; the only crimson is a thin red light reflected in the glass", "HER HIM"),
    "N13": ("new", "Close-up of an ice cube pressed to the pale inside of a woman's wrist, meltwater running down, blue veins, desk lamp light; the only crimson is the ice glinting with reflected red light", "HER"),
    "N14": ("new", "A man in a sleep lab bed behind glass shivering hard, eyes shut, jaw clenched, gripping the sheet, electrode wires trembling, a pleasured shudder; crimson standby light beside the bed", "HIM"),
    "N15": ("new", "Woodcut-style medieval book illustration in ink: a horned shadowy demon figure leaning over a sleeping woman in a canopy bed at night, a candle on the floor, old engraving cross-hatching, no text; the candle flame is crimson", ""),
    "N16": ("new", "A paper cup of black coffee on a cluttered night-shift desk beside a keyboard and clipboard, a thin curl of steam, monitor glow; the cup sleeve is crimson", ""),
    "N17": ("new", "From behind, a woman at a monitor desk at night pulling the tie out of her bun so her dark wavy hair falls loose down her back, monitors glowing around her; the hair tie in her hand is crimson", "HER"),
    "N18": ("new", "A man jolting upright in a sleep lab bed in a dark room, electrode wires pulled taut from his scalp and chest, chest heaving, staring toward the observation window; the crimson standby light beside the bed", "HIM"),
    "N19": ("new", "A dark observation window into a sleep lab bedroom fogging over from the inside, the fog forming only around the blurred silhouette of a man standing close to the glass; a crimson light glows through the fog", ""),
    "N20": ("new", "Close-up of a woman's hand holding a phone at night, the screen fogging over with condensation as if breathed on, a blank message bubble beneath the fog; the phone case is crimson", "HER"),
    "N21": ("new", "A dream: a long sleep clinic hallway at night filled waist-deep with soft rolling fog, humming fluorescent lights overhead, a tall man in a dark T-shirt with no wires standing in the fog at the end of the hall, waiting; the only crimson is an exit light", "HIM"),
    "N22": ("new", "A dream in a fog-filled hallway: a tall man standing close behind a woman with dark hair in a loose bun seen from behind, his hand resting at the side of her neck, his head bowed toward her hair, intimate, fog swirling around them; the only crimson is a distant exit light", "HER HIM"),
    "N23": ("new", "Two close silhouettes almost lost in thick white fog, the fog closing over them, soft and dreamlike; a faint crimson glow at the heart of the fog", ""),
    "N24": ("new", "A woman asleep slumped over a keyboard at a monitor desk at dawn, seen from behind and above, her face hidden in the crook of her arm, dark hair spilling, monitors glowing, grey dawn light at the window; a crimson light on the desk", "HER"),
    "N25": ("new", "A man asleep peacefully in a sleep lab bed for the first time, deep and soft, one arm thrown above his head, electrode wires slack, faint dawn light, tender; the only crimson is a standby light", "HIM"),
    "N26": ("new", "From behind, a woman asleep at the wheel of a parked car at night, head against the side window, a red traffic light glowing through the foggy windscreen; the traffic light is the crimson accent", "HER"),
    "N27": ("new", "A romantic 18th-century style painting reinterpreted in ink: a woman in a white nightgown asleep draped backwards across a bed, a small hunched demon crouched on her chest staring out, a dark curtain behind, no text; the curtain is crimson", ""),
    "N28": ("new", "A clinic supervisor's office in grey morning light: a woman doctor in her fifties with close-cropped grey hair in a white coat sitting at a desk, frowning at security footage on a monitor; the only crimson is a pen in her hand", ""),
    "N29": ("new", "Grainy infrared night-vision camera view of an empty sleep lab bed, the sheets thrown back, electrode wires dangling to the floor, no one in the room; a tiny crimson standby light", ""),
    "N30": ("new", "A woman's hand sliding a long paper printout of a heart monitor strip across a desk, two wavy trace lines printed on it, the lower trace in crimson, no text", ""),
    "N31": ("new", "A clifftop coast road at dawn in fog so thick the sea is invisible, the clinic's lights faint in the white, a lighthouse beam fading; the only crimson is a single tail light", ""),
    "N32": ("new", "Close-up of a woman's fingers slowly peeling a small round electrode off the side of a man's neck, the wire coming away; the wire is crimson", "HER HIM"),
    "N33": ("new", "A man in a sleep lab bed watching a woman closely as she leans over him removing wires, his eyes steady on her, her face turned away from the viewer, dawn light; one crimson wire in her hand", "HER HIM"),
    "N34": ("new", "Extreme close-up of a woman's jaw and throat in profile, two fingers pressed to her own pulse at the neck, lips parted, the rest of her face out of frame in shadow; her lips are the crimson accent", "HER"),
    "N35": ("new", "In thin dawn fog, a tall man standing very close in front of a woman with dark hair in a loose bun seen from behind, his forehead almost touching hers, his hand on her wrist, quiet and devastating; the only crimson is the sunrise glow in the fog", "HER HIM"),
    "N36": ("new", "A tall man's silhouette walking away down a clifftop coast road into thick fog at sunrise, hands in his pockets, getting smaller; the sun a pale crimson disc in the fog", "HIM"),
    "N37": ("new", "Grainy infrared night-vision camera view of an old bearded fisherman asleep on his back in a sleep lab bed with electrode wires, mouth open snoring; a tiny crimson standby light", ""),
    "N38": ("new", "From behind, a woman with dark hair in a loose bun at a monitor desk at night, her head beginning to nod forward with sleep, and a tall dark figure leaning down out of the shadows behind her, his mouth almost at her ear; the only crimson is a recording light on the desk", "HER HIM"),
    "N39": ("new", "A long empty sleep clinic corridor at night, four doors with observation windows, one window at the end faintly fogged, fluorescent light, linoleum shine; one crimson exit light", ""),
    "ep1/N63": ("library", "An old folklore book open to a woodcut-style illustration of a village grave at night, crimson ribbon", ""),
}
ep.images = IMAGES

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
