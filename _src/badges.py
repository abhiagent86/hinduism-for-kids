"""The nine HinduQuest badges: one medal each, written to assets/badges/<slug>.svg by build.py.

Each medal: two crossed ribbons, a gold sunburst disc and a symbol for the activity.
The home page shelf, the quest map and each game's winning screen show these pictures.
"""
import math

# Om, from Baloo 2's Devanagari, as an outline centred on (0, 0), 30 units tall
OM_D = "M-7.2 12.5Q-8.8 12.5 -10.1 12.1Q-11.5 11.8 -12.3 11.1Q-13.1 10.4 -13.1 9.4Q-13.1 8.5 -12.6 7.9Q-12.1 7.2 -11.5 7.1Q-10.8 7.6 -9.8 8.1Q-8.8 8.6 -7.7 8.6Q-6.6 8.6 -6 8.1Q-5.4 7.6 -5.4 6.8Q-5.4 6 -5.8 5.5Q-6.3 5 -7.2 5H-10Q-10.3 4.7 -10.4 4.2Q-10.6 3.7 -10.6 3.1Q-10.6 2.5 -10.4 2Q-10.3 1.5 -10 1.2H-7.7Q-6.7 1.2 -6.2 0.8Q-5.7 0.3 -5.7 -0.5Q-5.7 -1.2 -6.2 -1.8Q-6.7 -2.3 -7.9 -2.3Q-8.6 -2.3 -9.3 -2Q-10 -1.8 -10.4 -1.3Q-11.2 -1.6 -11.7 -2.2Q-12.1 -2.8 -12.1 -3.6Q-12.1 -4.4 -11.6 -4.9Q-11 -5.5 -9.9 -5.9Q-8.8 -6.2 -7.2 -6.2Q-5.2 -6.2 -3.8 -5.6Q-2.4 -5 -1.6 -3.9Q-0.8 -2.7 -0.8 -1.1Q-0.8 -0 -1.2 0.8Q-1.6 1.7 -2.2 2.3Q-2.8 2.8 -3.4 3.1Q-1.9 3.4 -1.1 4.4Q-0.3 5.4 -0.3 6.9Q-0.3 9.4 -2 11Q-3.7 12.5 -7.2 12.5ZM-4.1 4.6Q-4.1 4.6 -4.1 4.1Q-4 3.6 -4 3.1Q-4 2.7 -4 2.7Q-3.7 2.8 -3.1 3Q-2.6 3.2 -2 3.2Q-1.2 3.2 -0.7 2.7Q-0.2 2.3 0.2 1.6Q0.5 0.9 0.9 0.1Q1.3 -0.7 2 -1.4Q2.6 -2.1 3.7 -2.5Q4.7 -3 6.4 -3Q8.7 -3 10.2 -2.1Q11.7 -1.2 12.4 0.4Q13.1 1.9 13.1 3.9Q13.1 5.8 12.3 7.4Q11.5 9 9.9 10Q8.3 11 6.1 11Q4.2 11 3.1 10.4Q2 9.8 2 8.7Q2 7.5 2.8 6.6Q3.2 6.7 4 6.9Q4.8 7.1 5.3 7.1Q6.9 7.1 7.5 6.2Q8.2 5.2 8.2 3.7Q8.2 2.3 7.8 1.5Q7.4 0.8 6.5 0.8Q5.8 0.8 5.4 1.3Q5 1.8 4.6 2.6Q4.3 3.4 3.7 4.1Q3.2 4.9 2.3 5.4Q1.4 6 -0.1 6Q-0.9 6 -2 5.7Q-3.1 5.4 -4.1 4.6ZM3.7 -12.5Q4.6 -12.5 5.2 -12Q5.8 -11.4 5.8 -10.5Q5.8 -9.6 5.2 -9Q4.6 -8.5 3.7 -8.5Q2.8 -8.5 2.2 -9Q1.6 -9.6 1.6 -10.5Q1.6 -11.4 2.2 -12Q2.8 -12.5 3.7 -12.5ZM3.7 -7.6Q4.9 -7.6 5.8 -8.1Q6.7 -8.5 7.2 -9.3Q8 -9.2 8.6 -8.6Q9.2 -8.1 9.2 -7.2Q9.2 -5.9 7.8 -5Q6.4 -4.1 3.7 -4.1Q1 -4.1 -0.4 -5Q-1.8 -5.9 -1.8 -7.2Q-1.8 -8.1 -1.2 -8.6Q-0.6 -9.2 0.3 -9.3Q0.8 -8.5 1.7 -8.1Q2.6 -7.6 3.7 -7.6Z"

GOLD = [("0", "#fff1b8"), (".45", "#ffcf4a"), ("1", "#d9921a")]


