"""Build the HinduQuest book from the built website.

    python3 _src/book/book.py            # book.html + PDF in _book/
    python3 _src/book/book.py --html     # book.html only

Reads the finished pages (run _src/build.py first), keeps the reading content, leaves out
everything interactive, and assembles one book.html in the agreed order. The PDF is rendered
with headless Chrome; contents and cross-reference page numbers are filled in by re-rendering
until they are stable. The website code is not touched.
"""
import argparse, copy, html, os, re, subprocess, sys, time, urllib.parse
from bs4 import BeautifulSoup, NavigableString

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
ROOT = os.path.dirname(SRC)
OUT = os.path.join(ROOT, "_book")
PHOTOS = os.path.join(ROOT, "..", "hinduquest-book", "photos")
sys.path.insert(0, SRC)
sys.path.insert(0, HERE)
import imgs, new_pages as NP

# ---------------------------------------------------------------- settings
INCLUDE = {
    "older_reader_boxes": True,   # "Go deeper" panels, printed open
    "quizzes": False,             # not built yet: would add quiz pages + answers
    "games": False,               # Who Am I?, Be the Pandit-ji
    "quest": False,               # tracker, badges, certificate
    "page_refs": True,            # "(page N)" after links to other chapters
}

def page(path, sections=None, exclude=(), intro=False, lead=True):
    return {"path": path, "sections": sections, "exclude": set(exclude), "intro": intro, "lead": lead}

def new(html_text):
    return {"new": html_text}

STORY_CIRCLES = [
    ("When the world was young", ["churning-ocean", "dhruva", "prahlad-holika", "ganga-to-earth"]),
    ("Shiva's family", ["sati-shakti-peethas", "parvati-shiva", "ganesha-birth", "ganesha-race"]),
    ("The Goddess fights back", ["durga-mahishasura", "kali-raktabija"]),
    ("The great epics", ["hanuman-sun", "shravan-kumar", "ramayana", "krishna-vrindavan", "mahabharata"]),
]

QUESTS = [
    {"key": "begins", "name": "The Quest Begins", "sub": "Welcome, Explorer!", "chapters": [
        ("welcome", "Welcome, explorer!", [new(NP.WELCOME)]),
        ("one-minute", "Hinduism in one minute", [page("index.html", ["one-minute"])]),
        ("questions", "Big questions to explore", [new(NP.QUESTIONS)]),
        ("kit", "Your explorer's kit", [new(NP.KIT), page("about/", ["labels"])]),
    ]},
    {"key": "god", "name": "GodQuest", "sub": "Meet the Divine Family", "chapters": [
        ("why", "Why so many gods?", [page("big-ideas/", ["many-forms"])]),
        ("tree", "The divine family tree", [page("gods/", ["family-tree"], intro=True)]),
        ("meet", "Meet the gods and goddesses", [page("gods/", ["meet"])]),
        ("avatars", "Vishnu's ten avatars and Shiva's forms", [page("gods/", ["avatars", "shiva-avatars"])]),
        ("mahadevi", "Mahadevi, the Great Goddess", [page("gods/", ["mahadevi"])]),
        ("when", "Who do we pray to, and when?", [page("gods/", ["when", "@callouts"])]),
    ]},
    {"key": "story", "name": "StoryQuest", "sub": "Heroes, Demons and Daring Deeds", "chapters": [
        (slug, None, [page(f"stories/{slug}/")]) for _, slugs in STORY_CIRCLES for slug in slugs
    ]},
    {"key": "life", "name": "LifeQuest", "sub": "Hinduism Every Day", "chapters": [
        ("symbols", "Signs and symbols", [page("symbols/")]),
        ("prayer", "Prayer at home: puja, mantras and aarti", [page("daily-puja/")]),
        ("mandir", "Inside a mandir", [page("mandir/")]),
        ("holy-places", "Journeys to holy places", [page("holy-places/")]),
        ("festivals", "Festivals through the year", [page("festivals/")]),
        ("samskaras", "From first breath to last: life's special moments", [page("samskaras/")]),
    ]},
    {"key": "wisdom", "name": "WisdomQuest", "sub": "The Big Questions", "chapters": [
        ("bigideas", "The big ideas", [page("big-ideas/", exclude=["many-forms"])]),
        ("texts", "Where the wisdom is kept: the sacred texts", [page("sacred-texts/")]),
        ("gita", "The Song of God: twelve verses of the Gita", [page("gita/")]),
        ("values", "Your turn: values to live by", [page("values/")]),
    ]},
]
CIRCLE_OF = {slug: name for name, slugs in STORY_CIRCLES for slug in slugs}
EXCLUDED_PAGES = {"quiz/", "pandit-ji/", "who-am-i/", "privacy/", "stories/", ""}
GAME_PAGES = {"quiz/", "pandit-ji/", "who-am-i/"}

