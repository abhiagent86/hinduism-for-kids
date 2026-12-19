"""Download print-resolution copies of every photo the site uses, for the book.

Wikimedia serves only its standard thumbnail widths to scripts (20, 40, 60, 120, 250,
330, 500, 960, 1280, 1920, 3840 px) and refuses full-size originals from shared cloud
addresses, so this asks for 1920 px and steps down when a picture is smaller.

Run: python3 _src/book_photos.py [out_dir]   (default: ../hinduquest-book/photos, outside the repo)
Writes <key>.jpg for each entry in imgs.IMGS, plus report.csv with sizes and print limits.
"""
import csv, hashlib, os, sys, time, urllib.parse, urllib.request, urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imgs

UA = "HinduQuestBookBuilder/1.0 (https://www.hinduquest.com; abhiagent86@gmail.com)"
STEPS = [1920, 1280, 960, 500]
DPI = 300
TEXT_WIDTH_IN = 4.75   # 6 x 9 in page, inside text block
FULL_BLEED_IN = 6.125


def thumb_url(name, width):
    n = name.replace(" ", "_")
    h = hashlib.md5(n.encode("utf-8")).hexdigest()
    q = urllib.parse.quote(n)
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{width}px-{q}"


PAUSE = 6          # seconds between requests: one at a time, gently paced
MAX_WAIT = 600     # longest single back-off


class TooSmall(Exception):
    """The picture is narrower than the width asked for: try the next smaller step."""


def fetch(url):
    """GET one file, honouring Wikimedia's throttling (429 + Retry-After) with growing waits."""
    wait = 0
    for attempt in range(8):
        if wait:
            print(f"   throttled: waiting {wait}s", flush=True)
            time.sleep(wait)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429:
                ra = e.headers.get("Retry-After")
                base = int(ra) if ra and ra.isdigit() else 30
                wait = min(MAX_WAIT, max(base, 30) * (2 ** attempt))
                continue
            if e.code in (400, 404, 500):   # usually: asked for a width larger than the original
                raise TooSmall()
            raise
    raise RuntimeError("still throttled after repeated waits")


def main(out, only=None):
    from PIL import Image
    os.makedirs(out, exist_ok=True)
    rows = []
    for key, name in imgs.IMGS.items():
        if only and key not in only:
            continue
        dest = os.path.join(out, key + ".jpg")
        got = None
        if os.path.exists(dest):
            got = "cached"
        else:
            for w in STEPS:
                try:
                    data = fetch(thumb_url(name, w))
                except TooSmall:
                    time.sleep(PAUSE)
                    continue
                except Exception as e:
                    print("   gave up on", key, "-", e, flush=True)
                    break
                open(dest, "wb").write(data)
                got = f"{w}px"
                break
            time.sleep(PAUSE)
        if not got:
            rows.append([key, name, "FAILED", "", "", "", ""])
            print("FAILED", key)
            continue
        im = Image.open(dest)
        w, h = im.size
        max_w_in = round(w / DPI, 2)
        rows.append([key, name, got, w, h, max_w_in,
                     "full width OK" if max_w_in >= TEXT_WIDTH_IN else f"max {max_w_in} in wide at {DPI} DPI"])
        print(key, got, w, h, flush=True)
    with open(os.path.join(out, "report.csv"), "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["key", "file", "fetched", "width_px", "height_px", "max_width_in_at_300dpi", "note"])
        wr.writerows(rows)


if __name__ == "__main__":
    import argparse
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("out", nargs="?", default=os.path.join(here, "..", "..", "hinduquest-book", "photos"))
    ap.add_argument("--only", help="comma-separated keys, e.g. the photos the book uses")
    a = ap.parse_args()
    main(a.out, set(a.only.split(",")) if a.only else None)
