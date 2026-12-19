"""About this site (how to read the labels, feedback), Sources and references, and the Privacy page."""
from lib import page, section, families


def P(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)
from traditions import key_html, tl, STORY_SRC
import p_stories

M = "About"
UPDATED = "18 December 2026"


def _ext(href, label):
    return f'<a href="{href}" rel="noopener">{label}</a>'


# ---------------------------------------------------------------- About
def about():
    body = f'''<p class="intro">HinduQuest is a friendly introduction to Hinduism for children aged 6 to 15 and their families. It explains rather than preaches, and it is written with a North Indian focus. Hindu families follow many traditions, so whenever something is not shared by all Hindus, we try to say so.</p>
<ul class="toc"><li><a href="#labels">How to read the labels</a></li><li><a href="#approach">Our approach</a></li><li><a href="#feedback">Send us feedback</a></li><li><a href="{{root}}sources/">Sources</a></li><li><a href="{{root}}privacy/">Privacy</a></li></ul>
{section("labels", "How to read the labels", P("Hinduism has no single founder and no single holy book. Beliefs and practices differ between families, regions, communities and schools of thought. Across the site, small coloured labels tell you where an idea comes from:") + key_html() + P("Here is how they work together. That Hanuman is Rama's greatest devotee is " + tl("shared") + " and also " + tl("text", "Valmiki Ramayana") + ". That Hanuman is an avatar of Shiva is " + tl("text", "Shiva Purana") + ", believed widely in North India but not by every Hindu. That Diwali remembers Rama's return is " + tl("region", "North India") + "; in South India it especially remembers Krishna's victory over Narakasura.") + P("A label does not mean one view is right and another wrong. It simply shows that Hindus have many ways of telling the same great stories."))}
{section("approach", "Our approach", P("Our stories are short retellings for children, based on the Sanskrit epics and Puranas and on the way the stories are told in North Indian homes today. Each story page has a box called <b>Where this story comes from</b>, which shows what is found in the old texts and what comes from later retellings.",
    "We have left out topics that are better discussed at home or with a teacher. Every family does things a little differently: use this site as a starting point for conversations, and ask your elders how your family does things.",
    f'Pictures of the gods are original drawings made for this site. Photos come from <a href="https://commons.wikimedia.org/">Wikimedia Commons</a>, and each one is credited under the picture. <a href="{{root}}sources/">See our sources</a>.'))}
{section("feedback", "Send us feedback", _feedback())}'''
    return page("about/", "About this site", M, body, kicker="About",
                lede="How to read the labels on this site, how we tell the stories, and how to send us feedback.",
                desc="About HinduQuest: how the site marks shared beliefs, particular texts, regional practices and schools of thought, and how to send feedback.",
                scripts=("about.js",))


def _feedback():
    stars = "".join(f'<label class="star"><input type="radio" name="fb-stars" value="{n}"><span aria-hidden="true">★</span><span class="vh">{n} star{"s" if n > 1 else ""}</span></label>' for n in range(5, 0, -1))
    return f'''<p>Spotted a mistake, or does your family do something differently? Is there a story or festival you would like us to add? We would love to hear from you. Your message opens in your own email app, so you can check it before you send it.</p>
<form class="card fb" id="fb-form" novalidate>
  <fieldset class="fb-stars"><legend><b>How useful is this site?</b></legend><div class="stars">{stars}</div></fieldset>
  <label for="fb-who"><b>I am a…</b></label>
  <select id="fb-who"><option value="">Choose (optional)</option><option>Parent or grandparent</option><option>Teacher</option><option>Other</option></select>
  <label for="fb-page"><b>Which page is it about?</b> <span class="muted small">(optional)</span></label>
  <input id="fb-page" type="text" maxlength="80" placeholder="For example: Diwali, or the Ramayana">
  <label for="fb-text"><b>Your message</b></label>
  <textarea id="fb-text" rows="5" maxlength="1500" placeholder="What did you like? What should we fix or add?"></textarea>
  <p class="small muted">Please don't include personal details such as a child's full name, school or address. <b>Children:</b> ask a parent or teacher to help you send feedback.</p>
  <div class="btn-row"><button class="btn" type="submit">Write the email</button></div>
  <p class="small" id="fb-alt">Or write to us directly: <a id="fb-mail" href="#">abhiagent86 at gmail dot com</a></p>
</form>'''


