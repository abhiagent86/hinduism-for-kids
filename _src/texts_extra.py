"""Sacred Texts: closer looks at the four Vedas, famous Upanishads and popular Puranas."""
from lib import deeper, families

VEDAS = [
    ("Rig Veda", "ऋग्वेद", "#7a1f2b", "Hymns of praise",
     "The oldest Veda: 1,028 hymns in ten books, praising the powers of nature as gods. Agni (fire) carries offerings to the gods, Indra brings rain and thunder, Surya lights the world, Vayu is the wind, Varuna keeps the order of the universe, and Usha is the dawn.",
     'The <a href="{root}daily-puja/#mantras">Gayatri Mantra</a> (3.62.10), and the <b>Nasadiya Sukta</b> (10.129), a creation hymn that wonders how the universe began, and ends by saying that perhaps even the one watching from the highest heaven does not know.',
     "Recited by the <i>hotri</i> priest, who invites the gods to the ceremony."),
    ("Sama Veda", "सामवेद", "#9b3442", "Songs and melodies",
     "Almost all of its 1,875 verses come from the Rig Veda, but here they are set to tunes so they can be sung during ceremonies. It is the Veda of music.",
     'Many trace the roots of Indian classical music to Sama chanting. In the <a href="{root}gita/">Bhagavad Gita</a> Krishna says, “Among the Vedas, I am the Sama Veda” (10.22). The Kena and Chandogya Upanishads belong to it.',
     "Sung by the <i>udgatri</i> priest."),
    ("Yajur Veda", "यजुर्वेद", "#7a1f2b", "Words for ceremonies",
     "A handbook for priests: the words, in verse and in prose, to say at each step of a <i>yagna</i>, from building the fire altar to making the offerings. It comes in two versions, the <b>Shukla</b> (white) and the <b>Krishna</b> (black) Yajur Veda.",
     "The <b>Shri Rudram</b>, a great hymn to Shiva still chanted in Shiva temples, and the <b>Isha Upanishad</b>, which is its final chapter. The Katha, Taittiriya and Brihadaranyaka Upanishads also belong to it.",
     "Used by the <i>adhvaryu</i> priest, who does the actions of the ceremony."),
    ("Atharva Veda", "अथर्ववेद", "#9b3442", "Prayers for everyday life",
     "About 730 hymns in 20 books for ordinary life: healing and herbs, protection from harm, a happy home, weddings, farming, and peace between people.",
     "The <b>Bhumi Sukta</b>, a hymn to Mother Earth: “The Earth is my mother, and I am her child” (12.1.12). Ayurveda, India's traditional medicine, looks back to it, and the Mundaka, Mandukya and Prashna Upanishads belong to it.",
     "Linked to the <i>brahman</i> priest, who watches over the whole ceremony so that nothing goes wrong."),
]

UPANISHADS = [
    ("Isha", "ईश", "Shukla Yajur Veda", "God in everything",
     "Only 18 verses long. It begins <i>Isha vasyam idam sarvam</i>: “God fills everything in this world.” So enjoy what you have been given, and don't be greedy for what belongs to others."),
    ("Kena", "केन", "Sama Veda", "“By whom?”",
     "By whose power do our eyes see and our minds think? In its story, the gods boast about winning a battle. A mysterious spirit shows them that Agni cannot burn a single blade of grass and Vayu cannot blow it away. Then the goddess <b>Uma</b> appears and tells Indra the secret: all their power came from Brahman."),
    ("Katha", "कठ", "Krishna Yajur Veda", "Nachiketa and the chariot",
     "The boy Nachiketa asks Yama, the god of death, what happens after we die. Yama says we are like a chariot: the body is the chariot, the senses are the horses, the mind is the reins, and wisdom is the driver. Swami Vivekananda's famous call, “Arise, awake!”, comes from here."),
    ("Mundaka", "मुण्डक", "Atharva Veda", "Truth alone triumphs",
     "India's national motto, <b>Satyameva Jayate</b>, “Truth alone triumphs”, comes from this Upanishad (3.1.6). It also pictures two birds on one tree: one busily eats the fruit, while the other calmly watches."),
    ("Mandukya", "माण्डूक्य", "Atharva Veda", "All about Om",
     'The shortest of the main Upanishads, just 12 verses, all about <a href="{root}symbols/#om">Om</a>. It explains the three sounds A-U-M as waking, dreaming and deep sleep, and the silence after them as our deepest self.'),
    ("Taittiriya", "तैत्तिरीय", "Krishna Yajur Veda", "A teacher's advice",
     'A teacher\'s parting words to students: “Speak the truth. Follow dharma.” And: “Treat your mother, your father, your teacher and your guest as God” (<i>Matru devo bhava, Pitru devo bhava, Acharya devo bhava, Atithi devo bhava</i>). See <a href="{root}values/#respect">Values</a>.'),
    ("Chandogya", "छान्दोग्य", "Sama Veda", "“You are that”",
     "The sage Uddalaka teaches his son Shvetaketu with salt dissolved in water: you cannot see the salt, but every sip tastes of it. Brahman is like that, hidden in everything. <i>Tat tvam asi</i>, he says: “You are that.”"),
    ("Brihadaranyaka", "बृहदारण्यक", "Shukla Yajur Veda", "From darkness to light",
     "The longest Upanishad; its name means “the great forest teaching”. It gives us the prayer <i>Asato ma sadgamaya</i>: “Lead me from untruth to truth, from darkness to light, from death to immortality” (1.3.28), and the great saying <i>Aham Brahmasmi</i>, “I am Brahman”."),
]

