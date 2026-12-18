"""Gods and Goddesses: family tree, 15 deity cards, ten avatars, who to pray to."""
from traditions import srcline, legend_strip, GOD_SRC, TREE_SRC, AVATAR_SRC, SHIVA_AV_SRC, MAHADEVI_SRC, TRADITIONS_CALLOUT
from lib import page, fig, deeper, tryit, families, section, esc, img_url, drawn
import json

M = "Gods and Goddesses"
root = "{root}"

# id, name, devanagari, image key, other names, stands for, look for, rides, family, festival, pray when, (mantra dev, translit, meaning), stories [(slug,title)], deeper
DEITIES = [
 ("brahma","Brahma","ब्रह्मा","brahma","Prajapati (lord of creatures)",
  "The creator, who made the world at the start of time.",
  "Four heads facing four directions, a white beard, and the Vedas, a water pot and prayer beads in his hands.",
  "A swan (hamsa).","Husband of Saraswati. He was born on a lotus growing from Vishnu's navel.",
  ("Pushkar Fair on Kartik Purnima","{root}holy-places/#pushkar"),"He is honoured in many rituals but rarely prayed to on his own.",
  ("ॐ ब्रह्मणे नमः","Om Brahmane Namah","Om, I bow to Brahma."),
  [],
  "<p>Brahma, Vishnu and Shiva together are called the <b>Trimurti</b>: creator, preserver and transformer. Strangely, Brahma has very few temples. Different Puranas tell different stories to explain why; one is the story of <a href=\"{root}holy-places/#jyotirlingas\">Shiva's pillar of light</a>. The best-known Brahma temple is at <a href=\"{root}holy-places/#pushkar\">Pushkar</a> in Rajasthan.</p>"),
 ("saraswati","Saraswati","सरस्वती","saraswati","Sharada, Vagdevi (goddess of speech)",
  "Knowledge, learning, music, art and speech.",
  "A white sari, a white lotus, a veena (a stringed instrument), a book and prayer beads.",
  "A white swan, and sometimes a peacock.","Wife of Brahma.",
  ("Basant Panchami","{root}festivals/#basant"),"Before studying, exams, music lessons or any kind of learning.",
  ("ॐ ऐं सरस्वत्यै नमः","Om Aim Saraswatyai Namah","Om, I bow to Saraswati."),
  [],
  "<p>The swan is said to be able to separate milk from water, so it stands for wisdom: telling good from bad. Saraswati is also the name of a great river praised in the Rig Veda. Tradition says it still flows, unseen, to join the Ganga and Yamuna at <a href=\"{root}holy-places/#prayagraj\">Prayagraj</a>. Children often write their very first letters in her name at <a href=\"{root}samskaras/#vidyarambha\">Vidyarambh</a>.</p>"),
 ("vishnu","Vishnu","विष्णु","vishnu","Narayana, Hari",
  "The preserver, who protects the world and keeps dharma safe.",
  "Blue skin and four arms holding a conch, a spinning discus, a mace and a lotus. He rests on a giant coiled serpent called Shesha on an ocean of milk.",
  "Garuda, a mighty eagle.","Husband of Lakshmi. Rama and Krishna are two of his avatars.",
  ("Ekadashi days, Rama Navami and Janmashtami","{root}festivals/"),"For protection, peace and help in difficult times.",
  ("ॐ नमो नारायणाय","Om Namo Narayanaya","Om, I bow to Narayana."),
  [("churning-ocean","The churning of the ocean"),("prahlad-holika","Prahlad and Holika"),("dhruva","Dhruva, the pole star")],
  "<p>Each of Vishnu's four objects has a meaning: the <b>conch</b> is the sacred sound Om, the <b>discus</b> (Sudarshan Chakra) is the mind and the turning of time, the <b>mace</b> is strength, and the <b>lotus</b> is purity. Vishnu's heaven is called <b>Vaikuntha</b>. Whenever dharma is in danger, he comes to Earth as an <a href=\"#avatars\">avatar</a>.</p>"),
 ("lakshmi","Lakshmi","लक्ष्मी","lakshmi","Shri, Mahalakshmi",
  "Wealth and good fortune of every kind: food, health, kindness and a happy home.",
  "A pink lotus to sit or stand on, gold coins pouring from her hand, and elephants showering water.",
  "An owl, in many North Indian traditions.","Wife of Vishnu. She rose out of the ocean when it was churned.",
  ("Diwali","{root}festivals/#diwali"),"For a home that is happy, peaceful and well provided for.",
  ("ॐ श्रीं महालक्ष्म्यै नमः","Om Shreem Mahalakshmyai Namah","Om, I bow to the great Lakshmi."),
  [("churning-ocean","The churning of the ocean")],
  "<p>Lakshmi is worshipped in eight forms, the <b>Ashta Lakshmi</b>, which include wealth, grain, courage, knowledge and children. At Diwali families clean their homes from top to bottom and sometimes draw little footprints at the door to welcome her. When Vishnu comes to Earth, Lakshmi comes too: as Sita with Rama, and as Rukmini with Krishna.</p>"),
 ("rama","Rama","राम","rama","Shri Ram, Ramachandra, Raghava",
  "Doing what is right: the perfect son, brother, husband, friend and king.",
  "A bow and arrows, often with Sita, his brother Lakshmana and Hanuman kneeling at his feet.",
  "He walks or rides a chariot.","Son of King Dasharatha and Queen Kaushalya; husband of Sita; seventh avatar of Vishnu.",
  ("Rama Navami, Dussehra and Diwali","{root}festivals/#ramnavami"),"For the courage to do the right thing, even when it is hard.",
  ("श्री राम जय राम जय जय राम","Shri Ram Jai Ram Jai Jai Ram","Glory to Shri Ram."),
  [("ramayana","The Ramayana in seven chapters")],
  "<p>Rama is called <b>Maryada Purushottam</b>, “the best of people, who always keeps to what is right”. A fair and happy kingdom is still called <b>Ram Rajya</b>. In many North Indian villages people greet each other with “Ram Ram” or “Jai Siya Ram”.</p>"),
 ("sita","Sita","सीता","sita","Janaki, Vaidehi, Siya",
  "Courage, loyalty, patience and quiet strength.",
  "Usually beside Rama. In the Ramayana she waits in a garden of Ashoka trees in Lanka.",
  "She walks with Rama.","Found as a baby by King Janaka of Mithila; wife of Rama; mother of Luv and Kush. Many see her as an avatar of Lakshmi.",
  ("Sita Navami and Vivah Panchami","{root}festivals/"),"For strength and hope in hard times.",
  ("जय सिया राम","Jai Siya Ram","Glory to Sita and Rama."),
  [("ramayana","The Ramayana in seven chapters")],
  "<p>The name Sita means “furrow”, the line a plough makes in the soil, because she was found in a ploughed field and is called a daughter of the Earth. In Lanka she refused every threat and bribe from Ravana. Many people today see her as a picture of inner strength, not just patience.</p>"),
 ("krishna","Krishna","कृष्ण","krishna","Kanha, Gopala, Govinda, Makhan Chor (butter thief), Murlidhar (flute player)",
  "Love, joy and wisdom. He is the teacher of the Bhagavad Gita.",
  "Dark blue skin, a flute, a peacock feather in his crown, yellow clothes, and often cows nearby.",
  "As Vishnu, Garuda the eagle.","Son of Devaki and Vasudeva, raised by Yashoda and Nanda; brother of Balarama; eighth avatar of Vishnu.",
  ("Janmashtami and Govardhan Puja","{root}festivals/#janmashtami"),"For joy, love and wise guidance when you don't know what to do.",
  ("ॐ नमो भगवते वासुदेवाय","Om Namo Bhagavate Vasudevaya","Om, I bow to Lord Krishna."),
  [("krishna-vrindavan","Krishna in Vrindavan"),("mahabharata","The Mahabharata")],
  "<p>Krishna's playful childhood is told in the <b>Bhagavata Purana</b>. His games are called <b>leela</b>, “divine play”. The places of his life are holy: <b>Mathura</b> where he was born, <b>Vrindavan</b> where he grew up, and <b>Dwarka</b> where he ruled as a king. In <b>Puri</b>, he is worshipped as Jagannath, “lord of the world”.</p>"),
 ("radha","Radha","राधा","radha","Radharani, Kishori",
  "Pure, selfless love for God.",
  "Always with Krishna, often in the gardens and groves of Vrindavan.",
  "She walks with Krishna.","From the village of Barsana near Vrindavan; Krishna's dearest friend. Many see her as a form of Lakshmi.",
  ("Radha Ashtami and Holi in Barsana","{root}festivals/#holi"),"To learn to love God with your whole heart.",
  ("राधे राधे","Radhe Radhe","A greeting used all over Vrindavan."),
  [("krishna-vrindavan","Krishna in Vrindavan")],
  "<p>Radha and Krishna are almost always named together, Radha first: “Radha-Krishna”. Poets such as Jayadeva in the 1100s and the saints of Braj wrote hundreds of songs about their love. Many Hindus understand it as a picture of the soul's love for God. In Vrindavan people greet each other with “Radhe Radhe” instead of “hello”.</p>"),
 ("shiva","Shiva","शिव","shiva","Mahadeva (great god), Bholenath (the kind and simple one), Shankar, Nataraja (lord of dance)",
  "The great yogi who destroys evil and ignorance so that new, good things can begin.",
  "A blue throat, a third eye, a crescent moon and the river Ganga in his hair, a snake around his neck, a trident and a small drum.",
  "Nandi the bull.","Husband of Parvati; father of Ganesha and Kartikeya. He lives on Mount Kailash.",
  ("Maha Shivaratri","{root}festivals/#shivaratri"),"For strength, calm and the courage to change for the better.",
  ("ॐ नमः शिवाय","Om Namah Shivaya","Om, I bow to Shiva."),
  [("churning-ocean","The churning of the ocean"),("ganga-to-earth","How Ganga came to Earth"),("parvati-shiva","Parvati's devotion")],
  "<p>In Hinduism, “destroying” is not simply bad. Old things must end so new things can grow, like autumn leaves falling before spring. As <b>Nataraja</b>, Shiva dances inside a ring of fire, showing the endless rhythm of creation and change. In temples he is often worshipped as a smooth, rounded stone called a <b>lingam</b>, a symbol of God beyond any shape. Twelve especially holy Shiva shrines are called <b>jyotirlingas</b>; you can visit three of them on <a href=\"{root}holy-places/\">Holy Places</a>.</p>"),
 ("parvati","Parvati","पार्वती","parvati","Uma, Gauri, Shakti",
  "Love, devotion, patience and the power of the Goddess.",
  "Often beside Shiva on Mount Kailash, holding a lotus, sometimes with baby Ganesha.",
  "A lion, in her stronger forms.","Daughter of Himavan, king of the mountains; wife of Shiva; mother of Ganesha and Kartikeya.",
  ("Maha Shivaratri, as well as Teej and Navratri","{root}festivals/#shivaratri"),"For a happy family and strength inside.",
  ("ॐ पार्वत्यै नमः","Om Parvatyai Namah","Om, I bow to Parvati."),
  [("sati-shakti-peethas","Sati and the Shakti Peethas"),("parvati-shiva","Parvati's devotion"),("ganesha-birth","How Ganesha got his elephant head")],
  "<p>Parvati is a form of <b>Shakti</b>, the energy of the universe. Hindus say Shiva and Shakti go together like the sun and its light. One famous image, <b>Ardhanarishvara</b>, shows a figure that is half Shiva and half Parvati. Durga and Kali are Parvati's fierce, protective forms.</p>"),
 ("ganesha","Ganesha","गणेश","ganesha","Ganpati, Vinayaka, Vighnaharta (remover of obstacles)",
  "Wisdom, new beginnings and clearing obstacles out of the way.",
  "An elephant head, a big round belly, one broken tusk, and a sweet modak in his hand.",
  "A little mouse called Mushak.","Son of Shiva and Parvati; brother of Kartikeya.",
  ("Ganesh Chaturthi","{root}festivals/#ganesh"),"Before starting anything new: a puja, a journey, a new school year or an exam.",
  ("ॐ गं गणपतये नमः","Om Gam Ganapataye Namah","Om, I bow to Ganesha."),
  [("ganesha-birth","How Ganesha got his elephant head"),("ganesha-race","The race around the world")],
  "<p>Almost every Hindu puja begins with a prayer to Ganesha, so that it goes smoothly. People explain his shape as lessons: big ears to listen more, a small mouth to speak less, and a big head to think big. One story says he broke off his own tusk to use as a pen, so he could keep writing the Mahabharata as the sage Vyasa told it without stopping.</p>"),
 ("kartikeya","Kartikeya","कार्तिकेय","kartikeya","Skanda, Kumara, Shanmukha (the six-faced one), and Murugan in South India",
  "Courage, discipline, and leading the fight of good against evil.",
  "A young warrior holding a shining spear called the <i>vel</i>, sometimes with six faces, and a rooster on his flag.",
  "A peacock called Paravani.","Son of Shiva and Parvati; brother of Ganesha. In North India he is usually called the elder brother.",
  ("Skanda Shashti, celebrated mostly in South India",None),"For courage before a big challenge, a match or a test.",
  ("ॐ स्कन्दाय नमः","Om Skandaya Namah","Om, I bow to Skanda."),
  [("ganesha-race","The race around the world")],
  "<p>A demon called Tarakasura had a boon: only a son of Shiva could defeat him. So Kartikeya was born. Six sparks of light from Shiva became six baby boys, looked after by six star-mothers, the <b>Krittikas</b> (the stars we call the Pleiades). Parvati hugged them together into one boy with six faces. That is why he is called <b>Kartikeya</b>, “of the Krittikas”, and <b>Shanmukha</b>, “the six-faced one”.</p><p>His mother gave him his spear, the vel, and the gods made him the commander of their army. He defeated Tarakasura and brought peace back to the heavens. On the fifth night of <a href=\"{root}festivals/#navratri\">Navratri</a>, Parvati is honoured as <b>Skandamata</b>, “the mother of Skanda”. In South India, as <b>Murugan</b>, he is one of the most loved gods of all, with six famous temples and big festivals such as Thaipusam.</p>"),
 ("hanuman","Hanuman","हनुमान","hanuman","Bajrangbali, Pavanputra (son of the wind), Maruti, Sankat Mochan (rescuer from trouble)",
  "Strength, courage, loyalty and humble devotion.",
  "A monkey face, a mace, and sometimes a whole mountain held in one hand.",
  "He flies himself!","Son of Anjana and Kesari, blessed by Vayu, the wind god; Rama's greatest devotee. Many traditions see him as an avatar of Shiva, the eleventh Rudra.",
  ("Hanuman Jayanti","{root}festivals/#hanuman"),"When you feel scared, to feel brave. Tuesdays are his special day.",
  ("ॐ हं हनुमते नमः","Om Ham Hanumate Namah","Om, I bow to Hanuman."),
  [("hanuman-sun","Baby Hanuman and the sun"),("ramayana","The Ramayana in seven chapters")],
  "<p>As a baby, Hanuman saw the rising sun and thought it was a ripe mango, so he leapt into the sky to eat it. Millions of people recite the <b>Hanuman Chalisa</b>, 40 verses in his praise, especially on Tuesdays and Saturdays. Hindus believe he is a <b>chiranjeevi</b>, one who lives for ever, present wherever the Ramayana is told. You can read the opening of the Chalisa on <a href=\"{root}daily-puja/#chalisa\">Daily Puja and Prayers</a>.</p>"),
 ("durga","Durga","दुर्गा","durga","Mata Rani, Sherawali (lion rider), Ambe, Bhavani",
  "Protection, courage and the power of good over evil.",
  "Many arms holding weapons given by the gods, a calm face, riding a lion or tiger.",
  "A lion or a tiger.","A form of Mahadevi, the Great Goddess, made from the shining power of all the gods together. Many also see her as a form of Parvati.",
  ("Navratri and Durga Puja","{root}festivals/#navratri"),"For protection and courage. Devotees call out “Jai Mata Di!”",
  ("ॐ दुं दुर्गायै नमः","Om Dum Durgayai Namah","Om, I bow to Durga."),
  [("durga-mahishasura","Durga and the buffalo demon")],
  "<p>During Navratri, nine forms of the Goddess, the <b>Navadurga</b>, are honoured on nine nights: Shailaputri, Brahmacharini, Chandraghanta, Kushmanda, Skandamata, Katyayani, Kalaratri, Mahagauri and Siddhidatri. On the eighth or ninth day many families hold <b>Kanya Pujan</b>, inviting young girls home and treating them as forms of the Goddess. The cave shrine of <a href=\"{root}holy-places/#vaishno\">Vaishno Devi</a> is one of her most famous temples.</p>"),
 ("kali","Kali","काली","kali","Mahakali, Kalika, Ma",
  "The fierce power that destroys evil, and the turning of time. Her devotees see her as a loving, protective mother.",
  "Dark skin like the night sky, her tongue sticking out, many arms, often standing on Shiva, who lies calmly beneath her.",
  "None: she stands on her own.","A fierce form of Mahadevi, the Great Goddess. In the Devi Mahatmya she springs from the Goddess's forehead to fight the demons. Many also see her as a form of Parvati.",
  ("Kali Puja on Diwali night, especially in Bengal","{root}festivals/#diwali"),"To overcome fear.",
  ("ॐ क्रीं कालिकायै नमः","Om Kreem Kalikayai Namah","Om, I bow to Kali."),
  [("kali-raktabija","Kali and the demon Raktabija"),("durga-mahishasura","Durga and the buffalo demon")],
  "<p>Kali's name is linked to <i>kala</i>, which means both “time” and “black”. One story says that in the heat of battle she was dancing so wildly that the Earth shook, so Shiva lay down in her path. When she stepped on him, she stuck out her tongue in surprise and grew calm again. Kali looks fierce, but devotees such as the saint Ramakrishna called her simply “Ma”, mother.</p>"),
]

