"""Day to Day Life: Daily Puja and Prayers, Festivals, Values to Live By. Also builds Life's Special Moments (the samskaras), which sits under Core Beliefs."""
from traditions import srcline, legend_strip, PUJA_SRC, MANTRA_SRC, AARTI_SRC, CHALISA_SRC, SAMSKARA_SRC, FEST_SRC
from lib import page, fig, deeper, tryit, families, safety, verse, section, esc, drawn
import art

M = "Day to Day Life"
root = "{root}"

def P(*paras):
    return "".join(f"<p>{x}</p>" for x in paras)

# ---------------------------------------------------------------- Daily puja
def daily_puja():
    steps = [
        ("Get ready", "Take a bath, put on clean clothes and tidy the mandir. Fill a small pot with fresh water.", ""),
        ("Light the diya", "Light the lamp, with an adult's help, to welcome God's presence. The flame stands for knowledge driving away darkness.", "Fire · Agni"),
        ("Remember Ganesha first", "Fold your hands and say a prayer to Ganesha so that everything goes well. Then say quietly what your puja is for, for example: “to say thank you for my family”.", ""),
        ("Offer tilak", "Put a little sandalwood paste or kumkum on the murti or picture, and then on your own forehead, using the ring finger of your right hand.", "Earth · Prithvi"),
        ("Offer flowers", "Place fresh flowers or a single flower at God's feet.", "Space · Akasha"),
        ("Light incense", "Light an incense stick or dhoop and wave it gently in a circle so its fragrance fills the air.", "Air · Vayu"),
        ("Offer food and do aarti", "Offer a fruit, a sweet or a little water (called bhog). Then wave the diya in circles and sing an aarti, such as Om Jai Jagdish Hare. Afterwards, share the food as prasad.", "Water · Jal"),
    ]
    steps_html = "".join(f'<li><div class="n">{i}</div><div><h4>{t}</h4><p>{d}</p>{f"<span class=\'el-tag\'>{e}</span>" if e else ""}</div></li>' for i, (t, d, e) in enumerate(steps, 1))
    mantras = [
        ("Gayatri Mantra · Rig Veda 3.62.10", "ॐ भूर्भुवः स्वः\nतत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि।\nधियो यो नः प्रचोदयात्॥",
         "om bhūr bhuvaḥ svaḥ\ntat savitur vareṇyaṁ bhargo devasya dhīmahi\ndhiyo yo naḥ pracodayāt",
         "O God, giver of life, remover of sorrow and giver of happiness, you fill the earth, the sky and the heavens. We think of your pure, shining light. May it guide our minds on the right path. <i>One of the oldest and most loved prayers in the world.</i>"),
        ("To Ganesha, before starting anything", "वक्रतुण्ड महाकाय सूर्यकोटि समप्रभ।\nनिर्विघ्नं कुरु मे देव सर्वकार्येषु सर्वदा॥",
         "vakratuṇḍa mahākāya sūryakoṭi samaprabha\nnirvighnaṁ kuru me deva sarvakāryeṣu sarvadā",
         "O Ganesha, with your curved trunk and mighty body, shining like a million suns, please clear the obstacles from everything I do, always."),
        ("To Saraswati, before studying", "सरस्वति महाभागे विद्ये कमललोचने।\nविद्यारूपे विशालाक्षि विद्यां देहि नमोऽस्तु ते॥",
         "sarasvati mahābhāge vidye kamalalocane\nvidyārūpe viśālākṣi vidyāṁ dehi namo'stu te",
         "O blessed Saraswati, goddess of learning with eyes like lotus petals, you are knowledge itself. Wise, wide-eyed goddess, please give me knowledge. I bow to you."),
        ("To your teacher (guru)", "गुरुर्ब्रह्मा गुरुर्विष्णुः गुरुर्देवो महेश्वरः।\nगुरुः साक्षात् परब्रह्म तस्मै श्री गुरवे नमः॥",
         "gurur brahmā gurur viṣṇuḥ gurur devo maheśvaraḥ\nguruḥ sākṣāt para-brahma tasmai śrī-gurave namaḥ",
         "My teacher is like Brahma, who creates; like Vishnu, who protects; and like Shiva, the great Lord. My teacher is truly the highest God. I bow to my respected teacher. <i>Children often say it on Guru Purnima and on Teachers' Day, and at the start of music and dance lessons.</i>"),
        ("To Shiva, at the end of the aarti", "कर्पूरगौरं करुणावतारं संसारसारं भुजगेन्द्रहारम्।\nसदा वसन्तं हृदयारविन्दे भवं भवानीसहितं नमामि॥",
         "karpūra-gauraṁ karuṇāvatāraṁ saṁsāra-sāraṁ bhujagendra-hāram\nsadā vasantaṁ hṛdayāravinde bhavaṁ bhavānī-sahitaṁ namāmi",
         "Shiva is as white as camphor and is kindness itself. He is the heart of the whole world, and he wears the king of snakes as a garland. He lives always in the lotus of our hearts. I bow to Shiva, together with Parvati. <i>Many families sing it right after the aarti.</i>"),
        ("For light and peace · Brihadaranyaka Upanishad", "असतो मा सद्गमय। तमसो मा ज्योतिर्गमय।\nमृत्योर्मा अमृतं गमय।\nॐ शान्तिः शान्तिः शान्तिः॥",
         "asato mā sad gamaya, tamaso mā jyotir gamaya\nmṛtyor mā amṛtaṁ gamaya\nom śāntiḥ śāntiḥ śāntiḥ",
         "Lead me from what is untrue to what is true. Lead me from darkness to light. Lead me from death to what lives for ever. Om, peace, peace, peace."),
    ]
    mantra_html = "".join(verse(r, s, t, "<b>Meaning:</b> " + m) for r, s, t, m in mantras)
    JAGDISH = [
        ("जो ध्यावे फल पावे, दुःख बिनसे मन का, स्वामी दुःख बिनसे मन का।\nसुख सम्पति घर आवे, कष्ट मिटे तन का॥",
         "jo dhyāve phal pāve, dukh binse man kā, svāmī dukh binse man kā\nsukh sampati ghar āve, kaṣṭ miṭe tan kā",
         "Whoever thinks of you is rewarded: sadness leaves the mind, happiness and plenty come into the home, and the body's pain goes away."),
        ("मात पिता तुम मेरे, शरण गहूँ मैं किसकी, स्वामी शरण गहूँ मैं किसकी।\nतुम बिन और न दूजा, आस करूँ मैं जिसकी॥",
         "māt pitā tum mere, śaraṇ gahūṁ maiṁ kiskī, svāmī śaraṇ gahūṁ maiṁ kiskī\ntum bin aur na dūjā, ās karūṁ maiṁ jiskī",
         "You are my mother and my father. Whose shelter could I look for, if not yours? There is no one else I can put my hope in."),
        ("तुम पूरण परमात्मा, तुम अन्तर्यामी, स्वामी तुम अन्तर्यामी।\nपारब्रह्म परमेश्वर, तुम सब के स्वामी॥",
         "tum pūraṇ paramātmā, tum antaryāmī, svāmī tum antaryāmī\npārabrahma parameśvar, tum sab ke svāmī",
         "You are the complete, supreme soul, and you know what is inside every heart. You are the highest God, the Lord of everyone."),
        ("तुम करुणा के सागर, तुम पालनकर्ता, स्वामी तुम पालनकर्ता।\nमैं मूरख फलकामी, मैं सेवक तुम स्वामी, कृपा करो भर्ता॥",
         "tum karuṇā ke sāgar, tum pālankartā, svāmī tum pālankartā\nmaiṁ mūrakh phalkāmī, maiṁ sevak tum svāmī, kṛpā karo bhartā",
         "You are an ocean of kindness, and you look after everyone. I am foolish and always wanting rewards; I am your servant and you are my master. Please be kind to me, O protector."),
        ("तुम हो एक अगोचर, सबके प्राणपति, स्वामी सबके प्राणपति।\nकिस विधि मिलूँ दयामय, तुमको मैं कुमति॥",
         "tum ho ek agocar, sab ke prāṇpati, svāmī sab ke prāṇpati\nkis vidhi milūṁ dayāmay, tumko maiṁ kumati",
         "You are one, and beyond what our eyes can see; you are the life of every living being. How can I, with my small mind, find you, O kind one?"),
        ("दीनबन्धु दुःखहर्ता, ठाकुर तुम मेरे, स्वामी रक्षक तुम मेरे।\nअपने हाथ उठाओ, अपनी शरण लगाओ, द्वार पड़ा तेरे॥",
         "dīnbandhu dukhhartā, ṭhākur tum mere, svāmī rakṣak tum mere\napne hāth uṭhāo, apnī śaraṇ lagāo, dvār paṛā tere",
         "Friend of the poor and remover of sorrow, you are my Lord and my protector. Raise your hand to bless me and keep me close; I am waiting at your door."),
        ("विषय-विकार मिटाओ, पाप हरो देवा, स्वामी पाप हरो देवा।\nश्रद्धा-भक्ति बढ़ाओ, सन्तन की सेवा॥",
         "viṣay-vikār miṭāo, pāp haro devā, svāmī pāp haro devā\nśraddhā-bhakti baṛhāo, santan kī sevā",
         "Take away my bad habits and wrong thoughts, and wash away my mistakes, O God. Make my faith and devotion grow, and help me to serve good people."),
    ]
    aarti = verse("Om Jai Jagdish Hare · the chorus and first verse", "ॐ जय जगदीश हरे, स्वामी जय जगदीश हरे।\nभक्त जनों के संकट, दास जनों के संकट, क्षण में दूर करे॥\nॐ जय जगदीश हरे॥",
                  "om jai jagdīś hare, svāmī jai jagdīś hare\nbhakt janoṁ ke saṅkaṭ, dās janoṁ ke saṅkaṭ, kṣaṇ meṁ dūr kare\nom jai jagdīś hare",
                  "<b>Meaning:</b> Glory to you, Lord of the universe! In a single moment, you take away the troubles of those who love and serve you.")
    aarti += ('<details class="deeper"><summary>Sing the whole aarti: all eight verses</summary><div class="body">' + 
        "<p>After every verse, everyone sings the chorus again: <b><i>Om Jai Jagdish Hare</i></b>.</p>"
        + "".join(verse(f"Verse {n}", sa + "\nॐ जय जगदीश हरे॥", tr + "\nom jai jagdīś hare", "<b>Meaning:</b> " + m) for n, (sa, tr, m) in enumerate(JAGDISH, 2))
        + "<p><b>About this aarti.</b> <i>Om Jai Jagdish Hare</i> was written in Hindi around 1870 by Pandit Shardha Ram Phillauri, and it is sung to Vishnu, the Lord of the universe, in homes and temples all over North India. "
          "Its tune is so loved that other aartis use the same melody, such as <i>Om Jai Lakshmi Mata</i> and <i>Om Jai Shiva Omkara</i>. Many families add one more verse at the end, beginning <i>Tan man dhan sab hai tera</i>: “my body, mind and wealth are all yours”.</p>"
        + "</div></details>")
    chalisa = verse("Hanuman Chalisa · opening verses", "श्रीगुरु चरन सरोज रज, निज मनु मुकुरु सुधारि।\nबरनउँ रघुबर बिमल जसु, जो दायकु फल चारि॥\nबुद्धिहीन तनु जानिके, सुमिरौं पवन-कुमार।\nबल बुधि बिद्या देहु मोहिं, हरहु कलेस बिकार॥\nजय हनुमान ज्ञान गुन सागर। जय कपीस तिहुँ लोक उजागर॥\nराम दूत अतुलित बल धामा। अंजनि-पुत्र पवनसुत नामा॥",
                    "śrī guru caran saroj raj, nij manu mukuru sudhāri\nbaranauṁ raghubar bimal jasu, jo dāyaku phal cāri\nbuddhihīn tanu jānike, sumirauṁ pavan-kumār\nbal budhi bidyā dehu mohiṁ, harahu kales bikār\njai hanumān gyān gun sāgar, jai kapīs tihuṁ lok ujāgar\nrām dūt atulit bal dhāmā, añjani-putra pavanasut nāmā",
                    "<b>Meaning:</b> With the dust of my guru's lotus feet I polish the mirror of my mind, and then I sing the pure glory of Rama, which brings the four goals of life. Knowing I am not very wise, I remember Hanuman, son of the wind: give me strength, wisdom and knowledge, and take away my troubles and faults. Glory to Hanuman, ocean of wisdom and goodness! Glory to the lord of the monkeys, who lights up the three worlds! You are Rama's messenger, home of unmatched strength, known as Anjani's son and son of the wind. <i>The Chalisa, in Awadhi, is linked to Tulsidas. It has 40 verses (“chalis” means forty).</i>")
    body = f'''<style>
.day{{list-style:none;margin:0;padding:0;display:grid;gap:10px}}
.day li{{display:grid;grid-template-columns:170px 1fr;gap:12px;background:#fff;border:2px solid var(--sand);border-radius:14px;padding:10px 14px}}
.day li b{{font-family:var(--font-display);color:var(--maroon)}}
@media (max-width:560px){{.day li{{grid-template-columns:1fr;gap:2px}}}}
.steps{{list-style:none;margin:0;padding:0;display:grid;gap:12px;counter-reset:s}}
.steps li{{display:grid;grid-template-columns:48px 1fr;gap:12px;align-items:start;background:#fff;border:2px solid var(--sand);border-radius:16px;padding:12px 14px}}
.steps .n{{width:42px;height:42px;border-radius:50%;background:var(--marigold);color:var(--maroon-deep);display:grid;place-items:center;font:800 1.2rem var(--font-display)}}
.steps h4{{margin:4px 0 2px;color:var(--maroon)}}.steps p{{margin:0}}
.el-tag{{display:inline-block;margin-top:6px;padding:2px 10px;border-radius:999px;background:var(--peacock-soft);color:var(--peacock-deep);font:700 .8rem var(--font-display)}}
.mandir-kit{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}}
.mandir-kit div{{background:#fff;border:2px solid var(--sand);border-radius:14px;padding:10px;text-align:center;font-size:.92rem}}
.mandir-kit svg{{height:60px;width:auto;display:block;margin:0 auto 4px}}
</style>
<ul class="toc"><li><a href="#mandir">Home mandir</a></li><li><a href="#steps">Daily puja in 7 steps</a></li><li><a href="#mantras">Mantras</a></li><li><a href="#aarti">Aarti</a></li><li><a href="#chalisa">Hanuman Chalisa</a></li><li><a href="#vrat">Fasting days</a></li></ul>
{section("mandir", "Your home mandir", P("Most Hindu homes have a small shrine called a <b>mandir</b> or <b>puja ghar</b>. It might be a whole room, a wooden cabinet or a single shelf. Many families place it in the north-east of the home, a direction thought to be especially calm and holy.") + '<div class="mandir-kit">' + "".join(f'<div>{svg}<b>{n}</b><br>{d}</div>' for svg, n, d in [
    (art.god_picture("mk1"), "Murtis or pictures", "of the family's favourite gods"),
    (art.diya("mk2"), "A diya", "with ghee or oil and a cotton wick"),
    (art.bell("mk3"), "A small bell", "rung during aarti"),
    (art.kalash("mk4"), "Water pot", "fresh water, sometimes Ganga water"),
    (art.conch("mk5"), "A shankh (conch)", "blown at aarti in many homes"),
    (art.puja_thali("mk6"), "Puja thali", "with kumkum, rice, flowers and incense")]) + '</div>' + families("<p>Some families do a long puja every morning; others simply light a lamp and fold their hands for a minute. Both are fine. What matters most is doing it with love and attention.</p>"))}
{section("steps", "A simple daily puja in 7 steps", srcline(PUJA_SRC) + f'<ol class="steps">{steps_html}</ol>' + families('<p>Most families use the <b>ring finger of the right hand</b> (<i>anamika</i>, the finger next to your little finger) to put a tilak on God, and many use it for their own forehead too.</p><ul><li><b>Ring finger:</b> for God, in puja.</li><li><b>Thumb:</b> when an elder or the pandit-ji puts a tilak on someone else, as a blessing.</li><li><b>Index (pointing) finger:</b> usually not used for tilak, as it is kept for rituals for the ancestors.</li></ul><p>Some families do it a little differently, so ask your elders how yours does it.</p>', "Which finger for the tilak?") + tryit('<p>Notice the blue tags: these offerings stand for the <a href="{root}big-ideas/#elements">five elements</a>. When you offer them, you are offering a little of the whole universe back to God.</p>', "The five elements in your puja") + safety("<p>Always light diyas and incense with an adult nearby. Keep hair, sleeves and paper away from flames, and never leave a lamp burning alone.</p>") + f'<p>Want to practise? Play <a href="{root}pandit-ji/">Be the Pandit-ji</a> and lead a puja yourself.</p>', "Puja means worship. A daily puja can take five minutes. Here is one simple way, used in many homes.")}
{section("mantras", "Mantras for everyday life", srcline(MANTRA_SRC) + mantra_html + deeper("<p>A <b>mantra</b> is a sacred word or verse that is repeated. The word is often explained as “a tool for the mind” (<i>man</i> = mind, <i>tra</i> = tool). Most mantras are in Sanskrit, and many begin with <b>Om</b>. Some people count mantras on a string of 108 beads called a <b>mala</b>.</p><p>The Gayatri Mantra is a prayer to the one Divine, the light behind all of creation, asking not for riches but for a wise and good mind. Traditionally it is chanted at dawn, noon and dusk.</p>"), "Short prayers for starting something new, studying, thanking your teachers and praying to Shiva. Say them slowly; the meaning matters more than speed.")}
{section("aarti", "Aarti: the song of light", srcline(AARTI_SRC) + P("<b>Aarti</b> is a short song sung while a lamp is waved in circles in front of God, usually clockwise. Someone rings a bell, others clap. At the end, the lamp is carried around and each person cups their hands over the flame, then touches their eyes and head to receive its blessing.", "The best-loved aarti in North India is <b>Om Jai Jagdish Hare</b>. Here is its chorus and first verse; open the box below to sing all eight verses.") + aarti)}
{section("chalisa", "The Hanuman Chalisa", srcline(CHALISA_SRC) + P("Millions of people recite the <b>Hanuman Chalisa</b>, especially on Tuesdays and Saturdays, or whenever they feel afraid. Here are its opening lines.") + chalisa + f'<p>Meet <a href="{root}gods/#hanuman">Hanuman</a> and read about his <a href="{root}stories/ramayana/#ch5">great leap</a>.</p>')}
{section("vrat", "Fasting days (vrat)", P("A <b>vrat</b> is a day of fasting and prayer. People fast to show devotion, to practise self-control, and to keep their mind on God. A fast can mean eating no grains, eating only fruit and milk (<i>phalahar</i>), eating one simple meal, or, for some adults, not eating at all until evening.",
    "Common fasting days include <b>Ekadashi</b> (the eleventh day of each half of the moon's cycle, for Vishnu), <b>Navratri</b>, <b>Maha Shivaratri</b>, <b>Janmashtami</b> and Mondays in the month of <b>Sawan</b>, for Shiva.") + safety("<p>Children are not expected to fast. If you want to join in, ask a parent first. A “fruit-only” morning or giving up one treat is a good way to take part safely.</p>", "For children"))}'''
    return page("daily-puja/", "Daily Puja and Prayers", M, body,
                lede="How Hindu families pray every day: the home mandir, a simple puja, everyday mantras, aarti and fasting days.",
                desc="A simple daily puja, everyday mantras, aarti and the Hanuman Chalisa explained for children.")

