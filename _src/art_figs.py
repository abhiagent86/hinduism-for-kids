"""Full-body figures of the gods and goddesses, in the same temple-arch frame as before.

Heads, crowns, faces and held objects come from art_gods (drawn in its 300x360 head-and-shoulders
coordinates, centred on the face at 150,140) and are placed here with hk(), scaled down to sit on
full standing or seated bodies. Everything is original SVG.
"""
import math
from art_gods import (shade, frame_open, frame_close, halo, face, ears, back_hair, female_hair, bindi, tilak_v, tilak_shaiva,
                      crown_tall, crown_small, male_hairline, jata, snake_neck, quad_pts, FACE, GOLD, GOLD_D, INK, RED,
                      fist, palm, o_conch, o_chakra, o_gada, o_lotus, o_trishul, o_damaru, o_book, o_mala, o_kalash, o_modak,
                      o_axe, o_noose, o_coins, o_sword, o_bell, o_mountain, o_flower, o_bow, mouse, swan, lion, makara, waves,
                      mountains, stars, scatter_flowers, peacock_feather)

# ------------------------------------------------------------------ placing old-scale parts
def hk(cx, cy, k, inner):
    """Place content drawn around (150,140) in art_gods coordinates at (cx,cy), scaled by k."""
    return f'<g transform="translate({cx} {cy}) scale({k}) translate(-150 -140)">{inner}</g>'

def at(x, y, k, inner, rot=0):
    """Place content drawn around (0,0) at (x,y)."""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})">{inner}</g>'

def fist_s(x, y, skin, k=0.6):
    return hk(x, y, k, fist(150, 140, skin))

def palm_s(x, y, skin, k=0.6, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k}) translate(-150 -140)">{palm(150, 140, skin)}</g>'

def arm(pts, skin, w=12, bangle=True):
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    s = (f'<path d="{d}" stroke="{shade(skin,0.7)}" stroke-width="{w+3}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="{d}" stroke="{skin}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if bangle:
        (ex, ey), (hx, hy) = pts[-2], pts[-1]
        dx, dy = hx - ex, hy - ey
        L = math.hypot(dx, dy) or 1
        bx, by = hx - dx / L * 9, hy - dy / L * 9
        nx, ny = -dy / L * w * 0.55, dx / L * w * 0.55
        s += f'<path d="M{bx-nx:.1f} {by-ny:.1f} L{bx+nx:.1f} {by+ny:.1f}" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>'
        # armlet near the shoulder
        (sx, sy), (ex2, ey2) = pts[0], pts[1]
        dx, dy = ex2 - sx, ey2 - sy
        L = math.hypot(dx, dy) or 1
        ax, ay = sx + dx / L * 16, sy + dy / L * 16
        nx, ny = -dy / L * w * 0.55, dx / L * w * 0.55
        s += f'<path d="M{ax-nx:.1f} {ay-ny:.1f} L{ax+nx:.1f} {ay+ny:.1f}" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>'
    return s

def hand(pts, skin, kind="fist", w=12, rot=0):
    x, y = pts[-1]
    h = fist_s(x, y, skin) if kind == "fist" else palm_s(x, y, skin, rot=rot)
    return arm(pts, skin, w) + h

# ------------------------------------------------------------------ geometry
HC_STAND = (150, 92)      # face centre, standing figures
HC_SIT = (150, 104)       # face centre, seated figures
K = 0.58                  # head scale

M_TORSO = ("M142 122 C136 130 124 132 114 134 C106 136 102 142 102 152 C102 166 110 180 122 198 "
           "L178 198 C190 180 198 166 198 152 C198 142 194 136 186 134 C176 132 164 130 158 122Z")
F_TORSO = ("M144 122 C139 130 131 132 124 134 C116 136 112 142 112 152 C112 164 118 176 128 194 "
           "L172 194 C182 176 188 164 188 152 C188 142 184 136 176 134 C169 132 161 130 156 122Z")

def neck(skin, dy=0, female=False):
    x, w = (145, 10) if female else (143, 14)
    return f'<rect x="{x}" y="{108+dy}" width="{w}" height="22" rx="5" fill="{skin}" stroke="{shade(skin,0.72)}" stroke-width="1.5"/>'

def torso(skin, female=False, dy=0, chest=True):
    d = F_TORSO if female else M_TORSO
    s = f'<path d="{d}" fill="{skin}" stroke="{shade(skin,0.72)}" stroke-width="1.8"/>'
    if not female and chest:
        s += f'<path d="M124 158 Q136 166 147 160 M176 158 Q164 166 153 160" stroke="{shade(skin,0.78)}" stroke-width="1.6" fill="none" stroke-linecap="round"/><path d="M147 184 q3 3 6 0" stroke="{shade(skin,0.72)}" stroke-width="1.4" fill="none"/>'
    return f'<g transform="translate(0 {dy})">{s}</g>' if dy else s

def thread(dy=0):
    return f'<path d="M180 136 Q160 170 124 {196+dy}" transform="translate(0 {dy})" stroke="#fffaf0" stroke-width="1.6" fill="none"/>'

def uttariya(col, dy=0):
    """A scarf over the shoulders whose ends hang down beside the body."""
    s = (f'<path d="M104 140 C112 132 124 132 132 138 C124 150 118 170 114 196 L104 236 L96 234 L104 194 C106 170 104 152 104 140Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.2"/>'
         f'<path d="M196 140 C188 132 176 132 168 138 C176 150 182 170 186 196 L196 236 L204 234 L196 194 C194 170 196 152 196 140Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.2"/>')
    return f'<g transform="translate(0 {dy})">{s}</g>' if dy else s

def chain(dy=0, long=True):
    s = f'<path d="M136 130 Q150 146 164 130" stroke="{GOLD}" stroke-width="3" fill="none"/><circle cx="150" cy="140" r="3.4" fill="{RED}" stroke="{GOLD}" stroke-width="1.5"/>'
    if long:
        pts = quad_pts((130, 136), (150, 196), (170, 136), 13)
        s += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="{GOLD}"/>' for x, y in pts) + f'<path d="M150 164 l-4 7 l4 6 l4 -6Z" fill="{GOLD}" stroke="{GOLD_D}" stroke-width=".8"/>'
    return f'<g transform="translate(0 {dy})">{s}</g>' if dy else s

def garland(cols, bottom=262, top=136, w=34, r=4.2, n=27, dy=0):
    cy = 2 * bottom - top
    pts = quad_pts((150 - w, top + dy), (150, cy + dy), (150 + w, top + dy), n)
    return "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{cols[i % len(cols)]}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r*0.35:.1f}" fill="{shade(cols[i % len(cols)],0.75)}"/>' for i, (x, y) in enumerate(pts))

def dhoti(col, pleat, border=GOLD, sash=None, hem=312, short=False):
    """Standing dhoti (pitambar) from the waist to the ankles, with central pleats and a waist sash."""
    h = 258 if short else hem
    sash = sash or shade(col, 0.82)
    return (f'<path d="M120 192 L180 192 C186 226 190 {h-40} 192 {h} Q172 {h+6} 156 {h} L150 {h-20} L144 {h} Q128 {h+6} 108 {h} C110 {h-40} 114 226 120 192Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.5"/>'
            f'<path d="M108 {h} Q128 {h+6} 144 {h} M156 {h} Q172 {h+6} 192 {h}" stroke="{border}" stroke-width="3" fill="none"/>'
            f'<path d="M144 198 L156 198 L158 {h-24} L150 {h-14} L142 {h-24}Z" fill="{pleat}"/>'
            f'<path d="M146 206 l8 6 l-8 6 l8 6 l-8 6 l8 6 l-8 6" stroke="{border}" stroke-width="1.3" fill="none"/>'
            f'<path d="M118 188 Q150 198 182 188 L182 200 Q150 210 118 200Z" fill="{sash}" stroke="{shade(sash,0.7)}" stroke-width="1"/>'
            f'<path d="M126 202 L120 244 L130 246 L134 204Z M174 202 L180 244 L170 246 L166 204Z" fill="{sash}" stroke="{shade(sash,0.7)}" stroke-width="1"/>'
            f'<path d="M118 194 Q150 204 182 194" stroke="{border}" stroke-width="2" fill="none"/>')

def feet(skin, y=318, spread=15, anklet=True, w=10):
    s = ""
    for x, d in ((150 - spread, -1), (150 + spread, 1)):
        s += f'<ellipse cx="{x + d*3}" cy="{y}" rx="{w}" ry="5.5" fill="{skin}" stroke="{shade(skin,0.7)}" stroke-width="1.4"/>'
        if anklet:
            s += f'<path d="M{x-6} {y-6} Q{x} {y-3} {x+6} {y-6}" stroke="{GOLD}" stroke-width="2.4" fill="none"/>'
    return s

def blouse(col, border=GOLD):
    return (f'<path d="M116 140 C120 134 128 132 136 132 Q150 144 164 132 C172 132 180 134 184 140 C188 152 186 162 182 170 Q150 178 118 170 C114 162 112 152 116 140Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.4"/>'
            f'<path d="M119 168 Q150 176 181 168" stroke="{border}" stroke-width="2" fill="none"/>')

def skirt(col, border=GOLD, hem=316):
    pleats = "".join(f'<path d="M{150+dx} 200 L{150+dx*2.1:.0f} {hem-10}" stroke="{shade(col,0.82)}" stroke-width="1.4"/>' for dx in (-12, -6, 0, 6, 12))
    return (f'<path d="M126 188 L174 188 C184 234 194 278 202 {hem} L98 {hem} C106 278 116 234 126 188Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.5"/>'
            + pleats +
            f'<path d="M99 {hem-9} L201 {hem-9} L202 {hem} L98 {hem}Z" fill="{border}"/>'
            f'<path d="M124 192 Q150 200 176 192" stroke="{border}" stroke-width="2.4" fill="none"/>')

def pallu(col, border=GOLD, veil=False):
    """The loose end of the sari: across the chest from the right hip to the left shoulder, and hanging down the back."""
    s = (f'<path d="M184 138 C196 154 202 200 198 262 L186 262 C190 210 188 170 176 146Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.3"/>'
         f'<path d="M190 150 C198 190 198 230 194 262" stroke="{border}" stroke-width="2.4" fill="none"/>'
         f'<path d="M160 132 C172 132 182 136 186 144 L132 194 L120 194 L122 184Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.3"/>'
         f'<path d="M162 134 L122 186" stroke="{border}" stroke-width="2.6" fill="none"/>')
    return s

def veil_back(col, border=GOLD, dy=0):
    """A sari end drawn over the back of the head, falling to the shoulders (drawn behind the head)."""
    cx, cy = 150, HC_STAND[1] + dy
    return (f'<path d="M{cx-34} {cy+56} C{cx-42} {cy+10} {cx-34} {cy-44} {cx} {cy-50} C{cx+34} {cy-44} {cx+42} {cy+10} {cx+34} {cy+56}Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.3"/>'
            f'<path d="M{cx-31} {cy+54} C{cx-38} {cy+10} {cx-31} {cy-40} {cx} {cy-46} C{cx+31} {cy-40} {cx+38} {cy+10} {cx+31} {cy+54}" stroke="{border}" stroke-width="2.6" fill="none"/>')

def lotus_base(y=330, w=60, cols=("#f48fb1", "#e86b92"), stroke="#c2185b"):
    n = 7
    pet = []
    for k in range(n):
        x = 150 - w + (2 * w) * k / (n - 1)
        h = 22 - abs(k - 3) * 3
        pet.append(f'<path d="M{x:.1f} {y+12} C{x-12:.1f} {y+4} {x-10:.1f} {y-h+6} {x:.1f} {y-h} C{x+10:.1f} {y-h+6} {x+12:.1f} {y+4} {x:.1f} {y+12}Z" fill="{cols[k % 2]}" stroke="{stroke}" stroke-width="1"/>')
    return (f'<ellipse cx="150" cy="{y+12}" rx="{w+18}" ry="7" fill="#3f7d3a" opacity=".85"/>' + "".join(pet))

def crossed_legs(col, skin, border=GOLD, dy=0, wide=82):
    """Seated cross-legged: a broad lap of cloth with both soles turned up."""
    y = 250 + dy
    s = (f'<path d="M{150-wide} {y+16} C{150-wide+6} {y-18} {150-40} {y-28} 150 {y-24} C190 {y-28} {150+wide-6} {y-18} {150+wide} {y+16} '
         f'C{150+wide+2} {y+34} {150+wide-16} {y+42} 150 {y+42} C{150-wide+16} {y+42} {150-wide-2} {y+34} {150-wide} {y+16}Z" fill="{col}" stroke="{shade(col,0.7)}" stroke-width="1.6"/>'
         f'<path d="M{150-wide+8} {y+30} Q150 {y+50} {150+wide-8} {y+30}" stroke="{border}" stroke-width="3" fill="none"/>'
         f'<path d="M{150-wide+14} {y+6} Q{150-30} {y+18} 150 {y+12} Q{150+30} {y+18} {150+wide-14} {y+6}" stroke="{shade(col,0.78)}" stroke-width="1.5" fill="none"/>')
    for x, r in ((122, -24), (178, 24)):
        s += (f'<ellipse cx="{x}" cy="{y+4}" rx="16" ry="7.5" transform="rotate({r} {x} {y+4})" fill="{skin}" stroke="{shade(skin,0.7)}" stroke-width="1.4"/>'
              f'<ellipse cx="{x}" cy="{y+4}" rx="10" ry="4" transform="rotate({r} {x} {y+4})" fill="#f2a1a1" opacity=".55"/>')
    return s

def aura(uid, cy=200, rx=110, ry=150):
    return f'<ellipse cx="150" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#{uid}halo)" opacity=".35"/>'

def ground(col="#e9d2a6", y=330):
    return f'<ellipse cx="150" cy="{y+8}" rx="120" ry="16" fill="{col}" opacity=".6"/>'

def head_halo(uid, glow, cy, r=46, petals=16):
    return halo(uid, cx=150, cy=cy, r=r, petals=petals, col=glow)

# ------------------------------------------------------------------ assembler
def figure(uid, *, outer, inner, glow, skin, female=False, seated=False, back="", behind="", hair="", arms_back=(), objects_back="",
           lower="", upper="", head="", arms_front=(), objects_front="", base="", over="", torso_kw=None, aw=None):
    hc = HC_SIT if seated else HC_STAND
    dy = hc[1] - HC_STAND[1]
    aw = aw or (10 if female else 12)
    s = [frame_open(uid, outer, inner, glow or "#ffd56b"), back, aura(uid, cy=hc[1] + 110), head_halo(uid, glow or "#ffd56b", hc[1]) if glow else "", behind]
    for pts, kind, *rot in arms_back:
        s.append(hand(pts, skin, kind, aw, rot[0] if rot else 0))
    s.append(objects_back)
    s.append(hair)
    s.append(base)
    s.append(lower)
    s.append(neck(skin, dy, female))
    s.append(torso(skin, female, dy, **(torso_kw or {})))
    s.append(upper)
    s.append(head)
    for pts, kind, *rot in arms_front:
        s.append(hand(pts, skin, kind, aw, rot[0] if rot else 0))
    s.append(objects_front)
    s.append(over)
    s.append(frame_close(uid))
    return "".join(s)

def std_head(skin, *, female=False, seated=False, hair_col="#1d1410", face_kw=None, forehead="", top="", earrings=True):
    hc = HC_SIT if seated else HC_STAND
    inner = (ears(skin) if earrings else "") + face(skin, female=female, **(face_kw or {})) + forehead + top
    return hk(hc[0], hc[1], K, inner)

def std_hair(female=False, seated=False, col="#1d1410"):
    hc = HC_SIT if seated else HC_STAND
    return hk(hc[0], hc[1], K, back_hair(col, female=female))

# ================================================================== the figures
def bow(xs, top, bot, bulge, col="#7a3b16"):
    mid = (top + bot) / 2
    return (f'<path d="M{xs} {top} C{xs+bulge*1.35:.0f} {top+(bot-top)*0.25:.0f} {xs+bulge*1.35:.0f} {top+(bot-top)*0.75:.0f} {xs} {bot}" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<path d="M{xs} {top} V{bot}" stroke="#f4efe6" stroke-width="1.2"/><circle cx="{xs}" cy="{top}" r="3" fill="{GOLD}"/><circle cx="{xs}" cy="{bot}" r="3" fill="{GOLD}"/>'
            f'<path d="M{xs+4} {top+14} C{xs+bulge} {top+40} {xs+bulge*1.0:.0f} {mid-20} {xs+bulge*1.0:.0f} {mid-8}" stroke="{GOLD}" stroke-width="1.6" fill="none"/>')

def quiver(x, y, rot=-22):
    arrows = "".join(f'<path d="M{dx} -40 V-54" stroke="#7a3b16" stroke-width="2"/><path d="M{dx} -54 l-3.5 -7 M{dx} -54 l3.5 -7 M{dx} -49 l-3.5 -7 M{dx} -49 l3.5 -7" stroke="#d9381e" stroke-width="2"/>' for dx in (-4, 0, 4))
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-8" y="-40" width="16" height="76" rx="4" fill="#8a4a1c" stroke="#5a2e10" stroke-width="1.3"/>'
            f'<rect x="-9" y="-34" width="18" height="4" fill="{GOLD}"/><rect x="-9" y="24" width="18" height="4" fill="{GOLD}"/>{arrows}</g>')

