"""Build every page of the site into the repository root. Run: python3 _src/build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art, lib
import importlib

MODULES = ["p_home", "p_beliefs", "p_gods", "p_stories", "p_life", "p_sites", "p_play", "p_about"]

def write_assets():
    a = os.path.join(lib.ROOT_OUT, "assets")
    os.makedirs(a, exist_ok=True)
    open(os.path.join(a, "toran.svg"), "w").write(art.toran_tile())
    import art_hero
    open(os.path.join(a, "skyline.svg"), "w").write(art_hero.skyline_tile())
    open(os.path.join(a, "lotus-mark.svg"), "w").write(art.lotus_mark())
    # favicon, app icons and the logo mark come from logo_art.py --brand
    import json
    open(os.path.join(lib.ROOT_OUT, "manifest.webmanifest"), "w").write(json.dumps({
        "name": "HinduQuest", "short_name": "HinduQuest",
        "description": "Hinduism for kids aged 6 to 15: gods and goddesses, stories, festivals, holy places, quests and games.",
        "start_url": "./", "scope": "./", "display": "minimal-ui", "lang": "en-GB",
        "background_color": "#241452", "theme_color": "#5c1622",
        "icons": [
            {"src": "assets/icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "assets/icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": "assets/icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
            {"src": "assets/favicon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"}]},
        indent=1, ensure_ascii=False))
    import badges
    badges.write(lib.ROOT_OUT)
    import art_figs
    os.makedirs(os.path.join(a, "gods"), exist_ok=True)
    # head-and-shoulders crops of each full figure, for small round thumbnails
    crops = {"ganesha": "84 34 132 132", "brahma": "84 34 132 132", "shiva": "96 34 108 108", "saraswati": "98 42 104 104",
             "durga": "96 36 108 108", "kali": "92 26 116 116", "hanuman": "94 28 112 112"}
    for k, f in art_figs.FIGS.items():
        svg = f()
        open(os.path.join(a, "gods", k + ".svg"), "w").write(svg)
        open(os.path.join(a, "gods", k + "-head.svg"), "w").write(svg.replace('viewBox="0 0 300 360"', f'viewBox="{crops.get(k, "98 28 104 104")}"', 1))
    open(os.path.join(a, "gods", "mahadevi-head.svg"), "w").write(art_figs.adishakti_emblem().replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1))

def main(only=None):
    write_assets()
    import quest
    quest.write()
    lib.V = lib._asset_version()
    built = []
    for m in MODULES:
        if only and m not in only:
            continue
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name == m:
                print("skip", m); continue
            raise
        built += mod.build()
    print(len(built), "pages")
    for b in built: print(" ", b)

if __name__ == "__main__":
    main(sys.argv[1:] or None)
