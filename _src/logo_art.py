"""HinduQuest logo options.

Four directions, each drawn as plain SVG with the lettering converted to
outlines (so the logo looks the same everywhere, with no font needed):

  1. diya     - a flat oil lamp: light that guides the quest
  2. compass  - an Om at the centre of a lotus compass: finding your way
  3. rekha    - a wordmark with a Devanagari-style top line (shirorekha)
  4. lotusq   - the Q of Quest as a ring holding a lotus

Run this file to write the option SVGs to _src/logos/.
"""
import math, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "assets", "fonts")
BALOO = os.path.join(FONTS, "baloo-2-latin-800-normal.woff2")
BALOO_DEVA = os.path.join(FONTS, "baloo-2-devanagari-800-normal.woff2")

# Site palette
MAROON = "#5c1622"
MAROON2 = "#7a1e2a"
NIGHT = "#241452"  # the home page hero purple
NIGHT2 = "#4a1c5c"
CREAM = "#fff3d6"
GOLD = "#ffb627"
GOLD_LT = "#ffe9a3"
SAFFRON = "#f28c28"
EMBER = "#e0561b"

_cache = {}


def _font(path):
    if path not in _cache:
        f = TTFont(path)
        _cache[path] = (f, f.getBestCmap(), f.getGlyphSet(), f["head"].unitsPerEm)
    return _cache[path]


def metrics(path=BALOO):
    f, _, _, upm = _font(path)
    os2 = f["OS/2"]
    return os2.sCapHeight / upm, os2.sxHeight / upm


def text_d(text, size, x=0.0, y=0.0, track=0.0, path=BALOO):
    """SVG path data for `text` with its baseline at y. Returns (d, width)."""
    _, cmap, gs, upm = _font(path)
    s = size / upm
    pen = SVGPathPen(gs)
    cx = x
    for i, ch in enumerate(text):
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        cx += gs[g].width * s + (track if i < len(text) - 1 else 0)
    return pen.getCommands(), cx - x


def glyph_bounds(ch, size, path=BALOO):
    _, cmap, gs, upm = _font(path)
    bp = BoundsPen(gs)
    gs[cmap[ord(ch)]].draw(bp)
    x0, y0, x1, y1 = bp.bounds
    s = size / upm
    return x0 * s, y0 * s, x1 * s, y1 * s, gs[cmap[ord(ch)]].width * s


