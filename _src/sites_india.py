"""Holy Places: twelve pilgrimage places across India (with the all-India Char Dham), Shiva's twelve jyotirlingas, an all-India picture map."""
from lib import esc

DHAM = {"badrinath", "dwarka", "puri", "rameswaram"}

# id, name, devanagari, state, lat, lon, photo key, caption, why it's holy, what pilgrims do, did you know, read links, label offset on the map
PLACES = [
 ("varanasi", "Varanasi (Kashi)", "वाराणसी", "Uttar Pradesh", 25.32, 83.01, "varanasi", "Morning aarti on the ghats of Varanasi.",
  "One of the oldest living cities on Earth and the city of <a href=\"{root}gods/#shiva\">Shiva</a>. The Kashi Vishwanath temple is one of Shiva's twelve <a href=\"#jyotirlingas\">jyotirlingas</a>.",
  "Pilgrims bathe in the Ganga at sunrise from the city's more than 80 <b>ghats</b> (stone steps), and every evening crowds gather for the spectacular Ganga Aarti at Dashashwamedh Ghat.",
  "Many Hindus hope to visit Kashi at least once in their life.", [("How Ganga came to Earth", "{root}stories/ganga-to-earth/")], (14, 16)),
 ("badrinath", "Badrinath", "बद्रीनाथ", "Uttarakhand · Char Dham, north", 30.74, 79.49, "badrinath", "Badrinath temple in the early morning.",
  "A brightly painted temple to <a href=\"{root}gods/#vishnu\">Vishnu</a> as Badrinarayan, high in the Himalayas beside the Alaknanda river, one of the sources of the Ganga. It is the northern home of the all-India <a href=\"#chardham\">Char Dham</a>.",
  "Pilgrims bathe in a natural hot spring, Tapt Kund, before darshan. Snow closes the temple in winter, and it reopens in spring.",
  "Badrinath belongs to two famous circuits: the Char Dham of all India and the “little” Char Dham of Uttarakhand.", [("Meet Vishnu", "{root}gods/#vishnu")], (14, -8)),
 ("dwarka", "Dwarka", "द्वारका", "Gujarat · Char Dham, west", 22.24, 68.97, "dwarka", "The Dwarkadhish temple in Dwarka.",
  "The city of <a href=\"{root}gods/#krishna\">Krishna</a>, on the shore of the Arabian Sea. After leaving Mathura, Krishna built his golden kingdom here. The Dwarkadhish temple, the temple of “the king of Dwarka”, is the western home of the all-India Char Dham.",
  "Pilgrims bathe at Gomti Ghat, where the Gomti creek meets the Arabian Sea. (This is not the Gomti river of Lucknow.) Then they climb 56 steps to the temple’s Swarga Dwar, the “gate of heaven”. A flag made from 52 yards of cloth flies from the tower. It shows the sun and the moon, a sign that Krishna will stay as long as they shine, and it is changed five times a day.",
  "Stories say the sea swallowed Krishna's city after he left the world. Divers have found ancient stone remains under the water off the coast.", [("Meet Krishna", "{root}gods/#krishna"), ("The Mahabharata", "{root}stories/mahabharata/")], (14, 5)),
 ("puri", "Puri", "पुरी", "Odisha · Char Dham, east", 19.80, 85.82, "puri", "Walking to the Jagannath temple in Puri.",
  "Home of <b>Jagannath</b>, “Lord of the universe”, a form of <a href=\"{root}gods/#krishna\">Krishna</a>, worshipped with his brother Balabhadra and sister Subhadra. Puri, beside the Bay of Bengal, is the eastern home of the all-India Char Dham.",
  "Every summer, at the <b>Rath Yatra</b>, the three deities ride out on enormous wooden chariots, pulled through the streets by thousands of devotees. The temple kitchen cooks food for thousands of people every day, shared as <i>mahaprasad</i>.",
  "Jagannath and his brother and sister have huge round eyes and are carved from wood. The English word “juggernaut”, meaning a huge unstoppable force, comes from Jagannath's giant chariots!", [("Meet Krishna", "{root}gods/#krishna")], (14, 5)),
 ("rameswaram", "Rameswaram", "रामेश्वरम्", "Tamil Nadu · Char Dham, south", 9.29, 79.31, "rameswaram", "A gopuram (gateway tower) of the Ramanathaswamy temple.",
  "An island town near the southern tip of India, where <a href=\"{root}gods/#rama\">Rama</a> prayed to <a href=\"{root}gods/#shiva\">Shiva</a> before crossing the sea to Lanka. The Ramanathaswamy temple is one of the twelve <a href=\"#jyotirlingas\">jyotirlingas</a> and the southern home of the all-India Char Dham.",
  "Pilgrims bathe in the sea and then in 22 sacred wells (<i>theerthams</i>) inside the temple, each with its own water. The temple has the longest corridor of any Hindu temple in India, lined with more than a thousand carved pillars.",
  "One story says Hanuman was late bringing a lingam from the Himalayas, so Rama made one out of sand from the beach, and that is the lingam worshipped here.", [("The Ramayana", "{root}stories/ramayana/"), ("Meet Shiva", "{root}gods/#shiva")], (-118, 5)),
 ("ayodhya", "Ayodhya", "अयोध्या", "Uttar Pradesh", 26.80, 82.20, "ayodhya", "The Ram Mandir in Ayodhya.",
  "The birthplace of <a href=\"{root}gods/#rama\">Rama</a>, on the banks of the river Sarayu. A grand new temple to Rama opened here in 2024.",
  "Pilgrims visit Rama's temple and the river, especially on Rama Navami. At Diwali the riverbanks glow with millions of diyas.",
  "Ayodhya is where the people lit lamps to welcome Rama home, the story behind Diwali.", [("The Ramayana", "{root}stories/ramayana/")], (-8, -16)),
 ("vrindavan", "Mathura and Vrindavan", "मथुरा · वृन्दावन", "Uttar Pradesh", 27.58, 77.70, "vrindavan", "Prem Mandir in Vrindavan, lit up at night.",
  "Mathura is where <a href=\"{root}gods/#krishna\">Krishna</a> was born; Vrindavan is where he grew up. Nearby are Govardhan hill and Barsana, Radha's village. Together the area is called <b>Braj</b>.",
  "There are thousands of temples, including Banke Bihari and the marble Prem Mandir. Pilgrims walk around Govardhan hill, and Holi here lasts for days.",
  "People in Vrindavan greet each other with “Radhe Radhe!”", [("Krishna in Vrindavan", "{root}stories/krishna-vrindavan/")], (-130, 22)),
 ("prayagraj", "Prayagraj", "प्रयागराज", "Uttar Pradesh", 25.43, 81.85, "prayagraj", "Pilgrims at the Triveni Sangam.",
  "The <b>Triveni Sangam</b>, where the Ganga and the Yamuna meet, together with the hidden river Saraswati, which tradition says flows unseen beneath them.",
  "Bathing at the Sangam is especially holy. Every twelve years the city hosts the <b>Kumbh Mela</b>, one of the biggest gatherings of people anywhere in the world, honoured by UNESCO as world heritage.",
  "The Kumbh Mela remembers the drops of nectar that fell from the pot of amrit.", [("The churning of the ocean", "{root}stories/churning-ocean/")], (-92, 22)),
 ("tirupati", "Tirupati (Tirumala)", "तिरुपति", "Andhra Pradesh", 13.68, 79.35, "tirupati", "The temple of Venkateswara at Tirumala.",
  "High on the seven hills of Tirumala stands the temple of <b>Venkateswara</b>, also called <b>Balaji</b>, a form of <a href=\"{root}gods/#vishnu\">Vishnu</a>. It is one of the most visited places of worship in the world.",
  "Pilgrims climb the hills, some on foot up thousands of steps, and wait in long queues for a moment of darshan. Many offer their hair as a sign of giving up pride, and everyone goes home with the famous Tirupati laddu as prasad.",
  "A story says Venkateswara borrowed money for his wedding to Padmavati from Kubera, the god of wealth, and devotees' gifts help him repay the loan.", [("Meet Vishnu", "{root}gods/#vishnu"), ("Meet Lakshmi", "{root}gods/#lakshmi")], (14, 5)),
 ("vaishno", "Vaishno Devi", "वैष्णो देवी", "Jammu and Kashmir", 33.03, 74.95, "vaishno", "The shrine of Mata Vaishno Devi.",
  "A cave shrine of the Goddess in the Trikuta mountains. Inside, she is worshipped as three natural rock forms, for Mahakali, Mahalakshmi and Mahasaraswati.",
  "Millions of pilgrims walk the mountain path of about 12 kilometres from the town of Katra, calling out “Jai Mata Di!”",
  "It is one of the most visited pilgrimage sites in India.", [("Meet Durga", "{root}gods/#durga"), ("Mahadevi", "{root}gods/#mahadevi")], (14, 5)),
 ("kedarnath", "Kedarnath", "केदारनाथ", "Uttarakhand", 30.73, 79.07, "kedarnath", "Kedarnath temple below the snowy peaks.",
  "A stone temple to <a href=\"{root}gods/#shiva\">Shiva</a>, high in the Himalayas at about 3,580 metres. It is one of Shiva's twelve <a href=\"#jyotirlingas\">jyotirlingas</a> and one of the “little” Char Dham of Uttarakhand.",
  "Pilgrims trek about 16 kilometres up the mountain, on foot or on ponies. Snow closes the temple in winter, and it reopens in spring.",
  "Tradition says the Pandavas came here to seek Shiva's blessing after the Mahabharata war.", [("Meet Shiva", "{root}gods/#shiva"), ("The Mahabharata", "{root}stories/mahabharata/")], (-92, -8)),
 ("amarnath", "Amarnath", "अमरनाथ", "Jammu and Kashmir", 34.21, 75.50, "amarnath", "The cave of Amarnath.",
  "A cave high in the Himalayas, at almost 3,900 metres, where a natural pillar of ice forms each year. Devotees honour it as a lingam of <a href=\"{root}gods/#shiva\">Shiva</a>.",
  "The pilgrimage happens only in summer, during the month of Shravan, and takes several days on foot or by pony.",
  "A story says Shiva told Parvati the secret of immortality in this cave.", [("Meet Shiva", "{root}gods/#shiva"), ("Parvati's devotion", "{root}stories/parvati-shiva/")], (14, -4)),
]
# Numbering on the map and the cards: the four Char Dham first (as in the Char Dham box), then the rest.
_ORDER = ["badrinath", "dwarka", "puri", "rameswaram", "varanasi", "ayodhya", "vrindavan", "prayagraj", "tirupati", "vaishno", "kedarnath", "amarnath"]
assert sorted(_ORDER) == sorted(p[0] for p in PLACES)
PLACES = sorted(PLACES, key=lambda p: _ORDER.index(p[0]))