SL, SR = (112, 142), (188, 142)          # male shoulders (standing)
FSL, FSR = (120, 142), (180, 142)        # female shoulders (standing)

def rama():
    u, skin = "ra", "#3d6f9e"
    head = std_head(skin, face_kw={"iris": "#120c08", "lips": "#7a2f45"}, forehead=male_hairline() + tilak_v(108), top=crown_tall(u, 106, 66))
    lower = dhoti("#ffcf3f", "#f28c28", sash="#d9381e") + feet(skin)
    upper = thread() + chain() + garland(["#ffd23f", "#ffffff", "#ff7a3d"], bottom=258)
    return figure(u, outer="#b4561d", inner="#ffe3b0", glow="#ffcf6b", skin=skin, back=ground("#e2c48c"),
                  behind=quiver(110, 112), hair=std_hair(), lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (96, 186), (106, 158)], "palm"), ([SR, (212, 180), (222, 212)], "fist")],
                  over=bow(204, 70, 330, 22) + fist_s(222, 212, skin))

def parvati():
    u, skin = "pa", "#f2c8a4"
    head = std_head(skin, female=True, face_kw={"lips": "#c0392b"}, forehead=female_hair(sindoor=True) + bindi(), top=crown_small(u, 100))
    lower = skirt("#2e8b57", "#ffcf3f") + feet(skin, y=320, spread=12, w=8)
    upper = blouse("#c8102e", "#ffcf3f") + pallu("#2e8b57", "#ffcf3f") + chain(long=True)
    return figure(u, outer="#2b5d3a", inner="#d8ecd2", glow="#ffcf6b", skin=skin, female=True, back=mountains(250, "#9fb7c9"),
                  hair=std_hair(female=True), lower=lower, upper=upper, head=head, base=lotus_base(326, 54),
                  arms_front=[([FSL, (106, 184), (114, 158)], "palm"), ([FSR, (194, 184), (188, 160)], "fist")],
                  objects_front=o_lotus(188, 148, 0.75))

