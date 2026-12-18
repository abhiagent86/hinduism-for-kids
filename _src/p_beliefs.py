"""Core Beliefs: Big Ideas, Sacred Texts, Bhagavad Gita, Symbols."""
from lib import page, fig, deeper, tryit, families, verse, section, esc, drawn
import art
from texts_extra import vedas_html, upanishads_html, puranas_html

M = "Core Beliefs"
root = "{root}"  # placeholder; page() swaps it for the real relative path

_EL_SVG = {
 "earth": '<svg viewBox="0 0 100 80" aria-hidden="true"><path d="M4 74 L34 26 L50 46 L64 18 L96 74Z" fill="#8a5a2b"/><path d="M64 18 L72 32 L66 30 L60 36 L57 30Z" fill="#fff"/><rect x="0" y="72" width="100" height="8" rx="3" fill="#3f7d3a"/></svg>',
 "water": '<svg viewBox="0 0 100 80" aria-hidden="true"><path d="M50 4 C62 22 72 34 72 48 C72 62 62 70 50 70 C38 70 28 62 28 48 C28 34 38 22 50 4Z" fill="#2f8fd1"/><path d="M40 48 C40 56 46 60 52 60" stroke="#cfeaff" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M4 76 Q16 68 28 76 T52 76 T76 76 T100 76" stroke="#2f8fd1" stroke-width="4" fill="none"/></svg>',
 "fire": '<svg viewBox="0 0 100 80" aria-hidden="true"><path d="M50 4 C70 26 80 40 72 58 C68 68 60 74 50 74 C40 74 30 68 28 58 C24 44 34 36 38 24 C42 34 46 36 48 36 C46 24 46 14 50 4Z" fill="#f26a1b"/><path d="M50 32 C60 44 64 54 58 64 C54 70 46 70 42 64 C38 56 44 50 46 42 C48 48 50 48 52 48 C50 42 50 38 50 32Z" fill="#ffd23f"/></svg>',
 "air": '<svg viewBox="0 0 100 80" aria-hidden="true"><g fill="none" stroke="#6aa7b8" stroke-width="5" stroke-linecap="round"><path d="M6 26 H64 C76 26 80 12 70 8 C62 5 56 12 60 18"/><path d="M6 42 H80 C94 42 96 60 84 62 C76 63 72 56 76 52"/><path d="M14 58 H46 C56 58 58 72 50 74"/></g></svg>',
 "space": '<svg viewBox="0 0 100 80" aria-hidden="true"><rect x="2" y="2" width="96" height="76" rx="16" fill="#1d2b52"/><circle cx="66" cy="30" r="12" fill="#ffe7a8"/><circle cx="71" cy="26" r="11" fill="#1d2b52"/><g fill="#fff">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(18,18,2),(30,50,1.5),(44,22,1.6),(84,58,2),(56,62,1.4),(20,66,1.8),(88,14,1.4)]) + '</g></svg>',
}
_ELEMENTS = [
 ("earth","Prithvi","पृथ्वी","Earth","Everything solid: rocks, soil, bones, wood. It makes things steady and strong."),
 ("water","Jal","जल","Water","Everything that flows: rivers, rain, juice, blood. It joins things together and keeps life going."),
 ("fire","Agni","अग्नि","Fire","Heat and light: the sun, a diya, the warmth in your body that digests food."),
 ("air","Vayu","वायु","Air","Everything that moves: wind, breath, the movement of your arms and legs."),
 ("space","Akasha","आकाश","Space","The open space that holds everything else, from the sky to the gaps between things."),
]
ELEMENTS_HTML = '''<style>.el-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:6px 0 18px}
@media (max-width:860px){.el-grid{grid-template-columns:repeat(auto-fill,minmax(160px,1fr))}}
.el{background:#fff;border:2px solid var(--sand);border-radius:16px;padding:12px;text-align:center}
.el svg{width:100%;max-width:120px;height:80px;margin:0 auto 6px;display:block}
.el h3{font-size:1.15rem;margin:0}.el .en{font:800 .8rem var(--font-display);text-transform:uppercase;letter-spacing:.08em;color:var(--vermilion)}
.el p{font-size:.9rem;margin:6px 0 0;text-align:left}</style>''' + "".join(
    f'<div class="el">{_EL_SVG[k]}<span class="en">{en}</span><h3>{n} <span class="dev">{d}</span></h3><p>{t}</p></div>' for k, n, d, en, t in _ELEMENTS)


_ASH_SVG = {
 "student": '<svg viewBox="0 0 120 90" aria-hidden="true"><circle cx="60" cy="24" r="12" fill="#c98b5e"/><path d="M60 8 l4 -6 l-4 2 l-4 -2Z" fill="#3b2a22"/><path d="M38 80 C38 52 48 40 60 40 C72 40 82 52 82 80Z" fill="#ffcf3f"/><rect x="34" y="58" width="52" height="20" rx="3" fill="#7a3b16"/><rect x="37" y="61" width="46" height="14" rx="2" fill="#f7e3b5"/><path d="M42 66 h14 M42 70 h20 M64 66 h12" stroke="#7a4a1c" stroke-width="1.2"/><path d="M60 61 V75" stroke="#d9381e" stroke-width="2"/></svg>',
 "householder": '<svg viewBox="0 0 120 90" aria-hidden="true"><path d="M20 44 L60 14 L100 44Z" fill="#d9381e"/><rect x="28" y="44" width="64" height="40" fill="#f2c27f"/><rect x="54" y="58" width="12" height="26" rx="6" fill="#7a2c0c"/><circle cx="40" cy="58" r="5" fill="#ffb627"/><circle cx="80" cy="58" r="5" fill="#ffb627"/><path d="M28 44 Q60 54 92 44" stroke="#3f7d3a" stroke-width="3" fill="none"/>' + "".join(f'<circle cx="{34+k*9}" cy="{47+abs(k-3)*-1+3}" r="2.6" fill="#ff7a3d"/>' for k in range(7)) + '</svg>',
 "forest": '<svg viewBox="0 0 120 90" aria-hidden="true"><path d="M14 84 L34 30 L54 84Z" fill="#3f7d3a"/><path d="M70 84 L92 22 L114 84Z" fill="#2f6a2c"/><path d="M40 84 V60 L58 46 L76 60 V84Z" fill="#c98e45"/><path d="M36 62 L58 42 L80 62" stroke="#7a4a1c" stroke-width="4" fill="none"/><rect x="52" y="66" width="12" height="18" rx="5" fill="#55121c"/><circle cx="96" cy="16" r="8" fill="#ffd23f"/></svg>',
 "renouncer": '<svg viewBox="0 0 120 90" aria-hidden="true"><path d="M40 6 V86" stroke="#7a4a1c" stroke-width="4" stroke-linecap="round"/><path d="M40 6 l10 4 l-10 4Z" fill="#f28c28"/><circle cx="70" cy="24" r="11" fill="#c98b5e"/><path d="M52 84 C52 54 60 40 70 40 C80 40 88 54 88 84Z" fill="#f28c28"/><path d="M58 50 C66 62 76 62 84 50" stroke="#7a3b16" stroke-width="2" fill="none" stroke-dasharray="2 3"/><path d="M92 64 q10 0 10 10 q0 10 -10 10 q-10 0 -10 -10 q0 -10 10 -10Z" fill="#8a5a2b"/><path d="M92 64 v-6 h6" stroke="#8a5a2b" stroke-width="2" fill="none"/></svg>',
}
_ASHRAMAS = [
 ("student", "Brahmacharya", "ब्रह्मचर्य", "The student", "Childhood to about 25",
  "Learn from your teachers, build good habits, respect your parents and teachers, and practise self-control. This is the stage you are in right now!",
  "Focus: learning and dharma"),
 ("householder", "Grihastha", "गृहस्थ", "The householder", "About 25 to 50",
  "Marry, work honestly, raise a family, look after parents, welcome guests and give to people in need. Householders support everyone else.",
  "Focus: dharma, artha and kama"),
 ("forest", "Vanaprastha", "वानप्रस्थ", "The forest dweller", "About 50 to 75",
  "Hand over the busy work to the next generation, spend more time on prayer and study, and guide younger people, as many grandparents do. Long ago, people moved to a quiet hut in the forest.",
  "Focus: wisdom and service"),
 ("renouncer", "Sannyasa", "संन्यास", "The renouncer", "About 75 onwards",
  "Give up possessions and worldly ties to focus fully on God. Sannyasis often wear saffron and travel from place to place. Few people do this formally today.",
  "Focus: moksha"),
]
ASHRAMA_HTML = """<style>.ash-path{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:6px 0 16px;position:relative}
@media (max-width:820px){.ash-path{grid-template-columns:repeat(2,1fr)}}@media (max-width:480px){.ash-path{grid-template-columns:1fr}}
.ash{background:#fff;border:2px solid var(--sand);border-radius:18px;padding:12px 14px;position:relative}
.ash svg{display:block;width:100%;max-width:150px;height:90px;margin:0 auto 6px}
.ash .n{position:absolute;top:10px;left:10px;width:28px;height:28px;border-radius:50%;background:var(--maroon);color:#fff;display:grid;place-items:center;font:800 .9rem var(--font-display)}
.ash h3{font-size:1.2rem;margin:0}.ash .en{font:800 .78rem var(--font-display);text-transform:uppercase;letter-spacing:.08em;color:var(--vermilion)}
.ash .age{display:inline-block;margin:4px 0 6px 0}.ash p{font-size:.93rem;margin:0 0 6px}.ash .focus{font:700 .82rem var(--font-display);color:var(--peacock-deep)}</style>""" + "".join(
    f'<div class="ash"><span class="n">{i}</span>{_ASH_SVG[k]}<span class="en">{en}</span><h3>{n} <span class="dev">{d}</span></h3><span class="age">{a}</span><p>{t}</p><span class="focus">{f}</span></div>'
    for i, (k, n, d, en, a, t, f) in enumerate(_ASHRAMAS, 1))