def _sym_lotus():
    p = lambda L, w: f"M0 {-L} C{w*.55:.1f} {-L*.72:.1f} {w} {-L*.35:.1f} 0 0 C{-w} {-L*.35:.1f} {-w*.55:.1f} {-L*.72:.1f} 0 {-L}Z"
    return (f'<g transform="translate(0 9)"><path d="{p(19,7)}" fill="#d94f7a" transform="rotate(-60)"/><path d="{p(19,7)}" fill="#d94f7a" transform="rotate(60)"/>'
            f'<path d="{p(22,8)}" fill="#e86b92" transform="rotate(-28)"/><path d="{p(22,8)}" fill="#e86b92" transform="rotate(28)"/><path d="{p(25,8.5)}" fill="#f6a5bd"/></g>')


def _sym_book():
    return ('<path d="M-20 -12 Q-10 -16 0 -11 V15 Q-10 10 -20 14Z" fill="#fff8e6" stroke="#7a1f2b" stroke-width="2.2" stroke-linejoin="round"/>'
            '<path d="M20 -12 Q10 -16 0 -11 V15 Q10 10 20 14Z" fill="#fff8e6" stroke="#7a1f2b" stroke-width="2.2" stroke-linejoin="round"/>'
            '<path d="M-16 -5 Q-9 -8 -4 -5 M-16 1 Q-9 -2 -4 1 M-16 7 Q-9 4 -4 7 M4 -5 Q9 -8 16 -5 M4 1 Q9 -2 16 1 M4 7 Q9 4 16 7" stroke="#c98b5e" stroke-width="1.6" fill="none" stroke-linecap="round"/>')


def _sym_bell():
    return ('<circle cx="0" cy="-17" r="3.2" fill="#7a1f2b"/><path d="M0 -14 V-11" stroke="#7a1f2b" stroke-width="2.4"/>'
            '<path d="M-12 9 C-12 -4 -9 -11 0 -11 C9 -11 12 -4 12 9 L15 13 H-15Z" fill="#7a1f2b"/>'
            '<path d="M-7 -2 C-6 -6 -4 -8 -1 -8" stroke="#ffcf4a" stroke-width="2" fill="none" stroke-linecap="round"/><circle cx="0" cy="17" r="3.4" fill="#7a1f2b"/>')


def _sym_temple():
    return ('<path d="M0 -10 V-22 L9 -19 L0 -16" fill="#d9381e" stroke="#7a1f2b" stroke-width="1.4" stroke-linejoin="round"/>'
            '<path d="M-11 16 V2 C-11 -6 -6 -12 0 -14 C6 -12 11 -6 11 2 V16Z" fill="#7a1f2b"/>'
            '<path d="M-21 16 V7 Q-16 1 -11 7 V16Z M21 16 V7 Q16 1 11 7 V16Z" fill="#7a1f2b"/>'
            '<path d="M-4 16 V8 Q0 4 4 8 V16Z" fill="#ffcf4a"/><rect x="-24" y="16" width="48" height="4" rx="1.5" fill="#7a1f2b"/>')


def _sym_om():
    return f'<path d="{OM_D}" fill="#7a1f2b" transform="translate(0 1) scale(1.15)"/>'


def _sym_trophy():
    return ('<path d="M-12 -16 H12 V-4 C12 6 6 10 0 10 C-6 10 -12 6 -12 -4Z" fill="#7a1f2b"/>'
            '<path d="M-12 -12 C-21 -12 -21 0 -11 2 M12 -12 C21 -12 21 0 11 2" stroke="#7a1f2b" stroke-width="3" fill="none"/>'
            '<path d="M-3 10 H3 V15 H-3Z" fill="#7a1f2b"/><rect x="-10" y="15" width="20" height="5" rx="1.5" fill="#7a1f2b"/>'
            '<path d="M0 -12 L2.2 -7 L7.5 -6.6 L3.4 -3.2 L4.7 2 L0 -0.8 L-4.7 2 L-3.4 -3.2 L-7.5 -6.6 L-2.2 -7Z" fill="#ffcf4a"/>')


def _sym_detective():
    return ('<circle cx="-4" cy="-4" r="12" fill="#fff8e6" stroke="#7a1f2b" stroke-width="4"/>'
            '<path d="M5 5 L17 17" stroke="#7a1f2b" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M-10 -7 Q-8 -11 -4 -12" stroke="#c98b5e" stroke-width="2" fill="none" stroke-linecap="round"/>'
            '<text x="-4" y="1" text-anchor="middle" font-size="13" font-weight="800" fill="#7a1f2b" font-family="sans-serif">?</text>')


