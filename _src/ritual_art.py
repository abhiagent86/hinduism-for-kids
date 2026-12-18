"""Drawings for the Be the Pandit-ji games: item icons (used in the tray and in the scene),
family figures, and the two scenes (Diwali puja room; morning havan courtyard).

Every icon is drawn in a 60 x 60 box. In a scene, place(id, x, y, size) centres it on (x, y).
Scene elements with data-on="flag" appear when the game sets that flag; data-off="flag" hides them.
Drop targets are <rect class="hit" data-drop="id"> drawn last, on top of everything.
"""
root = "{root}"

BRASS, BRASS_D = "#d4a62a", "#8a6a12"
COPPER, COPPER_D = "#c46a2b", "#7a3b16"


def _bowl(fill=BRASS, stroke=BRASS_D, y=34):
    return f'<path d="M10 {y} Q30 {y+20} 50 {y}Z" fill="{fill}" stroke="{stroke}" stroke-width="1.6" stroke-linejoin="round"/>'


ICONS = {
    "diya": ('<path d="M8 33 C12 47 40 49 48 39 L57 29 C51 29 46 31 44 32 L11 32 C9 32 8 32 8 33Z" fill="#c8662a" stroke="#7a3b16" stroke-width="1.6"/>'
             '<ellipse cx="27" cy="32.5" rx="17" ry="3.4" fill="#f2c14e"/><path d="M14 40 Q28 46 42 40" stroke="#e8a15a" stroke-width="1.4" fill="none"/>'
             '<path d="M53 30 l3 -3" stroke="#5a3a1a" stroke-width="2" stroke-linecap="round"/>'),
    "flame": ('<path d="M30 6 C40 20 40 34 30 40 C20 34 20 20 30 6Z" fill="#ff9d1c"/><path d="M30 18 C35 26 35 33 30 37 C25 33 25 26 30 18Z" fill="#fff1a6"/>'),
    "roli": _bowl() + '<path d="M15 34 Q30 21 45 34Z" fill="#d0162b"/><circle cx="26" cy="29" r="1.6" fill="#ff5b6b"/>',
    "akshat": _bowl() + '<path d="M15 34 Q30 22 45 34Z" fill="#fff6dc"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="1.8" ry="1" fill="#e9dcb8" transform="rotate({r} {x} {y})"/>' for x, y, r in [(22, 31, 20), (28, 28, -30), (34, 30, 40), (38, 32, 0), (26, 33, 70), (31, 32, -10)]),
    "flowers": ('<path d="M14 44 C20 36 26 40 30 46 C34 40 42 36 46 44" fill="#3f8f3a"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ff9f1c"/><circle cx="{x}" cy="{y}" r="{r*0.62:.1f}" fill="#ff7b00"/><circle cx="{x}" cy="{y}" r="{r*0.28:.1f}" fill="#c94c00"/>'
                          for x, y, r in [(20, 30, 10), (40, 28, 10), (30, 40, 9)])),
    "kalash": ('<path d="M19 28 C7 34 9 53 30 55 C51 53 53 34 41 28Z" fill="#c46a2b" stroke="#7a3b16" stroke-width="1.6"/>'
               '<path d="M14 40 H46" stroke="#f2c14e" stroke-width="2.4"/><path d="M23 20 h14 v8 h-14Z" fill="#b25a20" stroke="#7a3b16" stroke-width="1.4"/>'
               '<ellipse cx="30" cy="20" rx="11" ry="3.2" fill="#d98a44" stroke="#7a3b16" stroke-width="1.4"/>'
               + "".join(f'<ellipse cx="{30+dx}" cy="{12}" rx="4" ry="11" fill="#3f8f3a" stroke="#2a6a28" stroke-width="1" transform="rotate({r} 30 20)"/>' for dx, r in [(0, -50), (0, -25), (0, 0), (0, 25), (0, 50)])
               + '<path d="M26 47 h8 M30 43 v8" stroke="#d0162b" stroke-width="2"/>'),
    "coconut": ('<ellipse cx="30" cy="33" rx="16" ry="19" fill="#8b5a2b" stroke="#5a3a1a" stroke-width="1.6"/>'
                '<path d="M18 26 Q24 30 22 42 M28 16 Q30 30 27 50 M40 24 Q36 34 39 46" stroke="#a87444" stroke-width="1.4" fill="none"/>'
                '<path d="M15 36 Q30 42 45 36" stroke="#d0162b" stroke-width="3" fill="none"/><path d="M15 36 Q30 42 45 36" stroke="#ffd23f" stroke-width="1" stroke-dasharray="2 3" fill="none"/>'
                '<path d="M26 14 C28 6 34 6 36 12" stroke="#7a5a2a" stroke-width="2" fill="none"/>'),
    "incense": ('<ellipse cx="30" cy="51" rx="11" ry="3.5" fill="#d4a62a" stroke="#8a6a12" stroke-width="1.4"/><path d="M30 50 L32 16" stroke="#6b3a14" stroke-width="2.4" stroke-linecap="round"/>'
                '<circle cx="32" cy="15" r="2.2" fill="#ff5a1f"/><path d="M32 12 C26 8 38 4 31 -2" stroke="#b9b2a6" stroke-width="1.8" fill="none" opacity=".8"/>'),
    "sweets": ('<ellipse cx="30" cy="42" rx="25" ry="8" fill="#d4a62a" stroke="#8a6a12" stroke-width="1.6"/><ellipse cx="30" cy="40" rx="20" ry="5" fill="#e9c45a"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="7.5" fill="#f5a623" stroke="#c77d0e" stroke-width="1.2"/><circle cx="{x-2}" cy="{y-2}" r="1.2" fill="#ffe0a0"/><circle cx="{x+2}" cy="{y+1}" r="1" fill="#c77d0e"/>'
                         for x, y in [(21, 36), (39, 36), (30, 28)])),
    "bell": ('<rect x="28" y="4" width="4" height="12" rx="2" fill="#b8860b"/><circle cx="30" cy="5" r="3.5" fill="#d4a62a"/>'
             '<path d="M18 45 C18 26 22 16 30 16 C38 16 42 26 42 45Z" fill="#d4a62a" stroke="#8a6a12" stroke-width="1.6"/>'
             '<ellipse cx="30" cy="45" rx="14" ry="3.6" fill="#e9c45a" stroke="#8a6a12" stroke-width="1.4"/><circle cx="30" cy="50" r="3.4" fill="#8a6a12"/>'
             '<path d="M24 24 Q23 34 23 42" stroke="#fff3c2" stroke-width="2" fill="none" opacity=".7"/>'),
    "cloth": ('<path d="M8 20 H52 V46 H8Z" fill="#c8102e" stroke="#7a0a1c" stroke-width="1.6"/><path d="M8 40 H52" stroke="#ffcf3f" stroke-width="3"/>'
              '<path d="M8 25 H52" stroke="#ffcf3f" stroke-width="1.4" stroke-dasharray="3 3"/><path d="M30 20 V46" stroke="#a40c24" stroke-width="1.2"/>'),
    "water": ('<path d="M12 40 C12 32 28 32 28 40 C28 46 12 46 12 40Z" fill="#c46a2b" stroke="#7a3b16" stroke-width="1.6"/><ellipse cx="20" cy="39" rx="6" ry="2.2" fill="#7cc4e8"/>'
              '<path d="M27 37 L50 12" stroke="#c46a2b" stroke-width="3.4" stroke-linecap="round"/><path d="M46 20 C42 26 42 30 46 31 C50 30 50 26 46 20Z" fill="#5fb3e0"/>'),
    "aarti": ('<ellipse cx="30" cy="44" rx="26" ry="9" fill="#d4a62a" stroke="#8a6a12" stroke-width="1.6"/><ellipse cx="30" cy="42" rx="21" ry="6" fill="#e9c45a"/>'
              + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#ff7b00"/>' for x, y in [(12, 43), (48, 43), (18, 48), (42, 48)])
              + '<path d="M19 40 C21 47 37 48 41 41 L45 37 C42 37 39 38 38 39 L20 39Z" fill="#c8662a" stroke="#7a3b16" stroke-width="1.2"/>'
              '<path d="M44 34 C48 26 48 20 44 14 C40 20 40 26 44 34Z" fill="#ff9d1c"/><path d="M44 31 C46 27 46 24 44 21 C42 24 42 27 44 31Z" fill="#fff1a6"/>'),
    "wood": ("".join(f'<g transform="rotate({r} 30 32)"><rect x="6" y="{y}" width="48" height="7" rx="3.5" fill="#8b5a2b" stroke="#5a3a1a" stroke-width="1.2"/><ellipse cx="53" cy="{y+3.5}" rx="2.6" ry="3.4" fill="#d9a066"/></g>'
                     for r, y in [(-14, 24), (8, 30), (-4, 38)])),
    "ghee": (_bowl("#d4a62a") + '<path d="M14 34 Q30 30 46 34 Q30 40 14 34Z" fill="#ffd95a"/>'
             '<path d="M38 33 L54 10" stroke="#8a6a12" stroke-width="2.6" stroke-linecap="round"/><ellipse cx="38" cy="33" rx="4.5" ry="2.4" fill="#b8860b"/>'),
    "samagri": (_bowl("#a0522d", "#5a3a1a") + '<path d="M14 34 Q30 18 46 34Z" fill="#7a5230"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="1.5" fill="{c}"/>' for x, y, c in [(22, 30, "#4f7a2a"), (28, 26, "#d9a066"), (34, 29, "#4f7a2a"), (38, 32, "#c94c00"), (25, 33, "#e9d7a0"), (31, 31, "#3a2a1a")])),
    "camphor": ("".join(f'<rect x="{x}" y="{y}" width="14" height="11" rx="3" fill="#ffffff" stroke="#b9c2cc" stroke-width="1.4" transform="rotate({r} {x+7} {y+5})"/>'
                        for x, y, r in [(12, 30, -10), (28, 34, 12), (22, 20, 6), (36, 22, -8)])),
    "petals": ("".join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="3.4" fill="{c}" transform="rotate({r} {x} {y})"/>'
                       for x, y, r, c in [(18, 22, 30, "#ff7aa2"), (36, 18, -20, "#ff9f1c"), (28, 32, 60, "#ffd23f"), (44, 34, 10, "#ff7aa2"), (16, 40, -40, "#ff9f1c"), (32, 46, 20, "#ff5a8a")])),
    "asan": ('<path d="M6 26 L54 26 L58 42 L2 42Z" fill="#b5172b" stroke="#6e0d1a" stroke-width="1.6"/>'
             + "".join(f'<path d="M{6-0.25*i} {28+i} L{54+0.25*i} {28+i}" stroke="#ffcf3f" stroke-width="1.6"/>' for i in (2, 6, 10))
             + '<path d="M2 42 l-1 5 M10 42 l-1 5 M18 42 l0 5 M26 42 l0 5 M34 42 l0 5 M42 42 l1 5 M50 42 l1 5 M58 42 l1 5" stroke="#ffcf3f" stroke-width="1.4"/>'),
    "hands": ('<path d="M24 54 C20 40 20 26 27 10 C29 7 31 8 30 12 L30 54Z" fill="#e8b48a" stroke="#a8724a" stroke-width="1.5"/>'
              '<path d="M36 54 C40 40 40 26 33 10 C31 7 29 8 30 12 L30 54Z" fill="#f0c29c" stroke="#a8724a" stroke-width="1.5"/>'
              '<path d="M22 54 H38" stroke="#d0162b" stroke-width="3"/>'),
    "prasad": ('<path d="M6 40 Q30 56 54 40 Q30 46 6 40Z" fill="#3f8f3a" stroke="#2a6a28" stroke-width="1.4"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="7.5" fill="#f5a623" stroke="#c77d0e" stroke-width="1.2"/><circle cx="{x-2}" cy="{y-2}" r="1.2" fill="#ffe0a0"/>'
                         for x, y in [(21, 36), (39, 36), (30, 28)])),
    # things that don't belong
    "shoes": ('<path d="M6 40 C6 30 14 26 20 28 L26 32 C32 34 44 34 50 38 C56 40 56 46 52 47 L8 47 C6 47 6 44 6 40Z" fill="#3a6fd8" stroke="#22489a" stroke-width="1.6"/>'
              '<path d="M6 44 H54" stroke="#fff" stroke-width="3.2"/><path d="M20 30 l4 5 M24 29 l4 5" stroke="#fff" stroke-width="1.6"/>'),
    "phone": ('<rect x="17" y="6" width="26" height="48" rx="5" fill="#2b2b33" stroke="#111" stroke-width="1.4"/><rect x="20" y="11" width="20" height="36" rx="2" fill="#5fb3e0"/>'
              '<circle cx="30" cy="50.5" r="1.8" fill="#666"/><path d="M24 20 h12 M24 26 h8" stroke="#fff" stroke-width="2" opacity=".8"/>'),
    "onion": ('<path d="M22 54 C8 50 8 32 22 24 C24 18 24 12 24 8 C26 14 28 18 32 24 C44 32 40 52 22 54Z" fill="#a0306a" stroke="#6a1d46" stroke-width="1.4"/>'
              '<path d="M22 28 C16 36 16 46 22 52 M28 30 C32 38 30 48 24 53" stroke="#c75a92" stroke-width="1.2" fill="none"/>'
              '<path d="M44 54 C34 54 32 42 38 36 C40 32 42 30 42 26 C44 30 46 32 48 36 C54 42 52 54 44 54Z" fill="#f4efe2" stroke="#b9ae92" stroke-width="1.4"/>'),
    "football": ('<circle cx="30" cy="30" r="22" fill="#fff" stroke="#333" stroke-width="1.8"/><path d="M30 20 L39 26 L36 37 L24 37 L21 26Z" fill="#333"/>'
                 '<path d="M30 20 V9 M39 26 L49 22 M36 37 L42 46 M24 37 L18 46 M21 26 L11 22" stroke="#333" stroke-width="1.6"/>'),
    "plastic": ('<ellipse cx="30" cy="34" rx="25" ry="11" fill="#9ad3f2" stroke="#4a9cc9" stroke-width="1.6" opacity=".9"/><ellipse cx="30" cy="32" rx="17" ry="6" fill="#c8ecff" stroke="#4a9cc9" stroke-width="1"/>'
                '<path d="M10 30 l-4 -2 M50 30 l4 -2" stroke="#4a9cc9" stroke-width="1.4"/><text x="30" y="35" text-anchor="middle" font-size="8" font-weight="700" fill="#4a9cc9">♲</text>'),
    "kerosene": ('<path d="M14 18 H42 L46 24 V54 H14Z" fill="#d93b2b" stroke="#8a1f15" stroke-width="1.6"/><path d="M42 18 L52 8" stroke="#555" stroke-width="4" stroke-linecap="round"/>'
                 '<rect x="20" y="10" width="12" height="8" rx="2" fill="#333"/><path d="M22 32 L36 32 L29 44Z" fill="#ffd23f" stroke="#333" stroke-width="1"/><text x="29" y="42" text-anchor="middle" font-size="9" font-weight="800" fill="#333">!</text>'),
}