_RAYS = ('<svg viewBox="-60 -60 120 120" aria-hidden="true"><defs><radialGradient id="bv-g"><stop offset="0" stop-color="#fff6c8"/><stop offset=".45" stop-color="#ffd56b"/><stop offset="1" stop-color="#ffb627" stop-opacity="0"/></radialGradient></defs>'
         '<circle r="58" fill="#2a1656"/>'
         + "".join(f'<circle cx="{(18+(k*37)%36)*__import__("math").cos(k*2.39):.1f}" cy="{(18+(k*37)%36)*__import__("math").sin(k*2.39):.1f}" r="{1+(k%3)*0.5}" fill="#fff6d8"/>' for k in range(26))
         + '<circle r="30" fill="url(#bv-g)"/>'
         + "".join(f'<path d="M0 0 L{54*__import__("math").cos(a):.1f} {54*__import__("math").sin(a):.1f}" stroke="#ffd56b" stroke-width="1.4" opacity=".55"/>' for a in [k*3.14159/8 for k in range(16)])
         + '<circle r="12" fill="#fffbe6"/></svg>')

BRAHMAN_VS_BRAHMA = f"""<div class="vs" id="brahman-vs-brahma" role="group" aria-label="Brahman and Brahma compared">
<p class="vs-h">Don’t mix them up! <span>Brahman and Brahma sound alike, but they are very different.</span></p>
<div class="vs-grid">
<div class="vs-col"><div class="vs-pic">{_RAYS}</div><h3>Brahman <span class="dev">ब्रह्म</span></h3><p class="vs-sub">the one great reality</p></div>
<div class="vs-col"><div class="vs-pic"><img src="{{root}}assets/gods/brahma-head.svg" alt="A drawing of Lord Brahma" width="120" height="120"></div><h3>Lord Brahma <span class="dev">ब्रह्मा</span></h3><p class="vs-sub">the creator god</p></div>
</div>
<dl class="vs-rows">
<dt>What is it?</dt><dd><span>The one reality behind <i>everything</i> in the universe. It is not one god among many.</span><span>One god: the creator, one of the three great gods with Vishnu (the preserver) and Shiva (the transformer).</span></dd>
<dt>Shape</dt><dd><span>No shape, face or body. It is everywhere and in everything, including you.</span><span>Four heads, a white beard and four arms. He sits on a lotus, with a swan.</span></dd>
<dt>Beginning</dt><dd><span>No beginning and no end.</span><span>In the stories he is born on a lotus growing from Vishnu’s navel.</span></dd>
<dt>Say it</dt><dd><span><i>BRAH-mun</i>, with a short ending.</span><span><i>brah-MAA</i>, with a long “aa” at the end.</span></dd>
</dl>
<p class="vs-tip"><b>Memory trick:</b> the extra <b>n</b> in Brahma<b>n</b> stands for <b>never-ending</b>. And how are they linked? Many Hindus say Brahma, Vishnu and Shiva are three faces of the one Brahman, like three rays of the same sun.</p>
</div>"""

def _bull(legs, col="#fffaf0"):
    """The bull of dharma, side view, standing on `legs` legs; the missing legs are faint outlines."""
    out = "#b9a98f"
    xs = [-30, -18, 20, 32]
    keep = {4: xs, 3: [-30, 20, 32], 2: [-18, 20], 1: [20]}[legs]
    L = ""
    for x in xs:
        if x in keep:
            L += f'<rect x="{x-4}" y="12" width="8" height="24" rx="3" fill="{col}" stroke="{out}" stroke-width="1.4"/><rect x="{x-4}" y="32" width="8" height="5" rx="1.5" fill="#5a4636"/>'
        else:
            L += f'<rect x="{x-4}" y="12" width="8" height="24" rx="3" fill="none" stroke="{out}" stroke-width="1.2" stroke-dasharray="3 3" opacity=".7"/>'
    beads = "".join(f'<circle cx="{34+k*3.2:.1f}" cy="{-2+abs(k-2)*-1.6+8:.1f}" r="2.1" fill="{c}"/>' for k, c in enumerate(["#ff7a3d", "#ffd23f", "#ff7a3d", "#ffd23f", "#ff7a3d"]))
    return (f'<svg viewBox="-70 -46 140 92" class="bull" aria-hidden="true"><path d="M-64 40 H64" stroke="#c9b48a" stroke-width="2" stroke-linecap="round"/>'
            f'<path d="M-40 -6 C-52 0 -54 14 -50 26" stroke="{out}" stroke-width="2.6" fill="none"/><path d="M-50 24 l-4 8 l6 -2 l2 6 l3 -9Z" fill="#5a4636"/>'
            + L +
            f'<ellipse cx="0" cy="0" rx="42" ry="20" fill="{col}" stroke="{out}" stroke-width="1.6"/>'
            f'<path d="M14 -18 C20 -32 34 -30 36 -16Z" fill="{col}" stroke="{out}" stroke-width="1.6"/>'
            f'<path d="M-14 -16 Q0 -22 14 -16 L12 -4 Q0 -8 -12 -4Z" fill="#c8102e"/><path d="M-12 -10 Q0 -14 12 -10" stroke="#ffcf3f" stroke-width="2" fill="none"/>'
            f'<ellipse cx="48" cy="-10" rx="13" ry="11" fill="{col}" stroke="{out}" stroke-width="1.6"/><ellipse cx="56" cy="-4" rx="6" ry="5" fill="#f3d6c4"/>'
            f'<path d="M40 -18 C36 -30 42 -34 46 -30 M52 -19 C54 -31 62 -32 62 -26" stroke="#8a7a62" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<path d="M37 -14 l-8 -4 l2 7Z" fill="{col}" stroke="{out}" stroke-width="1.2"/><circle cx="50" cy="-12" r="1.9" fill="#2b1d14"/><circle cx="57" cy="-5" r="1" fill="#2b1d14"/>'
            + beads + '</svg>')