# ---------------------------------------------------------------- Festivals
FESTIVALS = [
 ("lohri", "Lohri and Makar Sankranti", "लोहड़ी · मकर संक्रांति", "Paush–Magh (solar)", "Lohri: Wednesday 13 January · Makar Sankranti: Friday 15 January (some calendars: 14 January)", "f_lohri", "Kites fill the sky on Makar Sankranti.",
  "These winter festivals mark the sun beginning its journey north (<i>Uttarayan</i>), with longer, warmer days ahead, and the harvest of winter crops.",
  "In Punjab, families light a big <b>Lohri</b> bonfire in the evening, throw popcorn, peanuts and sesame sweets into it, sing and dance. The next day, <b>Makar Sankranti</b>, people bathe in holy rivers, eat <i>til-gud</i> (sesame and jaggery) sweets and khichdi, and fly kites.",
  "Fly a kite with an adult, and share til laddoos with friends.", []),
 ("basant", "Basant Panchami", "बसंत पंचमी", "Magh, bright fifth day", "Thursday 11 February", "f_basant", "A Saraswati puja at home.",
  "The festival of spring and of <a href=\"{root}gods/#saraswati\">Saraswati</a>, goddess of learning. Yellow mustard flowers bloom across North India's fields.",
  "People wear yellow, cook yellow sweet rice, and place books, pens and instruments before Saraswati for her blessing. Many small children write their very first letters on this day.",
  "Wear something yellow and put your schoolbooks beside Saraswati's picture for a blessing.", [("Vidyarambh", "{root}samskaras/#vidyarambha")]),
 ("shivaratri", "Maha Shivaratri", "महाशिवरात्रि", "Phalgun, dark fourteenth day", "Saturday 6 March (some calendars: 5 March)", "drawn:shiva", "Shiva, whose great night is Maha Shivaratri.",
  "The great night of <a href=\"{root}gods/#shiva\">Shiva</a>. Many celebrate it as the night of his marriage to Parvati.",
  "Devotees fast, visit Shiva temples, pour water and milk over the lingam, offer bel leaves, and stay awake through the night chanting <i>Om Namah Shivaya</i>.",
  "Learn the mantra Om Namah Shivaya and join one of the night-time aartis.", [("Parvati's devotion", "{root}stories/parvati-shiva/")]),
 ("holi", "Holi", "होली", "Phalgun, full moon", "Holika Dahan: Sunday 21 March · Holi: Monday 22 March", "f_holi", "Holi in Nandgaon, near Mathura.",
  "Spring's festival of colours. The bonfire the night before, <b>Holika Dahan</b>, remembers how <a href=\"{root}stories/prahlad-holika/\">Prahlad</a> was saved from the fire. The colours remember Krishna playing Holi with Radha and the gopis in Braj.",
  "People throw coloured powder and water, eat gujiya, and forgive old quarrels. In Barsana, Radha's village, women playfully chase the men with sticks in <b>Lathmar Holi</b>.",
  "Use gentle, natural colours, ask before you colour someone, and protect your eyes.", []),
 ("ramnavami", "Rama Navami", "राम नवमी", "Chaitra, bright ninth day", "Thursday 15 April", "drawn:rama", "Rama, born on Rama Navami.",
  "The birthday of <a href=\"{root}gods/#rama\">Rama</a>, born at noon in Ayodhya. It is also the last day of the spring Navratri.",
  "People read the Ramayana or Ramcharitmanas, sing bhajans, and join processions. Ayodhya fills with pilgrims.",
  "Read a chapter of <a href=\"{root}stories/ramayana/\">our Ramayana</a> aloud with your family.", []),
 ("hanuman", "Hanuman Jayanti", "हनुमान जयंती", "Chaitra, full moon", "Tuesday 20 April", "f_hanuman", "Devotees recite the Hanuman Chalisa.",
  "The birthday of <a href=\"{root}gods/#hanuman\">Hanuman</a>, Rama's mighty devotee. (In some parts of South India it falls on other dates.)",
  "Temples are decorated in orange, people recite the <a href=\"{root}daily-puja/#chalisa\">Hanuman Chalisa</a>, and boondi laddoos are shared as prasad.",
  "Learn the opening lines of the Chalisa.", []),
 ("rakhi", "Raksha Bandhan", "रक्षाबंधन", "Shravan, full moon", "Tuesday 17 August", "f_rakhi", "A rakhi tied on a wrist.",
  "A festival of brothers and sisters. In one story, Draupadi tore her sari to bandage Krishna's cut finger, and Krishna promised always to protect her; later, when she was in great trouble, he came to her rescue.",
  "Sisters tie a <b>rakhi</b> (a decorated thread) on their brothers' wrists, put a tilak on their foreheads and give them sweets. Brothers promise to protect them and give a gift. Today many families celebrate it between all kinds of siblings and cousins.",
  "Make a rakhi from coloured thread and beads.", []),
 ("janmashtami", "Janmashtami", "जन्माष्टमी", "Bhadrapad, dark eighth day", "Wednesday 25 August (some calendars: 24 August)", "f_janmashtami", "A human tower reaches for the pot of curd on Janmashtami.",
  "The birthday of <a href=\"{root}gods/#krishna\">Krishna</a>, born at midnight in a prison in Mathura.",
  "Many people fast until midnight, then celebrate his birth with bhajans, a little decorated cradle and sweets such as <i>makhan-mishri</i>. Temples build scenes of his life. In Maharashtra, teams make human towers to break a high pot of curd (<i>dahi handi</i>), just as Krishna did to steal butter.",
  "Dress up as Krishna or Radha, and decorate a cradle for baby Krishna.", [("Krishna in Vrindavan", "{root}stories/krishna-vrindavan/")]),
 ("ganesh", "Ganesh Chaturthi", "गणेश चतुर्थी", "Bhadrapad, bright fourth day", "Saturday 4 September", "f_ganesh", "A Ganesha murti in a festival pandal.",
  "The birthday of <a href=\"{root}gods/#ganesha\">Ganesha</a>.",
  "Families bring a clay Ganesha home for one and a half to ten days, offer him modaks, and sing “Ganpati Bappa Morya!”. At the end he is carried to water for <b>visarjan</b> (immersion), with the cry “come back soon next year!”. It is the biggest festival in Maharashtra and is celebrated everywhere.",
  "Make a small Ganesha from natural clay, which dissolves safely in water.", [("Ganesha's birth", "{root}stories/ganesha-birth/")]),
 ("navratri", "Navratri and Dussehra", "नवरात्रि · दशहरा", "Ashvin, bright 1st to 10th days", "Navratri begins Friday 1 October · Dussehra: Saturday 9 October", "f_dussehra", "A Ravana effigy burns on Dussehra in Delhi.",
  "Nine nights for the nine forms of <a href=\"{root}gods/#durga\">Durga</a>, and a tenth day, <b>Vijayadashami</b> or <b>Dussehra</b>, celebrating two victories: Durga over Mahishasura and Rama over Ravana.",
  "People fast, pray and dance garba. On the eighth or ninth day, families honour young girls as forms of the Goddess (<i>kanya pujan</i>). Across North India, <b>Ramlila</b> plays act out the Ramayana each night, and on Dussehra huge effigies of Ravana are burned. In Bengal, it is the time of Durga Puja.",
  "Watch a Ramlila with your family, then retell the story to a younger child.", [("Durga and the buffalo demon", "{root}stories/durga-mahishasura/"), ("The Ramayana", "{root}stories/ramayana/#ch6")]),
 ("diwali", "Diwali", "दीपावली", "Kartik, new moon", "Dhanteras: Wednesday 27 October · Choti Diwali: Thursday 28 · Lakshmi Puja: Friday 29 · Govardhan Puja: Saturday 30 · Bhai Dooj: Sunday 31 October", "f_diwali", "Diyas glowing on a rangoli.",
  "The festival of lights, celebrating <a href=\"{root}stories/ramayana/#ch7\">Rama's return to Ayodhya</a> and the victory of light over darkness.",
  "It lasts five days. <b>Dhanteras</b>: buying something new, often a metal pot. <b>Choti Diwali</b>: cleaning and preparing. <b>Lakshmi Puja</b>: diyas everywhere, rangoli at the door, and a puja to Lakshmi and Ganesha. <b>Govardhan Puja</b>: a “mountain” of food (<i>annakut</i>) for Krishna. <b>Bhai Dooj</b>: sisters put a tilak on their brothers, remembering how the river goddess Yamuna welcomed her brother Yama. In Bengal, Diwali night is <b>Kali Puja</b>.",
  "Make a rangoli and light diyas with an adult. Many families now choose fewer or no firecrackers, to keep the air clean and pets calm.", [("Krishna and Govardhan", "{root}stories/krishna-vrindavan/"), ("Meet Lakshmi", "{root}gods/#lakshmi")]),
 ("chhath", "Chhath Puja", "छठ पूजा", "Kartik, bright sixth day", "Main evening offering: Thursday 4 November", "f_chhath", "Offering prayers to the sun at Chhath.",
  "A festival for <b>Surya</b>, the sun god, and Chhathi Maiya, especially loved in Bihar, Jharkhand and eastern Uttar Pradesh.",
  "Over four days, devotees fast (often without water), then stand in rivers and ponds to offer water and fruit to the setting sun and, the next morning, to the rising sun. Families make <i>thekua</i>, a crunchy sweet.",
  "Help make thekua, and wake up early to watch the sunrise.", []),
]

