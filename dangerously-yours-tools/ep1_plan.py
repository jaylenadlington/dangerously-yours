"""Dangerously Yours, Episode 1: scene-by-scene plan (data only; the logic is in planlib.py).

Run:  python3 dangerously-yours-tools/ep1_plan.py
Writes dangerously-yours-ep1-plan.json/.md and src/dangerously-yours/ep1/plan.json.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planlib import Episode, dark, breath, frost, vignette, glow, heartbeat, warm, flashback, shiver

ep = Episode(1, "What If You Got Snowed In With Your Crush… and He Was a Vampire?")
beat, img, g = ep.beat, ep.img, ep.g

# E* = already made in the style test. N* = new. Prompts get the house prefix
# from dangerously-yours.md at generation time. HER = heroine ref, HIM = Silas ref.
IMAGES = {
    "E1": ("existing", "The inn at dusk in a blizzard, one crimson window", ""),
    "E2": ("existing", "Road barrier across the mountain pass, crimson lamp", ""),
    "E3": ("existing", "You at the front desk, from behind, crimson desk bell", "HER"),
    "E4": ("existing", "Vast mountains at night, tiny inn with a crimson window", ""),
    "E5": ("existing", "Key board, one empty hook with a crimson tag", ""),
    "E6": ("existing", "Silas at the top of the stairs beside Room 9's door", "HIM"),
    "N01": ("new", "The inn lobby at night: an electric chandelier and desk lamp just going dark, deep shadows rushing in, the lamp bulb's last glow crimson", ""),
    "N02": ("new", "Close-up of a woman's hands striking a match and lighting a candle in total darkness, the match flame crimson, hard light on her fingers", "HER"),
    "N03": ("new", "Across a dark front desk, a tall pale man with long dark hair suddenly visible in the candle's glow, eyes catching the light, face half in shadow, unsettling stillness", "HIM"),
    "N04": ("new", "An empty dark wooden staircase in an old inn, no one on it, deep shadow, a single crimson stair runner", ""),
    "N05": ("new", "Extreme close-up of a woman's lips and chin in profile in cold candlelight, a soft white cloud of breath leaving her mouth, the rest of her face in shadow", "HER"),
    "N06": ("new", "Extreme close-up of a pale man's lips and jaw in profile in the same cold candlelight, no breath cloud at all, perfectly still, a faint crimson tint on the lips", "HIM"),
    "N07": ("new", "Medium shot of the pale man with long dark hair and a long black coat leaning on the front desk toward the viewer, candle between, polite and unsettling", "HIM"),
    "N08": ("new", "A heavy dark wooden door at the end of an inn corridor, warm crimson firelight glowing in the gap beneath it", ""),
    "N09": ("new", "Inside a manager's suite: a roaring stone fireplace, armchair, heavy curtains, snow at the window, the fire's flames the only crimson", ""),
    "N10": ("new", "A single old wooden bed with heavy quilts and one pillow in a firelit room, the quilt crimson, the only bed", ""),
    "N11": ("new", "The pale man standing exactly at a room's threshold, the tips of his shoes on the line of the doorframe, as if stopped by invisible glass, low angle", "HIM"),
    "N12": ("new", "Over-the-shoulder from behind a woman with dark hair in a loose bun standing inside a firelit room, looking at the pale man waiting in the dark doorway", "HER HIM"),
    "N13": ("new", "Extreme close-up of the pale man's slow smile, the tip of one sharp canine just visible, crimson lips, eyes out of frame", "HIM"),
    "N14": ("new", "A single candle flame bending sideways toward a dark figure's coat at the edge of frame, as if pulled, the flame crimson", ""),
    "N15": ("new", "Far down a buried mountain road, a snowplow's headlights stuck and smothered in the blizzard, tiny and distant, crimson tail lights", ""),
    "N16": ("new", "Seen from outside in the snow: the inn's one lit window with two silhouettes inside, a woman and a tall man, firelight crimson", ""),
    "N17": ("new", "A pale long-fingered hand holding an antique room key with a crimson tag, dangling it, dark background", "HIM"),
    "N18": ("new", "Three months earlier, autumn night: the tall pale man in a long black coat arriving at the inn's front steps carrying an old leather suitcase, dead leaves, crimson maple leaf", "HIM"),
    "N19": ("new", "A pale hand sliding a few old banknotes across a wooden front desk, an old crimson wax-sealed envelope beside it", "HIM"),
    "N20": ("new", "Sunset light through a tall window falling across the inn's staircase, the long shadow of a man on the stairs, the setting sun a crimson disc", ""),
    "N21": ("new", "A woman seen from behind at the front desk late at night, chin propped on her hand, glancing toward the empty staircase, a crimson candle", "HER"),
    "N22": ("new", "A full plate with a muffin and a cup of tea, untouched, in front of a pale man's folded hands, the tea crimson", "HIM"),
    "N23": ("new", "The pale man standing awake at a dark window at 3 in the morning, a neatly made bed untouched behind him, moonlight", "HIM"),
    "N24": ("new", "A black night window used as a mirror: it reflects a woman holding a candle, but the space beside her where a man stands reflects nothing, crimson candle flame", "HER"),
    "N25": ("new", "Close-up of a woman's warm hand touching a pale man's hand on a table, his fingers dusted with frost, the contrast stark", "HER HIM"),
    "N26": ("new", "A pale man's hand rendered like a cold marble statue, fine cracks and veins of stone, candlelight", "HIM"),
    "N27": ("new", "Over-the-shoulder from behind the woman with dark hair in a loose bun, facing the pale man who sits by the fire, she points at him accusingly", "HER HIM"),
    "N28": ("new", "Close-up of the pale man by the fire, amused, one eyebrow raised, dry smile, firelight crimson on one side of his face", "HIM"),
    "N29": ("new", "The pale man by the fireplace counting rules on long pale fingers, explaining calmly, shadows on the wall behind him", "HIM"),
    "N30": ("new", "A thin blade of sunlight through a gap in heavy curtains falling across a pale hand, the skin smoking and blistering at the edge of the light, crimson burn", "HIM"),
    "N31": ("new", "An empty crystal glass on a side table with dark crimson dregs at the bottom, dust on the rim, three months unused", ""),
    "N32": ("new", "Extreme close-up of the pale man's eyes staring a little too long, candlelight in the irises, intense and unreadable, crimson rim to the irises", "HIM"),
    "N33": ("new", "An antique leather-bound Victorian novel lying open on a candlelit desk, no readable text, a crimson ribbon bookmark", ""),
    "N34": ("new", "A Victorian writer's hand holding a quill, writing by gaslight at a cluttered desk in 1890s London, only the hand and paper visible, crimson ink", ""),
    "N35": ("new", "A Victorian front door at night left slightly ajar, a long shadow of a man stopped on the doorstep, a hand inside beckoning, crimson door knocker", ""),
    "N36": ("new", "A man's shadow sliding freely along the walls through several open doorways of a dark house, unstopped, crimson light from one room", ""),
    "N37": ("new", "An old battery-powered radio glowing on a table in a dark firelit room, its tuning dial glowing crimson", ""),
    "N38": ("new", "A frosted window from inside a dark room, thick ice creeping over the panes, cold moonlight", ""),
    "N39": ("new", "A woman seen from behind huddled in two heavy quilts on a bed, shoulders hunched and shivering, dark hair in a loose bun, the quilt crimson", "HER"),
    "N40": ("new", "The pale man sitting in an armchair by the fire, legs crossed, utterly relaxed and patient, like a man waiting for a bus, firelight crimson", "HIM"),
    "N41": ("new", "A tall inn window at noon showing a total white-out blizzard, snow slamming against the glass, nothing visible outside", ""),
    "N42": ("new", "A small inn kitchen before dawn: a woman seen from behind at an old gas stove taking a tray of poppy-seed muffins out, the gas flame crimson", "HER"),
    "N43": ("new", "The pale man leaning in the kitchen doorway watching her bake, arms folded, soft attentive expression, warm kitchen light", "HIM"),
    "N44": ("new", "Two figures across a small kitchen table with one candle between them, the woman's back to the viewer, the man leaning in listening, crimson candle", "HER HIM"),
    "N45": ("new", "A window behind the pale man's shoulder growing delicate feathers of frost, spreading across the glass, the man in the foreground in soft focus", "HIM"),
    "N46": ("new", "A fireplace with the last embers dying to black, an empty log basket beside it, a thin crimson glow in the ash", ""),
    "N47": ("new", "A woman seen from behind in bed lifting the corner of a heavy quilt, inviting, firelight almost gone, the quilt crimson", "HER"),
    "N48": ("new", "The pale man standing perfectly still in the dark by a dead fireplace, rigid as a statue, faint moonlight", "HIM"),
    "N49": ("new", "The pale man lying stiffly on top of the covers of a bed with his arms crossed over his chest like a body in a coffin, the woman under the quilt beside him seen from behind, comic and eerie", "HER HIM"),
    "N50": ("new", "Close-up of a woman's warm hand laid flat on a man's chest over his dark shirt, in near darkness, a faint crimson glow beneath her palm", "HER HIM"),
    "N51": ("new", "The pale man lying on a pillow in profile, eyes wide open in quiet astonishment, moonlight on his face", "HIM"),
    "N52": ("new", "A bedroom window covered in a large fern of frost spreading from the centre to the frame, moonlight behind it", ""),
    "N53": ("new", "Extreme close-up of one of the pale man's eyes in darkness, the iris ringed with crimson, soft and dangerous", "HIM"),
    "N54": ("new", "In darkness, the pale man's face close to the side of a woman's neck from behind her, her dark hair in a loose bun, his eyes closed, tender and dangerous, implied intimacy, tasteful", "HER HIM"),
    "N55": ("new", "Wide shot of two silhouettes lying in a bed against a frosted moonlit window, still and close", ""),
    "N56": ("new", "The old radio glowing in the foreground on a nightstand, the couple's silhouettes in bed blurred in the background, crimson dial", ""),
    "N57": ("new", "A woman's hand on a quilt at dawn, fingers pale and stiff, nails tinted grey-blue, cold light", "HER"),
    "N58": ("new", "A fireplace roaring again with fresh logs, bright flames crimson, the room otherwise cold and grey", ""),
    "N59": ("new", "From behind, a woman standing at an old bathroom sink in candlelight, leaning toward a mirror, her reflection in shadow, the mirror edges fogged", "HER"),
    "N60": ("new", "Close-up of a mirror with no breath fog at all on its clear glass, a candle flame reflected crimson", ""),
    "N61": ("new", "An old leather-bound hotel guest book lying open on the front desk by candlelight, yellowed pages with blank lines, a crimson ribbon", ""),
    "N62": ("new", "An empty chair behind an old front desk, a clerk's coat still on the hook, a cold cup of tea, dust, crimson scarf on the hook", ""),
    "N63": ("new", "An old folklore book open to a woodcut-style illustration of a village grave at night, no readable text, crimson ribbon", ""),
    "N64": ("new", "An old Eastern European village graveyard in snow at night, crooked wooden crosses, a small church behind, crimson lantern", ""),
    "N65": ("new", "A hand scattering a stream of tiny dark seeds over a snowy grave mound, the seeds falling like dust, crimson cloth sleeve", ""),
    "N66": ("new", "A shadowy crouching figure at a grave compulsively picking up seeds one by one, hunched, eerie, crimson eyes", ""),
    "N67": ("new", "A large paper sack of poppy seeds on a kitchen counter tied with crimson string, a measuring scoop beside it", ""),
    "N68": ("new", "A paper sack pouring a stream of tiny black poppy seeds across the floorboards of a doorway in a line, candlelight", "HER"),
    "N69": ("new", "Macro close-up of thousands of tiny black poppy seeds scattered on pale wooden floorboards", ""),
    "N70": ("new", "From behind, a woman sitting on the edge of a bed facing a closed door, holding a candle in both hands, waiting, dark hair in a loose bun, crimson candle", "HER"),
    "N71": ("new", "A man's long shadow climbing a dark staircase toward the viewer, no figure visible yet", ""),
    "N72": ("new", "Low angle at floor level: a man's polished black shoes stopping right at the edge of a line of black seeds across a doorway", "HIM"),
    "N73": ("new", "The pale man looking down at the floor, face lit from below by candlelight, a look of dawning dismay", "HIM"),
    "N74": ("new", "The pale man kneeling at a doorway over a line of scattered seeds, his long black coat pooling on the floor, head bowed", "HIM"),
    "N75": ("new", "Close-up of a long pale finger touching tiny black seeds one at a time on the floorboards, counting", "HIM"),
    "N76": ("new", "From behind, a woman standing just inside a doorway with her arms wrapped around herself, shivering, looking down at the kneeling man, her bare neck unmarked", "HER HIM"),
    "N77": ("new", "Spring thaw: a young woman with a suitcase walking away down a muddy melting mountain road at dawn, seen from behind, the inn behind her, crimson scarf", ""),
    "N78": ("new", "The kneeling pale man's face straining with effort, jaw clenched, a single crimson vein at his temple, sweat", "HIM"),
    "N79": ("new", "The pale man looking up from the floor directly at the viewer, full face visible for the first time, crimson eyes, devastating and calm", "HIM"),
    "N80": ("new", "Double-exposure ink image: a tall man's shadow inside the silhouette of a woman's body, a crimson heart where they overlap", ""),
    "N81": ("new", "From behind, a woman asleep in bed while a tall man's shadow passes over her on the wall, moonlight", "HER"),
    "N82": ("new", "Close-up of a woman's wrist with veins showing through pale skin, tiny frost crystals on the skin, a crimson tint in the veins", "HER"),
    "N83": ("new", "A worn broom leaning untouched against a doorframe beside a line of black seeds on the floor", ""),
    "N84": ("new", "Bright noon sunlight on a snowy mountain slope after a storm, warm and empty, the sun crimson", ""),
    "N85": ("new", "Dawn: a big snowplow with headlights blazing arriving in front of the inn, snow flying from its blade, crimson beacon light", ""),
    "N86": ("new", "A burly bearded snowplow driver in winter gear standing at the inn's front door talking and gesturing at the drifts, crimson hat", ""),
    "N87": ("new", "The inn's upstairs hallway in daylight, completely empty, a dark wooden door with a small blank plate, no one there", ""),
    "N88": ("new", "A woman seen from behind at the front desk at sunset, the low sun a crimson disc through the window, the guest book open in front of her", "HER"),
    "N89": ("new", "The pale man walking down the inn staircase toward the front desk, one hand on the rail, visible footsteps on the steps", "HIM"),
    "N90": ("new", "Close-up of a pale man's hand signing a guest book with an old fountain pen, crimson ink", "HIM"),
    "N91": ("new", "Close-up of a woman's hand writing in a guest book with a pen below a line of handwriting, crimson ink", "HER"),
    "N92": ("new", "From behind, a woman and a tall pale man standing at the inn's open front door looking out at a snowy night, close together", "HER HIM"),
    "N93": ("new", "From the side and behind, a woman laughing with her head tilted back, dark hair in a loose bun, the pale man beside her watching her with a faint smile, snowy doorway", "HER HIM"),
    "N94": ("new", "Close-up of a woman's lips in profile in freezing night air: no breath cloud at all, frost on her eyelashes", "HER"),
    "N95": ("new", "A window beside a doorway frosting over from the inside, the frost forming the clear shape of a man's hand, crimson light behind the glass", ""),
    "N96": ("new", "Outside the inn in falling snow, the pale man looking in through a frosted window, one hand on the glass, waiting to be invited", "HIM"),
    "N98": ("new", "A tall pale man's silhouette in a long black coat standing in the snow at the edge of the inn's light, seen from the window, patient", "HIM"),
}

ep.images = IMAGES

# ledger contents used by the guest-book graphics
YEARS8 = ["1891", "1902", "1918", "1933", "1951", "1967", "1984", "2013"]
CLERKS = {"rows": [["1891", "Silas Vane", 0], ["", "— shift ended.", 1], ["1902", "Silas Vane", 0],
                   ["", "— shift ended.", 2], ["1918", "Silas Vane", 0], ["", "— shift ended.", 3]]}

# ---------------------------------------------------------------- beats
# One entry per sentence (index into timings). v = main visual, appears on the
# sentence's first word. Optional "at": extra visuals/insets cut in on a given
# word of the sentence. sfx = (word index in sentence, sound, volume).
# Visual forms:
#   ("img", ID, framing)   framing: "full" | "close" | "close:x,y" (x,y = focus 0..1, 2x crop)
#   ("g", kind, value)     code-drawn ink graphic: clock, thermo, book, title, num, tally, year, split


# --- cold open
beat(0, img("E1"), at=[(4, g("clock", "4:12"), "inset")], sfx=[(0, "wind-bed-start", 0.3), (4, "clock", 0.35)], accent=["4:12"])
beat(1, img("E2"), sfx=[(6, "barrier", 0.45)], accent=["closed."])
beat(2, img("E3"), at=[(12, img("E4"), "wide")], sfx=[(7, "bell", 0.3), (12, "gust", 0.5)], accent=["only", "ninety"])
beat(3, img("E5", "close"), sfx=[(2, "keys", 0.4)], accent=["one"])
beat(4, img("E6", "close:0.72,0.3"), sfx=[(0, "creak-drone", 0.5)], accent=["9."])
beat(5, img("E6"), sfx=[(0, "sting", 0.5)], accent=["Silas", "Vane."], layout="reveal")
# --- power out, he appears
beat(6, img("N01"), at=[(1, g("clock", "8:40"), "inset")], sfx=[(4, "power-down", 0.5)], accent=["8:40,", "dies."], note="lights fade to black on 'dies'")
beat(7, img("N02"), at=[(5, img("N03"), "full")], sfx=[(1, "match", 0.5), (5, "sting", 0.45)], accent=["candle,"])
beat(8, img("N04"), sfx=[(4, "creak", 0.35)], accent=["stairs."])
beat(9, img("N05"), sfx=[(2, "exhale", 0.4)], accent=["fogs"], note="animated breath cloud")
beat(10, img("N06"), accent=["doesn't."])
beat(11, img("N06", "close:0.5,0.5"), layout="inset", accent=["little."])
# --- the warm room
beat(12, img("N07"), accent=["heat's"])
beat(13, img("N07", "close:0.5,0.35"), accent=["warm?\""])
beat(14, img("E3", "close:0.55,0.45"), layout="inset")
beat(15, img("N08"), accent=["One"])
beat(16, img("N09"), sfx=[(0, "fire-bed-start", 0.25)], accent=["fireplace."])
beat(17, img("N10"), sfx=[(2, "low-swell", 0.4)], accent=["one", "bed."])
beat(18, img("N11"), accent=["glass"])
beat(19, img("N11", "close:0.5,0.85"), layout="inset", accent=["waits."])
beat(20, img("N12"))
beat(21, img("N11", "close:0.5,0.2"), accent=["properly.\""])
beat(22, img("N12", "close:0.35,0.45"), sfx=[(0, "breath-in", 0.4)], accent=["Silas.\""])
beat(23, img("N13"), accent=["smiles."])
beat(24, img("N14"), sfx=[(7, "flame-flutter", 0.45)], accent=["flame"], note="flame leans toward him (animated skew)")
beat(25, img("N14", "close:0.5,0.5"), layout="inset", accent=["wants"])
beat(26, img("N15"), sfx=[(1, "distant-plow", 0.35)], accent=["Friday"], layout="wide")
beat(27, img("N16"), accent=["three", "nights"])
beat(28, img("N17"), sfx=[(10, "sting", 0.5)], accent=["check", "out."])
# --- backstory
beat(29, img("N18"), accent=["three", "months"])
beat(30, img("N19"), sfx=[(3, "paper-slide", 0.35)], accent=["cash."])
beat(31, img("N20"), accent=["sunset."])
beat(32, img("N21"), sfx=[(4, "clock-tick", 0.25)], accent=["waiting"])
# --- night one
beat(33, g("title", "NIGHT ONE"), sfx=[(0, "boom", 0.5)], layout="title")
beat(34, img("N21", "close:0.45,0.4"), layout="inset", accent=["fast."])
beat(35, img("N22"), accent=["eat."])
beat(36, img("N23"), accent=["sleep."])
beat(37, img("N24"), sfx=[(7, "glass-shimmer", 0.35)], accent=["windows."])
beat(38, img("N25"), accent=["cold."])
beat(39, img("N25", "close:0.55,0.5"), layout="inset", accent=["winter"])
beat(40, img("N26"), sfx=[(0, "stone", 0.4)], accent=["Marble"])
beat(41, img("N27"), accent=["vampire.\""])
beat(42, img("N28"), accent=["guest.\""])
beat(43, img("N27", "close:0.6,0.4"), accent=["vampire", "guest.\""])
beat(44, img("N28", "close:0.5,0.45"), at=[(3, img("N19", "close"), "inset")], accent=["cash.\""])
beat(45, img("N29"), accent=["rules."])
beat(46, img("N11", "close:0.5,0.85"), accent=["invites"])
beat(47, img("N30"), sfx=[(1, "sizzle", 0.45)], accent=["Sunlight", "burns."])
beat(48, img("N31"), accent=["fed."])
beat(49, img("N31", "close:0.5,0.6"), at=[(3, g("tally", 3), "inset")], layout="inset", accent=["three", "months."])
beat(50, img("N27", "close:0.4,0.4"), layout="inset")
beat(51, img("N32"), sfx=[(0, "heartbeat", 0.4)], accent=["too", "long."])
beat(52, img("N13", "close:0.5,0.5"), accent=["busy.\""])
beat(53, img("N33"), sfx=[(0, "page-turn", 0.4)], accent=["real"])
beat(54, img("N34"), at=[(1, g("year", "1897"), "inset")], sfx=[(4, "quill", 0.35)], accent=["1897,", "Dracula."])
beat(55, img("N35"), accent=["invites"])
beat(56, img("N35", "close:0.35,0.6"), accent=["forget."])
beat(57, img("N36"), sfx=[(6, "whoosh-dark", 0.4)], accent=["come", "go"])
beat(58, img("E3", "close:0.5,0.4"))
beat(59, img("N13", "close:0.5,0.6"), sfx=[(0, "sting", 0.5)], accent=["should."], note="crimson vignette")
# --- night one: radio, cold
beat(60, img("N37"), sfx=[(1, "radio", 0.35)], accent=["radio"])
beat(61, img("N37", "close:0.5,0.55"), accent=["Dale,", "morning."])
beat(62, img("N37", "close:0.3,0.4"), at=[(4, g("tally", 6), "inset")], sfx=[(4, "chalk", 0.35)], accent=["six"])
beat(63, img("N38"), at=[(1, g("clock", "1:00"), "inset"), (7, g("thermo", "51"), "inset")], sfx=[(0, "clock-tick", 0.3), (7, "ice-crackle", 0.4)], accent=["51"])
beat(64, img("N39"), sfx=[(7, "teeth-chatter", 0.45)], accent=["two", "sewing"], note="image shivers")
beat(65, img("N40"), accent=["bus."])
beat(66, img("N40", "close:0.5,0.3"), accent=["shaking.\""])
beat(67, img("N39", "close:0.5,0.4"), layout="inset", accent=["fine.\""])
beat(68, img("N39", "close:0.5,0.7"), accent=["bed."], note="whole panel shakes")
beat(69, img("N40", "close:0.3,0.5"), accent=["here.\""])
# --- night two
beat(70, g("title", "NIGHT TWO"), sfx=[(0, "boom", 0.5)], layout="title")
beat(71, img("N37", "close:0.6,0.5"), sfx=[(0, "radio", 0.3)], accent=["noon."])
beat(72, img("N41"), sfx=[(0, "gust", 0.45)], accent=["doesn't."])
beat(73, img("N42"), at=[(1, g("clock", "5:00"), "inset"), (17, img("N22", "close"), "full")], sfx=[(4, "oven-tray", 0.35)], accent=["poppy-seed", "doesn't"])
beat(74, img("N43", "close:0.25,0.45"), accent=["afraid"])
beat(75, img("N43", "close:0.22,0.35"), at=[(15, img("E4"), "wide")], accent=["twenty-six-year-old", "mountain."])
beat(76, img("N44"), accent=["never"])
beat(77, img("N44", "close:0.7,0.4"), layout="inset", accent=["every"])
beat(78, img("N45"), sfx=[(4, "laugh-soft", 0.0), (9, "frost-crackle", 0.45)], accent=["laugh,", "frost."], note="animated frost grows on 'frost'")
beat(79, img("N45", "close:0.75,0.4"), sfx=[(0, "frost-crackle", 0.35)], accent=["feathers,"])
beat(80, img("N41", "close:0.5,0.5"), accent=["storm."])
beat(81, img("N45", "close:0.8,0.3"), sfx=[(0, "sting", 0.45)], accent=["not"], note="crimson vignette")
beat(82, img("N46"), at=[(0, g("clock", "2:00"), "inset"), (2, img("N46", "close:0.7,0.7"), "full")], accent=["wood", "gone."])
beat(83, img("N46", "close:0.5,0.6"), sfx=[(2, "fire-out", 0.45)], accent=["dies."], note="embers fade to black; fire bed stops")
beat(84, img("N38", "close:0.5,0.5"), at=[(0, g("thermo", "44"), "inset")], accent=["44"])
beat(85, img("N47"), sfx=[(1, "fabric", 0.35)], accent=["in,\""])
beat(86, img("N47", "close:0.4,0.5"), accent=["pride.\""])
beat(87, img("N48"), accent=["move."])
beat(88, img("N48", "close:0.5,0.25"), accent=["what"])
beat(89, img("N47", "close:0.55,0.35"), layout="inset", accent=["cold.\""])
beat(90, img("N48", "close:0.5,0.2"), accent=["always"])
beat(91, img("N47", "close:0.3,0.6"), layout="inset", accent=["in.\""])
beat(92, img("N49"), sfx=[(1, "bed-creak", 0.4)], accent=["coffin"])
beat(93, img("N49", "close:0.65,0.6"), sfx=[(0, "fabric", 0.35)], accent=["toward"])
beat(94, img("N50", "close:0.62,0.7"), accent=["warm", "hand"])
beat(95, img("N50", "close:0.62,0.72"), accent=["no", "heartbeat"], note="all ambience drops to silence")
beat(96, img("N50", "close:0.6,0.7"), accent=["something."], note="crimson glow under her palm")
beat(97, img("N50", "close:0.64,0.74"), sfx=[(1, "heartbeat", 0.55)], layout="inset", accent=["beat."], note="crimson pulse ring")
beat(98, img("N50", "close:0.6,0.68"), sfx=[(1, "heartbeat", 0.55)], layout="inset", accent=["another."])
beat(99, img("N51"), accent=["1883,\""])
beat(100, img("N50", "close:0.62,0.7"), accent=["warms"], note="warm tint blooms")
beat(101, img("N52"), sfx=[(5, "frost-crackle", 0.45)], accent=["frost", "fern,"], note="animated frost growth")
beat(102, img("N51", "close:0.5,0.5"), accent=["hunger?\""])
beat(103, img("N53"), accent=["quietly."])
beat(104, img("N53", "close:0.5,0.5"), accent=["warm."])
beat(105, img("N51", "close:0.55,0.45"), accent=["other"])
beat(106, img("N54"), sfx=[(0, "breath-in", 0.4)], accent=["neck."])
beat(107, img("N54", "close:0.55,0.55"), layout="inset", accent=["teeth."])
beat(108, img("N54", "close:0.55,0.5"), layout="inset", accent=["mouth."])
beat(109, img("N54", "close:0.5,0.45"), accent=["resting"])
beat(110, img("N55"), accent=["first", "fresh", "air"])
beat(111, img("N56"), sfx=[(6, "radio", 0.2)], accent=["Dale", "neither"])
# --- night three
beat(112, g("title", "NIGHT THREE"), sfx=[(0, "boom", 0.55)], layout="title")
beat(113, img("N57"), accent=["can't", "feel"])
beat(114, img("N57", "close:0.5,0.5"), accent=["blue."])
beat(115, img("N57", "close:0.4,0.55"), layout="inset", accent=["cold"])
beat(116, g("split", ["N57", "N26"]), accent=["Grey", "blue."], note="her hand | his marble hand")
beat(117, img("N26", "close:0.5,0.5"), accent=["his."])
beat(118, img("N58"), sfx=[(0, "fire-bed-start", 0.25)], accent=["again."])
beat(119, img("N39", "close:0.5,0.5"), at=[(3, g("thermo", "70"), "inset")], sfx=[(7, "teeth-chatter", 0.4)], accent=["70", "harder"], note="image shivers")
beat(120, img("N39", "close:0.45,0.35"), accent=["warm."])
beat(121, img("N59"), sfx=[(4, "exhale", 0.45)], accent=["cloud."])
beat(122, img("N60"), accent=["Nothing."])
beat(123, img("N60", "close:0.5,0.5"), sfx=[(0, "sting", 0.5)], accent=["No", "fog."], note="crimson vignette")
beat(124, img("N61"), sfx=[(2, "book-open", 0.45)], accent=["guest", "book"])
beat(125, g("book", ["1891"]), sfx=[(0, "page-turn", 0.35)], accent=["1891."])
beat(126, g("book", ["1891", "Room 9"]), sfx=[(0, "quill", 0.25)], accent=["9."])
beat(127, g("book", ["1891", "Room 9", "Silas Vane"]), accent=["Silas", "Vane."])
beat(128, g("book", ["1891", "Room 9", "Silas Vane", "Until the thaw."]), accent=["thaw."])
beat(129, g("bookflip", {"years": ["1891", "1902", "1918", "1933", "1951", "1967", "1984", "1999", "2013", "2026"], "lines": ["Room 9", "Silas Vane", "Until the thaw."]}), sfx=[(0, "page-riffle", 0.45)], accent=["Forty-one"])
beat(130, g("bookrepeat", {"text": "Silas Vane", "years": YEARS8}), accent=["name."])
beat(131, g("bookrepeat", {"text": "Room 9", "years": YEARS8}), accent=["room."])
beat(132, g("bookclerks", CLERKS), accent=["different", "clerk"])
beat(133, g("bookline", "Shift ended."), accent=["Shift", "ended."])
beat(134, g("bookblank", {"text": "— shift ended."}), accent=["nothing"])
beat(135, img("N62"), sfx=[(0, "sting", 0.45)], accent=["Ever"])
# --- the plan
beat(136, img("N37", "close:0.5,0.5"), sfx=[(0, "radio", 0.3)], accent=["dawn."])
beat(137, g("clock", "12:00>6:00"), accent=["six", "hours"], note="crimson arc sweeps six hours")
beat(138, img("N57", "close:0.5,0.45"), accent=["not", "sure"])
beat(139, img("N63"), sfx=[(0, "page-turn", 0.35)], accent=["vampires", "movies."])
beat(140, img("N63", "close:0.5,0.5"), layout="inset", accent=["real"])
beat(141, img("N64"), at=[(7, img("N65"), "full"), (23, img("N66"), "full")], sfx=[(7, "seeds-scatter", 0.4)], accent=["poppy", "count"], layout="wide")
beat(142, img("N42", "close:0.5,0.4"), accent=["bake"])
beat(143, img("N67"), accent=["two-pound", "poppy"])
beat(144, img("N68"), at=[(1, g("clock", "3:00"), "inset")], sfx=[(4, "seeds-pour", 0.5)], accent=["3", "doorway"])
beat(145, img("N69"), accent=["Thousands"])
beat(146, img("N70"), accent=["candle."])
# --- climax
beat(147, img("N71"), sfx=[(0, "footsteps", 0.45)], accent=["stairs."])
beat(148, img("N72"), accent=["door."])
beat(149, img("N73"), accent=["down."])
beat(150, img("N74"), sfx=[(2, "kneel", 0.4)], accent=["kneels."])
beat(151, img("N74", "close:0.5,0.3"), accent=["fair,\""])
beat(152, img("N75"), accent=["count."])
beat(153, g("num", "1"), sfx=[(0, "tick", 0.35)], layout="inset", accent=["\"One."])
beat(154, g("num", "2"), sfx=[(0, "tick", 0.35)], layout="inset", accent=["Two."])
beat(155, g("num", "3"), sfx=[(0, "tick", 0.35)], layout="inset", accent=["Three.\""])
beat(156, img("N76"), accent=["cold?\""], note="covers '\"Why am I cold?\" you ask.'")
beat(158, img("N76", "close:0.45,0.35"), accent=["bit"])
beat(159, g("num", "412"), sfx=[(0, "tick", 0.35)], accent=["\"Four", "hundred", "twelve."])
beat(160, img("N74", "close:0.5,0.35"), accent=["need"])
beat(161, g("bookclerks", CLERKS), accent=["clerks.\""])
beat(162, g("num", "900"), sfx=[(0, "tick", 0.35)], layout="inset", accent=["\"Nine", "hundred."])
beat(163, img("N77"), accent=["spring."])
beat(164, img("N11", "close:0.5,0.8"), accent=["never", "asked"])
beat(165, img("N76", "close:0.5,0.6"), accent=["happening"])
beat(166, img("N75", "close:0.5,0.5"), accent=["stops"], note="finger freezes")
beat(167, img("N78"), accent=["costs"])
beat(168, img("N78", "close:0.5,0.5"), layout="inset", accent=["see"])
beat(169, img("N79"), sfx=[(0, "sting", 0.55)], accent=["did,\""], layout="reveal")
beat(170, img("N12"), accent=["first", "night."], note="flashback: grain + vignette")
beat(171, img("N12", "close:0.35,0.45"), accent=["come", "in."], note="flashback")
beat(172, img("N08"), accent=["room."], note="flashback")
beat(173, img("N80"), sfx=[(1, "drone-hit", 0.6)], accent=["invited", "in.\""], layout="reveal")
beat(174, img("N36"), accent=["first", "pleases."])
beat(175, img("N81"), accent=["coming", "going."])
beat(176, img("N81", "close:0.4,0.5"), layout="inset", accent=["sleep."])
beat(177, img("N94"), layout="inset", accent=["breath."])
beat(178, img("N82"), sfx=[(2, "heartbeat", 0.45)], accent=["blood."])
beat(179, img("N45", "close:0.7,0.35"), sfx=[(3, "frost-crackle", 0.35)], accent=["frost", "laugh"])
beat(180, img("N50", "close:0.62,0.72"), sfx=[(4, "heartbeat-slow", 0.45)], accent=["slower."])
beat(181, img("N51"), sfx=[(2, "heartbeat", 0.45)], accent=["his", "beats"])
beat(182, img("N74", "close:0.5,0.3"), accent=["stop,\""])
beat(183, img("N83"), accent=["Sweep", "gone"])
beat(184, img("N84"), accent=["warm"], layout="wide")
beat(185, img("N76", "close:0.5,0.4"), layout="inset", accent=["you?\""])
beat(186, img("N79", "close:0.5,0.4"), accent=["Cold."])
beat(187, img("N26", "close:0.5,0.5"), layout="inset", accent=["before.\""])
# --- aftermath and ending
beat(188, img("N85"), at=[(4, g("clock", "6:52"), "inset")], sfx=[(1, "plow", 0.45)], accent=["6:52."])
beat(189, img("N86", "close:0.68,0.45"), accent=["worst", "forty"])
beat(190, img("N37", "close:0.5,0.5"), sfx=[(0, "radio", 0.3)], accent=["Dale", "credit."])
beat(191, img("E5", "close:0.5,0.5"), accent=["Nobody", "9."])
beat(192, img("N87"), accent=["remembers", "9."], note="'9' plate drawn in code")
beat(193, img("N69", "close:0.5,0.5"), accent=["still"])
beat(194, img("N83"), accent=["never"])
beat(195, img("N70", "close:0.5,0.45"), accent=["leave,"])
beat(196, img("N88"), accent=["sunset,"])
beat(197, g("book", ["2026", "Room 9", ""]), accent=["this", "winter."])
beat(198, img("N89"), sfx=[(9, "footsteps", 0.5)], accent=["hear"])
beat(199, img("N89", "close:0.4,0.85"), sfx=[(0, "footsteps", 0.45)], layout="inset", accent=["Footsteps."])
beat(200, img("N50", "close:0.6,0.7"), sfx=[(0, "heartbeat", 0.45)], layout="inset", accent=["heartbeat."])
beat(201, img("N90"), sfx=[(1, "quill", 0.35)], accent=["signs."])
beat(202, g("book", ["2026", "Room 9"]), accent=["9."])
beat(203, g("book", ["2026", "Room 9", "Silas Vane"]), accent=["Silas", "Vane."])
beat(204, g("book", ["2026", "Room 9", "Silas Vane", "Until the thaw."]), accent=["thaw."])
beat(205, img("N91"), at=[(12, g("book", ["2026", "Room 9", "Silas Vane", "Until the thaw.", "~~shift ended~~"]), "full")], sfx=[(11, "quill", 0.3)], accent=["shift", "ended,", "two"])
beat(206, g("book", ["2026", "Room 9", "Silas Vane", "Until the thaw.", "!!Not yet."]), sfx=[(0, "sting", 0.5)], accent=["Not", "yet."])
beat(207, img("N92"), sfx=[(6, "door-open", 0.4)], accent=["front", "door."])
beat(208, img("E1", "close:0.5,0.4"), at=[(2, g("thermo", "-12"), "inset")], sfx=[(0, "gust", 0.45)], accent=["twelve", "below."])
beat(209, img("N93", "close:0.3,0.45"), sfx=[(5, "laugh-soft", 0.0)], accent=["laugh."])
beat(210, img("N94"), accent=["doesn't", "fog."])
beat(211, img("N95"), sfx=[(5, "frost-crackle", 0.5), (15, "drone-hit", 0.5)], accent=["frosts", "hand."], note="frost hand grows on 'frosts'", layout="reveal")
beat(212, img("N96"), at=[(16, img("N98"), "full")], sfx=[(0, "low-swell", 0.4)], accent=["colder", "let", "him", "in?"], note="hold, then fade to black after the last word")

SFX_LABEL = {
    "wind-bed-start": "blizzard ambience starts", "fire-bed-start": "fire crackle ambience starts",
    "clock": "clock tick + chime", "clock-tick": "clock ticks", "barrier": "barrier clang", "bell": "desk bell",
    "gust": "wind gust", "keys": "keys jingle", "creak-drone": "creak + drone", "sting": "dark sting",
    "power-down": "power dies (buzz + clunk)", "match": "match strike", "creak": "floorboard creak",
    "exhale": "cold exhale", "breath-in": "soft breath in", "low-swell": "low swell",
    "flame-flutter": "candle flutter", "distant-plow": "distant plow engine", "paper-slide": "notes slide",
    "boom": "deep boom", "glass-shimmer": "glass shimmer", "stone": "stone grind", "sizzle": "skin sizzle",
    "heartbeat": "heartbeat", "heartbeat-slow": "slow heartbeat", "page-turn": "page turn", "quill": "pen scratch",
    "whoosh-dark": "dark whoosh", "radio": "radio static + muffled weatherman", "chalk": "chalk tally",
    "ice-crackle": "ice crackle", "teeth-chatter": "teeth chatter", "oven-tray": "oven tray clink",
    "frost-crackle": "frost crackle", "fire-out": "fire hisses out", "fabric": "quilt rustle", "bed-creak": "bed creak",
    "book-open": "heavy book opens", "page-riffle": "pages riffle", "seeds-scatter": "seeds scatter",
    "seeds-pour": "seeds pour", "footsteps": "footsteps on stairs", "kneel": "kneel thud", "tick": "count tick",
    "drone-hit": "deep drone hit", "plow": "snowplow engine + scrape", "door-open": "door opens to wind",
    "laugh-soft": "(no sound, her laugh is in the voice)",
}
ep.sfx_labels = SFX_LABEL
# ---------------------------------------------------------------- effects (by sentence)
V = [vignette()]
ep.fx({
    5: V, 59: V, 81: V, 123: V, 169: V, 173: V,
    6: [dark(4)], 83: [dark(2)],          # the lights / embers die on "dies"
    9: [breath()],                         # her breath clouds in the cold
    78: [frost(9)], 79: [frost(0)], 101: [frost(5)], 179: [frost(3)], 211: [frost(5), vignette()],
    96: [glow(62, 70)],                    # the heartbeat under her palm
    97: [heartbeat(1)], 98: [heartbeat(1)],
    100: [warm()],
    170: [flashback()], 171: [flashback()], 172: [flashback()],
    64: [shiver(3)], 119: [shiver(3)], 68: [shiver(10)],
})

# ---------------------------------------------------------------- episode settings
NINE = {"text": "9"}
ep.settings(
    endscreen={"seconds": 15, "prompt": "Would you have let him in?"},
    outdoor=["E1", "E2", "E4", "N15", "N16", "N41", "N64", "N65", "N66", "N85", "N86", "N92", "N93", "N94", "N95", "N96", "N98"],
    snow=["E1", "E2", "E4", "N15", "N16", "N64", "N65", "N66", "N85", "N86", "N92", "N93", "N94", "N96", "N98"],
    # generated door plates are blank or wrong, so the room number is drawn in code (% of the image)
    plates={"E6": [{"left": 70.2, "top": 21.5, "w": 4.6, "h": 10.5, **NINE}],
            "N87": [{"left": 83.2, "top": 27.5, "w": 4.4, "h": 8.5, **NINE}]},
    sound={
        "ambience": {"name": "wind", "outdoor": 0.26, "indoor": 0.07},
        "beds": [{"name": "fire-bed", "volume": 0.16, "ranges": [[34.28, 193.9], [273.15, 286.8]]}],
        "silence": [[218.81, 220.81]],     # "There's no heartbeat under it."
        "alias": {"paper-slide": "page-turn"},
        "bed_markers": ["wind-bed-start", "fire-bed-start", "laugh-soft"],
    },
)

ep.write()
