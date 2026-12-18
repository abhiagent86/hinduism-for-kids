"""The two quests (Easy and Challenge), built from the site's pages and games. Written to assets/quest.js."""
import json, os
import lib

def stages():
    """The Challenge quest: every page and every game."""
    from p_stories import STORIES
    def reads(items):
        return [{"t": "read", "p": p, "label": l} for l, p in items]
    def badge(key, label, href):
        return {"t": "badge", "k": key, "label": label, "href": href}
    m = dict(lib.MENUS)
    beliefs = [(l, p) for l, p, _ in m["Core Beliefs"]]
    life = [(l, p) for l, p, _ in m["Day to Day Life"]]
    sites = [(l, p) for l, p, _ in m["Sacred Sites"]]
    return [
        {"id": "gods", "icon": "🪷", "title": "Gods and Goddesses", "blurb": "Meet fifteen gods and goddesses and Vishnu's avatars.",
         "items": reads([("Gods and Goddesses", "gods/")]) + [badge("quiz:gods", "Score 8 or more in the Gods and Goddesses quiz", "quiz/")]},
        {"id": "stories", "icon": "📜", "title": "Stories", "blurb": "Read all fifteen stories, then become a Story Detective.",
         "items": reads([(s["title"], f"stories/{s['slug']}/") for s in STORIES]) + [badge("quiz:stories", "Score 8 or more in the Stories quiz", "quiz/"), badge("whoami", "Win the Story Detective badge in Who Am I?", "who-am-i/")]},
        {"id": "life", "icon": "🪔", "title": "Day to Day Life", "blurb": "Discover puja, symbols, festivals and values, then lead a puja and a havan.",
         "items": reads(life) + [badge("quiz:life", "Score 8 or more in the Day to Day Life quiz", "quiz/"), badge("pandit:puja", "Lead the Ganesh–Lakshmi Puja in Be the Pandit-ji", "pandit-ji/"), badge("pandit:havan", "Lead the Havan in Be the Pandit-ji", "pandit-ji/")]},
        {"id": "sites", "icon": "🛕", "title": "Sacred Sites", "blurb": "Visit a mandir and travel to twelve holy places across India.",
         "items": reads(sites) + [badge("quiz:sites", "Score 8 or more in the Sacred Sites quiz", "quiz/")]},
        {"id": "beliefs", "icon": "ॐ", "title": "Core Beliefs", "blurb": "Learn the big ideas, the sacred texts, the Gita and the 16 samskaras.",
         "items": reads(beliefs) + [badge("quiz:beliefs", "Score 8 or more in the Core Beliefs quiz", "quiz/")]},
        {"id": "final", "icon": "🏆", "title": "The Final Challenge", "blurb": "Prove you are a Quest Master in the Grand Quiz.",
         "items": [badge("quiz:grand", "Score 12 or more out of 15 in the Grand Quiz", "quiz/")]},
    ]

EASY_STORIES = ["hanuman-sun", "krishna-vrindavan", "ganesha-birth", "ganesha-race", "prahlad-holika", "durga-mahishasura"]

def easy_stages():
    """The Easy quest: the gods, six favourite stories, festivals, symbols and holy places."""
    from p_stories import STORIES
    by = {x["slug"]: x for x in STORIES}
    R = lambda label, path: {"t": "read", "p": path, "label": label}
    B = lambda key, label, href: {"t": "badge", "k": key, "label": label, "href": href}
    return [
        {"id": "e-gods", "icon": "🪷", "title": "Gods and Goddesses", "blurb": "Meet the gods and goddesses, then try the Easy quiz.",
         "items": [R("Gods and Goddesses", "gods/"), B("quiz:gods", "Score 8 or more in the Gods and Goddesses quiz (Easy is fine!)", "quiz/")]},
        {"id": "e-stories", "icon": "📜", "title": "Stories", "blurb": "Read six favourite stories, then play Who Am I?",
         "items": [R(by[k]["title"], f"stories/{k}/") for k in EASY_STORIES] + [B("whoami", "Win the Story Detective badge in Who Am I?", "who-am-i/")]},
        {"id": "e-fest", "icon": "🪔", "title": "Festivals", "blurb": "Discover the festivals, then lead a Diwali puja.",
         "items": [R("Festivals", "festivals/"), B("pandit:puja", "Lead the Ganesh–Lakshmi Puja in Be the Pandit-ji", "pandit-ji/")]},
        {"id": "e-symbols", "icon": "ॐ", "title": "Symbols", "blurb": "Learn what Om, the lotus, the rudraksha and other sacred symbols mean.",
         "items": [R("Symbols", "symbols/")]},
        {"id": "e-places", "icon": "🛕", "title": "Holy Places", "blurb": "Travel to twelve holy places across India on the map.",
         "items": [R("Holy Places", "holy-places/")]},
    ]

def quests():
    return {
        "easy": {"title": "Easy quest", "ages": "Ages 6–9", "icon": "🌼", "stages": easy_stages(),
                 "master": ["Junior Quest Master", "बाल ज्ञानी Bal Gyani"],
                 "cert": "has completed the <b>Easy quest</b> of HinduQuest: meeting the gods and goddesses, reading six great stories, discovering the festivals and symbols, and visiting the holy places, and is now a",
                 "certRank": "Junior Quest Master · बाल ज्ञानी"},
        "hard": {"title": "Challenge quest", "ages": "Ages 10–15", "icon": "🔥", "stages": stages(),
                 "master": ["Quest Master", "ज्ञानी Gyani"],
                 "cert": "has completed the <b>Challenge quest</b> of HinduQuest: reading every page, finishing every game and passing the Grand Quiz, and is now a",
                 "certRank": "Quest Master · ज्ञानी"},
    }

def write():
    path = os.path.join(lib.ROOT_OUT, "assets", "quest.js")
    data = json.dumps(quests(), ensure_ascii=False)
    with open(path, "w", encoding="utf-8") as f:
        import badges
        f.write("/* Generated by _src/quest.py. The Easy and Challenge quests, and the nine badges. */\nwindow.HFK_QUESTS = " + data + ";\nwindow.HFK_QUEST = window.HFK_QUESTS.hard.stages;\n"
                "window.HFK_BADGES = " + json.dumps(badges.data(), ensure_ascii=False) + ";\n")