AVATARS = [
 ("1","Matsya","मत्स्य","A fish","Warned the good king Manu about a great flood and guided his boat, carrying seeds, animals and the Vedas, to safety."),
 ("2","Kurma","कूर्म","A turtle","Held the great mountain on his back when the gods and demons churned the ocean."),
 ("3","Varaha","वराह","A boar","Dived to the bottom of the cosmic ocean and lifted the Earth goddess up on his tusks."),
 ("4","Narasimha","नरसिंह","Half man, half lion","Burst out of a pillar to protect the boy Prahlad from his cruel father."),
 ("5","Vamana","वामन","A small boy priest","Asked King Bali for three steps of land, then grew huge and crossed the universe in two strides."),
 ("6","Parashurama","परशुराम","A sage with an axe","A warrior-priest who stopped proud kings from bullying the weak."),
 ("7","Rama","राम","The perfect prince","Defeated Ravana and showed how to live by dharma."),
 ("8","Krishna","कृष्ण","The flute player","Protected Vrindavan, guided the Pandavas and taught the Bhagavad Gita."),
 ("9","Balarama or Buddha","बलराम / बुद्ध","It depends on the tradition","Some lists name Krishna's strong older brother Balarama; many North Indian lists name the Buddha."),
 ("10","Kalki","कल्कि","A rider on a white horse","Yet to come. He will arrive at the end of this dark age to bring back goodness."),
]

