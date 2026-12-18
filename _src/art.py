"""Hand-drawn SVG artwork used across the site (emblems, symbols, characters).
All drawings are original. Keep viewBoxes stable: pages size them with CSS."""
import math

def _defs(id_, stops, kind="linear", x2="0", y2="1"):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    if kind == "radial":
        return f'<radialGradient id="{id_}">{s}</radialGradient>'
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'

def diya(uid="d", label="A clay diya lamp with a flame"):
    return f'''<svg viewBox="0 0 120 120" role="img" aria-label="{label}"><defs>
{_defs(uid+"g", [(0,"#fff6b0"),(.45,"#ffd23f"),(1,"rgba(255,170,40,0)")], "radial")}
{_defs(uid+"f", [(0,"#fff3a6"),(.6,"#ffb627"),(1,"#f26a1b")])}
{_defs(uid+"b", [(0,"#e0783c"),(1,"#9a3a12")])}</defs>
<circle cx="60" cy="40" r="30" fill="url(#{uid}g)"/>
<path d="M60 12 C71 30 73 44 60 56 C47 44 49 30 60 12Z" fill="url(#{uid}f)"/>
<path d="M60 30 C65 39 65 46 60 52 C55 46 55 39 60 30Z" fill="#fff8d0"/>
<path d="M60 55 L61 64" stroke="#3b2414" stroke-width="2.4" stroke-linecap="round"/>
<path d="M14 64 Q60 56 106 64 L112 60 Q110 70 102 72 Q94 94 60 97 Q26 94 18 72 Q14 70 14 64Z" fill="url(#{uid}b)"/>
<ellipse cx="60" cy="64" rx="44" ry="7" fill="#f09a5c"/>
<ellipse cx="60" cy="65" rx="36" ry="4.5" fill="#7a2c0c" opacity=".55"/>
<g fill="#ffcf6b">{''.join(f'<circle cx="{30+i*10}" cy="{80+ (3 if i%2 else 0)}" r="2.2"/>' for i in range(7))}</g>
<path d="M40 88 Q60 93 80 88" stroke="#ffcf6b" stroke-width="1.6" fill="none"/>
<ellipse cx="60" cy="102" rx="24" ry="5" fill="#6e2a0e"/>
</svg>'''

def lotus(uid="l", label="A pink lotus flower"):
    return f'''<svg viewBox="0 0 120 100" role="img" aria-label="{label}"><defs>
{_defs(uid+"p", [(0,"#ffd1dc"),(1,"#d94f7a")])}
{_defs(uid+"q", [(0,"#ffe3ea"),(1,"#e86b92")])}</defs>
<ellipse cx="60" cy="86" rx="46" ry="8" fill="#3f7d3a"/>
<ellipse cx="60" cy="84" rx="38" ry="5" fill="#5e9e4f"/>
<path d="M60 80 C36 84 14 74 6 58 C28 54 46 62 60 80Z" fill="url(#{uid}p)"/>
<path d="M60 80 C84 84 106 74 114 58 C92 54 74 62 60 80Z" fill="url(#{uid}p)"/>
<path d="M60 80 C40 74 26 56 24 34 C42 42 54 56 60 80Z" fill="url(#{uid}q)"/>
<path d="M60 80 C80 74 94 56 96 34 C78 42 66 56 60 80Z" fill="url(#{uid}q)"/>
<path d="M60 80 C46 64 46 32 60 10 C74 32 74 64 60 80Z" fill="url(#{uid}p)"/>
<path d="M60 76 C54 60 54 36 60 20" stroke="#fff" stroke-opacity=".5" stroke-width="1.5" fill="none"/>
</svg>'''