# ---------------------------------------------------------------- Sources
TEXTS = [
    ("The epics", [
        ("Valmiki Ramayana", "Sanskrit epic, the oldest telling of Rama's story",
         [("https://valmiki.iitk.ac.in/", "Sanskrit text with English translation (IIT Kanpur)"), ("https://www.gutenberg.org/ebooks/24869", "English verse translation by R. T. H. Griffith (Project Gutenberg)")],
         "Scholars' critical edition: the Baroda Critical Edition, translated into English by Robert P. Goldman and others (Princeton University Press)."),
        ("Mahabharata", "Sanskrit epic attributed to Vyasa; the Bhagavad Gita is part of it",
         [("https://www.sacred-texts.com/hin/maha/index.htm", "Complete English translation by Kisari Mohan Ganguli, 1883–1896 (sacred-texts.com)")],
         "Scholars' critical edition: the Bhandarkar Oriental Research Institute (BORI) edition, Pune."),
        ("Bhagavad Gita", "700 verses from the Mahabharata",
         [("https://www.gitasupersite.iitk.ac.in/", "Sanskrit text with many translations and commentaries (Gita Supersite, IIT Kanpur)")], ""),
    ]),
    ("Vedas and Upanishads", [
        ("Rig Veda", "the oldest of the four Vedas",
         [("https://www.sacred-texts.com/hin/rigveda/", "English translation by R. T. H. Griffith, 1896 (sacred-texts.com)")],
         "A modern scholarly translation: Stephanie W. Jamison and Joel P. Brereton, The Rigveda (Oxford University Press, 2014)."),
        ("Upanishads", "the philosophical part of the Vedas",
         [("https://sacred-texts.com/hin/upan/", "English translation by Max Müller, Sacred Books of the East, 1879 and 1884 (sacred-texts.com)"),
          ("https://www.gitasupersite.iitk.ac.in/", "Sanskrit texts with translations (Gita Supersite, IIT Kanpur)")], ""),
    ]),
    ("Puranas", [
        ("Bhagavata Purana", "Krishna's childhood, Prahlad, Dhruva, the churning of the ocean",
         [("https://vedabase.io/en/library/sb/", "Sanskrit with English translation and commentary by A. C. Bhaktivedanta Swami (VedaBase)")],
         "This translation follows one tradition, Gaudiya Vaishnavism. A non-sectarian translation by Bibek Debroy is published by Penguin."),
        ("Vishnu Purana", "Vishnu's avatars, Dhruva, Prahlad, the ages of time",
         [("https://sacred-texts.com/hin/vp/", "English translation by H. H. Wilson, 1840 (sacred-texts.com)")], ""),
        ("Shiva Purana", "Shiva and Parvati, Ganesha's birth, Sati, the jyotirlingas, Shiva's avatars",
         [("https://www.wisdomlib.org/hinduism/book/shiva-purana-english", "English translation by J. L. Shastri (Wisdom Library)")], ""),
        ("Markandeya Purana and the Devi Mahatmya", "Durga and Mahishasura, Kali and Raktabija (chapters 81–93)",
         [("https://www.wisdomlib.org/hinduism/book/the-markandeya-purana", "English translation by F. E. Pargiter, 1904 (Wisdom Library)")], ""),
        ("Devi Bhagavata Purana", "the Great Goddess, Sati and the Shakti Peethas",
         [("https://www.sacred-texts.com/hin/db/", "English translation by Swami Vijnanananda, 1921–22 (sacred-texts.com)")], ""),
    ]),
    ("Devotional poems", [
        ("Ramcharitmanas", "Tulsidas's Awadhi retelling of the Ramayana, 1500s",
         [("https://www.gitasupersite.iitk.ac.in/", "Awadhi text with translations (Gita Supersite, IIT Kanpur)")], ""),
        ("Gita Govinda", "Jayadeva's Sanskrit poem about Radha and Krishna, 1100s",
         [("https://www.gutenberg.org/ebooks/25965", "English verse translation by Edwin Arnold, The Indian Song of Songs (Project Gutenberg)")], ""),
        ("Hanuman Chalisa", "forty Hindi verses to Hanuman, traditionally credited to Tulsidas", [], "Printed in countless prayer books; we give the opening lines on the Daily Puja page."),
    ]),
]