def tree():
    def node(id_, name, rel="", href=None):
        r = f'<span class="rel">{rel}</span>' if rel else ""
        return f'<a class="node" href="{href or "#" + id_}"><img src="{root}assets/gods/{id_}-head.svg" alt="" loading="lazy">{r}<b>{name}</b></a>'
    def couple(a, b):
        return f'<div class="couple">{node(a[0], a[1])}<span class="amp">+</span>{node(b[0], b[1])}</div>'
    cols = [
        ("The creator", couple(("brahma","Brahma"),("saraswati","Saraswati")), [], "Brahma creates; Saraswati brings knowledge."),
        ("The preserver", couple(("vishnu","Vishnu"),("lakshmi","Lakshmi")),
         [("avatars of Vishnu", [node("rama","Rama","7th avatar") + node("sita","Sita","his wife"), node("krishna","Krishna","8th avatar") + node("radha","Radha","his beloved")])],
         'Vishnu comes to Earth as avatars; Lakshmi comes with him. <a href="#avatars">Meet all ten</a>.'),
        # Hanuman sits beside Shiva, joined to him alone by a dashed "avatar" line, so he is not read as
        # a child of the sons; the sons hang from Shiva and Parvati together.
        ("The transformer",
         '<div class="fork"><div class="fork-side">' + node("hanuman", "Hanuman", "Shiva&#8217;s avatar") + '</div>'
         '<span class="av-link" aria-hidden="true"></span>'
         '<div class="fork-main">' + couple(("shiva","Shiva"),("parvati","Parvati"))
         + '<div class="link">their sons</div><div class="row">' + node("ganesha","Ganesha","") + node("kartikeya","Kartikeya","") + '</div></div></div>'
         '<p class="vh">Hanuman is an avatar of Shiva, the eleventh Rudra. Ganesha and Kartikeya are the sons of Shiva and Parvati.</p>',
         [],
         'Shiva and Parvati live on Mount Kailash. Shiva takes many forms: <a href="#shiva-avatars">meet his avatars</a>.'),
        ("The Great Goddess", '<div class="couple">' + node("mahadevi", "Mahadevi", "also Adi Shakti", href="#mahadevi") + '</div>',
         [("her fierce forms", [node("durga","Durga","") + node("kali","Kali","")]),
          ("her gentle forms", ['<p class="tri"><a href="#saraswati">Saraswati</a> · <a href="#lakshmi">Lakshmi</a> · <a href="#parvati">Parvati</a></p>'])],
         'The Great Goddess, the power behind everything. <a href="#mahadevi">Read about Mahadevi</a>.'),
    ]
    html = []
    for title, top, rows, note in cols:
        r = "".join(f'<div class="link">{lab}</div><div class="row">{"".join(items)}</div>' for lab, items in rows)
        html.append(f'<div class="fam"><p class="role">{title}</p>{top}{r}<p class="fnote">{note}</p></div>')
    css = '''<style>
.tree{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin:10px 0 8px}
@media (max-width:720px){.tree{grid-template-columns:1fr}}
.fam:last-child{background:linear-gradient(180deg,#fff1f5,#fff);border-color:#e8b4c8}
.tri{margin:4px 0 0;font:800 .95rem var(--font-display)}
.node img[src*="mahadevi"]{border-color:#ffb627;box-shadow:0 0 12px rgba(255,140,60,.6)}
.fam{background:#fff;border:2px solid var(--sand);border-radius:20px;padding:16px 14px;text-align:center;box-shadow:var(--shadow)}
.fam .role{font:800 .8rem var(--font-display);letter-spacing:.1em;text-transform:uppercase;color:var(--vermilion);margin:0 0 8px}
.couple{display:flex;justify-content:center;align-items:center;gap:6px;flex-wrap:wrap}
.amp{font:800 1.2rem var(--font-display);color:var(--gold)}
.node{display:inline-flex;flex-direction:column;align-items:center;padding:6px 10px 8px;border-radius:14px;background:var(--maroon);color:#fff3d6;text-decoration:none;margin:3px;min-width:84px}
.node img{width:52px;height:52px;border-radius:50%;object-fit:cover;object-position:50% 50%;border:2px solid var(--marigold);background:#fff;margin-bottom:3px}
.node b{font:800 1rem var(--font-display)}
.node .rel{font-size:.7rem;color:var(--marigold);font-weight:700}
.node:hover{background:var(--maroon-soft);color:#fff}
.node.plain{background:var(--paper-2);color:var(--maroon)}
.link{position:relative;margin:12px 0 4px;font:700 .8rem var(--font-display);color:var(--peacock-deep)}
.link::before{content:"";display:block;width:2px;height:14px;background:var(--gold);margin:0 auto 4px}
.row{display:flex;justify-content:center;flex-wrap:wrap;gap:2px}
.fnote{margin:12px 0 0;font-size:.85rem;color:var(--ink-soft)}
.fork{display:flex;justify-content:center;align-items:flex-start;gap:0}
.fork-side{padding-top:0}
.av-link{flex:none;width:26px;margin-top:36px;border-top:3px dashed var(--gold)}
.fork-main{flex:none;display:flex;flex-direction:column;align-items:center}
.fork .couple{flex-wrap:nowrap}
@media (max-width:440px){.fork .node{min-width:68px;padding:6px 4px 8px;margin:2px}.fork .node img{width:44px;height:44px}.fork .node b{font-size:.9rem}.fork .couple{gap:2px}.av-link{width:14px;margin-top:30px}}
.deity{scroll-margin-top:80px}
.deity .top{display:grid;grid-template-columns:minmax(0,300px) 1fr;gap:20px;align-items:start}
@media (max-width:700px){.deity .top{grid-template-columns:1fr}}
.deity figure.drawn img{max-width:300px;margin:0 auto}
.avatar-intro{display:grid;grid-template-columns:200px 1fr;gap:18px;align-items:center;margin-bottom:14px}.avatar-intro figure{margin:0}
@media (max-width:600px){.avatar-intro{grid-template-columns:1fr}.avatar-intro figure{max-width:220px;margin:0 auto}}
.deity h3{font-size:1.7rem}
.deity .also{color:var(--ink-soft);font-size:.95rem;margin-top:-4px}
.mantra{background:var(--maroon);color:#fff3d6;border-radius:14px;padding:10px 14px;margin:10px 0}
.mantra .dev{font-size:1.25rem;color:var(--marigold);display:block}
.mantra i{display:block}
.avatar-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.avatar{background:#fff;border:2px solid var(--sand);border-radius:16px;padding:12px 14px;position:relative}
.avatar .n{position:absolute;top:-12px;left:12px;width:28px;height:28px;border-radius:50%;background:var(--peacock);color:#fff;display:grid;place-items:center;font:800 .9rem var(--font-display)}
.avatar h4{margin:6px 0 2px;color:var(--maroon)}
.avatar .form{font:700 .82rem var(--font-display);color:var(--vermilion);margin:0 0 4px}
.avatar p{font-size:.92rem;margin:0}
.adi-intro{grid-template-columns:180px 1fr}.adi-emb{display:grid;place-items:center}.adi-emb svg{filter:drop-shadow(0 0 16px rgba(255,140,60,.55))}
.adi-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:14px 0}
.adi-card{background:#fff;border:2px solid #e8b4c8;border-top:6px solid #c8102e;border-radius:16px;padding:12px 14px}
.adi-card .form{font:700 .78rem var(--font-display);letter-spacing:.06em;text-transform:uppercase;color:var(--vermilion);margin:0}
.adi-card h4{margin:2px 0 6px;color:var(--maroon)}.adi-card p{font-size:.95rem;margin:0}
.adi-h{margin:18px 0 6px}.adi-src li{margin-bottom:6px}
</style>'''
    return css + f'<div class="tree">{"".join(html)}</div>' + srcline(TREE_SRC, "In this family tree")