YUGAS = [
    ("satya", "Satya Yuga", "सत्य युग", "The age of truth", "gold", "#f2c14e", 4, "1,728,000 years",
     "Everyone was truthful and kind, and people lived very long lives. Goodness stood strong on all four legs.",
     "Meditation", "Matsya, Kurma, Varaha and Narasimha, who saved the boy <a href=\"{root}stories/prahlad-holika/\">Prahlad</a>"),
    ("treta", "Treta Yuga", "त्रेता युग", "The silver age", "silver", "#c9ccd6", 3, "1,296,000 years",
     "Most people were still good, but some began to be greedy and proud. Goodness stood on three legs.",
     "Yajna, offerings into a sacred fire (try a <a href=\"{root}pandit-ji/\">havan</a>)", "Vamana, Parashurama and <a href=\"{root}stories/ramayana/\">Rama</a>"),
    ("dvapara", "Dvapara Yuga", "द्वापर युग", "The bronze age", "bronze", "#cd8a4a", 2, "864,000 years",
     "Good and bad were mixed half and half. It ended when Krishna left the world, after the great war of the Mahabharata.",
     "Worship of God in temples (<a href=\"{root}daily-puja/\">puja</a>)", "<a href=\"{root}stories/mahabharata/\">Krishna</a>, with his brother Balarama"),
    ("kali", "Kali Yuga", "कलि युग", "The iron age: now!", "iron", "#6b6f7a", 1, "432,000 years",
     "The age we live in today. Tradition says it began about 5,000 years ago. Quarrels and selfishness are common, but there is good news: in this age even a little goodness counts for a lot.",
     "Simply saying or singing God’s name with love", "Kalki, on a white horse, is still to come at the very end. Then the wheel turns and a new Satya Yuga begins!"),
]

def _yugas_html():
    bar = '<div class="yuga-bar" aria-hidden="true">' + "".join(f'<span class="yb-{k}">{name.split()[0]}</span>' for k, name, *_ in YUGAS) + '<i>↻</i></div>'
    cards = []
    for k, name, dev, what, metal, col, legs, length, life, way, avatars in YUGAS:
        cards.append(f'<article class="yuga yg-{k}"><p class="yg-metal">{what}</p><h3>{name} <span class="dev">{dev}</span></h3>'
                     f'{_bull(legs)}<p class="yg-legs">Dharma stands on <b>{["", "one leg", "two legs", "three legs", "four legs"][legs]}</b></p>'
                     f'<dl><dt>How long</dt><dd>{length}</dd><dt>Life then</dt><dd>{life}</dd><dt>Best way to God</dt><dd>{way}</dd><dt>Avatars of Vishnu</dt><dd>{avatars}</dd></dl></article>')
    return bar + '<p class="yuga-cap">One full turn of the wheel: each age is shorter than the one before (4 : 3 : 2 : 1), and then it all begins again.</p><div class="yugas">' + "".join(cards) + '</div>'