# Pins so close on the map that they would cover each other are pushed slightly apart (Kedarnath stays west of Badrinath)
NUDGE = {"kedarnath": (-14, 8), "badrinath": (12, -6)}

# More holy places, in brief (their ids keep older links working)
MORE = [
 ("haridwar", "Haridwar and Rishikesh", "Uttarakhand", "Where the Ganga leaves the Himalayas. Every evening at Har Ki Pauri, priests wave huge flaming lamps over the river; Haridwar is also one of the four homes of the Kumbh Mela. Many families bring children here for their <a href=\"{root}samskaras/#chudakarana\">mundan</a>."),
 ("kurukshetra", "Kurukshetra", "Haryana", "The battlefield of the Mahabharata, where Krishna spoke the <a href=\"{root}gita/\">Bhagavad Gita</a> to Arjuna. At Jyotisar, a banyan tree is said to grow where the Gita was spoken."),
 ("ujjain", "Ujjain", "Madhya Pradesh", "Home of the Mahakaleshwar jyotirlinga, famous for its Bhasma Aarti before dawn, and one of the four homes of the Kumbh Mela."),
 ("pushkar", "Pushkar", "Rajasthan", "A holy lake in the desert with one of the very few temples to <a href=\"{root}gods/#brahma\">Brahma</a>. At the full moon of Kartik, a famous fair fills the desert with camels and pilgrims."),
 ("kamakhya", "Kamakhya", "Assam", "A temple of the Goddess on Nilachal hill, one of the most important <a href=\"{root}stories/sati-shakti-peethas/\">Shakti Peethas</a>."),
 ("madurai", "Madurai", "Tamil Nadu", "The great Meenakshi temple, for the goddess Meenakshi (a form of Parvati) and Shiva as Sundareswarar, with towering gateways covered in colourful carved figures."),
]