def card(d):
    (id_, name, dev, img, also, stands, look, rides, fam, (fest, fest_link), pray, (m_dev, m_tr, m_mean), stories, deep) = d
    note = (f'<p class="note-vs">Not the same as <a href="{root}big-ideas/#brahman-vs-brahma">Brahman</a>, the one great reality behind everything. Brahma is one god; Brahman is everything.</p>' if id_ == "brahma" else "")
    st = ""
    if stories:
        st = '<p><b>Read:</b> ' + " · ".join(f'<a href="{root}stories/{s}/">{t}</a>' for s, t in stories) + "</p>"
    return f'''<article class="card deity" id="{id_}"><div class="top">
{drawn(id_)}
<div><h3>{name} <span class="dev">{dev}</span></h3><p class="also">Also called {also}</p>
<p><b>Stands for:</b> {stands}</p>{note}
<dl class="facts"><dt>Look for</dt><dd>{look}</dd><dt>Rides</dt><dd>{rides}</dd><dt>Family</dt><dd>{fam}</dd>
<dt>Festival</dt><dd>{(f'<a href="{fest_link}">{fest}</a>' if fest_link else fest)}</dd><dt>Pray when</dt><dd>{pray}</dd></dl>
<div class="mantra"><span class="dev">{m_dev}</span><i>{m_tr}</i><span class="small">{m_mean}</span></div>
{st}{srcline(GOD_SRC.get(id_, []))}</div></div>{deeper(deep)}</article>'''