def temple(uid="t", label="A North Indian temple with a tall curved tower"):
    ribs = "".join(f'<path d="M{40+i*0.9:.1f} {92-i*8} Q60 {88-i*8} {80-i*0.9:.1f} {92-i*8}" stroke="#b97a35" stroke-width="1.4" fill="none"/>' for i in range(1,8))
    return f'''<svg viewBox="0 0 120 120" role="img" aria-label="{label}"><defs>
{_defs(uid+"s", [(0,"#f6cf8e"),(1,"#d89a4f")], x2="1", y2="0")}</defs>
<path d="M66 6 L66 24" stroke="#5b3a1c" stroke-width="1.6"/>
<path d="M66 6 L84 11 L66 16Z" fill="#f28c28"/>
<path d="M60 18 c-3 0 -4 4 -2 6 h4 c2 -2 1 -6 -2 -6Z" fill="#ffb627"/>
<ellipse cx="60" cy="26" rx="9" ry="3.4" fill="#c98e45"/>
<path d="M38 96 L38 64 C38 46 48 32 60 26 C72 32 82 46 82 64 L82 96Z" fill="url(#{uid}s)"/>
{ribs}
<path d="M60 28 L60 96" stroke="#c98e45" stroke-width="1.2" opacity=".7"/>
<path d="M14 96 L14 76 Q24 64 36 76 L36 96Z" fill="#e9b46c"/>
<ellipse cx="25" cy="66" rx="5" ry="2" fill="#c98e45"/>
<rect x="52" y="78" width="16" height="18" rx="8" fill="#55121c"/>
<rect x="18" y="84" width="14" height="12" rx="6" fill="#55121c" opacity=".85"/>
<rect x="8" y="96" width="104" height="8" rx="2" fill="#b97a35"/>
<rect x="2" y="104" width="116" height="8" rx="2" fill="#94602a"/>
</svg>'''

def conch(uid="c", label="A shankh, the sacred conch shell"):
    """A dakshinavarti shankh: spire at the top left, a gold band, the pink mouth on the right."""
    return f'''<svg viewBox="0 0 120 120" role="img" aria-label="{label}"><defs>
{_defs(uid+"w", [(0,"#fffdf6"),(.6,"#f6ead2"),(1,"#dcc39a")], x2="1", y2="1")}
{_defs(uid+"k", [(0,"#ffd9c9"),(1,"#e98b6f")])}
{_defs(uid+"g", [(0,"#ffe9a3"),(.5,"#f2c14e"),(1,"#b9861f")])}</defs>
<g transform="rotate(-34 60 60) translate(60 61) scale(.9) translate(-60 -61)">
<path d="M60 4 C62.5 8 64.5 12 66 16 C69.5 16.5 71.5 19 71 22 C75 23 77.5 26 77 30 C80 31 81 33 79 36 L41 36 C39 33 40 31 43 30 C42.5 26 45 23 49 22 C48.5 19 50.5 16.5 54 16 C55.5 12 57.5 8 60 4Z" fill="url(#{uid}w)" stroke="#b8975f" stroke-width="1.6" stroke-linejoin="round"/>
<path d="M54 16 Q60 19 66 16 M49 22 Q60 26.5 71 22 M43 30 Q60 35 77 30" fill="none" stroke="#b8975f" stroke-width="1.5" stroke-linecap="round"/>
<path d="M41 36 C26 44 21 62 26 78 C30 92 42 104 55 117 C66 104 80 90 86 73 C92 56 90 42 79 36Z" fill="url(#{uid}w)" stroke="#b8975f" stroke-width="1.6" stroke-linejoin="round"/>
<path d="M78 40 C87 50 89 64 83 78 C77 90 68 101 58 110 C62 96 67 83 69 70 C71 58 71 48 78 40Z" fill="url(#{uid}k)"/>
<path d="M72 54 Q78 58 81 64 M70 68 Q76 72 78 78 M66 82 Q71 86 73 91" fill="none" stroke="#c96a52" stroke-width="1.3" stroke-linecap="round" opacity=".7"/>
<path d="M31 53 Q46 59 62 54 M28 68 Q44 75 63 69 M32 84 Q45 91 60 86 M41 99 Q49 104 57 101" fill="none" stroke="#cdb184" stroke-width="1.7" stroke-linecap="round"/>
<path d="M41 36 L79 36 L81 42 Q60 47.5 39 42Z" fill="url(#{uid}g)" stroke="#8a6a12" stroke-width="1.2"/>
<g fill="#d9381e"><circle cx="49" cy="41" r="1.6"/><circle cx="60" cy="42.6" r="1.6"/><circle cx="71" cy="41" r="1.6"/></g>
<path d="M45 60 V76" stroke="#d9381e" stroke-width="3.2" stroke-linecap="round"/><circle cx="45" cy="55" r="2.4" fill="#d9381e"/>
</g></svg>'''


