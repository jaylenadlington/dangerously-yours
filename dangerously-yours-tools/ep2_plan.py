"""Dangerously Yours, Episode 2: scene-by-scene plan (data only; the logic is in planlib.py).

Run:  python3 dangerously-yours-tools/studio.py plan 2
Budget: about 40 new images. Variety comes from framings, code graphics and one library image.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planlib import Episode, dark, breath, frost, vignette, glow, heartbeat, warm, flashback, shiver

ep = Episode(2, "What If Your Crush Could Hear Your Thoughts… Because He's a Demon?")
beat, img, g = ep.beat, ep.img, ep.g


def W(si, token, nth=0):
    """Index of a word in sentence si (case- and punctuation-insensitive)."""
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    hits = [i for i, w in enumerate(ep.S[si]["words"]) if norm(w["word"]) == norm(token)]
    assert len(hits) > nth, f"'{token}' not in sentence {si}: {ep.S[si]['text']}"
    return hits[nth]


# ---------------------------------------------------------------- images
# HER = heroine (always from behind / three-quarter back / face in shadow). HIM = Caius Thorne.
IMAGES = {
    "N01": ("new", "Inside a cramped old brass-panelled apartment elevator in a summer heatwave, a small dusty fan in the top corner, a woman with dark hair in a loose bun seen from behind standing beside a tall man in a black shirt with rolled sleeves who looks down at his phone; the only crimson is the glowing floor-indicator light above the doors", "HER HIM"),
    "N02": ("new", "Close-up of a tall dark-haired man in his mid-thirties in profile in an elevator, black shirt with sleeves rolled to the elbow, looking down at a phone, a faint knowing smile, sweat-damp heat, the phone screen glow is the crimson accent", "HIM"),
    "N03": ("new", "Extreme close-up of a man's eyes, the irises glowing ember red like coals for one second, heavy ink shadows, sweat on the brow; the eyes are the crimson accent", "HIM"),
    "N04": ("new", "Exterior of an old six-storey brick apartment building at night in a heatwave, iron fire escapes, open windows with box fans, heat haze over the street, one crimson neon sign glowing on the corner", ""),
    "N05": ("new", "A tiny closet recording booth at night lined with grey acoustic foam, a microphone with a pop filter on a boom arm, a laptop, headphones on a hook, and a small blank rectangular warning light box above the door glowing crimson", ""),
    "N06": ("new", "A woman with dark wavy hair in a loose bun seen from behind sitting at a microphone in a foam-lined closet booth at night, headphones on, script pages on a stand, a small glowing crimson light box above her", "HER"),
    "N07": ("new", "A man's knuckles knocking softly on a cracked plaster wall in a dark apartment at night, his black shirt sleeve rolled, a thin line of crimson light under a door behind him", "HIM"),
    "N08": ("new", "An old apartment lobby in the morning with rows of brass mailboxes, a tall dark-haired man walking past holding a paper coffee cup, a woman with dark hair in a loose bun in the foreground seen from behind; the coffee cup sleeve is crimson", "HER HIM"),
    "N09": ("new", "A tall dark-haired man stopping mid-step in an apartment hallway and turning his head back over his shoulder, his eyes glowing ember red, unsettling and amused; the eyes are the crimson accent", "HIM"),
    "N10": ("new", "A tar-paper apartment rooftop at night in a heatwave, dozens of people asleep on deck chairs and blankets, a wooden water tower, the city skyline glowing in hot haze; one crimson aircraft light on a distant tower", ""),
    "N11": ("new", "On a crowded night rooftop, a tall dark-haired man on a deck chair three chairs away choking on a bottle of water and glancing sideways, a woman with dark hair in a loose bun in the foreground deck chair seen from behind; the bottle cap is crimson", "HER HIM"),
    "N12": ("new", "An apartment hallway at night with a dark wooden door and a blank brass number plate, a woman's hand raised to knock, the hallway light flickering; the only crimson is the glow under the door", "HER"),
    "N13": ("new", "Inside a sparse dark apartment at night, a tall dark-haired man in a black shirt leaning back against a kitchen counter, arms folded, calmly explaining, a ceiling fan above, crimson neon light from the window striping the wall", "HIM"),
    "N14": ("new", "Close-up of the dark-haired man's slow dangerous smile, face half in shadow, a faint ember glow on his cheekbone as if from a fire below; the glow is the crimson accent", "HIM"),
    "N15": ("new", "A medieval friar-scholar in a hooded robe writing in a large manuscript by candlelight at a wooden desk in the 1260s, face hidden in the hood's shadow, only his hand and quill visible clearly, the ink is crimson", ""),
    "N16": ("new", "Extreme close-up of a woman's neck and jaw in profile in hot night light, a visible pulse at the throat, a bead of sweat, lips just out of frame, flushed skin rendered in crimson; face not shown", "HER"),
    "N17": ("new", "By the brass mailboxes in an old lobby, a tall dark-haired man smiling down at a woman with dark hair in a loose bun seen from behind, close and charged; a single crimson envelope in her hand", "HER HIM"),
    "N18": ("new", "A man's hand setting a tall glass of iced lemon water beside a microphone and script pages in a foam booth, condensation on the glass, a box fan turned toward the chair; the ice glints crimson from a warning light", "HIM"),
    "N19": ("new", "A tall dark-haired man sitting on the floor of a tiny foam-lined recording booth with the door open, back against the wall, head tilted, listening, a woman at the microphone seen from behind; crimson light from a small light box above", "HER HIM"),
    "N20": ("new", "Close-up of a man's relaxed hands, long fingers, rolled black sleeves, resting on his knee in low crimson light", "HIM"),
    "N21": ("new", "In a dark foam-lined booth, a woman with dark hair in a loose bun seen from behind, a tall man very close behind her not touching, his face near her hair, eyes lowered, the air charged; the only light is a small crimson light box", "HER HIM"),
    "N22": ("new", "A recording booth door swinging closed, crimson light spilling through the narrowing gap into a dark apartment", ""),
    "N23": ("new", "Afterwards in the dark, a rumpled bed by an open window with city light, a tall man's silhouette sitting up, his eyes faintly glowing ember red, a woman lying with her back to the viewer, sheet pulled up, fully modest; the eyes are the crimson accent", "HER HIM"),
    "N24": ("new", "A woman with dark hair in a loose bun seen in three-quarter back view at a microphone, one hand pressed to her throat, script pages trembling; crimson light from a small light box", "HER"),
    "N25": ("new", "A desk at night with a jar of honey, a steaming mug, a scattered packet of lozenges and an untouched microphone, total stillness; the mug is crimson", ""),
    "N26": ("new", "A phone buzzing face-up on a desk, ignored, a woman's hand pulled back from it, a man's hand resting on her shoulder from behind; the phone screen glow is crimson", "HER HIM"),
    "N27": ("new", "A tall dark-haired man laughing softly at a kitchen counter, looking at a silent woman seen from behind who hasn't spoken, intimate and wrong; a crimson glass of wine on the counter", "HER HIM"),
    "N28": ("new", "An ancient leather grimoire lying open on a table, pages covered in occult circle seals and sigils drawn in ink, no readable letters, one seal inked in crimson", ""),
    "N29": ("new", "A tiny dark recording booth at 3 a.m., a woman with dark hair in a loose bun sitting alone seen from behind, head bowed, only lit by a small crimson light box", "HER"),
    "N30": ("new", "A man's silhouette on the other side of a thin plaster wall, his mouth close to the wall as if whispering through it, dark apartment; crimson light behind him", "HIM"),
    "N31": ("new", "Extreme close-up of a woman's mouth open in a silent scream and her hand clutching her throat, upper face cut off by deep shadow; her lips are the crimson accent", "HER"),
    "N32": ("new", "A dark apartment hallway at night, the door opposite opening and spilling hot crimson light across the floorboards", ""),
    "N33": ("new", "Seen from inside a tiny booth looking out, a tall dark-haired man kneeling in the doorway, looking up with ember red eyes, tender and terrible, lit from above by crimson light", "HIM"),
    "N34": ("new", "Close-up of a man's hand taking a woman's hand in the dark, fingers interlacing, warm crimson light on the skin", "HER HIM"),
    "N35": ("new", "A violent summer thunderstorm breaking over a city skyline at night, rain sheeting down, lightning forking between towers; one crimson neon sign below", ""),
    "N36": ("new", "A doctor in a white coat with a head lamp examining a seated woman's throat, the woman seen from behind with dark hair in a loose bun, clinical cold light; the only crimson is the light on the doctor's head lamp", "HER"),
    "N37": ("new", "Inside the same old brass apartment elevator on a cool rainy night, a tall dark-haired man taking the hand of a woman with dark hair in a loose bun seen from behind; the crimson floor-indicator light glows above the doors", "HER HIM"),
    "N38": ("new", "An empty foam-lined recording booth at night, headphones resting on the chair, nobody there, the small light box above the door glowing crimson by itself", ""),
    "N39": ("new", "In the doorway of a dark booth, a tall man standing close behind a woman with dark hair in a loose bun seen from behind as she faces a microphone, his ember red eyes looking straight at the viewer over her shoulder; the eyes are the crimson accent", "HER HIM"),
    "ep1/N33": ("library", "An antique leather-bound novel lying open on a candlelit desk, crimson ribbon bookmark", ""),
}
ep.images = IMAGES

# ---------------------------------------------------------------- beats
# --- cold open: the elevator
beat(0, img("N01"), sfx=[(0, "city-bed-start", 0.3), (W(0, "elevator"), "elevator-ding", 0.35)], accent=["elevator"], layout="wide")
beat(1, img("N02"), accent=["Caius", "Thorne."])
beat(2, img("N04"), accent=["6B."], layout="wide")
beat(3, img("N02", "close:0.6,0.4"), layout="inset", accent=["nine"])
beat(4, img("N02", "close:0.45,0.7"), accent=["cedar", "matches."])
beat(5, img("N01", "close:0.85,0.15"), at=[(W(5, "hundred"), g("thermo", 103), "inset")], accent=["hundred", "three"])
beat(6, img("N01", "close:0.88,0.12"), accent=["heat"])
beat(7, img("N16", "close:0.5,0.4"), sfx=[(W(7, "God"), "breath-in", 0.35)], accent=["God,", "smells", "good."])
beat(8, img("N02", "close:0.4,0.6"), accent=["phone."])
beat(9, img("N14"), sfx=[(0, "sting", 0.35)], accent=["Thank", "you,\""])
beat(10, img("N01"), accent=["never"], layout="reveal")
beat(11, img("N37", "close:0.5,0.2"), sfx=[(0, "elevator-ding", 0.4)], accent=["six."])
beat(12, img("N01", "close:0.3,0.5"), accent=["holds"])
beat(13, img("N02", "close:0.55,0.35"), accent=["wrong."])
beat(14, img("N02", "close:0.6,0.3"), layout="inset", accent=["brown."])
beat(15, img("N03"), sfx=[(0, "drone-hit", 0.45)], accent=["Ember", "red."])
beat(16, img("N03", "close:0.5,0.5"), accent=["brown"])
beat(17, img("N09", "close:0.6,0.4"), accent=["neighbor,\""])
# --- who you are, the deadline, the planted thought
beat(18, img("N06"), accent=["twenty-seven."])
beat(19, img("N05"), at=[(W(19, "two"), g("clock", "2:00"), "inset"), (W(19, "twelve"), g("calendar", {"month": "AUGUST", "day": 2, "left": "12 days left"}), "inset"),
                         (W(19, "novel"), img("ep1/N33", "close:0.5,0.5"), "inset")],
     sfx=[(W(19, "twelve"), "page-riffle", 0.35)], accent=["audiobooks", "two", "twelve", "days"])
beat(20, img("N06", "close:0.5,0.4"), accent=["every", "night,"])
beat(21, img("N29", "close:0.5,0.5"), accent=["three", "years."])
beat(22, img("N29"), sfx=[(0, "low-swell", 0.35)], accent=["Please."], note="the planted thought")
beat(23, img("N29", "close:0.45,0.45"), accent=["listen"])
# --- night one: the knock
beat(24, g("onair", "on"), sfx=[(W(24, "buzzes"), "on-air-buzz", 0.45), (W(24, "knocks"), "wall-knock", 0.5)], accent=["On", "Air", "knocks"])
beat(25, img("N07"), sfx=[(0, "wall-knock", 0.45)], accent=["Three"])
beat(26, img("N12", "close:0.55,0.4"), layout="inset", accent=["6B."])
beat(27, img("N06", "close:0.6,0.3"), at=[(W(27, "two"), g("clock", "2:00"), "inset")], accent=["two"])
beat(28, img("N30"), accent=["plaster."])
beat(29, img("N07", "close:0.5,0.5"), accent=["sleep."])
beat(30, img("N14", "close:0.5,0.6"), accent=["beautifully,"])
beat(31, img("N05"), sfx=[(0, "sting", 0.35)], accent=["hadn't", "started"], layout="reveal")
# --- day two: the test
beat(32, img("N08"), at=[(0, g("calendar", {"month": "AUGUST", "day": 3, "left": "11 days left"}), "inset")], accent=["Day", "two,"], layout="wide")
beat(33, img("N08", "close:0.25,0.6"), accent=["number."])
beat(34, g("num", "814"), accent=["Eight", "fourteen."])
beat(35, img("N08", "close:0.7,0.45"), sfx=[(0, "footsteps", 0.3)], accent=["coffee."])
beat(36, img("N09", "close:0.5,0.5"), accent=["\"Eight-fourteen,\""])
beat(37, img("N14", "close:0.55,0.65"), layout="inset", accent=["random.\""])
beat(38, img("N08", "close:0.3,0.5"), accent=["what"])
beat(39, img("N09"), accent=["stops."])
beat(40, img("N03"), sfx=[(0, "drone-hit", 0.4)], accent=["red."], layout="reveal")
beat(41, img("N09", "close:0.6,0.35"), accent=["properly,\"", "answer.\""])
# --- day three: the roof
beat(42, img("N10"), at=[(0, g("calendar", {"month": "AUGUST", "day": 4, "left": "10 days left"}), "inset")], accent=["roof"], layout="wide")
beat(43, img("N10", "close:0.4,0.65"), accent=["Forty"])
beat(44, img("N11", "close:0.7,0.5"), accent=["three"])
beat(45, img("N11", "close:0.25,0.6"), accent=["never,", "ever"])
beat(46, img("N11", "close:0.3,0.55"), layout="inset", accent=["see."])
beat(47, img("N11"), accent=["chokes"])
beat(48, img("N10", "close:0.6,0.6"), accent=["Nobody"])
beat(49, img("N11", "close:0.75,0.45"), accent=["only", "one"])
# --- the rules
beat(50, img("N12"), sfx=[(W(50, "knock"), "wall-knock", 0.45)], accent=["6B."], layout="wide")
beat(51, img("N13"), accent=["rules"])
beat(52, img("N13", "close:0.55,0.35"), accent=["every", "only", "yours."])
beat(53, img("N13", "close:0.5,0.4"), layout="inset", accent=["can't", "lie."])
beat(54, img("N14", "close:0.5,0.5"), accent=["little."])
beat(55, img("N14"), sfx=[(W(55, "true"), "whoosh-dark", 0.35)], accent=["true", "name", "out", "loud,"])
beat(56, img("N13", "close:0.3,0.5"), layout="inset", accent=["where?\""])
beat(57, img("N14", "close:0.5,0.55"), accent=["hotter"])
beat(58, img("N06", "close:0.5,0.35"), accent=["only", "my"])
beat(59, img("N14"), accent=["smiles."])
beat(60, img("N13", "close:0.55,0.35"), accent=["right", "question."])
beat(61, img("N14", "close:0.5,0.6"), layout="inset", accent=["later.\""])
# --- real fact 1: Aquinas
beat(62, img("N15"), sfx=[(0, "quill", 0.3)], accent=["real"])
beat(63, img("N15", "close:0.6,0.6"), at=[(W(63, "1260s"), g("year", "1260s"), "inset")], accent=["1260s,", "Aquinas", "can't"])
beat(64, img("N15", "close:0.4,0.4"), accent=["Only", "God"])
beat(65, img("N16"), accent=["body"])
beat(66, img("N16", "close:0.5,0.55"), accent=["pulse."])
beat(67, img("N16", "close:0.6,0.25"), accent=["breath."])
beat(68, img("N16", "close:0.45,0.3"), accent=["color"])
beat(69, img("N03", "close:0.5,0.5"), sfx=[(W(69, "listening"), "drone-hit", 0.4)], accent=["wrong,", "something", "else."], layout="reveal")
# --- days four and five: it's kind of great
beat(70, img("N17"), at=[(0, g("calendar", {"month": "AUGUST", "day": 5, "left": "9 days left"}), "inset")], accent=["sentences."])
beat(71, img("N17", "close:0.65,0.35"), accent=["thoughts."])
beat(72, img("N17", "close:0.35,0.6"), accent=["happy"])
beat(73, img("N17", "close:0.7,0.3"), accent=["\"Probably", "not,\""])
beat(74, img("N14", "close:0.5,0.55"), layout="inset", accent=["anyway.\""])
beat(75, img("N18"), at=[(0, g("calendar", {"month": "AUGUST", "day": 6, "left": "8 days left"}), "inset")], sfx=[(W(75, "lemon"), "glass-shimmer", 0.3)], accent=["thirsty."])
beat(76, img("N18", "close:0.8,0.5"), accent=["hot."])
beat(77, img("N06", "close:0.5,0.4"), accent=["most", "anyone"])
beat(78, img("N06"), accent=["stop."])
# --- day six: the booth
beat(79, img("N04", "close:0.5,0.5"), at=[(0, g("calendar", {"month": "AUGUST", "day": 7, "left": "7 days left"}), "inset")], accent=["record."], layout="wide")
beat(80, g("thermo", 98), accent=["Ninety-eight", "midnight."])
beat(81, img("N19"), accent=["floor", "twenty-two."])
beat(82, img("N19", "close:0.3,0.5"), accent=["place."])
beat(83, img("N19", "close:0.35,0.45"), layout="inset", accent=["Every"])
beat(84, img("N20"), accent=["hands."])
beat(85, img("N19", "close:0.7,0.6"), at=[(W(85, "two-twelve"), g("num", "212"), "inset")], sfx=[(0, "page-turn", 0.3)], accent=["two-twelve,\""])
beat(86, img("N19", "close:0.7,0.55"), accent=["Third"])
beat(87, img("N14", "close:0.5,0.55"), layout="inset", accent=["yes."])
beat(88, img("N03", "close:0.5,0.5"), accent=["noticed.\""])
beat(89, img("N21", "close:0.4,0.5"), sfx=[(0, "heartbeat-slow", 0.35)], accent=["stop"])
beat(90, img("N21"), accent=["doesn't"])
beat(91, img("N21", "close:0.55,0.4"), accent=["waits."])
beat(92, img("N21", "close:0.5,0.35"), accent=["hear"])
beat(93, img("N20", "close:0.5,0.5"), layout="inset", accent=["never"])
beat(94, img("N21", "close:0.6,0.3"), sfx=[(W(94, "stops"), "breath-in", 0.3)], accent=["exactly"])
beat(95, img("N21", "close:0.45,0.45"), accent=["change"])
beat(96, img("N22"), sfx=[(0, "door-open", 0.3)], accent=["do."], note="fade to black (implied)")
beat(97, img("N22", "close:0.5,0.5"), sfx=[(0, "heartbeat", 0.4)], accent=["hears"])
beat(98, img("N23"), accent=["eyes."])
beat(99, img("N23", "close:0.3,0.35"), accent=["think", "me.\""])
beat(100, img("N03", "close:0.5,0.5"), layout="inset", accent=["constantly.\""])
beat(101, img("N23", "close:0.45,0.5"), accent=["constantly.\""])
# --- the cost: her voice
beat(102, img("N24"), at=[(0, g("calendar", {"month": "AUGUST", "day": 8, "left": "6 days left"}), "inset")], sfx=[(0, "low-swell", 0.35)], accent=["cracks", "\"morning.\""])
beat(103, g("waveform", 0.6), at=[(0, g("calendar", {"month": "AUGUST", "day": 9, "left": "5 days left"}), "inset")], accent=["rasps."])
beat(104, g("phone", {"app": "Mail", "from": "Dana · producer", "text": "Love the new texture. Very sultry. Keep it."}), accent=["sultry,"])
beat(105, img("N25", "close:0.25,0.8"), at=[(0, g("calendar", {"month": "AUGUST", "day": 10, "left": "4 days left"}), "inset")], accent=["twenty", "silence."])
beat(106, img("N25", "close:0.7,0.8"), accent=["Nothing"])
beat(107, g("waveform", 0.18), at=[(0, g("calendar", {"month": "AUGUST", "day": 11, "left": "3 days left"}), "inset")], accent=["whisper."])
beat(108, g("phone", {"app": "Incoming call", "from": "Mia (sister)", "text": "Calling…", "kind": "call"}), accent=["sister"])
beat(109, img("N26"), accent=["ring."])
beat(110, img("N26", "close:0.7,0.35"), accent=["already", "knowing."])
beat(111, img("N24", "close:0.5,0.45"), accent=["\"please,"])
beat(112, img("N38", "close:0.5,0.25"), layout="inset", accent=["always"])
beat(113, img("N27"), accent=["quieter", "more"])
beat(114, img("N27", "close:0.4,0.4"), accent=["finished"])
beat(115, img("N27", "close:0.35,0.35"), accent=["laughs", "haven't"])
beat(116, g("waveform", 0.04), accent=["single", "forty"])
beat(117, img("N03"), sfx=[(0, "sting", 0.4)], accent=["needed"], layout="reveal")
# --- real fact 2: the Lesser Key
beat(118, img("N28"), sfx=[(0, "book-open", 0.35)], accent=["another"])
beat(119, img("N28", "close:0.5,0.5"), at=[(W(119, "seventy-two"), g("num", "72"), "inset")], sfx=[(W(119, "seventy-two"), "page-riffle", 0.3)], accent=["Lesser", "Key", "seventy-two"])
beat(120, img("N28", "close:0.35,0.4"), accent=["simple."])
beat(121, img("N28", "close:0.6,0.55"), accent=["name,", "power"])
# --- day eleven: the name
beat(122, g("calendar", {"month": "AUGUST", "day": 13, "left": "due tomorrow"}), sfx=[(0, "clock-tick", 0.35)], accent=["eleven."])
beat(123, g("clock", "12:00"), accent=["noon"])
beat(124, img("N29", "close:0.5,0.4"), accent=["Nine"])
beat(125, g("waveform", 0.0), accent=["voice."])
beat(126, img("N29"), at=[(W(126, "three"), g("clock", "3:00"), "inset")], accent=["three", "dark", "question."])
beat(127, img("N29", "close:0.5,0.45"), accent=["real", "name?"])
beat(128, img("N30"), accent=["can't", "lie,", "tells"])
beat(129, img("N30", "close:0.5,0.5"), accent=["wall."])
beat(130, img("N07", "close:0.5,0.45"), layout="inset", accent=["syllable."])
beat(131, img("N31", "close:0.5,0.6"), sfx=[(0, "breath-in", 0.35)], accent=["mouth"])
beat(132, img("N31"), accent=["Nothing"])
beat(133, g("waveform", 0.0), accent=["whisper."])
beat(134, img("N31", "close:0.45,0.75"), accent=["breath"])
beat(135, img("N29", "close:0.5,0.5"), accent=["think"])
beat(136, img("N31", "close:0.5,0.5"), sfx=[(W(136, "scream"), "drone-hit", 0.45)], accent=["scream", "over"])
beat(137, img("N28", "close:0.5,0.5"), accent=["names", "out", "loud."])
beat(138, img("N29", "close:0.45,0.4"), accent=["other"])
beat(139, img("N29", "close:0.55,0.45"), layout="inset", accent=["right"])
beat(140, img("N06", "close:0.5,0.35"), accent=["only", "my"])
beat(141, img("N29"), accent=["me?"])
# --- the twist
beat(142, img("N32"), sfx=[(0, "door-open", 0.4)], accent=["6B"], layout="wide")
beat(143, img("N32", "close:0.4,0.5"), sfx=[(0, "creak", 0.35)], accent=["yours."])
beat(144, img("N33"), sfx=[(0, "kneel", 0.4)], accent=["kneels", "On", "Air"])
beat(145, img("N33", "close:0.5,0.35"), accent=["Aquinas", "right,\""])
beat(146, img("N15", "close:0.5,0.5"), layout="inset", accent=["can't"])
beat(147, img("N33", "close:0.5,0.4"), accent=["never"])
beat(148, img("N33", "close:0.45,0.3"), accent=["said", "me.\""])
beat(149, img("N06"), sfx=[(0, "whoosh-dark", 0.35)], accent=["three", "years,", "same"], note="flashback to every night at the mic")
beat(150, img("N29", "close:0.5,0.5"), accent=["dark."])
beat(151, img("N05", "close:0.5,0.3"), accent=["anyone."])
beat(152, img("N29"), accent=["Please."])
beat(153, img("N06", "close:0.5,0.45"), accent=["listen"])
beat(154, img("N34"), accent=["hand."])
beat(155, img("N33", "close:0.5,0.4"), sfx=[(0, "sting", 0.45)], accent=["someone.\""], layout="reveal")
beat(156, img("N03"), sfx=[(0, "drone-hit", 0.45)], accent=["red"])
beat(157, img("N03", "close:0.5,0.5"), accent=["don't"])
beat(158, img("N29", "close:0.5,0.5"), accent=["call"])
beat(159, g("num", "1,095"), sfx=[(0, "page-riffle", 0.3)], accent=["thousand", "ninety-five"])
beat(160, img("N39"), sfx=[(0, "low-swell", 0.4)], accent=["heard,", "nobody", "ever"], layout="reveal")
# --- aftermath
beat(161, g("phone", {"app": "New release", "from": "Your audiobook", "text": "Out now · 40 chapters · 14 hours"}), accent=["on", "time."])
beat(162, img("ep1/N33", "close:0.5,0.5"), layout="inset", accent=["Forty"])
beat(163, g("waveform", 0.8), accent=["Fourteen"])
beat(164, img("N06", "close:0.5,0.4"), accent=["your", "voice."])
beat(165, img("N38"), accent=["never", "last", "nine."])
beat(166, g("phone", {"app": "Reviews", "from": "4.9 out of 5", "text": "Her best performance yet.", "kind": "review"}), accent=["best"])
beat(167, g("num", "4.9"), accent=["Four", "nine"])
beat(168, g("phone", {"app": "Reviews", "from": "★★★★★", "text": "It sounds like the narrator is in love.", "kind": "review"}), accent=["in", "love."])
beat(169, img("N35"), at=[(W(169, "heatwave"), g("clock", "3:12"), "inset")], sfx=[(W(169, "breaks"), "thunder", 0.5)], accent=["3:12", "breaks."], layout="wide")
beat(170, img("N35", "close:0.5,0.4"), sfx=[(0, "thunder", 0.35)], accent=["Thunder"])
beat(171, img("N36"), accent=["nothing", "wrong"])
beat(172, img("N36", "close:0.4,0.35"), accent=["Nothing"])
# --- back in the elevator
beat(173, img("N37"), sfx=[(0, "elevator-ding", 0.35)], accent=["elevator"], layout="wide")
beat(174, img("N37", "close:0.5,0.2"), accent=["cool."])
beat(175, img("N16", "close:0.5,0.4"), accent=["God,", "smells", "good."])
beat(176, img("N14"), accent=["\"Thank", "you,\""])
beat(177, img("N34"), accent=["already", "knows"])
# --- the button
beat(178, img("N38"), at=[(W(178, "turns"), g("onair", "flicker"), "inset")], sfx=[(W(178, "turns"), "on-air-buzz", 0.45)], accent=["On", "Air", "itself."])
beat(179, img("N38", "close:0.5,0.6"), accent=["Nobody's"])
beat(180, img("N38", "close:0.5,0.3"), layout="inset", accent=["needs"])
beat(181, img("N39"), sfx=[(0, "drone-hit", 0.45)], accent=["only", "one"], layout="reveal")
beat(182, img("N39", "close:0.6,0.3"), accent=["point.\""])
beat(183, img("N39", "close:0.5,0.4"), sfx=[(0, "low-swell", 0.4)], accent=["every", "thought", "stay?"], note="hold, then end screen")

SFX_LABEL = {
    "city-bed-start": "city heatwave ambience starts", "elevator-ding": "old elevator ding", "breath-in": "soft breath in",
    "sting": "dark sting", "drone-hit": "deep drone hit", "page-riffle": "pages riffle", "low-swell": "low swell",
    "on-air-buzz": "On Air light buzzes on", "wall-knock": "three soft knocks on plaster", "footsteps": "footsteps",
    "whoosh-dark": "dark whoosh", "quill": "pen scratch", "glass-shimmer": "ice clinks in a glass", "page-turn": "page turn",
    "heartbeat-slow": "slow heartbeat", "door-open": "door", "heartbeat": "heartbeat", "book-open": "heavy book opens",
    "clock-tick": "clock ticks", "creak": "floorboard creak", "kneel": "kneel", "thunder": "thunder breaks the heat",
}
ep.sfx_labels = SFX_LABEL

# ---------------------------------------------------------------- effects (by sentence)
V = [vignette()]
ep.fx({
    5: [warm()], 79: [warm()], 80: [warm()],                    # the heat
    15: V, 40: V, 117: V, 132: V, 156: V, 160: V, 181: V, 183: V,
    24: [glow(50, 45)], 178: [glow(50, 20)],                    # the On Air light comes on
    66: [heartbeat(1)],                                         # "Your pulse."
    96: [dark(0)],                                              # fade to black, implied
    136: [shiver(8)],                                           # screaming inside
    149: [flashback()], 150: [flashback()], 151: [flashback()], 152: [flashback()], 153: [flashback()],
})

# ---------------------------------------------------------------- episode settings
ep.settings(
    endscreen={"seconds": 15, "prompt": "Would you let him stay?"},
    outdoor=["N04", "N10", "N11", "N35"],   # exteriors and the rooftop: louder city
    snow=[],
    # lettering drawn in code over the generated art (% of the image), measured from the images
    plates={**{k: [{"left": l, "top": t, "w": w, "h": h, "text": "ON AIR", "size": round(w * 18 / 4.3), "spacing": 2}]
               for k, (l, t, w, h) in {"N05": (55.0, 2.9, 10.5, 9.6), "N06": (84.3, 3.5, 6.4, 8.9), "N19": (84.6, 1.8, 6.2, 6.1),
                                       "N21": (68.1, 5.6, 7.5, 8.8), "N24": (60.2, 5.8, 14.8, 11.0), "N29": (75.9, 3.1, 7.6, 6.9),
                                       "N38": (78.8, 7.2, 8.8, 6.7)}.items()},
            "N12": [{"left": 70.6, "top": 9.2, "w": 6.6, "h": 5.8, "text": "6B", "size": 40, "bg": "transparent", "color": "#141414", "border": False, "spacing": 4}]},
    sound={
        "ambience": {"name": "city-heat", "outdoor": 0.24, "indoor": 0.09},
        "beds": [],
        "silence": [[(132, 0), (135, 0)]],  # "Nothing comes out. Not a whisper. Not a breath of a word."
        "alias": {},
        "bed_markers": ["city-bed-start"],
    },
)

ep.write()