SHIVA_AVATARS = [
    ("Hanuman", "हनुमान", "The mighty devotee", 'Born to Anjana and Kesari to help Rama. The Shiva Purana counts him among Shiva’s avatars, and many call him the eleventh <i>Rudra</i>, a form of Shiva. <a href="#hanuman">Meet Hanuman</a>.'),
    ("Nandi", "नन्दी", "The faithful follower", "The sage Shilada prayed for a son, and Shiva was born as Nandi. He became Shiva’s closest follower and guards Mount Kailash. Look for his statue facing Shiva in every Shiva temple; people whisper their wishes in his ear!"),
    ("Virabhadra", "वीरभद्र", "The warrior", 'A mighty warrior who sprang from Shiva’s anger when King Daksha insulted Shiva and his own daughter, Sati. <a href="{root}stories/sati-shakti-peethas/">Read the story</a>.'),
    ("Bhairava", "भैरव", "The fierce protector", "A fierce form who humbled Brahma’s pride. He is the guardian of Kashi (Varanasi), and many temples have a small Bhairava shrine to protect them."),
    ("Sharabha", "शरभ", "Part lion, part bird", "A giant creature who calmed the fierce Narasimha after his battle, so that the world could be at peace again."),
    ("Kirata", "किरात", "The hunter", 'In the <a href="{root}stories/mahabharata/">Mahabharata</a>, Shiva came as a hunter to test the archer Arjuna’s courage, then rewarded him with a mighty weapon.'),
    ("Durvasa", "दुर्वासा", "The fiery sage", "A wise sage famous for his quick temper, whose blessings and curses changed the course of many stories."),
    ("Ashwatthama", "अश्वत्थामा", "The warrior of the Mahabharata", "The son of the teacher Drona, said to carry a part of Shiva within him."),
]

