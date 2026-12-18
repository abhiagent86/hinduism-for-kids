"""Draws the link-preview picture (assets/og-image.jpg, 1200x630) from the home banner art.
Run by hand after changing the banner: python3 make_og.py (needs Playwright and Chrome)."""
import os, http.server, threading, functools
import art_hero
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="/assets/fonts.css"><link rel="stylesheet" href="/assets/style.css">
<style>
html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}
.og{{position:relative;width:1200px;height:630px;overflow:hidden;background:linear-gradient(180deg,#0f0a2e 0%,#241452 34%,#4a1c5c 58%,#8f2f55 76%,#d9603e 90%,#f6a457 100%)}}
.og .hh-bank{{height:250px}}
.og .txt{{position:absolute;left:70px;top:92px;width:640px;z-index:2}}
.og .kicker{{font:800 22px var(--font-head, "Baloo 2");color:#ffcf6b;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px}}
.og h1{{font:800 96px/0.95 "Baloo 2";color:#fff;margin:0 0 14px;text-shadow:0 0 22px rgba(255,190,90,.55)}}
.og h1 span{{background:linear-gradient(180deg,#ffe9a3,#ffb627 60%,#f28c28);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none}}
.og .m{{font:40px "Tiro Devanagari Sanskrit";color:#ffd56b;margin:0;text-shadow:0 0 14px rgba(255,200,90,.6)}}
.og .t{{font:700 27px/1.35 Nunito;color:#fff4fb;margin:16px 0 0;text-shadow:0 1px 3px rgba(20,8,40,.9),0 0 12px rgba(20,8,40,.8)}}
.og .md{{position:absolute;right:100px;top:62px;width:320px;z-index:1;filter:drop-shadow(0 0 28px rgba(255,190,90,.45))}}
.og .md img{{width:320px;height:320px;display:block}}
.og .hh-mandala .r1,.og .hh-mandala .r2{{animation:none}}
</style></head><body><div class="og">{art_hero.sky()}{art_hero.bank()}
<div class="txt"><p class="kicker">Hinduism for kids aged 6 to 15</p><h1>Hindu<span>Quest</span></h1>
<p class="m">तमसो मा ज्योतिर्गमय</p>
<p class="t">Gods and goddesses, great stories, festivals, holy places, quests and games</p></div>
<div class="md"><img src="/assets/brand-mark.svg" alt=""></div></div></body></html>'''
if __name__ == "__main__":
    open(os.path.join(ROOT, "_og.html"), "w").write(html)
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8791), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.goto("http://127.0.0.1:8791/_og.html"); pg.wait_for_timeout(1500)
        pg.screenshot(path=os.path.join(ROOT, "assets", "og-image.jpg"), type="jpeg", quality=86)
        b.close()
    srv.shutdown(); os.remove(os.path.join(ROOT, "_og.html"))
    print("wrote assets/og-image.jpg", os.path.getsize(os.path.join(ROOT, "assets", "og-image.jpg")) // 1024, "KB")