# web-only wording, reworded for print (exact text-node substrings)
WEB_WORDING = {
    "This page follows common North Indian practice": "This book follows common North Indian practice",
    "Tap a number on the map to jump to it.": "Each number on the map matches a numbered place in this chapter.",
    "; open the box below to sing all eight verses.": "; all eight verses are in the box below.",
    "Many of the stories on this site come from them.": "Many of the stories in this book come from them.",
    "The ideas and stories on this site come from": "The ideas and stories in this book come from",
    "with links to free translations where they exist,": "with web addresses for free translations where they exist,",
    "When a detail on this site comes from a retelling": "When a detail in this book comes from a retelling",
    "Drawings of the gods, maps and games were made for this site.": "Drawings of the gods and the maps were made for HinduQuest.",
    "Drawings on this site are original.": "Drawings in this book are original.",
    " page to see some of India's most famous temples.": " to see some of India's most famous temples.",
    # the book is evergreen: no exact festival dates (agreed 19 December 2026)
    "in the order they come in 2027.": "in the order they come through the year.",
    "Twelve festivals in 2027": "Twelve festivals through the year",
    "Festival dates follow the Hindu lunar calendar for New Delhi.": "Festivals follow the Hindu lunar calendar, so their exact dates change every year.",
}

# ---------------------------------------------------------------- helpers
def slug_of(path):
    s = path.strip("/").replace("/", "-").replace("index.html", "") or "home"
    return s or "home"

def load_main(path):
    f = os.path.join(ROOT, path if path.endswith(".html") else path + "index.html")
    soup = BeautifulSoup(open(f, encoding="utf-8").read(), "html.parser")
    title = soup.find("h1").get_text(" ", strip=True) if soup.find("h1") else path
    return soup.find("main"), title

PHOTO_KEY = {name.replace(" ", "_"): key for key, name in imgs.IMGS.items()}

def photo_key_from_url(url):
    p = urllib.parse.urlparse(url).path
    parts = p.split("/")
    if "thumb" in parts:
        fname = parts[parts.index("thumb") + 3]
    else:
        fname = parts[-1]
    return PHOTO_KEY.get(urllib.parse.unquote(fname))