PURANAS = [
    ("Bhagavata Purana", "भागवत पुराण", "#3f5ea8", "Vishnu and Krishna",
     'The best loved of all. Its twelve books tell of Vishnu\'s avatars, of <a href="{root}stories/dhruva/">Dhruva</a> and <a href="{root}stories/prahlad-holika/">Prahlad</a> and, in the famous tenth book, of <a href="{root}stories/krishna-vrindavan/">Krishna\'s childhood in Vrindavan</a>. Families gather to hear it over seven days in a <i>Bhagavat Saptah</i>.'),
    ("Vishnu Purana", "विष्णु पुराण", "#3f5ea8", "Creation and the avatars",
     'One of the oldest Puranas: how the world was made, the <a href="{root}big-ideas/#yugas">ages of time</a>, the avatars of Vishnu, and the stories of Dhruva, Prahlad and Krishna.'),
    ("Shiva Purana", "शिव पुराण", "#2f4b6e", "Shiva's family",
     'Shiva\'s stories: <a href="{root}stories/sati-shakti-peethas/">Sati and Daksha\'s yagna</a>, <a href="{root}stories/parvati-shiva/">Parvati\'s devotion</a>, <a href="{root}stories/ganesha-birth/">the birth of Ganesha</a>, the deeds of Kartikeya, and the twelve Jyotirlingas.'),
    ("Markandeya Purana", "मार्कण्डेय पुराण", "#b5172b", "The Goddess",
     'Named after the sage Markandeya. It holds the <b>Devi Mahatmya</b>, 700 verses on how <a href="{root}stories/durga-mahishasura/">the Goddess defeated Mahishasura</a>, recited during Navratri. Read more about <a href="{root}gods/#mahadevi">Mahadevi</a>.'),
    ("Skanda Purana", "स्कन्द पुराण", "#c8922f", "Holy places",
     'The biggest Purana, with over 81,000 verses, named after <a href="{root}gods/#kartikeya">Skanda (Kartikeya)</a>. It is like a giant guidebook to holy places, from Kashi to Kedarnath, and many families say the <b>Satyanarayan Katha</b> comes from it.'),
    ("Garuda Purana", "गरुड पुराण", "#3f7d3a", "Life and the soul",
     'A conversation between Vishnu and his eagle, Garuda, about how to live well and what happens to the soul after death. Many North Indian families read it in the days after a loved one dies (see <a href="{root}samskaras/#antyeshti">the last samskara</a>).'),
    ("Devi Bhagavata Purana", "देवी भागवत पुराण", "#8b1a2b", "Mahadevi",
     "Twelve books praising Mahadevi as the mother of the whole universe. Some lists count it among the eighteen major Puranas; others call it an Upapurana, a “minor” Purana."),
]


