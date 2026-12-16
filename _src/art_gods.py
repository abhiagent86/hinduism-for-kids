"""Original portraits of the gods and goddesses, drawn in one consistent folk-art style.

Each portrait is a 300x360 SVG: a temple-arch frame, a halo, and a figure built from shared parts
(face, crown or hair, body, garments, arms, objects). Run via build.py, which writes assets/gods/*.svg.
"""
import math

W, H = 300, 360
ARCH = "M24 358 V150 C24 74 84 26 150 22 C216 26 276 74 276 150 V358 Z"

def shade(hexc, f):
    """Darken (f<1) or lighten (f>1) a #rrggbb colour."""
    hexc = hexc.lstrip("#")
    r, g, b = (int(hexc[i:i+2], 16) for i in (0, 2, 4))
    if f < 1:
        r, g, b = (int(c * f) for c in (r, g, b))
    else:
        r, g, b = (int(c + (255 - c) * (f - 1)) for c in (r, g, b))
    return "#%02x%02x%02x" % (r, g, b)

def mirror_path(d):
    """Mirror an absolute path (M L C Q T S H V Z) around x=150."""
    import re
    toks = re.findall(r"[A-Za-z]|-?\d*\.?\d+", d)
    out, cmd, idx = [], "M", 0
    for t in toks:
        if t.isalpha():
            cmd, idx = t, 0
            out.append(t)
            continue
        v = float(t)
        if cmd == "H":
            v = 300 - v
        elif cmd == "V":
            pass
        elif idx % 2 == 0:
            v = 300 - v
        idx += 1
        out.append(f"{v:g}")
    return " ".join(out)