ADI_FORMS = [
    ("Gentle forms", "The Tridevi", '<a href="#saraswati">Saraswati</a> (knowledge), <a href="#lakshmi">Lakshmi</a> (good fortune) and <a href="#parvati">Parvati</a> (love and strength). They work beside Brahma, Vishnu and Shiva.'),
    ("Fierce forms", "Durga and Kali", 'When demons threaten the world, Mahadevi becomes a warrior. <a href="#durga">Durga</a> rides a lion into battle, and <a href="#kali">Kali</a> springs from her forehead to defeat the demons Chanda and Munda. <a href="{root}stories/kali-raktabija/">Read Kali’s story</a>.'),
    ("Nine forms", "The Navadurga", 'On the nine nights of <a href="{root}festivals/#navratri">Navratri</a>, families honour nine forms of Durga, one each night: Shailaputri, Brahmacharini, Chandraghanta, Kushmanda, Skandamata, Katyayani, Kalaratri, Mahagauri and Siddhidatri.'),
]

def shiva_avatars_html():
    cards = "".join(f'<div class="avatar"><span class="n">{i}</span><h4>{nm} <span class="dev">{dv}</span></h4><p class="form">{form}</p><p>{what}</p></div>' for i, (nm, dv, form, what) in enumerate(SHIVA_AVATARS, 1))
    intro = (f'<div class="avatar-intro">{drawn("shiva", "Shiva, who takes many forms")}<p>Vishnu is famous for his ten avatars, but Shiva takes many forms too. '
             'The <b>Shiva Purana</b> describes nineteen of them, and the Kurma Purana counts twenty-eight. Unlike Vishnu’s ten, they are not one fixed list, '
             'and different traditions tell their stories in different ways. Here are eight of the best known.</p></div>')
    deep = deeper("<p>Shiva also has <b>five faces</b>: Sadyojata, Vamadeva, Aghora, Tatpurusha and Ishana. The Shiva Purana describes them before his other avatars.</p>"
                  "<p>He is shown in many other famous forms too: <b>Nataraja</b>, the lord of dance, who dances the universe into being and out again; <b>Dakshinamurti</b>, the silent teacher; and <b>Ardhanarishvara</b>, half Shiva and half Parvati, which shows that Shiva and Shakti can never be separated.</p>")
    jl = ('<div class="callout families"><b class="h">Shiva’s twelve jyotirlingas</b>'
          '<p>Just as the Goddess has her <a href="{root}stories/sati-shakti-peethas/">Shakti Peethas</a>, Shiva has his <b>jyotirlingas</b>, “lingams of light”. '
          'The Shiva Purana says that when Brahma and Vishnu argued about who was greater, Shiva appeared between them as an endless pillar of light. '
          'Vishnu dived down as a boar and Brahma flew up as a swan, but neither could find its end. Shiva is worshipped as that light at twelve places across India, '
          'from Kedarnath in the Himalayas to Rameswaram by the southern sea, and from Somnath in the west to Vaidyanath in the east. '
          '<a href="{root}holy-places/#jyotirlingas">See all twelve on the map</a>.</p></div>')
    return intro + srcline(SHIVA_AV_SRC) + f'<div class="avatar-grid">{cards}</div>' + jl + deep