def _ganesha_head(skin):
    out = shade(skin, 0.68)
    return (f'<path d="M98 104 C70 96 60 130 66 160 C72 190 96 200 116 188 C112 160 110 130 116 110Z" fill="{skin}" stroke="{out}" stroke-width="2"/>'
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

def ganesha():
    u, skin = "ga", "#f3a46a"
    out = shade(skin, 0.68)
    dy = HC_SIT[1] - HC_STAND[1]
    head = hk(150, HC_SIT[1] + 6, 0.62, _ganesha_head(skin) + crown_tall(u, 100, 62))
    belly = (f'<ellipse cx="150" cy="{196+dy}" rx="42" ry="34" fill="{skin}" stroke="{out}" stroke-width="1.8"/><path d="M147 {200+dy} q3 3 6 0" stroke="{out}" stroke-width="1.6" fill="none"/>'
             f'<path d="M110 {200+dy} Q150 {222+dy} 190 {200+dy}" stroke="#3f8f4f" stroke-width="4" fill="none"/>')
    sash = f'<path d="M112 {150+dy} L124 {142+dy} L190 {206+dy} L182 {214+dy}Z" fill="#f28c28" stroke="#b55d12" stroke-width="1.2"/>'
    upper = sash + belly + chain(dy, long=False)
    lower = crossed_legs("#c8302b", skin, dy=dy)
    s2 = lambda p: (p[0], p[1] + dy)
    return figure(u, outer="#7a1f2b", inner="#f7d58a", glow="#ffb627", skin=skin, seated=True, back=scatter_flowers(),
                  arms_back=[([s2(SL), (80, 150 + dy), (76, 112 + dy)], "fist"), ([s2(SR), (220, 150 + dy), (224, 112 + dy)], "fist")],
                  objects_back=o_axe(76, 104 + dy, 0.6) + o_noose(224, 108 + dy, 0.6),
                  base=lotus_base(312, 84), lower=lower, upper=upper, head=head, torso_kw={"chest": False},
                  arms_front=[([s2(SL), (96, 196 + dy), (108, 168 + dy)], "palm"), ([s2(SR), (210, 196 + dy), (182, 228 + dy)], "fist")],
                  objects_front=o_modak(182, 216 + dy, 0.6), over=mouse(240, 314, 0.55))


def s2(p, dy=12):
    return (p[0], p[1] + dy)

DY = HC_SIT[1] - HC_STAND[1]

def legs(skin, top=252, bot=314):
    out = shade(skin, 0.7)
    return (f'<path d="M126 {top} C124 {top+22} 130 {top+34} 132 {bot} L146 {bot} C146 {top+34} 150 {top+20} 148 {top}Z" fill="{skin}" stroke="{out}" stroke-width="1.5"/>'
            f'<path d="M174 {top} C176 {top+22} 170 {top+34} 168 {bot} L154 {bot} C154 {top+34} 150 {top+20} 152 {top}Z" fill="{skin}" stroke="{out}" stroke-width="1.5"/>'
            f'<path d="M132 {top+30} q6 -4 12 0 M156 {top+30} q6 -4 12 0" stroke="{out}" stroke-width="1.2" fill="none"/>')

def elephant(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><ellipse cx="0" cy="0" rx="26" ry="16" fill="#b8b2ad" stroke="#7d7670" stroke-width="1.4"/>'
            '<circle cx="22" cy="-8" r="13" fill="#b8b2ad" stroke="#7d7670" stroke-width="1.4"/><path d="M14 -12 C4 -16 4 0 14 2" fill="#a59e98"/>'
            '<path d="M32 -6 C40 -14 40 -30 32 -40" stroke="#b8b2ad" stroke-width="7" fill="none" stroke-linecap="round"/>'
            '<path d="M32 -42 C28 -54 16 -58 8 -54 M32 -42 C30 -56 22 -64 12 -66" stroke="#7fc3ea" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            '<circle cx="26" cy="-11" r="1.8" fill="#222"/><path d="M28 -2 l6 4" stroke="#fffaf0" stroke-width="2.4" stroke-linecap="round"/>'
            '<rect x="-20" y="10" width="8" height="14" rx="3" fill="#b8b2ad"/><rect x="10" y="10" width="8" height="14" rx="3" fill="#b8b2ad"/>'
            f'<path d="M-14 -16 Q0 -22 14 -16 L10 -4 Q0 -8 -10 -4Z" fill="{RED}"/><path d="M-12 -10 Q0 -14 12 -10" stroke="{GOLD}" stroke-width="2" fill="none"/></g>')

def lion_body(x=150, y=282):
    """A lion seen from the side, head turned to the viewer, for Durga to ride."""
    col, out = "#e9a646", "#a8641e"
    legs = ""
    for lx, back in ((70, True), (96, True), (188, False), (212, False)):
        legs += (f'<path d="M{lx} {y+8} C{lx-3} {y+24} {lx+1} {y+36} {lx-1} {y+46} L{lx+15} {y+46} C{lx+15} {y+34} {lx+18} {y+22} {lx+16} {y+8}Z" fill="{shade(col,0.92) if back else col}" stroke="{out}" stroke-width="1.4"/>'
                 f'<ellipse cx="{lx+7}" cy="{y+47}" rx="10" ry="4.5" fill="{col}" stroke="{out}" stroke-width="1.3"/>'
                 f'<path d="M{lx+3} {y+49} v-3 M{lx+7} {y+50} v-3 M{lx+11} {y+49} v-3" stroke="{out}" stroke-width="1"/>')
    return (f'<path d="M60 {y-6} C36 {y-12} 30 {y-40} 44 {y-54} C50 {y-60} 58 {y-56} 54 {y-50}" stroke="{out}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<path d="M60 {y-6} C36 {y-12} 30 {y-40} 44 {y-54} C50 {y-60} 58 {y-56} 54 {y-50}" stroke="{col}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
            f'<path d="M48 {y-60} c-8 -2 -10 -12 -2 -14 c2 6 8 6 10 4 c0 6 -2 10 -8 10Z" fill="#a85a14"/>'
            + legs +
            f'<path d="M58 {y-2} C56 {y-26} 74 {y-36} 98 {y-34} C130 {y-32} 166 {y-40} 196 {y-42} C222 {y-44} 240 {y-24} 236 {y} '
            f'C232 {y+20} 214 {y+26} 194 {y+22} C164 {y+18} 128 {y+22} 100 {y+24} C74 {y+26} 60 {y+16} 58 {y-2}Z" fill="{col}" stroke="{out}" stroke-width="1.6"/>'
            f'<path d="M110 {y+14} Q150 {y+22} 190 {y+12}" stroke="{shade(col,1.25)}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            + lion(x + 74, y - 34, 0.82))

def lying_shiva(y=330):
    sk, out = "#a9c9e0", "#6f8ea6"
    return (f'<path d="M86 {y-12} C120 {y-20} 200 {y-20} 236 {y-10} C242 {y-6} 242 {y+6} 236 {y+8} C200 {y+12} 120 {y+12} 86 {y+10}Z" fill="{sk}" stroke="{out}" stroke-width="1.5"/>'
            f'<path d="M150 {y-14} C164 {y-16} 186 {y-16} 200 {y-13} L204 {y+9} C186 {y+11} 164 {y+11} 148 {y+10}Z" fill="#e98a2a"/>'
            + "".join(f'<path d="M{x} {y-10} q4 6 0 12" stroke="#3b2414" stroke-width="2" fill="none"/>' for x in (160, 174, 188)) +
            f'<path d="M58 {y-20} C46 {y-26} 44 {y-6} 56 {y+4} L72 {y+2} Z" fill="#3b2a1e"/>'
            f'<ellipse cx="74" cy="{y-4}" rx="15" ry="14" fill="{sk}" stroke="{out}" stroke-width="1.5"/>'
            f'<path d="M68 {y-8} q3 2 6 0 M76 {y-10} q3 2 6 0" stroke="{INK}" stroke-width="1.3" fill="none"/><path d="M70 {y+2} q5 4 10 0" stroke="#8f4a5a" stroke-width="1.4" fill="none"/>'
            f'<path d="M100 {y-14} q10 6 22 0" stroke="#3f8f4f" stroke-width="3" fill="none"/>')

def _hanuman_head(skin):
    out = shade(skin, 0.66); muzzle = "#f7c08a"
    return (f'<ellipse cx="110" cy="140" rx="11" ry="14" fill="{skin}" stroke="{out}" stroke-width="2"/><ellipse cx="111" cy="141" rx="6" ry="8" fill="{muzzle}"/>'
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
            f'<path d="M150 104 V122" stroke="#d9381e" stroke-width="5" stroke-linecap="round"/>')

def _closed_eyes(skin):
    lid = "M123 143 Q136 127 149 143 Q136 139 123 143Z"
    from art_gods import mirror_path
    return (f'<path d="{lid}" fill="{skin}"/><path d="{mirror_path(lid)}" fill="{skin}"/>'
            f'<path d="M125 141 Q136 146 147 141" stroke="{INK}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
            f'<path d="M175 141 Q164 146 153 141" stroke="{INK}" stroke-width="1.8" fill="none" stroke-linecap="round"/>')

def shiva():
    u, skin = "sh", "#a9c9e0"
    hc = HC_SIT
    third = '<ellipse cx="150" cy="104" rx="3" ry="6" fill="#c62a24" stroke="#7a1414"/>'
    head = hk(hc[0], hc[1], K, ears(skin) + face(skin, iris="#1b2a3a", lips="#8f4a5a") + _closed_eyes(skin) + tilak_shaiva(112) + third + jata(u) + snake_neck())
    beads = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="#7a3b16" stroke="#4a220c" stroke-width=".8"/>' for x, y in quad_pts((128, 148), (150, 214), (172, 148), 15))
    tiger = crossed_legs("#e98a2a", skin, border="#a85a14", dy=DY) + "".join(f'<path d="M{x} {262+DY+(k%2)*6} q6 -5 11 2" stroke="#3b2414" stroke-width="2.6" fill="none"/>' for k, x in enumerate(range(84, 216, 16)))
    rock = f'<path d="M48 330 C60 296 100 292 150 296 C200 292 240 296 252 330 Z" fill="#8a93a6" stroke="#5f6779" stroke-width="1.5"/><path d="M70 318 q20 -8 40 -2 M180 314 q20 -6 40 2" stroke="#6f778a" stroke-width="2" fill="none"/>'
    return figure(u, outer="#1f2850", inner="#33427a", glow="#9fd3f2", skin=skin, seated=True, back=mountains(250, "#5a6fa8", "#e8f3ff") + stars(),
                  hair=std_hair(seated=True, col="#3b2a1e"), base=rock, lower=tiger, upper=beads, head=head,
                  arms_front=[([s2(SL), (96, 206 + DY), (96, 244 + DY)], "fist"), ([s2(SR), (204, 206 + DY), (204, 244 + DY)], "fist")],
                  objects_back=o_trishul(54, 236, 1.1) + o_damaru(66, 190, 0.7))

def vishnu():
    from art_gods import shesha
    u, skin = "vi", "#3f63a8"
    head = std_head(skin, face_kw={"iris": "#120c08", "lips": "#7a2f45"}, forehead=male_hairline() + tilak_v(108), top=crown_tall(u, 106, 70))
    lower = dhoti("#ffcf3f", "#f28c28", sash="#d9381e") + feet(skin)
    upper = thread() + chain() + garland(["#ff7a3d", "#ffd23f", "#e86b92", "#ffffff"], bottom=270)
    return figure(u, outer="#0b4f5c", inner="#fbeccd", glow="", skin=skin, back=waves(296, "#7fb8d8"),
                  behind=hk(150, 92, K, shesha(u)), hair=std_hair(), base=lotus_base(326, 58),
                  arms_back=[([(118, 146), (80, 146), (74, 108)], "fist"), ([(182, 146), (220, 146), (226, 108)], "fist")],
                  objects_back=o_chakra(74, 96, 0.62) + o_conch(226, 96, 0.75),
                  lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (96, 186), (104, 162)], "fist"), ([SR, (206, 184), (214, 214)], "fist")],
                  objects_front=o_lotus(104, 150, 0.7) + o_gada(214, 266, 0.8, 180))