# The twelve jyotirlingas: name, place, state, lat, lon
JYOTIRLINGAS = [
 ("Somnath", "Prabhas Patan", "Gujarat", 20.89, 70.40),
 ("Mallikarjuna", "Srisailam", "Andhra Pradesh", 16.07, 78.87),
 ("Mahakaleshwar", "Ujjain", "Madhya Pradesh", 23.18, 75.77),
 ("Omkareshwar", "Mandhata island, river Narmada", "Madhya Pradesh", 22.25, 76.15),
 ("Kedarnath", "Himalayas", "Uttarakhand", 30.73, 79.07),
 ("Bhimashankar", "Sahyadri hills near Pune", "Maharashtra", 19.07, 73.54),
 ("Kashi Vishwanath", "Varanasi", "Uttar Pradesh", 25.31, 83.01),
 ("Trimbakeshwar", "near Nashik, at the source of the Godavari", "Maharashtra", 19.93, 73.53),
 ("Vaidyanath (Baidyanath)", "Deoghar", "Jharkhand", 24.49, 86.70),
 ("Nageshwar", "near Dwarka", "Gujarat", 22.34, 69.08),
 ("Rameshwaram", "Rameswaram island", "Tamil Nadu", 9.29, 79.32),
 ("Grishneshwar", "near the Ellora caves", "Maharashtra", 20.02, 75.17),
]