def grad(uid, stops, x2="0", y2="1"):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{uid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>'


# ---------------------------------------------------------------- icons
# Every icon is drawn in a 120 x 120 box. `dark` = drawn for a dark
# background (maroon or night); otherwise for cream or white.

def icon_diya(uid, dark=True):
    rim = "#ffd08a" if dark else "#f6a65a"
    return f'''<defs>{grad(uid+"f", [(0, GOLD_LT), (.55, GOLD), (1, EMBER)])}
{grad(uid+"b", [(0, SAFFRON), (1, "#b8400f")])}</defs>
<path d="M60 8 C76 30 84 46 74 60 C70 66 65 69 60 69 C55 69 50 66 46 60 C36 46 44 30 60 8Z" fill="url(#{uid}f)"/>
<path d="M60 34 C66 44 68 52 64 58 C62 61 61 62 60 62 C59 62 58 61 56 58 C52 52 54 44 60 34Z" fill="{CREAM}"/>
<path d="M10 72 Q60 64 110 72 Q104 104 60 106 Q16 104 10 72Z" fill="url(#{uid}b)"/>
<path d="M10 72 Q60 64 110 72 Q60 80 10 72Z" fill="{rim}"/>
<g fill="{GOLD_LT}" opacity=".9"><circle cx="40" cy="89" r="3"/><circle cx="60" cy="92" r="3"/><circle cx="80" cy="89" r="3"/></g>'''


def _petal(length, width, base=0.0):
    """A pointed lotus petal, pointing up from (0, -base) to (0, -length)."""
    L, w, b = length, width, base
    return (f"M0 {-L:.1f} C{w*.55:.1f} {-L*.72:.1f} {w:.1f} {-(b+(L-b)*.35):.1f} 0 {-b:.1f} "
            f"C{-w:.1f} {-(b+(L-b)*.35):.1f} {-w*.55:.1f} {-L*.72:.1f} 0 {-L:.1f}Z")


def icon_compass(uid, dark=True):
    petal_main = CREAM if dark else MAROON2
    petal_small = "#f6c98a" if dark else "#c9784a"
    disc = MAROON2 if dark else MAROON
    out = [f'<defs>{grad(uid+"n", [(0, GOLD_LT), (.6, GOLD), (1, EMBER)])}</defs>',
           '<g transform="translate(60 60)">',
           f'<circle r="47" fill="none" stroke="{GOLD}" stroke-width="4"/>']
    for k in range(4):  # short diagonal petals
        out.append(f'<path d="{_petal(43, 8, 14)}" fill="{petal_small}" transform="rotate({45 + 90*k})"/>')
    for k, a in enumerate((90, 180, 270)):  # long petals east, south, west
        out.append(f'<path d="{_petal(58, 12, 14)}" fill="{petal_main}" transform="rotate({a})"/>')
    out.append(f'<path d="{_petal(60, 13, 14)}" fill="url(#{uid}n)"/>')  # north, in gold
    out.append(f'<circle r="25" fill="{disc}" stroke="{GOLD}" stroke-width="3"/>')
    # Om, from Baloo 2's Devanagari, centred on the disc
    x0, y0, x1, y1, _ = glyph_bounds("ॐ", 36, BALOO_DEVA)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    d, _ = text_d("ॐ", 36, -cx, cy, path=BALOO_DEVA)
    out.append(f'<path d="{d}" fill="{GOLD}"/>')
    out.append('</g>')
    return "".join(out)


def icon_lotusq(uid, dark=True):
    lot = CREAM if dark else MAROON2
    lot2 = "#f6c98a" if dark else "#c9784a"
    # Ring with a gap at the lower right, where a petal forms the tail of the Q
    r, sw = 40, 13
    a0, a1 = math.radians(52), math.radians(28)  # gap between these angles (clockwise from +x)
    # draw arc from just after the gap, all the way round, to just before it
    sx, sy = 60 + r*math.cos(a0), 60 + r*math.sin(a0)
    ex, ey = 60 + r*math.cos(a1), 60 + r*math.sin(a1)
    ring = f'M{sx:.1f} {sy:.1f} A{r} {r} 0 1 1 {ex:.1f} {ey:.1f}'
    return f'''<defs>{grad(uid+"r", [(0, GOLD_LT), (.5, GOLD), (1, SAFFRON)], x2="1", y2="1")}
{grad(uid+"t", [(0, GOLD), (1, EMBER)], x2="1", y2="1")}</defs>
<path d="{ring}" fill="none" stroke="url(#{uid}r)" stroke-width="{sw}" stroke-linecap="round"/>
<path d="{_petal(46, 11, 0)}" fill="url(#{uid}t)" transform="translate(88 86) rotate(135)"/>
<g transform="translate(60 76)">
<path d="{_petal(30, 10, 0)}" fill="{lot2}" transform="rotate(-62)"/>
<path d="{_petal(30, 10, 0)}" fill="{lot2}" transform="rotate(62)"/>
<path d="{_petal(36, 11, 0)}" fill="{lot2}" transform="rotate(-28)"/>
<path d="{_petal(36, 11, 0)}" fill="{lot2}" transform="rotate(28)"/>
<path d="{_petal(42, 12, 0)}" fill="{lot}"/>
</g>'''


def flame(cx, base_y, h, uid):
    w = h * .42
    return (f'<path d="M{cx} {base_y-h:.1f} C{cx+w*.6:.1f} {base_y-h*.62:.1f} {cx+w:.1f} {base_y-h*.32:.1f} {cx+w*.55:.1f} {base_y-h*.08:.1f} '
            f'C{cx+w*.3:.1f} {base_y:.1f} {cx-w*.3:.1f} {base_y:.1f} {cx-w*.55:.1f} {base_y-h*.08:.1f} '
            f'C{cx-w:.1f} {base_y-h*.32:.1f} {cx-w*.6:.1f} {base_y-h*.62:.1f} {cx} {base_y-h:.1f}Z" fill="url(#{uid})"/>')


def rekha_mark(uid, size=100, dark=True, x=0, y=None):
    """HINDUQUEST in capitals hanging from a top line, with a flame on the line.
    Returns (svg, width, height). y is the baseline."""
    cap, _ = metrics()
    track = size * .015
    capH = cap * size
    y = capH + size * .42 if y is None else y
    d1, w1 = text_d("HINDU", size, x, y, track)
    gap = size * .03
    d2, w2 = text_d("QUEST", size, x + w1 + gap, y, track)
    top = y - capH
    barH = size * .13
    bar_y = top - barH * .5
    bx0, bx1 = x - size * .04, x + w1 + gap + w2 + size * .04
    c1 = CREAM if dark else MAROON
    c2 = GOLD if dark else SAFFRON
    fx = x + w1 + gap / 2
    svg = (f'<defs>{grad(uid, [(0, GOLD_LT), (.55, GOLD), (1, EMBER)])}</defs>'
           f'<rect x="{bx0:.1f}" y="{bar_y:.1f}" width="{bx1-bx0:.1f}" height="{barH:.1f}" rx="{barH*.3:.1f}" fill="{c1}"/>'
           f'<path d="{d1}" fill="{c1}"/><path d="{d2}" fill="{c2}"/>'
           + flame(round(fx, 1), bar_y + barH * .25, size * .5, uid))
    return svg, bx1 - x + size * .04, y + size * .05


def icon_rekha(uid, dark=True):
    """Square monogram for option 3: HQ under the top line, with the flame."""
    cap, _ = metrics()
    size = 62
    capH = cap * size
    d1, w1 = text_d("H", size, 0, 0)
    d2, w2 = text_d("Q", size, 0, 0)
    gap = 4
    total = w1 + gap + w2
    x = 60 - total / 2
    y = 60 + capH / 2 + 12
    d1, _ = text_d("H", size, x, y)
    d2, _ = text_d("Q", size, x + w1 + gap, y)
    top = y - capH
    barH = 9
    bar_y = top - barH * .5
    c1 = CREAM if dark else MAROON
    c2 = GOLD if dark else SAFFRON
    return (f'<defs>{grad(uid, [(0, GOLD_LT), (.55, GOLD), (1, EMBER)])}</defs>'
            f'<rect x="{x-4:.1f}" y="{bar_y:.1f}" width="{total+8:.1f}" height="{barH}" rx="2" fill="{c1}"/>'
            f'<path d="{d1}" fill="{c1}"/><path d="{d2}" fill="{c2}"/>'
            + flame(round(x + w1 + gap / 2, 1), bar_y + 1.5, 30, uid))


ICONS = {"diya": icon_diya, "compass": icon_compass, "rekha": icon_rekha, "lotusq": icon_lotusq}

NAMES = {
    "diya": ("The Diya", "A simple oil lamp, the light that guides the quest. Echoes the site's motto, “Lead me from darkness to light”, and the lamp already in the menu bar."),
    "compass": ("Om Compass", "Om at the heart of a lotus compass, with the north petal in gold. Says “find your way”, the journey at the centre of HinduQuest."),
    "rekha": ("Shirorekha", "The name in capitals hanging from a top line, as Hindi letters hang from the shirorekha, with a diya flame on the line. Grown-up and typographic."),
    "lotusq": ("Lotus Q", "The Q of Quest is a golden ring holding a lotus, with a petal for its tail. A bold, simple mark that stays clear even as a tiny app icon."),
}


# ---------------------------------------------------------------- lockups

def wordmark(size, x, y, dark=True):
    """HinduQuest in Baloo 2, baseline at y. Returns (svg, width)."""
    d1, w1 = text_d("Hindu", size, x, y, size * .005)
    d2, w2 = text_d("Quest", size, x + w1 + size * .01, y, size * .005)
    c1 = CREAM if dark else MAROON
    c2 = GOLD if dark else SAFFRON
    return f'<path d="{d1}" fill="{c1}"/><path d="{d2}" fill="{c2}"/>', w1 + size * .01 + w2


def tagline(size, x, y, dark=True, text="HINDUISM FOR KIDS AGED 6 TO 15"):
    d, w = text_d(text, size, x, y, size * .14)
    return f'<path d="{d}" fill="{GOLD_LT if dark else MAROON2}" opacity="{.85 if dark else .8}"/>', w


def lockup(key, dark=True, h=120, tag=False, uid=None):
    """Horizontal logo: icon + name. Returns a complete <svg> sized to fit."""
    uid = uid or f"{key}{'d' if dark else 'l'}{h}{int(tag)}"
    cap, _ = metrics()
    if key == "rekha":
        size = h * .56
        mark, w, _ = rekha_mark(uid, size, dark, x=0, y=h * .5 + cap * size * .5 + h * .1)
        parts = [mark]
        width = w
        if tag:
            t, tw = tagline(h * .13, 0, h * .5 + cap * size * .5 + h * .1 + h * .26, dark)
            parts.append(t)
            width = max(width, tw)
        H = h * (1.18 if tag else 1)
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {H:.0f}" width="{width:.0f}" height="{H:.0f}">{"".join(parts)}</svg>'
    icon = ICONS[key](uid, dark)
    s = h / 120
    size = h * .5
    gap = h * .1
    x = h + gap
    base = h * .5 + cap * size * .5 + (-h * .06 if tag else 0)
    wm, ww = wordmark(size, x, base, dark)
    parts = [f'<g transform="scale({s:.4f})">{icon}</g>', wm]
    width = x + ww
    if tag:
        t, tw = tagline(h * .1, x + h * .02, base + h * .2, dark)
        parts.append(t)
        width = max(width, x + h * .02 + tw)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {h:.0f}" width="{width:.0f}" height="{h:.0f}">{"".join(parts)}</svg>'


def app_icon(key, px=180, rounded=True, scale=None):
    """Home-screen app icon: the mark on the home page's purple.
    rounded=False gives a full-bleed square (iOS and Android round it themselves)."""
    uid = f"{key}ai{px}{int(rounded)}"
    inner = ICONS[key](uid, True)
    pad = 0.1 if key != "rekha" else 0.04
    sc = scale or (1 - 2 * pad)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="{px}" height="{px}">'
            f'<defs>{grad(uid+"bg", [(0, NIGHT), (1, NIGHT2)])}</defs>'
            f'<rect width="120" height="120" rx="{26 if rounded else 0}" fill="url(#{uid}bg)"/>'
            f'<g transform="translate({60-60*sc:.1f} {60-60*sc:.1f}) scale({sc:.3f})">{inner}</g></svg>')


