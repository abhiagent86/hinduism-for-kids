"""Tradition labels: say plainly whether something is widely shared by Hindus, comes from one
particular text, is a regional practice, is the view of one school, or comes from a later retelling.
Every label links to the key on the About page."""
from lib import esc

KINDS = {
    "shared": ("Widely shared", "Believed or practised by most Hindus"),
    "text":   ("From a text", "Told in a particular scripture, such as one Purana"),
    "region": ("Regional", "How it is done or told in one part of India"),
    "school": ("One tradition", "The view of one tradition or school of thought"),
    "retold": ("Later retelling", "From a later poem, retelling or popular tradition, not the oldest text"),
}


def tl(kind, text=""):
    label, tip = KINDS[kind]
    body = f'<b>{label}</b>' + (f'<span>{text}</span>' if text else "")
    return f'<span class="tl tl-{kind}" title="{esc(tip)}">{body}</span>'


def srcline(items, head="Where this comes from"):
    """A short row of labels under a heading or card."""
    pills = "".join(tl(k, t) for k, t in items)
    return (f'<div class="srcline"><span class="srcline-h">{head}:</span>{pills}'
            f'<a class="srcline-key" href="{{root}}about/#labels">What do the labels mean?</a></div>')


def srcbox(items, head="Where this story comes from", note=""):
    """A fuller box for story pages: one line per source, each with its label."""
    rows = "".join(f'<li>{tl(k)} {t}</li>' for k, t in items)
    n = f'<p class="small">{note}</p>' if note else ""
    return (f'<aside class="srcbox" id="where-from"><b class="h">{head}</b><ul>{rows}</ul>{n}'
            f'<p class="small muted">Our stories are short retellings for children. <a href="{{root}}sources/">See all our sources</a> · '
            f'<a href="{{root}}about/#labels">What do the labels mean?</a></p></aside>')


def key_html():
    rows = "".join(f'<li>{tl(k)} <span>{tip}.</span></li>' for k, (lab, tip) in KINDS.items())
    return f'<ul class="tl-key">{rows}</ul>'


def legend_strip():
    """One-line reminder at the top of the busiest pages."""
    return ('<p class="tl-strip"><span>Look out for these labels:</span>' + "".join(tl(k) for k in KINDS) +
            '<a href="{root}about/#labels">What they mean</a></p>')


# ---------------------------------------------------------------- gods
GOD_SRC = {
    "brahma": [("shared", "the creator in the Trimurti"), ("text", "Puranas: several stories explain why he has so few temples")],
    "saraswati": [("shared", "goddess of learning and the arts"), ("text", "Rig Veda: a holy river; Puranas: Brahma's wife")],
    "vishnu": [("shared", "the preserver"), ("school", "Vaishnavas worship him as the one Supreme God")],
    "lakshmi": [("shared", "goddess of wealth and good fortune"), ("text", "Puranas: she rises from the churning of the ocean")],
    "rama": [("text", "Valmiki Ramayana"), ("retold", "Ramcharitmanas of Tulsidas, most loved in North India"), ("shared", "seventh avatar of Vishnu")],
    "sita": [("text", "Valmiki Ramayana"), ("school", "many devotional traditions: an avatar of Lakshmi")],
    "krishna": [("text", "Mahabharata and Bhagavata Purana"), ("school", "Gaudiya Vaishnavas: Krishna is the source of all the avatars")],
    "radha": [("retold", "Jayadeva's Gita Govinda (1100s) and the Brahma Vaivarta Purana; she is not named in the Bhagavata Purana"),
              ("region", "especially loved in Braj (Vrindavan, Barsana) and Bengal")],
    "shiva": [("shared", "the transformer"), ("school", "Shaivas worship him as the one Supreme God")],
    "parvati": [("shared", "Shiva's wife and the mother of Ganesha and Kartikeya"), ("text", "Shiva Purana"), ("retold", "Kalidasa's poem Kumarasambhava")],
    "ganesha": [("shared", "worshipped first, before almost every puja"), ("text", "different Puranas tell his birth differently")],
    "kartikeya": [("region", "North India: usually Ganesha's elder brother"), ("region", "South India: Murugan, the younger brother, married to Valli and Devasena")],
    "hanuman": [("text", "Valmiki Ramayana: son of Anjana and Kesari, blessed by Vayu"), ("text", "Shiva Purana: an avatar of Shiva"),
                ("region", "Shiva's avatar is a belief held widely in North India")],
    "durga": [("text", "Devi Mahatmya (Markandeya Purana)"), ("school", "Shaktas worship the Goddess as supreme"),
              ("region", "Durga Puja in Bengal, garba in Gujarat")],
    "kali": [("text", "Devi Mahatmya"), ("region", "especially loved in Bengal and Assam"), ("retold", "Kali standing on Shiva: later Bengali tradition")],
}