MONTHS = [("Chaitra","चैत्र","Mar–Apr"),("Vaishakh","वैशाख","Apr–May"),("Jyeshtha","ज्येष्ठ","May–Jun"),("Ashadh","आषाढ़","Jun–Jul"),("Shravan","श्रावण","Jul–Aug"),("Bhadrapad","भाद्रपद","Aug–Sep"),("Ashvin","आश्विन","Sep–Oct"),("Kartik","कार्तिक","Oct–Nov"),("Margashirsha","मार्गशीर्ष","Nov–Dec"),("Paush","पौष","Dec–Jan"),("Magh","माघ","Jan–Feb"),("Phalgun","फाल्गुन","Feb–Mar")]

def festivals():
    cards = []
    for id_, name, dev, hmonth, date, img, cap, what, how, kids, more in FESTIVALS:
        more_html = (" · ".join(f'<a href="{h}">{l}</a>' for l, h in more))
        pic = drawn(img[6:], cap) if img.startswith("drawn:") else fig(img, cap, "", 560)
        cards.append(f'''<article class="card fest" id="{id_}"><div class="fest-top">{pic}
<div><h3>{name} <span class="dev">{dev}</span></h3><p class="date"><b>2027:</b> {date}</p><p class="small muted">Hindu month: {hmonth}</p></div></div>
<p><b>What it's about:</b> {what}</p><p><b>How it's celebrated:</b> {how}</p>{srcline(FEST_SRC.get(id_, []))}
{tryit(f"<p>{kids}</p>", "What children can do")}{('<p class="small"><b>Read more:</b> ' + more_html + '</p>') if more else ''}</article>''')
    months = "".join(f'<li><b>{n}</b><span class="dev">{d}</span><small>{g}</small></li>' for n, d, g in MONTHS)
    toc = '<ul class="toc">' + "".join(f'<li><a href="#{f[0]}">{f[1]}</a></li>' for f in FESTIVALS) + '</ul>'
    body = f'''<style>
.months{{list-style:none;margin:0 0 10px;padding:0;display:grid;grid-template-columns:repeat(6,1fr);gap:8px}}
@media (max-width:760px){{.months{{grid-template-columns:repeat(3,1fr)}}}}
.months li{{background:#fff;border:2px solid var(--sand);border-radius:12px;padding:8px;text-align:center;display:flex;flex-direction:column}}
.months b{{font-family:var(--font-display);color:var(--maroon)}}.months small{{color:var(--ink-soft)}}
.fest{{margin-bottom:18px;scroll-margin-top:80px}}
.fest-top{{display:grid;grid-template-columns:minmax(0,320px) 1fr;gap:18px;align-items:start;margin-bottom:6px}}
@media (max-width:680px){{.fest-top{{grid-template-columns:1fr}}}}
.fest figure.real img{{max-height:240px}}
.fest .date{{font:700 1.02rem var(--font-display);color:var(--peacock-deep);margin:0 0 2px}}
</style>
<p class="intro">Hindu festivals follow the moon, so their dates move every year. Here are twelve festivals celebrated across North India, in the order they come in 2027.</p>
{section("calendar", "How the Hindu calendar works", f'<ul class="months">{months}</ul>' + P("The Hindu year has twelve months, named in Sanskrit. Each month follows the moon. It has a <b>bright half</b> (<i>shukla paksha</i>), when the moon grows to <b>Purnima</b>, the full moon, and a <b>dark half</b> (<i>krishna paksha</i>), when it shrinks to <b>Amavasya</b>, the new moon. Each lunar day is called a <b>tithi</b>. Festivals fall on a particular tithi: Diwali on the Amavasya of Kartik, Holi on the Purnima of Phalgun.") + deeper("<p>Twelve moon-months add up to about 354 days, eleven days short of a solar year. To stop the festivals drifting through the seasons, an extra month, called <b>Adhik Maas</b>, is added roughly every three years. A few festivals, such as Makar Sankranti, follow the sun instead, so they fall on almost the same date every year.</p><p>In North India, months usually end on the full moon (<i>purnimanta</i>); in much of South and West India they end on the new moon (<i>amanta</i>). That is why the same festival can be listed under different month names in different calendars.</p>"))}
{section("festivals", "Twelve festivals in 2027", toc + legend_strip() + "".join(cards) + families("<p>Dates here are for New Delhi. A festival can fall a day earlier or later in another city or country, because the moon's timing depends on where you are. Check with your local temple or family pandit. Outside India, many families celebrate at the weekend.</p>", "About the dates"))}'''
    return page("festivals/", "Festivals", M, body,
                lede="Twelve North Indian festivals with their stories, how they are celebrated, and their 2027 dates.",
                desc="Twelve Hindu festivals for children with 2027 dates: Lohri, Basant Panchami, Shivaratri, Holi, Rama Navami, Raksha Bandhan, Janmashtami, Ganesh Chaturthi, Navratri, Diwali and Chhath.")