def mark_svg(key, dark=True, uid="mk"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">{ICONS[key](uid, dark)}</svg>'


BRAND = "compass"  # the chosen logo (18 Dec 2026)


def make_brand():
    """Write the chosen logo's files into the site (run by hand after changing the logo;
    needs fontTools and Playwright). build.py then only copies text, no fonts needed."""
    root = os.path.join(HERE, "..")
    a = os.path.join(root, "assets")
    ic = os.path.join(a, "icons")
    os.makedirs(ic, exist_ok=True)
    open(os.path.join(a, "brand-mark.svg"), "w").write(mark_svg(BRAND, True, "bm"))
    open(os.path.join(a, "brand-mark-light.svg"), "w").write(mark_svg(BRAND, False, "bl"))
    open(os.path.join(a, "favicon.svg"), "w").write(app_icon(BRAND, 32))
    pngs = [  # (file, px, rounded, scale)
        ("favicon-32.png", 32, True, None),
        ("apple-touch-icon.png", 180, False, None),
        ("icon-192.png", 192, True, None),
        ("icon-512.png", 512, True, None),
        ("icon-maskable-512.png", 512, False, 0.66),
    ]
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name, px, rounded, scale in pngs:
            pg = b.new_page(viewport={"width": px, "height": px})
            svg = app_icon(BRAND, px, rounded, scale)
            pg.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
            pg.screenshot(path=os.path.join(ic, name), omit_background=rounded,
                          clip={"x": 0, "y": 0, "width": px, "height": px})
            pg.close()
        b.close()
    import shutil
    shutil.copy(os.path.join(ic, "apple-touch-icon.png"), os.path.join(root, "apple-touch-icon.png"))
    print("brand files written:", BRAND)


if __name__ == "__main__":
    import sys
    if "--brand" in sys.argv:
        make_brand(); raise SystemExit
    out = os.path.join(HERE, "logos")
    os.makedirs(out, exist_ok=True)
    for k in ICONS:
        for dark in (True, False):
            for tag in (False, True):
                open(os.path.join(out, f"{k}-{'dark' if dark else 'light'}{'-tag' if tag else ''}.svg"), "w").write(lockup(k, dark, 120, tag))
        open(os.path.join(out, f"{k}-icon.svg"), "w").write(app_icon(k))
    print("written to", out)