def god_picture(uid="gp", god="ganesha", label="A framed picture of Ganesha with a marigold garland"):
    """A home-mandir picture: the site's own drawing of a god in a gold frame, garlanded, on a shelf."""
    beads = "".join(f'<circle cx="{x}" cy="{y}" r="3.3" fill="{"#ff9f1c" if i % 2 else "#ffc233"}"/>'
                    for i, (x, y) in enumerate([(32, 14 + k * 7.2) for k in range(8)] + [(88, 14 + k * 7.2) for k in range(8)]
                                               + [(32 + k * 7, 10) for k in range(1, 8)]))
    return f'''<svg viewBox="0 0 120 100" role="img" aria-label="{label}"><defs>
{_defs(uid+"g", [(0,"#ffe9a3"),(.5,"#f2c14e"),(1,"#b9861f")], x2="1", y2="1")}</defs>
<rect x="14" y="80" width="92" height="8" rx="2" fill="#8a4a1c"/><rect x="14" y="80" width="92" height="2.5" rx="1" fill="#b8692c"/>
<rect x="32" y="10" width="56" height="70" rx="3" fill="url(#{uid}g)" stroke="#8a6a12" stroke-width="1.6"/>
<rect x="37" y="15" width="46" height="60" fill="#7a1f2b"/>
<image href="{{root}}assets/gods/{god}.svg" x="37" y="15" width="46" height="60" preserveAspectRatio="xMidYMid meet"/>
<rect x="37" y="15" width="46" height="60" fill="none" stroke="#8a6a12" stroke-width="1"/>
{beads}
<path d="M29 70 l3 9 l3 -9 M85 70 l3 9 l3 -9" fill="#ff7b00"/>
</svg>'''


def puja_thali(uid="pt", label="A brass puja thali with a diya, kumkum, rice, flowers and incense"):
    """A round brass plate set for puja, built from the Pandit-ji game's item drawings."""
    import ritual_art as R
    def put(key, x, y, size):
        return f'<svg x="{x-size/2:.0f}" y="{y-size/2:.0f}" width="{size}" height="{size}" viewBox="0 0 60 60" overflow="visible">{R.ICONS[key]}</svg>'
    return f'''<svg viewBox="0 0 140 100" role="img" aria-label="{label}"><defs>
<radialGradient id="{uid}p" cx=".5" cy=".38" r=".65"><stop offset="0" stop-color="#fbe39a"/><stop offset=".7" stop-color="#e2b444"/><stop offset="1" stop-color="#b98a1e"/></radialGradient></defs>
<ellipse cx="70" cy="74" rx="64" ry="22" fill="#8a6a12"/>
<ellipse cx="70" cy="70" rx="64" ry="22" fill="url(#{uid}p)" stroke="#8a6a12" stroke-width="1.8"/>
<ellipse cx="70" cy="70" rx="52" ry="16" fill="none" stroke="#a7821e" stroke-width="1.3" stroke-dasharray="2.5 4"/>
<path d="M44 60 L52 24" stroke="#5a3a1a" stroke-width="2" stroke-linecap="round"/>
<circle cx="52" cy="24" r="1.8" fill="#ff5a1f"/>
<path d="M52 21 C48 15 56 12 52 6 M53 21 C58 16 53 11 57 6" fill="none" stroke="#b9b2c6" stroke-width="1.4" stroke-linecap="round" opacity=".85"/>
{put("roli", 32, 63, 36)}
{put("akshat", 108, 63, 36)}
{put("diya", 71, 55, 48)}
<path d="M91 40 C96.5 48 96.5 53.5 92 57 C87.5 53.5 87.5 48 91 40Z" fill="#ff9d1c"/><path d="M91.5 47 C93.7 50.5 93.7 53.5 91.5 55.2 C89.3 53.5 89.3 50.5 91.5 47Z" fill="#fff1a6"/>
{put("flowers", 70, 81, 34)}
</svg>'''