# ---------------------------------------------------------------- the all-India picture map (coasts only: no land borders are drawn)
LON0, LAT0, SX, SY = 67.5, 36.0, 22.7, 24.5
W, H = 560, 780

def project(lat, lon):
    return 20 + (lon - LON0) * SX, 20 + (LAT0 - lat) * SY

COAST = [(24.3,67.5),(23.8,68.1),(23.5,68.5),(23.1,68.7),(22.8,69.3),(22.85,70.0),(22.95,70.4),(22.55,70.1),(22.45,69.4),(22.3,69.0),
         (21.9,69.1),(21.6,69.6),(21.0,70.4),(20.75,71.0),(21.0,71.6),(21.6,72.2),(22.25,72.55),(21.75,72.75),(21.1,72.7),(20.4,72.85),
         (19.6,72.75),(18.9,72.82),(18.0,73.05),(17.0,73.3),(16.0,73.5),(15.4,73.85),(14.5,74.3),(13.5,74.7),(12.8,74.85),(11.9,75.3),
         (11.2,75.8),(10.4,76.05),(9.7,76.3),(8.9,76.55),(8.4,77.0),(8.08,77.55),(8.4,78.05),(8.8,78.15),(9.15,78.5),(9.2,79.1),
         (9.28,79.45),(9.35,79.1),(9.75,79.1),(10.15,79.3),(10.3,79.85),(10.8,79.85),(11.5,79.77),(12.0,79.85),(12.6,80.2),(13.1,80.3),
         (13.6,80.2),(14.2,80.15),(14.9,80.08),(15.5,80.25),(15.8,80.9),(16.2,81.2),(16.4,81.7),(16.6,82.3),(17.0,82.4),(17.6,83.2),
         (18.0,83.6),(18.5,84.2),(19.0,84.8),(19.5,85.2),(19.8,85.8),(20.1,86.4),(20.5,86.8),(21.0,86.9),(21.5,87.1),(21.65,87.6),
         (21.6,88.2),(21.7,88.8),(21.9,89.4),(22.1,90.0),(22.3,90.6)]