def adi_shakti_html():
    from art_figs import adishakti_emblem
    forms = "".join(f'<div class="adi-card"><p class="form">{a}</p><h4>{b}</h4><p>{c}</p></div>' for a, b, c in ADI_FORMS)
    return (f'<div class="avatar-intro adi-intro"><div class="adi-emb">{adishakti_emblem(170)}</div>'
            '<p><b>Mahadevi</b> <span class="dev">(महादेवी)</span> means “the Great Goddess”. She is also called <b>Adi Shakti</b> <span class="dev">(आदि शक्ति)</span>, “the first power”, or simply <b>Devi</b>. '
            '<b>Shakti</b> is energy: the power that makes the universe move, grow and change. For many Hindus, especially followers of the <b>Shakta</b> tradition, Mahadevi is the supreme being. '
            'Every goddess is one of her forms, and even Brahma, Vishnu and Shiva draw their power from her.</p></div>'
            '<div class="callout families"><b class="h">Shiva and Shakti</b><p>A famous saying plays with the Sanskrit letters. Take the little “i” sound out of <span class="dev">शिव</span> (<i>Shiva</i>) and you get <span class="dev">शव</span> (<i>shava</i>), a lifeless body. '
            'Without Shakti, even Shiva could not move! That is why Shiva and Parvati are sometimes shown as one figure, half man and half woman: Ardhanarishvara.</p></div>'
            + srcline(MAHADEVI_SRC) + f'<div class="adi-grid">{forms}</div>'
            + deeper('<h4>Where her stories come from</h4><ul class="adi-src">'
                     '<li><b>Devi Mahatmya</b> (also called the <i>Durga Saptashati</i> or <i>Chandi Path</i>): 700 verses in chapters 81 to 93 of the Markandeya Purana. It tells how the Goddess, made from the radiance of all the gods, defeats Mahishasura and other demons. Families recite it during Navratri.</li>'
                     '<li><b>Devi Bhagavata Purana</b>: twelve books that praise the Goddess as the mother of all and the source of the whole universe.</li>'
                     '<li><b>Lalita Sahasranama</b>: a hymn of a thousand names of the Goddess, from the Brahmanda Purana.</li>'
                     '<li><b>Saundarya Lahari</b>: a much-loved hymn to the Goddess, traditionally said to be by the teacher Adi Shankaracharya.</li></ul>'
                     '<p>The Devi Mahatmya shows the Goddess as three great powers: <b>Mahakali</b>, <b>Mahalakshmi</b> and <b>Mahasaraswati</b>. Later traditions also honour ten “wisdom goddesses”, the <b>Mahavidyas</b>, beginning with Kali.</p>'
                     '<p>The story of <a href="{root}stories/sati-shakti-peethas/">Sati</a>, Shiva’s first wife, tells how pieces of her body fell to Earth in many places. These became the <b>Shakti Peethas</b>, the seats of the Goddess. Famous shrines of the Goddess include <a href="{root}holy-places/#vaishno">Vaishno Devi</a> in the hills of Jammu and Kamakhya in Assam.</p>'))