def lakshmi():
    u, skin = "la", "#f3c9a0"
    head = std_head(skin, female=True, forehead=female_hair(sindoor=True) + bindi(), top=crown_small(u, 100))
    lower = skirt("#c8102e", "#ffcf3f") + feet(skin, y=320, spread=12, w=8)
    upper = blouse("#e0a020", "#c8102e") + pallu("#c8102e", "#ffcf3f") + chain()
    return figure(u, outer="#7a1f2b", inner="#fde3e8", glow="#ffcf6b", skin=skin, female=True,
                  back=scatter_flowers(("#f48fb1", "#ffd23f", "#ffffff")),
                  arms_back=[([(126, 146), (90, 144), (86, 108)], "fist"), ([(174, 146), (210, 144), (214, 108)], "fist")],
                  objects_back=o_lotus(86, 96, 0.7) + o_lotus(214, 96, 0.7),
                  hair=std_hair(female=True), base=lotus_base(326, 66), lower=lower, upper=upper, head=head,
                  arms_front=[([FSL, (104, 184), (108, 212)], "palm", 180), ([FSR, (196, 184), (188, 198)], "fist")],
                  objects_front=o_coins(108, 206) + o_kalash(192, 186, 0.55))

def brahma():
    u, skin = "br", "#e7a96a"
    hc = HC_SIT
    beard = f'<path d="M122 150 C122 190 136 210 150 214 C164 210 178 190 178 150 C170 172 160 178 150 178 C140 178 130 172 122 150Z" fill="#f4f1ea" stroke="#c9c2b4" stroke-width="1.5"/>'
    side = []
    for dx, fl in ((-46, 1), (46, -1)):
        side.append(f'<g transform="translate({dx} 6)"><g transform="translate(150 0) scale({0.82*fl} 0.82) translate(-150 0)">'
                    f'<path d="{FACE}" fill="{skin}" stroke="{shade(skin,0.7)}" stroke-width="2"/>'
                    f'<path d="M122 150 C122 190 136 210 150 214 C164 210 178 190 178 150 C170 172 160 178 150 178 C140 178 130 172 122 150Z" fill="#f4f1ea"/>'
                    f'<path d="M126 141 Q136 133 146 141 Q136 146 126 141Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/><circle cx="137" cy="140" r="3" fill="{INK}"/>'
                    f'{crown_tall(u+str(fl), 106, 56).replace("url(#"+u+str(fl)+"gold)", "url(#"+u+"gold)")}</g></g>')
    head = hk(hc[0], hc[1], K, ears(skin) + face(skin, beard=beard) + male_hairline("#d9d2c5") + tilak_v(108) + crown_tall(u, 106, 62))
    upper = thread(DY) + chain(DY)
    return figure(u, outer="#7a3b16", inner="#fff1d0", glow="#ffcf6b", skin=skin, seated=True,
                  behind=hk(hc[0], hc[1], K, "".join(side)), hair=std_hair(seated=True, col="#e8e4dc"),
                  arms_back=[([s2((118, 146)), (80, 150 + DY), (76, 114 + DY)], "fist"), ([s2((182, 146)), (220, 150 + DY), (224, 114 + DY)], "fist")],
                  objects_back=o_book(76, 104 + DY, 0.6) + o_mala(224, 92 + DY, 0.65),
                  base=lotus_base(312, 84), lower=crossed_legs("#e0552a", skin, dy=DY), upper=upper, head=head,
                  arms_front=[([s2(SL), (96, 196 + DY), (106, 170 + DY)], "palm"), ([s2(SR), (210, 196 + DY), (186, 230 + DY)], "fist")],
                  objects_front=o_kalash(188, 218 + DY, 0.55), over=swan(244, 308, 0.5))

def saraswati():
    u, skin = "sa", "#f6d6b8"
    hc = HC_SIT
    head = hk(hc[0], hc[1], K, ears(skin) + face(skin, female=True) + female_hair() + bindi() + crown_small(u, 100))
    veena = ('<g transform="rotate(-36 150 236)"><rect x="56" y="231" width="196" height="8" rx="4" fill="#8a4a1c" stroke="#5a2e10"/>'
             '<circle cx="72" cy="244" r="20" fill="#c98e45" stroke="#7a4a1c" stroke-width="1.6"/><circle cx="232" cy="244" r="13" fill="#c98e45" stroke="#7a4a1c" stroke-width="1.6"/>'
             '<path d="M72 233 H246 M72 235.5 H246" stroke="#f4efe6" stroke-width=".8"/>' + "".join(f'<rect x="{100+k*14}" y="228" width="2.4" height="13" fill="{GOLD}"/>' for k in range(8)) +
             '<path d="M246 231 C256 228 260 220 256 214" stroke="#8a4a1c" stroke-width="4" fill="none"/></g>')
    upper = f'<g transform="translate(0 {DY})">' + blouse("#f0c24b", "#e0a92b") + pallu("#fbfbf7", "#e0a92b") + '</g>' + chain(DY)
    return figure(u, outer="#1f5f8f", inner="#d9eef7", glow="#fff3c4", skin=skin, female=True, seated=True,
                  hair=std_hair(female=True, seated=True),
                  arms_back=[([s2((126, 146)), (90, 150 + DY), (86, 114 + DY)], "fist"), ([s2((174, 146)), (210, 150 + DY), (214, 114 + DY)], "fist")],
                  objects_back=o_book(86, 104 + DY, 0.6) + o_mala(214, 92 + DY, 0.65),
                  base=lotus_base(312, 84, cols=("#ffffff", "#f6d2e0"), stroke="#c9a2b4"), lower=crossed_legs("#fbfbf7", skin, border="#e0a92b", dy=DY),
                  upper=upper, head=head,
                  arms_front=[([s2(FSL), (104, 200 + DY), (126, 224 + DY)], "fist"), ([s2(FSR), (204, 186 + DY), (192, 168 + DY)], "fist")],
                  objects_front=veena + fist_s(126, 224 + DY, skin) + fist_s(192, 168 + DY, skin), over=swan(246, 310, 0.5))

def sita():
    u, skin = "si", "#f3c9a2"
    nath = '<circle cx="158" cy="158" r="7" fill="none" stroke="#f2c14e" stroke-width="2"/><circle cx="161" cy="164" r="2" fill="#fff"/><path d="M165 154 Q178 150 184 160" stroke="#f2c14e" stroke-width="1.2" fill="none"/>'
    head = std_head(skin, female=True, forehead=female_hair(sindoor=True) + bindi() + nath, top=crown_small(u, 100))
    lower = skirt("#c8102e", "#ffcf3f") + feet(skin, y=320, spread=12, w=8)
    upper = blouse("#f0a830", "#c8102e") + pallu("#c8102e", "#ffcf3f") + chain()
    pts = quad_pts((132, 178), (150, 250), (168, 178), 11)
    varmala = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.4" fill="{c}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="1.5" fill="{shade(c,0.75)}"/>' for (x, y), c in zip(pts, ["#e63946", "#fffaf0", "#ffd23f"] * 4))
    leaves = "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="5" transform="rotate({r} {x} {y})" fill="#3f7d3a"/>' for x, y, r in [(46, 110, 30), (60, 96, -20), (254, 110, -30), (240, 96, 20), (40, 170, 60), (260, 170, -60)])
    blossoms = "".join(o_flower(x, y, 0.7, "#f26a1b") for x, y in [(52, 124), (248, 124), (48, 186), (252, 186)])
    return figure(u, outer="#7a1f2b", inner="#fff0d8", glow="#ffcf6b", skin=skin, female=True, back=leaves + blossoms + ground("#e9c99a"),
                  behind=veil_back("#c8102e", "#ffcf3f"), hair=std_hair(female=True), lower=lower, upper=upper, head=head,
                  arms_front=[([FSL, (110, 188), (132, 178)], "fist"), ([FSR, (190, 188), (168, 178)], "fist")],
                  objects_front=varmala + fist_s(132, 178, skin) + fist_s(168, 178, skin))

def hanuman():
    u, skin = "ha", "#e8742a"
    head = hk(150, 92, 0.6, _hanuman_head(skin) + crown_tall(u, 100, 58))
    out = shade(skin, 0.66)
    tail = ('<path d="M138 232 C96 244 50 236 46 196 C42 160 70 150 66 126 C64 112 48 112 52 124" ' f'stroke="{out}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            '<path d="M138 232 C96 244 50 236 46 196 C42 160 70 150 66 126 C64 112 48 112 52 124" ' f'stroke="{skin}" stroke-width="6.5" fill="none" stroke-linecap="round"/>')
    lower = legs(skin) + dhoti("#d9381e", "#ffcf3f", sash="#ffcf3f", short=True) + feet(skin, anklet=False)
    upper = thread() + chain() + garland(["#ff7a3d", "#ffd23f"], bottom=236, w=30)
    clouds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="11" fill="#ffffff" opacity=".75"/>' for x, y, rx in [(70, 84, 24), (90, 76, 18), (238, 250, 24), (254, 242, 16), (210, 300, 22)])
    rock = '<path d="M84 338 C96 316 120 312 150 314 C182 312 206 316 216 338Z" fill="#9b8b78" stroke="#6b5d4e" stroke-width="1.4"/>'
    return figure(u, outer="#1f5f8f", inner="#bfe3f7", glow="#ffb627", skin=skin, back=clouds, behind=tail, base=rock,
                  lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (92, 182), (110, 164)], "fist"), ([SR, (222, 128), (214, 84)], "fist")],
                  objects_front=o_gada(98, 140, 0.95, -28) + fist_s(110, 164, skin) + o_mountain(214, 62, 0.72) + fist_s(214, 84, skin))

