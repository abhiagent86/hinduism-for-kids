"""Build every page of the site into the repository root. Run: python3 _src/build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art, lib
import importlib

MODULES = ["p_home", "p_beliefs", "p_gods", "p_stories", "p_life", "p_sites", "p_play"]

def write_assets():
    a = os.path.join(lib.ROOT_OUT, "assets")
    os.makedirs(a, exist_ok=True)
    open(os.path.join(a, "toran.svg"), "w").write(art.toran_tile())
    import art_hero
    open(os.path.join(a, "skyline.svg"), "w").write(art_hero.skyline_tile())
    open(os.path.join(a, "lotus-mark.svg"), "w").write(art.lotus_mark())
    open(os.path.join(a, "favicon.svg"), "w").write(art.favicon())
    import art_gods
    os.makedirs(os.path.join(a, "gods"), exist_ok=True)
    for k, f in art_gods.PORTRAITS.items():
        open(os.path.join(a, "gods", k + ".svg"), "w").write(f())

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