def scroll(uid="s", label="A bundle of palm-leaf manuscripts"):
    leaves = "".join(f'<rect x="12" y="{34+i*7}" width="116" height="6" rx="3" fill="{c}"/>' for i, c in enumerate(["#f7e3b5","#f1d79f","#f7e3b5","#efd295"]))
    text = "".join(f'<path d="M24 {37+i*7} h{30+((i*13)%22)} M{62+((i*7)%10)} {37+i*7} h{26+((i*5)%16)} M{98} {37+i*7} h16" stroke="#7a4a1c" stroke-width="1" stroke-dasharray="3 2"/>' for i in range(4))
    return f'''<svg viewBox="0 0 140 90" role="img" aria-label="{label}">
<rect x="6" y="24" width="128" height="9" rx="3" fill="#7a3b16"/>
{leaves}{text}
<rect x="6" y="62" width="128" height="9" rx="3" fill="#7a3b16"/>
<path d="M40 24 V72 M100 24 V72" stroke="#d9381e" stroke-width="2.2"/>
<circle cx="40" cy="22" r="4" fill="#d9381e"/><circle cx="100" cy="22" r="4" fill="#d9381e"/>
<path d="M40 22 C30 12 22 14 20 8 M100 22 C110 12 118 14 120 8" stroke="#d9381e" stroke-width="2" fill="none"/>
</svg>'''

def om(label="The sacred sound Om"):
    return f'''<svg viewBox="0 0 120 120" role="img" aria-label="{label}">
<circle cx="60" cy="60" r="56" fill="#ffb627"/><circle cx="60" cy="60" r="48" fill="#7a1f2b"/>
<text x="60" y="84" text-anchor="middle" font-family="Tiro Devanagari Sanskrit, Noto Serif Devanagari, serif" font-size="70" fill="#ffd77a">ॐ</text>
</svg>'''

def om_plain(label="The symbol Om"):
    return f'''<svg viewBox="0 0 120 120" role="img" aria-label="{label}">
<text x="60" y="92" text-anchor="middle" font-family="Tiro Devanagari Sanskrit, Noto Serif Devanagari, serif" font-size="96" fill="#d9381e">ॐ</text>
</svg>'''

def swastika(label="The swastika, a sign of good fortune, with four dots"):
    return f'''<svg viewBox="0 0 100 100" role="img" aria-label="{label}"><g fill="#d9381e">
<rect x="45" y="15" width="10" height="70"/><rect x="15" y="45" width="70" height="10"/>
<rect x="45" y="15" width="40" height="10"/><rect x="75" y="45" width="10" height="40"/>
<rect x="15" y="75" width="40" height="10"/><rect x="15" y="15" width="10" height="40"/>
<circle cx="68" cy="34" r="5.5"/><circle cx="66" cy="68" r="5.5"/><circle cx="34" cy="66" r="5.5"/><circle cx="32" cy="32" r="5.5"/></g></svg>'''

def tilak(label="Three kinds of tilak marks on foreheads"):
    def face(x, inner):
        return f'<g transform="translate({x} 0)"><rect x="0" y="14" width="36" height="58" rx="18" fill="#c98b5e"/><path d="M4 60 Q18 66 32 60" stroke="#8a5534" stroke-width="2" fill="none"/>{inner}</g>'
    v = '<path d="M11 22 V46 Q18 54 25 46 V22" stroke="#f6e7b0" stroke-width="3.4" fill="none" stroke-linecap="round"/><path d="M18 26 V46" stroke="#d9381e" stroke-width="3" stroke-linecap="round"/>'
    s = '<path d="M7 30 H29 M7 37 H29 M7 44 H29" stroke="#f4efe6" stroke-width="3" stroke-linecap="round"/><circle cx="18" cy="37" r="3.2" fill="#d9381e"/>'
    b = '<circle cx="18" cy="38" r="5" fill="#d9381e"/><path d="M18 26 V32" stroke="#ffb627" stroke-width="2.4" stroke-linecap="round"/>'
    return f'<svg viewBox="0 0 132 80" role="img" aria-label="{label}">{face(4, v)}{face(48, s)}{face(92, b)}</svg>'

