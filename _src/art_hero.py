"""The home page banner: dusk on the Ganga at Varanasi, with stars, temple spires, floating diyas
and a slowly turning golden mandala around a glowing Om. All shapes are original SVG; motion is CSS
(see .home-hero in assets/style.css) and switches off for people who prefer reduced motion."""
import math, random

random.seed(108)
W, H = 1440, 520

def _stars():
    out = []
    for k in range(110):
        x, y = random.uniform(10, W - 10), random.uniform(8, 560)
        if 1240 < x < 1400 and 80 < y < 230:
            continue
        r = random.choice((0.9, 1.1, 1.3, 1.6, 2.1))
        out.append(f'<circle class="tw" cx="{x:.0f}" cy="{y:.0f}" r="{r}" style="animation-delay:{random.uniform(0, 5):.1f}s"/>')
    # a few four-point sparkle stars
    for x, y, s in [(260, 40, 7), (640, 30, 6), (880, 110, 8), (1390, 300, 6), (1180, 420, 5), (1020, 36, 6), (90, 330, 6)]:
        out.append(f'<path class="tw" style="animation-delay:{random.uniform(0, 4):.1f}s" d="M{x} {y-s} Q{x+1.2} {y-1.2} {x+s} {y} Q{x+1.2} {y+1.2} {x} {y+s} Q{x-1.2} {y+1.2} {x-s} {y} Q{x-1.2} {y-1.2} {x} {y-s}Z"/>')
    return '<g fill="#fff6d8">' + "".join(out) + "</g>"

def _shikhara(x, base, w, h, flag=True):
    """A North Indian temple spire: curved tower, amalaka disc, kalash and a little flag."""
    top = base - h
    d = (f"M{x-w/2:.0f} {base} C{x-w/2:.0f} {base-h*0.55:.0f} {x-w*0.2:.0f} {top+h*0.12:.0f} {x-w*0.08:.0f} {top+4:.0f} "
         f"L{x+w*0.08:.0f} {top+4:.0f} C{x+w*0.2:.0f} {top+h*0.12:.0f} {x+w/2:.0f} {base-h*0.55:.0f} {x+w/2:.0f} {base}Z")
    s = f'<path d="{d}"/><ellipse cx="{x}" cy="{top+2}" rx="{w*0.16:.1f}" ry="4"/><path d="M{x-3} {top-1} Q{x} {top-14} {x+3} {top-1}Z"/>'
    if flag:
        s += f'<path d="M{x} {top-10} V{top-30}" stroke="#1b1030" stroke-width="1.6"/><path class="flag" d="M{x} {top-30} L{x+16} {top-25} L{x} {top-20}Z" fill="#f28c28"/>'
    return s

def _dome(x, base, w, h):
    return f'<path d="M{x-w/2} {base} Q{x-w/2} {base-h} {x} {base-h-6} Q{x+w/2} {base-h} {x+w/2} {base}Z"/><path d="M{x} {base-h-6} V{base-h-14}" stroke="#1b1030" stroke-width="2"/>'