# ---------------------------------------------------------------- Samskaras
SAMSKARAS = [
 ("Before birth", [
   ("garbhadhana", 1, "Garbhadhana", "गर्भाधान", "Prayers when parents hope for a child."),
   ("pumsavana", 2, "Pumsavana", "पुंसवन", "Prayers for the baby growing healthy and strong."),
   ("simantonnayana", 3, "Simantonnayana", "सीमन्तोन्नयन", "Blessing the mother-to-be, similar to a <i>godh bharai</i> or baby shower."),
 ]),
 ("Early childhood", [
   ("jatakarma", 4, "Jatakarma", "जातकर्म", "Welcoming the newborn. A drop of honey and ghee may touch the baby's lips, and a blessing is whispered."),
   ("namakarana", 5, "Namakarana", "नामकरण", "The naming ceremony."),
   ("nishkramana", 6, "Nishkramana", "निष्क्रमण", "The baby's first trip outside, to see the sun."),
   ("annaprashana", 7, "Annaprashana", "अन्नप्राशन", "The first taste of rice."),
   ("chudakarana", 8, "Chudakarana (Mundan)", "चूडाकरण · मुंडन", "The first haircut."),
   ("karnavedha", 9, "Karnavedha", "कर्णवेध", "Ear-piercing."),
 ]),
 ("Learning years", [
   ("vidyarambha", 10, "Vidyarambha", "विद्यारम्भ", "Writing the first letters and starting to learn."),
   ("upanayana", 11, "Upanayana (Janeu)", "उपनयन · जनेऊ", "The sacred thread, and accepting a guru."),
   ("vedarambha", 12, "Vedarambha", "वेदारम्भ", "Starting to study the Vedas."),
   ("keshanta", 13, "Keshanta", "केशान्त", "The first shave, as a teenager grows up."),
   ("samavartana", 14, "Samavartana", "समावर्तन", "Finishing studies and going home, a little like graduation."),
 ]),
 ("Adult life", [
   ("vivaha", 15, "Vivaha", "विवाह", "Marriage, with the seven rounds of the sacred fire."),
 ]),
 ("End of life", [
   ("antyeshti", 16, "Antyeshti", "अन्त्येष्टि", "The last rites, which help the soul on its journey. Explained in the older readers' box below."),
 ]),
]

