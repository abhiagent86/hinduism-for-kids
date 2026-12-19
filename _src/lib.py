"""Page template and small HTML helpers shared by every page."""
import os, html, urllib.parse
import art
from imgs import IMGS, CREDITS

ROOT_OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _asset_version():
    """Short hash of the shared assets, added to their URLs so browsers fetch fresh copies after a change."""
    import hashlib, glob
    h = hashlib.md5()
    for f in sorted(glob.glob(os.path.join(ROOT_OUT, "assets", "*.*"))):
        if f.endswith((".css", ".js")):
            h.update(open(f, "rb").read())
    for f in sorted(glob.glob(os.path.join(ROOT_OUT, "assets", "gods", "*.svg"))):
        h.update(open(f, "rb").read())
    return h.hexdigest()[:8]
V = _asset_version()

# Public address of the site, used for link previews. Change this when a custom domain is set up.
SITE_URL = "https://www.hinduquest.com/"

# (menu label, either a path or a list of (label, path, hint))
MENUS = [
    ("Gods and Goddesses", "gods/"),
    ("Stories", "stories/"),
    ("Day to Day Life", [
        ("Daily Puja and Prayers", "daily-puja/", "Home mandir, puja and mantras"),
        ("Symbols", "symbols/", "Om, lotus, rudraksha and more"),
        ("Festivals", "festivals/", "12 festivals with 2027 dates"),
        ("Values to Live By", "values/", "Eight ways to live well"),
    ]),
    ("Sacred Sites", [
        ("Inside a Mandir", "mandir/", "What to do in a temple"),
        ("Holy Places", "holy-places/", "Char Dham, jyotirlingas and a map of India"),
    ]),
    ("Core Beliefs", [
        ("Big Ideas", "big-ideas/", "What Hindus believe, in simple words"),
        ("Sacred Texts", "sacred-texts/", "The Vedas, the epics and more"),
        ("Bhagavad Gita", "gita/", "12 verses for young minds"),
        ("Life's Special Moments", "samskaras/", "The 16 samskaras"),
    ]),
    ("Play", [
        ("Quizzes", "quiz/", "Test yourself, two levels"),
        ("Be the Pandit-ji", "pandit-ji/", "Lead a puja or havan"),
        ("Who Am I?", "who-am-i/", "Guess the god from clues"),
    ]),
]

EMBLEMS = {
    "Core Beliefs": lambda: art.om(),
    "Gods and Goddesses": lambda: art.lotus("hl"),
    "Stories": lambda: art.scroll("hs"),
    "Day to Day Life": lambda: art.diya("hd"),
    "Sacred Sites": lambda: art.temple("ht"),
    "Play": lambda: art.conch("hc"),
    "Home": lambda: art.diya("hh"),
}

def esc(s):
    return html.escape(s, quote=True)

def rel(root, path):
    return root + path

def _sub_link(root, current_path, label, path, hint="", cls=""):
    aria = ' aria-current="page"' if path == current_path else ""
    dp = f' data-p="{path}"' if "#" not in path else ""
    h = f'<span class="hint">{esc(hint)}</span>' if hint else ""
    c = f' class="{cls}"' if cls else ""
    return f'<li{c}><a href="{root}{path}"{dp}{aria}>{esc(label)}{h}</a></li>'

def nav(root, current_path, current_menu):
    """Top bar: categories only. Each category opens a dropdown of its pages (on hover with a mouse, or on tap)."""
    from p_gods import DEITIES
    from p_stories import STORIES
    items = []
    for label, target in MENUS:
        cur = ' class="current"' if label == current_menu else ""
        if target == "gods/":
            subs = [_sub_link(root, current_path, "All gods and goddesses", "gods/", "Meet all fifteen"),
                    _sub_link(root, current_path, "The family tree", "gods/#family-tree", "Who is related to whom"),
                    _sub_link(root, current_path, "Vishnu's ten avatars", "gods/#avatars", "The Dashavatara"),
                    _sub_link(root, current_path, "Shiva's avatars", "gods/#shiva-avatars", "Hanuman, Nandi, Bhairava and more"),
                    _sub_link(root, current_path, "Mahadevi, the Great Goddess", "gods/#mahadevi", "Durga, Kali and the Navadurga"),
                    _sub_link(root, current_path, "Who to pray to, and when", "gods/#when", "")]
            chips = "".join(f'<a href="{root}gods/#{d[0]}">{esc(d[1])}</a>' for d in DEITIES)
            subs.append(f'<li class="chips" aria-label="Jump to a god or goddess">{chips}</li>')
            ul = f'<ul class="sub gods-sub">{"".join(subs)}</ul>'
        elif target == "stories/":
            subs = [_sub_link(root, current_path, "All stories", "stories/", "The story library", cls="span")]
            subs += [_sub_link(root, current_path, x["title"], f"stories/{x['slug']}/") for x in STORIES]
            ul = f'<ul class="sub cols-2">{"".join(subs)}</ul>'
        else:
            ul = f'<ul class="sub">{"".join(_sub_link(root, current_path, sl, sp, hint) for sl, sp, hint in target)}</ul>'
        items.append(f'<li{cur}><details><summary>{esc(label)}</summary>{ul}</details></li>')
    brand_svg = BRAND_MARK
    return f'''<nav class="site-nav" aria-label="Main"><div class="nav-in">
<a class="brand" href="{root}">{brand_svg}<span class="bn">Hindu<b>Quest</b></span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menus">Menu</button>
<ul class="menus" id="menus">{"".join(items)}</ul></div></nav>
{tabs(root, current_path)}'''