# ---------------------------------------------------------------- harvest + transform
class Book:
    def __init__(self):
        self.anchor_map = {}      # "gods/#vishnu" or "gods/" -> book id
        self.photos_used = []     # (key, local or None)
        self.missing_photos = []
        self.styles_done = set()
        self.words = {}           # chapter key -> (site words, book words)
        self.show_urls = False

    # map every page path / section id that will appear in the book to a book anchor
    def plan_anchors(self):
        for q in QUESTS:
            for key, _t, parts in q["chapters"]:
                for p in parts:
                    if "path" not in p:
                        continue
                    path = p["path"] if p["path"] != "index.html" else ""
                    self.anchor_map.setdefault(path, "ch-" + key)
                    main, _ = load_main(p["path"])
                    for el in main.find_all(id=True):
                        self.anchor_map.setdefault(f"{path}#{el['id']}", f"p-{slug_of(p['path'])}--{el['id']}")
        # the labels explanation lives in the explorer's kit
        self.anchor_map["about/#labels"] = "ch-kit"
        self.anchor_map["about/"] = "ch-kit"

    def resolve(self, page_path, href):
        """Turn a site href into a book anchor id, or None to unwrap the link."""
        if href.startswith(("http:", "https:", "mailto:")):
            return None
        base = "https://x/" + (page_path if page_path != "index.html" else "")
        full = urllib.parse.urlparse(urllib.parse.urljoin(base, href))
        path = full.path.lstrip("/")
        path = re.sub(r"index\.html$", "", path)
        frag = full.fragment
        if frag and f"{path}#{frag}" in self.anchor_map:
            return self.anchor_map[f"{path}#{frag}"]
        if path in EXCLUDED_PAGES and path != "":
            return None
        return self.anchor_map.get(path)

    def transform(self, frag, page_path, soup):
        pslug = slug_of(page_path)
        ids = {el["id"] for el in frag.find_all(id=True)}
        # ids: prefix, so pages can sit side by side
        for el in frag.find_all(id=True):
            el["id"] = f"p-{pslug}--{el['id']}"
        for attr in ("aria-labelledby", "aria-describedby", "for", "aria-controls"):
            for el in frag.find_all(attrs={attr: True}):
                el[attr] = " ".join(f"p-{pslug}--{v}" if v in ids else v for v in el[attr].split())
        def fix_url_refs(text):
            return re.sub(r"url\(#([\w-]+)\)", lambda m: f"url(#p-{pslug}--{m.group(1)})" if m.group(1) in ids else m.group(0), text)
        for el in frag.find_all(True):
            for a, v in list(el.attrs.items()):
                if isinstance(v, str) and "url(#" in v:
                    el[a] = fix_url_refs(v)
        # page <style> blocks: keep once per page, fix #id selectors and relative urls
        for st in frag.find_all("style"):
            if pslug in self.styles_done:
                st.decompose(); continue
            css = st.string or ""
            css = re.sub(r"#([A-Za-z][\w-]*)", lambda m: f"#p-{pslug}--{m.group(1)}" if m.group(1) in ids else m.group(0), css)
            css = fix_url_refs(css)
            css = re.sub(r"url\((['\"]?)(?!data:|https?:|#)([^)'\"]+)\1\)", lambda m: f"url({m.group(1)}{self.asset(page_path, m.group(2))}{m.group(1)})", css)
            st.string = css
        if frag.find("style") is not None or any(True for _ in frag.find_all("style")):
            self.styles_done.add(pslug)
        # callouts that only point to the games
        for c in frag.select(".callout"):
            for a in c.find_all("a", href=True):
                base = "https://x/" + (page_path if page_path != "index.html" else "")
                tp = urllib.parse.urlparse(urllib.parse.urljoin(base, a["href"])).path.lstrip("/")
                if tp in GAME_PAGES:
                    c.decompose(); break
        # web-only wording
        for t in frag.find_all(string=True):
            new_t = str(t)
            for old, rep in WEB_WORDING.items():
                if old in new_t:
                    new_t = new_t.replace(old, rep)
            if new_t != str(t):
                t.replace_with(new_t)
        # festivals: drop the year's exact dates, keep the Hindu month and add its usual Western months
        if page_path == "festivals/":
            months = {}
            cal = frag.find(id=f"p-{pslug}--calendar")
            if cal is not None:
                cells = [t for t in cal.stripped_strings]
                for i, t in enumerate(cells[:-2]):
                    if re.fullmatch(r"[A-Z][a-z]+", t) and re.fullmatch(r"[A-Z][a-z]{2}\u2013[A-Z][a-z]{2}", cells[i + 2] or ""):
                        months[t] = cells[i + 2]
            full = {"Jan": "January", "Feb": "February", "Mar": "March", "Apr": "April", "May": "May", "Jun": "June",
                    "Jul": "July", "Aug": "August", "Sep": "September", "Oct": "October", "Nov": "November", "Dec": "December"}
            for d in frag.select("p.date"):
                d.decompose()
            for m in frag.find_all("p", class_="small"):
                txt = m.get_text(" ", strip=True)
                if not txt.startswith("Hindu month:"):
                    continue
                if "(solar)" in txt:
                    extra = "every year in mid-January"
                else:
                    first = re.match(r"Hindu month:\s*([A-Z][a-z]+)", txt)
                    rng = months.get(first.group(1)) if first else None
                    extra = ("usually " + "\u2013".join(full[x] for x in rng.split("\u2013"))) if rng else ""
                if extra:
                    m.append(" \u00b7 " + extra)
        # drop web-only furniture
        for sel in ["ul.toc", "p.tl-strip", "section.quest-done", "nav.story-nav", "nav", "button", "script", "form", "input"]:
            for el in frag.select(sel):
                el.decompose()
        for p in frag.find_all("p"):
            b = p.find("b")
            if b and b.get_text(strip=True).startswith("Linked to"):
                p.decompose()
        for p in frag.select("p.muted.small"):
            a = p.find("a", href=re.compile("#where-from"))
            if a:
                a.decompose()
                for s in list(p.contents)[::-1]:
                    if isinstance(s, NavigableString) and s.strip() in ("·", ""):
                        s.extract()
                    else:
                        break
        # fold-outs: printed open
        for d in frag.find_all("details"):
            summ = d.find("summary")
            age = summ.find(class_="age") if summ else None
            label_txt = ""
            age_txt = ""
            if summ:
                if age:
                    age_txt = age.get_text(" ", strip=True); age.extract()
                else:
                    age_txt = ""
                label_txt = summ.get_text(" ", strip=True)
                summ.decompose()
            body = d.find(class_="body") or d
            box = soup.new_tag("div", attrs={"class": "older" if age_txt else "foldout"})
            lab = soup.new_tag("p", attrs={"class": "older-label"})
            if age_txt:
                title = "For older readers" if label_txt.lower().startswith("go deeper") else f"For older readers: {label_txt}"
                lab.string = title
                sp = soup.new_tag("span"); sp.string = age_txt; lab.append(" "); lab.append(sp)
            else:
                lab.string = label_txt
            box.append(lab)
            for c in list(body.contents):
                box.append(c.extract())
            if not INCLUDE["older_reader_boxes"] and age_txt:
                d.decompose()
            else:
                d.replace_with(box)
        # links
        def drop_link(a):
            # keep the element (its class may carry layout, e.g. family-tree nodes), lose the link
            if a.get("class"):
                a.name = "span"
                for k in ("href", "target", "rel"):
                    if k in a.attrs: del a[k]
            else:
                a.unwrap()
        for a in frag.find_all("a"):
            href = a.get("href", "")
            classes = a.get("class") or []
            if href.startswith("#") and len(href) > 1:
                target = href[1:]
                if target in ids:
                    a["href"] = f"#p-{pslug}--{target}"
                    continue
                href = (page_path if page_path != "index.html" else "") + href
                href = "/" + href  # absolute within site
            tgt = self.resolve(page_path, href) if href else None
            if self.show_urls and href.startswith("http") and "wikimedia.org/wiki/File" not in href:
                sp = soup.new_tag("span", attrs={"class": "url"}); sp.string = f" ({href.split('://', 1)[1].rstrip('/')})"
                a.insert_after(sp)
            if tgt is None or "pill" in classes or "tl" in classes or a.find_parent(class_=re.compile(r"\btl\b")) or a.find_parent("figcaption"):
                drop_link(a); continue
            a["href"] = "#" + tgt
            if not classes:
                a["class"] = ["xref"]
            for k in ("target", "rel"):
                if k in a.attrs: del a[k]
        # images
        for img in frag.find_all("img"):
            for k in ("loading", "crossorigin", "data-retry", "srcset", "sizes", "decoding"):
                if k in img.attrs: del img[k]
            src = img.get("src", "")
            if "upload.wikimedia.org" in src:
                key = photo_key_from_url(src)
                local = os.path.join(PHOTOS, f"{key}.jpg") if key else None
                if local and os.path.exists(local):
                    # copy next to book.html so the local renderer can serve it
                    os.makedirs(os.path.join(OUT, "photos"), exist_ok=True)
                    dst = os.path.join(OUT, "photos", f"{key}.jpg")
                    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(local):
                        import shutil; shutil.copy2(local, dst)
                    img["src"] = f"photos/{key}.jpg"
                    self.photos_used.append((key, "print"))
                else:
                    # stand-in: the website's own 500px picture would need the network at render time;
                    # use a labelled placeholder so the plain PDF still shows where each photo goes
                    self.missing_photos.append(key or src)
                    ph = soup.new_tag("div", attrs={"class": "photo-todo"})
                    ph.string = "Photo to come: " + (img.get("alt") or key or "")
                    img.replace_with(ph)
            else:
                img["src"] = self.asset(page_path, src)
        # svg <image href> and <use> relative assets
        for im in frag.find_all(["image"]):
            for k in ("href", "xlink:href"):
                if im.get(k) and not im[k].startswith(("data:", "#", "http")):
                    im[k] = self.asset(page_path, im[k])
        for el in frag.find_all(style=True):
            el["style"] = re.sub(r"url\((['\"]?)(?!data:|https?:|#)([^)'\"]+)\1\)", lambda m: f"url({m.group(1)}{self.asset(page_path, m.group(2))}{m.group(1)})", el["style"])
        # headings: chapter title is the book's h2; demote page headings one level
        for h in frag.find_all(re.compile(r"^h[1-5]$")):
            lvl = int(h.name[1])
            h.name = f"h{min(lvl + 1, 6)}"
        return frag

    def asset(self, page_path, src):
        if not src or src.startswith(("data:", "http", "#")):
            return src
        base = "https://x/" + (page_path if page_path != "index.html" else "")
        p = urllib.parse.urlparse(urllib.parse.urljoin(base, src)).path.lstrip("/")
        q = urllib.parse.urlparse(urllib.parse.urljoin(base, src)).query
        return "../" + p + (("?" + q) if q else "")

    def harvest(self, part, soup, chapter_title):
        main, page_title = load_main(part["path"])
        main = copy.copy(main)
        kids = []
        secs = part["sections"]
        if secs is None:
            for c in main.find_all(recursive=False):
                if c.name == "section" and c.get("id") in part["exclude"]:
                    continue
                kids.append(c)
        else:
            # page-level style first, optional intro, then the named sections in order
            kids += main.find_all("style", recursive=False)
            if part["intro"]:
                kids += main.select(":scope > p.intro")
            for s in secs:
                if s == "@callouts":
                    kids += main.select(":scope > div.callout")
                else:
                    el = main.find(id=s)
                    if el is not None:
                        kids.append(el)
        wrapper = soup.new_tag("div", attrs={"class": "harvest", "data-from": part["path"]})
        for k in kids:
            wrapper.append(k.extract() if k.parent else k)
        self.transform(wrapper, part["path"], soup)
        # a chapter made of one section: drop that section's own heading (the chapter title replaces it)
        if secs and len([s for s in secs if not s.startswith("@")]) == 1:
            sec = wrapper.find("section")
            if sec is not None:
                h = sec.find(re.compile(r"^h[2-4]$"))
                if h is not None and h.find_parent("section") is sec and sec.find(re.compile(r"^h[2-4]$")) is h:
                    h.decompose()
        return wrapper, page_title