def krishna():
    u, skin = "kr", "#2f4f8f"
    head = std_head(skin, face_kw={"iris": "#120c08", "lips": "#7a2f45"}, forehead=male_hairline() + tilak_v(108), top=crown_small(u, 104) + peacock_feather(168, 62, 28))
    d = ('<path d="M120 192 L180 192 C184 236 178 280 170 312 Q156 318 146 312 L140 300 L134 312 Q124 316 116 310 C118 280 114 236 120 192Z" fill="#ffcf3f" stroke="#b9861f" stroke-width="1.5"/>'
         '<path d="M146 198 L156 198 L156 282 L150 292 L144 282Z" fill="#f28c28"/><path d="M147 206 l7 6 l-7 6 l7 6 l-7 6 l7 6" stroke="#ffcf3f" stroke-width="1.2" fill="none"/>'
         '<path d="M118 188 Q150 198 182 188 L182 200 Q150 210 118 200Z" fill="#2e8b57"/><path d="M174 202 L182 244 L172 246 L166 204Z" fill="#2e8b57"/>'
         '<path d="M116 310 Q124 316 134 312 M146 312 Q156 318 170 312" stroke="#d9381e" stroke-width="3" fill="none"/>')
    ft = (f'<ellipse cx="134" cy="320" rx="10" ry="5.5" fill="{skin}" stroke="{shade(skin,0.7)}" stroke-width="1.4"/>'
          f'<ellipse cx="160" cy="318" rx="9" ry="5" transform="rotate(-30 160 318)" fill="{skin}" stroke="{shade(skin,0.7)}" stroke-width="1.4"/>'
          f'<path d="M128 314 Q134 317 140 314 M156 312 Q161 315 166 311" stroke="{GOLD}" stroke-width="2.2" fill="none"/>')
    flute = (f'<g transform="rotate(8 110 110)"><rect x="56" y="106" width="96" height="5.5" rx="2.7" fill="#c98e45" stroke="#7a4a1c" stroke-width="1"/>'
             + "".join(f'<circle cx="{70+k*9}" cy="108.7" r="1.2" fill="#5a2e10"/>' for k in range(6)) +
             f'<path d="M56 106 v5.5" stroke="{RED}" stroke-width="2.4"/><path d="M58 111 c-2 8 2 12 6 14" stroke="{RED}" stroke-width="1.6" fill="none"/></g>')
    upper = thread() + chain() + garland(["#ffd23f", "#ff7a3d", "#ffffff", "#e86b92"], bottom=268)
    cow = ('<g transform="translate(236 292)"><ellipse cx="0" cy="0" rx="30" ry="17" fill="#f4efe6" stroke="#9b8f86" stroke-width="1.4"/><ellipse cx="-8" cy="-4" rx="9" ry="7" fill="#c9b8a6"/>'
           '<circle cx="-30" cy="-12" r="11" fill="#f4efe6" stroke="#9b8f86" stroke-width="1.4"/><path d="M-36 -22 l-5 -8 M-26 -22 l2 -8" stroke="#9b8f86" stroke-width="2.4"/>'
           '<circle cx="-34" cy="-12" r="1.6" fill="#222"/><path d="M-18 14 v18 M-6 14 v18 M12 14 v18 M22 14 v18" stroke="#9b8f86" stroke-width="4" stroke-linecap="round"/>'
           f'<path d="M30 -4 C40 0 40 14 36 22" stroke="#9b8f86" stroke-width="2" fill="none"/><circle cx="-30" cy="0" r="3" fill="{GOLD}"/></g>')
    return figure(u, outer="#1f5f3a", inner="#dcefd0", glow="#ffd56b", skin=skin, back=stars("#ffffff") + ground("#b9d99a") + cow,
                  hair=std_hair(), lower=d + ft, upper=upper, head=head,
                  arms_front=[([SL, (94, 160), (86, 118)], "fist"), ([SR, (176, 168), (124, 112)], "fist")],
                  over=flute + fist_s(86, 116, skin) + fist_s(124, 110, skin))

def radha():
    u, skin = "rd", "#f4cda8"
    nath = '<circle cx="158" cy="158" r="7" fill="none" stroke="#f2c14e" stroke-width="2"/><circle cx="161" cy="164" r="2" fill="#fff"/><path d="M165 154 Q178 150 184 160" stroke="#f2c14e" stroke-width="1.2" fill="none"/>'
    head = std_head(skin, female=True, forehead=female_hair() + bindi() + nath)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#ffd23f"/>' for x, y in [(122, 80), (178, 80), (150, 50), (118, 120), (182, 120), (120, 140), (180, 140)])
    lower = skirt("#e75a8a", "#ffd23f") + feet(skin, y=320, spread=12, w=8)
    upper = blouse("#ffd23f", "#e75a8a") + pallu("#2f5fa8", "#ffd23f") + chain()
    return figure(u, outer="#8f2a5a", inner="#ffe3ee", glow="#ffd56b", skin=skin, female=True, back=scatter_flowers(("#e86b92", "#ffd23f", "#ffffff")) + ground("#f4c6d8"),
                  behind=veil_back("#2f5fa8", "#ffd23f") + dots, hair=std_hair(female=True), lower=lower, upper=upper, head=head,
                  arms_front=[([FSL, (108, 186), (118, 208)], "fist"), ([FSR, (194, 182), (188, 158)], "fist")],
                  objects_front=o_flower(118, 200, 0.8, "#ff7a3d") + o_lotus(188, 146, 0.72, "#e86b92"))

def durga():
    u, skin = "du", "#f0bf8e"
    hc = HC_SIT
    head = hk(hc[0], hc[1], K, ears(skin) + face(skin, female=True) + female_hair(sindoor=True) + bindi() + '<ellipse cx="150" cy="116" rx="2.4" ry="5" fill="#c62a24"/>' + crown_tall(u, 102, 66))
    sh_l, sh_r = (122, 156), (178, 156)
    extra = [([sh_l, (78, 196), (56, 196)], "fist"), ([sh_l, (82, 160), (58, 140)], "fist"), ([sh_l, (98, 128), (86, 98)], "fist"),
             ([sh_r, (222, 196), (244, 196)], "fist"), ([sh_r, (218, 160), (242, 140)], "fist"), ([sh_r, (202, 128), (214, 98)], "fist")]
    objs = (o_sword(56, 196, 0.6, -60) + o_trishul(58, 150, 0.6) + o_chakra(86, 88, 0.55)
            + o_bell(244, 190, 0.8) + o_conch(242, 132, 0.7) + o_bow(214, 98, 0.35))
    lap = (f'<path d="M108 236 C120 222 180 222 192 236 L200 262 C186 270 160 272 150 300 L138 318 L124 316 L130 292 C118 280 104 270 108 236Z" fill="#d22b2b" stroke="#8a1515" stroke-width="1.4"/>'
           f'<path d="M126 314 L140 316 M110 250 Q150 262 196 252" stroke="#ffd23f" stroke-width="2.4" fill="none"/>'
           f'<ellipse cx="128" cy="322" rx="9" ry="5" fill="{skin}" stroke="{shade(skin,0.7)}" stroke-width="1.3"/><path d="M122 316 Q128 319 134 316" stroke="{GOLD}" stroke-width="2" fill="none"/>')
    upper = f'<g transform="translate(0 {DY})">' + blouse("#d22b2b", "#ffd23f") + pallu("#d22b2b", "#ffd23f") + '</g>' + garland(["#ffd23f", "#ff7a3d"], bottom=232, top=146, w=28, n=21)
    return figure(u, outer="#8a1515", inner="#ffe0c2", glow="#ffb627", skin=skin, female=True, seated=True,
                  hair=std_hair(female=True, seated=True), arms_back=extra, objects_back=objs,
                  base=lion_body(150, 286), lower=lap, upper=upper, head=head,
                  arms_front=[([s2(FSL), (100, 196 + DY), (110, 170 + DY)], "palm"), ([s2(FSR), (200, 196 + DY), (192, 174 + DY)], "fist")],
                  objects_front=o_lotus(192, 162 + DY, 0.62, "#f48fb1"))

def kali():
    u, skin = "ka", "#2a3a66"
    wild = "M150 70 " + " ".join(f"L{150 + 96*math.cos(a):.0f} {140 + 104*math.sin(a):.0f} L{150 + 70*math.cos(a+0.14):.0f} {140 + 78*math.sin(a+0.14):.0f}" for a in [math.pi + k*math.pi/9 for k in range(-1, 11)]) + " Z"
    tongue = '<path d="M144 168 Q150 166 156 168 L156 184 Q150 194 144 184Z" fill="#d6283a" stroke="#8a1020" stroke-width="1.2"/>'
    head = std_head(skin, female=True, face_kw={"eye_col": "#0e0b14", "iris": "#b3122a", "lips": "#8a1020", "blush": False},
                    forehead=female_hair("#0e0b14") + '<ellipse cx="150" cy="116" rx="3" ry="7" fill="#d6283a" stroke="#fff" stroke-width="1"/>' + '<path d="M162 96 A10 10 0 1 0 166 112 A8 8 0 1 1 162 96Z" fill="#fffbe0"/>',
                    top=tongue)
    lower = skirt("#c8102e", "#ffd23f", hem=312) + feet(skin, y=316, spread=12, w=8)
    upper = chain() + garland(["#ffffff", "#e63946"], bottom=250, w=30)
    return figure(u, outer="#4a0d14", inner="#f7b2a0", glow="#ff7a3d", skin=skin, female=True,
                  behind=hk(150, 92, K, f'<path d="{wild}" fill="#0e0b14"/>'), hair=std_hair(female=True, col="#0e0b14"),
                  arms_back=[([(126, 146), (88, 144), (80, 108)], "fist"), ([(174, 146), (212, 144), (220, 110)], "palm")],
                  objects_back=o_sword(80, 108, 0.7, -14),
                  base=lying_shiva(332), lower=lower, upper=upper, head=head,
                  arms_front=[([FSL, (104, 184), (108, 212)], "palm", 180), ([FSR, (196, 184), (190, 206)], "fist")],
                  objects_front=o_flower(190, 198, 0.8, "#ff7a3d"))