def quad_pts(p0, p1, p2, n):
    pts = []
    for k in range(n):
        t = k / (n - 1)
        x = (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t**2*p2[0]
        y = (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t**2*p2[1]
        pts.append((x, y))
    return pts

GOLD = "#f2c14e"; GOLD_D = "#b9861f"; INK = "#2b1a12"; RED = "#c62a24"

# ---------------------------------------------------------------- frame and halo
def frame_open(uid, outer, inner, glow):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">
<defs>
<radialGradient id="{uid}bg" cx="50%" cy="35%" r="70%"><stop offset="0" stop-color="{shade(inner,1.25)}"/><stop offset="1" stop-color="{inner}"/></radialGradient>
<radialGradient id="{uid}halo"><stop offset="0" stop-color="{glow}"/><stop offset=".7" stop-color="{glow}" stop-opacity=".85"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>
<linearGradient id="{uid}gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9a3"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD_D}"/></linearGradient>
<clipPath id="{uid}clip"><path d="{ARCH}"/></clipPath>
</defs>
<rect width="{W}" height="{H}" rx="26" fill="{outer}"/>
<g fill="{shade(outer,1.18)}" opacity=".55">{''.join(f'<circle cx="{x}" cy="{y}" r="3"/>' for x in (12, 288) for y in range(30, 350, 22))}</g>
<path d="{ARCH}" fill="url(#{uid}bg)"/>
<g clip-path="url(#{uid}clip)">'''

def frame_close(uid):
    return f'''</g>
<path d="{ARCH}" fill="none" stroke="url(#{uid}gold)" stroke-width="7"/>
<path d="M34 358 V152 C34 84 90 38 150 34 C210 38 266 84 266 152 V358" fill="none" stroke="{GOLD}" stroke-width="1.5" opacity=".7"/>
<circle cx="150" cy="22" r="7" fill="url(#{uid}gold)"/><path d="M150 4 C156 10 156 16 150 18 C144 16 144 10 150 4Z" fill="url(#{uid}gold)"/>
</svg>'''

def halo(uid, cx=150, cy=132, r=78, petals=20, col="#ffd56b"):
    pet = []
    for k in range(petals):
        a = 2 * math.pi * k / petals
        x, y = cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a)
        rot = math.degrees(a) + 90
        pet.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="13" transform="rotate({rot:.1f} {x:.1f} {y:.1f})" fill="{col}" opacity=".9"/>')
    return (f'<circle cx="{cx}" cy="{cy}" r="{r+12}" fill="url(#{uid}halo)" opacity=".55"/>' + "".join(pet) +
            f'<circle cx="{cx}" cy="{cy}" r="{r-12}" fill="{shade(col,1.35)}"/><circle cx="{cx}" cy="{cy}" r="{r-12}" fill="none" stroke="{col}" stroke-width="3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r-20}" fill="none" stroke="{shade(col,0.85)}" stroke-width="1.2" stroke-dasharray="3 4"/>')

# ---------------------------------------------------------------- body parts
TORSO = ("M132 206 C126 226 112 236 94 240 C74 244 62 258 60 280 C58 304 76 334 86 362 "
         "L214 362 C224 334 242 304 240 280 C238 258 226 244 206 240 C188 236 174 226 168 206 Z")
CHEST = "M104 292 Q126 306 146 294 M196 292 Q174 306 154 294"

def torso(skin, female=False, chest=True):
    t = f'<path d="{TORSO}" fill="{skin}" stroke="{shade(skin,0.72)}" stroke-width="2"/>'
    if female:
        return f'<g transform="translate(150 0) scale(0.85 1) translate(-150 0)">{t}</g>'
    if chest:
        t += f'<path d="{CHEST}" stroke="{shade(skin,0.78)}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    return t

def neck(skin, female=False):
    x, w = (138, 24) if female else (133, 34)
    return f'<rect x="{x}" y="166" width="{w}" height="58" rx="10" fill="{skin}" stroke="{shade(skin,0.72)}" stroke-width="2"/><path d="M139 206 Q150 214 161 206" stroke="{shade(skin,0.8)}" stroke-width="1.5" fill="none"/>'

def dhoti(col, border=GOLD):
    return (f'<path d="M84 342 Q150 352 216 342 L214 362 L86 362Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.5"/>'
            f'<path d="M85 346 Q150 356 215 346" stroke="{border}" stroke-width="3" fill="none"/>')

def male_cloth(col, thread=True, waist=None, sash=True):
    s = ""
    if thread:
        s += '<path d="M200 246 Q168 300 100 352" stroke="#fffaf0" stroke-width="2.4" fill="none"/>'
    if sash:
        s += (f'<path d="M78 260 L106 244 L226 336 L216 362 L192 362 Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.5"/>'
              f'<path d="M92 252 L212 352" stroke="{GOLD}" stroke-width="3" opacity=".8"/>')
    if waist:
        s += dhoti(waist)
    return s

def female_cloth(blouse, sari, border=GOLD, pallu=True):
    s = (f'<path d="M78 276 C84 258 104 248 126 246 Q150 264 174 246 C196 248 216 258 222 276 L220 318 Q150 330 80 318 Z" fill="{blouse}" stroke="{shade(blouse,0.7)}" stroke-width="1.5"/>'
         f'<path d="M82 314 Q150 326 218 314" stroke="{border}" stroke-width="2.5" fill="none"/>'
         f'<path d="M90 340 Q150 348 210 340 L208 362 L92 362Z" fill="{sari}" stroke="{shade(sari,0.72)}" stroke-width="1.5"/>'
         f'<path d="M90 343 Q150 351 210 343" stroke="{border}" stroke-width="3" fill="none"/>')
    if pallu:
        s += (f'<path d="M170 238 C192 240 210 250 222 270 L128 362 L92 362 L92 344 Z" fill="{sari}" stroke="{shade(sari,0.72)}" stroke-width="1.5"/>'
              f'<path d="M174 244 L96 344" stroke="{border}" stroke-width="4" fill="none"/>'
              f'<g fill="{border}">{"".join(f"<circle cx=\'{196-k*16}\' cy=\'{268+k*20}\' r=\'2.4\'/>" for k in range(5))}</g>')
    return s

def necklaces(long=True, garland=None):
    s = f'<path d="M124 220 Q150 250 176 220" stroke="{GOLD}" stroke-width="5" fill="none"/><circle cx="150" cy="240" r="6" fill="{RED}" stroke="{GOLD}" stroke-width="2.5"/>'
    if long:
        pts = quad_pts((114, 232), (150, 300), (186, 232), 17)
        s += f'<path d="M114 232 Q150 300 186 232" stroke="{GOLD_D}" stroke-width="2" fill="none"/>' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{GOLD}"/>' for x, y in pts)
        s += f'<path d="M150 266 l-7 12 l7 10 l7 -10Z" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="1"/><circle cx="150" cy="277" r="3" fill="#2a9d5c"/>'
    if garland:
        pts = quad_pts((106, 240), (150, 420), (194, 240), 21)
        s += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{garland[k % len(garland)]}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{shade(garland[k % len(garland)],0.75)}"/>' for k, (x, y) in enumerate(pts))
    return s

def back_hair(col="#1d1410", female=False):
    if female:
        return f'<path d="M108 112 C88 164 92 236 104 272 L196 272 C208 236 212 164 192 112 Z" fill="{col}"/>'
    lock = "M115 118 C102 140 100 172 104 198 C106 212 116 218 124 210 C120 200 118 186 120 170 C122 150 124 134 128 124 Z"
    curls = f'<circle cx="110" cy="206" r="8" fill="{col}"/><circle cx="122" cy="212" r="6" fill="{col}"/>'
    return (f'<path d="{lock}" fill="{col}"/><path d="{mirror_path(lock)}" fill="{col}"/>' + curls
            + curls.replace('cx="110"', 'cx="190"').replace('cx="122"', 'cx="178"'))

def ears(skin, earring=GOLD):
    return (f'<ellipse cx="116" cy="146" rx="6" ry="10" fill="{skin}" stroke="{shade(skin,0.72)}" stroke-width="1.5"/>'
            f'<ellipse cx="184" cy="146" rx="6" ry="10" fill="{skin}" stroke="{shade(skin,0.72)}" stroke-width="1.5"/>'
            f'<circle cx="114" cy="164" r="7" fill="none" stroke="{earring}" stroke-width="3"/><circle cx="114" cy="171" r="3" fill="{RED}"/>'
            f'<circle cx="186" cy="164" r="7" fill="none" stroke="{earring}" stroke-width="3"/><circle cx="186" cy="171" r="3" fill="{RED}"/>')

FACE = "M117 132 C117 104 132 98 150 98 C168 98 183 104 183 132 C183 160 170 182 150 182 C130 182 117 160 117 132Z"

def face(skin, female=False, eye_col=INK, iris="#1b120d", lips=None, beard=None, blush=None):
    out = shade(skin, 0.7)
    if lips is None:
        lips = RED if female else "#a8454f"
    if blush is None:
        blush = female
    s = f'<path d="{FACE}" fill="{skin}" stroke="{out}" stroke-width="2"/>'
    if blush:
        s += f'<ellipse cx="129" cy="160" rx="7" ry="4" fill="#e0607a" opacity=".22"/><ellipse cx="171" cy="160" rx="7" ry="4" fill="#e0607a" opacity=".22"/>'
    eye = "M125 141 Q136 131 147 141 Q136 147 125 141Z"
    for d, px in ((eye, 137), (mirror_path(eye), 163)):
        s += f'<path d="{d}" fill="#fffdf7" stroke="{eye_col}" stroke-width="1.8"/><circle cx="{px}" cy="140" r="3.8" fill="{iris}"/><circle cx="{px+1}" cy="139" r="1" fill="#fff"/>'
    wing = "M125 141 L119 137"
    s += f'<path d="{wing}" stroke="{eye_col}" stroke-width="1.8" stroke-linecap="round"/><path d="{mirror_path(wing)}" stroke="{eye_col}" stroke-width="1.8" stroke-linecap="round"/>'
    if female:
        lash = "M127 136 l-3 -3 M131 133 l-2 -3.5 M135 132 l-1 -3.5"
        s += f'<path d="{lash}" stroke="{eye_col}" stroke-width="1.2"/><path d="M173 136 l3 -3 M169 133 l2 -3.5 M165 132 l1 -3.5" stroke="{eye_col}" stroke-width="1.2"/>'
    brow = "M123 128 Q136 119 148 126"
    s += f'<path d="{brow}" stroke="{INK}" stroke-width="{2.6 if female else 3.4}" fill="none" stroke-linecap="round"/><path d="{mirror_path(brow)}" stroke="{INK}" stroke-width="{2.6 if female else 3.4}" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M150 141 Q146 156 149 159 Q152 160 156 157" stroke="{out}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    if beard:
        s += beard
    s += f'<path d="M140 167 Q150 163 160 167 Q150 174 140 167Z" fill="{lips}"/><path d="M141 167 Q150 169 159 167" stroke="{shade(lips,0.6)}" stroke-width="1"/>'
    return s

def male_hairline(col="#1d1410"):
    return f'<path d="M117 124 C119 104 134 98 150 98 C166 98 181 104 183 124 C176 114 164 110 150 110 C136 110 124 114 117 124Z" fill="{col}"/>'

def female_hair(col="#1d1410", sindoor=False):
    s = f'<path d="M116 132 C114 104 130 94 150 94 C170 94 186 104 184 132 C178 112 166 104 150 106 C134 104 122 112 116 132Z" fill="{col}"/>'
    if sindoor:
        s += '<path d="M150 95 V106" stroke="#d01c1c" stroke-width="3" stroke-linecap="round"/>'
    return s

def bindi(col=RED, y=124):
    return f'<circle cx="150" cy="{y}" r="3.6" fill="{col}"/>'

def tilak_v(y=110):
    return f'<path d="M144 {y} V{y+16} Q150 {y+22} 156 {y+16} V{y}" stroke="#fff3c2" stroke-width="2.6" fill="none"/><path d="M150 {y+4} V{y+18}" stroke="{RED}" stroke-width="2.6" stroke-linecap="round"/>'

def tilak_shaiva(y=114):
    return f'<path d="M136 {y} H164 M134 {y+5} H166 M136 {y+10} H164" stroke="#f4efe6" stroke-width="2.4" stroke-linecap="round"/><circle cx="150" cy="{y+5}" r="2.6" fill="{RED}"/>'

def crown_tall(uid, y=110, h=72):
    top = y - h
    return (f'<path d="M118 {y} L124 {y-36} L136 {y-30} L150 {top} L164 {y-30} L176 {y-36} L182 {y}Z" fill="url(#{uid}gold)" stroke="{GOLD_D}" stroke-width="1.5"/>'
            f'<path d="M126 {y-22} H174 M130 {y-40} H170" stroke="{GOLD_D}" stroke-width="1.5"/>'
            f'<rect x="116" y="{y-8}" width="68" height="11" rx="4" fill="url(#{uid}gold)" stroke="{GOLD_D}" stroke-width="1.5"/>'
            f'<circle cx="150" cy="{y-3}" r="4.2" fill="{RED}"/><circle cx="133" cy="{y-3}" r="3" fill="#2a9d5c"/><circle cx="167" cy="{y-3}" r="3" fill="#2a9d5c"/>'
            f'<path d="M150 {y-28} l-7 9 l7 9 l7 -9Z" fill="{RED}" stroke="{GOLD_D}"/><circle cx="150" cy="{top-3}" r="5" fill="url(#{uid}gold)"/>'
            f'<path d="M116 {y} C104 {y-6} 102 {y-20} 110 {y-26} C110 {y-14} 114 {y-8} 120 {y-6}Z" fill="url(#{uid}gold)"/>'
            f'<path d="M184 {y} C196 {y-6} 198 {y-20} 190 {y-26} C190 {y-14} 186 {y-8} 180 {y-6}Z" fill="url(#{uid}gold)"/>')

def crown_small(uid, y=104):
    return (f'<path d="M124 {y} Q130 {y-20} 138 {y-12} Q144 {y-36} 150 {y-42} Q156 {y-36} 162 {y-12} Q170 {y-20} 176 {y}Z" fill="url(#{uid}gold)" stroke="{GOLD_D}" stroke-width="1.5"/>'
            f'<circle cx="150" cy="{y-18}" r="4" fill="{RED}"/><circle cx="138" cy="{y-6}" r="2.6" fill="#2a9d5c"/><circle cx="162" cy="{y-6}" r="2.6" fill="#2a9d5c"/>'
            f'<path d="M120 {y+2} Q150 {y-6} 180 {y+2}" stroke="url(#{uid}gold)" stroke-width="5" fill="none"/>'
            f'<path d="M150 {y-2} V{y+10}" stroke="{GOLD}" stroke-width="1.5"/><path d="M150 {y+10} l-4 5 l4 5 l4 -5Z" fill="{RED}" stroke="{GOLD}"/>')

# ---------------------------------------------------------------- arms and hands
def arm(pts, skin, w=19):
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    (ex, ey), (hx, hy) = pts[-2], pts[-1]
    dx, dy = hx - ex, hy - ey
    L = math.hypot(dx, dy) or 1
    bx, by = hx - dx / L * 14, hy - dy / L * 14
    nx, ny = -dy / L * 10, dx / L * 10
    return (f'<path d="{d}" stroke="{shade(skin,0.7)}" stroke-width="{w+4}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{skin}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{bx-nx:.1f} {by-ny:.1f} L{bx+nx:.1f} {by+ny:.1f}" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>')

def fist(x, y, skin):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{skin}" stroke="{shade(skin,0.7)}" stroke-width="2"/><path d="M{x-6} {y-3} h12 M{x-6} {y+2} h12" stroke="{shade(skin,0.72)}" stroke-width="1.3"/>'

def palm(x, y, skin):
    out = shade(skin, 0.7)
    fingers = "".join(f'<rect x="{x-10+k*5}" y="{y-24+(0 if k in (1,2) else 3)}" width="5" height="14" rx="2.5" fill="{skin}" stroke="{out}" stroke-width="1.2"/>' for k in range(4))
    return (fingers + f'<rect x="{x-11}" y="{y-12}" width="22" height="24" rx="8" fill="{skin}" stroke="{out}" stroke-width="1.6"/>'
            f'<ellipse cx="{x+12}" cy="{y}" rx="4" ry="7" fill="{skin}" stroke="{out}" stroke-width="1.2" transform="rotate(-25 {x+12} {y})"/>'
            f'<circle cx="{x}" cy="{y}" r="4" fill="#d9381e" opacity=".7"/>')

# ---------------------------------------------------------------- objects
def o_conch(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-20)"><path d="M-14 8 C-16 -10 0 -20 14 -16 C22 -12 22 0 16 4 L-2 16 C-8 20 -14 16 -14 8Z" fill="#fffaf0" stroke="#b9a27a" stroke-width="1.6"/>'
            f'<path d="M14 4 C10 -2 12 -8 18 -8" stroke="#b9a27a" stroke-width="1.6" fill="none"/><path d="M-10 10 C-4 0 4 -6 14 -10" stroke="#e5d3ad" stroke-width="1.4" fill="none"/></g>')

def o_chakra(x, y, s=1):
    spokes = "".join(f'<path d="M0 0 L{14*math.cos(a):.1f} {14*math.sin(a):.1f}" stroke="#b9861f" stroke-width="2"/>' for a in [k*math.pi/4 for k in range(8)])
    flames = "".join(f'<path d="M{20*math.cos(a):.1f} {20*math.sin(a):.1f} L{26*math.cos(a+0.12):.1f} {26*math.sin(a+0.12):.1f} L{20*math.cos(a+0.24):.1f} {20*math.sin(a+0.24):.1f}Z" fill="#f26a1b"/>' for a in [k*math.pi/8 for k in range(16)])
    return f'<g transform="translate({x} {y}) scale({s})">{flames}<circle r="19" fill="{GOLD}" stroke="#b9861f" stroke-width="2"/><circle r="15" fill="#ffd56b"/>{spokes}<circle r="4" fill="{RED}"/></g>'

def o_gada(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate({rot})"><path d="M0 40 V-12" stroke="#7a4a1c" stroke-width="6" stroke-linecap="round"/>'
            f'<rect x="-6" y="30" width="12" height="6" rx="2" fill="{GOLD}"/>'
            f'<path d="M0 -50 C16 -48 22 -36 22 -26 C22 -16 14 -8 0 -8 C-14 -8 -22 -16 -22 -26 C-22 -36 -16 -48 0 -50Z" fill="{GOLD}" stroke="#9c6d14" stroke-width="2"/>'
            f'<path d="M-11 -46 C-16 -36 -16 -18 -10 -10 M0 -50 V-8 M11 -46 C16 -36 16 -18 10 -10" stroke="#b9861f" stroke-width="1.6" fill="none"/>'
            f'<path d="M-21 -28 Q0 -22 21 -28" stroke="{RED}" stroke-width="2.4" fill="none"/>'
            f'<path d="M0 -50 l-4 -6 l4 -6 l4 6Z" fill="{GOLD}" stroke="#9c6d14"/><rect x="-5" y="-12" width="10" height="5" rx="2" fill="#9c6d14"/></g>')

def o_lotus(x, y, s=1, col="#e86b92"):
    l = shade(col, 1.45)
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 10 C-14 12 -24 6 -26 -2 C-14 -4 -6 0 0 10Z M0 10 C14 12 24 6 26 -2 C14 -4 6 0 0 10Z" fill="{col}"/>'
            f'<path d="M0 10 C-10 4 -14 -8 -12 -18 C-4 -12 0 -4 0 10Z M0 10 C10 4 14 -8 12 -18 C4 -12 0 -4 0 10Z" fill="{l}"/>'
            f'<path d="M0 10 C-7 0 -7 -16 0 -26 C7 -16 7 0 0 10Z" fill="{col}"/></g>')

def o_trishul(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 80 V-58" stroke="#7a4a1c" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M0 -96 L6 -72 L3 -56 H-3 L-6 -72Z" fill="#c6cdd4" stroke="#6b7682" stroke-width="1.4"/>'
            f'<path d="M-3 -56 C-20 -58 -28 -72 -26 -94 C-20 -80 -14 -72 -4 -68Z M3 -56 C20 -58 28 -72 26 -94 C20 -80 14 -72 4 -68Z" fill="#c6cdd4" stroke="#6b7682" stroke-width="1.4"/>'
            f'<rect x="-12" y="-58" width="24" height="5" rx="2" fill="{GOLD}"/>'
            f'<path d="M-11 -42 H11 L3 -34 L11 -26 H-11 L-3 -34Z" fill="#c98e45" stroke="#7a4a1c" stroke-width="1.2"/><path d="M11 -40 C20 -36 20 -28 14 -22" stroke="{RED}" stroke-width="2" fill="none"/></g>')

def o_damaru(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 -12 H10 L2 0 L10 12 H-10 L-2 0Z" fill="#c98e45" stroke="#7a4a1c" stroke-width="1.4"/><path d="M-10 -12 H10 M-10 12 H10" stroke="{RED}" stroke-width="2"/></g>'

def o_bow(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -96 C-30 -50 -30 50 0 96" stroke="#7a3b16" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 -96 V96" stroke="#f4efe6" stroke-width="1.3"/><circle cy="-96" r="3" fill="{GOLD}"/><circle cy="96" r="3" fill="{GOLD}"/><rect x="-27" y="-8" width="8" height="16" rx="2" fill="{GOLD}"/></g>')

def o_arrow(x, y, s=1, rot=-70):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate({rot})"><path d="M-50 0 H44" stroke="#7a3b16" stroke-width="3"/>'
            f'<path d="M44 -6 L58 0 L44 6Z" fill="#c6cdd4" stroke="#6b7682"/><path d="M-50 0 l-8 -7 M-50 0 l-8 7 M-44 0 l-8 -7 M-44 0 l-8 7" stroke="#d9381e" stroke-width="2.4"/></g>')

def o_book(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-8)"><rect x="-22" y="-9" width="44" height="18" rx="3" fill="#7a3b16"/><rect x="-20" y="-6" width="40" height="12" rx="2" fill="#f7e3b5"/>'
            f'<path d="M-15 -2 h12 M-15 2 h22 M2 -2 h12" stroke="#7a4a1c" stroke-width="1"/><path d="M0 -9 V9" stroke="{RED}" stroke-width="2"/></g>')

def o_mala(x, y, s=1):
    beads = "".join(f'<circle cx="{10*math.sin(a):.1f}" cy="{14+14*math.cos(a+math.pi):.1f}" r="2.6" fill="#8a4a1c"/>' for a in [k*2*math.pi/16 for k in range(16)])
    return f'<g transform="translate({x} {y}) scale({s})">{beads}<path d="M0 28 l-3 7 h6Z" fill="{RED}"/></g>'

def o_kalash(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 -10 Q-26 -4 -24 8 Q-22 22 0 22 Q22 22 24 8 Q26 -4 12 -10Z" fill="#d98a42" stroke="#8a4a1c" stroke-width="1.5"/>'
            f'<rect x="-9" y="-16" width="18" height="7" rx="2" fill="#c97a32"/><path d="M-6 -16 q-6 -10 -14 -10 q6 6 14 10Z M6 -16 q6 -10 14 -10 q-6 6 -14 10Z" fill="#3f7d3a"/>'
            f'<ellipse cy="-22" rx="8" ry="7" fill="#8a5a2b"/><path d="M-20 6 Q0 12 20 6" stroke="{GOLD}" stroke-width="2" fill="none"/></g>')

def o_modak(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="10" rx="20" ry="6" fill="{GOLD}" stroke="#9c6d14"/>'
            f'<path d="M-14 8 Q-12 -8 0 -18 Q12 -8 14 8Z" fill="#fff1d0" stroke="#c9a46a" stroke-width="1.5"/><path d="M-6 6 Q-4 -6 0 -16 M6 6 Q4 -6 0 -16 M0 7 V-16" stroke="#e3c58e" stroke-width="1.2" fill="none"/></g>')

def o_axe(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 40 V-30" stroke="#7a4a1c" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M0 -30 C14 -36 24 -28 26 -14 C16 -18 8 -18 0 -12Z" fill="#c6cdd4" stroke="#6b7682" stroke-width="1.4"/></g>')

def o_noose(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-22 -6 -22 -30 0 -30 C20 -30 20 -8 4 -4 L0 14" stroke="#c98e45" stroke-width="3.5" fill="none" stroke-linecap="round"/></g>'

def o_coins(x, y, s=1):
    return "".join(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="5.5" ry="4" fill="{GOLD}" stroke="#9c6d14" stroke-width="1"/>' for dx, dy in [(0, 18), (-6, 32), (4, 46), (-2, 60), (6, 74), (-4, 86)])

def o_sword(x, y, s=1, rot=-30):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate({rot})"><path d="M0 -70 L5 -58 L5 0 H-5 V-58Z" fill="#dfe5ea" stroke="#6b7682" stroke-width="1.3"/>'
            f'<rect x="-12" y="0" width="24" height="5" rx="2" fill="{GOLD}"/><rect x="-3" y="5" width="6" height="16" fill="#7a3b16"/><circle cy="24" r="4" fill="{GOLD}"/></g>')

def o_bell(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 10 Q-11 -8 0 -12 Q11 -8 10 10Z" fill="{GOLD}" stroke="#9c6d14"/><rect x="-13" y="9" width="26" height="4" rx="2" fill="#b88528"/><path d="M0 -12 V-22" stroke="#9c6d14" stroke-width="3"/></g>'

def o_mountain(x, y, s=1):
    trees = "".join(f'<circle cx="{dx}" cy="{dy}" r="4" fill="#2f6a2c"/>' for dx, dy in [(-12, -6), (-2, -16), (8, -8), (14, 2), (-6, 4), (2, -2)])
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 14 L-10 -24 L0 -14 L10 -30 L30 14Z" fill="#6b9a4a" stroke="#3f5f2c" stroke-width="1.5"/>{trees}'
            f'<path d="M10 -30 L15 -20 L8 -22Z" fill="#fff"/></g>')

def o_flower(x, y, s=1, col="#ff7a3d"):
    pet = "".join(f'<circle cx="{6*math.cos(a):.1f}" cy="{6*math.sin(a):.1f}" r="4.5" fill="{col}"/>' for a in [k*math.pi/3 for k in range(6)])
    return f'<g transform="translate({x} {y}) scale({s})">{pet}<circle r="3.5" fill="#ffd23f"/></g>'

# ---------------------------------------------------------------- creatures and scenery
def mouse(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="22" ry="13" fill="#9b8f86" stroke="#5f554e" stroke-width="1.5"/>'
            f'<path d="M20 -4 L34 2 L20 8Z" fill="#9b8f86" stroke="#5f554e" stroke-width="1.5"/><circle cx="14" cy="-10" r="6" fill="#b8aca3" stroke="#5f554e"/>'
            f'<circle cx="25" cy="0" r="1.8" fill="#111"/><circle cx="34" cy="2" r="2" fill="#e07a8a"/><path d="M-22 2 C-36 0 -40 12 -30 16" stroke="#5f554e" stroke-width="2" fill="none"/>'
            f'<path d="M-8 12 v6 M8 12 v6" stroke="#5f554e" stroke-width="2.5" stroke-linecap="round"/>{o_modak(-2,-18,0.45)}</g>')

def swan(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 6 C-30 -10 -6 -14 14 -6 C24 -2 26 10 14 16 C0 22 -24 20 -30 6Z" fill="#fffdf7" stroke="#b5a99a" stroke-width="1.5"/>'
            f'<path d="M10 -6 C6 -24 14 -38 24 -36 C30 -35 30 -28 26 -26 C20 -26 18 -20 22 -10" stroke="#fffdf7" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M10 -6 C6 -24 14 -38 24 -36" stroke="#b5a99a" stroke-width="1" fill="none"/><path d="M30 -33 l8 3 l-8 2Z" fill="#f28c28"/><circle cx="26" cy="-33" r="1.5" fill="#111"/>'
            f'<path d="M-20 0 C-10 -4 0 -2 6 4" stroke="#d9d2c5" stroke-width="2" fill="none"/></g>')

def lion(x, y, s=1):
    mane = "".join(f'<circle cx="{26*math.cos(a):.1f}" cy="{26*math.sin(a):.1f}" r="11" fill="#d9822b"/>' for a in [k*math.pi/7 for k in range(14)])
    return (f'<g transform="translate({x} {y}) scale({s})">{mane}<circle r="24" fill="#e9a646"/>'
            f'<ellipse cx="-9" cy="-6" rx="4" ry="3" fill="#fff"/><ellipse cx="9" cy="-6" rx="4" ry="3" fill="#fff"/><circle cx="-9" cy="-6" r="2" fill="#3b2414"/><circle cx="9" cy="-6" r="2" fill="#3b2414"/>'
            f'<path d="M-6 4 Q0 10 6 4 L0 12Z" fill="#7a3b16"/><ellipse cy="14" rx="10" ry="6" fill="#f6d3a0"/><path d="M0 12 V17 M-5 18 Q0 21 5 18" stroke="#7a3b16" stroke-width="1.5" fill="none"/>'
            f'<path d="M-16 -18 l-6 -8 l8 2Z M16 -18 l6 -8 l-8 2Z" fill="#c9741f"/></g>')

def makara(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 10 C-30 -12 0 -18 24 -10 C36 -6 44 -14 42 -26 C50 -18 50 -4 38 2 C30 6 24 8 30 16 C12 22 -24 24 -40 10Z" fill="#3aa58f" stroke="#1f6f60" stroke-width="1.5"/>'
            f'<circle cx="20" cy="-6" r="3" fill="#fff"/><circle cx="20" cy="-6" r="1.5" fill="#111"/><path d="M-30 6 Q-14 0 4 4 Q18 8 28 12" stroke="#9fe0cf" stroke-width="2" fill="none"/>'
            f'<path d="M-40 10 C-52 4 -56 -10 -48 -16 C-48 -6 -44 0 -36 2" fill="#3aa58f"/>'
            + "".join(f'<path d="M{-28+k*12} 14 l4 8 l4 -8" fill="#2c8a76"/>' for k in range(4)) + '</g>')

def waves(y, col="#4aa3d8"):
    rows = []
    for r in range(3):
        d = f"M0 {y + r*14} " + " ".join(f"Q{x+12} {y + r*14 - 10} {x+24} {y + r*14} T{x+48} {y + r*14}" for x in range(0, 300, 48))
        rows.append(f'<path d="{d}" stroke="{shade(col, 1 + r*0.15)}" stroke-width="4" fill="none"/>')
    return f'<rect x="0" y="{y}" width="300" height="{360-y}" fill="{shade(col,0.75)}" opacity=".35"/>' + "".join(rows)

def mountains(y=250, col="#c7d3e0", snow="#ffffff"):
    peaks = [(40, y - 70), (95, y - 110), (150, y - 60), (210, y - 120), (265, y - 80)]
    d = f"M0 {y} " + " ".join(f"L{x} {py} L{x+28} {y-30}" for x, py in peaks) + f" L300 {y} V360 H0Z"
    caps = "".join(f'<path d="M{x-14} {py+24} L{x} {py} L{x+14} {py+24} L{x+6} {py+18} L{x} {py+26} L{x-6} {py+18}Z" fill="{snow}"/>' for x, py in peaks)
    return f'<path d="{d}" fill="{col}" opacity=".85"/>{caps}'

def lotus_seat(y=330):
    pet = []
    for k in range(-3, 4):
        x = 150 + k * 30
        pet.append(f'<path d="M{x} {y+30} C{x-22} {y+20} {x-20} {y-6} {x} {y-22} C{x+20} {y-6} {x+22} {y+20} {x} {y+30}Z" fill="{"#f48fb1" if k % 2 else "#e86b92"}" stroke="#c2185b" stroke-width="1.2"/>')
    return "".join(pet)

def scatter_flowers(cols=("#ff7a3d", "#ffd23f", "#e86b92")):
    spots = [(52, 120), (248, 130), (60, 200), (242, 210), (78, 70), (222, 72)]
    return "".join(o_flower(x, y, 0.8, cols[i % len(cols)]) for i, (x, y) in enumerate(spots))

def stars(col="#fff6c8"):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity=".8"/>' for x, y, r in [(50, 90, 1.8), (70, 160, 1.4), (250, 100, 2), (236, 170, 1.4), (90, 60, 1.6), (212, 56, 1.6), (40, 230, 1.4), (262, 240, 1.6)])

def shesha(uid):
    hoods = []
    for k, a in enumerate([-64, -32, 0, 32, 64]):
        r = math.radians(a - 90)
        x, y = 150 + 62 * math.cos(r), 112 + 62 * math.sin(r)
        hoods.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({a})"><path d="M0 -26 C16 -26 22 -6 16 12 C10 24 4 30 0 40 C-4 30 -10 24 -16 12 C-22 -6 -16 -26 0 -26Z" fill="#2f8f7f" stroke="#1b5f55" stroke-width="2"/>'
                     f'<path d="M0 -14 C8 -12 10 0 6 10 L0 18 L-6 10 C-10 0 -8 -12 0 -14Z" fill="#f2d27a"/><circle cx="-6" cy="-14" r="2.2" fill="#c62a24"/><circle cx="6" cy="-14" r="2.2" fill="#c62a24"/></g>')
    return f'<path d="M150 200 C110 200 96 160 104 120 L196 120 C204 160 190 200 150 200Z" fill="#2f8f7f"/>' + "".join(hoods)

def peacock_feather(x, y, rot=25):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M0 36 V-30" stroke="#6b8f3a" stroke-width="2"/>'
            + "".join(f'<path d="M0 {k} l{-10 if k % 8 else 10} -8" stroke="#3f8f4f" stroke-width="1.2"/>' for k in range(-24, 30, 4)) +
            '<ellipse cy="-30" rx="12" ry="17" fill="#2f8f4f"/><ellipse cy="-28" rx="8" ry="12" fill="#1aa3b8"/><ellipse cy="-27" rx="5" ry="7" fill="#1f3f8f"/><ellipse cy="-26" rx="2.4" ry="3.4" fill="#0b1a3a"/></g>')

def jata(uid, col="#5a3b24"):
    strands = "".join(f'<path d="M{132+k*6} 104 C{130+k*6} 84 {140+k*4} 64 {150} 52" stroke="{shade(col,0.7)}" stroke-width="1.4" fill="none"/>' for k in range(7))
    return (f'<path d="M116 118 C112 84 128 60 150 50 C172 60 188 84 184 118 C176 108 164 104 150 104 C136 104 124 108 116 118Z" fill="{col}"/>{strands}'
            f'<ellipse cx="150" cy="60" rx="20" ry="16" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.5"/>'
            f'<path d="M168 62 A16 16 0 1 0 172 86 A12 12 0 1 1 168 62Z" fill="#fffbe0"/>'
            f'<path d="M140 46 C134 34 148 28 144 16 C152 24 150 32 156 36" stroke="#7fc3ea" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<circle cx="142" cy="20" r="4" fill="#bfe3f7"/>'
            f'<path d="M118 116 C120 112 126 112 128 116" stroke="{GOLD}" stroke-width="3" fill="none"/>')

def snake_neck():
    return ('<path d="M122 222 C130 246 170 246 178 222 C186 212 196 214 196 226" stroke="#3f8f4f" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<path d="M122 222 C130 246 170 246 178 222" stroke="#8fcf6f" stroke-width="2" fill="none" stroke-dasharray="3 5"/>'
            '<path d="M196 226 C204 214 214 216 214 228 C214 238 202 240 196 232Z" fill="#3f8f4f"/><circle cx="208" cy="226" r="1.8" fill="#fff"/><path d="M214 232 l6 3 M214 232 l6 -1" stroke="#c62a24" stroke-width="1.2"/>')

def rudraksha():
    pts = quad_pts((116, 234), (150, 316), (184, 234), 19)
    return "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#7a3b16" stroke="#4a220c" stroke-width="1"/>' for x, y in pts)

def tiger_skin():
    stripes = "".join(f'<path d="M{100+k*16} {340+(k%2)*8} q8 -6 14 2" stroke="#3b2414" stroke-width="3" fill="none"/>' for k in range(7))
    return f'<path d="M84 362 C88 340 110 328 150 326 C190 328 212 340 216 362Z" fill="#e98a2a" stroke="#a85a14" stroke-width="1.5"/>{stripes}'

# ---------------------------------------------------------------- standard arm poses (shoulder, elbow, hand)
SL, SR = (76, 266), (224, 266)
L_LAP = [SL, (68, 328), (114, 334)]
R_LAP = [SR, (232, 328), (186, 334)]
R_RAISE = [SR, (236, 326), (210, 286)]
L_RAISE = [SL, (64, 326), (90, 286)]
L_BACK = [(98, 260), (50, 266), (56, 206)]
R_BACK = [(202, 260), (250, 266), (244, 206)]

def portrait(uid, *, outer, inner, glow, skin, female=False, back="", behind_head="", arms_back=(), body="", front="", head_top="", over="", bottom="",
             head=None, hair_col="#1d1410", hair_female_back=False, earrings=True, face_kw=None, forehead="", arms_front=(), objects_back="", objects_front=""):
    """Assemble a portrait. arms_* are lists of (points, hand_kind) where hand_kind is 'fist' or 'palm'."""
    s = [frame_open(uid, outer, inner, glow), back, halo(uid, col=glow) if glow else "", behind_head]
    aw = 16 if female else 19
    for pts, kind in arms_back:
        s.append(arm(pts, skin, aw)); hx, hy = pts[-1]; s.append(fist(hx, hy, skin) if kind == "fist" else palm(hx, hy, skin))
    s.append(objects_back)
    s.append(back_hair(hair_col, female=hair_female_back))
    s.append(neck(skin, female)); s.append(torso(skin, female)); s.append(body)
    if head is not None:
        s.append(head)
    else:
        s.append(ears(skin) if earrings else "")
        s.append(face(skin, female=female, **(face_kw or {})))
    s.append(forehead); s.append(head_top)
    for pts, kind in arms_front:
        s.append(arm(pts, skin, aw)); hx, hy = pts[-1]; s.append(fist(hx, hy, skin) if kind == "fist" else palm(hx, hy, skin))
    s.append(objects_front); s.append(bottom); s.append(over)
    s.append(frame_close(uid))
    return "".join(s)

# ================================================================= the fifteen portraits
def ganesha():
    u, skin = "ga", "#f3a46a"
    out = shade(skin, 0.68)
    head = (f'<path d="M98 104 C70 96 60 130 66 160 C72 190 96 200 116 188 C112 160 110 130 116 110Z" fill="{skin}" stroke="{out}" stroke-width="2"/>'
            f'<path d="M100 116 C82 114 76 140 80 160 C84 178 98 184 110 178" fill="#f6b8a6"/>'
            f'<path d="M202 104 C230 96 240 130 234 160 C228 190 204 200 184 188 C188 160 190 130 184 110Z" fill="{skin}" stroke="{out}" stroke-width="2"/>'
            f'<path d="M200 116 C218 114 224 140 220 160 C216 178 202 184 190 178" fill="#f6b8a6"/>'
            f'<ellipse cx="150" cy="134" rx="42" ry="44" fill="{skin}" stroke="{out}" stroke-width="2"/>'
            f'<path d="M140 156 C136 186 140 214 130 236 C124 248 110 248 108 236 C106 228 114 226 118 232 C126 216 126 188 130 160Z" fill="{skin}" stroke="{out}" stroke-width="2"/>'
            f'<path d="M134 176 h10 M132 192 h10 M130 208 h10" stroke="{out}" stroke-width="1.3"/>'
            f'<path d="M160 160 C172 168 176 182 170 196 C168 186 162 176 156 170Z" fill="#fffaf0" stroke="#c9b48a" stroke-width="1.4"/>'
            f'<path d="M136 160 l-5 6 l4 2Z" fill="#fffaf0" stroke="#c9b48a"/>'
            f'<ellipse cx="134" cy="134" rx="6" ry="4.5" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/><circle cx="135" cy="134" r="2.6" fill="{INK}"/>'
            f'<ellipse cx="166" cy="134" rx="6" ry="4.5" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/><circle cx="165" cy="134" r="2.6" fill="{INK}"/>'
            f'<path d="M126 124 Q134 120 142 124 M158 124 Q166 120 174 124" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/>'
            + tilak_shaiva(106).replace("#f4efe6", "#fff3c2"))
    crown = crown_tall(u, y=100, h=62)
    belly = (f'<ellipse cx="150" cy="328" rx="60" ry="40" fill="{skin}" stroke="{out}" stroke-width="2"/><path d="M146 330 q4 4 8 0" stroke="{out}" stroke-width="2" fill="none"/>'
             '<path d="M104 302 C124 320 176 320 196 302" stroke="#3f8f4f" stroke-width="6" fill="none"/>')
    body = male_cloth("#f28c28", thread=False) + belly + dhoti("#c8302b") + necklaces(long=False)
    return portrait(u, outer="#7a1f2b", inner="#f7d58a", glow="#ffb627", skin=skin, back=scatter_flowers(),
                    arms_back=[(L_BACK, "fist"), (R_BACK, "fist")], objects_back=o_axe(244, 200, 0.9) + o_noose(56, 202, 0.9),
                    hair_col="#00000000", body=body, head=head, head_top=crown,
                    arms_front=[([SL, (64, 324), (108, 330)], "fist"), (R_RAISE, "palm")],
                    objects_front=o_modak(108, 316, 0.9), bottom=mouse(232, 338, 0.8))

def shiva():
    u, skin = "sh", "#a9c9e0"
    body = tiger_skin() + rudraksha() + snake_neck()
    return portrait(u, outer="#1f2850", inner="#33427a", glow="#9fd3f2", skin=skin, back=mountains(260, "#5a6fa8", "#e8f3ff") + stars(),
                    hair_col="#3b2a1e", body=body,
                    face_kw={"iris": "#1b2a3a", "lips": "#8f4a5a"}, forehead=tilak_shaiva(112) + '<ellipse cx="150" cy="104" rx="3" ry="6" fill="#c62a24" stroke="#7a1414"/>',
                    head_top=jata(u),
                    arms_front=[([SL, (62, 326), (86, 292)], "fist"), (R_LAP, "palm")],
                    objects_front=o_trishul(86, 290, 1.0) + o_damaru(97, 244, 0.8))

def parvati():
    u, skin = "pa", "#f2c8a4"
    body = female_cloth("#2e8b57", "#2e8b57", border="#ffcf3f") + necklaces(long=True)
    return portrait(u, outer="#2b5d3a", inner="#d8ecd2", glow="#ffcf6b", skin=skin, female=True, hair_female_back=True,
                    back=mountains(250, "#9fb7c9"), body=body, face_kw={"lips": "#c0392b"},
                    forehead=female_hair(sindoor=True) + bindi(),
                    head_top=crown_small(u, 100),
                    arms_front=[(L_RAISE, "fist"), (R_LAP, "palm")],
                    objects_front=o_lotus(90, 266, 1.0))

def vishnu():
    u, skin = "vi", "#3f63a8"
    body = male_cloth("#ffcf3f", waist="#ffcf3f") + necklaces(long=True, garland=["#ff7a3d", "#ffd23f", "#e86b92", "#ffffff"])
    return portrait(u, outer="#0b4f5c", inner="#fbeccd", glow="", skin=skin, behind_head=shesha(u),
                    arms_back=[(L_BACK, "fist"), (R_BACK, "fist")], objects_back=o_conch(56, 194, 1.1) + o_chakra(244, 192, 1.0),
                    body=body, face_kw={"iris": "#120c08", "lips": "#7a2f45"}, forehead=male_hairline() + tilak_v(108),
                    head_top=crown_tall(u, 106, 70),
                    arms_front=[([SL, (60, 326), (94, 320)], "fist"), (R_RAISE, "palm")],
                    objects_front=o_gada(94, 302, 0.85) + o_lotus(232, 286, 0.75))

def lakshmi():
    u, skin = "la", "#f3c9a0"
    body = female_cloth("#c8102e", "#c8102e", border="#ffcf3f") + necklaces(long=True)
    return portrait(u, outer="#7a1f2b", inner="#fde3e8", glow="#ffcf6b", skin=skin, female=True, hair_female_back=True,
                    arms_back=[(L_BACK, "fist"), (R_BACK, "fist")], objects_back=o_lotus(56, 194, 1.1) + o_lotus(244, 194, 1.1),
                    body=body, forehead=female_hair(sindoor=True) + bindi(), head_top=crown_small(u, 100),
                    arms_front=[(L_LAP, "fist"), (R_RAISE, "palm")],
                    objects_front=o_coins(210, 290), bottom=lotus_seat(338))

def brahma():
    u, skin = "br", "#e7a96a"
    beard = f'<path d="M122 150 C122 190 136 210 150 214 C164 210 178 190 178 150 C170 172 160 178 150 178 C140 178 130 172 122 150Z" fill="#f4f1ea" stroke="#c9c2b4" stroke-width="1.5"/>'
    side = []
    for dx, fl in ((-46, 1), (46, -1)):
        side.append(f'<g transform="translate({dx} 6)"><g transform="translate(150 0) scale({0.82*fl} 0.82) translate(-150 0)">'
                    f'<path d="{FACE}" fill="{skin}" stroke="{shade(skin,0.7)}" stroke-width="2"/>'
                    f'<path d="M122 150 C122 190 136 210 150 214 C164 210 178 190 178 150 C170 172 160 178 150 178 C140 178 130 172 122 150Z" fill="#f4f1ea"/>'
                    f'<path d="M126 141 Q136 133 146 141 Q136 146 126 141Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><circle cx="137" cy="140" r="3" fill="{INK}"/>'
                    f'{crown_tall(u+str(fl), 106, 56).replace("url(#"+u+str(fl)+"gold)", "url(#"+u+"gold)")}</g></g>')
    body = male_cloth("#e0552a", waist="#e0552a") + necklaces(long=True)
    return portrait(u, outer="#7a3b16", inner="#fff1d0", glow="#ffcf6b", skin=skin, behind_head="".join(side), hair_col="#e8e4dc",
                    arms_back=[(L_BACK, "fist"), (R_BACK, "fist")], objects_back=o_book(56, 196, 1.0) + o_mala(244, 190, 1.0),
                    body=body, face_kw={"beard": beard}, forehead=male_hairline("#d9d2c5") + tilak_v(108),
                    head_top=crown_tall(u, 106, 62),
                    arms_front=[(L_LAP, "fist"), (R_RAISE, "palm")],
                    objects_front=o_kalash(116, 316, 0.85), bottom=swan(240, 334, 0.7) + lotus_seat(346))

def saraswati():
    u, skin = "sa", "#f6d6b8"
    veena = ('<g transform="rotate(-30 150 300)"><rect x="44" y="294" width="212" height="10" rx="5" fill="#8a4a1c" stroke="#5a2e10"/>'
             '<circle cx="64" cy="310" r="24" fill="#c98e45" stroke="#7a4a1c" stroke-width="2"/><circle cx="234" cy="310" r="17" fill="#c98e45" stroke="#7a4a1c" stroke-width="2"/>'
             '<path d="M64 296 H248 M64 299 H248" stroke="#f4efe6" stroke-width=".9"/>' + "".join(f'<rect x="{98+k*16}" y="291" width="3" height="16" fill="{GOLD}"/>' for k in range(8)) +
             '<path d="M248 294 C260 290 266 280 260 272" stroke="#8a4a1c" stroke-width="5" fill="none"/></g>')
    body = female_cloth("#f2efe6", "#fbfbf7", border="#e0a92b") + necklaces(long=True)
    return portrait(u, outer="#1f5f8f", inner="#d9eef7", glow="#fff3c4", skin=skin, female=True, hair_female_back=True,
                    back=lotus_seat(350),
                    arms_back=[(L_BACK, "fist"), (R_BACK, "fist")], objects_back=o_book(56, 196, 1.0) + o_mala(244, 190, 1.0),
                    body=body, forehead=female_hair() + bindi(), head_top=crown_small(u, 100),
                    arms_front=[([SL, (66, 326), (122, 334)], "fist"), ([SR, (236, 320), (200, 290)], "fist")],
                    objects_front=veena, bottom=swan(244, 338, 0.7))

def rama():
    """Rama: blue skin, tall crown, curly shoulder-length hair, yellow clothes, the great bow and an arrow, quiver on his back."""
    u, skin = "ra", "#3d6f9e"
    quiver = ('<g transform="translate(92 214) rotate(-24)"><rect x="-10" y="-46" width="20" height="92" rx="5" fill="#8a4a1c" stroke="#5a2e10" stroke-width="1.5"/>'
              f'<rect x="-11" y="-40" width="22" height="5" fill="{GOLD}"/><rect x="-11" y="30" width="22" height="5" fill="{GOLD}"/>'
              + "".join(f'<path d="M{dx} -46 V-62" stroke="#7a3b16" stroke-width="2.4"/><path d="M{dx} -62 l-4 -8 M{dx} -62 l4 -8 M{dx} -56 l-4 -8 M{dx} -56 l4 -8" stroke="#d9381e" stroke-width="2.2"/>' for dx in (-5, 0, 5)) + '</g>')
    bow = ('<g transform="translate(212 262) scale(-1.06 1.06)"><path d="M0 -100 C-34 -52 -34 52 0 100" stroke="#7a3b16" stroke-width="6" fill="none" stroke-linecap="round"/>'
           f'<path d="M0 -100 V100" stroke="#f4efe6" stroke-width="1.4"/><circle cy="-100" r="3.5" fill="{GOLD}"/><circle cy="100" r="3.5" fill="{GOLD}"/>'
           f'<path d="M-6 -88 C-18 -60 -22 -30 -24 -10" stroke="{GOLD}" stroke-width="2" fill="none"/><rect x="-30" y="-9" width="10" height="18" rx="3" fill="{GOLD}"/></g>')
    body = male_cloth("#ffcf3f", waist="#ffcf3f") + necklaces(long=True, garland=["#ffd23f", "#ffffff", "#ff7a3d"])
    return portrait(u, outer="#b4561d", inner="#ffe3b0", glow="#ffcf6b", skin=skin, behind_head=quiver,
                    body=body, face_kw={"iris": "#120c08", "lips": "#7a2f45"}, forehead=male_hairline() + tilak_v(108),
                    head_top=crown_tall(u, 106, 66),
                    arms_front=[(L_RAISE, "palm"), ([SR, (244, 318), (236, 266)], "fist")],
                    over=bow + fist(236, 266, skin))

def sita():
    """Sita: queen of Ayodhya in a red sari with the pallu over her head, a small crown, nose ring, holding the wedding garland."""
    u, skin = "si", "#f3c9a2"
    veil = ('<path d="M94 270 C84 168 100 74 150 66 C200 74 216 168 206 270 Z" fill="#c8102e" stroke="#8a0d20" stroke-width="1.5"/>'
            '<path d="M98 268 C90 172 104 80 150 72 C196 80 210 172 202 268" stroke="#ffcf3f" stroke-width="5" fill="none"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#ffcf3f"/>' for x, y in [(104, 120), (100, 170), (100, 220), (196, 120), (200, 170), (200, 220), (126, 86), (174, 86)]))
    nath = '<circle cx="158" cy="158" r="7" fill="none" stroke="#f2c14e" stroke-width="2"/><circle cx="161" cy="164" r="2" fill="#fff"/><path d="M165 154 Q178 150 184 160" stroke="#f2c14e" stroke-width="1.2" fill="none"/>'
    pts = quad_pts((112, 300), (150, 384), (188, 300), 13)
    varmala = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{c}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{shade(c,0.75)}"/>'
                      for (x, y), c in zip(pts, ["#e63946", "#fffaf0", "#ffd23f"] * 5))
    body = female_cloth("#f0a830", "#c8102e", border="#ffcf3f") + necklaces(long=True)
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="5" transform="rotate({r} {x} {y})" fill="#3f7d3a"/>' for x, y, r in [(46, 110, 30), (60, 96, -20), (254, 110, -30), (240, 96, 20), (40, 170, 60), (260, 170, -60)])
    blossoms = "".join(o_flower(x, y, 0.7, "#f26a1b") for x, y in [(52, 124), (248, 124), (48, 186), (252, 186)])
    return portrait(u, outer="#7a1f2b", inner="#fff0d8", glow="#ffcf6b", skin=skin, female=True, hair_female_back=True,
                    back=leaves + blossoms, behind_head=veil, body=body,
                    forehead=female_hair(sindoor=True) + bindi() + nath,
                    head_top=crown_small(u, 100),
                    arms_front=[([SL, (70, 330), (112, 300)], "fist"), ([SR, (230, 330), (188, 300)], "fist")],
                    objects_front=varmala + fist(112, 300, skin) + fist(188, 300, skin))

def hanuman():
    """Hanuman: a monkey face with the big puffed jaw his name means, orange skin, crown, mace on his shoulder, the mountain held high, and a tail."""
    u, skin = "ha", "#e8742a"
    out = shade(skin, 0.66)
    muzzle = "#f7c08a"
    head = (f'<ellipse cx="110" cy="140" rx="11" ry="14" fill="{skin}" stroke="{out}" stroke-width="2"/><ellipse cx="111" cy="141" rx="6" ry="8" fill="{muzzle}"/>'
            f'<ellipse cx="190" cy="140" rx="11" ry="14" fill="{skin}" stroke="{out}" stroke-width="2"/><ellipse cx="189" cy="141" rx="6" ry="8" fill="{muzzle}"/>'
            f'<circle cx="108" cy="160" r="6" fill="none" stroke="{GOLD}" stroke-width="3"/><circle cx="192" cy="160" r="6" fill="none" stroke="{GOLD}" stroke-width="3"/>'
            f'<path d="M116 134 C114 104 132 94 150 94 C168 94 186 104 184 134 C184 148 180 156 174 162 L126 162 C120 156 116 148 116 134Z" fill="{skin}" stroke="{out}" stroke-width="2"/>'
            f'<path d="M124 146 C122 128 136 122 150 130 C164 122 178 128 176 146 C172 156 160 158 150 156 C140 158 128 156 124 146Z" fill="{muzzle}"/>'
            f'<path d="M112 160 C104 180 118 206 150 208 C182 206 196 180 188 160 C178 150 164 150 150 154 C136 150 122 150 112 160Z" fill="{muzzle}" stroke="{out}" stroke-width="2"/>'
            f'<path d="M122 120 Q136 110 148 120 M152 120 Q164 110 178 120" stroke="#7a3b16" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<circle cx="137" cy="138" r="7" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/><circle cx="138" cy="138" r="3.8" fill="{INK}"/><circle cx="139" cy="137" r="1.1" fill="#fff"/>'
            f'<circle cx="163" cy="138" r="7" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/><circle cx="162" cy="138" r="3.8" fill="{INK}"/><circle cx="163" cy="137" r="1.1" fill="#fff"/>'
            f'<path d="M150 146 V158" stroke="{out}" stroke-width="1.6"/><ellipse cx="145" cy="162" rx="3" ry="2" fill="{out}"/><ellipse cx="155" cy="162" rx="3" ry="2" fill="{out}"/>'
            f'<path d="M126 182 Q150 196 174 182" stroke="#7a2c0c" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
            f'<path d="M132 184 Q150 192 168 184 Q150 188 132 184Z" fill="#fffaf0"/>'
            f'<path d="M118 172 Q122 180 128 182 M182 172 Q178 180 172 182" stroke="{out}" stroke-width="1.6" fill="none"/>'
            f'<path d="M150 104 V122" stroke="#d9381e" stroke-width="5" stroke-linecap="round"/>')
    tail = ('<path d="M100 362 C56 352 36 300 46 252 C54 214 34 186 46 158 C56 136 82 140 76 160 C72 172 60 168 62 160" '
            f'stroke="{out}" stroke-width="15" fill="none" stroke-linecap="round"/>'
            '<path d="M100 362 C56 352 36 300 46 252 C54 214 34 186 46 158 C56 136 82 140 76 160 C72 172 60 168 62 160" '
            f'stroke="{skin}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    body = male_cloth("#d9381e", sash=False, waist="#d9381e") + necklaces(long=True, garland=["#ff7a3d", "#ffd23f"])
    clouds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="12" fill="#ffffff" opacity=".75"/>' for x, y, rx in [(70, 84, 26), (92, 74, 20), (238, 252, 26), (256, 244, 18), (214, 92, 22)])
    return portrait(u, outer="#1f5f8f", inner="#bfe3f7", glow="#ffb627", skin=skin, back=clouds + tail,
                    hair_col="#00000000", body=body, head=head, head_top=crown_tall(u, 102, 58),
                    arms_front=[([SL, (64, 326), (102, 306)], "fist"), ([SR, (258, 244), (238, 204)], "fist")],
                    objects_front=o_gada(92, 287, 1.1, -28) + fist(102, 306, skin) + o_mountain(238, 180, 0.85))

def krishna():
    u, skin = "kr", "#2f4f8f"
    flute = (f'<g><rect x="110" y="164" width="140" height="7" rx="3.5" fill="#c98e45" stroke="#7a4a1c" stroke-width="1.2"/>'
             + "".join(f'<circle cx="{170+k*12}" cy="167.5" r="1.6" fill="#5a2e10"/>' for k in range(6)) +
             f'<path d="M110 164 v7 M246 164 v7" stroke="{RED}" stroke-width="3"/><path d="M246 170 c4 10 -2 16 -6 20" stroke="{RED}" stroke-width="2" fill="none"/></g>')
    body = male_cloth("#ffcf3f", waist="#ffcf3f") + necklaces(long=True, garland=["#ffd23f", "#ff7a3d", "#ffffff", "#e86b92"])
    cows = '<g opacity=".9">' + "".join(f'<g transform="translate({x} 318)"><ellipse cx="0" cy="0" rx="22" ry="12" fill="#f4efe6" stroke="#9b8f86"/><circle cx="-22" cy="-8" r="8" fill="#f4efe6" stroke="#9b8f86"/><path d="M-26 -16 l-4 -6 M-18 -16 l2 -6" stroke="#9b8f86" stroke-width="2"/><path d="M-12 10 v10 M12 10 v10" stroke="#9b8f86" stroke-width="3"/></g>' for x in (44, 270)) + '</g>'
    return portrait(u, outer="#1f5f3a", inner="#dcefd0", glow="#ffd56b", skin=skin, back=cows + stars("#ffffff"),
                    body=body, face_kw={"iris": "#120c08", "lips": "#7a2f45"}, forehead=male_hairline() + tilak_v(108),
                    head_top=crown_small(u, 104) + peacock_feather(168, 62, 28),
                    arms_front=[([SL, (64, 226), (170, 174)], "fist"), ([SR, (252, 226), (220, 174)], "fist")],
                    over=flute + fist(170, 174, skin) + fist(220, 174, skin))

def radha():
    u, skin = "rd", "#f4cda8"
    odhni = ('<path d="M98 262 C90 170 104 84 150 78 C196 84 210 170 202 262 L188 262 C190 176 180 112 150 106 C120 112 110 176 112 262Z" fill="#2f5fa8" stroke="#1b3a6b" stroke-width="1.5"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#ffd23f"/>' for x, y in [(110, 150), (106, 190), (104, 230), (190, 150), (194, 190), (196, 230), (130, 92), (170, 92), (150, 84)]) +
             '<path d="M112 262 C110 176 120 110 150 104 C180 110 190 176 188 262" stroke="#ffd23f" stroke-width="3.5" fill="none"/>')
    nath = '<circle cx="158" cy="158" r="7" fill="none" stroke="#f2c14e" stroke-width="2"/><circle cx="161" cy="164" r="2" fill="#fff"/><path d="M165 154 Q178 150 184 160" stroke="#f2c14e" stroke-width="1.2" fill="none"/>'
    body = female_cloth("#e75a8a", "#e75a8a", border="#ffd23f") + necklaces(long=True)
    return portrait(u, outer="#8f2a5a", inner="#ffe3ee", glow="#ffd56b", skin=skin, female=True, hair_female_back=True,
                    back=scatter_flowers(("#e86b92", "#ffd23f", "#ffffff")), body=body,
                    forehead=female_hair() + bindi() + odhni + nath,
                    arms_front=[(L_LAP, "fist"), (R_RAISE, "fist")],
                    objects_front=o_lotus(210, 270, 0.9, "#e86b92") + o_flower(116, 322, 1.1, "#ff7a3d"))

def durga():
    u, skin = "du", "#f0bf8e"
    extra = [([(100, 262), (46, 284), (40, 252)], "fist"), ([(100, 258), (46, 238), (52, 190)], "fist"), ([(104, 252), (76, 214), (86, 160)], "fist"),
             ([(200, 262), (254, 284), (260, 252)], "fist"), ([(200, 258), (254, 238), (248, 190)], "fist"), ([(196, 252), (224, 214), (214, 160)], "fist")]
    objs = (o_trishul(52, 188, 0.72) + o_chakra(86, 150, 0.8) + o_sword(40, 252, 0.72, -40) + o_conch(214, 150, 0.95)
            + o_bow(248, 190, 0.55) + o_bell(258, 250, 0.95))
    body = female_cloth("#d22b2b", "#d22b2b", border="#ffd23f") + necklaces(long=True, garland=["#ffd23f", "#ff7a3d"])
    return portrait(u, outer="#8a1515", inner="#ffe0c2", glow="#ffb627", skin=skin, female=True, hair_female_back=True,
                    arms_back=extra, objects_back=objs, body=body,
                    forehead=female_hair(sindoor=True) + bindi() + '<ellipse cx="150" cy="116" rx="2.4" ry="5" fill="#c62a24"/>',
                    head_top=crown_tall(u, 102, 66),
                    arms_front=[(L_LAP, "fist"), (R_RAISE, "palm")],
                    objects_front=o_lotus(116, 320, 0.8, "#f48fb1"), bottom=lion(240, 330, 0.72))

def kali():
    u, skin = "ka", "#2a3a66"
    wild = "M150 70 " + " ".join(f"L{150 + 96*math.cos(a):.0f} {140 + 104*math.sin(a):.0f} L{150 + 70*math.cos(a+0.14):.0f} {140 + 78*math.sin(a+0.14):.0f}" for a in [math.pi + k*math.pi/9 for k in range(-1, 11)]) + " Z"
    tongue = '<path d="M144 168 Q150 166 156 168 L156 184 Q150 194 144 184Z" fill="#d6283a" stroke="#8a1020" stroke-width="1.2"/>'
    body = ('<path d="M86 362 C90 342 112 330 150 328 C188 330 210 342 214 362Z" fill="#c8102e"/><path d="M90 348 Q150 334 210 348" stroke="#ffd23f" stroke-width="3" fill="none"/>'
            + necklaces(long=True, garland=["#ffffff", "#e63946"]))
    return portrait(u, outer="#4a0d14", inner="#f7b2a0", glow="#ff7a3d", skin=skin, female=True,
                    behind_head=f'<path d="{wild}" fill="#0e0b14"/>',
                    arms_back=[(L_BACK, "fist"), (R_BACK, "palm")], objects_back=o_sword(56, 200, 0.9, -20),
                    hair_col="#0e0b14", hair_female_back=True, body=body,
                    face_kw={"eye_col": "#0e0b14", "iris": "#b3122a", "lips": "#8a1020", "blush": False},
                    forehead=female_hair("#0e0b14") + '<ellipse cx="150" cy="116" rx="3" ry="7" fill="#d6283a" stroke="#fff" stroke-width="1"/>' + '<path d="M162 96 A10 10 0 1 0 166 112 A8 8 0 1 1 162 96Z" fill="#fffbe0"/>',
                    head_top=tongue,
                    arms_front=[(L_LAP, "palm"), (R_LAP, "fist")],
                    objects_front=o_flower(186, 322, 1.0, "#ff7a3d"))

def ganga():
    u, skin = "gg", "#f3d0b0"
    body = female_cloth("#1f8f8a", "#2aa198", border="#ffd23f") + necklaces(long=True)
    return portrait(u, outer="#0b4f5c", inner="#d6f1f4", glow="#fff3c4", skin=skin, female=True, hair_female_back=True,
                    back=waves(292, "#4aa3d8"), body=body, forehead=female_hair() + bindi("#1f8f8a") + crown_small(u, 100),
                    arms_front=[(L_LAP, "fist"), (R_RAISE, "fist")],
                    objects_front=o_kalash(116, 316, 1.0) + o_lotus(210, 270, 0.9, "#f48fb1"),
                    bottom=makara(150, 338, 0.9))

PORTRAITS = {"ganesha": ganesha, "shiva": shiva, "parvati": parvati, "vishnu": vishnu, "lakshmi": lakshmi, "brahma": brahma,
             "saraswati": saraswati, "rama": rama, "sita": sita, "hanuman": hanuman, "krishna": krishna, "radha": radha,
             "durga": durga, "kali": kali, "ganga": ganga}