# ---------------------------------------------------------------- assemble
def words_of(el):
    t = BeautifulSoup(str(el), "html.parser")
    for x in t.find_all(["style", "script", "svg"]):
        x.decompose()
    return len(t.get_text(" ").split())

def site_words(part):
    main, _ = load_main(part["path"])
    main = copy.copy(main)
    for sel in ["ul.toc", "p.tl-strip", "section.quest-done", "nav", "button", "style", "script", "svg"]:
        for el in main.select(sel):
            el.decompose()
    for p in main.find_all("p"):
        b = p.find("b")
        if b and b.get_text(strip=True).startswith("Linked to"):
            p.decompose()
    if part["sections"] is not None:
        keep = [main.find(id=s) for s in part["sections"] if not s.startswith("@")]
        if "@callouts" in (part["sections"] or []):
            keep += main.select(":scope > div.callout")
        if part["intro"]:
            keep += main.select(":scope > p.intro")
        return sum(words_of(k) for k in keep if k is not None)
    return sum(words_of(c) for c in main.find_all(recursive=False) if not (c.name == "section" and c.get("id") in part["exclude"]))

def build(pages=None, blanks=None):
    """pages: anchor id -> printed page number (None on the first pass);
    blanks: quest ids that need a blank page before them so they open on a right-hand page."""
    pages = pages or {}
    blanks = blanks or {}
    bk = Book()
    bk.plan_anchors()
    soup = BeautifulSoup("<!DOCTYPE html><html lang='en-GB'><head></head><body></body></html>", "html.parser")
    head, body = soup.head, soup.body
    head.append(BeautifulSoup(
        "<meta charset='utf-8'><title>HinduQuest: Discover the Gods, Stories and Wonders of Hinduism</title>"
        "<link rel='stylesheet' href='../assets/fonts.css'><link rel='stylesheet' href='../assets/style.css'>"
        "<link rel='stylesheet' href='book.css'>", "html.parser"))

    def add(html_text):
        frag = BeautifulSoup(html_text, "html.parser")
        for c in list(frag.contents):
            body.append(c)

    # title page
    add(f"""<section class="titlepage"><img class="logo" src="../assets/brand-mark.svg" alt="">
      <h1 class="book-title">{NP.TITLE}</h1><p class="book-sub">{NP.SUBTITLE}</p>
      <p class="book-line">{NP.COVER_LINE}</p><p class="book-author">{NP.AUTHOR}</p></section>""")
    add(f"""<section class="copyright">{NP.COPYRIGHT}</section>""")
    # contents
    toc = ["<section class='contents' id='contents'><h2 class='front-h'>Contents</h2><ol class='toc-book'>"]
    for q in QUESTS:
        qid = "q-" + q["key"]
        toc.append(f"<li class='toc-q'><a href='#{qid}'><span class='t'><b>{q['name']}</b> <i>{q['sub']}</i></span><span class='pg'>{pages.get(qid, '000')}</span></a></li>")
        last_circle = None
        for key, title, parts in q["chapters"]:
            if title is None:
                _, title = load_main(parts[0]["path"])
            c = CIRCLE_OF.get(key)
            if c and c != last_circle:
                toc.append(f"<li class='toc-circle'>{c}</li>"); last_circle = c
            toc.append(f"<li class='toc-ch'><a href='#ch-{key}'><span class='t'>{html.escape(title)}</span><span class='pg'>{pages.get('ch-' + key, '000')}</span></a></li>")
    for key, title in [("credits", "Photo credits"), ("sources", "Sources"), ("glossary", "Glossary"), ("author", "About the author"), ("keep", "Keep exploring")]:
        toc.append(f"<li class='toc-back'><a href='#bm-{key}'><span class='t'>{title}</span><span class='pg'>{pages.get('bm-' + key, '000')}</span></a></li>")
    toc.append("</ol></section>")
    add("".join(toc))

    report = []
    for q in QUESTS:
        qid = "q-" + q["key"]
        if blanks.get(qid):
            add('<div class="blank-page"></div>')
        add(f"""<section class="quest-opener" id="{qid}">
          <img class="q-mark" src="../assets/brand-mark.svg" alt=""><h1 class="q-name">{q['name']}</h1>
          <p class="q-sub">{q['sub']}</p><div class="q-text">{NP.QUEST_OPENERS[q['key']]}</div></section>""")
        last_circle = None
        for key, title, parts in q["chapters"]:
            c = CIRCLE_OF.get(key)
            chap = soup.new_tag("section", attrs={"class": "bk-chapter", "id": "ch-" + key, "data-quest": q["name"]})
            if c and c != last_circle:
                k = soup.new_tag("p", attrs={"class": "circle"}); k.string = c; chap.append(k); last_circle = c
            h = soup.new_tag("h2", attrs={"class": "ch-title"})
            chap.append(h)
            site_w = book_w = 0
            for p in parts:
                if "new" in p:
                    frag = BeautifulSoup(p["new"], "html.parser")
                    box = soup.new_tag("div", attrs={"class": "newtext"})
                    for cc in list(frag.contents):
                        box.append(cc)
                    chap.append(box)
                else:
                    w, page_title = bk.harvest(p, soup, title)
                    if title is None:
                        title = page_title
                    site_w += site_words(p)
                    book_w += words_of(w)
                    chap.append(w)
            h.string = title
            body.append(chap)
            if site_w:
                report.append((q["name"], title, site_w, book_w))

    # back matter
    cred = ["<section class='backmatter' id='bm-credits'><h2 class='ch-title'>Photo credits</h2><p>Paintings and photographs come from Wikimedia Commons and are used under the licences shown.</p><ul class='credits'>"]
    used = set(k for k, _ in bk.photos_used) | set(m for m in bk.missing_photos if m in imgs.IMGS)
    for k, name in imgs.IMGS.items():
        if k not in used:
            continue
        who, lic = imgs.CREDITS.get(k, ("", ""))
        cred.append(f"<li><b>{html.escape(name.rsplit('.', 1)[0])}</b>. {html.escape(who)}. {html.escape(lic)}.</li>")
    cred.append("</ul></section>")
    add("".join(cred))
    src_main, _ = load_main("sources/")
    src_main = copy.copy(src_main)
    sw = soup.new_tag("section", attrs={"class": "backmatter", "id": "bm-sources"})
    hh = soup.new_tag("h2", attrs={"class": "ch-title"}); hh.string = "Sources"; sw.append(hh)
    holder = soup.new_tag("div", attrs={"class": "harvest"})
    for c in list(src_main.find_all(recursive=False)):
        holder.append(c.extract())
    bk.show_urls = True
    bk.transform(holder, "sources/", soup)
    bk.show_urls = False
    sw.append(holder)
    body.append(sw)
    add(f"<section class='backmatter' id='bm-glossary'><h2 class='ch-title'>Glossary</h2>{NP.GLOSSARY}</section>")
    add(f"<section class='backmatter' id='bm-author'><h2 class='ch-title'>About the author</h2>{NP.ABOUT_AUTHOR}</section>")
    add(f"<section class='backmatter closing' id='bm-keep'><h2 class='ch-title'>Keep exploring</h2>{NP.CLOSING}</section>")

    # cross-reference page numbers
    if INCLUDE["page_refs"]:
        seen_refs = {}
        for a in body.find_all("a", class_="xref"):
            tgt = a.get("href", "#")[1:]
            if a.find_parent(class_="contents") or a.find_parent("svg"):
                continue
            ch_of_link = a.find_parent("section", class_="bk-chapter")
            tgt_el = body.find(id=tgt)
            ch_of_tgt = tgt_el if (tgt_el is not None and "bk-chapter" in (tgt_el.get("class") or [])) else (tgt_el.find_parent("section", class_="bk-chapter") if tgt_el is not None else None)
            if ch_of_link is not None and ch_of_tgt is ch_of_link:
                continue   # same chapter: no page number needed
            seen = seen_refs.setdefault(id(ch_of_link), set())
            tgt_page_key = ch_of_tgt.get("id") if ch_of_tgt is not None else tgt
            if tgt in seen:
                continue   # one page number per target per chapter is enough
            seen.add(tgt)
            sp = soup.new_tag("span", attrs={"class": "pref"})
            sp.string = f" (page {pages.get(tgt, '000')})"
            a.insert_after(sp)

    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "book.html"), "w", encoding="utf-8").write(str(soup))
    return bk, report