TREE_SRC = [("shared", "Shiva, Parvati, Ganesha and Kartikeya as one family"), ("text", "Hanuman as Shiva's avatar: Shiva Purana"),
            ("retold", "Radha: devotional poetry and later Puranas"), ("school", "Mahadevi as the supreme power: Shakta tradition")]

AVATAR_SRC = [("text", "several Puranas give lists of ten"), ("text", "the Bhagavata Purana names 22 or more avatars"),
              ("region", "lists differ: some name Balarama at number 9, others the Buddha")]

SHIVA_AV_SRC = [("text", "Shiva Purana (nineteen avatars) and Kurma Purana (twenty-eight)"), ("school", "Shaiva traditions")]

MAHADEVI_SRC = [("school", "Shakta tradition: the Goddess as the supreme being"), ("text", "Devi Mahatmya and Devi Bhagavata Purana")]

TRADITIONS_CALLOUT = (
    '<div class="callout families"><b class="h">Many traditions, one family of beliefs</b>'
    '<p>Hindus share many beliefs, but they do not all see God in the same way. <b>Vaishnavas</b> worship Vishnu, often as Krishna or Rama, as the one Supreme God. '
    '<b>Shaivas</b> worship Shiva. <b>Shaktas</b> worship the Great Goddess. <b>Smartas</b> honour several deities as forms of the one Brahman. '
    'The idea of three gods with three jobs, the <b>Trimurti</b>, comes from the Puranas and is widely taught, but each tradition places its own deity at the top. '
    'This page follows common North Indian practice and marks where traditions differ.</p></div>')

# ---------------------------------------------------------------- big ideas
BELIEF_SRC = {
    "brahman": [("text", "Upanishads"), ("shared", "one reality worshipped in many forms")],
    "atman": [("text", "Upanishads"), ("school", "Advaita, Vishishtadvaita and Dvaita explain Atman and Brahman differently")],
    "elements": [("text", "Upanishads"), ("school", "explained in detail by Samkhya philosophy and Ayurveda")],
    "dharma": [("shared", ""), ("text", "Bhagavad Gita, the epics and the Dharmashastras")],
    "karma": [("shared", ""), ("text", "Upanishads and Bhagavad Gita")],
    "samsara": [("shared", ""), ("text", "Upanishads and Bhagavad Gita")],
    "yugas": [("text", "Mahabharata and Puranas, such as the Vishnu and Bhagavata Puranas"), ("shared", "the four ages")],
    "moksha": [("shared", "the final goal"), ("school", "schools differ on what moksha is like: becoming one with Brahman, or living for ever close to God")],
    "goals": [("text", "the epics and the Dharmashastras")],
    "ashramas": [("text", "the Dharmashastras (old books of law and duty): an ideal pattern, not a rule everyone follows")],
    "many-forms": [("shared", ""), ("school", "each tradition has its own favourite form of God")],
}

SCHOOLS_HTML = (
    '<h4>Three famous schools</h4><div class="scroll-x"><table class="plain"><thead><tr><th>School</th><th>Teacher</th><th>The soul and God are…</th></tr></thead><tbody>'
    '<tr><td><b>Advaita</b> (“not two”)</td><td>Adi Shankaracharya, about the 700s</td><td>one and the same. Only Brahman is fully real.</td></tr>'
    '<tr><td><b>Vishishtadvaita</b> (“one, with differences”)</td><td>Ramanuja, 1000s–1100s</td><td>like a ray and the sun: truly part of God, but not the whole of God.</td></tr>'
    '<tr><td><b>Dvaita</b> (“two”)</td><td>Madhvacharya, 1200s</td><td>always different: the soul is God’s loving servant.</td></tr>'
    '</tbody></table></div><p>All three are part of <b>Vedanta</b>, and all three base their teaching on the same texts: the Upanishads, the Bhagavad Gita and the Brahma Sutras. They simply read them differently.</p>')

SYM_SRC = {
    "om": [("shared", ""), ("text", "Mandukya Upanishad")],
    "swastika": [("shared", "used by Hindus, Jains and Buddhists")],
    "lotus": [("shared", ""), ("text", "Bhagavad Gita 5.10")],
    "tilak": [("school", "U-shape: Vaishnava; three lines of ash: Shaiva"), ("region", "styles differ by region and family")],
    "kalash": [("shared", "")],
    "diya": [("shared", "")],
    "shankh": [("shared", "")],
    "tulsi": [("school", "especially in Vaishnava homes")],
    "trishul": [("school", "Shaiva and Shakta traditions")],
    "rudraksha": [("school", "especially Shaiva traditions")],
}

