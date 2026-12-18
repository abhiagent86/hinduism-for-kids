"""Steps for the hands-on Be the Pandit-ji games (used by ritual.js).

Each step: t (title), d (short description), why, hint (shown after a wrong choice), tokens (extra items Pandit-ji hands you), tasks.
Task types:
  drop   : drag `token` onto `target`, `n` times (default 1). ins may be a list (one per time). sets/pops per time; set/unset on finish.
           alts: {other target: message}; altMiss: True counts those as mistakes.
  tap    : one button (label).          choose : pick one of opts.
  circle : move `token` round `target` clockwise `turns` times (the aarti).
Common: pre (flags shown when the task starts), set, unset, fire (fire level), flare, pop, say.
"""
import ritual_art as ra

NAMES = {
    "diya": "Diya", "roli": "Roli (kumkum)", "akshat": "Akshat (rice)", "flowers": "Flowers", "kalash": "Kalash", "incense": "Agarbatti",
    "sweets": "Sweets", "bell": "Bell", "shoes": "Shoes", "phone": "Mobile phone", "onion": "Onion and garlic", "football": "Football",
    "cloth": "Red cloth", "ganesha_m": "Ganesha", "lakshmi_m": "Lakshmi", "coconut": "Coconut", "water": "Water spoon",
    "aarti": "Aarti thali", "prasad": "Prasad", "wood": "Mango wood", "ghee": "Ghee and spoon", "samagri": "Havan samagri",
    "camphor": "Camphor", "plastic": "Plastic plate", "kerosene": "Kerosene", "asan": "Your asan (mat)", "petals": "Flower petals",
    "hands": "Your folded hands",
}

GANESHA_PRAYER = "<i>Vakratunda Mahakaya Suryakoti Samaprabha, Nirvighnam Kuru Me Deva Sarva Karyeshu Sarvada.</i>"
GANESHA_MEANING = ("That means: “O Ganesha, with the curved trunk and mighty body, shining like a million suns, "
                   "please remove the obstacles from all my work, always.”")