def tabs(root, current_path):
    """A bar under the header with every key section, one tap away (scrolls sideways on phones). Groups never split across lines."""
    def link(t, p):
        cur = p == current_path or (p == "stories/" and current_path.startswith("stories/"))
        dp = f' data-p="{p}"' if p else ""
        return f'<a href="{root}{p}"{dp}{" aria-current=" + chr(34) + "page" + chr(34) if cur else ""}>{esc(SHORT.get(t, t))}</a>'
    lis = [f'<li>{link("Home", "")}</li>']
    for label, target in MENUS:
        if isinstance(target, str):
            lis.append(f'<li>{link(label, target)}</li>')
        else:
            lis.append(f'<li class="grp"><span class="tab-group" aria-hidden="true">{esc(SHORT.get(label, label))}</span>' + "".join(link(sl, sp) for sl, sp, _ in target) + '</li>')
    return f'<nav class="tabs" aria-label="Key sections"><ul>{"".join(lis)}</ul></nav>'

SHORT = {"Daily Puja and Prayers": "Daily Puja", "Life's Special Moments": "Samskaras", "Values to Live By": "Values", "Gods and Goddesses": "Gods & Goddesses"}

def subnav(root, current_path, current_menu):
    for label, target in MENUS:
        if label == current_menu and not isinstance(target, str):
            cur_attr = ' aria-current="page"'
            links = "".join(
                f'<li><a href="{root}{sp}"{cur_attr if sp == current_path else ""}>{esc(sl)}</a></li>'
                for sl, sp, _ in target)
            return f'<ul class="subnav" aria-label="{esc(label)}">{links}</ul>'
    return ""

CSP = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://upload.wikimedia.org; "
       "font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests")

FOOT = '''<footer class="site-foot"><div class="in">
<p><b>HinduQuest</b> · Hinduism for children aged 6 to 15 and their families · written with a North Indian focus.</p>
<p class="byline">Presented by <b>Abhinav Singhal</b></p>
<p class="best-viewed">Best viewed on an iPad or a laptop.</p>
<p>Hindu families follow many traditions, and the same festival or prayer can look different from home to home. Coloured labels show what is <a href="{root}about/#labels">widely shared, from a particular text, regional or the view of one tradition</a>. When in doubt, ask your parents, grandparents or your family pandit.</p>
<p>Paintings and photos come from <a href="https://commons.wikimedia.org/">Wikimedia Commons</a>; each one is credited under the picture. Drawings on this site are original.</p>
<p class="foot-links"><a href="{root}">Home</a> · <a href="{root}about/">About this site</a> · <a href="{root}sources/">Sources</a> · <a href="{root}privacy/">Privacy</a> · <a href="{root}about/#feedback">Send feedback</a></p>
<p class="small">© 2026 Abhinav Singhal. Text and drawings: all rights reserved.</p>
</div></footer>'''

GAME_PAGES = {"", "stories/", "quiz/", "pandit-ji/", "who-am-i/", "about/", "sources/", "privacy/"}

def read_block(path):
    if path in GAME_PAGES:
        return ""
    return (f'<section class="quest-done" data-read-path="{path}"><div class="qd-in">'
            f'<div class="qd-text"><b>Your quest</b><span class="qd-status">Finished this page? Tick it off to move forward in your quest.</span></div>'
            f'<button class="btn alt qd-btn" type="button" aria-pressed="false">✓ I\'ve read this page</button></div>'
            f'<p class="qd-next"></p></section>')