def ganga():
    u, skin = "gg", "#f3d0b0"
    head = std_head(skin, female=True, forehead=female_hair() + bindi("#1f8f8a"), top=crown_small(u, 100))
    lower = skirt("#2aa198", "#ffd23f", hem=304) + feet(skin, y=306, spread=12, w=8)
    upper = blouse("#1f8f8a", "#ffd23f") + pallu("#2aa198", "#ffd23f") + chain()
    return figure(u, outer="#0b4f5c", inner="#d6f1f4", glow="#fff3c4", skin=skin, female=True, back=waves(290, "#4aa3d8"),
                  hair=std_hair(female=True), base=makara(150, 318, 1.3), lower=lower, upper=upper, head=head,
                  arms_front=[([FSL, (104, 184), (112, 204)], "fist"), ([FSR, (194, 182), (188, 158)], "fist")],
                  objects_front=o_kalash(112, 196, 0.55) + o_lotus(188, 146, 0.72, "#f48fb1"))

def _peacock_fan(cx=150, cy=236, R=128):
    out = []
    for layer, (r, n, a0, a1) in enumerate(((R, 15, 196, 344), (R * 0.72, 11, 204, 336))):
        for k in range(n):
            a = math.radians(a0 + (a1 - a0) * k / (n - 1))
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            out.append(f'<path d="M{cx} {cy} L{x:.1f} {y:.1f}" stroke="#2f7d4f" stroke-width="2" opacity=".8"/>')
            for j in range(1, 6):
                t = j / 6
                bx, by = cx + r * t * math.cos(a), cy + r * t * math.sin(a)
                out.append(f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="7" ry="2.2" transform="rotate({math.degrees(a)+90:.0f} {bx:.1f} {by:.1f})" fill="#3f9a5a" opacity=".55"/>')
            rot = math.degrees(a) + 90
            out.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.0f})"><ellipse rx="11" ry="14" fill="#2f8a5a"/><ellipse rx="8" ry="10.5" fill="#d8b23a"/>'
                       f'<ellipse rx="6" ry="8" fill="#1d6fa8"/><ellipse cy="1" rx="3.4" ry="4.6" fill="#122a5c"/></g>')
    return "".join(out)

def _peacock(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})">'
            '<path d="M-30 6 C-60 10 -76 22 -86 34 L-60 30 C-50 22 -40 16 -28 14Z" fill="#2f8a5a"/>'
            '<circle cx="-78" cy="30" r="5" fill="#1d6fa8" stroke="#d8b23a" stroke-width="1.5"/><circle cx="-62" cy="25" r="4" fill="#1d6fa8" stroke="#d8b23a" stroke-width="1.2"/>'
            '<ellipse cx="-6" cy="6" rx="28" ry="16" fill="#1f5fa8" stroke="#163f73" stroke-width="1.4"/>'
            '<path d="M-14 0 Q-4 -6 8 0 Q-4 4 -14 0Z" fill="#2f8a5a" opacity=".8"/>'
            '<path d="M14 -2 C20 -18 16 -34 22 -44 C26 -50 34 -48 34 -42 C30 -34 28 -22 24 -6Z" fill="#1f5fa8" stroke="#163f73" stroke-width="1.3"/>'
            '<circle cx="29" cy="-44" r="6" fill="#1f5fa8"/><path d="M34 -44 l8 2 l-8 3Z" fill="#e0a92b"/><circle cx="30" cy="-45" r="1.6" fill="#fff"/><circle cx="30.4" cy="-45" r=".8" fill="#111"/>'
            '<path d="M28 -50 l-3 -9 M31 -50 l0 -10 M34 -49 l3 -9" stroke="#163f73" stroke-width="1.2"/><circle cx="25" cy="-59" r="1.8" fill="#1f5fa8"/><circle cx="31" cy="-60" r="1.8" fill="#1f5fa8"/><circle cx="37" cy="-58" r="1.8" fill="#1f5fa8"/>'
            '<path d="M-10 20 v14 M2 20 v14" stroke="#c9a24a" stroke-width="2.4" stroke-linecap="round"/><path d="M-14 34 h8 M-2 34 h8" stroke="#c9a24a" stroke-width="2"/></g>')

def kartikeya():
    """Kartikeya (Skanda, Murugan): the young commander of the gods, with his spear (vel) and his peacock."""
    u, skin = "kt", "#f0b27a"
    head = std_head(skin, face_kw={"lips": "#a8454f"}, forehead=male_hairline() + tilak_shaiva(112) + '<circle cx="150" cy="116" r="3" fill="#c62a24"/>', top=crown_tall(u, 106, 66))
    lower = dhoti("#d9381e", "#ffcf3f", sash="#2e8b57") + feet(skin)
    upper = thread() + chain() + garland(["#ffd23f", "#ff7a3d", "#ffffff"], bottom=252)
    vel = ('<path d="M96 330 V78" stroke="#8a5a1c" stroke-width="5" stroke-linecap="round"/><path d="M96 330 V78" stroke="#c98e45" stroke-width="2.4"/>'
           f'<path d="M96 40 C108 54 108 70 96 82 C84 70 84 54 96 40Z" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="1.6"/><path d="M96 48 V76" stroke="{RED}" stroke-width="2"/>'
           f'<rect x="90" y="80" width="12" height="6" rx="2" fill="{GOLD}" stroke="{GOLD_D}"/><circle cx="96" cy="92" r="3" fill="{RED}"/>')
    return figure(u, outer="#145c4f", inner="#e6f5ef", glow="#ffd56b", skin=skin, back=ground("#d9c79a"),
                  behind=_peacock_fan(), hair=std_hair(), lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (90, 188), (97, 168)], "fist"), ([SR, (206, 186), (196, 158)], "palm")],
                  objects_front=vel + fist_s(97, 168, skin), over=_peacock(236, 304, 0.95, flip=False))

def _old_face(skin, female):
    beard = '<path d="M122 152 C122 192 136 210 150 214 C164 210 178 192 178 152 C170 172 160 178 150 178 C140 178 130 172 122 152Z" fill="#f4f1ea" stroke="#c9c2b4" stroke-width="1.5"/>'
    hair = (female_hair("#e8e4dc") if female else male_hairline("#d9d2c5"))
    lines = '<path d="M134 112 q16 -6 32 0 M138 120 q12 -4 24 0" stroke="#c48a64" stroke-width="1.6" fill="none"/>'
    return ears(skin) + face(skin, female=female, beard=None if female else beard, lips="#a8454f", blush=False) + _closed_eyes(skin) + hair + lines

def shravan():
    """Shravan Kumar carrying his blind parents in two baskets on a pole across his shoulders."""
    u, skin = "sv", "#e7b48a"
    bun = '<circle cx="150" cy="92" r="15" fill="#1d1410"/><path d="M138 100 q12 -6 24 0" stroke="#f28c28" stroke-width="3" fill="none"/>'
    head = std_head(skin, face_kw={"lips": "#a8454f"}, forehead=male_hairline() + tilak_v(108), top=bun)
    lower = legs(skin) + dhoti("#fffaf0", "#f2d9b0", border="#f28c28", sash="#f28c28", short=True) + feet(skin, anklet=False)
    pole = ('<path d="M30 132 Q150 142 270 132" stroke="#8a6a2c" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<path d="M30 132 Q150 142 270 132" stroke="#c9a65a" stroke-width="4" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M{x} {131+0.0008*(x-150)**2*-1+6:.0f} v-7" stroke="#8a6a2c" stroke-width="2"/>' for x in (60, 110, 190, 240)))
    upper = thread() + '<path d="M104 140 C110 132 122 132 130 138 L120 200 L110 198Z" fill="#f28c28" opacity=".9"/>' + pole
    def basket(cx, female):
        sk = "#e9bf98"
        body = (f'<ellipse cx="{cx}" cy="214" rx="20" ry="11" fill="{"#e9733a" if female else "#fffaf0"}" stroke="#a8641e" stroke-width="1.2"/>'
                + hk(cx, 190, 0.34, _old_face(sk, female)))
        ropes = "".join(f'<path d="M{cx} 132 L{cx+dx} 212" stroke="#7a5a2c" stroke-width="1.6"/>' for dx in (-28, 28))
        bask = (f'<path d="M{cx-30} 212 L{cx+30} 212 L{cx+24} 262 L{cx-24} 262Z" fill="#c98e45" stroke="#7a4a1c" stroke-width="1.5"/>'
                + "".join(f'<path d="M{cx-29+k*0.6:.0f} {222+k*10} H{cx+29-k*0.6:.0f}" stroke="#a5702f" stroke-width="1.4"/>' for k in range(4))
                + "".join(f'<path d="M{cx+dx} 213 L{cx+dx*0.8:.0f} 261" stroke="#a5702f" stroke-width="1.2"/>' for dx in (-18, -6, 6, 18))
                + f'<rect x="{cx-32}" y="208" width="64" height="7" rx="3" fill="#a5702f" stroke="#7a4a1c"/>')
        return ropes + body + bask
    hills = '<path d="M34 250 Q80 200 130 246 Q180 196 230 244 Q250 226 266 236 L266 330 L34 330Z" fill="#cfe3b8" opacity=".7"/>'
    return figure(u, outer="#7a4a1c", inner="#fff1d0", glow="", skin=skin, back=hills + ground("#d9c79a"),
                  hair="", lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (90, 176), (84, 136)], "fist"), ([SR, (210, 176), (216, 136)], "fist")],
                  over=basket(66, False) + basket(234, True))

def sati():
    """Sati, Shiva's first wife (born again as Parvati): red sari, both hands holding a lotus in prayer, Kailash behind."""
    u, skin = "sa", "#f2c6a0"
    head = std_head(skin, female=True, face_kw={"lips": "#c0392b"}, forehead=female_hair(sindoor=True) + bindi(), top=crown_small(u, 100))
    lower = skirt("#b5172b", "#ffcf3f") + feet(skin, y=320, spread=12, w=8)
    upper = blouse("#f0a830", "#b5172b") + pallu("#b5172b", "#ffcf3f") + chain(long=True)
    blossoms = "".join(o_flower(x, y, 0.65, "#f26a8a") for x, y in [(54, 128), (246, 128), (48, 190), (252, 190)])
    return figure(u, outer="#8b1a2b", inner="#ffe9e2", glow="#ffcf6b", skin=skin, female=True,
                  back=mountains(250, "#b9c7d8") + blossoms, behind=veil_back("#b5172b", "#ffcf3f"),
                  hair=std_hair(female=True), lower=lower, upper=upper, head=head, base=lotus_base(326, 54),
                  arms_front=[([FSL, (112, 190), (138, 184)], "fist"), ([FSR, (188, 190), (162, 184)], "fist")],
                  objects_front=o_lotus(150, 170, 0.8) + fist_s(138, 184, skin) + fist_s(162, 184, skin))