def kalash(uid="k", label="A kalash pot with mango leaves and a coconut"):
    leaves = "".join(f'<path d="M50 40 Q{50+dx*0.5:.0f} {40-dy*0.5:.0f} {50+dx} {40-dy} Q{50+dx*0.7:.0f} {40-dy*0.2:.0f} 50 40Z" fill="{c}"/>'
                     for dx, dy, c in [(-30,10,"#3f7d3a"),(-22,22,"#5e9e4f"),(0,26,"#3f7d3a"),(22,22,"#5e9e4f"),(30,10,"#3f7d3a")])
    return f'''<svg viewBox="0 0 100 120" role="img" aria-label="{label}"><defs>
{_defs(uid+"c", [(0,"#f0a35a"),(1,"#b4561d")], x2="1", y2="0")}</defs>
{leaves}
<circle cx="50" cy="30" r="13" fill="#8a5a2b"/><path d="M42 24 Q50 14 58 24" stroke="#b78550" stroke-width="2" fill="none"/>
<path d="M36 44 H64 L60 54 Q86 62 84 86 Q82 108 50 110 Q18 108 16 86 Q14 62 40 54Z" fill="url(#{uid}c)"/>
<rect x="34" y="42" width="32" height="5" rx="2" fill="#d98a42"/>
<path d="M38 54 Q50 58 62 54" stroke="#d9381e" stroke-width="3" fill="none"/>
<path d="M22 80 Q50 88 78 80" stroke="#ffd77a" stroke-width="2" fill="none"/>
<text x="50" y="99" text-anchor="middle" font-size="16" fill="#ffd77a" font-family="Tiro Devanagari Sanskrit, serif">ॐ</text>
</svg>'''

def tulsi(label="A tulsi plant growing in a decorated planter"):
    leaves = []
    for stem_x, top in [(50, 18), (38, 30), (62, 28), (30, 44), (70, 42)]:
        leaves.append(f'<path d="M50 64 Q{(50+stem_x)/2:.0f} {top+20} {stem_x} {top}" stroke="#2f6a2c" stroke-width="2" fill="none"/>')
        for k in range(4):
            t = 0.25 + k * 0.2
            lx = 50 + (stem_x - 50) * t
            ly = 64 + (top - 64) * t
            for side in (-1, 1):
                leaves.append(f'<ellipse cx="{lx+side*4:.1f}" cy="{ly:.1f}" rx="4.4" ry="2.4" transform="rotate({side*30} {lx+side*4:.1f} {ly:.1f})" fill="#4f9a45"/>')
        leaves.append(f'<path d="M{stem_x} {top} v-7" stroke="#7b4a8f" stroke-width="3" stroke-linecap="round"/>')
    return f'''<svg viewBox="0 0 100 120" role="img" aria-label="{label}">{''.join(leaves)}
<path d="M24 64 H76 L72 112 H28Z" fill="#e9b46c"/><rect x="20" y="60" width="60" height="8" rx="2" fill="#c98e45"/>
<path d="M36 78 h28 M36 96 h28" stroke="#d9381e" stroke-width="2.4"/>
<circle cx="50" cy="87" r="5" fill="#d9381e"/><circle cx="50" cy="87" r="2" fill="#ffb627"/>
</svg>'''

def trishul(label="Shiva's trident with a small drum"):
    return f'''<svg viewBox="0 0 80 140" role="img" aria-label="{label}"><g fill="#8d99a6" stroke="#5f6b78" stroke-width="1.4">
<path d="M40 4 L46 30 L42 52 H38 L34 30Z"/>
<path d="M38 52 C24 50 14 38 14 18 C20 28 26 34 36 38Z"/><path d="M42 52 C56 50 66 38 66 18 C60 28 54 34 44 38Z"/>
<rect x="30" y="50" width="20" height="6" rx="2"/></g>
<rect x="37" y="56" width="6" height="80" rx="3" fill="#7a4a1c"/>
<path d="M26 70 L54 70 L44 80 L54 90 L26 90 L36 80Z" fill="#c98e45" stroke="#7a4a1c" stroke-width="1.4"/>
<path d="M54 72 C64 76 66 86 60 94" stroke="#d9381e" stroke-width="2.4" fill="none"/>
</svg>'''

def bell(uid="b", label="A brass temple bell"):
    return f'''<svg viewBox="0 0 100 120" role="img" aria-label="{label}"><defs>
{_defs(uid+"g", [(0,"#ffe08a"),(.5,"#d4a23a"),(1,"#9c6d14")], x2="1", y2="0")}</defs>
<path d="M50 4 C44 10 44 18 50 22 C56 18 56 10 50 4Z" fill="url(#{uid}g)"/>
<rect x="44" y="22" width="12" height="10" rx="3" fill="url(#{uid}g)"/>
<path d="M28 92 Q26 46 50 32 Q74 46 72 92Z" fill="url(#{uid}g)"/>
<rect x="20" y="90" width="60" height="9" rx="4" fill="#b88528"/>
<path d="M34 60 Q50 66 66 60" stroke="#fff3c0" stroke-width="2" fill="none" opacity=".7"/>
<circle cx="50" cy="108" r="7" fill="#9c6d14"/>
</svg>'''