DETAIL = {
 "namakarana": ("Namkaran: the naming ceremony", "Usually on the 11th or 12th day after birth, or soon after.",
   "The family gathers, often with a pandit. The pandit may suggest a first letter for the name, based on the star under which the baby was born. A parent whispers the chosen name into the baby's right ear, and then everyone hears it for the first time. There are prayers, blessings and plenty of sweets.",
   "A name is a blessing the child carries all their life. Many Hindu names have beautiful meanings or are names of God.",
   "Ask your parents why they chose your name, and what it means."),
 "annaprashana": ("Annaprashan: the first taste of rice", "Around six months old.",
   "After a puja, the baby is fed a tiny taste of rice pudding (<i>kheer</i>), often from a silver spoon by a grandparent or uncle. In a fun game, the family places things in front of the baby, such as a book, a pen, a coin and some food, and watches which one the baby grabs first, joking that it shows what they will love when they grow up.",
   "Food is a gift from God. This samskara gives thanks and asks that the child always has enough to eat.",
   "If there is a baby in your family, help choose the objects for the game."),
 "chudakarana": ("Mundan: the first haircut", "Usually in the first or third year.",
   "The baby's hair is shaved off, often at a temple or by a holy river such as the Ganga at Haridwar. The hair is offered to God or to the river. Afterwards, the baby's head may be rubbed with sandalwood paste to keep it cool.",
   "It stands for a fresh, clean start in life. Many families also believe it helps healthy new hair grow.",
   "Look at your own baby photos: did you have a mundan?"),
 "upanayana": ("Janeu: the sacred thread ceremony", "Traditionally between about 8 and 12 years old, though many families hold it later, often just before a wedding.",
   "The child's head may be shaved, and they wear simple clothes. A pandit or the father places a thread of three strands over the left shoulder and across the body. The child is taught the <a href=\"{root}daily-puja/#mantras\">Gayatri Mantra</a> and promises to study and live well. In the old days, this was the start of life as a student with a guru.",
   "The three strands are often explained as three promises: to respect knowledge, parents and teachers, and society. The ceremony is called a “second birth”, into learning.",
   "If your family holds this ceremony, ask an elder to explain each step to you beforehand."),
 "vivaha": ("Vivah: the wedding", "When two adults choose to marry.",
   "A North Indian Hindu wedding has many parts: <b>haldi</b> (turmeric paste for good luck), <b>mehendi</b> (henna on the hands), the <b>baraat</b> (the groom's joyful procession), and the <b>jaimala</b> (exchanging flower garlands). The heart of the wedding is the <b>pheras</b>: the couple walk around a sacred fire seven times, making seven promises, with the fire as their witness. The seven promises are often explained as: to look after each other, to give each other strength, to share wealth honestly, to share happiness, to care for children, to stay together through every season, and to be lifelong friends.",
   "Marriage joins two people and two families. Hindus see it as a sacred duty and a partnership for life.",
   "At the next family wedding, count the pheras and listen for the promises."),
}