# ---------------------------------------------------------------- Mahabharata cast
WHITE_BEARD = '<path d="M122 152 C122 196 136 216 150 220 C164 216 178 196 178 152 C170 172 160 178 150 178 C140 178 130 172 122 152Z" fill="#f4f1ea" stroke="#c9c2b4" stroke-width="1.5"/><path d="M134 168 Q150 160 166 168" stroke="#e2ddd2" stroke-width="3" fill="none"/>'

def arjuna():
    """Arjuna, the great archer, with his bow Gandiva."""
    u, skin = "aj", "#e2a878"
    head = std_head(skin, face_kw={"lips": "#a8454f"}, forehead=male_hairline() + tilak_v(108), top=crown_tall(u, 106, 66))
    lower = dhoti("#f4efe2", "#e2d6bc", border="#c9922f", sash="#d9381e") + feet(skin)
    upper = thread() + chain() + garland(["#ffd23f", "#ffffff", "#7cc4e8"], bottom=258)
    return figure(u, outer="#2b4a7a", inner="#e6eefc", glow="#ffcf6b", skin=skin, back=ground("#d9d2b4"),
                  behind=quiver(110, 112), hair=std_hair(), lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (96, 186), (106, 158)], "palm"), ([SR, (212, 180), (222, 212)], "fist")],
                  over=bow(204, 70, 330, 22, "#5a3a1a") + fist_s(222, 212, skin))

def bhima():
    """Bhima, the strongest Pandava, with his mace."""
    u, skin = "bh", "#c98a5a"
    head = std_head(skin, face_kw={"lips": "#8a3a3a"}, forehead=male_hairline() + tilak_v(108) + '<path d="M132 168 Q150 160 168 168" stroke="#1d1410" stroke-width="4" fill="none" stroke-linecap="round"/>', top=crown_small(u, 104))
    lower = dhoti("#d9381e", "#b52a14", border="#ffcf3f", sash="#ffcf3f") + feet(skin)
    upper = thread() + chain()
    return figure(u, outer="#7a1f2b", inner="#ffe6d6", glow="#ffb627", skin=skin, back=ground("#e2c48c"),
                  hair=std_hair(), lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (92, 186), (108, 166)], "fist"), ([SR, (222, 128), (214, 84)], "fist")],
                  objects_front=o_gada(214, 90, 1.05, 28) + fist_s(214, 84, skin) + fist_s(108, 166, skin))

def karna():
    """Karna, son of the Sun, born with golden armour and earrings."""
    u, skin = "ka", "#e7b48a"
    kundala = f'<circle cx="114" cy="160" r="9" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="2"/><circle cx="186" cy="160" r="9" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="2"/><circle cx="114" cy="160" r="3.5" fill="{RED}"/><circle cx="186" cy="160" r="3.5" fill="{RED}"/>'
    head = std_head(skin, face_kw={"lips": "#a8454f"}, forehead=male_hairline() + tilak_v(108), top=crown_tall(u, 106, 66) + kundala, earrings=False)
    armour = (f'<path d="M116 150 C130 144 170 144 184 150 L182 204 C170 212 130 212 118 204Z" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="2"/>'
              f'<circle cx="150" cy="176" r="12" fill="#ffd34d" stroke="{GOLD_D}" stroke-width="1.6"/>'
              + "".join(f'<path d="M150 176 l{dx} {dy}" stroke="{GOLD_D}" stroke-width="1.4"/>' for dx, dy in [(0, -20), (16, -12), (16, 12), (0, 20), (-16, 12), (-16, -12)]))
    lower = dhoti("#ffcf3f", "#e0a82a", border="#d9381e", sash="#d9381e") + feet(skin)
    sun = '<circle cx="150" cy="110" r="96" fill="#ffd34d" opacity=".35"/>' + "".join(f'<path d="M150 110 L{150+120*__import__("math").cos(a/57.3):.0f} {110+120*__import__("math").sin(a/57.3):.0f}" stroke="#ffcf4d" stroke-width="5" opacity=".45"/>' for a in range(0, 360, 30))
    return figure(u, outer="#b4561d", inner="#fff1d0", glow="#ffd34d", skin=skin, back=sun + ground("#e9c99a"),
                  behind=quiver(110, 112), hair=std_hair(), lower=lower, upper=armour + chain(), head=head,
                  arms_front=[([SL, (96, 186), (106, 158)], "palm"), ([SR, (212, 180), (222, 212)], "fist")],
                  over=bow(204, 70, 330, 22, "#7a3b16") + fist_s(222, 212, skin))

def duryodhana():
    """Duryodhana, eldest of the Kauravas, proud and jealous, with his mace."""
    u, skin = "du", "#e2a878"
    brows = '<path d="M123 124 L146 132 M177 124 L154 132" stroke="#1d1410" stroke-width="4" stroke-linecap="round"/>'
    head = std_head(skin, face_kw={"lips": "#7a2f45"}, forehead=male_hairline() + brows + '<path d="M144 108 h12" stroke="#d0162b" stroke-width="3"/>', top=crown_tall(u, 106, 70))
    lower = dhoti("#5b2a86", "#46206a", border="#ffcf3f", sash="#d9381e") + feet(skin)
    upper = thread() + chain() + garland(["#ffd23f", "#d9381e"], bottom=250)
    return figure(u, outer="#3d1f4d", inner="#efe4f7", glow="#d9a5ff", skin=skin, back=ground("#d8c8e0"),
                  hair=std_hair(), lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (92, 186), (108, 166)], "fist"), ([SR, (222, 128), (214, 84)], "fist")],
                  objects_front=o_gada(214, 90, 1.05, 28) + fist_s(214, 84, skin) + fist_s(108, 166, skin))

def bhishma():
    """Bhishma, the grand old warrior who kept his promise all his life."""
    u, skin = "bs", "#e7b48a"
    head = std_head(skin, face_kw={"lips": "#a8454f", "beard": WHITE_BEARD}, forehead=male_hairline("#e8e4dc") + tilak_v(108) + '<path d="M134 112 q16 -6 32 0" stroke="#c48a64" stroke-width="1.6" fill="none"/>', top=crown_small(u, 104))
    lower = dhoti("#ffffff", "#e8e4dc", border="#c9922f", sash="#c9922f") + feet(skin)
    upper = thread() + chain()
    return figure(u, outer="#4f6170", inner="#eef2f5", glow="#ffffff", skin=skin, back=ground("#dcd6c8"),
                  hair=std_hair(col="#e8e4dc"), lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (96, 186), (106, 158)], "palm"), ([SR, (212, 180), (222, 212)], "fist")],
                  over=bow(204, 70, 330, 22, "#5a3a1a") + fist_s(222, 212, skin))

def draupadi():
    """Draupadi, the queen of the Pandavas, born from a sacred fire."""
    u, skin = "dr", "#b77f5c"
    head = std_head(skin, female=True, face_kw={"lips": "#b2304a"}, forehead=female_hair(sindoor=True) + bindi(), top=crown_small(u, 100))
    lower = skirt("#8b1a4a", "#ffcf3f") + feet(skin, y=320, spread=12, w=8)
    upper = blouse("#f0a830", "#8b1a4a") + pallu("#8b1a4a", "#ffcf3f") + chain(long=True)
    flames = "".join(f'<path d="M{x} 330 C{x-12} 312 {x-4} 300 {x} 286 C{x+4} 300 {x+12} 312 {x} 330Z" fill="{c}" opacity=".85"/>' for x, c in [(62, "#ff9d1c"), (78, "#ffc21a"), (222, "#ffc21a"), (238, "#ff9d1c")])
    return figure(u, outer="#6e1f4d", inner="#fde8f2", glow="#ffcf6b", skin=skin, female=True, back=flames + ground("#f0d2c0"),
                  behind=veil_back("#8b1a4a", "#ffcf3f"), hair=std_hair(female=True), lower=lower, upper=upper, head=head, base=lotus_base(326, 54),
                  arms_front=[([FSL, (106, 184), (114, 158)], "palm"), ([FSR, (194, 184), (188, 160)], "fist")],
                  objects_front=o_lotus(188, 148, 0.75))

def _dog(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<path d="M-18 0 C-22 -22 -14 -40 0 -44 C10 -46 16 -38 16 -26 L18 0Z" fill="#d9a066" stroke="#8a5a2c" stroke-width="1.6"/>'
            '<path d="M-20 0 h40" stroke="#8a5a2c" stroke-width="2"/><path d="M14 -4 C26 -6 30 -16 26 -24" stroke="#d9a066" stroke-width="6" fill="none" stroke-linecap="round"/>'
            '<circle cx="2" cy="-54" r="14" fill="#d9a066" stroke="#8a5a2c" stroke-width="1.6"/><path d="M-10 -62 C-18 -58 -18 -44 -12 -42 C-8 -50 -8 -58 -10 -62Z" fill="#8a5a2c"/>'
            '<path d="M14 -62 C22 -58 22 -44 16 -42 C12 -50 12 -58 14 -62Z" fill="#8a5a2c"/><ellipse cx="2" cy="-46" rx="7" ry="5" fill="#f4e0c0"/>'
            '<circle cx="2" cy="-49" r="2.4" fill="#2b1d14"/><circle cx="-4" cy="-56" r="1.8" fill="#2b1d14"/><circle cx="8" cy="-56" r="1.8" fill="#2b1d14"/>'
            '<path d="M-4 -40 q6 4 12 0" stroke="#8a5a2c" stroke-width="1.4" fill="none"/></g>')

def yudhishthira():
    """Yudhishthira, the eldest Pandava, who always told the truth, with his faithful dog."""
    u, skin = "yu", "#e2a878"
    head = std_head(skin, face_kw={"lips": "#a8454f"}, forehead=male_hairline() + tilak_v(108), top=crown_tall(u, 106, 66))
    lower = dhoti("#f4efe2", "#e2d6bc", border="#2b6cb0", sash="#2b6cb0") + feet(skin)
    upper = thread() + chain() + garland(["#ffffff", "#ffd23f"], bottom=256)
    return figure(u, outer="#14506b", inner="#e3f3f8", glow="#ffffff", skin=skin, back=mountains(250, "#b9cfe0"),
                  hair=std_hair(), lower=lower, upper=upper, head=head,
                  arms_front=[([SL, (96, 186), (106, 158)], "palm"), ([SR, (204, 190), (212, 214)], "fist")],
                  over=_dog(238, 326, 0.95))