def _skyline():
    """Ghats and temples along the river bank, darker in front, lighter behind for depth."""
    back = ['<g fill="#3a1e4f" opacity=".85">']
    for x, w, h in [(120, 54, 96), (330, 46, 78), (560, 60, 108), (760, 42, 74), (980, 56, 100), (1210, 50, 88), (1380, 46, 80)]:
        back.append(_shikhara(x, 400, w, h, flag=False))
    back.append('<rect x="0" y="372" width="1440" height="30"/></g>')
    front = ['<g fill="#1b1030">']
    blocks = [(0, 360, 90), (90, 380, 70), (240, 368, 110), (430, 384, 90), (650, 372, 120), (860, 386, 80), (1040, 366, 120), (1280, 380, 160)]
    for x, y, w in blocks:
        front.append(f'<rect x="{x}" y="{y}" width="{w}" height="{420-y}"/>')
        for k in range(int(w // 26)):  # little lit windows
            front.append(f'<rect class="win" x="{x+8+k*26}" y="{y+12}" width="7" height="10" rx="3" fill="#ffb84d" style="animation-delay:{random.uniform(0,6):.1f}s"/>')
    for x, w, h in [(60, 50, 118), (300, 62, 140), (500, 40, 92), (700, 70, 150), (920, 46, 100), (1110, 64, 136), (1330, 52, 112)]:
        front.append(_shikhara(x, 392, w, h))
    for x, w, h in [(190, 46, 30), (610, 40, 26), (1010, 44, 28), (1250, 40, 24)]:
        front.append(_dome(x, 372, w, h))
    # ghat steps down to the water
    for k in range(4):
        front.append(f'<rect x="0" y="{406+k*4}" width="1440" height="4" fill="{["#24143c","#2b1846","#331c50","#3b205a"][k]}"/>')
    front.append("</g>")
    return "".join(back) + "".join(front)

def _river():
    shimmer = "".join(f'<path class="shim" d="M{x} {y} h{w}" stroke="#ffcf8a" stroke-width="2" stroke-linecap="round" opacity=".5" style="animation-delay:{random.uniform(0,4):.1f}s"/>'
                      for x, y, w in [(140, 446, 60), (420, 462, 90), (700, 440, 70), (980, 470, 110), (1240, 452, 70), (300, 492, 80), (860, 500, 60), (1120, 488, 90), (60, 476, 50)])
    return (f'<rect x="0" y="420" width="{W}" height="{H-420}" fill="url(#hh-river)"/>'
            '<ellipse cx="720" cy="424" rx="700" ry="10" fill="#ff9a4d" opacity=".35"/>' + shimmer)

def _diya(x, y, s=1.0, delay=0.0):
    return (f'<g class="diya" style="animation-delay:{delay:.1f}s"><g transform="translate({x} {y}) scale({s})">'
            '<ellipse cx="0" cy="16" rx="26" ry="5" fill="#ffb347" opacity=".35"/>'
            '<circle cx="0" cy="-12" r="22" fill="url(#hh-glow)"/>'
            '<path d="M-20 0 Q-16 10 0 10 Q16 10 20 0 Q8 4 0 4 Q-8 4 -20 0Z" fill="#3f7d3a"/>'
            '<path d="M-12 1 Q-10 7 0 7 Q10 7 12 1 Q0 4 -12 1Z" fill="#c8742a"/>'
            '<g class="flame"><path d="M0 -16 C5 -8 5 -2 0 2 C-5 -2 -5 -8 0 -16Z" fill="#ffd23f"/><path d="M0 -10 C2 -6 2 -2 0 0 C-2 -2 -2 -6 0 -10Z" fill="#fff6c8"/></g>'
            '</g></g>')

def _embers():
    return "".join(f'<circle class="ember" cx="{x}" cy="{y}" r="{r}" fill="#ffd27a" style="animation-delay:{d:.1f}s;animation-duration:{t:.1f}s"/>'
                   for x, y, r, d, t in [(210, 452, 1.8, 0, 7), (520, 470, 1.4, 2.2, 8), (760, 448, 2, 4.1, 7.5), (1010, 476, 1.6, 1.1, 9), (1290, 458, 1.8, 3.3, 8),
                                         (360, 488, 1.3, 5.2, 9), (880, 492, 1.5, 6.4, 8.5), (1180, 500, 1.4, 0.7, 7)])

def sky(moon=True):
    """Stars, a crescent moon and a shooting star, over the CSS twilight gradient."""
    return (f'<svg class="hh-sky" viewBox="0 0 {W} 700" preserveAspectRatio="xMidYMin slice" aria-hidden="true" focusable="false">'
            '<defs><radialGradient id="hh-moon"><stop offset="0" stop-color="#fff6d8" stop-opacity=".5"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient></defs>'
            + _stars() +
            ('<circle cx="1310" cy="160" r="56" fill="url(#hh-moon)"/><path d="M1324 132 A30 30 0 1 0 1330 186 A24 24 0 1 1 1324 132Z" fill="#fff3c8"/>' if moon else '') +
            '<path class="shoot" d="M900 60 l-90 36" stroke="#fff6d8" stroke-width="2.2" stroke-linecap="round"/>'
            '</svg>')

def bank():
    """Temples and ghats on the river bank, the Ganga, floating diyas and rising sparks."""
    diyas = [(150, 452, 0.8), (330, 486, 1.0), (520, 450, 0.75), (690, 494, 1.1), (900, 458, 0.8), (1080, 488, 1.0), (1260, 450, 0.75), (1390, 484, 0.9), (60, 500, 0.85)]
    return (f'<svg class="hh-bank" viewBox="0 210 {W} 310" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">'
            '<defs>'
            '<linearGradient id="hh-river" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a2e5c"/><stop offset=".35" stop-color="#2e1a4e"/><stop offset="1" stop-color="#120b2a"/></linearGradient>'
            '<radialGradient id="hh-glow"><stop offset="0" stop-color="#ffe08a" stop-opacity=".9"/><stop offset=".4" stop-color="#ffb347" stop-opacity=".45"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="hh-haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb05a" stop-opacity="0"/><stop offset="1" stop-color="#ff9a4d" stop-opacity=".55"/></linearGradient>'
            '</defs>'
            f'<rect x="0" y="300" width="{W}" height="110" fill="url(#hh-haze)"/>'
            + _skyline() + _river()
            + "".join(_diya(x, y, s, i * 0.7) for i, (x, y, s) in enumerate(diyas))
            + _embers() +
            '</svg>')

def mandala():
    """Three rings of lotus petals that turn slowly in opposite directions around a glowing Om."""
    def ring(n, r, pl, pw, cls, col, op):
        pet = []
        for k in range(n):
            a = 360 * k / n
            pet.append(f'<path transform="rotate({a:.2f})" d="M0 {-r} C{pw} {-r-pl*0.35:.1f} {pw*0.6:.1f} {-r-pl*0.85:.1f} 0 {-r-pl} C{-pw*0.6:.1f} {-r-pl*0.85:.1f} {-pw} {-r-pl*0.35:.1f} 0 {-r}Z"/>')
        return f'<g class="{cls}" fill="{col}" fill-opacity="{op}" stroke="#ffd56b" stroke-width="1.4">' + "".join(pet) + "</g>"
    dots = "".join(f'<circle cx="{118*math.cos(2*math.pi*k/36):.1f}" cy="{118*math.sin(2*math.pi*k/36):.1f}" r="2.2"/>' for k in range(36))
    return ('<svg class="hh-mandala" viewBox="-200 -200 400 400" aria-hidden="true" focusable="false">'
            '<defs><radialGradient id="hh-aura"><stop offset="0" stop-color="#ffe9a3" stop-opacity=".85"/><stop offset=".45" stop-color="#ffb627" stop-opacity=".35"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient></defs>'
            '<circle r="196" fill="url(#hh-aura)" class="aura"/>'
            + ring(32, 150, 40, 12, "r1", "#ffb627", .14)
            + '<circle r="148" fill="none" stroke="#ffd56b" stroke-width="1.2" stroke-dasharray="2 6"/>'
            + f'<g class="r2" fill="#ffd56b">{dots}</g>'
            + ring(16, 92, 30, 16, "r3", "#ffcf6b", .22)
            + '<circle r="90" fill="none" stroke="#ffd56b" stroke-width="2"/>'
            + ring(8, 58, 28, 18, "r4", "#ffe08a", .3)
            + '<circle r="58" fill="#2a1450" fill-opacity=".55" stroke="#ffd56b" stroke-width="2.4"/>'
            + '<text class="om" x="0" y="26" text-anchor="middle">ॐ</text>'
            '</svg>')


def skyline_tile():
    """A 720 x 120 strip of distant temples and ghats that repeats seamlessly along the bottom of inner-page banners."""
    near, far = "#1b1030", "#3a1e4f"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 120">',
           '<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a2a5a"/><stop offset="1" stop-color="#2a1747"/></linearGradient></defs>',
           f'<g fill="{far}" opacity=".9">']
    for x, w, h in [(70, 36, 58), (250, 30, 46), (430, 40, 64), (610, 32, 50)]:
        out.append(_shikhara(x, 100, w, h, flag=False))
    out.append(f'<rect x="0" y="84" width="720" height="18"/></g><g fill="{near}">')
    for x, y, wd in [(0, 86, 60), (120, 80, 90), (300, 88, 70), (470, 78, 100), (640, 86, 80)]:
        out.append(f'<rect x="{x}" y="{y}" width="{wd}" height="{104-y}"/>')
        for k in range(int(wd // 22)):
            out.append(f'<rect x="{x+7+k*22}" y="{y+6}" width="5" height="7" rx="2" fill="#ffb84d" opacity=".85"/>')
    for x, w, h in [(160, 40, 78), (360, 30, 56), (530, 46, 88), (690, 34, 60)]:
        out.append(_shikhara(x, 96, w, h).replace('stroke="#1b1030"', f'stroke="{near}"'))
    for x in (40, 250, 440, 600):
        out.append(_dome(x, 86, 26, 16).replace('stroke="#1b1030"', f'stroke="{near}"'))
    out.append('</g><rect x="0" y="104" width="720" height="16" fill="url(#w)"/>'
               '<path d="M40 110 h40 M220 114 h60 M420 109 h50 M600 113 h40" stroke="#ffcf8a" stroke-width="1.6" stroke-linecap="round" opacity=".55"/></svg>')
    return "".join(out)

def ring():
    """A small turning mandala to set behind each page's emblem."""
    def petals(n, r, pl, pw, cls, op):
        p = []
        for k in range(n):
            a = 360 * k / n
            p.append(f'<path transform="rotate({a:.2f})" d="M0 {-r} C{pw} {-r-pl*0.35:.1f} {pw*0.6:.1f} {-r-pl*0.85:.1f} 0 {-r-pl} C{-pw*0.6:.1f} {-r-pl*0.85:.1f} {-pw} {-r-pl*0.35:.1f} 0 {-r}Z"/>')
        return f'<g class="{cls}" fill="#ffcf6b" fill-opacity="{op}" stroke="#ffd56b" stroke-width="1.6">' + "".join(p) + "</g>"
    dots = "".join(f'<circle cx="{132*math.cos(2*math.pi*k/30):.1f}" cy="{132*math.sin(2*math.pi*k/30):.1f}" r="2.6"/>' for k in range(30))
    return ('<svg class="hh-ring" viewBox="-200 -200 400 400" aria-hidden="true" focusable="false">'
            '<defs><radialGradient id="hh-ring-aura"><stop offset="0" stop-color="#ffe9a3" stop-opacity=".75"/><stop offset=".5" stop-color="#ffb627" stop-opacity=".28"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient></defs>'
            '<circle r="196" fill="url(#hh-ring-aura)" class="aura"/>'
            + petals(28, 146, 40, 12, "r1", .12)
            + f'<g class="r2" fill="#ffd56b">{dots}</g>'
            + petals(14, 104, 26, 14, "r3", .18)
            + '<circle r="102" fill="#24134a" fill-opacity=".55" stroke="#ffd56b" stroke-width="2.4"/></svg>')