def samskaras():
    path = []
    for stage, items in SAMSKARAS:
        stops = "".join(f'<li><a href="#{i}"><span class="num">{n}</span><b>{name}</b><span class="dev">{dev}</span><span class="what">{what}</span></a></li>' for i, n, name, dev, what in items)
        path.append(f'<div class="stage"><h3>{stage}</h3><ol class="stops">{stops}</ol></div>')
    detail_cards = []
    for i, (title, when, what, why, kids) in DETAIL.items():
        detail_cards.append(f'<article class="card sams" id="{i}"><h3>{title}</h3><p class="when"><b>When:</b> {when}</p><p><b>What happens:</b> {what}</p><p><b>Why:</b> {why}</p>{tryit(f"<p>{kids}</p>", "Your turn")}</article>')
    short_ids = [i for st, items in SAMSKARAS for i, *_ in items if i not in DETAIL]
    anchors = "".join(f'<span id="{i}"></span>' for i in short_ids)
    body = f'''<style>
.stage{{margin:0 0 16px}}.stage h3{{font-size:1.1rem;color:var(--vermilion);text-transform:uppercase;letter-spacing:.08em;margin-bottom:8px}}
.stops{{list-style:none;margin:0;padding:0 0 0 20px;border-left:4px solid var(--marigold);display:grid;gap:8px}}
.stops a{{position:relative;display:grid;grid-template-columns:auto auto 1fr;gap:4px 10px;align-items:baseline;background:#fff;border:2px solid var(--sand);border-radius:14px;padding:8px 12px;text-decoration:none;color:var(--ink)}}
.stops a:hover{{border-color:var(--marigold)}}
.stops a::before{{content:"";position:absolute;left:-31px;top:14px;width:14px;height:14px;border-radius:50%;background:var(--maroon);box-shadow:0 0 0 4px var(--paper)}}
.stops .num{{font:800 .9rem var(--font-display);color:#fff;background:var(--peacock);border-radius:999px;padding:0 8px}}
.stops b{{font-family:var(--font-display);color:var(--maroon)}}.stops .dev{{color:var(--ink-soft)}}
.stops .what{{grid-column:1/-1;font-size:.94rem}}
.sams{{margin-bottom:16px;scroll-margin-top:80px}}.sams .when{{color:var(--peacock-deep)}}
</style>
<p class="intro">Hindus mark the big moments of life with ceremonies called <b>samskaras</b> <span class="dev">(संस्कार)</span>. The word means something like “shaping” or “polishing”: each one helps shape a good life. Traditional texts list sixteen, from before birth to after death.</p>
{section("path", "The journey of life: 16 samskaras", srcline(SAMSKARA_SRC) + "".join(path) + '<p class="note">The old texts don\'t all list exactly the same sixteen, and most families today keep only some of them. This is one common list.</p>' + anchors)}
{section("closer", "Five samskaras you might see", "".join(detail_cards))}
{deeper(f'''<p><b>Antyeshti</b>, “the last offering”, is the samskara at the end of life. Hindus usually cremate the body, often by a river, and the eldest son or another close relative lights the fire. Hindus believe the body returns to the <a href="{root}big-ideas/#elements">five elements</a> it came from, while the soul, the <a href="{root}big-ideas/#atman">Atman</a>, continues its journey. The ashes are later placed in a holy river such as the Ganga.</p>
<p>For about thirteen days afterwards, the family stays together, prays, and receives visitors who come to comfort them. Each year, many families remember their ancestors with prayers and food offerings called <b>shraddha</b>, especially during the fortnight of <b>Pitru Paksha</b>. These customs help the family to grieve and to remember with love.</p>''', "The last samskara")}
{families("<p>Which samskaras a family keeps, and how, varies a great deal between regions and communities. Your parents and grandparents are the best people to tell you which ones your family has celebrated, and they may have photos!</p>")}'''
    return page("samskaras/", "Life's Special Moments", "Core Beliefs", body, emblem=lambda: art.kalash("ks"),
                lede="The 16 samskaras that mark a Hindu life, from before birth to the very end, with five explained up close.",
                desc="The 16 Hindu samskaras explained for children, including naming, the first taste of rice, mundan, the sacred thread and the wedding.")