RETELLINGS = [
    ("Ramcharitmanas of Tulsidas (1500s)", "the Ramayana as most North Indian families know it"),
    ("Kamba Ramayanam (Tamil) and Krittivasi Ramayan (Bengali)", "two of the many regional Ramayanas"),
    ("Kalidasa, Kumarasambhava", "a classical Sanskrit poem about Shiva and Parvati"),
    ("C. Rajagopalachari, Ramayana and Mahabharata", "short English retellings, Bharatiya Vidya Bhavan"),
    ("R. K. Narayan, The Ramayana and The Mahabharata", "short English retellings"),
    ("Amar Chitra Katha comics (from 1967)", "how many families first meet these stories"),
    ("Ramanand Sagar's Ramayan (1987–88) and B. R. Chopra's Mahabharat (1988–90)", "the television series that made some details famous"),
]


def sources():
    groups = []
    for head, items in TEXTS:
        lis = []
        for name, what, links, note in items:
            ls = "".join(f'<li>{_ext(h, l)}</li>' for h, l in links)
            lis.append(f'<li class="bib"><b>{name}</b> <span class="muted">· {what}</span>'
                       + (f'<ul class="bib-links">{ls}</ul>' if ls else "") + (f'<p class="small">{note}</p>' if note else "") + '</li>')
        groups.append(f'<h3>{head}</h3><ul class="bib-list">{"".join(lis)}</ul>')
    ret = "".join(f'<li><b>{a}</b> <span class="muted">· {b}</span></li>' for a, b in RETELLINGS)
    rows = []
    for st in p_stories.STORIES:
        items, _ = STORY_SRC.get(st["slug"], ([], ""))
        txt = "".join(f'<li>{tl(k)} {t}</li>' for k, t in items)
        rows.append(f'<tr><td><a href="{{root}}stories/{st["slug"]}/">{st["title"]}</a></td><td><ul class="mini">{txt}</ul></td></tr>')
    body = f'''<p class="intro">The ideas and stories on this site come from Hindu scriptures, from the way they have been retold over the centuries, and from everyday practice in Hindu homes. Here are the main texts, with links to free translations where they exist, so that older children and parents can read them for themselves.</p>
<ul class="toc"><li><a href="#texts">Primary texts</a></li><li><a href="#retellings">Retellings</a></li><li><a href="#stories">Story by story</a></li><li><a href="#other">Pictures and dates</a></li></ul>
{section("texts", "Primary texts", P("These are the old texts themselves, in translation. Older translations, such as those from the 1800s, can use old-fashioned English, and every translator makes choices. Where we know that a translation follows one particular tradition, we say so.") + "".join(groups))}
{section("retellings", "Retellings", P("A <b>retelling</b> tells an old story in new words, often adding details or changing the emphasis. Retellings are a living part of Hinduism: most families know the Ramayana through Tulsidas, a comic book or a television series rather than through Valmiki's Sanskrit. Our own stories are retellings too. Some well-known retellings:") + f'<ul class="bib-list">{ret}</ul>' + P(f'When a detail on this site comes from a retelling rather than the oldest text, it is marked {tl("retold")}.'))}
{section("stories", "Story by story", '<div class="scroll-x"><table class="plain story-src"><thead><tr><th>Story</th><th>Where it comes from</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table></div>')}
{section("other", "Pictures and dates", P(f'Photos and paintings come from <a href="https://commons.wikimedia.org/">Wikimedia Commons</a>. Each picture is credited under it, with a link to its licence. Drawings of the gods, maps and games were made for this site.',
     "Festival dates follow the Hindu lunar calendar for New Delhi. Dates can differ by a day in other places and in different family calendars, so check your local panchang."))}
{families("<p>The best source of all is often a grandparent. Ask the elders in your family which stories they grew up with, and how they were told.</p>", "Ask at home")}'''
    css = '''<style>.bib-list{list-style:none;padding:0;margin:8px 0 18px;display:grid;gap:10px}.bib{background:#fff;border:2px solid var(--sand);border-radius:14px;padding:10px 14px}
.bib-links{margin:6px 0 0;padding-left:18px}.bib p{margin:6px 0 0}.mini{list-style:none;margin:0;padding:0;display:grid;gap:4px}.story-src td{vertical-align:top}.story-src td:first-child{white-space:nowrap;font-weight:700}</style>'''
    return page("sources/", "Sources and references", M, css + body, kicker="About",
                lede="The texts behind this site, with links to free translations, and which parts of each story come from the old texts or from later retellings.",
                desc="Sources and references for HinduQuest: the Ramayana, Mahabharata, Bhagavad Gita, Vedas, Upanishads and Puranas, with links to free translations, and retellings.")