def _puller(x, yf, f, deva, rope_y):
    """A small figure pulling the serpent rope. f=+1 faces right (leans back left), f=-1 faces left."""
    skin, out = ("#f2c8a4", "#b98a64") if deva else ("#6b5fa8", "#463d78")
    cloth = "#ffcf3f" if deva else "#c8102e"
    hx, hy = x - 4 * f, yf - 40                      # hips
    sx, sy = x - 12 * f, yf - 74                     # shoulders, leaning back
    hd = (x - 15 * f, yf - 90)                       # head
    hand = (x + 16 * f, rope_y)
    g = [f'<path d="M{hx} {hy} L{x - 16*f} {yf} M{hx} {hy} L{x + 10*f} {yf - 2}" stroke="{skin}" stroke-width="7" stroke-linecap="round"/>',
         f'<path d="M{hx - 9} {hy - 4} h18 l-2 16 h-14Z" fill="{cloth}" stroke="{shade(cloth, .7)}" stroke-width="1"/>',
         f'<path d="M{hx} {hy} L{sx} {sy}" stroke="{skin}" stroke-width="14" stroke-linecap="round"/>',
         f'<path d="M{sx} {sy + 2} L{hand[0]} {hand[1]}" stroke="{skin}" stroke-width="6" stroke-linecap="round"/>',
         f'<path d="M{sx - 2*f} {sy + 8} L{hand[0] - 6*f} {hand[1] + 2}" stroke="{shade(skin, .85)}" stroke-width="6" stroke-linecap="round"/>',
         f'<circle cx="{hd[0]}" cy="{hd[1]}" r="10" fill="{skin}" stroke="{out}" stroke-width="1.4"/>',
         f'<circle cx="{hd[0] + 4*f}" cy="{hd[1] - 1}" r="1.6" fill="#1d1410"/>']
    if deva:
        g.append(f'<path d="M{hd[0]-8} {hd[1]-7} L{hd[0]-6} {hd[1]-20} L{hd[0]-2} {hd[1]-12} L{hd[0]} {hd[1]-22} L{hd[0]+2} {hd[1]-12} L{hd[0]+6} {hd[1]-20} L{hd[0]+8} {hd[1]-7}Z" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="1"/>')
    else:
        g.append(f'<path d="M{hd[0]-10} {hd[1]-2} L{hd[0]-14} {hd[1]-14} L{hd[0]-6} {hd[1]-9} L{hd[0]-4} {hd[1]-18} L{hd[0]+1} {hd[1]-10} L{hd[0]+6} {hd[1]-18} L{hd[0]+7} {hd[1]-9} L{hd[0]+14} {hd[1]-14} L{hd[0]+10} {hd[1]-2}Z" fill="#1d1410"/>'
                 f'<path d="M{hd[0]-7} {hd[1]-8} q-5 -8 -2 -12 M{hd[0]+7} {hd[1]-8} q5 -8 2 -12" stroke="#f4efe2" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    return "".join(g)

def manthan():
    """Samudra Manthan: Vasuki wound round Mount Mandara, asuras pulling the head, devas the tail, over the ocean of milk."""
    u = "sm"
    sea = ('<path d="M20 286 C50 278 70 294 100 286 C130 278 170 294 200 286 C230 278 260 294 284 286 V364 H20Z" fill="#f6f2e4"/>'
           + "".join(f'<path d="M{20 + k*44} {y} q11 -7 22 0 q11 7 22 0" stroke="#bcd9e8" stroke-width="2.4" fill="none"/>' for y in (302, 322, 342) for k in range(6)))
    shore = ('<path d="M20 280 C40 270 80 272 104 284 L104 298 L20 298Z" fill="#a8977f" stroke="#6b5d4e" stroke-width="1.4"/>'
             '<path d="M196 284 C220 272 260 270 284 280 L284 298 L196 298Z" fill="#a8977f" stroke="#6b5d4e" stroke-width="1.4"/>')
    mountain = ('<path d="M150 62 C142 84 132 116 126 156 C120 200 116 248 110 304 L190 304 C184 248 180 200 174 156 C168 116 158 84 150 62Z" fill="#9b8b78" stroke="#6b5d4e" stroke-width="2"/>'
                '<path d="M150 62 C146 72 142 82 140 92 C146 88 154 88 160 92 C158 82 154 72 150 62Z" fill="#f4f1ea"/>'
                '<path d="M140 120 l6 10 M158 140 l-5 12 M134 180 l7 8 M164 262 l-6 10 M128 270 l8 6" stroke="#7a6b5a" stroke-width="2"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4f8f3a"/>' for x, y, r in [(142, 108, 5), (160, 124, 4), (132, 150, 5), (170, 168, 4), (124, 274, 5), (178, 280, 5)]))
    body = ("M50 150 C40 176 52 204 70 204 L126 204 Q150 198 174 188 L128 232 Q152 228 176 222 L262 214")
    snake_back = (f'<path d="{body}" stroke="#1f5a22" stroke-width="15" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
                  f'<path d="{body}" stroke="#3f8f3a" stroke-width="11" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
                  f'<path d="{body}" stroke="#cfe07a" stroke-width="2.4" stroke-dasharray="4 7" fill="none"/>')
    front = "M122 205 Q150 198 176 188 M126 233 Q152 228 178 222"
    snake_front = (f'<path d="{front}" stroke="#1f5a22" stroke-width="15" fill="none" stroke-linecap="round"/>'
                   f'<path d="{front}" stroke="#3f8f3a" stroke-width="11" fill="none" stroke-linecap="round"/>'
                   f'<path d="{front}" stroke="#cfe07a" stroke-width="2.4" stroke-dasharray="4 7" fill="none"/>')
    tail = '<path d="M260 214 C272 212 276 200 270 194" stroke="#1f5a22" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M260 214 C272 212 276 200 270 194" stroke="#3f8f3a" stroke-width="4" fill="none" stroke-linecap="round"/>'
    head = ('<g transform="translate(52 142)"><path d="M0 -20 C14 -20 18 -4 14 8 C10 16 -10 16 -14 8 C-18 -4 -14 -20 0 -20Z" fill="#3f8f3a" stroke="#1f5a22" stroke-width="2"/>'
            '<path d="M0 -14 C7 -14 9 -4 7 4 C4 9 -4 9 -7 4 C-9 -4 -7 -14 0 -14Z" fill="#cfe07a"/>'
            '<circle cx="-4" cy="-6" r="2" fill="#1d1410"/><circle cx="4" cy="-6" r="2" fill="#1d1410"/><path d="M0 10 v6 l-3 3 M0 16 l3 3" stroke="#d0162b" stroke-width="1.6" fill="none"/>'
            f'<path d="M-9 -20 L-7 -30 L-3 -24 L0 -32 L3 -24 L7 -30 L9 -20Z" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="1"/></g>')
    pot = (f'<circle cx="150" cy="330" r="26" fill="#fff3b0" opacity=".7"/><path d="M140 322 C130 328 132 344 150 346 C168 344 170 328 160 322Z" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="1.6"/>'
           f'<rect x="143" y="315" width="14" height="8" rx="2" fill="{GOLD}" stroke="{GOLD_D}"/><ellipse cx="150" cy="315" rx="9" ry="2.6" fill="#ffe9a3"/>')
    people = (_puller(74, 284, 1, False, 205) + _puller(104, 284, 1, False, 205)
              + _puller(206, 284, -1, True, 220) + _puller(238, 284, -1, True, 216))
    return (frame_open(u, "#1f5f8f", "#cfe8f5", "#ffe28a") + sea + shore + snake_back + mountain + snake_front + tail + head + people + pot
            + '<text x="80" y="320" text-anchor="middle" font-size="11" font-weight="800" fill="#463d78" font-family="Baloo 2, sans-serif">ASURAS</text>'
            + '<text x="226" y="320" text-anchor="middle" font-size="11" font-weight="800" fill="#8a6a12" font-family="Baloo 2, sans-serif">DEVAS</text>'
            + frame_close(u))

FIGS = {"ganesha": ganesha, "shiva": shiva, "parvati": parvati, "vishnu": vishnu, "lakshmi": lakshmi, "brahma": brahma,
        "saraswati": saraswati, "rama": rama, "sita": sita, "hanuman": hanuman, "krishna": krishna, "radha": radha,
        "durga": durga, "kali": kali, "ganga": ganga, "kartikeya": kartikeya, "shravan": shravan, "sati": sati, "arjuna": arjuna, "bhima": bhima, "karna": karna, "duryodhana": duryodhana, "bhishma": bhishma, "draupadi": draupadi, "yudhishthira": yudhishthira, "manthan": manthan}


def adishakti_emblem(size=120):
    """Adi Shakti: a glowing downward triangle (the Shakti symbol in yantras) with the bindu, inside a lotus of flames."""
    pet = "".join(f'<path transform="rotate({k*22.5})" d="M0 -40 C10 -46 9 -58 0 -66 C-9 -58 -10 -46 0 -40Z" fill="{["#ffb627","#ff7a3d"][k%2]}" stroke="#c2410c" stroke-width="1"/>' for k in range(16))
    return (f'<svg viewBox="-75 -75 150 150" width="{size}" height="{size}" role="img" aria-label="An emblem of Mahadevi: a glowing lotus with a downward triangle and a dot at its centre">'
            '<defs><radialGradient id="as-g"><stop offset="0" stop-color="#fff6c8"/><stop offset=".55" stop-color="#ffcf6b"/><stop offset="1" stop-color="#e0552a"/></radialGradient></defs>'
            '<circle r="74" fill="#5a1340"/>' + pet +
            '<circle r="40" fill="url(#as-g)" stroke="#c2410c" stroke-width="2"/>'
            '<path d="M-26 -14 L26 -14 L0 30Z" fill="#c8102e" stroke="#7a0a1c" stroke-width="2"/>'
            '<path d="M-17 -8 L17 -8 L0 20Z" fill="none" stroke="#ffcf6b" stroke-width="1.6"/>'
            '<circle cy="2" r="4.6" fill="#fff6c8" stroke="#7a0a1c" stroke-width="1.2"/></svg>')
