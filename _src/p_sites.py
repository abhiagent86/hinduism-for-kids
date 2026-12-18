"""Sacred Sites: Inside a Mandir, Holy Places (with a picture map)."""
from traditions import srcline, CHARDHAM_SRC, JYOTIR_SRC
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
    # Each label: the leader's points (first = the part it names), then where the label sits.
    # Right-hand labels: a horizontal line out of the drawing, one short bend into the label.
    # Left-hand labels: a straight vertical line down from under the label to the part.
    labels = [
        ([(436, 40), (530, 40), (555, 30)], 560, 35, "1", "Dhwaja", "flag"),
        ([(425, 68), (530, 68), (555, 74)], 560, 79, "2", "Kalash", "golden pot on top"),
        ([(446, 92), (530, 92), (555, 118)], 560, 123, "3", "Amalaka", "ribbed stone disc"),
        ([(482, 220), (555, 220)], 560, 225, "4", "Shikhara", "tower, like a mountain peak"),
        ([(440, 306), (530, 306), (555, 330)], 560, 335, "5", "Garbhagriha", "inner shrine with the murti"),
        ([(520, 412), (555, 412)], 560, 417, "8", "Jagati", "raised platform and steps"),
        ([(268, 338), (268, 204)], 120, 180, "6", "Mandapa", "hall for prayer and singing"),
        ([(110, 336), (110, 274)], 24, 250, "7", "Entrance porch", "with the bell"),
    ]
    lab = []
    for pts, x2, y2, n, name, d in labels:
        dpath = "M" + " L".join(f"{x} {y}" for x, y in pts)
        tx, ty = pts[0]
        lab.append(f'<path d="{dpath}" fill="none" stroke="#7a1f2b" stroke-width="1.5" stroke-dasharray="4 3" stroke-linejoin="round"/>'
                   f'<circle cx="{tx}" cy="{ty}" r="4.5" fill="#7a1f2b" stroke="#fff8ec" stroke-width="1.5"/>'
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
<defs><marker id="parr" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" refX="7" refY="7" orient="auto"><path d="M1 1.5 L13 7 L1 12.5Z" fill="#0f6e7a"/></marker></defs>
<path d="M532.8 480.8 A120 14 0 0 1 307.2 480.8" stroke="#0f6e7a" stroke-width="2.6" fill="none" stroke-dasharray="7 5" stroke-linecap="round" marker-end="url(#parr)"/>
<path d="M307.2 471.2 A120 14 0 0 1 532.8 471.2" stroke="#0f6e7a" stroke-width="2.6" fill="none" stroke-dasharray="7 5" stroke-linecap="round" marker-end="url(#parr)" opacity=".55"/>
<text x="420" y="510" text-anchor="middle" font-size="13" fill="#0b4f5c" font-family="Nunito, sans-serif" font-weight="700">Pradakshina: walk around the shrine clockwise</text>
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
{section("parts", "The parts of a North Indian temple", '<div class="card">' + temple_diagram() + '</div>' + P("The tall tower, the <b>shikhara</b>, is shaped like a mountain peak, because mountains such as Kailash are where the gods live. It rises directly above the <b>garbhagriha</b>, the “womb house”, a small, dark, quiet room where the main murti sits. Moving from the bright entrance to the dark shrine is like a journey inward, from the busy world to the stillness of God.") + '<div class="grid two">' + fig("somnath", "The Somnath temple in Gujarat, the first of Shiva's twelve jyotirlingas. Its tall shikhara, topped by a kalash and a saffron flag, rises above the inner shrine.", "", 640) + '</div>')}
{section("visit", "Visiting a mandir, step by step", f'<ol class="steps">{visit_html}</ol>')}
{section("manners", "Good temple manners", '<ul class="ticks">' + "".join(f"<li>{m}</li>" for m in manners) + '</ul>')}
{section("day", "A day in the life of a temple", '<ul class="timeline">' + "".join(f'<li><b>{t}</b>{d}</li>' for t, d in day) + '</ul>' + P("Temples care for the murti like a much-loved guest: waking, bathing, dressing, feeding and resting, every single day."))}
{deeper('<p>Indian temples are built in two main styles. The North Indian <b>Nagara</b> style has a curved, beehive-like <i>shikhara</i>, like the Kandariya Mahadeva temple. The South Indian <b>Dravida</b> style has a pyramid-shaped tower called a <i>vimana</i> and, in later temples, enormous carved gateway towers called <i>gopurams</i>, like the Meenakshi temple in Madurai. A third style, <b>Vesara</b>, mixes the two.</p><p>Temple builders followed old texts on architecture called the <b>Shilpa Shastras</b> and <b>Vastu Shastra</b>. The ground plan is often a square grid, a <i>mandala</i>, imagined as a map of the universe with God at the centre.</p>', "Two great temple styles")}
{tryit(f'<p>On your next temple visit, find all eight parts from the drawing, and walk the parikrama. Then visit the <a href="{root}holy-places/">Holy Places</a> page to see some of India\'s most famous temples.</p>')}'''
    return page("mandir/", "Inside a Mandir", M, body,
                lede="The parts of a temple, what to do when you visit, and how a temple cares for God through the day.",
                desc="What is inside a Hindu temple and how to visit one: a guide for children.")

from sites_india import PLACES, MORE, DHAM, pmap, jyotirlingas_html

WORLD = [
 ("angkor", "Angkor Wat", "Cambodia", "Built in the 1100s as a temple to Vishnu, it is the largest religious monument in the world. Its carvings show the churning of the ocean and scenes from the Ramayana and Mahabharata."),
 ("besakih", "Pura Besakih", "Bali, Indonesia", "The “Mother Temple” of Bali, on the slopes of the volcano Mount Agung. Most people in Bali are Hindu, with their own beautiful traditions."),
 ("neasden", "BAPS Shri Swaminarayan Mandir", "London, UK", "Opened in 1995 and built of hand-carved Bulgarian limestone and Italian marble, shipped from India in thousands of pieces."),
 ("abudhabi", "BAPS Hindu Mandir", "Abu Dhabi, UAE", "A hand-carved stone mandir that opened in 2024, with stories from the Ramayana, Mahabharata and other cultures carved on its walls. Dubai also has a Hindu temple in Jebel Ali, opened in 2022."),
 ("robbinsville", "BAPS Swaminarayan Akshardham", "Robbinsville, New Jersey, USA", "Opened in 2023, it is the largest Hindu temple built outside India in modern times. Its Italian marble and Bulgarian limestone were hand-carved in India, and more than 12,500 volunteers helped to build it."),
]

def holy_places():
    cards = []
    for i, (id_, name, dev, state, lat, lon, img, cap, why, what, fact, links, _off) in enumerate(PLACES, 1):
        l = " · ".join(f'<a href="{h}">{t}</a>' for t, h in links)
        dham = ' dham' if id_ in DHAM else ''
        cards.append(f'''<article class="card place{dham}" id="{id_}"><div class="place-top">{fig(img, cap, "top" if id_ in ("puri", "rameswaram") else "", 560)}<div>
<span class="tag">{i} · {state}</span><h3>{name} <span class="dev">{dev}</span></h3><p><b>Why it's holy:</b> {why}</p></div></div>
<p><b>What pilgrims do:</b> {what}</p><p class="small"><b>Did you know?</b> {fact}</p><p class="small"><b>Read:</b> {l}</p></article>''')
    more = "".join(f'<div class="card more-place" id="{i}"><h3>{n}</h3><p class="small muted">{s}</p><p>{t}</p></div>' for i, n, s, t in MORE)
    world = "".join(f'<div class="card">{fig(k, n + ", " + w + ".", "", 480)}<h3>{n}</h3><p class="small muted">{w}</p><p>{d}</p></div>' for k, n, w, d in WORLD)
    body = f'''<style>
.place{{margin-bottom:16px;scroll-margin-top:80px}}
.place.dham{{border-left:6px solid #c8922f}}
.place-top{{display:grid;grid-template-columns:minmax(0,300px) 1fr;gap:18px;align-items:start}}
@media (max-width:680px){{.place-top{{grid-template-columns:1fr}}}}
.place figure.real img{{max-height:230px}}
.place figure.real.top img{{object-position:50% 8%}}
.mapwrap{{max-width:600px;margin:0 auto}}
.mapwrap a:hover circle{{fill:#7a1f2b}}
.jl-list{{columns:2;column-gap:28px;padding-left:1.4em;margin:14px 0}}
.jl-list li{{margin:0 0 6px;break-inside:avoid}}
@media (max-width:560px){{.jl-list{{columns:1}}}}
.more-place h3{{margin-bottom:2px}}
.dham-grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:12px 0}}
.dham-grid a{{display:block;text-align:center;padding:10px 6px;border-radius:14px;background:#fff7e0;border:2px solid #e9c98d;text-decoration:none;color:var(--maroon-deep);font:800 1rem var(--font-display)}}
.dham-grid a small{{display:block;font:700 .75rem var(--font-body);color:var(--ink-soft)}}
@media (max-width:560px){{.dham-grid{{grid-template-columns:repeat(2,1fr)}}}}
</style>
<p class="intro">A journey to a holy place is called a <b>tirtha yatra</b>. <i>Tirtha</i> means a “crossing place”, like a ford in a river, where heaven and Earth feel close. Here are twelve of the most important pilgrimage places across India, from the Himalayas to the southern sea, including the four <b>Char Dham</b>. Tap a number on the map to jump to it.</p>
<ul class="toc"><li><a href="#map">Map of India</a></li><li><a href="#chardham">The Char Dham</a></li><li><a href="#places">Twelve holy places</a></li><li><a href="#jyotirlingas">Shiva's twelve jyotirlingas</a></li><li><a href="#more">More holy places</a></li><li><a href="#world">Around the world</a></li></ul>
{section("map", "Pilgrimage map of India", '<div class="card mapwrap">' + pmap() + '<p class="note">A simple picture map: the places are in their real positions, but the coasts, mountains and rivers are drawn simply, and no borders are shown.</p></div>')}
{section("chardham", "The Char Dham: four homes of God", srcline(CHARDHAM_SRC) + P("<b>Char Dham</b> means “four homes” of God. The all-India Char Dham marks the four corners of the country, and many Hindus hope to visit all four in their lifetime:") + '<div class="dham-grid"><a href="#badrinath">Badrinath<small>North · Vishnu</small></a><a href="#dwarka">Dwarka<small>West · Krishna</small></a><a href="#puri">Puri<small>East · Jagannath</small></a><a href="#rameswaram">Rameswaram<small>South · Shiva</small></a></div>' + P("There is also a “little” Char Dham, the <b>Chota Char Dham</b>, in the Himalayas of Uttarakhand: <b>Yamunotri</b> and <b>Gangotri</b>, where the Yamuna and the Ganga begin, then <a href=\"#kedarnath\">Kedarnath</a> and Badrinath.") + deeper("<p>The all-India Char Dham is linked to the great teacher <b>Adi Shankaracharya</b>, who is said to have set up important monasteries (<i>mathas</i>) at the four corners of India. Three of the four dhams honour Vishnu or Krishna, and Rameswaram honours Shiva, worshipped there by Rama himself.</p>"))}
{section("places", "Twelve holy places across India", "".join(cards))}
{section("jyotirlingas", "Shiva's twelve jyotirlingas", srcline(JYOTIR_SRC) + jyotirlingas_html(P, deeper))}
{section("more", "More holy places", '<p>India has thousands of holy places. Here are a few more you may hear about.</p><div class="grid two">' + more + '</div>')}
{section("world", "Hindu temples around the world", '<p>Hindus live all over the world, and so do their temples. Here are five famous ones, from Asia to Europe, the Middle East and America.</p><div class="grid two world">' + world + '</div>')}
{tryit("<p>Ask your family which holy places they have visited, and find them on the map with your finger. Which one would you most like to visit, and why? Can you find all four Char Dham, one in each corner of India?</p>")}'''
    return page("holy-places/", "Holy Places", M, body,
                lede="A picture map of twelve pilgrimage places across India, including the four Char Dham and Shiva's twelve jyotirlingas, and famous temples around the world.",
                desc="Twelve Hindu holy places across India for children, with a picture map: the Char Dham of Badrinath, Dwarka, Puri and Rameswaram, plus Varanasi, Ayodhya, Vrindavan, Prayagraj, Tirupati, Vaishno Devi, Kedarnath, Amarnath and the twelve jyotirlingas.")

def build():
    return [mandir(), holy_places()]