# ---------------------------------------------------------------- Values
VALUES = [
 ("satya", "Satya", "सत्य", "Truthfulness", "Being honest in what you say and what you do. Hindus say <i>Satyameva Jayate</i>: “Truth alone wins”. It is India's national motto.",
  "King <b>Harishchandra</b> never told a lie, even when it cost him his kingdom, his money and his comfort. In the end, the gods rewarded his honesty. As a boy, Mahatma Gandhi watched a play about Harishchandra and later wrote that it made him want to be truthful all his life.",
  "Try a whole week of no fibs, not even small ones. Notice how it feels."),
 ("ahimsa", "Ahimsa", "अहिंसा", "Not hurting", "Not harming any living being, in actions, in words, or even in thoughts. Many Hindus are vegetarian partly because of ahimsa.",
  "Krishna defeated the serpent Kaliya, but let him go once he promised to stop hurting people (<a href=\"{root}stories/krishna-vrindavan/\">read the story</a>).",
  "Catch an insect in a cup and put it outside instead of squashing it. Choose kind words even when you're cross."),
 ("seva", "Seva", "सेवा", "Selfless service", "Helping others without expecting anything back. Hindus believe that serving people is a way of serving God.",
  "<b>Hanuman</b> served Rama with total devotion and never asked for a reward. When Rama tried to thank him, Hanuman said that serving was reward enough (<a href=\"{root}gods/#hanuman\">meet Hanuman</a>).",
  "Do one secret good deed this week: something helpful that nobody finds out you did."),
 ("daan", "Daan", "दान", "Giving and sharing", "Sharing what you have: food, money, clothes, time or skills. The best giving is done happily, without showing off.",
  "Karna, a great warrior in the <a href=\"{root}stories/mahabharata/\">Mahabharata</a>, was called <i>Daanveer</i>, “the hero of giving”, because he never turned away anyone who asked him for help.",
  "Sort out toys or books you've outgrown and give them to children who need them."),
 ("daya", "Daya", "दया", "Compassion", "Feeling other people's pain as if it were your own, and wanting to help.",
  "King <b>Shibi</b> once sheltered a frightened dove from a hungry hawk. When the hawk demanded its meal, Shibi offered to give himself instead of the dove. The hawk and the dove turned out to be gods testing him, and they blessed him for his great kindness.",
  "Notice someone who looks lonely or sad at school, and include them."),
 ("respect", "Aadar", "आदर", "Respect for elders, teachers and guests", "The Taittiriya Upanishad says: <i>Matru devo bhava, Pitru devo bhava, Acharya devo bhava, Atithi devo bhava</i>: treat your mother, your father, your teacher and your guest as God.",
  "<a href=\"{root}stories/shravan-kumar/\">Shravan Kumar</a> carried his blind parents on a pilgrimage. <a href=\"{root}stories/ganesha-race/\">Ganesha</a> walked around his parents and called them his whole world. On <b>Guru Purnima</b>, students thank their teachers.",
  "Greet the elders in your family with “Pranam” or by touching their feet, and offer a guest a glass of water first."),
 ("gratitude", "Kritagyata", "कृतज्ञता", "Gratitude", "Saying thank you: to God, to your family, to farmers who grow your food, and to nature.",
  "In the <a href=\"{root}stories/krishna-vrindavan/\">Govardhan story</a>, Krishna asks the villagers to thank the hill that feeds their cows. Hindus say a prayer before eating to give thanks.",
  "Every night this week, write down three things you're thankful for."),
 ("nature", "Prakriti", "प्रकृति", "Caring for nature", "Hindus treat rivers as mothers, worship trees such as the peepal, banyan and tulsi, honour animals as the vehicles of the gods, and call the Earth <i>Bhumi Devi</i>, Mother Earth. An old saying, <i>Vasudhaiva Kutumbakam</i>, means “the whole world is one family”.",
  "Ganga comes down from heaven to give life to the land (<a href=\"{root}stories/ganga-to-earth/\">read the story</a>). Each god has an animal friend: Ganesha's mouse, Shiva's bull, Durga's lion.",
  "Plant a tulsi or another seedling, look after it every day, and turn off taps while you brush your teeth."),
]