def big_ideas():
    ideas = []
    ideas.append(section("brahman", 'Brahman: one great reality', f'''
<div class="clearfix">
<p>Hindus believe that behind everything in the universe there is one great reality. It is called <b>Brahman</b> <span class="dev">(ब्रह्म)</span>. Brahman is in the stars, the oceans, the animals, the trees and in every person. It has no beginning and no end.</p>
<p>Brahman is too big for our eyes to see or our words to describe. So Hindus pray to Brahman in many forms, with many names: Vishnu, Shiva, Durga, Krishna, Ganesha and more. Think of the sun. There is one sun, but its rays reach every window in every house. The gods and goddesses are like those rays: many lights from one source.</p>
</div>
{BRAHMAN_VS_BRAHMA}
{verse("Rig Veda 1.164.46", "एकं सद्विप्रा बहुधा वदन्ति", "Ekam sat viprā bahudhā vadanti", "<b>Meaning:</b> Truth is one; wise people call it by many names.")}
{tryit("<p>Look at water in three forms: an ice cube, a glass of water and the steam from a kettle (ask an adult to help with the kettle). They look different, but they are all water. Many Hindus explain God in the same way: one reality, many forms.</p>")}
{deeper('''<p>Hindu thinkers describe Brahman in two ways. <b>Nirguna Brahman</b> means Brahman “without qualities”: beyond shape, name and time. <b>Saguna Brahman</b> means Brahman “with qualities”: God with a form you can picture and love, such as Rama or Durga.</p>
<p>Many Hindus choose one form of God as their own special focus. This is called an <b>ishta devata</b>, a “chosen deity”. A family may love Krishna most, or Shiva, or the Goddess, while still respecting all the others. Because of this, Hinduism has never needed one single way of praying that everybody must follow.</p>''')}'''))

    ideas.append(section("atman", 'Atman: the spark inside you', f'''
<p>Hindus believe that every living being has a soul, called the <b>Atman</b> <span class="dev">(आत्मन्)</span>. Your body grows and changes. Your thoughts and feelings change every day. But the Atman, the real “you” inside, does not change.</p>
<p>The Atman is like a spark of Brahman. That is why many Hindus greet each other with folded hands and say <b>“Namaste”</b>. It means “I bow to you”, and many people explain it as “the divine in me bows to the divine in you”. Since every person and animal has this spark, every life deserves respect.</p>
{tryit("<p>Stir a spoon of salt into a glass of water. Where has the salt gone? You cannot see it, but if you taste a drop from the top, the middle or the bottom, it is salty everywhere. A teacher in the Upanishads used this very experiment to show his son that Brahman is hidden in everything.</p>", "Try the salt-water experiment")}
{deeper('''<p>The salt experiment comes from the <b>Chandogya Upanishad</b>. The teacher Uddalaka asks his son Shvetaketu to put salt in water overnight. In the morning the salt cannot be seen, yet the water tastes of it everywhere. Uddalaka then says the famous words <span class="dev">तत् त्वम् असि</span> (<i>tat tvam asi</i>), “You are that”. He means the hidden reality in everything is also the deepest part of you.</p>
<p>Different Hindu schools explain the link between Atman and Brahman differently. <b>Advaita</b> (taught by Adi Shankaracharya) says they are one and the same. Other schools, such as those of Ramanuja and Madhvacharya, say the soul is close to God, like a ray to the sun or a child to a parent, but not exactly the same.</p>''')}'''))

    ideas.append(section("elements", 'The five elements: what everything is made of', f'''
<p>Hindu teachers say that everything we can see and touch, from mountains to our own bodies, is made from five building blocks. They are called the <b>Pancha Mahabhuta</b> <span class="dev">(पञ्च महाभूत)</span>, the “five great elements”.</p>
<div class="el-grid">{ELEMENTS_HTML}</div>
<p>Your body is made of all five: bones and muscles (earth), blood (water), body heat (fire), breath (air) and the spaces inside you (space). When a person dies, Hindus believe the body returns to the five elements, while the Atman travels on.</p>
{tryit("<p>Sit outside for five minutes and find all five elements. Touch the ground (earth). Feel a drop of water. Feel the warmth of the sun (fire). Notice the breeze or your own breath (air). Look up at the open sky (space). Which one did you like most?</p>", "Find the five elements")}
{deeper('''<p>The five elements are described in the Upanishads and explained in detail by the <b>Samkhya</b> school of Hindu philosophy. Each element is linked to one of our five senses: <b>space</b> with hearing, <b>air</b> with touch, <b>fire</b> with sight, <b>water</b> with taste, and <b>earth</b> with smell. Each sense needs its element: sound travels through space, and you can only see because of light.</p>
<p>The elements also appear in worship. In a simple five-step puja, many teachers link each offering to one element: sandalwood paste to earth, a flower to space, incense to air, the lamp to fire, and food or water to water. See <a href="{root}daily-puja/#steps">daily puja</a>. Each element also has a deity in the Vedas: Prithvi (earth), Varuna (water), Agni (fire) and Vayu (air).</p>
<p>Ayurveda, traditional Indian medicine, groups the elements into three <i>doshas</i>, or body types, and yoga teachers often use the elements to describe balance in the body and mind.</p>''')}'''))

    ideas.append(section("dharma", 'Dharma: doing what is right', f'''
<p><b>Dharma</b> <span class="dev">(धर्म)</span> is one of the most important words in Hinduism. It means doing the right thing: your duty, and living in a way that keeps the world in balance. Many Hindus call their religion <b>Sanatana Dharma</b>, “the eternal way”.</p>
<p>Dharma is different for different people. A teacher's dharma is to teach well. A doctor's dharma is to heal. For a child, dharma can mean:</p>
<ul class="ticks"><li>telling the truth, even when it is hard</li><li>being kind to people and animals</li><li>listening to parents and teachers, and working hard at school</li><li>helping at home without being asked</li><li>sharing with others</li></ul>
<p>Almost every Hindu story is about dharma. Rama keeps his father's promise, Hanuman serves with loyalty, and Arjuna learns to do his duty bravely.</p>
{deeper('''<p>Hindu texts talk about <b>sva-dharma</b>, your own duty, which depends on your age, your role and your situation. In the Bhagavad Gita, Krishna tells Arjuna it is better to do your own duty imperfectly than someone else's duty perfectly. There is also <b>sadharana dharma</b>, the duties everyone shares, such as truthfulness, non-violence and self-control.</p>
<p>Deciding what dharma asks of you is not always easy. The Mahabharata is full of hard choices where two duties pull in different directions, which is one reason it is still discussed today.</p>''')}'''))

    ideas.append(section("karma", 'Karma: what you do comes back', f'''
<p><b>Karma</b> <span class="dev">(कर्म)</span> means “action”. Hindus believe every action has a result, a bit like a seed. Plant a mango seed and a mango tree grows, not a thorn bush. Kind actions bring good results; unkind actions bring unhappy ones, sometimes straight away and sometimes much later.</p>
<p>Karma is not a punishment from God, and it is not fixed luck. It is more like a law of nature. The best part is that you can always choose your next action. Every day is a chance to plant good seeds.</p>
{tryit("<p>Keep a “good seeds” list for one week. Each evening, write down one kind thing you did and one thing you could do better tomorrow.</p>")}
{deeper('''<p>The Bhagavad Gita teaches <b>nishkama karma</b>: doing your duty well without being anxious about the reward. You try your hardest in an exam, then let go of worrying about the mark. Krishna says this frees the mind from fear and greed (see <a href="{root}gita/#v2-47">Gita 2.47</a>).</p>
<p>Hindu thinkers also say that karma explains why life seems unfair at times, but they warn against using it to blame people who are suffering. The right response to someone in trouble is always compassion and help.</p>''')}'''))

    ideas.append(section("samsara", 'Samsara: the wheel of life', f'''
<p>Hindus believe that when the body dies, the Atman does not die. It moves on to a new body and a new life. This journey from life to life is called <b>samsara</b> <span class="dev">(संसार)</span>, the wheel of birth and rebirth. The Bhagavad Gita says it is like a person taking off old clothes and putting on new ones.</p>
<p>The karma we create helps to shape the next life. That is one more reason to live kindly.</p>
{verse("Bhagavad Gita 2.22", "वासांसि जीर्णानि यथा विहाय\nनवानि गृह्णाति नरोऽपराणि।", "vāsāṁsi jīrṇāni yathā vihāya\nnavāni gṛhṇāti naro'parāṇi", "<b>Meaning:</b> Just as a person throws away worn-out clothes and puts on new ones, the soul leaves a worn-out body and takes a new one.")}'''))

    ideas.append(section("yugas", 'The four yugas: the great ages of time', f'''
<p>Many people picture time as a straight line, from the past to the future. Hindus picture it as a great <b>wheel</b> that turns again and again. Each turn of the wheel has four ages called <b>yugas</b> <span class="dev">(युग)</span>. Each age is shorter than the one before, and in each one goodness grows a little weaker.</p>
<p>The old stories picture <a href="#dharma">dharma</a>, goodness itself, as a <b>bull</b>. In the first age the bull stands firmly on four legs. In each age after that, it loses one leg. Today, in the fourth age, it is balancing on just one!</p>
{_yugas_html()}
<div class="callout families"><b class="h">Don’t mix them up!</b><p>The <b>Kali</b> of Kali Yuga <span class="dev">(कलि)</span> means “quarrel” or “the losing throw of the dice”. It is a different word from the goddess <a href="{root}gods/#kali">Kali</a> <span class="dev">(काली)</span>, who fights evil and protects her devotees.</p></div>
{tryit("<p>Make a time strip. Draw ten squares in a row. Colour 4 squares gold for Satya Yuga, 3 silver for Treta Yuga, 2 bronze for Dvapara Yuga and 1 grey for Kali Yuga. That is the shape of one turn of the wheel of time. Now draw an arrow from the end back to the start!</p>")}
{deeper('''<p>The four ages are named after throws in an ancient dice game: <b>Krita</b> (another name for Satya Yuga) was the best throw, worth 4; then <b>Treta</b> (3), <b>Dvapara</b> (2) and <b>Kali</b> (1), the losing throw.</p>
<p>Add the four ages together and you get one <b>mahayuga</b> (great age) of <b>4,320,000 years</b>. A thousand mahayugas make a <b>kalpa</b>: one single day in the life of <a href="#brahman-vs-brahma">Lord Brahma</a>, about 4.32 billion years. His night is just as long, and while he sleeps the universe rests. Tradition dates the start of Kali Yuga to <b>3102 BCE</b>, when Krishna left the world.</p>
<p>The Bhagavata Purana names the bull's four legs as <b>tapas</b> (self-discipline), <b>shaucha</b> (cleanliness), <b>daya</b> (compassion) and <b>satya</b> (truthfulness). In Kali Yuga only truthfulness is left, which is why telling the truth matters so much today. The same text says that in this age, singing God's name is enough to reach God.</p>
<p>Other cultures had similar ideas. The ancient Greek poet Hesiod also described ages of gold, silver, bronze and iron, each worse than the one before.</p>''')}'''))

    ideas.append(section("moksha", 'Moksha: freedom', f'''
<p>The final goal for Hindus is <b>moksha</b> <span class="dev">(मोक्ष)</span>: freedom from the wheel of rebirth. When the soul is free, it is at peace with God for ever, like a river that has finally reached the ocean.</p>
<p>Hindus say there are several paths to moksha, and people can follow the one that suits them: <b>bhakti</b> (loving devotion to God), <b>karma</b> (doing good work without selfishness) and <b>jnana</b> (seeking true knowledge). Many people mix all three.</p>'''))

    ideas.append(section("goals", 'Four goals of a good life', f'''
<p>Hindu texts describe four goals of life, called the <b>purusharthas</b>. They show that Hinduism is not only about prayer. It is also about living a full, happy and useful life.</p>
<div class="grid">
<div class="card"><span class="tag">1</span><h3>Dharma <span class="dev">धर्म</span></h3><p>Being good and doing your duty. This goal guides all the others.</p></div>
<div class="card"><span class="tag">2</span><h3>Artha <span class="dev">अर्थ</span></h3><p>Working, earning and looking after your family, honestly.</p></div>
<div class="card"><span class="tag">3</span><h3>Kama <span class="dev">काम</span></h3><p>Enjoying the good things of life: music, art, food, friendship and love.</p></div>
<div class="card"><span class="tag">4</span><h3>Moksha <span class="dev">मोक्ष</span></h3><p>Freedom and peace with God, the highest goal of all.</p></div>
</div>
<p>Hindu texts also divide a whole life into four stages, the <a href="#ashramas">ashramas</a>, each with its own focus.</p>'''))


    ideas.append(section("ashramas", 'The four stages of life: ashramas', f'''
<p>Hindu tradition divides a long life into four stages called <b>ashramas</b> <span class="dev">(आश्रम)</span>. Each stage has its own job, a bit like the seasons of a year. The old texts imagine a life of about 100 years, split into four parts of about 25 years each.</p>
<div class="ash-path">{ASHRAMA_HTML}</div>
{tryit("<p>Draw your family as a little chart of the four stages. Who is a student? Who is a householder? Are any grandparents in the third stage? Ask them what they enjoy most about it.</p>", "Map your family")}
{deeper('''<p>The ages are only a traditional guide, and very few people follow the stages strictly today. But the idea is still useful: each part of life has its own duties and joys, and it is good to move gracefully from one to the next.</p>
<p>The householder stage, <b>grihastha</b>, is often called the most important, because householders feed, support and look after everyone else: children, elders, guests, teachers and people in need. The stages also match the <a href="#goals">four goals of life</a>: learning dharma as a student, artha and kama as a householder, and turning more and more towards moksha in the last two stages. The <a href="{root}samskaras/">samskaras</a> mark the doors between the stages, such as the sacred thread at the start of student life and the wedding at the start of family life.</p>''')}'''))

    ideas.append(section("many-forms", 'Why so many gods and goddesses?', f'''
<p>People are sometimes surprised that Hindus pray to so many gods and goddesses. Most Hindus explain it like this: God is one, but God can be known in many ways.</p>
<p>Think of your mother. To you she is “Mum”. To your grandparents she is a daughter. To her pupils she might be “Miss”. She is one person with many roles. In the same way, Vishnu shows God as the protector, Saraswati shows God as wisdom, and Ganesha shows God as the one who clears the way. You can meet them all on the <a href="{root}gods/">Gods and Goddesses</a> page.</p>
{families("<p>Hindu families are wonderfully varied. Some pray mostly to Krishna or Rama, some to Shiva, and some to the Goddess. Many keep pictures of several deities in their home mandir. Ask your family which forms of God are special to them, and why.</p>")}'''))

    toc = '<ul class="toc">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in [("brahman","Brahman"),("atman","Atman"),("elements","Five elements"),("dharma","Dharma"),("karma","Karma"),("samsara","Samsara"),("yugas","Four yugas"),("moksha","Moksha"),("goals","Four goals"),("ashramas","Four stages of life"),("many-forms","Many forms")]) + '</ul>'
    body = toc + "".join(ideas)
    return page("big-ideas/", "Big Ideas", M, body,
                lede="Eleven ideas at the heart of Hinduism, explained simply. Open the blue boxes when you're ready to go deeper.",
                desc="Brahman, Atman, dharma, karma, samsara and moksha explained for children aged 6 to 15.")