# ---------------------------------------------------------------- daily life
PUJA_SRC = [("region", "a common North Indian order"), ("shared", "a lamp, flowers, food and aarti are offered almost everywhere")]
MANTRA_SRC = [("text", "Gayatri: Rig Veda; Asato ma: Brihadaranyaka Upanishad"), ("shared", "traditional verses to Ganesha, Saraswati, the guru and Shiva")]
AARTI_SRC = [("region", "Om Jai Jagdish Hare: sung all over North India"), ("retold", "a Hindi song from the 1800s, not an ancient text")]
CHALISA_SRC = [("retold", "a Hindi devotional poem traditionally credited to Tulsidas, 1500s"), ("region", "especially loved in North India")]
SAMSKARA_SRC = [("text", "the Grihya Sutras and later texts: lists range from about 12 to 40"), ("region", "which ones a family keeps differs by region and community")]

FEST_SRC = {
    "lohri": [("region", "Lohri: Punjab and North India"), ("region", "the same season: Pongal in Tamil Nadu, Bihu in Assam, kite-flying Uttarayan in Gujarat")],
    "basant": [("region", "North and East India; Saraswati Puja in Bengal")],
    "shivaratri": [("shared", "across India and Nepal"), ("text", "the Puranas give several reasons for the night, such as Shiva's wedding to Parvati")],
    "holi": [("shared", "across North India, and now worldwide"), ("retold", "Holika's bonfire: a later popular tradition"), ("region", "Lathmar Holi: Barsana")],
    "ramnavami": [("shared", ""), ("text", "Valmiki Ramayana")],
    "hanuman": [("region", "North India: the Chaitra full moon; other dates in parts of South India")],
    "rakhi": [("region", "especially North and West India"), ("retold", "Draupadi and Krishna's cut finger: a popular story, not in the Mahabharata text")],
    "janmashtami": [("shared", ""), ("text", "Bhagavata Purana"), ("region", "dahi handi: Maharashtra")],
    "ganesh": [("shared", ""), ("region", "biggest in Maharashtra, where public pandals began in the 1890s")],
    "navratri": [("shared", ""), ("region", "Durga Puja in Bengal, garba in Gujarat, Golu dolls in Tamil Nadu, Ramlila in North India")],
    "diwali": [("shared", "the festival of lights"), ("region", "North India: Rama's return"), ("region", "South India: Krishna's victory over the demon Narakasura"),
               ("region", "Bengal: Kali Puja")],
    "chhath": [("region", "Bihar, Jharkhand, eastern Uttar Pradesh and the Terai of Nepal")],
}

# ---------------------------------------------------------------- holy places
CHARDHAM_SRC = [("shared", "the four corners of India"), ("retold", "linked by tradition to Adi Shankaracharya")]
JYOTIR_SRC = [("text", "Shiva Purana and the hymn of the twelve jyotirlingas"), ("region", "a few of the twelve are claimed by more than one town")]