def build_page():
    cards = "".join(card(d) for d in DEITIES)
    toc = '<ul class="toc">' + "".join(f'<li><a href="#{d[0]}">{d[1]}</a></li>' for d in DEITIES) + '<li><a href="#avatars">Vishnu’s avatars</a></li><li><a href="#shiva-avatars">Shiva’s avatars</a></li><li><a href="#mahadevi">Mahadevi</a></li><li><a href="#when">Who to pray to</a></li></ul>'
    avatars = "".join(f'<div class="avatar"><span class="n">{n}</span><h4>{nm} <span class="dev">{dv}</span></h4><p class="form">{form}</p><p>{what}</p></div>' for n, nm, dv, form, what in AVATARS)
    when = [
        ("Starting something new: a puja, a journey, a new school year", "Ganesha", "ganesha"),
        ("Studying, exams, music or art", "Saraswati", "saraswati"),
        ("Diwali, a new home or a new business", "Lakshmi and Ganesha", "lakshmi"),
        ("Feeling scared or needing courage", "Hanuman", "hanuman"),
        ("Needing protection; Navratri", "Durga", "durga"),
        ("Mondays, and the month of Sawan", "Shiva", "shiva"),
        ("Tuesdays and Saturdays", "Hanuman", "hanuman"),
        ("Wanting to be a better person; doing the right thing", "Rama", "rama"),
        ("Feeling joyful, or needing wise guidance", "Krishna", "krishna"),
        ("Before bathing in a holy river", "Ganga Maa", "ganga"),
    ]
    rows = "".join(f'<tr><td>{s}</td><td><a href="{("#" + i) if i != "ganga" else root + "stories/ganga-to-earth/"}">{g}</a></td></tr>' for s, g, i in when)
    body = f'''<p class="intro">Hindus believe in one great reality, or supreme power, called <a href="{root}big-ideas/#brahman">Brahman</a>, worshipped in many forms. There are three principal gods, Brahma, Vishnu and Mahesh (Shiva), linked with creation, preservation and transformation. Many Hindus also believe in <a href="#mahadevi">Adi Shakti</a>, the supreme goddess power, and see her forms as the source of all energy. Here are some of the most popular gods and goddesses in Hinduism.</p>
{legend_strip()}
{toc}
{section("family-tree", "The family tree", tree())}
{section("meet", "Meet the gods and goddesses", cards)}
{section("avatars", "Vishnu's ten avatars", f'<div class="avatar-intro">{drawn("vishnu", "Vishnu, who comes to Earth as the avatars")}<p>An <b>avatar</b> is a form God takes when coming down to Earth. The Bhagavad Gita says Vishnu comes “whenever goodness grows weak” (<a href="{root}gita/#v4-7-8">Gita 4.7–8</a>). These ten are called the <b>Dashavatara</b>. They come in different <a href="{root}big-ideas/#yugas">yugas</a>, the great ages of time.</p></div>{srcline(AVATAR_SRC)}<div class="avatar-grid">{avatars}</div>' + deeper("<p>Some people notice that the order of the avatars looks a little like the story of life on Earth: first a fish in the water, then a turtle that lives in water and on land, then a land animal, a half-animal, a small human, and finally great human heroes. The old texts don't say this themselves, but it is a fun idea to discuss.</p><p>Lists of avatars differ: the Bhagavata Purana names over twenty. The list of ten is the best known.</p>"))}
{section("shiva-avatars", "Shiva's avatars", shiva_avatars_html())}
{section("mahadevi", "Mahadevi, the Great Goddess", adi_shakti_html())}
{section("when", "Who do we pray to, and when?", f'<div class="scroll-x"><table class="plain"><thead><tr><th>When</th><th>Many families pray to</th></tr></thead><tbody>{rows}</tbody></table></div>' + families("<p>This is a general guide, not a rule. Many families have a <i>kul devta</i> or <i>kul devi</i>, a family deity honoured for generations, and some pray mostly to one form of God for everything. Ask your family who your kul devta is.</p>"))}
{TRADITIONS_CALLOUT}
{tryit('<p>Ready to test yourself? Play <a href="{root}who-am-i/">Who Am I?</a> and guess each god or goddess from three clues.</p>', "Play the game")}'''
    return page("gods/", "Gods and Goddesses", M, body,
                lede="Fifteen forms of the divine, a family tree, the avatars of Vishnu and Shiva, and Mahadevi, the Great Goddess.",
                desc="Fifteen Hindu gods and goddesses for children, with a family tree, the avatars of Vishnu and Shiva, and Mahadevi, the Great Goddess.")

def build():
    return [build_page()]
