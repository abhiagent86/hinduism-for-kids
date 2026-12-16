"""Sacred Sites: Inside a Mandir, Holy Places (with a picture map)."""
from lib import page, fig, deeper, tryit, families, safety, section, esc
import art

M = "Sacred Sites"
root = "{root}"

def P(*paras):
    return "".join(f"<p>{x}</p>" for x in paras)

def temple_diagram():
    # Elevation of a North Indian (Nagara) temple with labelled parts.
    ribs = "".join(f'<path d="M{330+i*2.2:.1f} {380-i*22} Q420 {372-i*22} {510-i*2.2:.1f} {380-i*22}" stroke="#b97a35" stroke-width="2" fill="none"/>' for i in range(1, 11))
    mini = "".join(f'<path d="M{x} 380 L{x} 330 Q{x+20} 300 {x+40} 330 L{x+40} 380Z" fill="#e7b36a" stroke="#b97a35" stroke-width="1.5"/>' for x in (300, 500))
    labels = [
        (420, 34, 560, 40, "1", "Dhwaja", "flag"),
        (420, 74, 560, 82, "2", "Kalash", "golden pot on top"),
        (420, 96, 560, 124, "3", "Amalaka", "ribbed stone disc"),
        (470, 220, 560, 200, "4", "Shikhara", "tower, like a mountain peak"),
        (420, 410, 560, 300, "5", "Garbhagriha", "inner shrine with the murti"),
        (220, 360, 40, 250, "6", "Mandapa", "hall for prayer and singing"),
        (110, 412, 40, 330, "7", "Entrance porch", "with the bell"),
        (300, 486, 40, 410, "8", "Jagati", "raised platform and steps"),
    ]
    lab = []
    for x1, y1, x2, y2, n, name, d in labels:
        anchor = "start" if x2 > x1 else "start"
        lab.append(f'<path d="M{x1} {y1} L{x2-6 if x2 > x1 else x2+150} {y2}" stroke="#7a1f2b" stroke-width="1.4" stroke-dasharray="4 3"/>'
                   f'<circle cx="{x1}" cy="{y1}" r="4" fill="#7a1f2b"/>'
                   f'<g transform="translate({x2} {y2})"><circle cx="10" cy="-5" r="11" fill="#7a1f2b"/><text x="10" y="0" text-anchor="middle" font-size="13" font-weight="800" fill="#fff" font-family="Baloo 2, sans-serif">{n}</text>'
                   f'<text x="26" y="0" font-size="16" font-weight="800" fill="#7a1f2b" font-family="Baloo 2, sans-serif">{name}</text><text x="26" y="17" font-size="12.5" fill="#5b4535" font-family="Nunito, sans-serif">{d}</text></g>')
    return f'''<svg viewBox="0 0 760 520" role="img" aria-label="Labelled drawing of a North Indian temple: flag, kalash, amalaka, tower, inner shrine, hall, porch and platform">
<rect x="0" y="0" width="760" height="520" rx="18" fill="#fff8ec"/>
<path d="M420 30 V70" stroke="#5b3a1c" stroke-width="2.5"/><path d="M420 30 L458 40 L420 50Z" fill="#f28c28"/>
<path d="M420 62 c-6 0 -9 8 -4 12 h8 c5 -4 2 -12 -4 -12Z" fill="#ffb627"/>
<ellipse cx="420" cy="92" rx="26" ry="8" fill="#c98e45"/><ellipse cx="420" cy="88" rx="22" ry="5" fill="#e7b36a"/>
<path d="M330 380 L330 250 C330 180 370 120 420 96 C470 120 510 180 510 250 L510 380Z" fill="#f2c27f" stroke="#b97a35" stroke-width="2"/>
{ribs}{mini}
<rect x="380" y="300" width="80" height="80" rx="40" fill="#55121c"/>
<path d="M420 318 c-10 0 -14 12 -10 20 c-10 4 -12 18 -6 26 h32 c6 -8 4 -22 -6 -26 c4 -8 0 -20 -10 -20Z" fill="#ffb627"/>
<path d="M150 380 L150 320 Q215 270 290 320 L290 380Z" fill="#ebb877" stroke="#b97a35" stroke-width="2"/>
<path d="M190 300 Q220 250 250 300" fill="#e7b36a" stroke="#b97a35" stroke-width="1.5"/>
<ellipse cx="220" cy="262" rx="10" ry="4" fill="#c98e45"/>
<rect x="190" y="335" width="60" height="45" rx="22" fill="#7a2c0c"/>
<path d="M80 380 L80 350 L140 350 L140 380Z" fill="#e9b46c" stroke="#b97a35" stroke-width="2"/>
<path d="M70 350 L150 350 L110 330Z" fill="#d89a4f"/>
<path d="M110 352 V362" stroke="#5b3a1c" stroke-width="1.5"/><path d="M104 372 Q110 360 116 372Z" fill="#d4a23a"/>
<rect x="60" y="380" width="480" height="22" fill="#d89a4f"/><rect x="40" y="402" width="520" height="20" fill="#b97a35"/>
<path d="M60 422 h40 v-8 h-40Z M20 442 L60 422 H100 L80 442Z" fill="#c98e45"/>
<rect x="20" y="442" width="560" height="14" rx="4" fill="#94602a"/>
<path d="M340 470 C300 470 260 466 250 456" stroke="#0f6e7a" stroke-width="3" fill="none" stroke-dasharray="7 6" marker-end="url(#arr)"/>
<path d="M520 456 C510 468 470 474 420 474" stroke="#0f6e7a" stroke-width="3" fill="none" stroke-dasharray="7 6"/>
<defs><marker id="arr" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#0f6e7a"/></marker></defs>
<text x="390" y="500" text-anchor="middle" font-size="13" fill="#0b4f5c" font-family="Nunito, sans-serif" font-weight="700">Pradakshina: walk around the shrine clockwise</text>
{"".join(lab)}
</svg>'''