LANKA = [(9.82,80.1),(9.6,80.6),(8.9,81.2),(8.2,81.4),(7.5,81.85),(6.9,81.85),(6.2,81.4),(5.95,80.6),(6.1,80.1),(6.6,79.95),(7.4,79.8),(8.2,79.75),(8.9,79.85),(9.5,80.0)]
GANGA = [(30.99,78.94),(30.73,78.44),(30.15,78.60),(30.09,78.27),(29.95,78.16),(29.37,78.13),(28.2,78.38),(27.39,79.58),(26.45,80.33),(25.43,81.85),(25.15,82.57),(25.32,83.01),(25.58,83.58),(25.57,83.98),(25.6,85.14),(25.25,87.0),(24.81,87.92),(23.6,88.3),(22.6,88.4),(21.8,88.1)]
YAMUNA = [(31.01,78.46),(30.5,77.8),(30.44,77.62),(30.1,77.3),(29.39,77.0),(28.61,77.25),(27.49,77.67),(27.18,78.01),(26.78,79.02),(25.95,80.15),(25.43,81.85)]
GODAVARI = [(19.93,73.53),(19.6,74.7),(19.2,76.0),(18.9,77.5),(18.8,79.0),(18.2,80.6),(17.6,81.3),(17.0,81.78),(16.6,82.2)]
NARMADA = [(22.67,81.75),(23.1,80.6),(23.2,79.9),(22.75,78.2),(22.25,76.15),(22.0,74.8),(21.8,73.6),(21.6,72.9)]
RIDGE = [(35.3,73.6),(34.4,75.6),(33.4,76.6),(32.4,77.8),(31.3,78.9),(30.6,80.2),(29.6,81.6),(28.9,83.3),(28.2,85.0),(27.9,86.9),(27.8,88.6),(27.9,90.3)]


def _path(pts, close=False):
    d = "M" + " L".join(f"{project(a, b)[0]:.1f} {project(a, b)[1]:.1f}" for a, b in pts)
    return d + ("Z" if close else "")


def _line(pts, col, w):
    return f'<path d="{_path(pts)}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


