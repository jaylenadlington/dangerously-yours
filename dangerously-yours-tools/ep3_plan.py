"""Dangerously Yours, Episode 3: scene-by-scene plan (data only; the logic is in planlib.py).

Run:  python3 dangerously-yours-tools/studio.py plan 3
Budget: about 40 new images. Reuse library images (status "library") and framings first.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planlib import Episode, dark, breath, frost, vignette, glow, heartbeat, warm, flashback, shiver

ep = Episode(3, 'What If Your Crush Could Feel Everything You Do… and He Was an Incubus?')
beat, img, g = ep.beat, ep.img, ep.g


def W(si, token, nth=0):
    """Index of a word in sentence si (case- and punctuation-insensitive)."""
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    hits = [i for i, w in enumerate(ep.S[si]["words"]) if norm(w["word"]) == norm(token)]
    assert len(hits) > nth, f"'{token}' not in sentence {si}: {ep.S[si]['text']}"
    return hits[nth]


# code-drawn heart monitor states
HR = {"name": "HR", "bpm": 52}
ART = {"name": "ARTIFACT", "bpm": 78, "offbeat": True, "crimson": True}
MON2 = g("monitor", {"label": "ROOM 4 · ECG", "lines": [HR, ART]})
MON_FLAT = g("monitor", {"label": "ROOM 4 · ECG", "lines": [{"name": "HR", "bpm": "--", "flat": True}, ART]})
MON_ART = g("monitor", {"label": "ROOM 4 · ECG", "lines": [ART]})
MON_YOU = g("monitor", {"label": "TECH STATION · ECG", "lines": [{"name": "YOU", "bpm": 64}, {"name": "", "bpm": 78, "offbeat": True, "crimson": True}]})
MON_41 = g("monitor", {"label": "TECH STATION · ECG", "lines": [{"name": "YOU", "bpm": 41}]})
NIGHT = lambda n: g("calendar", {"month": "NIGHT", "day": n, "left": f"{14 - n} nights left" if n < 14 else "last night"})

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
    "N07": ("new", "Close-up of a woman's careful hands pressing small round electrode discs onto a shirtless man's bare chest and the side of his neck, his lean muscled torso in low light, wires trailing, clinical and quietly intimate; one electrode wire is crimson", "HER HIM"),
    "N08": ("new", "A tall man in his mid-thirties with black hair and a thin scar through one eyebrow, wearing a dark T-shirt, sitting on the edge of a sleep lab bed with electrode wires trailing from his scalp, looking at the viewer with unsettling calm; one crimson wire", "HIM"),
    "N09": ("new", "Close-up portrait of a man in his mid-thirties, black hair falling over his forehead, a thin pale scar cutting through one eyebrow, face half in shadow, a slow knowing look; the only crimson is a faint glint in his eyes", "HIM"),
    "N10": ("new", "Close-up of a woman's finger pressing the talk button on an old desk intercom speaker at night, the button glowing crimson", "HER"),
    "N11": ("new", "Seen from behind a woman with dark hair in a loose bun standing at a large observation window in a dark corridor, looking into a dim sleep lab bedroom where a man sits up in bed watching her; crimson standby light inside", "HER HIM"),
    "N12": ("new", "Close-up of two hands pressed flat on either side of a pane of glass, palm to palm, a woman's small hand and a man's larger hand, a soft bloom of fog spreading on the glass around his palm; the only crimson is a thin red light reflected in the glass", "HER HIM"),
    "N13": ("new", "Close-up on a night-shift desk: a woman's fingertips lifting a single glistening ice cube out of a paper cup full of ice, cold droplets falling, desk lamp light and monitor glow behind; the paper cup is crimson. Only her hand is in frame", "HER"),
    "N14": ("new", "A shirtless man in a sleep lab bed behind glass shivering hard, bare shoulders and chest tense, eyes shut, jaw clenched, gripping the sheet at his waist, electrode wires on his chest trembling; crimson standby light beside the bed", "HIM"),
    "N15": ("new", "Woodcut-style medieval book illustration in ink: a horned shadowy demon figure leaning over a sleeping woman in a canopy bed at night, a candle on the floor, old engraving cross-hatching, no text; the candle flame is crimson", ""),
    "N16": ("new", "A paper cup of black coffee on a cluttered night-shift desk beside a keyboard and clipboard, a thin curl of steam, monitor glow; the cup sleeve is crimson", ""),
    "N17": ("new", "From behind, a woman at a monitor desk at night pulling the tie out of her bun so her dark wavy hair falls loose down her back, monitors glowing around her; the hair tie in her hand is crimson", "HER"),
    "N18": ("new", "A shirtless man jolting upright in a sleep lab bed in a dark room, sheet at his waist, electrode wires pulled taut from his scalp and bare chest, chest heaving, staring toward the observation window; the crimson standby light beside the bed", "HIM"),
    "N19": ("new", "A dark observation window into a sleep lab bedroom fogging over from the inside, the fog forming only around the blurred silhouette of a man standing close to the glass; a crimson light glows through the fog", ""),
    "N20": ("new", "Close-up of a woman's hand holding a phone at night, the screen fogging over with condensation as if breathed on, a blank message bubble beneath the fog; the phone case is crimson", "HER"),
    "N21": ("new", "A dream: a long sleep clinic hallway at night filled waist-deep with soft rolling fog, humming fluorescent lights overhead, a tall man in a dark T-shirt with no wires standing in the fog at the end of the hall, waiting; the only crimson is an exit light", "HIM"),
    "N22": ("new", "A dream in a fog-filled hallway: a tall man standing close behind a woman with dark hair in a loose bun seen from behind, his hand resting at the side of her neck, his head bowed toward her hair, intimate, fog swirling around them; the only crimson is a distant exit light", "HER HIM"),
    "N23": ("new", "Two close silhouettes almost lost in thick white fog, the fog closing over them, soft and dreamlike; a faint crimson glow at the heart of the fog", ""),
    "N24": ("new", "A woman asleep slumped over a keyboard at a monitor desk at dawn, seen from behind and above, her face hidden in the crook of her arm, dark hair spilling, monitors glowing, grey dawn light at the window; a crimson light on the desk", "HER"),
    "N25": ("new", "A shirtless man asleep peacefully in a sleep lab bed for the first time, deep and soft, one arm thrown above his head, sheet at his waist, electrode wires slack on his bare chest, faint dawn light, tender; the only crimson is a standby light", "HIM"),
    "N26": ("new", "From behind, a woman asleep at the wheel of a parked car at night, head against the side window, a red traffic light glowing through the foggy windscreen; the traffic light is the crimson accent", "HER"),
    "N27": ("new", "A romantic 18th-century style painting reinterpreted in ink: a woman in a white nightgown asleep draped backwards across a bed, a small hunched demon crouched on her chest staring out, a dark curtain behind, no text; the curtain is crimson", ""),
    "N28": ("new", "A clinic supervisor's office in grey morning light with a foggy sea visible through the window: a Black woman doctor in her fifties with close-cropped grey natural hair and reading glasses, in a white coat, sitting at her desk and frowning at grainy security footage on a monitor, sharp and composed; the only crimson is a pen in her hand", ""),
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
# --- cold open: 3:12 am
beat(0, img("N01"), at=[(0, g("clock", "3:12"), "inset"), (W(0, "knot"), img("N05"), "full"), (W(0, "Room"), img("N03"), "full")],
     sfx=[(0, "fog-bed-start", 0.3), (0, "monitor-beep", 0.25)], accent=["3:12", "knot", "Room", "4"])
beat(1, img("N09"), accent=["Lucan", "Ashby."])
beat(2, img("N08", "close:0.5,0.15"), accent=["Thirty-four."])
beat(3, img("N09", "close:0.45,0.35"), accent=["scar", "rain"])
beat(4, img("N06"), sfx=[(0, "foghorn", 0.35)], accent=["Gull", "Point"], layout="wide")
beat(5, img("N08"), accent=["nine", "years."])
beat(6, img("N02"), accent=["infrared", "still."])
beat(7, img("N03"), accent=["neck."])
beat(8, img("N05", "close:0.55,0.4"), layout="inset", accent=["Same"])
beat(9, img("N03", "close:0.5,0.5"), accent=["slow", "circle"])
beat(10, img("N04", "close:0.5,0.6"), accent=["turns"])
beat(11, img("N04"), sfx=[(0, "sting", 0.35)], accent=["lens."])
beat(12, img("N04", "close:0.5,0.4"), accent=["\"Lower,\""])
beat(13, img("N09", "close:0.5,0.45"), accent=["\"Left.\""])
beat(14, img("N05", "close:0.5,0.5"), accent=["stops."])
beat(15, img("N03", "close:0.45,0.45"), sfx=[(0, "drone-hit", 0.4)], accent=["his."], layout="reveal")
# --- who you are, the planted detail
beat(16, img("N01", "close:0.5,0.6"), accent=["know."])
beat(17, img("N01"), accent=["night", "technician."])
beat(18, img("N39"), at=[(W(18, "foghorn"), img("N06", "close:0.7,0.3"), "inset")], sfx=[(W(18, "foghorn"), "foghorn", 0.3)], accent=["Four", "one", "ninety"], layout="wide")
beat(19, img("N07"), at=[(W(19, "twenty-two"), g("num", "22"), "inset")], accent=["night", "one,", "twenty-two"])
beat(20, img("N07", "close:0.35,0.5"), accent=["fingers."])
beat(21, img("N07", "close:0.65,0.4"), accent=["skin."])
beat(22, img("N08", "close:0.5,0.15"), accent=["first", "long"])
beat(23, img("N01", "close:0.5,0.4"), sfx=[(0, "low-swell", 0.35)], accent=["don't"])
beat(24, MON2, sfx=[(0, "monitor-beep", 0.35)], accent=["two", "lines."], note="the planted detail: two heart lines")
beat(25, img("N02", "close:0.5,0.5"), accent=["slow", "steady."])
beat(26, MON_ART, sfx=[(0, "heartbeat", 0.3)], accent=["second"])
beat(27, MON2, accent=["Faster."])
beat(28, MON_ART, accent=["off-beat."])
beat(29, MON2, accent=["\"artifact.\""])
beat(30, img("N05", "close:0.45,0.45"), accent=["nothing."])
beat(31, NIGHT(1), accent=["fourteen"])
beat(32, img("N08", "close:0.55,0.15"), accent=["home."])
beat(33, img("N06", "close:0.5,0.5"), sfx=[(0, "foghorn", 0.25)], accent=["Wherever"])
# --- night two: the rules
beat(34, NIGHT(2), accent=["night", "two,", "rules."])
beat(35, img("N10"), sfx=[(0, "intercom-click", 0.4)], accent=["intercom,"])
beat(36, img("N11"), accent=["feel,", "feels."])
beat(37, img("N11", "close:0.65,0.45"), accent=["anyone"])
beat(38, img("N09"), accent=["Only", "you."])
beat(39, img("N07", "close:0.5,0.5"), accent=["touched", "me.\""])
beat(40, img("N12", "close:0.65,0.5"), accent=["can't", "touch"])
beat(41, img("N11", "close:0.3,0.5"), accent=["awake."])
beat(42, NIGHT(2), accent=["study", "ends,"])
beat(43, g("num", "14"), accent=["Fourteen", "nights."])
beat(44, img("N08", "close:0.5,0.15"), accent=["go."])
# --- night three: the tests
beat(45, NIGHT(3), accent=["night", "three,", "second", "rule."])
beat(46, img("N12"), sfx=[(W(46, "palms"), "breath-in", 0.3)], accent=["glass,", "palms"])
beat(47, img("N12", "close:0.65,0.5"), accent=["can", "feel"])
beat(48, img("N12", "close:0.35,0.5"), accent=["can't", "feel"])
beat(49, img("N09", "close:0.5,0.5"), accent=["unfair"])
beat(50, img("N16", "close:0.5,0.5"), accent=["first", "rule."])
beat(51, img("N13"), sfx=[(W(51, "ice"), "glass-shimmer", 0.35)], accent=["ice", "wrist"])
beat(52, img("N14"), accent=["shivers."])
beat(53, img("N14", "close:0.5,0.55"), accent=["All", "down."])
beat(54, img("N09", "close:0.5,0.55"), accent=["\"Cruel,\""])
beat(55, img("N14", "close:0.45,0.35"), sfx=[(0, "low-swell", 0.3)], accent=["again.\""], layout="reveal")
# --- real fact 1: the Malleus Maleficarum
beat(56, g("year", "1486"), at=[(W(56, "published"), img("ep1/N63", "close:0.5,0.5"), "full")], sfx=[(0, "book-open", 0.35)], accent=["1486,", "Malleus", "Maleficarum,"])
beat(57, img("N15"), accent=["incubi,", "sleep."])
beat(58, img("N15", "close:0.4,0.6"), accent=["exorcism."])
beat(59, img("N15", "close:0.55,0.5"), accent=["Nobody,", "women."])
# --- nights five and seven: the tell
beat(60, NIGHT(5), accent=["night", "five,"])
beat(61, img("N16"), accent=["Black,", "burnt,", "lukewarm."])
beat(62, img("N10", "close:0.5,0.5"), sfx=[(0, "intercom-click", 0.35)], accent=["crime.\""])
beat(63, img("N17"), at=[(0, NIGHT(7), "inset")], accent=["night", "seven,", "hair", "down"])
beat(64, img("N18"), sfx=[(0, "bed-creak", 0.35)], accent=["sits", "up"])
beat(65, img("N18", "close:0.5,0.35"), accent=["Wires"])
beat(66, img("N18", "close:0.5,0.5"), sfx=[(0, "breath-in", 0.3)], accent=["Breathing"])
beat(67, img("N19"), accent=["fogs", "over."])
beat(68, img("N19", "close:0.5,0.5"), accent=["Only", "where"])
beat(69, img("N09", "close:0.5,0.4"), accent=["tell."])
beat(70, img("N19", "close:0.4,0.4"), layout="inset", accent=["fast."])
beat(71, img("N19", "close:0.55,0.5"), accent=["window"])
beat(72, img("N39", "close:0.75,0.4"), accent=["mirror"])
beat(73, img("N20"), accent=["phone", "goodnight", "twelve", "feet"])
beat(74, img("N19"), sfx=[(0, "sting", 0.3)], accent=["glass", "away."], layout="reveal")
# --- night nine: the dream
beat(75, NIGHT(9), sfx=[(0, "clock-tick", 0.3)], accent=["Night", "nine."])
beat(76, g("clock", "4:06"), accent=["4:06"])
beat(77, img("N05", "close:0.5,0.35"), accent=["close", "one", "second"])
beat(78, img("N39"), sfx=[(0, "whoosh-dark", 0.35)], accent=["clinic."], layout="wide")
beat(79, img("N21", "close:0.5,0.5"), accent=["hallway."])
beat(80, img("N21", "close:0.5,0.15"), accent=["humming"])
beat(81, img("N21"), accent=["fog,", "warm,", "standing"])
beat(82, img("N21", "close:0.75,0.45"), accent=["No", "wires."])
beat(83, img("N09"), accent=["finally", "asleep,\""])
beat(84, img("N22", "close:0.6,0.35"), accent=["ask."])
beat(85, img("N22", "close:0.55,0.3"), layout="inset", accent=["have"])
beat(86, img("N22"), accent=["exactly", "feel"])
beat(87, img("N22", "close:0.45,0.4"), accent=["hands", "knot"])
beat(88, img("N05", "close:0.6,0.5"), accent=["Lower."])
beat(89, img("N22", "close:0.5,0.5"), accent=["Left."])
beat(90, img("N22", "close:0.4,0.55"), sfx=[(0, "low-swell", 0.35)], accent=["everywhere", "never", "said."])
beat(91, img("N23"), sfx=[(0, "exhale", 0.3)], accent=["fog", "closes"], note="fade to black, implied")
# --- 5:30 am: the midpoint
beat(92, img("N24"), at=[(0, g("clock", "5:30"), "inset")], sfx=[(W(92, "heart"), "heartbeat", 0.35)], accent=["5:30", "keyboard,", "heart"])
beat(93, img("N02", "close:0.5,0.5"), sfx=[(0, "monitor-beep", 0.25)], accent=["fast", "asleep."])
beat(94, img("N25"), accent=["first", "nine", "real", "sleep."])
beat(95, img("N25", "close:0.5,0.4"), accent=["Deep."])
beat(96, img("N25", "close:0.55,0.55"), accent=["Dreaming."])
beat(97, img("N05", "close:0.5,0.5"), accent=["feeding"])
beat(98, img("N25", "close:0.45,0.35"), accent=["wrong."])
beat(99, img("N08", "close:0.5,0.15"), accent=["not", "taking"])
beat(100, img("N09", "close:0.5,0.45"), accent=["first", "rest.\""])
beat(101, img("N19"), sfx=[(0, "glass-shimmer", 0.3)], accent=["completely."], layout="reveal")
# --- it's kind of perfect
beat(102, img("N11"), accent=["kind", "perfect."])
beat(103, img("N06", "close:0.3,0.6"), at=[(W(103, "humming"), img("N09", "close:0.5,0.5"), "full")], accent=["hum", "humming"])
beat(104, NIGHT(11), accent=["night", "eleven,", "hot", "shower"])
beat(105, img("N19"), accent=["so", "fogged", "all."])
beat(106, img("N24", "close:0.5,0.4"), at=[(0, NIGHT(12), "inset")], accent=["night", "twelve,", "on", "purpose."])
beat(107, img("N24", "close:0.4,0.5"), accent=["research."])
beat(108, img("N21"), sfx=[(0, "whoosh-dark", 0.3)], accent=["waiting"])
beat(109, img("N21", "close:0.75,0.45"), accent=["early,\""])
beat(110, img("N09", "close:0.5,0.5"), accent=["counting", "minutes."])
beat(111, g("num", "9"), accent=["Nine", "years"])
# --- the cost
beat(112, g("num", "11 hrs"), sfx=[(0, "low-swell", 0.35)], accent=["eleven", "hours"])
beat(113, img("N24", "close:0.5,0.5"), accent=["tired."])
beat(114, img("N23", "close:0.5,0.5"), accent=["anything", "but", "him."])
beat(115, img("N23", "close:0.35,0.4"), layout="inset", accent=["falling."])
beat(116, img("N23", "close:0.65,0.6"), layout="inset", accent=["teeth."])
beat(117, img("N23", "close:0.5,0.3"), layout="inset", accent=["exes."])
beat(118, img("N22"), accent=["fog,", "hands,", "voice."])
beat(119, img("N26"), accent=["asleep", "red", "light."])
beat(120, img("N26", "close:0.7,0.3"), accent=["Twice."])
beat(121, g("phone", {"app": "Phone", "from": "Sister", "text": "Incoming call · 4 missed", "kind": "call"}), accent=["sister", "four", "times"])
beat(122, MON_41, sfx=[(0, "heartbeat-slow", 0.35)], accent=["forty-one."])
beat(123, g("phone", {"app": "Watch", "from": "Heart rate", "text": "No reading"}), accent=["watch", "stops"])
beat(124, g("phone", {"app": "Watch", "from": "Heart rate", "text": "No reading"}), accent=["\"No", "reading,\""])
beat(125, img("N05", "close:0.45,0.6"), sfx=[(0, "sting", 0.3)], accent=["Twice", "one", "night."])
# --- real fact 2: Fuseli
beat(126, g("year", "1781"), at=[(W(126, "woman"), img("N27"), "full")], accent=["1781,", "Fuseli", "Nightmare:", "demon"])
beat(127, img("N27", "close:0.5,0.35"), at=[(W(127, "Horace"), g("year", "1782"), "inset")], accent=["Royal", "Academy", "Walpole"])
beat(128, img("N27", "close:0.4,0.4"), sfx=[(0, "drone-hit", 0.35)], accent=["\"Shocking.\""])
beat(129, img("N24", "close:0.45,0.45"), accent=["exactly"])
beat(130, img("N27", "close:0.45,0.55"), accent=["Heavy."])
beat(131, img("N27", "close:0.55,0.5"), accent=["Pinned."])
beat(132, img("N22", "close:0.45,0.4"), accent=["not", "entirely", "sorry."])
# --- night thirteen: the tapes
beat(133, img("N28"), at=[(0, NIGHT(13), "inset")], accent=["night", "thirteen,", "Okafor,"])
beat(135, img("N28", "close:0.6,0.4"), accent=["tapes."])
beat(136, img("N29"), at=[(W(136, "3"), g("clock", "3:00>4:00"), "inset")], accent=["3", "4", "empty."])
beat(137, img("N24"), accent=["you're", "asleep"])
beat(138, img("N30"), sfx=[(0, "page-turn", 0.3)], accent=["printout"])
beat(139, img("N30", "close:0.5,0.5"), accent=["night", "one,", "3:12"])
beat(140, MON2, sfx=[(0, "heartbeat", 0.3)], accent=["Two", "hearts"])
beat(141, img("N28", "close:0.5,0.35"), accent=["\"Artifact,\""])
beat(142, img("N28", "close:0.55,0.4"), layout="inset", accent=["\"Right?\""])
beat(143, img("N28", "close:0.5,0.3"), accent=["properly."])
beat(144, img("N28", "close:0.55,0.35"), accent=["Where", "he?\""])
beat(146, img("N05", "close:0.5,0.5"), accent=["don't"])
beat(147, img("N09"), sfx=[(0, "low-swell", 0.3)], accent=["exactly", "where"])
# --- the plan
beat(148, img("N01", "close:0.5,0.5"), accent=["plan."])
beat(149, img("N07", "close:0.5,0.5"), accent=["touch."])
beat(150, img("N07"), accent=["electrodes"])
beat(151, img("N32", "close:0.5,0.5"), accent=["off."])
beat(152, g("num", "22"), accent=["Twenty-two", "dawn,", "survive"])
# --- night fourteen: the twist
beat(153, img("N39"), at=[(0, NIGHT(14), "inset")], sfx=[(0, "clock-tick", 0.3)], accent=["Night", "fourteen."])
beat(154, img("N33", "close:0.3,0.4"), at=[(0, g("clock", "5:58"), "inset")], accent=["5:58"])
beat(155, img("N06", "close:0.2,0.45"), sfx=[(0, "foghorn", 0.35)], accent=["fog", "sea."], layout="wide")
beat(156, img("N32"), accent=["peel", "one"])
beat(157, img("N33", "close:0.35,0.35"), accent=["flinch."])
beat(158, img("N33"), accent=["watches", "night", "one."])
beat(159, img("N32", "close:0.5,0.5"), sfx=[(0, "fabric", 0.3)], accent=["last", "electrode"])
beat(160, MON_FLAT, sfx=[(0, "monitor-beep", 0.35)], accent=["flat"])
beat(161, img("N33", "close:0.4,0.4"), accent=["normal."])
beat(162, img("N08", "close:0.45,0.15"), accent=["unplugged."])
beat(163, MON_FLAT, sfx=[(0, "heartbeat", 0.4)], accent=["second", "line", "still"])
beat(164, MON_ART, accent=["Faster."])
beat(165, MON_ART, accent=["off-beat."])
beat(166, img("N34"), sfx=[(0, "heartbeat-slow", 0.35)], accent=["two", "fingers", "throat."])
beat(167, MON_FLAT, sfx=[(0, "drone-hit", 0.45)], accent=["yours."], layout="reveal")
beat(168, img("N34", "close:0.5,0.6"), accent=["always", "yours."])
beat(169, img("N07", "close:0.5,0.5"), sfx=[(0, "whoosh-dark", 0.35)], accent=["night", "one,", "felt"], note="flashback to night one")
beat(170, MON2, accent=["carrying", "heartbeat."])
beat(171, MON2, accent=["under", "his."])
beat(172, img("N35"), accent=["never", "needed"])
beat(173, img("N35", "close:0.6,0.4"), accent=["where", "feel", "it.\""])
beat(174, img("N24"), accent=["Every", "hour"])
beat(175, img("N22"), accent=["Every", "dream"])
beat(176, img("N35", "close:0.5,0.5"), sfx=[(W(176, "live"), "low-swell", 0.35)], accent=["exception", "only", "live"])
beat(177, img("N09", "close:0.5,0.45"), accent=["isn't", "leaving."])
beat(178, img("N09"), sfx=[(0, "sting", 0.4)], accent=["never", "stay."], layout="reveal")
beat(179, img("N35", "close:0.6,0.35"), accent=["give", "back?\""])
beat(181, img("N34", "close:0.5,0.5"), accent=["how", "long"])
# --- aftermath
beat(182, img("N28", "close:0.5,0.6"), accent=["closes."])
beat(183, g("bookline", "No abnormal findings."), accent=["Fourteen", "one", "no", "abnormal"])
beat(184, img("N28", "close:0.45,0.5"), sfx=[(0, "quill", 0.3)], accent=["signs"])
beat(186, img("N29", "close:0.5,0.5"), accent=["new", "sheets."])
beat(187, img("N36"), sfx=[(W(187, "step"), "footsteps", 0.3)], accent=["sunrise,", "every", "step"], layout="wide")
# --- the button: 3:12 again
beat(188, img("N01"), at=[(0, g("clock", "3:12"), "inset")], sfx=[(0, "monitor-beep", 0.25)], accent=["Three", "weeks", "3:12"])
beat(189, img("N37"), sfx=[(W(189, "foghorn."), "foghorn", 0.3)], accent=["new", "patient,", "foghorn."])
beat(190, img("N05"), accent=["knot"])
beat(191, img("N38", "close:0.35,0.55"), accent=["heavy."])
beat(192, img("N38", "close:0.3,0.5"), accent=["close", "second."])
beat(193, img("N38"), sfx=[(0, "breath-in", 0.4)], accent=["breathes,", "ear."])
beat(194, img("N38", "close:0.6,0.35"), accent=["\"Lower."])
beat(195, img("N09", "close:0.5,0.5"), accent=["Left.\""])
beat(196, MON_YOU, sfx=[(0, "monitor-beep", 0.3)], accent=["own", "heartbeat"])
beat(197, MON_YOU, sfx=[(0, "heartbeat", 0.4)], accent=["second", "line."], layout="reveal")
beat(198, img("N38"), sfx=[(0, "low-swell", 0.4)], accent=["feel", "everything", "let", "him?"], note="hold, then end screen")

SFX_LABEL = {
    "fog-bed-start": "sea fog ambience starts", "monitor-beep": "heart monitor beep", "foghorn": "distant foghorn",
    "intercom-click": "intercom click", "sting": "dark sting", "drone-hit": "deep drone hit", "low-swell": "low swell",
    "heartbeat": "heartbeat", "heartbeat-slow": "slow heartbeat", "breath-in": "soft breath in", "glass-shimmer": "ice clinks",
    "book-open": "heavy book opens", "bed-creak": "bed creaks", "clock-tick": "clock ticks", "whoosh-dark": "dark whoosh",
    "exhale": "slow exhale", "page-turn": "paper slides", "fabric": "electrode peels away", "quill": "pen signs",
    "footsteps": "footsteps on the road",
}
ep.sfx_labels = SFX_LABEL

# ---------------------------------------------------------------- effects (by sentence)
V = [vignette()]
ep.fx({
    11: V, 15: V, 55: V, 74: V, 167: V, 178: V, 197: V, 198: V,
    24: [heartbeat(0)], 140: [heartbeat(0)], 166: [heartbeat(3)],
    81: [glow(50, 40)], 108: [glow(50, 40)],                    # the dream fog
    91: [dark(3)],                                              # fade to black, implied
    52: [shiver(6)], 64: [shiver(3)],
    169: [flashback()], 170: [flashback()],
})

ep.sfx_labels = {}

# ---------------------------------------------------------------- episode settings
ep.settings(
    endscreen={"seconds": 15, "prompt": "Would you let him?"},  # the closing question, shown under YouTube's end-screen boxes
    outdoor=["N06", "N31", "N36"],          # image IDs that are exteriors (louder ambience)
    snow=[],             # image IDs that get falling snow streaks
    plates={},          # lettering drawn in code over an image: {"N05": [{"left":..,"top":..,"w":..,"h":..,"text":"9"}]}
    sound={
        "ambience": {"name": "sea-fog", "outdoor": 0.26, "indoor": 0.08},
        "beds": [],      # {"name": "fire-bed", "volume": 0.16, "ranges": [[(sentence, word), (sentence, word)]]}
        "silence": [[(167, 0), (168, 0)]],  # "It's yours." lands in silence   # [(sentence, word), (sentence, word)]: drop the beds for a beat
        "alias": {},    # planned sound name -> existing library sound
        "bed_markers": ["fog-bed-start"],
    },
)

ep.write()