def pandit(label="Pandit-ji, a smiling priest with a tilak and glasses"):
    beads = "".join(f'<circle cx="{80+46*math.cos(a):.1f}" cy="{120+30*math.sin(a):.1f}" r="3.4" fill="#7a3b16"/>' for a in [math.pi*(0.12+0.076*i) for i in range(11)])
    return f'''<svg viewBox="0 0 160 180" role="img" aria-label="{label}">
<circle cx="80" cy="84" r="76" fill="#ffe2a6"/>
<path d="M18 180 C20 132 46 112 80 112 C114 112 140 132 142 180Z" fill="#f28c28"/>
<path d="M46 124 C60 150 64 166 62 180 L42 180 C40 156 38 140 46 124Z" fill="#ffb627"/>
<path d="M80 112 L80 180" stroke="#e07a14" stroke-width="2"/>
{beads}
<rect x="70" y="96" width="20" height="20" rx="8" fill="#c98b5e"/>
<ellipse cx="80" cy="70" rx="34" ry="38" fill="#c98b5e"/>
<ellipse cx="46" cy="74" rx="6" ry="9" fill="#b97b50"/><ellipse cx="114" cy="74" rx="6" ry="9" fill="#b97b50"/>
<path d="M48 56 C44 70 46 80 48 86 C44 80 40 66 46 54Z" fill="#eeeeee"/><path d="M112 56 C116 70 114 80 112 86 C116 80 120 66 114 54Z" fill="#eeeeee"/>
<path d="M80 32 C86 26 88 20 84 14 C90 18 92 26 86 32Z" fill="#3b2a22"/>
<path d="M70 34 V58 Q80 66 90 58 V34" stroke="#f6e7b0" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M80 38 V58" stroke="#d9381e" stroke-width="3.4" stroke-linecap="round"/>
<path d="M58 62 Q64 58 70 62 M90 62 Q96 58 102 62" stroke="#f2f2f2" stroke-width="3" fill="none" stroke-linecap="round"/>
<circle cx="64" cy="72" r="10" fill="none" stroke="#3b2a22" stroke-width="2.4"/><circle cx="96" cy="72" r="10" fill="none" stroke="#3b2a22" stroke-width="2.4"/>
<path d="M74 72 H86" stroke="#3b2a22" stroke-width="2.4"/>
<path d="M59 73 Q64 68 69 73 M91 73 Q96 68 101 73" stroke="#3b2a22" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<path d="M80 74 Q76 84 80 86" stroke="#9b6440" stroke-width="2" fill="none"/>
<path d="M62 92 C70 86 76 88 80 90 C84 88 90 86 98 92 C92 94 86 92 80 93 C74 92 68 94 62 92Z" fill="#f2f2f2"/>
<path d="M70 98 Q80 106 90 98" stroke="#7a2c0c" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<circle cx="58" cy="86" r="4" fill="#e08b7a" opacity=".5"/><circle cx="102" cy="86" r="4" fill="#e08b7a" opacity=".5"/>
</svg>'''

def magnifier(label="A detective's magnifying glass over a lotus"):
    return f'''<svg viewBox="0 0 120 120" role="img" aria-label="{label}">
<circle cx="50" cy="50" r="34" fill="#e2f1f0" stroke="#0b4f5c" stroke-width="8"/>
<path d="M50 70 C40 60 40 40 50 28 C60 40 60 60 50 70Z" fill="#e86b92"/>
<path d="M50 70 C36 68 28 58 26 48 C38 50 46 58 50 70Z M50 70 C64 68 72 58 74 48 C62 50 54 58 50 70Z" fill="#ffb3c6"/>
<path d="M75 75 L106 106" stroke="#7a1f2b" stroke-width="12" stroke-linecap="round"/>
</svg>'''