def mandir():
    visit = [
        ("Shoes off", "Leave your shoes outside. If there's a tap, wash your hands and feet."),
        ("Ring the bell", "Ring the bell as you enter, to wake up your mind and say “I'm here”."),
        ("Darshan", "Stand before the murti, fold your hands and look. <i>Darshan</i> means “seeing”, and being seen by God. Say a quiet prayer."),
        ("Offer something", "Give flowers, fruit or sweets to the pujari, who offers them to God for you."),
        ("Walk around", "Walk clockwise around the shrine (<i>parikrama</i>), keeping God on your right."),
        ("Receive blessings", "Hold your hands over the aarti flame, then touch your eyes. Take tilak, and accept prasad and holy water (<i>charanamrit</i>) with your right hand."),
        ("Sit quietly", "Sit for a minute or two before you leave. Many people take a few steps backwards before turning around, so as not to turn their back on God."),
    ]
    visit_html = "".join(f'<li><div class="n">{i}</div><div><h4>{t}</h4><p>{d}</p></div></li>' for i, (t, d) in enumerate(visit, 1))
    manners = ["Dress modestly, covering shoulders and knees.", "Speak softly and keep phones silent.", "Don't point your feet towards the murti or step over people sitting on the floor.", "Ask before taking photos; many temples don't allow them inside.", "Eat prasad respectfully and don't throw it away.", "Some temples have their own rules, such as covering your head. Follow what others do."]
    day = [("Dawn", "Mangala aarti: the deity is woken with music and a lamp."), ("Morning", "Abhishek and shringar: the murti is bathed, dressed and decorated."), ("Midday", "Bhog: food is offered, then shared with visitors as prasad."), ("Evening", "Sandhya aarti: the busiest aarti, with bells, conches and singing."), ("Night", "Shayan aarti: the deity is “put to rest” and the doors close.")]
    body = f'''<style>
.steps{{list-style:none;margin:0;padding:0;display:grid;gap:10px}}
.steps li{{display:grid;grid-template-columns:48px 1fr;gap:12px;background:#fff;border:2px solid var(--sand);border-radius:16px;padding:12px 14px}}
.steps .n{{width:42px;height:42px;border-radius:50%;background:var(--marigold);color:var(--maroon-deep);display:grid;place-items:center;font:800 1.2rem var(--font-display)}}
.steps h4{{margin:4px 0 2px;color:var(--maroon)}}.steps p{{margin:0}}
.timeline{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:10px}}
@media (max-width:760px){{.timeline{{grid-template-columns:1fr}}}}
.timeline li{{background:var(--maroon);color:#fff3d6;border-radius:14px;padding:12px}}.timeline b{{display:block;color:var(--marigold);font-family:var(--font-display)}}
</style>
<p class="intro">A <b>mandir</b> <span class="dev">(मंदिर)</span> is a Hindu temple: a home for God on Earth. Inside, God is present in a sacred image called a <b>murti</b>, which is cared for every day by a priest, the <b>pujari</b>. People come to pray, to sing, to celebrate festivals and to feel peaceful.</p>
{section("parts", "The parts of a North Indian temple", '<div class="card">' + temple_diagram() + '</div>' + P("The tall tower, the <b>shikhara</b>, is shaped like a mountain peak, because mountains such as Kailash are where the gods live. It rises directly above the <b>garbhagriha</b>, the “womb house”, a small, dark, quiet room where the main murti sits. Moving from the bright entrance to the dark shrine is like a journey inward, from the busy world to the stillness of God.") + '<div class="grid two">' + fig("kandariya", "The Kandariya Mahadeva temple at Khajuraho, about 1,000 years old. Its towers rise like a mountain range.", "", 640) + '</div>')}
{section("visit", "Visiting a mandir, step by step", f'<ol class="steps">{visit_html}</ol>')}
{section("manners", "Good temple manners", '<ul class="ticks">' + "".join(f"<li>{m}</li>" for m in manners) + '</ul>')}
{section("day", "A day in the life of a temple", '<ul class="timeline">' + "".join(f'<li><b>{t}</b>{d}</li>' for t, d in day) + '</ul>' + P("Temples care for the murti like a much-loved guest: waking, bathing, dressing, feeding and resting, every single day."))}
{deeper('<p>Indian temples are built in two main styles. The North Indian <b>Nagara</b> style has a curved, beehive-like <i>shikhara</i>, like the Kandariya Mahadeva temple. The South Indian <b>Dravida</b> style has a pyramid-shaped tower called a <i>vimana</i> and, in later temples, enormous carved gateway towers called <i>gopurams</i>, like the Meenakshi temple in Madurai. A third style, <b>Vesara</b>, mixes the two.</p><p>Temple builders followed old texts on architecture called the <b>Shilpa Shastras</b> and <b>Vastu Shastra</b>. The ground plan is often a square grid, a <i>mandala</i>, imagined as a map of the universe with God at the centre.</p>', "Two great temple styles")}
{tryit(f'<p>On your next temple visit, find all eight parts from the drawing, and walk the parikrama. Then visit the <a href="{root}holy-places/">Holy Places</a> page to see some of India\'s most famous temples.</p>')}'''
    return page("mandir/", "Inside a Mandir", M, body,
                lede="The parts of a temple, what to do when you visit, and how a temple cares for God through the day.",
                desc="What is inside a Hindu temple and how to visit one: a guide for children.")