# ---------------------------------------------------------------- stories
# (kind, what). "text" = told in that scripture; "retold" = later retelling or popular tradition.
STORY_SRC = {
    "ramayana": ([("text", "<b>Valmiki Ramayana</b> (Sanskrit): the main events of all seven chapters."),
                  ("retold", "<b>Ramcharitmanas</b> of Tulsidas (Awadhi, 1500s): the version most loved in North India."),
                  ("retold", "The <b>Lakshman Rekha</b>, and Shabari tasting each berry before offering it, come from later retellings and popular tradition, not from Valmiki's text.")], ""),
    "mahabharata": ([("text", "<b>Mahabharata</b> of Vyasa (Sanskrit): the main events of all eight chapters."),
                     ("retold", "Some well-known details, such as Draupadi calling on Krishna in the dice hall, are found in many popular versions but not in every old manuscript.")], ""),
    "krishna-vrindavan": ([("text", "<b>Bhagavata Purana</b>, book 10: the butter thief, Kaliya, Govardhan and the defeat of Kamsa in Mathura."), ("text", "Also told in the Harivamsha and the Vishnu Purana.")], ""),
    "ganesha-birth": ([("text", "<b>Shiva Purana</b> (Rudra Samhita): the version told here."),
                       ("text", "<b>Brahma Vaivarta Purana</b>: a different version, in which the planet Shani's glance causes the loss of his head.")], ""),
    "churning-ocean": ([("text", "<b>Bhagavata Purana</b>, book 8; <b>Vishnu Purana</b>, book 1; and the <b>Mahabharata</b> (Adi Parva).")], ""),
    "hanuman-sun": ([("text", "<b>Valmiki Ramayana</b>, Kishkindha and Uttara Kandas: the leap at the sun and the blessings of the gods."),
                     ("retold", "<b>Hanuman Chalisa</b>: the famous line about swallowing the sun like a sweet fruit.")], ""),
    "ganesha-race": ([("retold", "<b>Popular tradition</b>, especially in Tamil Nadu: the fruit of wisdom, and Murugan going to the hill of Palani."),
                      ("text", "<b>Shiva Purana</b> (Kumara Khanda): a related version, in which the race decides which brother will marry first.")], ""),
    "durga-mahishasura": ([("text", "<b>Devi Mahatmya</b> (Markandeya Purana, chapters 2–4)."),
                           ("shared", "Remembering the battle over the nine nights of Navratri is a festival tradition.")], ""),
    "kali-raktabija": ([("text", "<b>Devi Mahatmya</b>, chapters 7–8: Kali, Chanda and Munda, and Raktabija."),
                        ("region", "Kali standing on Shiva: later tradition, especially in Bengal.")], ""),
    "sati-shakti-peethas": ([("text", "<b>Shiva Purana</b> and <b>Bhagavata Purana</b>, book 4: Daksha's sacrifice and Sati's death."),
                             ("text", "Shiva carrying Sati and the pieces falling to Earth: later texts such as the <b>Devi Bhagavata</b> and <b>Kalika Puranas</b>."),
                             ("region", "Lists of the Shakti Peethas differ: 51, 52 or 108 places, and some places are claimed by more than one temple.")], ""),
    "parvati-shiva": ([("text", "<b>Shiva Purana</b> (Rudra Samhita)."), ("retold", "<b>Kumarasambhava</b>, a much-loved Sanskrit poem by Kalidasa.")], ""),
    "prahlad-holika": ([("text", "<b>Bhagavata Purana</b>, book 7, and <b>Vishnu Purana</b>: Prahlad's devotion and Narasimha. The king tries to harm Prahlad in many ways, fire among them."),
                        ("retold", "<b>Holika</b> and the bonfire: a later, much-loved tradition behind Holika Dahan.")], ""),
    "dhruva": ([("text", "<b>Bhagavata Purana</b>, book 4, and <b>Vishnu Purana</b>, book 1.")], ""),
    "shravan-kumar": ([("text", "<b>Valmiki Ramayana</b>, Ayodhya Kanda: Dasharatha's accident and the parents' curse. In Valmiki's text the boy is not named."),
                       ("retold", "The name <b>Shravan Kumar</b> and the baskets on a pole come from later North Indian retellings.")], ""),
    "ganga-to-earth": ([("text", "<b>Valmiki Ramayana</b>, Bala Kanda, and <b>Bhagavata Purana</b>, book 9.")], ""),
}

CSS = '''
.tl{display:inline-flex;align-items:baseline;gap:5px;font-size:.8rem;line-height:1.3;padding:2px 9px;border-radius:999px;border:1.5px solid;background:#fff;margin:2px 4px 2px 0;vertical-align:baseline}
.tl b{font:800 .72rem var(--font-display);letter-spacing:.05em;text-transform:uppercase;white-space:nowrap}
.tl span{color:var(--ink)}
.tl-shared{border-color:#2f7d4f}.tl-shared b{color:#2f7d4f}
.tl-text{border-color:#1f5f99}.tl-text b{color:#1f5f99}
.tl-region{border-color:#b5601a}.tl-region b{color:#b5601a}
.tl-school{border-color:#6b3fa0}.tl-school b{color:#6b3fa0}
.tl-retold{border-color:#7a5c3e}.tl-retold b{color:#7a5c3e}
.srcline{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 0;margin:10px 0 4px;font-size:.85rem}
.srcline-h{font:800 .8rem var(--font-display);color:var(--ink-soft);margin-right:6px}
.srcline-key{font-size:.78rem;margin-left:4px}
.srcbox{background:#fff;border:2px solid var(--sand);border-left:6px solid #1f5f99;border-radius:14px;padding:12px 16px;margin:6px 0 18px}
.srcbox .h{font-family:var(--font-display);color:var(--maroon)}
.srcbox ul{list-style:none;padding:0;margin:8px 0 4px;display:grid;gap:6px}
.srcbox li{font-size:.95rem}
.tl-key{list-style:none;padding:0;margin:10px 0;display:grid;gap:8px}
.tl-key li{display:flex;flex-wrap:wrap;gap:6px;align-items:baseline}
.tl-strip{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px;font-size:.85rem;background:var(--paper-2);border-radius:12px;padding:8px 12px}
.tl-strip>span{font:800 .8rem var(--font-display);color:var(--ink-soft);margin-right:4px}
.tl-strip a{margin-left:4px}
'''