def vedas_html():
    cards = "".join(
        f'<div class="card book" style="border-top:10px solid {col}"><span class="tag">{tag}</span>'
        f'<h3>{n} <span class="dev">{dv}</span></h3><p>{cov}</p><p><b>Famous for:</b> {fam}</p><p class="small muted">{pr}</p></div>'
        for n, dv, col, tag, cov, fam, pr in VEDAS)
    layers = families(
        "<p>Each Veda is like a house with four floors. The <b>Samhitas</b> are the hymns themselves. The <b>Brahmanas</b> explain the ceremonies. "
        "The <b>Aranyakas</b> are “forest books” for people who went to the forest to meditate. The <b>Upanishads</b> hold the deep thinking. "
        "Because they come at the end, the Upanishads are also called <b>Vedanta</b>, “the end of the Vedas”.</p>",
        "Four layers in every Veda")
    return ('<p class="intro">The word <i>Veda</i> means “knowledge”. Each of the four Vedas has its own job, a bit like four members of a team at a great fire ceremony.</p>'
            f'<div class="grid two">{cards}</div>{layers}')


def upanishads_html():
    cards = "".join(
        f'<div class="card"><span class="tag">{v}</span><h3>{n} <span class="dev">{dv}</span></h3><p><b>{idea}{"" if idea[-1] in "?”!." else "."}</b> {txt}</p></div>'
        for n, dv, v, idea, txt in UPANISHADS)
    return ('<p class="intro">Tradition counts 108 Upanishads. About ten to thirteen of them are called the <b>principal</b> Upanishads, because great teachers such as Adi Shankaracharya explained them. '
            'Here are eight of the best known, each with the Veda it belongs to.</p>'
            f'<div class="grid">{cards}</div>'
            + deeper('<p>Many lines Hindus use every day come from the Upanishads: the peace chant <i>Om shanti shanti shanti</i>, the prayer <i>Asato ma sadgamaya</i>, and the idea that '
                     '<a href="{root}big-ideas/#atman">Atman</a> and <a href="{root}big-ideas/#brahman">Brahman</a> are one. The <a href="{root}gita/">Bhagavad Gita</a> is often called the essence of the Upanishads.</p>'))


def puranas_html():
    cards = "".join(
        f'<div class="card book" style="border-top:10px solid {col}"><span class="tag">{tag}</span>'
        f'<h3>{n} <span class="dev">{dv}</span></h3><p>{txt}</p></div>'
        for n, dv, col, tag, txt in PURANAS)
    all18 = ("<p><b>The eighteen major Puranas:</b> Brahma, Padma, Vishnu, Shiva (some lists say Vayu), Bhagavata, Naradiya, Markandeya, Agni, Bhavishya, Brahmavaivarta, "
             "Linga, Varaha, Skanda, Vamana, Kurma, Matsya, Garuda and Brahmanda. One old way of sorting them links six to Vishnu, six to Shiva and six to Brahma, "
             "though every Purana honours many gods.</p>"
             '<p><b>A memory trick.</b> Students learned the list with a Sanskrit verse made of first sounds: '
             '<span class="dev">मद्वयं भद्वयं चैव ब्रत्रयं वचतुष्टयम्। अ-ना-प-लिं-ग-कू-स्कानि पुराणानि पृथक् पृथक्॥</span> '
             "It means two starting with <i>Ma</i> (Matsya, Markandeya), two with <i>Bha</i> (Bhagavata, Bhavishya), three with <i>Bra</i> (Brahma, Brahmanda, Brahmavaivarta), "
             "four with <i>Va</i> (Vishnu, Vayu, Varaha, Vamana), and then Agni, Naradiya, Padma, Linga, Garuda, Kurma and Skanda. Count them: 2 + 2 + 3 + 4 + 7 = 18!</p>")
    return ('<p class="intro"><i>Purana</i> means “ancient”. The Puranas tell how the world was made, the families of gods, sages and kings, and the great deeds of the gods. '
            'There are eighteen major Puranas (<i>Mahapuranas</i>) and many minor ones (<i>Upapuranas</i>); the major ones alone are said to hold about 400,000 verses. '
            'Many of the stories on this site come from them.</p>'
            f'<div class="grid two">{cards}</div>'
            + deeper(all18, "All eighteen, and a memory trick"))