# lat, lon for the picture map
PLACES = [
 ("varanasi", "Varanasi (Kashi)", "वाराणसी", "Uttar Pradesh", 25.32, 83.01, "varanasi", "Morning aarti on the ghats of Varanasi.",
  "One of the oldest living cities on Earth and the city of <a href=\"{root}gods/#shiva\">Shiva</a>. The Kashi Vishwanath temple is one of the twelve jyotirlingas.",
  "Pilgrims bathe in the Ganga at sunrise from the city's more than 80 <b>ghats</b> (stone steps), and every evening crowds gather for the spectacular Ganga Aarti at Dashashwamedh Ghat.",
  "Many Hindus hope to visit Kashi at least once in their life.", [("How Ganga came to Earth", "{root}stories/ganga-to-earth/")], (14, -14)),
 ("ayodhya", "Ayodhya", "अयोध्या", "Uttar Pradesh", 26.80, 82.20, "ayodhya", "The Ram Mandir in Ayodhya.",
  "The birthplace of <a href=\"{root}gods/#rama\">Rama</a>, on the banks of the river Sarayu. A grand new temple to Rama opened here in 2024.",
  "Pilgrims visit Rama's temple and the river, especially on Rama Navami. At Diwali the riverbanks glow with millions of diyas.",
  "Ayodhya is where the people lit lamps to welcome Rama home, the story behind Diwali.", [("The Ramayana", "{root}stories/ramayana/")], (10, -10)),
 ("vrindavan", "Mathura and Vrindavan", "मथुरा · वृन्दावन", "Uttar Pradesh", 27.58, 77.70, "vrindavan", "Prem Mandir in Vrindavan, lit up at night.",
  "Mathura is where <a href=\"{root}gods/#krishna\">Krishna</a> was born; Vrindavan is where he grew up. Nearby are Govardhan hill and Barsana, Radha's village. Together the area is called <b>Braj</b>.",
  "There are thousands of temples, including Banke Bihari and the marble Prem Mandir. Pilgrims walk around Govardhan hill, and Holi here lasts for days.",
  "People in Vrindavan greet each other with “Radhe Radhe!”", [("Krishna in Vrindavan", "{root}stories/krishna-vrindavan/")], (12, 18)),
 ("haridwar", "Haridwar and Rishikesh", "हरिद्वार · ऋषिकेश", "Uttarakhand", 29.95, 78.16, "haridwar", "Evening Ganga Aarti at Har Ki Pauri, Haridwar.",
  "Here the Ganga leaves the Himalayas and flows onto the plains. Haridwar means “gateway to God”. Rishikesh, just upstream, is a town of ashrams and temples by the river.",
  "At sunset at <b>Har Ki Pauri</b>, priests wave huge flaming lamps over the river, and pilgrims float little leaf-boats of flowers and diyas on the water. Haridwar is also one of the four homes of the Kumbh Mela.",
  "Many families bring children here for their mundan, their first haircut.", [("Mundan", "{root}samskaras/#chudakarana")], (-150, -10)),
 ("prayagraj", "Prayagraj", "प्रयागराज", "Uttar Pradesh", 25.43, 81.85, "prayagraj", "Pilgrims at the Triveni Sangam.",
  "The <b>Triveni Sangam</b>, where the Ganga and the Yamuna meet, together with the hidden river Saraswati, which tradition says flows unseen beneath them.",
  "Bathing at the Sangam is especially holy. Every twelve years the city hosts the <b>Kumbh Mela</b>, one of the biggest gatherings of people anywhere in the world, honoured by UNESCO as world heritage.",
  "The Kumbh Mela remembers the drops of nectar that fell from the pot of amrit.", [("The churning of the ocean", "{root}stories/churning-ocean/")], (-118, 22)),
 ("kurukshetra", "Kurukshetra", "कुरुक्षेत्र", "Haryana", 29.97, 76.88, "chariot", "Krishna and Arjuna on the chariot.",
  "The battlefield of the Mahabharata, where Krishna spoke the <a href=\"{root}gita/\">Bhagavad Gita</a> to Arjuna.",
  "At <b>Jyotisar</b>, pilgrims visit a banyan tree said to grow where the Gita was spoken. The huge Brahma Sarovar tank is busy during solar eclipses and on Gita Jayanti.",
  "Kurukshetra is sometimes called <i>Dharmakshetra</i>, “the field of dharma”, the very first words of the Gita.", [("The Mahabharata", "{root}stories/mahabharata/")], (-120, -8)),
 ("kedarnath", "Kedarnath", "केदारनाथ", "Uttarakhand", 30.73, 79.07, "kedarnath", "Kedarnath temple below the snowy peaks.",
  "A stone temple to <a href=\"{root}gods/#shiva\">Shiva</a>, high in the Himalayas at about 3,580 metres. It is one of the twelve jyotirlingas and one of the four Char Dham shrines of Uttarakhand.",
  "Pilgrims trek about 16 kilometres up the mountain. Snow closes the temple in winter, and it reopens in spring.",
  "Tradition says the Pandavas came here to seek Shiva's blessing after the Mahabharata war.", [("Meet Shiva", "{root}gods/#shiva")], (-108, -12)),
 ("badrinath", "Badrinath", "बद्रीनाथ", "Uttarakhand", 30.74, 79.49, "badrinath", "Badrinath temple in the early morning.",
  "A brightly painted temple to <a href=\"{root}gods/#vishnu\">Vishnu</a> as Badrinarayan, beside the Alaknanda river, one of the sources of the Ganga.",
  "Pilgrims bathe in a natural hot spring, Tapt Kund, before darshan. Like Kedarnath, it closes for the winter snow.",
  "Badrinath belongs to two famous circuits: the Char Dham of all India and the Char Dham of Uttarakhand.", [("Meet Vishnu", "{root}gods/#vishnu")], (12, -14)),
 ("vaishno", "Vaishno Devi", "वैष्णो देवी", "Jammu and Kashmir", 33.03, 74.95, "vaishno", "The shrine of Mata Vaishno Devi.",
  "A cave shrine of the Goddess in the Trikuta mountains. Inside, she is worshipped as three natural rock forms, for Mahakali, Mahalakshmi and Mahasaraswati.",
  "Millions of pilgrims walk the mountain path of about 12 kilometres from the town of Katra, calling out “Jai Mata Di!”",
  "It is one of the most visited pilgrimage sites in India.", [("Meet Durga", "{root}gods/#durga")], (12, 4)),
 ("amarnath", "Amarnath", "अमरनाथ", "Jammu and Kashmir", 34.22, 75.50, "amarnath", "The cave of Amarnath.",
  "A cave high in the Himalayas, at almost 3,900 metres, where a natural pillar of ice forms each year. Devotees honour it as a lingam of <a href=\"{root}gods/#shiva\">Shiva</a>.",
  "The pilgrimage happens only in summer, during the month of Shravan, and takes several days on foot or by pony.",
  "A story says Shiva told Parvati the secret of immortality in this cave.", [("Meet Shiva", "{root}gods/#shiva")], (12, 4)),
 ("ujjain", "Ujjain", "उज्जैन", "Madhya Pradesh", 23.18, 75.78, "ujjain", "Mahakaleshwar temple, Ujjain.",
  "An ancient city on the river Shipra and home of the Mahakaleshwar temple, one of the twelve jyotirlingas of <a href=\"{root}gods/#shiva\">Shiva</a>.",
  "The temple is famous for its <b>Bhasma Aarti</b> before dawn. Ujjain is also one of the four homes of the Kumbh Mela.",
  "Ujjain was once a great centre of astronomy, and Indian astronomers used it as their starting line for measuring longitude.", [("Meet Shiva", "{root}gods/#shiva")], (12, 4)),
 ("pushkar", "Pushkar", "पुष्कर", "Rajasthan", 26.49, 74.55, "pushkar", "Pushkar lake and its ghats at twilight.",
  "A holy lake in the desert with one of the very few temples to <a href=\"{root}gods/#brahma\">Brahma</a>, the creator.",
  "Pilgrims bathe in the lake from its 52 ghats. At the full moon of Kartik, a famous fair fills the desert with camels, music and pilgrims.",
  "A story says the lake formed where a lotus fell from Brahma's hand.", [("Meet Brahma", "{root}gods/#brahma")], (12, 4)),
]