def murti_icon(god):
    return (f'<defs><clipPath id="mc-{god}"><circle cx="30" cy="30" r="26"/></clipPath></defs>'
            f'<circle cx="30" cy="30" r="28" fill="#ffcf6b"/><image href="{root}assets/gods/{god}-head.svg" x="4" y="4" width="52" height="52" clip-path="url(#mc-{god})"/>'
            '<circle cx="30" cy="30" r="26" fill="none" stroke="#c9922f" stroke-width="2.4"/>')


ICONS["ganesha_m"] = murti_icon("ganesha")
ICONS["lakshmi_m"] = murti_icon("lakshmi")


def icon_svg(key, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 60 60" aria-hidden="true">{ICONS[key]}</svg>'


def place(key, x, y, size=44, attrs=""):
    return f'<svg x="{x-size/2:.0f}" y="{y-size/2:.0f}" width="{size}" height="{size}" viewBox="0 0 60 60" overflow="visible" {attrs}>{ICONS[key]}</svg>'


def on(flag, inner, extra=""):
    return f'<g data-on="{flag}" {extra}>{inner}</g>'


def off(flag, inner):
    return f'<g data-off="{flag}">{inner}</g>'


def hit(id_, x, y, w, h, label, rx=14):
    return f'<rect class="hit" data-drop="{id_}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" aria-label="{label}"/>'


# ------------------------------------------------------------------ people
def person(x, y, s=1.0, skin="#e8b48a", top="#2e7d6b", bottom="#f4efe2", hair="short", hair_col="#1d1410", female=False, extra=""):
    """A front-facing figure sitting cross-legged, bottom at (x, y)."""
    out = shade(skin)
    g = [f'<g transform="translate({x} {y}) scale({s})">',
         f'<ellipse cx="0" cy="-12" rx="36" ry="13" fill="{bottom}" stroke="{shade(bottom)}" stroke-width="1.4"/>',
         f'<path d="M-22 -62 C-30 -58 -32 -40 -30 -18 L30 -18 C32 -40 30 -58 22 -62 C14 -66 -14 -66 -22 -62Z" fill="{top}" stroke="{shade(top)}" stroke-width="1.4"/>',
         f'<ellipse cx="0" cy="-22" rx="11" ry="6" fill="{skin}" stroke="{out}" stroke-width="1.2"/>',
         f'<rect x="-5" y="-70" width="10" height="9" fill="{skin}"/>']
    if hair == "bun":
        g.append(f'<circle cx="0" cy="-96" r="8" fill="{hair_col}"/>')
    if hair == "braid":
        g.append(f'<path d="M10 -78 C18 -66 16 -50 12 -40" stroke="{hair_col}" stroke-width="6" stroke-linecap="round" fill="none"/>')
    g.append(f'<circle cx="0" cy="-80" r="15" fill="{skin}" stroke="{out}" stroke-width="1.2"/>')
    if hair in ("short", "braid", "bun"):
        g.append(f'<path d="M-15 -80 C-16 -98 16 -98 15 -80 C12 -90 -6 -92 -15 -80Z" fill="{hair_col}"/>')
    elif hair == "grey":
        g.append(f'<path d="M-15 -80 C-15 -86 -12 -88 -11 -84 L-11 -78Z M15 -80 C15 -86 12 -88 11 -84 L11 -78Z" fill="{hair_col}"/>')
    g.append(f'<circle cx="-5" cy="-80" r="1.6" fill="#2b1d14"/><circle cx="5" cy="-80" r="1.6" fill="#2b1d14"/>'
             f'<path d="M-5 -73 Q0 -69 5 -73" stroke="#7a3b2a" stroke-width="1.5" fill="none" stroke-linecap="round"/>')
    if female:
        g.append('<circle cx="0" cy="-87" r="1.8" fill="#d0162b"/>')
    g.append(extra)
    g.append('</g>')
    return "".join(g)


def shade(hexcol, f=0.7):
    h = hexcol.lstrip("#")
    r, gg, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % (int(r * f), int(gg * f), int(b * f))


GLASSES = '<circle cx="-5.5" cy="-80" r="4.2" fill="none" stroke="#333" stroke-width="1.2"/><circle cx="5.5" cy="-80" r="4.2" fill="none" stroke="#333" stroke-width="1.2"/><path d="M-1.3 -80 h2.6" stroke="#333" stroke-width="1.2"/>'
SAREE = lambda c: f'<path d="M-22 -62 C-6 -50 10 -34 30 -20 L30 -28 C14 -40 0 -54 -14 -64Z" fill="{c}" opacity=".9"/>'
TILAK = '<path d="M0 -92 v7" stroke="#d0162b" stroke-width="2" stroke-linecap="round"/>'


def child_side(x, y):
    """You: a child sitting on the west mat, seen from the side, facing right (east)."""
    skin = "#e8b48a"
    return (f'<g transform="translate({x} {y})">'
            '<path d="M-26 -10 C-30 -2 -20 4 -4 4 L30 4 C38 2 38 -8 30 -10 Z" fill="#f4efe2" stroke="#b9ae92" stroke-width="1.4"/>'
            '<path d="M-20 -56 C-28 -40 -26 -18 -22 -8 L14 -8 C16 -24 12 -46 4 -58 C-4 -64 -14 -62 -20 -56Z" fill="#ffb627" stroke="#b77c12" stroke-width="1.4"/>'
            f'<path d="M0 -44 C10 -36 18 -30 26 -26" stroke="{skin}" stroke-width="8" stroke-linecap="round" fill="none"/>'
            f'<circle cx="28" cy="-26" r="5" fill="{skin}" stroke="#a8724a" stroke-width="1"/>'
            f'<rect x="-10" y="-68" width="9" height="10" fill="{skin}"/>'
            f'<circle cx="-4" cy="-80" r="14" fill="{skin}" stroke="#a8724a" stroke-width="1.2"/>'
            '<path d="M-18 -78 C-20 -96 6 -98 10 -86 C2 -90 -8 -88 -10 -80 C-12 -76 -14 -72 -18 -70Z" fill="#1d1410"/>'
            '<path d="M9 -80 l4 3 l-4 1" fill="#e8b48a" stroke="#a8724a" stroke-width="1"/>'
            '<circle cx="4" cy="-82" r="1.7" fill="#2b1d14"/><path d="M3 -73 q3 2 6 -1" stroke="#7a3b2a" stroke-width="1.4" fill="none"/>'
            '<text x="-4" y="-104" text-anchor="middle" font-size="13" font-weight="800" fill="#7a1f2b" font-family="Baloo 2, sans-serif">You</text>'
            '</g>')


def palm(x, y, extra_rice="palm_rice", extra_water="palm_water"):
    """Cupped hands, seen from above, with optional water and rice."""
    return (f'<g transform="translate({x} {y})">'
            '<path d="M-46 -4 C-46 -22 -30 -26 -4 -20 L-2 18 C-26 22 -46 14 -46 -4Z" fill="#e8b48a" stroke="#a8724a" stroke-width="1.6"/>'
            '<path d="M46 -4 C46 -22 30 -26 4 -20 L2 18 C26 22 46 14 46 -4Z" fill="#f0c29c" stroke="#a8724a" stroke-width="1.6"/>'
            '<path d="M-40 -14 C-30 -18 -18 -18 -8 -14 M40 -14 C30 -18 18 -18 8 -14" stroke="#c98c62" stroke-width="1.2" fill="none"/>'
            + on(extra_water, '<ellipse cx="0" cy="0" rx="26" ry="9" fill="#7cc4e8" opacity=".85"/>')
            + on(extra_rice, "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="2.2" ry="1.2" fill="#fff6dc" stroke="#c9b98a" stroke-width=".5"/>' for dx, dy in [(-12, -2), (-6, 3), (0, -3), (6, 2), (12, -1), (-3, 6), (8, 6)]))
            + '</g>')


# ------------------------------------------------------------------ shared bits
def fire(x, y):
    """Logs, camphor and flames in the havan kund. CSS scales #flames by the fire level."""
    logs = "".join(on(f"wood{i+1}", f'<g transform="rotate({r} {x} {y})"><rect x="{x-34}" y="{y-4+dy}" width="68" height="8" rx="4" fill="#8b5a2b" stroke="#5a3a1a" stroke-width="1.2"/><ellipse cx="{x+33}" cy="{y+dy}" rx="2.6" ry="4" fill="#d9a066"/></g>')
                   for i, (r, dy) in enumerate([(-12, 0), (10, 2), (-2, -6)]))
    camph = on("camphor", "".join(f'<rect x="{x+dx}" y="{y+dy}" width="9" height="7" rx="2" fill="#fff" stroke="#b9c2cc"/>' for dx, dy in [(-12, -12), (4, -14), (-3, -18)]))
    flames = (f'<g id="flames" style="transform-origin:{x}px {y}px">'
              f'<path class="fl f1" d="M{x-30} {y} C{x-34} {y-30} {x-14} {y-40} {x-12} {y-70} C{x+2} {y-44} {x+14} {y-50} {x+8} {y-86} C{x+30} {y-54} {x+38} {y-30} {x+30} {y}Z" fill="#ff7b00"/>'
              f'<path class="fl f2" d="M{x-18} {y} C{x-20} {y-20} {x-6} {y-30} {x-4} {y-50} C{x+6} {y-34} {x+16} {y-36} {x+12} {y-60} C{x+26} {y-36} {x+24} {y-16} {x+18} {y}Z" fill="#ffc21a"/>'
              f'<path class="fl f3" d="M{x-8} {y} C{x-10} {y-12} {x-2} {y-18} {x} {y-30} C{x+6} {y-18} {x+10} {y-12} {x+8} {y}Z" fill="#fff3b0"/>'
              '</g>')
    sparks = '<g class="sparks">' + "".join(f'<circle class="sp" cx="{x+dx}" cy="{y-40}" r="2" fill="#ffd23f" style="animation-delay:{d}s"/>' for dx, d in [(-14, 0), (6, .5), (18, 1), (-4, 1.4)]) + '</g>'
    return f'<g id="fire">{logs}{camph}{on("lit", flames + sparks)}</g>'


# ------------------------------------------------------------------ PUJA scene
def puja_scene():
    W, H = 800, 460
    s = [f'<svg id="rt-svg" class="rt-svg puja" viewBox="0 0 {W} {H}" role="img" aria-label="A puja corner at home on Diwali evening">',
         '<defs><linearGradient id="pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d7a4"/><stop offset="1" stop-color="#efc48a"/></linearGradient>'
         '<linearGradient id="pf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8743f"/><stop offset="1" stop-color="#9a5b2c"/></linearGradient>'
         '<linearGradient id="pn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1b3d"/><stop offset="1" stop-color="#2b2d6b"/></linearGradient>'
         '<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd26b" stop-opacity=".8"/><stop offset="1" stop-color="#ffd26b" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="pthali" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#f3d27a"/><stop offset="1" stop-color="#c9952a"/></radialGradient></defs>',
         f'<rect width="{W}" height="330" fill="url(#pw)"/><rect y="330" width="{W}" height="130" fill="url(#pf)"/>',
         ''.join(f'<path d="M0 {330+i*26} H{W}" stroke="#8a4f24" stroke-width="1" opacity=".35"/>' for i in range(1, 5)),
         # window: Diwali is on a new-moon night, so: stars, no moon
         '<g><rect x="584" y="46" width="186" height="190" rx="10" fill="#7a3b16"/><rect x="594" y="56" width="166" height="170" rx="6" fill="url(#pn)"/>',
         ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="{o}"/>' for x, y, r, o in [(610, 70, 1.4, .9), (650, 90, 1, .7), (700, 66, 1.5, .9), (740, 96, 1.1, .8), (620, 130, 1, .6), (735, 150, 1.3, .8), (690, 120, .9, .6)]),
         '<g class="firework" style="transform-origin:650px 110px">' + ''.join(f'<path d="M650 110 l{dx} {dy}" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/>' for dx, dy, c in [(0, -26, "#ffd23f"), (18, -18, "#ff5a8a"), (26, 0, "#7cc4e8"), (18, 18, "#ffd23f"), (0, 26, "#ff5a8a"), (-18, 18, "#7cc4e8"), (-26, 0, "#ffd23f"), (-18, -18, "#ff5a8a")]) + '</g>',
         '<g class="firework f2" style="transform-origin:720px 160px">' + ''.join(f'<circle cx="{720+dx}" cy="{160+dy}" r="2.4" fill="{c}"/>' for dx, dy, c in [(0, -20, "#ffd23f"), (14, -14, "#9df27c"), (20, 0, "#ffd23f"), (14, 14, "#9df27c"), (0, 20, "#ffd23f"), (-14, 14, "#9df27c"), (-20, 0, "#ffd23f"), (-14, -14, "#9df27c")]) + '</g>',
         '<path d="M677 56 V226 M594 141 H760" stroke="#7a3b16" stroke-width="6"/>',
         '<path d="M590 52 Q630 66 677 52 Q724 66 764 52" stroke="#5a3a1a" stroke-width="1.2" fill="none"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{c}" class="bulb" style="animation-delay:{i*0.2:.1f}s"/>' for i, (x, y, c) in enumerate([(606, 57, "#ffd23f"), (626, 61, "#ff5a8a"), (646, 61, "#7cc4e8"), (666, 56, "#9df27c"), (688, 56, "#ffd23f"), (708, 61, "#ff5a8a"), (728, 61, "#7cc4e8"), (748, 57, "#9df27c")])),
         '</g>',
         # toran of marigolds and mango leaves
         '<path d="M0 10 Q100 30 200 12 Q300 30 400 12 Q500 30 600 12 Q700 30 800 10" stroke="#3f8f3a" stroke-width="3" fill="none"/>',
         ''.join(f'<ellipse cx="{x}" cy="{18 + (6 if (x // 50) % 2 else 0)}" rx="5" ry="12" fill="#3f8f3a" stroke="#2a6a28" stroke-width="1"/>' for x in range(25, 800, 50)),
         ''.join(f'<circle cx="{x}" cy="{14 + (5 if (x // 50) % 2 else 1)}" r="7" fill="#ff9f1c" stroke="#e06b00" stroke-width="1.2"/>' for x in range(0, 801, 50)),
         # Om on the wall
         '<text x="340" y="96" text-anchor="middle" font-size="44" fill="#d0162b" opacity=".35" font-family="serif">ॐ</text>',
         '<text x="250" y="90" text-anchor="middle" font-size="26" fill="#d0162b" opacity=".3" font-family="serif">शुभ</text><text x="430" y="90" text-anchor="middle" font-size="26" fill="#d0162b" opacity=".3" font-family="serif">लाभ</text>',
         # chowki
         '<path d="M200 252 H480 L495 270 H185Z" fill="#b5804a" stroke="#6b3e1a" stroke-width="2"/><rect x="185" y="270" width="310" height="20" fill="#9a6532" stroke="#6b3e1a" stroke-width="2"/>',
         '<rect x="194" y="290" width="16" height="30" fill="#8a5528" stroke="#6b3e1a" stroke-width="1.6"/><rect x="470" y="290" width="16" height="30" fill="#8a5528" stroke="#6b3e1a" stroke-width="1.6"/>',
         on("cloth", '<path d="M196 246 H484 L499 270 V302 H181 V270Z" fill="#c8102e" stroke="#7a0a1c" stroke-width="1.6"/><path d="M181 294 H499" stroke="#ffcf3f" stroke-width="4"/><path d="M181 286 H499" stroke="#ffcf3f" stroke-width="1.2" stroke-dasharray="4 4"/>'
            + ''.join(f'<path d="M{x} 302 l3 8 l3 -8" fill="#ffcf3f"/>' for x in range(186, 496, 14))),
         # deities
         on("ganesha", f'<image href="{root}assets/gods/ganesha.svg" x="226" y="126" width="100" height="120"/>'),
         on("lakshmi", f'<image href="{root}assets/gods/lakshmi.svg" x="356" y="126" width="100" height="120"/>'),
         on("tilak_g", '<circle cx="276" cy="160" r="3.4" fill="#d0162b" stroke="#fff" stroke-width="1"/>'),
         on("tilak_l", '<circle cx="406" cy="152" r="3.4" fill="#d0162b" stroke="#fff" stroke-width="1"/>'),
         on("g_flowers_on", "".join(f'<circle cx="{x}" cy="240" r="7" fill="#ff9f1c" stroke="#e06b00"/><circle cx="{x}" cy="240" r="3" fill="#c94c00"/>' for x in (258, 276, 294))),
         on("garland", '<path d="M366 166 Q406 222 446 166" stroke="#3f8f3a" stroke-width="2" fill="none"/>' + "".join(f'<circle cx="{366 + i*8}" cy="{166 + (56 * (1 - ((i*8-40)/40)**2)) * 0.5:.0f}" r="4.6" fill="{["#ff9f1c", "#ffd23f"][i % 2]}"/>' for i in range(11))),
         on("rice", "".join(f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="1.3" fill="#fff6dc" stroke="#c9b98a" stroke-width=".5"/>' for x, y in [(300, 246), (318, 243), (338, 247), (352, 244), (372, 246), (390, 243), (326, 249), (362, 249)])),
         on("incense", place("incense", 206, 222, 50) + '<path class="smoke" d="M208 196 C200 184 216 176 208 162 C202 152 214 146 208 134" stroke="#c9c2b8" stroke-width="2.4" fill="none" opacity=".7"/>'),
         # floor: kalash spot, bhog, diya
         on("kalash_placed", place("kalash", 545, 296, 76) + on("coconut_on", place("coconut", 545, 250, 36))),
         on("bhog", place("sweets", 300, 344, 54)),
         on("diya_placed", f'<circle cx="412" cy="330" r="70" fill="url(#glow)" class="glow" data-on="lit"/>' + place("diya", 398, 342, 50) + on("lit", f'<g class="flicker">{place("flame", 419, 334.5, 34)}</g>')),
         # thali on the floor (gather here)
         '<ellipse cx="130" cy="408" rx="116" ry="40" fill="url(#pthali)" stroke="#8a6a12" stroke-width="2.4"/><ellipse cx="130" cy="404" rx="96" ry="30" fill="none" stroke="#a7821e" stroke-width="1.4" stroke-dasharray="3 5"/>',
         '<text x="130" y="448" text-anchor="middle" font-size="12" font-weight="800" fill="#fff3d6" font-family="Baloo 2, sans-serif" opacity=".9">PUJA THALI</text>',
    ]
    slots = {"diya": (60, 400), "roli": (98, 384), "akshat": (136, 380), "flowers": (174, 386), "kalash": (212, 398), "incense": (82, 424), "sweets": (132, 426), "bell": (184, 424)}
    for k, (x, y) in slots.items():
        used = {"diya": "diya_placed", "kalash": "kalash_placed", "sweets": "bhog"}.get(k)
        art = place(k, x, y, 40)
        s.append(on("g_" + k, off(used, art) if used else art))
    # family on the right
    s.append(on("family", person(612, 446, .95, top="#7a1f6b", bottom="#f4efe2", hair="bun", hair_col="#b9b9b9", female=True, extra=SAREE("#ffcf3f") + GLASSES)
                + person(700, 446, 1, top="#ffcf3f", bottom="#ffffff", hair="short", extra=TILAK)
                + person(770, 448, .78, top="#2e8b57", bottom="#c8102e", hair="braid", female=True)
                + on("pr_dadi", place("sweets", 612, 418, 26)) + on("pr_papa", place("sweets", 700, 418, 26)) + on("pr_didi", place("sweets", 770, 424, 22))))
    s.append('<text x="612" y="352" text-anchor="middle" class="nm">Dadi</text><text x="700" y="348" text-anchor="middle" class="nm">Papa</text><text x="770" y="370" text-anchor="middle" class="nm">Didi</text>')
    s.append(on("palm", palm(420, 418)))
    s.append('<g id="pops"></g>')
    # drop targets
    s.append('<g class="hits">'
             + hit("gather", 14, 364, 232, 88, "the puja thali", 40)
             + hit("chowki", 182, 118, 318, 186, "the chowki")
             + hit("ganesha", 222, 122, 108, 128, "Ganesha")
             + hit("lakshmi", 352, 122, 108, 128, "Lakshmi")
             + hit("deities", 214, 116, 254, 140, "Ganesha and Lakshmi")
             + hit("kalash_spot", 500, 248, 90, 92, "the floor beside the chowki", 40)
             + hit("kalash", 512, 222, 66, 116, "the kalash", 30)
             + hit("diya_spot", 362, 312, 76, 56, "the floor in front of the chowki", 28)
             + hit("bhog_spot", 268, 318, 66, 52, "the floor in front of Ganesha", 26)
             + hit("palm", 368, 392, 104, 52, "your palm", 26)
             + hit("dadi", 572, 330, 80, 120, "Dadi")
             + hit("papa", 660, 330, 80, 120, "Papa")
             + hit("didi", 738, 360, 62, 92, "Didi")
             + '</g></svg>')
    return "".join(s)


# ------------------------------------------------------------------ HAVAN scene
def havan_scene():
    W, H = 800, 460
    kx, ky = 400, 322
    s = [f'<svg id="rt-svg" class="rt-svg havan" viewBox="0 0 {W} {H}" role="img" aria-label="A havan in a courtyard at sunrise">',
         '<defs><linearGradient id="hs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fd3ee"/><stop offset=".7" stop-color="#ffe0b0"/><stop offset="1" stop-color="#ffc98a"/></linearGradient>'
         '<radialGradient id="hsun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3b0"/><stop offset=".5" stop-color="#ffcf4d"/><stop offset="1" stop-color="#ffcf4d" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="hc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2a86c"/><stop offset="1" stop-color="#c98a52"/></linearGradient>'
         '<radialGradient id="hglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffb347" stop-opacity=".55"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c8" stop-opacity=".95"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="252" fill="url(#hs)"/>',
         '<circle cx="706" cy="186" r="80" fill="url(#hsun)"/><circle cx="706" cy="186" r="30" fill="#ffd34d"/>',
         '<g class="sun-rays" style="transform-origin:706px 186px">' + ''.join(f'<path d="M706 186 m0 -44 l0 -14" stroke="#ffcf4d" stroke-width="3" stroke-linecap="round" transform="rotate({a} 706 186)"/>' for a in range(-90, 91, 30)) + '</g>',
         '<g class="clouds"><path d="M230 78 c-14 0 -18 -18 -4 -22 c2 -14 24 -16 30 -4 c10 -8 26 0 22 12 c12 2 10 14 0 14Z" fill="#fff" opacity=".9"/><path d="M440 52 c-10 0 -14 -12 -2 -15 c2 -10 18 -12 22 -3 c8 -6 20 0 16 9 c9 1 7 9 0 9Z" fill="#fff" opacity=".85"/></g>',
         '<path d="M340 102 q6 -6 12 0 q6 -6 12 0 M372 88 q5 -5 10 0 q5 -5 10 0" stroke="#5a4a3a" stroke-width="1.8" fill="none"/>',
         # hills (earth), river (water)
         '<path d="M0 206 C70 150 140 160 210 196 C270 168 330 172 380 204 C440 176 520 170 600 200 C650 186 720 196 800 210 V252 H0Z" fill="#8fb98b"/>',
         '<path d="M0 226 C90 196 180 204 260 224 C330 210 420 212 500 228 L800 232 V252 H0Z" fill="#6fa36b"/>',
         '<path d="M430 252 C470 238 520 240 560 232 C600 226 660 230 700 226 C740 224 780 228 800 228 V240 C760 238 720 240 690 242 C640 246 600 246 560 250 C520 254 480 252 470 252Z" fill="#6cc0e6" stroke="#4aa6d0" stroke-width="1.2"/>',
         # tree at left
         '<rect x="44" y="160" width="12" height="70" fill="#7a4a24"/><circle cx="50" cy="150" r="34" fill="#4f8f3a"/><circle cx="30" cy="166" r="20" fill="#5ea347"/><circle cx="72" cy="164" r="22" fill="#5ea347"/>',
         # compass
         '<g transform="translate(150 62)"><circle r="30" fill="#fff8e6" stroke="#c9922f" stroke-width="2"/><path d="M0 -24 L5 0 L0 24 L-5 0Z" fill="#c9922f"/><path d="M-24 0 L0 -5 L24 0 L0 5Z" fill="#7a1f2b"/>'
         '<text y="-32" text-anchor="middle" class="cp">N</text><text x="38" y="5" text-anchor="middle" class="cp">E</text><text y="44" text-anchor="middle" class="cp">S</text><text x="-38" y="5" text-anchor="middle" class="cp">W</text></g>',
         '<text x="706" y="128" text-anchor="middle" font-size="15" font-weight="800" fill="#b8541a" font-family="Baloo 2, sans-serif">East · पूर्व</text>',
         # courtyard
         f'<rect y="252" width="{W}" height="208" fill="url(#hc)"/>',
         ''.join(f'<path d="M0 {252+i*30} H{W}" stroke="#b77a44" stroke-width="1" opacity=".5"/>' for i in range(1, 7)),
         '<path d="M0 258 H800" stroke="#fff3d6" stroke-width="3" stroke-dasharray="2 10" opacity=".8"/>',
         # tulsi (plants)
         '<g><path d="M718 338 h52 l-6 40 h-40Z" fill="#c46a2b" stroke="#7a3b16" stroke-width="1.6"/><rect x="714" y="330" width="60" height="10" rx="3" fill="#d98a44" stroke="#7a3b16" stroke-width="1.4"/>'
         + ''.join(f'<ellipse cx="{744+dx}" cy="{318+dy}" rx="6" ry="9" fill="#3f8f3a" transform="rotate({r} {744+dx} {318+dy})"/>' for dx, dy, r in [(-12, 0, -30), (12, 0, 30), (-6, -14, -15), (6, -14, 15), (0, -26, 0), (-14, -18, -40), (14, -18, 40)])
         + '<path d="M744 330 V292" stroke="#2a6a28" stroke-width="2.4"/><text x="744" y="396" text-anchor="middle" class="nm">Tulsi</text></g>',
         # Ganesha on a small stand
         f'<rect x="92" y="296" width="62" height="10" rx="2" fill="#9a6532" stroke="#6b3e1a" stroke-width="1.4"/><rect x="98" y="306" width="6" height="20" fill="#8a5528"/><rect x="142" y="306" width="6" height="20" fill="#8a5528"/>'
         f'<image href="{root}assets/gods/ganesha.svg" x="95" y="228" width="56" height="67"/>',
         on("hv_g_flowers", "".join(f'<circle cx="{x}" cy="294" r="5" fill="#ff9f1c" stroke="#e06b00"/>' for x in (108, 123, 138))),
         # mats where people could sit
         off("you", '<g class="mats">' + place("asan", 230, 344, 70) + place("asan", 570, 344, 70) + place("asan", 400, 272, 70) + place("asan", 400, 414, 70) + '</g>'),
         # family arrives after you sit
         on("family", person(345, 290, .7, top="#7a1f6b", hair="bun", hair_col="#b9b9b9", female=True, extra=SAREE("#ffcf3f") + GLASSES)
            + person(455, 290, .7, top="#ffffff", bottom="#f4efe2", hair="grey", hair_col="#d9d9d9", extra=GLASSES + TILAK)
            + person(560, 372, .85, top="#ffcf3f", bottom="#ffffff", hair="short", extra=TILAK)
            + person(648, 376, .85, top="#c2185b", bottom="#f4efe2", hair="bun", female=True, extra=SAREE("#ffb627"))
            + on("pr_dadi", place("prasad", 345, 270, 24)) + on("pr_dada", place("prasad", 455, 270, 24)) + on("pr_papa", place("prasad", 560, 345, 26)) + on("pr_mummy", place("prasad", 648, 349, 26))
            + '<text x="345" y="213" text-anchor="middle" class="nm">Dadi</text><text x="455" y="213" text-anchor="middle" class="nm">Dada</text><text x="560" y="271" text-anchor="middle" class="nm">Papa</text><text x="648" y="275" text-anchor="middle" class="nm">Mummy</text>'),
         on("you", place("asan", 230, 350, 74) + child_side(222, 352)),
         # the havan kund
         f'<ellipse cx="{kx}" cy="{ky+10}" rx="150" ry="60" fill="url(#hglow)" data-on="lit" class="glow"/>',
         f'<path d="M{kx-72} {ky-24} H{kx+72} L{kx+98} {ky+16} H{kx-98}Z" fill="#b5652b" stroke="{COPPER_D}" stroke-width="2"/>',
         f'<path d="M{kx-54} {ky-16} H{kx+54} L{kx+72} {ky+10} H{kx-72}Z" fill="#5a2a10"/>',
         f'<path d="M{kx-98} {ky+16} H{kx+98} L{kx+92} {ky+52} H{kx-92}Z" fill="#c46a2b" stroke="{COPPER_D}" stroke-width="2"/>',
         f'<path d="M{kx-95} {ky+28} H{kx+95} M{kx-93} {ky+40} H{kx+93}" stroke="{COPPER_D}" stroke-width="1.4" opacity=".7"/>',
         f'<path d="M{kx-14} {ky+34} h28 M{kx} {ky+24} v20" stroke="#ffcf3f" stroke-width="2.4" opacity=".8"/>',
         fire(kx, ky + 2),
         on("ring", f'<circle cx="{kx}" cy="{ky-20}" r="64" fill="none" stroke="#fff3b0" stroke-width="4" class="ring"/>'),
         # samagri mat (gather here)
         '<path d="M14 398 H306 L314 456 H6Z" fill="#ffcf3f" stroke="#b77c12" stroke-width="2"/><path d="M14 404 H306" stroke="#c8102e" stroke-width="3"/>',
         '<text x="160" y="452" text-anchor="middle" font-size="11" font-weight="800" fill="#8a4f0a" font-family="Baloo 2, sans-serif">HAVAN THINGS</text>',
    ]
    slots = {"kalash": (42, 418), "wood": (96, 424), "ghee": (150, 418), "samagri": (204, 424), "camphor": (258, 418),
             "coconut": (282, 380), "flowers": (66, 384), "akshat": (122, 384)}
    for k, (x, y) in slots.items():
        art = place(k, x, y, 42 if k != "coconut" else 40)
        if k == "coconut":
            art = off("coconut_in", art + on("coco_ghee", f'<path d="M{x-10} {y-10} q10 -6 20 0" stroke="#ffd95a" stroke-width="4" fill="none" stroke-linecap="round"/>')
                      + on("coco_samagri", "".join(f'<circle cx="{x+dx}" cy="{y-12+dy}" r="1.8" fill="#7a5230"/>' for dx, dy in [(-6, 0), (0, -3), (6, 0), (3, 2), (-3, 2)])))
        s.append(on("g_" + k, art))
    # Shanti Path glows
    for k, (x, y, r) in {"sky": (650, 70, 60), "air": (262, 62, 46), "earth": (160, 196, 60), "water": (600, 238, 50), "plants": (744, 316, 46)}.items():
        s.append(on("sh_" + k, f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#halo)" class="halo"/>'))
    s.append(on("palm", palm(520, 424)))
    s.append('<g id="pops"></g>')
    s.append('<g class="hits">'
             + hit("gather", 4, 360, 318, 98, "the havan mat", 20)
             + hit("mat_w", 186, 316, 88, 52, "the west side of the kund", 18)
             + hit("mat_e", 526, 316, 88, 52, "the east side of the kund", 18)
             + hit("mat_n", 356, 250, 88, 44, "the north side of the kund", 18)
             + hit("mat_s", 356, 392, 88, 44, "the south side of the kund", 18)
             + hit("kund", kx - 100, ky - 90, 200, 144, "the havan kund", 20)
             + hit("ganesha", 88, 222, 70, 104, "Ganesha", 16)
             + hit("palm", 466, 396, 108, 56, "your palm", 26)
             + hit("coconut", 258, 356, 48, 48, "the coconut", 24)
             + hit("sky", 570, 20, 210, 110, "the sky", 30)
             + hit("air", 200, 30, 140, 70, "the air and clouds", 30)
             + hit("earth", 90, 160, 160, 70, "the earth and hills", 30)
             + hit("water", 520, 222, 170, 34, "the river", 16)
             + hit("plants", 708, 280, 74, 104, "the tulsi plant", 16)
             + hit("dadi", 316, 216, 60, 76, "Dadi")
             + hit("dada", 426, 216, 60, 76, "Dada")
             + hit("papa", 524, 276, 72, 98, "Papa")
             + hit("mummy", 612, 280, 72, 98, "Mummy")
             + '</g></svg>')
    return "".join(s)