def _sym_diya():
    return ('<path d="M0 -22 C6 -14 7 -8 3 -3 C1.5 -1 -1.5 -1 -3 -3 C-7 -8 -6 -14 0 -22Z" fill="#f28c28"/>'
            '<path d="M0 -14 C3 -9 3 -6 1 -4 C0 -3 -1 -3 -1.5 -4 C-3 -6 -3 -9 0 -14Z" fill="#fff1a6"/>'
            '<path d="M-20 3 Q0 -2 20 3 Q17 17 0 18 Q-17 17 -20 3Z" fill="#7a1f2b"/><path d="M-20 3 Q0 -2 20 3 Q0 7 -20 3Z" fill="#c4562a"/>')


def _sym_fire():
    return ('<path d="M0 -22 C9 -12 15 -5 13 5 C12 12 6 15 0 15 C-6 15 -12 12 -13 5 C-15 -3 -8 -8 -7 -15 C-3 -10 -3 -6 -2 -4 C2 -10 3 -15 0 -22Z" fill="#e0561b"/>'
            '<path d="M1 -6 C6 0 8 4 6 9 C5 12 2 13 0 13 C-3 13 -6 11 -6 7 C-6 3 -3 1 -2 -2 C0 1 1 2 1 4 C3 1 3 -2 1 -6Z" fill="#ffcf4a"/>'
            '<path d="M-17 15 L17 21 M17 15 L-17 21" stroke="#7a1f2b" stroke-width="4" stroke-linecap="round"/>')


# key, slug, name, how to win, link, symbol, ribbon colours
BADGES = [
    ("quiz:gods", "quiz-gods", "Gods Star", "Score 8+ in the Gods quiz", "quiz/", _sym_lotus, ("#c2185b", "#f28c28")),
    ("quiz:stories", "quiz-stories", "Stories Star", "Score 8+ in the Stories quiz", "quiz/", _sym_book, ("#1565c0", "#f28c28")),
    ("whoami", "whoami", "Story Detective", "Score 20+ in Who Am I?", "who-am-i/", _sym_detective, ("#2e7d32", "#ffb627")),
    ("quiz:life", "quiz-life", "Daily Life Star", "Score 8+ in the Daily Life quiz", "quiz/", _sym_bell, ("#6a1b9a", "#f28c28")),
    ("pandit:puja", "pandit-puja", "Junior Pandit: Puja", "Lead the Diwali puja in Be the Pandit-ji", "pandit-ji/", _sym_diya, ("#7a1f2b", "#ffb627")),
    ("pandit:havan", "pandit-havan", "Junior Pandit: Havan", "Lead the havan in Be the Pandit-ji", "pandit-ji/", _sym_fire, ("#d9381e", "#ffb627")),
    ("quiz:sites", "quiz-sites", "Sacred Sites Star", "Score 8+ in the Sacred Sites quiz", "quiz/", _sym_temple, ("#00838f", "#f28c28")),
    ("quiz:beliefs", "quiz-beliefs", "Big Ideas Star", "Score 8+ in the Core Beliefs quiz", "quiz/", _sym_om, ("#4527a0", "#f28c28")),
    ("quiz:grand", "quiz-grand", "Grand Quiz Champion", "Score 12+ out of 15 in the Grand Quiz", "quiz/", _sym_trophy, ("#7a1f2b", "#d4a62a")),
]


def medal(slug, sym, c1, c2):
    cx, cy = 50, 78
    pts = []
    for i in range(48):
        r = 37 if i % 2 == 0 else 33
        a = math.pi * 2 * i / 48 - math.pi / 2
        pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in GOLD)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 120"><defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1">{stops}</linearGradient>
<linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff8ec"/><stop offset="1" stop-color="#ffe6a8"/></linearGradient></defs>
<path d="M22 0 H44 L60 48 H40Z" fill="{c1}"/><path d="M78 0 H56 L40 48 H60Z" fill="{c2}"/>
<path d="M33 0 L49 48 M67 0 L51 48" stroke="#ffffff" stroke-width="2" opacity=".55"/>
<polygon points="{" ".join(pts)}" fill="#b9861f"/>
<circle cx="{cx}" cy="{cy}" r="32" fill="url(#g)" stroke="#a77314" stroke-width="1.5"/>
<circle cx="{cx}" cy="{cy}" r="25" fill="url(#r)" stroke="#d9a53a" stroke-width="2"/>
<g transform="translate({cx} {cy})">{sym()}</g>
<path d="M28 64 A26 26 0 0 1 46 50" stroke="#ffffff" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/>
</svg>'''


def write(root):
    import os, json
    d = os.path.join(root, "assets", "badges")
    os.makedirs(d, exist_ok=True)
    for key, slug, name, how, href, sym, (c1, c2) in BADGES:
        open(os.path.join(d, slug + ".svg"), "w").write(medal(slug, sym, c1, c2))


def data():
    """What the home page and games need to know about each badge."""
    return [{"k": k, "s": s, "name": n, "how": h, "href": href} for k, s, n, h, href, _sym, _c in BADGES]