def sacred_texts():
    shelves = [
        ("Shruti: “what was heard”", "The oldest and holiest texts. Hindus believe ancient sages, called <i>rishis</i>, heard these truths in deep meditation.", [
            ("Vedas", "वेद", "#7a1f2b", "The four Vedas are among the oldest religious texts in the world, first composed more than 3,000 years ago. The <b>Rig Veda</b> has over 1,000 hymns to nature gods such as Agni (fire) and Surya (sun). The <b>Sama Veda</b> turns hymns into melodies. The <b>Yajur Veda</b> holds the words used in fire ceremonies. The <b>Atharva Veda</b> has prayers for everyday life, health and peace.", "For centuries the Vedas were passed on by memory, from teacher to student, with special techniques that keep every sound exact. UNESCO lists this tradition of Vedic chanting as part of the world's living heritage. <a href=\"#vedas\">What each Veda covers</a>."),
            ("Upanishads", "उपनिषद्", "#0f6e7a", "The Upanishads are the wise “thinking” part of the Vedas. They are full of conversations between teachers and students about big questions: Who am I? What is real? What happens after death? They give us the ideas of Brahman and Atman.", "The word Upanishad is often explained as “sitting down near”, because students sat close to their teacher to learn. Tradition counts 108 Upanishads; around a dozen are the most important. The Katha Upanishad tells of a boy called Nachiketa who asks Yama, the god of death, what happens after we die. <a href=\"#upanishads\">Meet eight famous Upanishads</a>."),
        ]),
        ("Smriti: “what is remembered”", "Texts written down and retold by great teachers and poets. These hold the stories most Hindu children grow up with.", [
            ("Ramayana", "रामायण", "#d9381e", "The story of Prince Rama, his wife Sita, his brother Lakshmana and the loyal Hanuman. The poet <b>Valmiki</b> wrote it in Sanskrit in about 24,000 verses, divided into seven books called <i>kandas</i>.", "Valmiki is honoured as the <i>Adi Kavi</i>, “the first poet”. The Ramayana has been retold in almost every Indian language and across South-East Asia, from Thailand to Bali. <a href=\"{root}stories/ramayana/\">Read our seven-chapter Ramayana</a>."),
            ("Mahabharata", "महाभारत", "#c8922f", "The story of two families of cousins, the Pandavas and the Kauravas, and the great war between them. It is said to have been told by the sage <b>Vyasa</b> and written down by Ganesha himself.", "With roughly 100,000 verses in 18 books, the Mahabharata is one of the longest poems ever composed. The Bhagavad Gita is a small part of it. <a href=\"{root}stories/mahabharata/\">Read the story</a>."),
            ("Bhagavad Gita", "भगवद्गीता", "#3f7d3a", "The “Song of God”: 700 verses in 18 chapters, spoken by Krishna to the warrior Arjuna on the battlefield of Kurukshetra. It explains how to do your duty with courage, love and a calm mind.", "Many Hindus read a little of the Gita every day. It is also one of the most translated books in the world. <a href=\"{root}gita/\">Read 12 verses for young minds</a>."),
            ("Puranas", "पुराण", "#9b3442", "Books of “ancient stories” about the gods and goddesses, the creation of the world and the avatars of Vishnu. There are 18 major Puranas.", "The <b>Bhagavata Purana</b> tells of Krishna's childhood in Vrindavan. The <b>Devi Mahatmya</b>, part of the Markandeya Purana, tells how Durga defeated Mahishasura. <a href=\"#puranas\">Meet the most popular Puranas</a>."),
            ("Ramcharitmanas", "रामचरितमानस", "#f28c28", "The Ramayana retold in the 1500s by the poet-saint <b>Tulsidas</b>, in Awadhi, a language close to Hindi. It is the best-loved Rama story across North India.", "The Ramlila plays performed before Dussehra are based on it, and many homes read it aloud. The <b>Hanuman Chalisa</b>, 40 verses in praise of Hanuman, is also linked to Tulsidas."),
        ]),
    ]
    out = []
    for (title, intro, books), sid in zip(shelves, ["shruti", "smriti"]):
        cards = []
        for name, dev, col, simple, deep in books:
            cards.append(f'''<div class="card book" style="border-top:10px solid {col}">
<h3>{name} <span class="dev">{dev}</span></h3><p>{simple}</p>{deeper(f"<p>{deep}</p>", "More about this book")}</div>''')
        out.append(f'<section class="section" id="{sid}"><h2>{title}</h2><p class="intro">{intro}</p><div class="grid two">{"".join(cards)}</div></section>')
    shelf_svg = '''<svg viewBox="0 0 640 150" role="img" aria-label="A bookshelf with the sacred texts on two shelves" class="shelf">
<rect x="0" y="66" width="640" height="10" rx="3" fill="#7a3b16"/><rect x="0" y="140" width="640" height="10" rx="3" fill="#7a3b16"/>''' + \
        "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/><text x="{x+w/2}" y="{y+h-10}" text-anchor="middle" font-family="Baloo 2, sans-serif" font-weight="700" font-size="13" fill="#fff" transform="rotate(-90 {x+w/2} {y+h-10})">{t}</text>'
                for x, y, w, h, c, t in [
                    (20,6,44,60,"#7a1f2b","Rig"),(68,10,44,56,"#9b3442","Sama"),(116,4,44,62,"#7a1f2b","Yajur"),(164,12,44,54,"#9b3442","Atharva"),
                    (240,8,40,58,"#0f6e7a","Upanishads"),(286,14,34,52,"#0b4f5c","Katha"),
                    (20,82,54,58,"#d9381e","Ramayana"),(80,74,70,66,"#c8922f","Mahabharata"),(156,88,40,52,"#3f7d3a","Gita"),
                    (202,84,40,56,"#9b3442","Purana"),(246,90,40,50,"#9b3442","Bhagavata"),(292,80,52,60,"#f28c28","Manas")]) + \
        '<text x="360" y="44" font-family="Baloo 2, sans-serif" font-weight="800" font-size="22" fill="#7a1f2b">Shruti · heard</text><text x="360" y="120" font-family="Baloo 2, sans-serif" font-weight="800" font-size="22" fill="#7a1f2b">Smriti · remembered</text></svg>'
    body = f'''<p class="intro">Hindu sacred texts are like a huge family library built up over more than 3,000 years. Hindus sort them onto two shelves: texts that were <b>heard</b> by ancient sages, and texts that are <b>remembered</b> and retold.</p>
<div class="card" style="margin-bottom:30px">{shelf_svg}</div>
<ul class="toc"><li><a href="#shruti">Shruti</a></li><li><a href="#smriti">Smriti</a></li><li><a href="#vedas">The four Vedas</a></li><li><a href="#upanishads">Famous Upanishads</a></li><li><a href="#puranas">Popular Puranas</a></li></ul>
{"".join(out)}
{section("vedas", "The four Vedas: what each one covers", vedas_html())}
{section("upanishads", "Famous Upanishads", upanishads_html())}
{section("puranas", "Popular Puranas", puranas_html())}
{deeper("<p>Historians usually date the Rig Veda to roughly 1500–1200 BCE, the main Upanishads to about 800–300 BCE, and the epics to a long period of growth over many centuries. Many Hindus hold that the Vedas are far older, or even timeless. Both views are worth knowing.</p><p>For most of history these texts lived in people's voices, not on paper. Priests, storytellers, singers and grandparents kept them alive. Today you will find them in temples, on bookshelves and on phones, in Sanskrit and in translation.</p>", "How old are these texts?")}
{tryit("<p>Ask the oldest person in your family which story from these books they heard first as a child, and who told it to them.</p>")}'''
    return page("sacred-texts/", "Sacred Texts", M, body,
                lede="From the ancient Vedas to the Ramcharitmanas: the books that hold Hindu wisdom and stories.",
                desc="The Vedas, Upanishads, Ramayana, Mahabharata, Bhagavad Gita, Puranas and Ramcharitmanas explained for children, with what each Veda covers and the most famous Upanishads and Puranas.")