PUJA = {
    "title": "Ganesh–Lakshmi Puja", "level": "Easy", "badge": "pandit:puja", "options": 3, "helpful": True,
    "intro": "It’s Diwali evening, and your family has asked you to lead the Ganesh–Lakshmi Puja. Pandit-ji is here to help!",
    "gatherName": "puja thali",
    "gatherIns": "<b>First, prepare the puja thali.</b> Drag everything you need onto the thali. Leave out anything that doesn’t belong!",
    "readySay": "Shabash! Your thali is ready. Now, let’s lead the puja, one step at a time.",
    "beginLabel": "Begin the puja",
    "doneTitle": "You led the Ganesh–Lakshmi Puja!",
    "endSay": "Shubh Deepavali! You make a fine Pandit-ji. Remember: in real life, only grown-ups light the flame.",
    "start": ["family"],
    "goods": [
        {"id": "diya", "why": "To light up the puja and welcome God."},
        {"id": "roli", "why": "For the tilak on Ganesha, Lakshmi and everyone’s foreheads."},
        {"id": "akshat", "why": "Unbroken rice, offered with the tilak as a sign of plenty."},
        {"id": "flowers", "why": "A gift of beauty, offered with love."},
        {"id": "kalash", "why": "The water pot stands for life, plenty and God’s presence."},
        {"id": "incense", "why": "Its sweet smoke fills the room with fragrance."},
        {"id": "sweets", "why": "Bhog, offered to God and then shared as prasad."},
        {"id": "bell", "why": "Rung during the aarti."},
    ],
    "bads": [
        {"id": "shoes", "why": "Shoes stay outside: the puja place is kept clean."},
        {"id": "phone", "why": "Put it away for a few minutes and give God your full attention."},
        {"id": "onion", "why": "Many families leave onion and garlic out of food offered to God."},
        {"id": "football", "why": "Save it for after the prasad!"},
    ],
    "decoys": [
        {"t": "Eat the sweets first", "d": "Gobble the laddoos before starting.", "why": "Sweets are first offered to God as bhog. They become prasad, to share, only at the end."},
    ],
    "steps": [
        {"t": "Set up the chowki", "d": "Spread a red cloth and place Ganesha and Lakshmi on it.",
         "why": "A puja always begins with a clean body and a clean, prepared space.", "hint": "First, make a clean, special place for Ganesha and Lakshmi.",
         "tokens": ["cloth", "ganesha_m", "lakshmi_m"], "tasks": [
            {"t": "drop", "token": "cloth", "target": "chowki", "ins": "Drag the <b>red cloth</b> onto the chowki, the low wooden stool.", "set": ["cloth"], "pop": "Clean and ready!"},
            {"t": "drop", "token": "ganesha_m", "target": "chowki", "ins": "Now place <b>Ganesha</b> on the chowki.", "set": ["ganesha"], "pop": "Jai Ganesh!"},
            {"t": "drop", "token": "lakshmi_m", "target": "chowki", "ins": "And place <b>Lakshmi</b> beside him.", "set": ["lakshmi"], "pop": "Jai Lakshmi Maa!"}]},
        {"t": "Place the kalash", "d": "Put the water pot beside the chowki and crown it with a coconut.",
         "why": "The kalash invites God’s presence and stands for plenty.", "hint": "Next, the water pot that invites God’s presence.",
         "tokens": ["coconut"], "tasks": [
            {"t": "drop", "token": "kalash", "target": "kalash_spot", "ins": "Drag the <b>kalash</b> to the floor beside the chowki.", "set": ["kalash_placed"]},
            {"t": "drop", "token": "coconut", "target": "kalash", "ins": "Crown the kalash with a <b>coconut</b>.", "set": ["coconut_on"], "pop": "Shubh!"}]},
        {"t": "Light the diya", "d": "Place the lamp, and an adult lights it.",
         "why": "The light welcomes God and drives away darkness.", "hint": "Diwali is the festival of lights. What should we light?",
         "tasks": [
            {"t": "drop", "token": "diya", "target": "diya_spot", "ins": "Put the <b>diya</b> on the floor in front of the chowki.", "set": ["diya_placed"]},
            {"t": "tap", "label": "🔥 Ask an adult to light it", "ins": "Only grown-ups light the flame. Ask an adult!", "set": ["lit"],
             "say": "Look how the room glows! Diwali falls on the new-moon night, the darkest night of the month, so every lamp counts."}]},
        {"t": "Say the sankalp", "d": "Hold water and rice in your palm and say what the puja is for.",
         "why": "Saying your purpose helps your mind focus.", "hint": "Before praying, say what this puja is for.",
         "tokens": ["water"], "tasks": [
            {"t": "drop", "token": "water", "target": "palm", "pre": ["palm"], "ins": "Pour a little <b>water</b> from the spoon into your palm.", "set": ["palm_water"]},
            {"t": "drop", "token": "akshat", "target": "palm", "ins": "Add a few grains of <b>akshat</b> (rice).", "set": ["palm_rice"]},
            {"t": "choose", "ins": "<b>What is this puja for?</b> Choose your sankalp.",
             "opts": ["Happiness and good health for my family", "Success in my studies this year", "Kindness and peace for everyone"],
             "unset": ["palm", "palm_water", "palm_rice"], "say": "A beautiful sankalp. Let the water and rice go, in front of God."}]},
        {"t": "Pray to Ganesha first", "d": "Offer him flowers and say his prayer.",
         "why": "Ganesha removes obstacles, so he always comes first.", "hint": "Who do we always pray to first?",
         "tasks": [
            {"t": "drop", "token": "flowers", "target": "ganesha", "ins": "Offer <b>flowers</b> to Ganesha.", "set": ["g_flowers_on"], "pop": "🌼"},
            {"t": "tap", "label": "🙏 Fold your hands and say the prayer", "ins": GANESHA_PRAYER, "say": GANESHA_MEANING}]},
        {"t": "Make the offerings", "d": "Tilak, rice, a garland, incense and sweets.",
         "why": "Each offering is a gift given with love.", "hint": "Now give your gifts to Ganesha and Lakshmi.",
         "tasks": [
            {"t": "drop", "token": "roli", "target": "ganesha", "ins": "Put a <b>tilak</b> of roli on Ganesha. Use the <b>ring finger of your right hand</b> (the <i>anamika</i>, next to your little finger): it is the finger used for tilak in puja.", "set": ["tilak_g"]},
            {"t": "drop", "token": "roli", "target": "lakshmi", "ins": "Now a <b>tilak</b> for Lakshmi, with the same ring finger.", "set": ["tilak_l"]},
            {"t": "drop", "token": "akshat", "target": "deities", "ins": "Sprinkle <b>akshat</b> (rice) for both of them.", "set": ["rice"]},
            {"t": "drop", "token": "flowers", "target": "lakshmi", "ins": "Offer a <b>garland of flowers</b> to Lakshmi.", "set": ["garland"]},
            {"t": "drop", "token": "incense", "target": "chowki", "ins": "An adult lights the <b>agarbatti</b>. Place it on the chowki.", "set": ["incense"]},
            {"t": "drop", "token": "sweets", "target": "bhog_spot", "ins": "Offer the <b>sweets</b> as bhog, in front of Ganesha and Lakshmi.", "set": ["bhog"], "pop": "Bhog!"}]},
        {"t": "Sing the aarti", "d": "Wave the lamp in circles and ring the bell.",
         "why": "The aarti celebrates God’s light.", "hint": "Time to celebrate God’s light with a song.",
         "tokens": ["aarti"], "tasks": [
            {"t": "circle", "token": "aarti", "target": "deities", "turns": 3,
             "ins": "Everyone sings <i>Om Jai Jagdish Hare</i>! Hold the <b>aarti thali</b> and move it in <b>three big circles</b> in front of Ganesha and Lakshmi, going <b>clockwise</b>, like the hands of a clock. Don’t let go until the ring is complete!",
             "pop": "Om Jai Jagdish Hare!", "say": "Everyone sings: <i>Om Jai Jagdish Hare, Swami Jai Jagdish Hare, bhakt janon ke sankat, kshan mein door kare.</i> “Glory to the Lord of the universe, who takes away his devotees’ troubles in a moment.”"},
            {"t": "drop", "token": "bell", "target": "deities", "ins": "Ring the <b>bell</b>!", "pop": "Ting! Ting!"}]},
        {"t": "Share the prasad", "d": "Give everyone a sweet.",
         "why": "Blessings are meant to be shared with everyone.", "hint": "Blessings are for sharing!",
         "tokens": ["prasad"], "tasks": [
            {"t": "drop", "token": "prasad", "target": "dadi", "ins": "Give <b>prasad</b> to Dadi first: elders come first.", "set": ["pr_dadi"], "pop": "Thank you, beta!",
             "alts": {"papa": "Elders first! Give it to Dadi.", "didi": "Elders first! Give it to Dadi."}},
            {"t": "drop", "token": "prasad", "target": "papa", "ins": "Now <b>Papa</b>.", "set": ["pr_papa"], "pop": "Shabash!"},
            {"t": "drop", "token": "prasad", "target": "didi", "ins": "And <b>Didi</b>.", "set": ["pr_didi"], "pop": "Yum!"}]},
    ],
}