import art_hero as _ah
_SKY = _ah.sky(moon=False).replace('class="hh-sky"', 'class="hh-sky small"', 1)
_RING = _ah.ring()

def slug(t):
    import re
    return re.sub(r"[^a-z]+", "-", t.lower()).strip("-")

_bm = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "brand-mark.svg")).read()
BRAND_MARK = _bm.replace('<svg xmlns="http://www.w3.org/2000/svg" ', '<svg aria-hidden="true" focusable="false" ', 1)

def page(path, title, menu, body, kicker="", lede="", h1=None, desc="", scripts=(), emblem=None, hero=None):
    depth = path.count("/")
    root = "../" * depth
    emb = (emblem or EMBLEMS.get(menu, EMBLEMS["Home"]))()
    emb = emb.replace("<svg ", '<svg class="emblem" ', 1)
    scr = "".join(f'<script src="{root}assets/{s}?v={V}" defer></script>' for s in scripts)
    full_title = "HinduQuest · Hinduism for Kids" if not path else f"{title} · HinduQuest"
    og_title = "HinduQuest: Hinduism for kids aged 6 to 15. Gods, stories, festivals and holy places" if not path else full_title
    import re as _re
    og_desc = _re.sub(r"<[^>]+>", "", desc or lede or "") or "A friendly guide to Hinduism for children aged 6 to 15 and their families."
    doc = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="no-referrer">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc or lede)}">