GITA = [
 ("2.14", "When things feel hard", "मात्रास्पर्शास्तु कौन्तेय शीतोष्णसुखदुःखदाः।\nआगमापायिनोऽनित्यास्तांस्तितिक्षस्व भारत॥",
  "mātrā-sparśās tu kaunteya śītoṣṇa-sukha-duḥkha-dāḥ\nāgamāpāyino 'nityās tāṁs titikṣasva bhārata",
  "Heat and cold, happiness and sadness come and go like the seasons. They don't last for ever, so be patient and bear them bravely.",
  "Your best friend has moved away, or you lost a match. The feeling is real, but it will pass, just as winter turns into spring.",
  "Krishna calls these feelings <i>anitya</i>, “not permanent”. Learning to stay steady through them is called <i>titiksha</i>, patient endurance."),
 ("2.20", "The real you never dies", "न जायते म्रियते वा कदाचि-\nन्नायं भूत्वा भविता वा न भूयः।\nअजो नित्यः शाश्वतोऽयं पुराणो\nन हन्यते हन्यमाने शरीरे॥",
  "na jāyate mriyate vā kadācin\nnāyaṁ bhūtvā bhavitā vā na bhūyaḥ\najo nityaḥ śāśvato 'yaṁ purāṇo\nna hanyate hanyamāne śarīre",
  "The soul is never born and never dies. It has always been and always will be. When the body dies, the soul does not.",
  "Many Hindus find comfort in this verse when someone they love has died.",
  "This verse explains the Hindu idea of the <a href=\"{root}big-ideas/#atman\">Atman</a>. It is often recited at Hindu funerals."),
 ("2.47", "Do your best, don't worry about the prize", "कर्मण्येवाधिकारस्ते मा फलेषु कदाचन।\nमा कर्मफलहेतुर्भूर्मा ते सङ्गोऽस्त्वकर्मणि॥",
  "karmaṇy evādhikāras te mā phaleṣu kadācana\nmā karma-phala-hetur bhūr mā te saṅgo 'stv akarmaṇi",
  "Your job is to do your work well. The results are not in your hands, so don't work only for the reward. But never give up and do nothing, either.",
  "Before a test: study properly, do your best on the day, then stop worrying about the mark.",
  "This is the most famous verse of the Gita. It describes <i>nishkama karma</i>, action without selfish attachment to its results."),
 ("2.48", "Stay calm when you win or lose", "योगस्थः कुरु कर्माणि सङ्गं त्यक्त्वा धनञ्जय।\nसिद्ध्यसिद्ध्योः समो भूत्वा समत्वं योग उच्यते॥",
  "yoga-sthaḥ kuru karmāṇi saṅgaṁ tyaktvā dhanañjaya\nsiddhy-asiddhyoḥ samo bhūtvā samatvaṁ yoga ucyate",
  "Do your work with a steady mind. Treat success and failure the same way. This balance is called yoga.",
  "On sports day, cheer just as kindly whether your team wins or loses.",
  "Here the word <i>yoga</i> does not mean exercise. It means a balanced, steady mind: <i>samatvam</i>, “evenness”."),
 ("2.63", "How anger can trip you up", "क्रोधाद्भवति सम्मोहः सम्मोहात्स्मृतिविभ्रमः।\nस्मृतिभ्रंशाद्बुद्धिनाशो बुद्धिनाशात्प्रणश्यति॥",
  "krodhād bhavati sammohaḥ sammohāt smṛti-vibhramaḥ\nsmṛti-bhraṁśād buddhi-nāśo buddhi-nāśāt praṇaśyati",
  "Anger confuses the mind. A confused mind forgets what it knows. When we forget, we stop thinking clearly, and then we make bad choices.",
  "When you feel angry with a sibling, pause, take three slow breaths, and then decide what to say.",
  "The verse before it (2.62) explains where anger comes from: thinking about something too much leads to wanting it, and wanting leads to anger when we don't get it."),
 ("3.21", "Be a good example", "यद्यदाचरति श्रेष्ठस्तत्तदेवेतरो जनः।\nस यत्प्रमाणं कुरुते लोकस्तदनुवर्तते॥",
  "yad yad ācarati śreṣṭhas tat tad evetaro janaḥ\nsa yat pramāṇaṁ kurute lokas tad anuvartate",
  "Whatever a leader does, other people copy. The example they set is the one everyone follows.",
  "Younger brothers and sisters watch everything older ones do. Show them what kindness looks like.",
  "Krishna says he keeps doing his own duties, even though he needs nothing, so that people will follow a good example."),
 ("4.7–8", "God protects goodness", "यदा यदा हि धर्मस्य ग्लानिर्भवति भारत।\nअभ्युत्थानमधर्मस्य तदात्मानं सृजाम्यहम्॥\nपरित्राणाय साधूनां विनाशाय च दुष्कृताम्।\nधर्मसंस्थापनार्थाय सम्भवामि युगे युगे॥",
  "yadā yadā hi dharmasya glānir bhavati bhārata\nabhyutthānam adharmasya tadātmānaṁ sṛjāmy aham\nparitrāṇāya sādhūnāṁ vināśāya ca duṣkṛtām\ndharma-saṁsthāpanārthāya sambhavāmi yuge yuge",
  "Whenever goodness grows weak and wrongdoing grows strong, I come into the world. I come again and again, to protect good people, stop evil, and set dharma back in its place.",
  "This is why Hindus tell stories of Vishnu's <a href=\"{root}gods/#avatars\">ten avatars</a>, from the fish to Rama and Krishna.",
  "These two verses are the basis of the idea of the avatar, God “descending” into the world in a form people can meet."),
 ("6.5", "Be your own best friend", "उद्धरेदात्मनात्मानं नात्मानमवसादयेत्।\nआत्मैव ह्यात्मनो बन्धुरात्मैव रिपुरात्मनः॥",
  "uddhared ātmanātmānaṁ nātmānam avasādayet\nātmaiva hy ātmano bandhur ātmaiva ripur ātmanaḥ",
  "Lift yourself up with your own mind; don't pull yourself down. Your mind can be your best friend or your worst enemy.",
  "Instead of saying “I'm useless at maths”, try “I'm still learning maths”.",
  "Krishna adds that the mind is a friend to those who have learned to guide it, and an enemy to those who haven't."),
 ("6.17", "Balance in everything", "युक्ताहारविहारस्य युक्तचेष्टस्य कर्मसु।\nयुक्तस्वप्नावबोधस्य योगो भवति दुःखहा॥",
  "yuktāhāra-vihārasya yukta-ceṣṭasya karmasu\nyukta-svapnāvabodhasya yogo bhavati duḥkha-hā",
  "Eat sensibly, play sensibly, work sensibly and sleep sensibly. A balanced life takes away sorrow.",
  "Not too much screen time, not too little sleep, not only sweets: balance makes you happier.",
  "The verse before warns against extremes: eating far too much or far too little, sleeping far too much or far too little."),
 ("6.35", "Practice tames a busy mind", "असंशयं महाबाहो मनो दुर्निग्रहं चलम्।\nअभ्यासेन तु कौन्तेय वैराग्येण च गृह्यते॥",
  "asaṁśayaṁ mahā-bāho mano durnigrahaṁ calam\nabhyāsena tu kaunteya vairāgyeṇa ca gṛhyate",
  "Yes, the mind is restless and hard to control. But with practice, and by letting go of what pulls it away, it can be trained.",
  "Learning an instrument, a sport or a times table is hard at first. A little practice every day makes it easy.",
  "Arjuna has just complained that the mind is as hard to hold as the wind. Krishna agrees, then gives the answer: <i>abhyasa</i> (practice) and <i>vairagya</i> (letting go)."),
 ("9.26", "Love matters more than gifts", "पत्रं पुष्पं फलं तोयं यो मे भक्त्या प्रयच्छति।\nतदहं भक्त्युपहृतमश्नामि प्रयतात्मनः॥",
  "patraṁ puṣpaṁ phalaṁ toyaṁ yo me bhaktyā prayacchati\ntad ahaṁ bhakty-upahṛtam aśnāmi prayatātmanaḥ",
  "If someone offers me a leaf, a flower, a fruit or a little water with love, I happily accept it.",
  "You don't need anything expensive for puja. A flower from the garden, offered with love, is perfect.",
  "This verse is a key teaching of <i>bhakti</i>, loving devotion. It is why simple offerings are at the heart of <a href=\"{root}daily-puja/\">daily puja</a>."),
 ("17.15", "Words that are true and kind", "अनुद्वेगकरं वाक्यं सत्यं प्रियहितं च यत्।\nस्वाध्यायाभ्यसनं चैव वाङ्मयं तप उच्यते॥",
  "anudvega-karaṁ vākyaṁ satyaṁ priya-hitaṁ ca yat\nsvādhyāyābhyasanaṁ caiva vāṅ-mayaṁ tapa ucyate",
  "Speak words that don't upset people, that are true, pleasant and helpful, and keep up your studies. This is the discipline of speech.",
  "Before you speak, ask: Is it true? Is it kind? Is it helpful?",
  "The Gita calls this <i>tapas</i> of speech. <i>Tapas</i> means a discipline that makes you stronger, like training for your words."),
]