def pmap():
    sea = _path(COAST) + f" L{W} {project(22.3, 90.6)[1]:.1f} L{W} {H} L0 {H} L0 {project(24.3, 67.5)[1]:.1f}Z"
    peaks = []
    for i in range(len(RIDGE) - 1):
        for t in (0.0, 0.5):
            la = RIDGE[i][0] + (RIDGE[i + 1][0] - RIDGE[i][0]) * t
            lo = RIDGE[i][1] + (RIDGE[i + 1][1] - RIDGE[i][1]) * t
            x, y = project(la, lo)
            h = 26 if (i + int(t * 2)) % 2 == 0 else 20
            peaks.append(f'<path d="M{x-18:.0f} {y+8:.0f} L{x:.0f} {y-h:.0f} L{x+18:.0f} {y+8:.0f}Z" fill="#c9b8a0"/><path d="M{x-6:.0f} {y-h+9:.0f} L{x:.0f} {y-h:.0f} L{x+6:.0f} {y-h+9:.0f}Z" fill="#fff"/>')
    jl = []
    for name, place, state, lat, lon in JYOTIRLINGAS:
        x, y = project(lat, lon)
        jl.append(f'<a href="#jyotirlingas" aria-label="{esc(name)} jyotirlinga"><title>{esc(name)} jyotirlinga</title>'
                  f'<path d="M{x:.1f} {y-8:.1f} L{x+6:.1f} {y:.1f} L{x:.1f} {y+8:.1f} L{x-6:.1f} {y:.1f}Z" fill="#2f6db0" stroke="#fff" stroke-width="1.6"/></a>')
    pins = []
    for i, (id_, name, dev, state, lat, lon, *_rest, (dx, dy)) in enumerate(PLACES, 1):
        x, y = project(lat, lon)
        nx, ny = NUDGE.get(id_, (0, 0)); x += nx; y += ny
        short = name.split(" (")[0].replace("Mathura and Vrindavan", "Mathura · Vrindavan")
        dham = id_ in DHAM
        fill, ring = ("#c8922f", '<circle cx="%.1f" cy="%.1f" r="15" fill="none" stroke="#c8922f" stroke-width="2"/>' % (x, y)) if dham else ("#d9381e", "")
        pins.append(f'<a href="#{id_}">{ring}<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{fill}" stroke="#fff" stroke-width="2.5"/>'
                    f'<text x="{x:.1f}" y="{y+4.5:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#fff" font-family="Baloo 2, sans-serif">{i}</text>'
                    f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" font-size="14" font-weight="800" fill="#55121c" font-family="Baloo 2, sans-serif" paint-order="stroke" stroke="#fff8ec" stroke-width="4">{esc(short)}</text></a>')
    lx, ly = project(7.7, 80.85)
    dx_, dy_ = project(28.61, 77.21)
    ref = f'<circle cx="{dx_:.1f}" cy="{dy_:.1f}" r="4.5" fill="#5b4535"/><text x="{dx_-38:.1f}" y="{dy_-6:.1f}" font-size="12" fill="#5b4535" font-family="Nunito, sans-serif" font-weight="700">Delhi</text>'
    gx, gy = project(25.85, 85.6); yx, yy = project(28.3, 77.9); hx, hy = project(33.2, 79.6)
    legend = (f'<g transform="translate({W-182} {H-150})" font-family="Nunito, sans-serif" font-size="12.5" font-weight="700" fill="#55121c">'
              '<rect x="-10" y="-18" width="172" height="86" rx="10" fill="#fff8ec" stroke="#e3c48e"/>'
              '<circle cx="4" cy="0" r="8" fill="#d9381e" stroke="#fff" stroke-width="2"/><text x="18" y="4">Holy place</text>'
              '<circle cx="4" cy="24" r="8" fill="#c8922f" stroke="#fff" stroke-width="2"/><circle cx="4" cy="24" r="11.5" fill="none" stroke="#c8922f" stroke-width="1.6"/><text x="18" y="28">Char Dham</text>'
              '<path d="M4 41 L9 48 L4 55 L-1 48Z" fill="#2f6db0" stroke="#fff" stroke-width="1.4"/><text x="18" y="52">Jyotirlinga of Shiva</text></g>')
    return f'''<svg viewBox="0 0 {W} {H}" role="group" aria-label="Picture map of India showing twelve holy places, the four Char Dham and Shiva's twelve jyotirlingas">
<rect width="{W}" height="{H}" rx="20" fill="#fbecd0"/>
<path d="{sea}" fill="#cfe6f2"/>
<path d="{_path(LANKA, True)}" fill="#fbecd0" stroke="#a9cde0" stroke-width="1.5"/>
<path d="{_path(COAST)}" fill="none" stroke="#a9cde0" stroke-width="2"/>
<text x="{lx:.0f}" y="{ly:.0f}" font-size="11" font-weight="700" fill="#8a7a62" font-family="Nunito, sans-serif" text-anchor="middle">Sri Lanka</text>
<text x="{project(15.2, 69.6)[0]:.0f}" y="{project(15.2, 69.6)[1]:.0f}" font-size="15" font-style="italic" font-weight="700" fill="#4a86a8" font-family="Nunito, sans-serif" text-anchor="middle">Arabian Sea</text>
<text x="{project(15.6, 86.6)[0]:.0f}" y="{project(15.6, 86.6)[1]:.0f}" font-size="15" font-style="italic" font-weight="700" fill="#4a86a8" font-family="Nunito, sans-serif" text-anchor="middle">Bay of Bengal</text>
<text x="{project(6.6, 73.2)[0]:.0f}" y="{project(6.6, 73.2)[1]:.0f}" font-size="15" font-style="italic" font-weight="700" fill="#4a86a8" font-family="Nunito, sans-serif" text-anchor="middle">Indian Ocean</text>
{"".join(peaks)}
<text x="{hx:.0f}" y="{hy:.0f}" font-size="17" font-weight="800" fill="#8a7a62" font-family="Baloo 2, sans-serif" letter-spacing="5">HIMALAYAS</text>
{_line(GANGA, "#4aa3d8", 4)}{_line(YAMUNA, "#4aa3d8", 3)}{_line(GODAVARI, "#8fc6e6", 2.5)}{_line(NARMADA, "#8fc6e6", 2.5)}
<text x="{gx:.0f}" y="{gy:.0f}" font-size="13" font-style="italic" font-weight="700" fill="#1f6f9f" font-family="Nunito, sans-serif">Ganga</text>
<text x="{yx:.0f}" y="{yy:.0f}" font-size="12" font-style="italic" font-weight="700" fill="#1f6f9f" font-family="Nunito, sans-serif">Yamuna</text>
{ref}{"".join(jl)}{"".join(pins)}{legend}
<g transform="translate(50 {H-50})"><circle r="22" fill="#fff8ec" stroke="#c8922f" stroke-width="2"/><path d="M0 -16 L6 4 L0 0 L-6 4Z" fill="#7a1f2b"/><text y="16" text-anchor="middle" font-size="12" font-weight="800" fill="#7a1f2b" font-family="Baloo 2, sans-serif">N</text></g>
</svg>'''


def jyotirlingas_html(P, deeper):
    rows = "".join(f'<li><b>{n}</b> <span class="muted">· {p}, {s}</span></li>' for n, p, s, *_ in JYOTIRLINGAS)
    story = P("<b>Jyotirlinga</b> means “lingam of light”. The Shiva Purana tells how Brahma and Vishnu once argued about which of them was greater. "
              "Suddenly a gigantic pillar of fire and light appeared between them, so tall and so deep that no one could see where it began or ended. "
              "Vishnu became a boar and dug down to find its bottom; Brahma became a swan and flew up to find its top. Neither could find an end. "
              "Vishnu honestly admitted it, but Brahma pretended he had reached the top. Then <a href=\"{root}gods/#shiva\">Shiva</a> appeared from the pillar: it was his endless light. "
              "He praised Vishnu for his honesty, and that is one story of why Brahma has so few temples.",
              "Shiva is worshipped as this light at twelve special places across India, from the Himalayas to the southern sea: the twelve <b>jyotirlingas</b>. "
              "They are blue diamonds on the map above. Many devotees hope to visit all twelve in their lifetime.")
    return (story + f'<ol class="jl-list">{rows}</ol>'
            + deeper("<p>A Sanskrit prayer, the <i>Dvadasha Jyotirlinga Stotram</i>, names all twelve in two short verses, beginning <i>Saurashtre Somanatham cha, Shrishaile Mallikarjunam</i>: “Somnath in Saurashtra, Mallikarjuna at Srishailam…”. "
                     "Devotees recite it to receive the blessing of all twelve at once. Some places have local traditions of their own: for example, temples at Parli in Maharashtra and at Jageshwar in Uttarakhand are also honoured as jyotirlingas by many people.</p>"
                     "<p>Just as the Goddess has her <a href=\"{root}stories/sati-shakti-peethas/\">Shakti Peethas</a>, Shiva has his jyotirlingas. At some places, such as Kashi and Ujjain, a Shakti Peetha of the Goddess stands close to Shiva's jyotirlinga.</p>"))