def values():
    cards = []
    for id_, name, dev, en, what, story, tr in VALUES:
        cards.append(f'<article class="card value" id="{id_}"><span class="tag">{en}</span><h3>{name} <span class="dev">{dev}</span></h3><p>{what}</p><p><b>A story:</b> {story}</p>{tryit(f"<p>{tr}</p>", "Try this today")}</article>')
    body = f'''<style>.value{{scroll-margin-top:80px}}</style>
<p class="intro">Hinduism is not only about prayers and festivals. It is also about how you treat people, animals and the world every day. Here are eight values Hindu families try to live by, each with a story and something to try today.</p>
<div class="grid two">{"".join(cards)}</div>
{deeper("<p>Many of these values appear in a list called the <b>yamas</b> and <b>niyamas</b>, the “do's and don'ts” described in the Yoga Sutras of Patanjali: non-violence, truthfulness, not stealing, self-control and not being greedy, followed by cleanliness, contentment, discipline, study and devotion to God.</p><p>The Bhagavad Gita (chapter 16) also lists “divine qualities” such as fearlessness, generosity, honesty, kindness to all beings, forgiveness and humility.</p>")}'''
    return page("values/", "Values to Live By", M, body,
                lede="Eight Hindu values for everyday life, each with a story and something to try today.",
                desc="Truth, non-violence, service, giving, compassion, respect, gratitude and care for nature: Hindu values for children.")

def build():
    return [daily_puja(), festivals(), samskaras(), values()]