def toran_tile():
    """One 240x64 swag of a marigold-and-mango-leaf garland; tiles horizontally."""
    pts = []
    n = 13
    for i in range(n):
        t = i / (n - 1)
        x = t * 240
        y = 8 + 22 * math.sin(math.pi * t)
        pts.append((x, y))
    rope = "M0 8 Q120 52 240 8"
    flowers = []
    for i, (x, y) in enumerate(pts):
        r = 7.2
        col = "#ffb627" if i % 2 == 0 else "#f28c28"
        inner = "#f28c28" if i % 2 == 0 else "#d9381e"
        petals = "".join(f'<circle cx="{x+r*0.6*math.cos(a):.1f}" cy="{y+r*0.6*math.sin(a):.1f}" r="{r*0.55:.1f}" fill="{col}"/>' for a in [k*math.pi/4 for k in range(8)])
        flowers.append(petals + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*0.45:.1f}" fill="{inner}"/>')
    leaves = []
    for x in (40, 80, 120, 160, 200):
        t = x / 240
        y = 8 + 22 * math.sin(math.pi * t)
        leaves.append(f'<path d="M{x} {y+6} Q{x-7} {y+22} {x} {y+32} Q{x+7} {y+22} {x} {y+6}Z" fill="#3f7d3a"/><path d="M{x} {y+8} V{y+30}" stroke="#7fb36a" stroke-width="1"/>')
    hang = []
    for x in (0, 240):
        hang.append(f'<path d="M{x} 8 V44" stroke="#ffb627" stroke-width="3"/><circle cx="{x}" cy="48" r="6" fill="#f28c28"/><circle cx="{x}" cy="58" r="4" fill="#ffb627"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 64" width="240" height="64">
<path d="{rope}" stroke="#7a4a1c" stroke-width="2" fill="none"/>
{''.join(leaves)}{''.join(flowers)}{''.join(hang)}
</svg>'''

def lotus_mark():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 32"><g fill="#d9381e">
<path d="M20 28 C14 22 14 10 20 2 C26 10 26 22 20 28Z"/>
<path d="M20 28 C12 26 6 20 5 12 C12 14 18 20 20 28Z" opacity=".8"/>
<path d="M20 28 C28 26 34 20 35 12 C28 14 22 20 20 28Z" opacity=".8"/>
<path d="M20 29 C10 31 3 27 0 22 C8 21 15 24 20 29Z M20 29 C30 31 37 27 40 22 C32 21 25 24 20 29Z" fill="#f28c28"/></g></svg>'''

def favicon():
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">' + diya("fv", "Diya").split(">", 1)[1]


def rudraksha(label="A rudraksha mala: a loop of brown rudraksha beads with one large bead in front"):
    import math
    beads = []
    for k in range(26):
        a = math.pi / 2 + (k + 0.5) * 2 * math.pi / 27
        x, y = 60 + 38 * math.cos(a), 54 + 36 * math.sin(a)
        if y > 82 and abs(x - 60) < 14:
            continue
        beads.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.2" fill="#8a4a26" stroke="#5a2e14" stroke-width="1"/>'
                     f'<path d="M{x-3:.1f} {y:.1f} q3 -2 6 0" stroke="#5a2e14" stroke-width=".8" fill="none"/>'
                     f'<circle cx="{x-1.6:.1f}" cy="{y-1.8:.1f}" r="1.3" fill="#c98058" opacity=".8"/>')
    bumps = "".join(f'<circle cx="{60+r*math.cos(t):.1f}" cy="{96+r*math.sin(t):.1f}" r="1.3" fill="#a5602f"/>' for r in (6, 11) for t in [k * 0.9 for k in range(8)])
    furrows = "".join(f'<path d="M{60+dx*0.35:.1f} 81 Q{60+dx:.1f} 96 {60+dx*0.35:.1f} 111" stroke="#4a240e" stroke-width="1.6" fill="none"/>' for dx in (-12, -5, 0, 5, 12))
    return (f'<svg viewBox="0 0 120 124" role="img" aria-label="{label}">'
            '<path d="M60 18 C30 18 18 40 22 62 C26 82 44 90 60 90 C76 90 94 82 98 62 C102 40 90 18 60 18Z" fill="none" stroke="#d9381e" stroke-width="1.4"/>'
            + "".join(beads) +
            '<path d="M54 110 L50 122 M58 111 L57 123 M62 111 L63 123 M66 110 L70 122" stroke="#d9381e" stroke-width="2.4" stroke-linecap="round"/>'
            '<circle cx="60" cy="96" r="16" fill="#8a4a26" stroke="#4a240e" stroke-width="1.6"/>' + bumps + furrows +
            '<ellipse cx="54" cy="89" rx="5" ry="3" fill="#c98058" opacity=".55"/>'
            '<rect x="56" y="76" width="8" height="5" rx="1.5" fill="#e0a92b"/></svg>')