AHUTIS = [
    ("Om Bhur Agnaye Swaha", "to Agni, the fire", "ghee"),
    ("Om Bhuvar Vayave Swaha", "to Vayu, the wind", "samagri"),
    ("Om Svar Adityaya Swaha", "to Aditya, the sun", "ghee"),
    ("Om Prajapataye Swaha", "to Prajapati, lord of all creatures", "samagri"),
    ("Om Indraya Swaha", "to Indra, king of the gods", "ghee"),
]
SHANTI = [
    ("sky", "Om Dyauh Shantih", "peace in the sky", "the <b>sky</b>"),
    ("air", "Antariksham Shantih", "peace in the air between earth and sky", "the <b>clouds</b>"),
    ("earth", "Prithvi Shantih", "peace on the earth", "the <b>hills</b>"),
    ("water", "Apah Shantih", "peace in the waters", "the <b>river</b>"),
    ("plants", "Oshadhayah Shantih, Vanaspatayah Shantih", "peace to the herbs and the trees", "the <b>tulsi</b> plant"),
]

HAVAN = {
    "title": "Havan (fire ceremony)", "level": "Challenge", "badge": "pandit:havan", "options": 5, "helpful": False,
    "intro": "It’s sunrise on New Year’s morning, and your family is holding a havan. You’re the junior pandit! In a havan, offerings are made into a sacred fire.",
    "gatherName": "havan mat",
    "gatherIns": "<b>First, gather the havan things.</b> Drag everything you need onto the yellow mat. Some things must never come near a sacred fire!",
    "readySay": "Everything is ready, and everything dangerous has been left out. Now let’s lead the havan.",
    "beginLabel": "Begin the havan",
    "doneTitle": "You led the havan!",
    "endSay": "Om Shanti, Shanti, Shanti! You make a fine Pandit-ji. Remember: in real life, only grown-ups handle the fire.",
    "start": [],
    "goods": [
        {"id": "kalash", "why": "A water pot, for sipping water to purify yourself (achaman)."},
        {"id": "wood", "why": "Mango wood sticks, called samidha: the fuel for the sacred fire."},
        {"id": "ghee", "why": "Clarified butter, offered into the fire with a small spoon."},
        {"id": "samagri", "why": "A mix of herbs, grains and fragrant wood, offered by the pinch."},
        {"id": "camphor", "why": "Used by an adult to light the fire cleanly."},
        {"id": "coconut", "why": "A dry coconut, for the purnahuti, the final offering."},
        {"id": "flowers", "why": "To offer to Ganesha at the start."},
        {"id": "akshat", "why": "Rice grains, held in your palm for the sankalp."},
    ],
    "bads": [
        {"id": "plastic", "why": "Plastic must never go near the fire: it makes harmful smoke."},
        {"id": "kerosene", "why": "Never use fuel on a havan! It is dangerous. An adult lights the fire with camphor and wood."},
        {"id": "shoes", "why": "Everyone sits barefoot around the havan kund."},
        {"id": "phone", "why": "Put it away: a havan needs everyone’s attention."},
    ],
    "decoys": [
        {"t": "Blow on the fire", "d": "Blow hard to make the flames bigger.", "why": "We never blow on the sacred fire with our mouths. It grows with ghee and samagri, and an adult looks after it."},
        {"t": "Pour kerosene on it", "d": "Make the fire burn faster.", "why": "Kerosene is dangerous and has no place in a havan."},
        {"t": "Go and play", "d": "Leave the havan early.", "why": "Everyone stays together until the complete offering and the peace prayer at the end."},
    ],
    "steps": [
        {"t": "Sit around the havan kund", "d": "Sit in the right place, facing east.",
         "why": "East is the direction of the rising sun, a symbol of new light.", "hint": "First, everyone needs to sit down in the right place.",
         "tokens": ["asan"], "tasks": [
            {"t": "drop", "token": "asan", "target": "mat_w", "altMiss": True,
             "ins": "Look at the compass and the sun. Drag <b>your asan</b> (mat) to the side of the kund where you will sit <b>facing east</b>, towards the rising sun.",
             "alts": {"mat_e": "If you sit there, the sun is behind you and you face west. Try the opposite side!",
                      "mat_n": "From there you would face south. Where would the rising sun be in front of you?",
                      "mat_s": "From there you would face north. Where would the rising sun be in front of you?"},
             "set": ["you", "family"], "say": "Perfect! You sit on the west side, so you face the rising sun in the east. Your family joins you."}]},
        {"t": "Achaman", "d": "Sip a little water three times from your palm.",
         "why": "It purifies the body, speech and mind before the ceremony.", "hint": "Before the ceremony starts, purify yourself with a little water.",
         "tokens": ["water"], "tasks": [
            {"t": "drop", "token": "water", "target": "palm", "n": 3, "pre": ["palm"],
             "ins": ["Pour <b>water</b> from the spoon into your palm, then sip it. <i>Om amritopastaranamasi swaha.</i>",
                     "Sip again. <i>Om amritapidhanamasi swaha.</i>",
                     "One last sip. <i>Om satyam yashah shrir mayi shrih shrayatam swaha.</i>"],
             "sets": [["palm_water"], ["palm_water"], ["palm_water"]], "pops": ["Sip 1", "Sip 2", "Sip 3"], "unset": ["palm", "palm_water"]}]},
        {"t": "Sankalp", "d": "Say what the havan is for.",
         "why": "Saying your intention focuses everyone’s mind.", "hint": "Next, say what this havan is for.",
         "tokens": ["water"], "tasks": [
            {"t": "drop", "token": "akshat", "target": "palm", "pre": ["palm"], "ins": "Hold a few grains of <b>akshat</b> (rice) in your palm.", "set": ["palm_rice"]},
            {"t": "drop", "token": "water", "target": "palm", "ins": "Add a little <b>water</b>.", "set": ["palm_water"]},
            {"t": "choose", "ins": "<b>What is this havan for?</b> Choose your sankalp.",
             "opts": ["A happy, healthy new year for our family", "Peace and kindness in the whole world", "Wisdom and courage in all our work"],
             "unset": ["palm", "palm_water", "palm_rice"], "say": "A wonderful sankalp. Everyone heard it, and now we begin."}]},
        {"t": "Pray to Ganesha", "d": "Offer him flowers and say his prayer.",
         "why": "Ganesha is honoured first so that everything goes smoothly.", "hint": "Who is always honoured first, so that everything goes smoothly?",
         "tasks": [
            {"t": "drop", "token": "flowers", "target": "ganesha", "ins": "Offer <b>flowers</b> to Ganesha.", "set": ["hv_g_flowers"], "pop": "🌼"},
            {"t": "tap", "label": "🙏 Fold your hands and say the prayer", "ins": GANESHA_PRAYER, "say": GANESHA_MEANING}]},
        {"t": "Light the fire", "d": "Build the fire with mango wood and camphor. An adult lights it.",
         "why": "Agni, the fire, is the messenger who carries offerings to the gods.", "hint": "Now we need the sacred fire itself.",
         "tasks": [
            {"t": "drop", "token": "wood", "target": "kund", "n": 3,
             "ins": ["Build the fire: drag <b>mango wood</b> into the havan kund. (1 of 3)", "Another stick! (2 of 3)", "And one more. (3 of 3)"],
             "sets": [["wood1"], ["wood2"], ["wood3"]]},
            {"t": "drop", "token": "camphor", "target": "kund", "ins": "Add a little <b>camphor</b> on top of the wood.", "set": ["camphor"]},
            {"t": "tap", "label": "🔥 Ask an adult to light it", "ins": "Only an adult lights the havan fire. Ask a grown-up!", "set": ["lit"], "fire": 1,
             "say": "Agni is here! Everyone keeps a safe distance and sits still."}]},
        {"t": "Offer ahutis with “Swaha”", "d": "After each mantra, offer ghee or samagri into the fire.",
         "why": "Swaha means “I offer this”.", "hint": "The fire is burning. Time to feed it offerings, one mantra at a time.",
         "tasks": [
            {"t": "drop", "token": item, "target": "kund", "pop": "Swaha!", "flare": True, "fire": 2,
             "ins": f"Pandit-ji chants <i>{m}</i> ({who}). At “Swaha!”, offer <b>{NAMES[item].lower() if item != 'ghee' else 'ghee'}</b>.",
             "wrong": f"Listen to Pandit-ji: this time we offer <b>{'ghee' if item == 'ghee' else 'samagri'}</b>."}
            for m, who, item in AHUTIS]},
        {"t": "Purnahuti", "d": "Everyone stands and offers the coconut into the fire.",
         "why": "Purnahuti means “the complete offering”, the finish of the havan.", "hint": "The offerings are done. Time for the biggest, complete offering.",
         "tasks": [
            {"t": "drop", "token": "ghee", "target": "coconut", "ins": "Fill the <b>coconut</b> with <b>ghee</b>.", "set": ["coco_ghee"]},
            {"t": "drop", "token": "samagri", "target": "coconut", "ins": "Now add some <b>samagri</b> to the coconut.", "set": ["coco_samagri"]},
            {"t": "tap", "label": "🧍 Everyone, stand up!", "ins": "For the complete offering, the whole family stands together."},
            {"t": "drop", "token": "coconut", "target": "kund", "ins": "<i>Om Sarvam vai Purnam Swaha!</i> Offer the <b>coconut</b> into the fire.",
             "set": ["coconut_in"], "fire": 3, "flare": True, "pop": "Purnahuti!"}]},
        {"t": "Aarti", "d": "Sing an aarti, waving a lamp.",
         "why": "Thanking God with light and song.", "hint": "Thank God with light and song.",
         "tokens": ["aarti"], "tasks": [
            {"t": "circle", "token": "aarti", "target": "ganesha", "turns": 3,
             "ins": "Everyone sings <i>Om Jai Jagdish Hare</i>! Hold the <b>aarti thali</b> and move it in <b>three circles</b> around Ganesha, going <b>clockwise</b>, like the hands of a clock. Don’t let go until the ring is complete!",
             "pop": "Om Jai Jagdish Hare!", "say": "Everyone sings: <i>Om Jai Jagdish Hare, Swami Jai Jagdish Hare, bhakt janon ke sankat, kshan mein door kare.</i> “Glory to the Lord of the universe, who takes away his devotees’ troubles in a moment.”"}]},
        {"t": "Shanti Path", "d": "Chant the peace prayer for the whole world.",
         "why": "It asks for peace in the sky, the air, the earth, the waters and all plants.", "hint": "Ask for peace everywhere.",
         "tokens": ["petals"], "tasks": [
            {"t": "drop", "token": "petals", "target": k, "ins": f"<i>{m}</i>: {mean}. Drag <b>petals</b> to {where}.", "set": ["sh_" + k], "pop": "Shanti"}
            for k, m, mean, where in SHANTI]},
        {"t": "Prasad and blessings", "d": "Share prasad and touch the elders’ feet.",
         "why": "The havan ends with sharing and respect.", "hint": "Finish by sharing and asking elders for blessings.",
         "tokens": ["prasad", "hands"], "tasks": [
            {"t": "drop", "token": "prasad", "target": "dadi", "ins": "Give <b>prasad</b> to Dadi.", "set": ["pr_dadi"], "pop": "Thank you!"},
            {"t": "drop", "token": "prasad", "target": "dada", "ins": "Now to <b>Dada</b>.", "set": ["pr_dada"], "pop": "Shabash!"},
            {"t": "drop", "token": "prasad", "target": "mummy", "ins": "Next, <b>Mummy</b>.", "set": ["pr_mummy"], "pop": "Bahut badhiya!"},
            {"t": "drop", "token": "prasad", "target": "papa", "ins": "And to <b>Papa</b>.", "set": ["pr_papa"], "pop": "Wah!"},
            {"t": "drop", "token": "hands", "target": "dadi", "ins": "Touch Dadi’s feet for her blessing: drag <b>your folded hands</b> to Dadi.", "pop": "Khush raho!"},
            {"t": "drop", "token": "hands", "target": "dada", "ins": "And Dada’s feet.", "pop": "Jeete raho!"}]},
    ],
}


def game_data():
    PUJA["scene"] = ra.puja_scene()
    HAVAN["scene"] = ra.havan_scene()
    used = set(NAMES)
    return {"root": "{root}", "names": NAMES, "icons": {k: ra.ICONS[k] for k in used if k in ra.ICONS},
            "rituals": {"puja": PUJA, "havan": HAVAN}}