# ---------------------------------------------------------------- Privacy
def privacy():
    body = f'''<p class="intro"><b>In short:</b> this site does not collect personal information. There are no accounts, no adverts, no tracking and no cookies. Your quest progress and your certificate name are kept only in your own browser, on your own device.</p>
<p class="small muted">Last updated {UPDATED}.</p>
{section("device", "What is saved on your device", P("To remember your quest, the site saves a small note in your browser's own storage (called <i>localStorage</i>). It holds:") +
 '<ul class="ticks"><li>which pages you have ticked off and which games you have finished</li><li>your best quiz scores</li><li>which quest you chose, Easy or Challenge</li><li>the date you finished each part of the quest</li><li>which badges you have already seen, so new ones can say “New!”</li><li>the name you type on your certificate, if you type one</li></ul>' +
 P("This note never leaves your device. It is not sent to us or to anyone else, and we cannot see it. If someone else uses the same browser on the same device, they could see your progress and your certificate name.") +
 '<div class="card privacy-tools"><p><b>Delete what this site has saved on this device:</b></p><div class="btn-row"><button class="btn alt" type="button" id="pv-name">Forget my certificate name</button><button class="btn ghost" type="button" id="pv-all">Delete all my progress</button></div><p class="small" id="pv-status" role="status" aria-live="polite"></p></div>')}
{section("certificate", "Certificate names", P("The certificate name is optional. A first name or a nickname is plenty. The name is used only to show and print your certificate on your own device, and you can delete it at any time with the button above. A printed certificate is yours to keep or share as you wish."))}
{section("others", "What other services see", P("Like every website, some services must receive a visitor's technical details, such as the IP address and browser type, simply to deliver the pages and pictures:") +
 f'<ul class="ticks"><li><b>GitHub Pages</b> hosts the site. See the {_ext("https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement", "GitHub privacy statement")}.</li>'
 f'<li><b>Wikimedia Commons</b> serves the photos and paintings on three pages: Festivals, Holy Places and Inside a Mandir. The site asks your browser to fetch them without cookies and without saying which page you were on. See the {_ext("https://foundation.wikimedia.org/wiki/Policy:Privacy_policy", "Wikimedia privacy policy")}.</li>'
 '<li>The fonts are served from this site itself, so no font service sees your visit.</li></ul>' +
 P("We do not use analytics, advertising or social-media trackers."))}
{section("emails", "Feedback emails", P(f'If you choose to send <a href="{{root}}about/#feedback">feedback</a>, it goes by email to the site\'s author. Emails are used only to improve the site. We will not add you to any mailing list or share your email, and we will delete it if you ask. Please don\'t include a child\'s full name, school or address.'))}
{section("children", "Children", P("This site is for children aged 6 to 15 and their families. It does not ask children for any personal information. We recommend that parents or teachers help children who want to send feedback."))}
{section("contact", "Questions", P(f'Questions about this page? <a href="{{root}}about/#feedback">Contact us through the feedback page</a>.'))}'''
    return page("privacy/", "Privacy", M, body, kicker="About",
                lede="What this site saves, where it is kept, and how to delete it.",
                desc="Privacy for HinduQuest: no accounts, no tracking, no cookies. Quest progress and certificate names stay on your own device.",
                scripts=("about.js",))


def build():
    return [about(), sources(), privacy()]