WORLD = [
 ("angkor", "Angkor Wat", "Cambodia", "Built in the 1100s as a temple to Vishnu, it is the largest religious monument in the world. Its carvings show the churning of the ocean and scenes from the Ramayana and Mahabharata."),
 ("besakih", "Pura Besakih", "Bali, Indonesia", "The “Mother Temple” of Bali, on the slopes of the volcano Mount Agung. Most people in Bali are Hindu, with their own beautiful traditions."),
 ("neasden", "BAPS Shri Swaminarayan Mandir", "London, UK", "Opened in 1995 and built of hand-carved Bulgarian limestone and Italian marble, shipped from India in thousands of pieces."),
 ("abudhabi", "BAPS Hindu Mandir", "Abu Dhabi, UAE", "A hand-carved stone mandir that opened in 2024, with stories from the Ramayana, Mahabharata and other cultures carved on its walls. Dubai also has a Hindu temple in Jebel Ali, opened in 2022."),
]

def project(lat, lon):
    x = 20 + (lon - 72.5) / 16.5 * 620
    y = 16 + (35.5 - lat) / 14.0 * 540
    return x, y

def pmap():
    def line(pts, col, w):
        d = "M" + " L".join(f"{project(a, b)[0]:.1f} {project(a, b)[1]:.1f}" for a, b in pts)
        return f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    ganga = [(30.99,78.94),(30.73,78.44),(30.15,78.60),(30.09,78.27),(29.95,78.16),(29.37,78.13),(28.2,78.38),(27.39,79.58),(26.45,80.33),(25.43,81.85),(25.15,82.57),(25.32,83.01),(25.58,83.58),(25.57,83.98),(25.6,85.14),(25.25,87.0),(24.81,87.92),(23.6,88.3),(22.6,88.4),(21.8,88.1)]
    yamuna = [(31.01,78.46),(30.5,77.8),(30.44,77.62),(30.1,77.3),(29.39,77.0),(28.61,77.25),(27.49,77.67),(27.18,78.01),(26.78,79.02),(25.95,80.15),(25.43,81.85)]
    alak = [(30.74,79.49),(30.56,79.56),(30.28,78.98),(30.15,78.60)]
    sarayu = [(28.7,80.9),(27.6,81.6),(26.8,82.2),(26.2,83.6),(25.7,84.7)]
    ridge = [(35.3,73.6),(34.4,75.6),(33.4,76.6),(32.4,77.8),(31.3,78.9),(30.6,80.2),(29.6,81.6),(28.9,83.3),(28.2,85.0),(27.9,86.9),(27.7,88.6)]
    peaks = []
    for i in range(len(ridge) - 1):
        for t in (0.0, 0.5):
            la = ridge[i][0] + (ridge[i+1][0] - ridge[i][0]) * t
            lo = ridge[i][1] + (ridge[i+1][1] - ridge[i][1]) * t
            x, y = project(la, lo)
            h = 34 if (i + int(t*2)) % 2 == 0 else 26
            peaks.append(f'<path d="M{x-24:.0f} {y+10:.0f} L{x:.0f} {y-h:.0f} L{x+24:.0f} {y+10:.0f}Z" fill="#c9b8a0"/><path d="M{x-8:.0f} {y-h+12:.0f} L{x:.0f} {y-h:.0f} L{x+8:.0f} {y-h+12:.0f}Z" fill="#fff"/>')
    pins = []
    for i, (id_, name, dev, state, lat, lon, *_rest, (dx, dy)) in enumerate(PLACES, 1):
        x, y = project(lat, lon)
        short = name.split(" (")[0].replace("Mathura and Vrindavan", "Mathura · Vrindavan").replace("Haridwar and Rishikesh", "Haridwar · Rishikesh")
        pins.append(f'<a href="#{id_}" aria-label="{esc(name)}"><circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#d9381e" stroke="#fff" stroke-width="2.5"/>'
                    f'<text x="{x:.1f}" y="{y+4.5:.1f}" text-anchor="middle" font-size="12" font-weight="800" fill="#fff" font-family="Baloo 2, sans-serif">{i}</text>'
                    f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" font-size="14" font-weight="800" fill="#55121c" font-family="Baloo 2, sans-serif" paint-order="stroke" stroke="#fff8ec" stroke-width="4">{esc(short)}</text></a>')
    dx, dy = project(28.61, 77.21)
    ref = f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="5" fill="#5b4535"/><text x="{dx-48:.1f}" y="{dy+4:.1f}" font-size="13" fill="#5b4535" font-family="Nunito, sans-serif" font-weight="700">Delhi</text>'
    gx, gy = project(25.9, 86.2); yx, yy = project(27.0, 78.9); hx, hy = project(33.9, 80.2)
    return f'''<svg viewBox="0 0 660 580" role="img" aria-label="Picture map of North India showing the twelve holy places, the Himalayas, the Ganga and the Yamuna">
<rect width="660" height="580" rx="20" fill="#fbecd0"/>
<rect x="8" y="8" width="644" height="564" rx="16" fill="none" stroke="#e3c48e" stroke-width="2" stroke-dasharray="6 6"/>
{"".join(peaks)}
<text x="{hx:.0f}" y="{hy:.0f}" font-size="22" font-weight="800" fill="#8a7a62" font-family="Baloo 2, sans-serif" letter-spacing="6">HIMALAYAS</text>
{line(ganga, "#4aa3d8", 5)}{line(yamuna, "#4aa3d8", 4)}{line(alak, "#4aa3d8", 3)}{line(sarayu, "#8fc6e6", 3)}
<text x="{gx:.0f}" y="{gy:.0f}" font-size="15" font-style="italic" font-weight="700" fill="#1f6f9f" font-family="Nunito, sans-serif">Ganga</text>
<text x="{yx:.0f}" y="{yy:.0f}" font-size="14" font-style="italic" font-weight="700" fill="#1f6f9f" font-family="Nunito, sans-serif">Yamuna</text>
{ref}{"".join(pins)}
<g transform="translate(560 520)"><circle r="22" fill="#fff8ec" stroke="#c8922f" stroke-width="2"/><path d="M0 -16 L6 4 L0 0 L-6 4Z" fill="#7a1f2b"/><text y="16" text-anchor="middle" font-size="12" font-weight="800" fill="#7a1f2b" font-family="Baloo 2, sans-serif">N</text></g>
</svg>'''

def holy_places():
    cards = []
    for i, (id_, name, dev, state, lat, lon, img, cap, why, what, fact, links, _off) in enumerate(PLACES, 1):
        l = " · ".join(f'<a href="{h}">{t}</a>' for t, h in links)
        cards.append(f'''<article class="card place" id="{id_}"><div class="place-top">{fig(img, cap, "", 560)}<div>
<span class="tag">{i} · {state}</span><h3>{name} <span class="dev">{dev}</span></h3><p><b>Why it's holy:</b> {why}</p></div></div>
<p><b>What pilgrims do:</b> {what}</p><p class="small"><b>Did you know?</b> {fact}</p><p class="small"><b>Read:</b> {l}</p></article>''')
    world = "".join(f'<div class="card">{fig(k, n + ", " + w + ".", "", 480)}<h3>{n}</h3><p class="small muted">{w}</p><p>{d}</p></div>' for k, n, w, d in WORLD)
    body = f'''<style>
.place{{margin-bottom:16px;scroll-margin-top:80px}}
.place-top{{display:grid;grid-template-columns:minmax(0,300px) 1fr;gap:18px;align-items:start}}
@media (max-width:680px){{.place-top{{grid-template-columns:1fr}}}}
.place figure.real img{{max-height:230px}}
.mapwrap{{max-width:700px;margin:0 auto}}
.mapwrap a:hover circle{{fill:#7a1f2b}}
</style>
<p class="intro">A journey to a holy place is called a <b>tirtha yatra</b>. <i>Tirtha</i> means a “crossing place”, like a ford in a river, where heaven and Earth feel close. Here are twelve of the most important pilgrimage places in North India. Tap a number on the map to jump to it.</p>
{section("map", "Pilgrimage map of North India", '<div class="card mapwrap">' + pmap() + '<p class="note">A simple picture map: the places are in their real positions, but the mountains and rivers are drawn simply and no borders are shown.</p></div>')}
{section("chardham", "The Char Dham", P("<b>Char Dham</b> means “four homes” of God. There are two famous sets. The all-India Char Dham marks the four corners of the country: <b>Badrinath</b> in the north, <b>Dwarka</b> in the west, <b>Puri</b> in the east and <b>Rameswaram</b> in the south. The <b>Chota Char Dham</b>, “little four homes”, is in the Himalayas of Uttarakhand: <b>Yamunotri</b> and <b>Gangotri</b>, where the Yamuna and Ganga begin, then <a href=\"#kedarnath\">Kedarnath</a> and <a href=\"#badrinath\">Badrinath</a>.") + deeper("<p>The all-India Char Dham is linked to the great teacher <b>Adi Shankaracharya</b>, who is said to have set up important monasteries (<i>mathas</i>) at the four corners of India. Shiva's twelve <b>jyotirlingas</b> are spread across the whole country, from Kedarnath in the Himalayas to Rameswaram near the southern tip.</p>"))}
{section("places", "Twelve holy places", "".join(cards))}
{section("world", "Hindu temples around the world", '<p>Hindus live all over the world, and so do their temples. Here are four famous ones.</p><div class="grid two">' + world + '</div>')}
{tryit("<p>Ask your family which holy places they have visited, and mark them on the map with your finger. Which one would you most like to visit, and why?</p>")}'''
    return page("holy-places/", "Holy Places", M, body,
                lede="A picture map of twelve pilgrimage places in North India, from Varanasi to Vaishno Devi, and famous temples around the world.",
                desc="Twelve Hindu holy places in North India for children, with a picture map: Varanasi, Ayodhya, Vrindavan, Haridwar, Prayagraj, Kedarnath and more.")

def build():
    return [mandir(), holy_places()]
