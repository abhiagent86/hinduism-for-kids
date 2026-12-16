"""Home page."""
from lib import page, MENUS, tryit, families, esc
import art

root = "{root}"

TILE_ART = {
    "big-ideas/": lambda: art.om(), "sacred-texts/": lambda: art.scroll("t1"), "gita/": lambda: art.conch("t2"),
    "symbols/": lambda: art.swastika(), "gods/": lambda: art.lotus("t3"), "stories/": lambda: art.scroll("t4"),
    "daily-puja/": lambda: art.diya("t5"), "festivals/": lambda: art.kalash("t6"), "samskaras/": lambda: art.tulsi(),
    "values/": lambda: art.lotus("t7"), "mandir/": lambda: art.temple("t8"), "holy-places/": lambda: art.temple("t9"),
    "quiz/": lambda: art.bell("t10"), "pandit-ji/": lambda: art.pandit(), "who-am-i/": lambda: art.magnifier(),
}
DESC = {
    "gods/": ("Gods and Goddesses", "Fifteen gods and goddesses, a family tree and Vishnu's ten avatars."),
    "stories/": ("Stories", "Fifteen stories: the Ramayana, Krishna, Ganesha, Durga, Prahlad and more."),
}

def tile(path, title, desc, go):
    svg = TILE_ART[path]().replace("<svg ", '<svg class="ic" aria-hidden="true" ', 1)
    return f'<li><a href="{root}{path}">{svg}<span class="t">{esc(title)}</span><span class="d">{esc(desc)}</span><span class="go">{go}</span></a></li>'

def build():
    groups = []
    for label, target in MENUS:
        if isinstance(target, str):
            t, d = DESC[target]
            items = [tile(target, t, d, "Explore")]
        else:
            items = [tile(p, t, h, "Play" if label == "Play" else "Explore") for t, p, h in target]
        groups.append((label, items))
    # Pair the single-page menus into one row so the layout stays tidy.
    html = []
    for label, items in groups:
        html.append(f'<section class="tile-group"><h2>{esc(label)}</h2><ul class="tiles">{"".join(items)}</ul></section>')
    badges = [
        ("quiz:beliefs", "Core Beliefs quiz", "ॐ"), ("quiz:gods", "Gods quiz", "🪷"), ("quiz:stories", "Stories quiz", "📜"),
        ("quiz:life", "Daily Life quiz", "🪔"), ("quiz:sites", "Sacred Sites quiz", "🛕"), ("quiz:grand", "Grand Quiz", "🏆"),
        ("pandit:puja", "Junior Pandit: Puja", "🌼"), ("pandit:havan", "Junior Pandit: Havan", "🔥"), ("whoami", "Story Detective", "🔍"),
    ]
    badge_html = "".join(f'<span class="badge off" data-key="{k}"><i aria-hidden="true">{ic}</i>{esc(n)}</span>' for k, n, ic in badges)
    body = f'''<section class="section" id="one-minute"><h2>Hinduism in one minute</h2>
<div class="grid">
<div class="card"><span class="tag">Very old</span><h3>One of the oldest living religions</h3><p>Its roots go back more than 3,000 years, to the Vedas. More than a billion people are Hindus today, most of them in India and Nepal.</p></div>
<div class="card"><span class="tag">No single founder</span><h3>Sanatana Dharma</h3><p>Hinduism has no one founder and no one holy book. Many Hindus call it <i>Sanatana Dharma</i>, “the eternal way”.</p></div>
<div class="card"><span class="tag">One and many</span><h3>One God, many forms</h3><p>Hindus believe in one great reality, Brahman, loved in many forms such as Vishnu, Shiva, Durga, Rama and Krishna.</p></div>
<div class="card"><span class="tag">Big ideas</span><h3>Dharma, karma, moksha</h3><p>Do what is right (dharma). Every action has results (karma). The soul's final goal is freedom (moksha).</p></div>
<div class="card"><span class="tag">Everyday life</span><h3>Home, temple and festival</h3><p>Hinduism is lived at home as much as in the temple: a lamp lit each morning, prayers, festivals, food and family.</p></div>
</div></section>
{"".join(html)}
<section class="section" id="badges"><h2>My badges</h2><p>Win badges by scoring well in the quizzes and finishing the games. They are saved on this device only.</p>
<div class="badges">{badge_html}</div><button class="btn ghost" type="button" id="reset-badges">Clear my badges</button></section>
{families("<p>This site follows common North Indian traditions, and it explains rather than preaches. Every family does things a little differently. Use it as a starting point for conversations at home, and ask your elders how your family does things.</p>", "A note for families")}
<script>
document.addEventListener("DOMContentLoaded", function () {{
  function paint() {{
    document.querySelectorAll(".badge[data-key]").forEach(function (b) {{
      var on = !!(window.HFK && HFK.get("badge:" + b.dataset.key, false));
      b.classList.toggle("on", on); b.classList.toggle("off", !on);
      b.title = on ? "Badge won!" : "Not won yet";
    }});
  }}
  paint();
  var r = document.getElementById("reset-badges");
  r.addEventListener("click", function () {{ if (confirm("Clear all badges and scores on this device?")) {{ HFK.clear(); paint(); }} }});
}});
</script>'''
    return [page("", "Hinduism for Kids", "Home", body, kicker="For children aged 6 to 15",
                 lede="Learn what Hindus believe, meet the gods and goddesses, read the great stories, and discover how Hindu families live and celebrate.",
                 desc="A friendly guide to Hinduism for children aged 6 to 15: beliefs, gods and goddesses, stories, daily life, festivals, sacred places and games.")]