# ---------------------------------------------------------------- render
def render(pdf_path, port=8771):
    from playwright.sync_api import sync_playwright
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(0.8)
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
            pg = b.new_page(viewport={"width": 450, "height": 860})
            pg.goto(f"http://127.0.0.1:{port}/_book/book.html", wait_until="networkidle", timeout=120000)
            pg.evaluate("document.fonts.ready")
            pg.wait_for_function("Array.from(document.images).every(i => i.complete)", timeout=120000)
            pg.pdf(path=pdf_path, prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
            b.close()
    finally:
        srv.terminate()

def anchor_pages(pdf_path):
    """Read where each internal link points: anchor id -> page number (1-based)."""
    import pymupdf
    doc = pymupdf.open(pdf_path)
    found = {}
    # named destinations written by Chrome carry the element id
    try:
        names = doc.resolve_names()
        for name, d in names.items():
            if "page" in d and d["page"] is not None and d["page"] >= 0:
                found[name] = d["page"] + 1
    except Exception:
        pass
    return found, doc.page_count

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", action="store_true")
    ap.add_argument("--pdf", default=os.path.join(OUT, "HinduQuest-book-draft.pdf"))
    a = ap.parse_args()
    shutil_css = os.path.join(HERE, "book.css")
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "book.css"), "w", encoding="utf-8").write(open(shutil_css, encoding="utf-8").read())
    bk, report = build()
    if a.html:
        return
    pages, blanks = {}, {}
    for i in range(6):
        render(a.pdf)
        new_pages, n = anchor_pages(a.pdf)
        changed = False
        for q in QUESTS:
            qid = "q-" + q["key"]
            if new_pages.get(qid, 1) % 2 == 0:      # even page = left-hand page: toggle a blank before it
                blanks[qid] = not blanks.get(qid); changed = True
        if new_pages == pages and not changed:
            break
        pages = new_pages
        bk, report = build(pages, blanks)
    print(f"pages: {n}")
    print(f"photos at print size: {len(set(k for k, _ in bk.photos_used))}; placeholders: {len(set(bk.missing_photos))}")
    print("words (site -> book):")
    for q, t, s, b in report:
        flag = "" if b >= s * 0.97 else "   <-- check"
        print(f"  {q:12s} {t[:44]:44s} {s:6d} -> {b:6d}{flag}")
    print("total", sum(r[2] for r in report), "->", sum(r[3] for r in report))

if __name__ == "__main__":
    main()