<meta name="author" content="Abhinav Singhal">
<link rel="stylesheet" href="{root}assets/fonts.css?v={V}">
<link rel="canonical" href="{SITE_URL}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="HinduQuest">
<meta property="og:title" content="{esc(og_title)}">
<meta property="og:description" content="{esc(og_desc)}">
<meta property="og:url" content="{SITE_URL}{path}">
<meta property="og:image" content="{SITE_URL}assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="HinduQuest, Hinduism for kids aged 6 to 15: the Om Compass logo over a dusk sky with temples and a river of floating diyas">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{root}assets/style.css?v={V}">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{root}assets/icons/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{root}assets/icons/apple-touch-icon.png">
<link rel="manifest" href="{root}manifest.webmanifest">
<meta name="theme-color" content="#5c1622">
<meta name="application-name" content="HinduQuest">
<meta name="apple-mobile-web-app-title" content="HinduQuest">
<script src="{root}assets/img.js?v={V}"></script>
</head>
<body>
<a class="skip" href="#main">Skip to the page</a>
{nav(root, path, menu)}
{hero or f'''<header class="hero dusk hm-{slug(menu)}"><div class="toran" aria-hidden="true"></div>{_SKY}<div class="skyline" aria-hidden="true"></div><div class="hero-in"><div>
<p class="kicker">{kicker or esc(menu)}</p><h1>{h1 or esc(title)}</h1><p class="lede">{lede}</p></div><div class="emblem-wrap">{_RING}{emb}</div>
{subnav(root, path, menu)}</div></header>'''}
<main id="main" class="wrap">
{body.replace("{root}", root).replace("assets/games.css", "assets/games.css?v=" + V)}
{read_block(path)}
</main>
{FOOT.replace("{root}", root)}
<script src="{root}assets/quest.js?v={V}" defer></script><script src="{root}assets/site.js?v={V}" defer></script>{scr}
</body>
</html>
'''
    doc = fix_heading_levels(doc)
    out_dir = os.path.join(ROOT_OUT, path)
    os.makedirs(out_dir, exist_ok=True)
    import re
    doc = re.sub(r'(assets/gods/[a-z]+(?:-head)?\.svg)(?=["\'])', r'\1?v=' + V, doc)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(doc)
    return os.path.join(path, "index.html")

def fix_heading_levels(doc):
    """Screen readers expect headings not to skip levels (h1 then h4). Where the page's design uses a
    smaller heading tag, keep the tag (and its look) but tell assistive tech the outline level."""
    import re
    a, b = doc.find('<main id="main"'), doc.find('</main>')
    if a < 0 or b < 0:
        return doc
    stack = [(1, 1)]
    def one(m):
        if m.group(1):
            return m.group(0)
        n, attrs = int(m.group(2)), m.group(3)
        while stack and stack[-1][0] >= n:
            stack.pop()
        eff = stack[-1][1] + 1 if stack else 1
        stack.append((n, eff))
        if eff == n or "aria-level" in attrs:
            return m.group(0)
        return f'<h{n}{attrs} aria-level="{eff}">'
    mid = re.sub(r'(<script\b.*?</script>)|<h([1-6])\b([^>]*)>', one, doc[a:b], flags=re.S)
    return doc[:a] + mid + doc[b:]

# ---------- content helpers ----------
def img_url(key, width=500):
    """Direct Wikimedia CDN address. Going through Special:FilePath makes an extra server request
    per picture, and Commons throttles bursts of those, so build the static thumbnail path instead."""
    import hashlib
    from imgs import WIDTHS
    width = 960 if width > 700 else (330 if width <= 330 else 500)
    name = IMGS[key].replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    q = urllib.parse.quote(name, safe="_-.()")
    base = f"https://upload.wikimedia.org/wikipedia/commons/"
    if WIDTHS.get(key, 99999) <= width:
        return f"{base}{h[0]}/{h[:2]}/{q}"
    return f"{base}thumb/{h[0]}/{h[:2]}/{q}/{width}px-{q}"

def alt_url(key, width=500):
    width = 960 if width > 700 else (330 if width <= 330 else 500)
    name = IMGS[key].replace(" ", "_")
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name, safe="_-.,()'") + f"?width={width}"

def file_url(key):
    name = IMGS[key].replace(" ", "_")
    return "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(name, safe="_-.,()'")

def fig(key, caption, cls="", width=640, alt=None):
    credit, lic = CREDITS[key]
    alt = alt or caption.split(".")[0]
    return (f'<figure class="real {cls}"><img src="{img_url(key, width)}" alt="{esc(alt)}" loading="lazy" '
            f'crossorigin="anonymous" data-retry><figcaption>{caption} '
            f'<a href="{file_url(key)}">{esc(credit)}, {esc(lic)}</a></figcaption></figure>')

NAMES = {"ganesha": "Ganesha", "shiva": "Shiva", "parvati": "Parvati", "vishnu": "Vishnu", "lakshmi": "Lakshmi", "brahma": "Brahma",
         "saraswati": "Saraswati", "rama": "Rama", "sita": "Sita", "hanuman": "Hanuman", "krishna": "Krishna", "radha": "Radha",
         "durga": "Durga", "kali": "Kali", "ganga": "Ganga Maa", "kartikeya": "Kartikeya", "shravan": "Shravan Kumar", "sati": "Sati", "arjuna": "Arjuna", "bhima": "Bhima", "karna": "Karna", "duryodhana": "Duryodhana", "bhishma": "Bhishma", "draupadi": "Draupadi", "yudhishthira": "Yudhishthira", "manthan": "Samudra Manthan"}

def drawn(id_, caption="", cls=""):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<figure class="drawn {cls}"><img src="{{root}}assets/gods/{id_}.svg" width="300" height="360" '
            f'alt="A drawing of {NAMES[id_]}" loading="lazy">{cap}</figure>')

def cast(ids, note=""):
    figs = "".join(f'<figure class="drawn"><img src="{{root}}assets/gods/{i}.svg" width="300" height="360" alt="A drawing of {NAMES[i]}" loading="lazy"><figcaption>{NAMES[i]}</figcaption></figure>' for i in ids)
    return f'<div class="cast cast-{len(ids)}">{figs}</div>'

def deeper(inner, label="Go deeper"):
    return (f'<details class="deeper"><summary>{label} <span class="age">Ages 10–15</span></summary>'
            f'<div class="body">{inner}</div></details>')

def tryit(inner, head="Try this at home"):
    return f'<div class="callout try"><b class="h">{head}</b>{inner}</div>'

def families(inner, head="Families do this differently"):
    return f'<div class="callout families"><b class="h">{head}</b>{inner}</div>'

def safety(inner, head="Stay safe"):
    return f'<div class="callout safety"><b class="h">{head}</b>{inner}</div>'

def verse(ref, sa, tr, mean, extra=""):
    sa_html = "<br>".join(esc(x) for x in sa.split("\n"))
    tr_html = "<br>".join(esc(x) for x in tr.split("\n"))
    return (f'<div class="verse"><p class="ref">{ref}</p><p class="sa" lang="sa">{sa_html}</p>'
            f'<p class="tr">{tr_html}</p><p class="mean">{mean}</p>{extra}</div>')

def teaches(points, head="What this story teaches"):
    lis = "".join(f"<li>{p}</li>" for p in points)
    return f'<div class="teaches"><h4>{head}</h4><ul class="ticks">{lis}</ul></div>'

def section(id_, title, inner, intro=""):
    i = f'<p class="intro">{intro}</p>' if intro else ""
    return f'<section class="section" id="{id_}"><h2>{title}</h2>{i}{inner}</section>'
