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
    "stories/": ("Stories", "Fifteen stories: the Ramayana, Krishna, Ganesha, Hanuman, Durga, Prahlad and more."),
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
    body = f'''<section class="section" id="quest"><h2>Your quest</h2>
<p class="intro">Choose your quest! The <b>Easy quest</b> meets the gods and goddesses, six favourite stories, the festivals, the sacred symbols and the holy places. The <b>Challenge quest</b> covers every page and every game. Tick off each page with the button at the bottom; games tick themselves off when you win. Anything you finish counts towards both quests, and your progress is saved on this device.</p>
<div class="qpick" role="group" aria-label="Choose your quest">
  <button type="button" class="qp" data-mode="easy" aria-pressed="false"><span class="qp-ic" aria-hidden="true">🌼</span><span><b>Easy quest</b><span class="vh"> · </span><small>Ages 6–9 · <span class="qp-prog" data-for="easy"></span></small></span></button>
  <button type="button" class="qp" data-mode="hard" aria-pressed="false"><span class="qp-ic" aria-hidden="true">🔥</span><span><b>Challenge quest</b><span class="vh"> · </span><small>Ages 10–15 · <span class="qp-prog" data-for="hard"></span></small></span></button>
</div>
<div class="card quest-sum">
  <div class="qs-rank"><span class="qs-ic" aria-hidden="true">🪔</span><div><small>Your rank</small><b id="q-rank">Seeker</b><span id="q-rank-hi" class="dev"></span></div></div>
  <div class="qs-prog"><div class="qs-bar" role="presentation"><i id="q-bar"></i></div><p><b id="q-done">0</b> of <b id="q-total">0</b> steps complete · <b id="q-pct">0%</b></p></div>
  <p class="qs-next" id="q-next"></p>
</div>
<div class="stages" id="quest-map"></div>
<div id="certificate" class="certificate" hidden>
  <div class="cert-controls"><label for="cert-input"><b>Your name for the certificate:</b></label> <input id="cert-input" type="text" maxlength="40" autocomplete="off" placeholder="A first name or nickname"> <button class="btn" type="button" id="cert-print">Print my certificate</button><p class="small muted cert-note">Your name stays on this device only. <a href="{root}privacy/">How we look after your privacy</a>.</p></div>
  <div class="cert-card">
    <div class="c-art">{art.diya('cert')}</div>
    <p class="c-sub">HinduQuest</p>
    <h3>Certificate of Completion</h3>
    <p>This is to certify that</p>
    <div class="c-name" id="cert-name">A brave young seeker</div>
    <p id="cert-text">has completed the <b>Challenge quest</b> of HinduQuest: reading every page, finishing every game and passing the Grand Quiz, and is now a</p>
    <p class="c-sub" style="font-size:1.2rem" id="cert-rank">Quest Master · ज्ञानी</p>
    <div class="c-foot"><span id="cert-date"></span><span class="c-seal">{art.om()}</span><span>ॐ शान्तिः</span></div>
  </div>
</div>
<div class="card badge-shelf" id="badges"><div class="bs-head"><h3>My badges</h3><p id="bs-count"></p></div><p class="bs-intro">Win games and quizzes to collect all nine. Badges you have won shine in gold.</p><ul class="bs-list" id="bs-list"></ul></div>
<div class="btn-row"><button class="btn ghost" type="button" id="reset-quest">Start both quests again</button></div>
</section>
<section class="section" id="one-minute"><h2>Hinduism in one minute</h2>
<div class="grid">
<div class="card"><span class="tag">Very old</span><h3>One of the oldest living religions</h3><p>Its roots go back more than 3,000 years, to the Vedas. More than a billion people are Hindus today, most of them in India and Nepal.</p></div>
<div class="card"><span class="tag">No single founder</span><h3>Sanatana Dharma</h3><p>Hinduism has no one founder and no one holy book. Many Hindus call it <i>Sanatana Dharma</i>, “the eternal way”.</p></div>
<div class="card"><span class="tag">Big ideas</span><h3>Dharma, karma, moksha</h3><p>Do what is right (dharma). Every action has results (karma). The soul's final goal is freedom (moksha).</p></div>
<div class="card"><span class="tag">Everyday life</span><h3>Home, temple and festival</h3><p>Hinduism is lived at home as much as in the temple: a lamp lit each morning, prayers, festivals, food and family.</p></div>
</div></section>
{"".join(html)}
{families("<p>This site follows common North Indian traditions, and it explains rather than preaches. Every family does things a little differently. Use it as a starting point for conversations at home, and ask your elders how your family does things. Coloured labels show where ideas come from, and <a href=\"{root}sources/\">our sources</a> link to the old texts themselves. Spotted something to fix? <a href=\"{root}about/#feedback\">Send us feedback</a>.</p>", "A note for families")}
'''
    import art_hero
    hero = f'''<header class="hero home-hero"><div class="toran" aria-hidden="true"></div>{art_hero.sky()}{art_hero.bank()}
<div class="hero-in"><div class="hh-text">
<p class="kicker">Hinduism for kids aged 6 to 15</p>
<h1>Hindu<span>Quest</span></h1>
<p class="hh-mantra" lang="sa">तमसो मा ज्योतिर्गमय</p>
<p class="hh-mean"><i>Tamaso mā jyotir gamaya</i> · “Lead me from darkness to light”</p>
<p class="lede">Step into a world of gods and goddesses, great stories, festivals of light and sacred rivers, and discover how Hindu families live and celebrate.</p>
<p class="hh-cta"><a class="btn alt" href="#quest">Begin your quest →</a><a class="btn hh-ghost" href="gods/">Meet the gods</a></p>
</div>{art_hero.mandala()}</div></header>'''
    return [page("", "Hinduism for Kids", "Home", body, kicker="For children aged 6 to 15", hero=hero,
                 lede="Learn what Hindus believe, meet the gods and goddesses, read the great stories, and discover how Hindu families live and celebrate.",
                 desc="A friendly guide to Hinduism for children aged 6 to 15: gods and goddesses, stories, daily life and festivals, sacred places, core beliefs and games.")]