def gita():
    cards = []
    for ref, theme, sa, tr, mean, life, deep in GITA:
        anchor = "v" + ref.replace(".", "-").replace("–", "-")
        extra = f'<p class="small" style="margin-top:10px"><b>In real life:</b> {life}</p>' + deeper(f"<p>{deep}</p>")
        cards.append(f'<div id="{anchor}">{verse("Chapter " + ref.split(".")[0] + ", verse " + ref.split(".")[1] + " · " + theme, sa, tr, "<b>Meaning:</b> " + mean, extra)}</div>')
    toc = '<ul class="toc">' + "".join(f'<li><a href="#v{r.replace(".","-").replace("–","-")}">{r} {t}</a></li>' for r, t, *_ in GITA) + '</ul>'
    body = f'''<div class="clearfix">
<div class="float-fig" style="max-width:280px">{drawn("krishna", "Krishna, who speaks the Gita")}</div>
<p class="intro">The <b>Bhagavad Gita</b> <span class="dev">(भगवद्गीता)</span>, the “Song of God”, is one of the most loved books in Hinduism. It is a conversation between Prince <b>Arjuna</b> and <b>Krishna</b>, who is driving Arjuna's chariot.</p>
<p>It happens on the battlefield of <b>Kurukshetra</b>, just before a great war. Arjuna looks across at the other army and sees his cousins, his teachers and his old friends. He drops his bow and says, “I cannot fight.” Krishna then teaches him about duty, courage, the soul and love for God. By the end, Arjuna's mind is clear and he is ready to do what is right.</p>
<p>The Gita has 700 verses in 18 chapters, and it is part of the <a href="{{root}}stories/mahabharata/">Mahabharata</a>. Here are 12 verses that children and teenagers can use in everyday life. Each one has the Sanskrit words, how to say them, what they mean, and an example from real life.</p>
</div>
{toc}
{"".join(cards)}
{tryit("<p>Pick one verse a week. Write its meaning on a card and stick it on your mirror or desk. At the end of the week, talk with your family about when it helped you.</p>", "Try a verse a week")}
{families("<p>Some families recite a whole chapter of the Gita on special days, especially on <b>Gita Jayanti</b> in December, which celebrates the day Krishna spoke it. Others listen to a short verse each morning. All are good ways to keep it close.</p>")}'''
    return page("gita/", "Bhagavad Gita", M, body,
                lede="Twelve verses from the “Song of God”, with Sanskrit, simple meanings and everyday examples.",
                desc="Twelve Bhagavad Gita verses explained simply for children and teenagers.")

SYMBOLS = [
 ("om", "Om", "ॐ", art.om_plain, "Om is the most sacred sound and symbol in Hinduism. Hindus believe it is the sound of the universe, and the sound of Brahman itself. Most prayers and mantras begin and end with Om.",
  "You see it in temples, on puja items, on doors and on necklaces. People chant it slowly, “Aaa-uuu-mmm”, to calm the mind.",
  "Om is made of three sounds, A, U and M, followed by silence. The Mandukya Upanishad says these stand for waking, dreaming and deep sleep, and the silence stands for the pure Atman beyond them."),
 ("swastika", "Swastika", "स्वस्तिक", art.swastika, "The swastika is one of the oldest symbols of good luck in Hinduism. Its name comes from <i>su</i> (good) and <i>asti</i> (to be): “may all be well”. Its four arms point in four directions, a sign that goodness should reach everywhere.",
  "Hindus draw it in red kumkum on doorways, on the kalash, on new account books at Diwali and at the start of weddings.",
  "The four arms are sometimes linked to the four Vedas, the four goals of life or the four seasons. Jains and Buddhists also use it as a holy sign. The Hindu swastika is drawn upright, usually with four dots."),
 ("lotus", "Lotus", "कमल", lambda: art.lotus("sl"), "The lotus grows in muddy ponds, yet its flower rises above the water clean and beautiful. It reminds Hindus to stay pure and kind even when life around them is messy.",
  "Lakshmi sits on a pink lotus and Saraswati on a white one. Vishnu holds a lotus in one hand. It is also India's national flower.",
  "Water rolls off lotus leaves without wetting them. The Gita (5.10) uses this image for a person who acts without selfish attachment: they live in the world, but the world's troubles do not stick to them."),
 ("tilak", "Tilak", "तिलक", art.tilak, "A tilak is a mark worn on the forehead, between the eyebrows, after puja or for blessings. It reminds the wearer to think good thoughts and to remember God.",
  "Different groups wear different tilaks: a U-shape for devotees of Vishnu and Krishna, three lines of ash for devotees of Shiva, or a simple red dot of kumkum.",
  "The spot between the eyebrows is linked with the <i>ajna chakra</i>, sometimes called the “third eye” of wisdom. Applying a tilak is also a way of welcoming guests and blessing people before a journey or an exam."),
 ("kalash", "Kalash", "कलश", lambda: art.kalash("sk"), "A kalash is a pot filled with water, with mango leaves around its neck and a coconut on top. It stands for life, plenty and the presence of God.",
  "A kalash is placed at the start of most pujas, at weddings, house-warmings and Navratri.",
  "The water stands for the waters of creation, the leaves for life, and the coconut for the divine. The kalash is often worshipped as a form of the Goddess or of Ganesha."),
 ("diya", "Diya", "दीया", lambda: art.diya("sd"), "A diya is a small lamp, often made of clay, with a cotton wick in oil or ghee. Its light stands for knowledge and goodness chasing away darkness and ignorance.",
  "A diya is lit every day at the home mandir, waved during aarti, and placed in rows all over homes at Diwali.",
  "The prayer <i>Asato ma sad gamaya</i> asks, “Lead me from darkness to light”. Lighting a lamp acts out that prayer. See <a href=\"{root}daily-puja/#mantras\">the mantra</a>."),
 ("shankh", "Shankh (conch)", "शंख", lambda: art.conch("sc"), "The conch shell is blown like a trumpet at the start of puja and aarti. Its deep sound is believed to clear away negative energy and call everyone to prayer.",
  "Vishnu holds a conch in one hand. Many homes and temples blow a shankh at dawn and at dusk.",
  "In the Gita, Krishna and the Pandava brothers blow their conches before the battle; Krishna's conch is named Panchajanya. A conch with water inside is also used to bathe murtis."),
 ("tulsi", "Tulsi (holy basil)", "तुलसी", art.tulsi, "Tulsi is a sacred plant, a kind of basil, loved by Vishnu and Krishna. Many Hindu homes grow it in a special raised planter in the courtyard or on the balcony.",
  "People water it every morning, light a lamp beside it in the evening and walk around it. Tulsi leaves are added to food offered to Krishna.",
  "Tulsi has been used in Ayurveda, traditional Indian medicine, for centuries. In autumn, many families celebrate <i>Tulsi Vivah</i>, a pretend wedding of the tulsi plant to Krishna."),
 ("trishul", "Trishul (trident)", "त्रिशूल", art.trishul, "The trishul is Shiva's three-pointed spear. Its three points are often said to stand for creating, protecting and destroying, the three great jobs of God.",
  "You see it outside Shiva temples, often with a small damaru drum tied to it.",
  "The three points are also linked to the three <i>gunas</i>, the three qualities of nature: calm goodness (sattva), restless energy (rajas) and heaviness or dullness (tamas). Durga also carries a trishul."),
 ("rudraksha", "Rudraksha", "रुद्राक्ष", art.rudraksha, "Rudraksha beads are the dried seeds of a tree that grows in the foothills of the Himalayas. The name means “the eye of Rudra”, another name for Shiva. An old story says the first rudraksha trees grew from the tears of compassion Shiva shed after a long, deep meditation.",
  "Shiva is often shown wearing rudraksha around his neck and arms, and so are many sadhus and pandits. People use a <i>mala</i> of 108 beads to count prayers such as <i>Om Namah Shivaya</i>: one bead for each time they say it.",
  "Each bead has natural lines running from top to bottom, called <i>mukhi</i> or “faces”. Most beads have five; beads with one face are very rare. A mala usually has 108 beads plus one larger “guru” bead, which you don’t cross: when you reach it, you turn the mala around and go back. 108 is a sacred number in Hinduism."),
 ("ghanta", "Ghanta (bell)", "घंटा", lambda: art.bell("sb"), "Temple visitors ring a bell as they enter. Its clear sound is said to wake up the mind, drive away distracting thoughts and announce that you have come to meet God.",
  "Big bells hang at temple entrances; small hand bells are rung during aarti at home.",
  "Many temple bells have a small figure on the handle, often Garuda (Vishnu's eagle) or Nandi (Shiva's bull). Ringing the bell is one of the first steps of a <a href=\"{root}mandir/\">temple visit</a>."),
]

def symbols():
    cards = []
    for id_, name, dev, draw, what, where, deep in SYMBOLS:
        svg = draw().replace("<svg ", '<svg class="sym" ', 1)
        cards.append(f'''<div class="card sym-card" id="{id_}"><div class="sym-art">{svg}</div>
<h3>{name} <span class="dev">{dev}</span></h3><p>{what}</p><p class="small"><b>Where you'll see it:</b> {where}</p>{deeper(f"<p>{deep}</p>")}</div>''')
    body = f'''<style>.sym-art{{display:grid;place-items:center;height:130px;background:var(--paper-2);border-radius:14px;margin-bottom:12px}}.sym-art svg{{max-height:110px;width:auto}}</style>
<p class="intro">Symbols are pictures that hold big ideas. You'll see these eleven everywhere: in temples, at home, at weddings and at festivals.</p>
<div class="grid">{"".join(cards)}</div>
{tryit("<p>Go on a symbol hunt around your home or the next temple you visit. How many of these eleven can you spot? Draw the ones you find.</p>", "Symbol hunt")}'''
    return page("symbols/", "Symbols", "Day to Day Life", body, emblem=lambda: art.om(),
                lede="Om, the swastika, the lotus, the tilak, the rudraksha and more: what they mean and where you'll find them.",
                desc="Eleven Hindu symbols explained for children, from Om and the lotus to the rudraksha mala.")

def build():
    return [big_ideas(), sacred_texts(), gita(), symbols()]
