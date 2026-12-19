"""Stories: a library page and fifteen story pages."""
from traditions import srcbox, STORY_SRC
from lib import page, fig, deeper, tryit, families, teaches, section, esc, cast
import art

M = "Stories"
root = "{root}"

def P(*paras):
    return "".join(f"<p>{x}</p>" for x in paras)

# Each story: slug, title, short, age, img, img caption, body html, teaches, links [(label, href)], deeper html, source
STORIES = []

def add(**k):
    STORIES.append(k)

RAMAYANA_CHAPTERS = [
 ("Chapter 1: The prince who broke the bow", "ram1", "Rama lifts and breaks Shiva's mighty bow.", P(
  "Long ago, in the kingdom of Ayodhya on the banks of the river Sarayu, there lived a good king called <b>Dasharatha</b>. He had three queens and, after many years of praying, four sons: <b>Rama</b>, <b>Bharata</b>, and the twins <b>Lakshmana</b> and <b>Shatrughna</b>. Rama was the eldest. He was brave, gentle and always truthful, and everybody loved him.",
  "When Rama was still a young man, the sage <b>Vishvamitra</b> came to the palace. “Demons are spoiling our prayers in the forest,” he said. “Let Rama come and protect us.” Rama and Lakshmana went with him, defeated the demons, and learned the secrets of powerful weapons from the sage.",
  "On the way home, they visited the city of Mithila. King <b>Janaka</b> had a daughter, <b>Sita</b>, whom he had found as a baby in a ploughed field. He had made a promise: “Sita will marry the man who can string the great bow of Shiva.” Princes from everywhere had tried. Not one could even lift it.",
  "Rama stepped forward, bowed to his teacher, and lifted the bow as if it were a flower. As he pulled the string, the bow snapped in two with a crash like thunder! Sita placed a garland of flowers around Rama's neck, and there was a joyful wedding. Rama's three brothers married Sita's sister and cousins on the same day.")),
 ("Chapter 2: A promise and an exile", "ram2", "Rama, Sita and Lakshmana leave Ayodhya.", P(
  "King Dasharatha grew old and decided that Rama should become king. The whole city got ready to celebrate. But Queen <b>Kaikeyi</b>, the mother of Bharata, had a maid called <b>Manthara</b> who whispered jealous words to her: “If Rama is king, your son will be nothing!”",
  "Years before, Kaikeyi had saved Dasharatha's life in a battle, and he had promised her two wishes. Now she asked for them. “First, make my son Bharata king. Second, send Rama to live in the forest for fourteen years.”",
  "Dasharatha was heartbroken, but a promise is a promise. Rama did not argue or get angry. “Father, your word must be kept,” he said calmly. Sita refused to stay behind: “Where you go, I go.” Lakshmana came too, to protect them both.",
  "The people of Ayodhya wept as the three walked away. Soon after, Dasharatha died of a broken heart. When Bharata came home and found out what had happened, he was horrified. He rushed to the forest and begged Rama to come back. Rama gently refused, because he would keep his father's promise. So Bharata took Rama's sandals, placed them on the throne, and ruled for fourteen years only as Rama's helper, waiting for him to return.")),
 ("Chapter 3: The golden deer", "ram3", "Ravana carries Sita away, and the brave bird Jatayu tries to stop him.", P(
  "Rama, Sita and Lakshmana built a little hut in the forest of Panchavati and lived happily and simply for many years.",
  "Far away, on the island of <b>Lanka</b>, lived <b>Ravana</b>, a powerful demon king with ten heads. He was clever and very learned, but also proud and greedy. He heard about Sita's beauty and decided to steal her.",
  "Ravana sent a demon called Maricha, disguised as a beautiful golden deer, to play near the hut. “Oh, I would love that deer!” said Sita. Rama chased it deep into the forest and shot it with an arrow. As it fell, the demon cried out in Rama's voice, “Help, Lakshmana!” Sita begged Lakshmana to go. Before leaving, he drew a protective line on the ground around the hut. “Please don't step outside this line,” he said.",
  "Then Ravana came, dressed as a holy man, asking for food. Sita stepped over the line to give it to him. At once Ravana grabbed her and flew away in his magic chariot. The brave old vulture <b>Jatayu</b> fought Ravana to save Sita, but he was badly wounded. Before he died, he told Rama which way Ravana had gone. As she was carried over the hills, Sita dropped her jewellery, piece by piece, to leave a trail.")),
 ("Chapter 4: New friends", "ram4", "Rama and Lakshmana arrive at Lake Pampa, where Hanuman finds them.", P(
  "Rama and Lakshmana searched the forests for Sita. On their way they met <b>Shabari</b>, an old woman who had waited all her life to meet Rama. She offered him wild berries, tasting each one first so that she gave him only the sweetest. Rama ate them happily, because they were given with so much love.",
  "Near Lake Pampa they met <b>Hanuman</b>, a wise and mighty monkey, the son of the wind god. The moment Hanuman saw Rama, he knew he would serve him for ever. Hanuman took them to <b>Sugriva</b>, the king of the monkeys, who had been thrown out of his kingdom by his brother. Rama helped Sugriva win back his throne, and Sugriva promised to help find Sita.",
  "Sugriva sent monkeys in every direction. The group that went south met Jatayu's brother, <b>Sampati</b>, who had sharp eyes. “I can see her,” he said. “Sita is in Lanka, across the ocean.” But the ocean was huge. Who could cross it?")),
 ("Chapter 5: Hanuman's great leap", "ram5", "Hanuman leaps across the ocean to Lanka.", P(
  "The monkeys sat on the beach, worried. Then old <b>Jambavan</b>, the wise bear, turned to Hanuman. “You have forgotten how strong you are. You can do this!” Hanuman remembered his power. He grew as tall as a mountain, took a deep breath and, with Rama's name on his lips, leapt across the sea.",
  "In Lanka he made himself as small as a cat and searched the golden city. At last he found Sita in a garden of Ashoka trees, sad but brave, refusing every one of Ravana's threats. Hanuman gave her Rama's ring so she would know he was a friend. “Rama is coming,” he promised.",
  "Then Hanuman let himself be caught so he could meet Ravana and warn him: “Return Sita, or Rama will come.” Ravana laughed and ordered his men to set Hanuman's tail on fire. But Hanuman grew his tail longer and longer, broke free, and leapt from roof to roof, setting Lanka ablaze. Then he dipped his tail in the sea and flew back to Rama with the good news.")),
 ("Chapter 6: The battle of Lanka", "ram6", "Rama's army of monkeys and bears battles Ravana's army at Lanka.", P(
  "Rama's army of monkeys and bears marched to the edge of the sea. They wrote Rama's name on stones, and the stones floated! Working together, they built a bridge all the way to Lanka.",
  "Ravana's own brother, <b>Vibhishana</b>, was a good man. He told Ravana to return Sita, but Ravana would not listen, so Vibhishana left and joined Rama.",
  "A great battle began. In one fight Lakshmana was struck down by a magic weapon. Only a herb from a faraway Himalayan mountain could save him before sunrise. Hanuman flew there, but he couldn't tell which plant was the right one, so he lifted the <b>whole mountain</b> and carried it back! Lakshmana was healed.",
  "Ravana's giant brother <b>Kumbhakarna</b>, who slept for six months at a time, was woken up to fight, and he too was defeated. Finally Rama faced Ravana himself. Each time Rama cut off one of Ravana's heads, another grew back. At last, on the advice of Vibhishana, Rama fired a single sacred arrow that defeated Ravana for ever. Good had won over evil. That victory is celebrated every year at <a href=\"{root}festivals/#navratri\">Dussehra</a>.")),
 ("Chapter 7: The return to Ayodhya", "ram7", "Bharata welcomes Rama, Sita, Lakshmana and Hanuman home to Ayodhya.", P(
  "Rama made Vibhishana the new king of Lanka. Then Rama, Sita, Lakshmana and Hanuman flew home to Ayodhya in a wonderful flying chariot called the <b>Pushpaka Vimana</b>.",
  "The fourteen years were over. Bharata ran to meet them and gave Rama back his sandals and his kingdom. It was a dark, moonless night, so the people of Ayodhya lit rows and rows of little clay lamps along every street and rooftop to welcome their prince home. Hindus believe that is how <a href=\"{root}festivals/#diwali\">Diwali</a> began.",
  "Rama was crowned king, with Sita beside him. He ruled so fairly and kindly that people still use the words <b>Ram Rajya</b>, “Rama's rule”, to describe a perfect, happy kingdom.")),
]

CH_CAST = {1: ['rama', 'sita'], 2: ['rama', 'sita'], 3: ['sita'], 4: ['rama', 'hanuman'], 5: ['hanuman', 'sita'], 6: ['rama', 'hanuman'], 7: ['rama', 'sita', 'hanuman']}

def ramayana_body():
    chapters = []
    for i, (title, img, cap, text) in enumerate(RAMAYANA_CHAPTERS, 1):
        chapters.append(f'<section class="chapter" id="ch{i}"><h2>{title}</h2><div class="clearfix"><div class="float-fig">{cast(CH_CAST[i])}</div>{text}</div></section>')
    toc = '<ul class="toc">' + "".join(f'<li><a href="#ch{i}">{t.split(": ")[0]}</a></li>' for i, (t, *_ ) in enumerate(RAMAYANA_CHAPTERS, 1)) + '</ul>'
    return toc + "".join(chapters)

add(slug="ramayana", title="The Ramayana", dev="रामायण", short="The great story of Rama, Sita, Lakshmana and Hanuman, told in seven chapters.", age="6+",
    img=None, cap="", body=ramayana_body(),
    teaches=["Keep your promises, even when it is hard (Rama and Dasharatha).", "Loyalty and love can face any danger (Sita, Lakshmana, Bharata, Hanuman).", "Believe in yourself: you may be stronger than you think (Hanuman's leap).", "Pride and greed lead to a fall (Ravana)."],
    links=[("Diwali", "{root}festivals/#diwali"), ("Dussehra", "{root}festivals/#navratri"), ("Rama Navami", "{root}festivals/#ramnavami"), ("Ayodhya", "{root}holy-places/#ayodhya"), ("Meet Rama", "{root}gods/#rama"), ("Meet Hanuman", "{root}gods/#hanuman")],
    deep=P("The Ramayana was first composed in Sanskrit by the poet <b>Valmiki</b>, in seven books called <i>kandas</i>: Bala, Ayodhya, Aranya, Kishkindha, Sundara, Yuddha (Lanka) and Uttara. Our seven chapters follow them roughly.",
           "In North India the most loved version is the <b>Ramcharitmanas</b> by Tulsidas (1500s), written in Awadhi. Some details differ between versions. For example, the famous “Lakshman Rekha”, the line Lakshmana draws around the hut, appears in later retellings rather than in Valmiki's text. There are hundreds of Ramayanas across Asia, from the Tamil <i>Kamba Ramayanam</i> to the Thai <i>Ramakien</i>.",
           "Something to think about: Rama is praised for keeping his father's promise, yet that promise caused a lot of pain. When should a promise be kept no matter what?"),
    source="Valmiki Ramayana; Ramcharitmanas of Tulsidas")

add(slug="hanuman-sun", title="Baby Hanuman and the sun", dev="बाल हनुमान", short="A hungry baby, a golden “mango” in the sky, and how Hanuman got his name.", age="6+",
    img="", cap="",
    body=P("Long ago, in the forests of Kishkindha, the monkey queen <b>Anjana</b> and her husband <b>Kesari</b> had a baby boy. He was blessed by <b>Vayu</b>, the wind god, and from the very start he was bursting with energy. He could climb any tree and leap from branch to branch faster than the wind.",
           "One morning the baby woke up very hungry. His mother had gone to gather fruit. He looked around and saw, rising over the hills, something round, glowing and orange. “A ripe mango!” he thought. “The biggest, juiciest mango in the whole world!”",
           "So the baby crouched down and <b>jumped</b>. Up, up, up he flew, higher than the birds and higher than the clouds, racing towards the sun. The sun should have burned him, but <b>Surya</b>, the sun god, saw that this was only a playful child and cooled his rays. The baby reached the sun, opened his mouth wide, and <b>swallowed it!</b> At once the whole world went dark. Birds stopped singing, and people everywhere looked up in fright.",
           "That day the shadow-demon <b>Rahu</b> had been planning to swallow the sun himself, in an eclipse. When he found a baby monkey had got there first, he rushed off to complain to <b>Indra</b>, king of the gods. Indra rode out on his white elephant, <b>Airavata</b>. The baby saw the elephant and thought, “Another fruit!” To stop him, Indra threw his thunderbolt, the <b>vajra</b>. It struck the baby on the jaw. Out popped the sun, light filled the world again, and the baby tumbled all the way down to Earth.",
           "The Sanskrit word for jaw is <i>hanu</i>, and from that day he was called <b>Hanuman</b>: “the one with the mighty jaw”.",
           "When Vayu saw his little son lying still, he was heartbroken and angry. He gathered up all the air in the world and hid in a cave with the child. Without the wind, nobody could breathe! The gods hurried to the cave. <b>Brahma</b> gently touched the baby, and he woke up, as good as new. Then every god gave Hanuman a gift. Indra made his body as strong as the thunderbolt. Brahma promised that no weapon would ever hurt him. Agni and Varuna kept him safe from fire and water, and Surya promised to be his teacher. Vayu smiled, and the air flowed again.",
           "But little Hanuman grew up very naughty. He used his powers to tease the sages in the forest, tugging their beards and knocking over their water pots. At last the sages said, “You will forget how strong you are, until someone reminds you at the right time.” And he did forget, until the day, many years later, when old Jambavan reminded him on the beach, and he leapt across the ocean to find Sita (<a href=\"{root}stories/ramayana/#ch5\">Ramayana, chapter 5</a>)."),
    teaches=["Being curious and brave is wonderful, but think before you leap!", "Great strength should be used to help others, never to tease them.", "Sometimes we forget how much we can do. A friend who believes in us can help us remember."],
    links=[("Meet Hanuman", "{root}gods/#hanuman"), ("Hanuman's great leap", "{root}stories/ramayana/#ch5"), ("Hanuman Jayanti", "{root}festivals/#hanuman"), ("Hanuman Chalisa", "{root}daily-puja/#chalisa")],
    deep=P("This story is told in the <b>Valmiki Ramayana</b>. Jambavan tells it to Hanuman on the beach to remind him of his powers, and the sage Agastya tells it again to Rama in the last book, the Uttara Kanda.",
           "The <b>Hanuman Chalisa</b> remembers it too: <span class=\"dev\">जुग सहस्र जोजन पर भानू। लील्यो ताहि मधुर फल जानू॥</span> (<i>juga sahasra jojana para bhānū, līlyo tāhi madhura phala jānū</i>): “The sun was thousands of miles away, yet you swallowed it, thinking it was a sweet fruit.”",
           "Surya kept his promise and became Hanuman's teacher. Because the sun can never stop moving across the sky, Hanuman flew backwards in front of him all day long, always facing his guru, and learned the Vedas and every kind of knowledge. That is why Hanuman is honoured as wise as well as strong."),
    source="Valmiki Ramayana (Kishkindha and Uttara Kandas); Hanuman Chalisa")

add(slug="krishna-vrindavan", title="Krishna in Vrindavan", dev="वृन्दावन", short="The butter thief, the serpent in the river, the mountain held up on one finger, and the return to Mathura.", age="6+",
    img="govardhan", cap="Krishna lifts Mount Govardhan to shelter the people of Vrindavan.",
    body=P("In the city of Mathura there lived a cruel king called <b>Kamsa</b>. A voice from the sky had warned him: “The eighth son of your sister Devaki will defeat you.” So Kamsa locked Devaki and her husband <b>Vasudeva</b> in prison.",
           "On a stormy night, at midnight, their eighth child was born: baby <b>Krishna</b>. At once the prison doors swung open and the guards fell asleep. Vasudeva put the baby in a basket on his head and carried him across the flooded river Yamuna. The great serpent Shesha spread his hoods like an umbrella over them. Vasudeva left Krishna safely in the village of Gokul with kind <b>Yashoda</b> and <b>Nanda</b>, who raised him as their own son. That midnight birth is celebrated every year at <a href=\"{root}festivals/#janmashtami\">Janmashtami</a>.",
           "Little Krishna was the naughtiest, most lovable child in the village. He adored butter. The village women hung their pots of butter high from the ceiling, so Krishna and his friends made human towers to reach them, and shared the butter with the monkeys! They called him <b>Makhan Chor</b>, the butter thief. Once, when Yashoda looked into his mouth to see if he had been eating mud, she saw the whole universe inside, with stars, planets and oceans, and realised her little boy was God.",
           "When the family moved to <b>Vrindavan</b>, Krishna looked after the cows and played his flute so sweetly that cows, birds and people all stopped to listen. One day, a poisonous many-headed serpent called <b>Kaliya</b> poisoned the river Yamuna. Krishna jumped into the water, climbed onto Kaliya's heads and danced on them until the serpent gave up. Krishna let Kaliya go, on one condition: he must leave the river and never harm anyone again.",
           "Every year the villagers held a big festival for <b>Indra</b>, the god of rain. Krishna said, “Why not thank Govardhan hill instead? It gives our cows grass and gives us water.” The villagers agreed. Indra was furious and sent a terrible storm. Rain poured down for seven days. Then little Krishna lifted the whole of <b>Govardhan hill</b> on his little finger, like an umbrella, and everyone, with all their cows, sheltered underneath until the storm stopped. Indra came and bowed to Krishna. Families still celebrate <a href=\"{root}festivals/#diwali\">Govardhan Puja</a> the day after Diwali.",
           "All this time Krishna had a big brother by his side, <b>Balarama</b> (Balram). He was Vasudeva's son too, born to his other wife <b>Rohini</b>, who lived safely in Gokul. Balarama was enormously strong and always ready to protect his little brother. Back in Mathura, Kamsa never stopped worrying. He sent demon after demon to Vrindavan to find the boy he feared, but Krishna and Balarama defeated every one.",
           "At last Kamsa made a cunning plan. He invited the two brothers to a grand festival in Mathura, with a wrestling contest, meaning to trap them there. Krishna and Balarama said a tearful goodbye to Yashoda and their friends, and set off with Nanda. In Mathura, Krishna picked up the giant festival bow that no one could bend, and it snapped in two with a crack like thunder. At the gate of the arena, Kamsa had a huge, angry elephant waiting for them, but the brothers stopped it. Inside, Kamsa's champion wrestlers, <b>Chanura</b> and <b>Mushtika</b>, stepped forward. They were as big as hills, but Krishna beat Chanura and Balarama beat Mushtika, while the whole crowd cheered.",
           "Kamsa leapt up from his throne, shaking with fear and anger, and shouted to his guards to seize the boys. In one bound, Krishna was up on the royal platform. He pulled Kamsa down into the arena and defeated him, just as the voice from the sky had said. Then the brothers ran to the prison and threw open the doors. <b>Devaki</b> and <b>Vasudeva</b> were free at last, and they hugged the sons they had missed for so many years. Kamsa had locked up his own father too, the good old king <b>Ugrasena</b>, so Krishna set him free and made him king of Mathura again.",
           "Krishna did not forget the family who had raised him. He sent Nanda home to Vrindavan with loving messages for Yashoda and promised to remember them always. So Krishna had two mothers who loved him: <b>Devaki</b>, who gave birth to him, and <b>Yashoda</b>, who brought him up."),
    teaches=["God is close, loving and even playful, like a friend or a child.", "Be grateful to nature, which looks after us (Govardhan).", "Courage can be gentle: Krishna defeated Kaliya but let him live.", "Cruelty cannot win for ever: Kamsa's fear could not stop what was right.", "A family is made by love: Krishna had two mothers, Devaki and Yashoda."],
    links=[("Janmashtami", "{root}festivals/#janmashtami"), ("Govardhan Puja", "{root}festivals/#diwali"), ("Mathura and Vrindavan", "{root}holy-places/#vrindavan"), ("Meet Krishna", "{root}gods/#krishna")],
    deep=P("These stories come from the <b>Bhagavata Purana</b>, especially its tenth book. Krishna's childhood games are called <b>leela</b>, divine play. Notice how the Govardhan story moves worship from a distant sky god to the hill, the cows and the land that feed the village. Some people see it as one of the earliest stories about caring for the environment.",
           "After Mathura, Krishna and Balarama went to study with the sage <b>Sandipani</b> at his ashram in Ujjain. Later Krishna became the king of <a href=\"{root}holy-places/#dwarka\">Dwarka</a> and the friend and guide of the Pandavas in the <a href=\"{root}stories/mahabharata/\">Mahabharata</a>. Many people see Balarama as Shesha, the serpent who sheltered baby Krishna on that stormy night, born as his brother to stay by his side."),
    source="Bhagavata Purana, book 10")

def mahabharata_body():
    from mb_chapters import MB_CHAPTERS, MB_CAST
    chapters = []
    for i, (title, text) in enumerate(MB_CHAPTERS, 1):
        chapters.append(f'<section class="chapter" id="ch{i}"><h2>{title}</h2><div class="clearfix"><div class="float-fig">{cast(MB_CAST[i])}</div>{text}</div></section>')
    toc = '<ul class="toc">' + "".join(f'<li><a href="#ch{i}">{t.split(": ")[0]}</a></li>' for i, (t, _) in enumerate(MB_CHAPTERS, 1)) + '</ul>'
    return toc + "".join(chapters)

add(slug="mahabharata", title="The Mahabharata", dev="महाभारत", short="Two families of cousins, a game of dice, and the battle where Krishna spoke the Gita, told in eight chapters.", age="8+",
    img=None, cap="", body=mahabharata_body(),
    teaches=["Jealousy and greed can destroy a family (Duryodhana).", "Focus and practice bring success (Arjuna and the bird's eye).", "Stand by your friends, but stand for what is right (Karna).",
             "Never abandon someone who trusts you (Yudhishthira and the dog).", "When you face a hard choice, ask what is right, not what is easy (the Gita)."],
    links=[("Bhagavad Gita", "{root}gita/"), ("Kurukshetra", "{root}holy-places/#kurukshetra"), ("Meet Krishna", "{root}gods/#krishna"), ("Meet Hanuman", "{root}gods/#hanuman"), ("Values: giving (Karna)", "{root}values/#daan")],
    deep=P("The Mahabharata is said to have been composed by the sage <b>Vyasa</b>, with Ganesha as his scribe. It is one of the longest poems in the world, with about 100,000 verses in 18 books, called <i>parvas</i>; our eight chapters follow them roughly. It also contains many smaller stories, including the tale of Savitri, the princess who out-talked the god of death, and the Bhagavad Gita itself.",
           "The Mahabharata does not have simple heroes and villains. Good people make mistakes: Yudhishthira gambles away his family, and the Pandavas win some fights by bending the rules. The great warrior <b>Karna</b>, who fought for the Kauravas, was generous and brave but trapped by loyalty. People still argue about who was right, which is part of the epic's power. A well-known saying claims, “Whatever is here may be found elsewhere; what is not here is nowhere.”"),
    source="Mahabharata of Vyasa")

add(slug="prahlad-holika", title="Prahlad and Holika", dev="प्रह्लाद", short="A brave boy, a jealous king and the bonfire of Holi.", age="6+",
    img="holika", cap="A Holika Dahan bonfire on the night before Holi.",
    body=P("There was once a demon king called <b>Hiranyakashipu</b>. He prayed for years until Brahma gave him a special blessing: he could not be killed by a human or an animal, by day or by night, inside or outside, on the earth or in the sky, by any weapon. Hiranyakashipu thought he could never be defeated. He ordered everyone to worship him instead of the gods.",
           "But his own son, little <b>Prahlad</b>, loved Lord Vishnu with all his heart. Every day he sang Vishnu's name. His father begged, scolded and threatened him, but Prahlad calmly said, “Vishnu is everywhere, Father. I cannot stop loving him.”",
           "The furious king tried to harm Prahlad in many ways, but each time the boy was protected. Then Hiranyakashipu turned to his sister <b>Holika</b>, who had a magic shawl that stopped fire from burning her. “Sit in a bonfire with Prahlad on your lap,” he said. “You will be safe, and he will burn.”",
           "Holika sat in the flames, holding Prahlad. Prahlad closed his eyes and repeated Vishnu's name. The wind blew, and the magic shawl flew off Holika and wrapped itself around Prahlad! Holika was burned, and Prahlad walked out of the fire without a single burn. On the night before <a href=\"{root}festivals/#holi\">Holi</a>, people light bonfires called <b>Holika Dahan</b> to remember how goodness was protected.",
           "Hiranyakashipu was beside himself. “You say your Vishnu is everywhere,” he roared. “Is he in this pillar?” “Yes,” said Prahlad. The king struck the pillar with his mace. With a mighty roar, it cracked open, and out came <b>Narasimha</b>, half man and half lion. It was twilight, neither day nor night. Narasimha sat on the doorstep, neither inside nor outside, placed the king on his lap, neither on the earth nor in the sky, and defeated him with his claws, not with a weapon. Every part of the blessing had been kept, and yet evil was stopped. Narasimha grew calm when Prahlad sang to him, and Prahlad became a wise and kind king."),
    teaches=["Faith and courage can be stronger than power and threats.", "Nobody can trick their way out of the results of their actions.", "Even a child can stand up for what is right."],
    links=[("Holi", "{root}festivals/#holi"), ("Vishnu's avatars", "{root}gods/#avatars")],
    deep=P("This story appears in the <b>Bhagavata Purana</b> and the Vishnu Purana. Narasimha is Vishnu's fourth avatar. The clever way each condition of the blessing is met shows a big idea: no amount of power can protect someone who uses it to hurt others.",
           "Prahlad is honoured as one of the greatest <b>bhaktas</b> (devotees). Notice that he never fights back with anger. His only weapon is his calm faith."),
    source="Bhagavata Purana, book 7; Vishnu Purana; Holika: later popular tradition")

add(slug="durga-mahishasura", title="Durga and the buffalo demon", dev="महिषासुरमर्दिनी", short="Nine nights of battle and the victory celebrated at Navratri.", age="6+",
    img="durgabattle", cap="Durga rides into battle against the demons.",
    body=P("There was once a demon called <b>Mahishasura</b>, who could change his shape and often looked like a huge buffalo. He prayed until Brahma granted him a wish. “Let no man or god be able to defeat me,” he asked. He never thought a woman could be a danger to him.",
           "Feeling unbeatable, Mahishasura attacked heaven and drove the gods out. They went to Brahma, Vishnu and Shiva for help. The three great gods became so angry at the demon's cruelty that a dazzling light shot out of them. The light from all the other gods joined it, and from that great blaze a goddess appeared, shining like a thousand suns. She was <b>Durga</b>.",
           "Each god gave her a gift. Shiva gave her a trident, Vishnu a discus, Indra a thunderbolt, Agni a spear, and the mountain Himavan gave her a mighty lion to ride. With a weapon in each of her many hands, Durga rode out to face Mahishasura.",
           "The battle lasted nine days and nine nights. Mahishasura sent army after army, and Durga defeated them all. Then he fought her himself, changing shape again and again: a buffalo, a lion, an elephant, a warrior. At last, as he was turning from a buffalo back into a demon, Durga caught him with her trident and defeated him for ever. The gods showered her with flowers, and the world was safe again.",
           "That is why the festival of <a href=\"{root}festivals/#navratri\">Navratri</a> lasts nine nights, and why on the tenth day, <b>Vijayadashami</b>, people celebrate the victory of good over evil."),
    teaches=["Good people working together are stronger than any bully.", "Never underestimate someone because of who they are.", "Courage and calm go together: Durga is fierce in battle but peaceful in her face."],
    links=[("Navratri and Dussehra", "{root}festivals/#navratri"), ("Meet Durga", "{root}gods/#durga"), ("Meet Kali", "{root}gods/#kali"), ("Vaishno Devi", "{root}holy-places/#vaishno")],
    deep=P("This story is told in the <b>Devi Mahatmya</b>, a set of 700 verses in the Markandeya Purana, also called the <i>Durga Saptashati</i>. Many families recite it during Navratri. In later chapters the Goddess defeats other demons, and the fierce goddess <a href=\"{root}gods/#kali\">Kali</a> springs from her forehead to help.",
           "Many people read the demons as our inner enemies: Mahishasura's shape-changing is like anger, pride or laziness, which keep coming back in new forms. Durga's victory shows that they can be beaten."),
    source="Devi Mahatmya (Markandeya Purana)")

add(slug="kali-raktabija", title="Kali and the demon Raktabija", dev="काली और रक्तबीज", short="How fierce, loving Kali Maa saved the world from a demon who kept multiplying.", age="8+",
    img=None, cap="",
    body=P("Long ago, two proud demon brothers, <b>Shumbha</b> and <b>Nishumbha</b>, conquered the heavens and chased the gods out of their homes. The gods went up into the Himalayas and prayed to the Goddess. She appeared, shining with light and riding a lion: the Goddess <b>Durga</b>.",
           "Shumbha sent two of his generals, <b>Chanda</b> and <b>Munda</b>, with a huge army to capture her. When the Goddess saw them coming, her face grew dark with anger, and from her forehead sprang a fierce new goddess: <b>Kali</b>, dark as a rain cloud, with wild hair, a red tongue and a sword in her hand. With a mighty roar, Kali swept through the army and defeated Chanda and Munda. That is why she is also called <b>Chamunda</b>.",
           "Then came the most dangerous demon of all, <b>Raktabija</b>. His name means “blood-seed”, because he had a strange and terrible power: every drop of his blood that touched the ground grew into another Raktabija! Each time the goddesses struck him, more demons sprang up, until the battlefield was crowded with thousands of Raktabijas.",
           "Kali knew what to do. She opened her mouth wide, stretched out her long tongue, and caught every single drop before it could touch the earth. No new demons could grow. Soon Raktabija had no copies left, and the Goddess defeated him. Shumbha and Nishumbha were defeated too, and the gods could finally go home.",
           "Kali was so happy with her victory that she began to dance. Her dance was so wild that the whole world shook, and everyone feared it would break apart. So <b>Shiva</b>, her husband, quietly lay down in her path. When her foot touched him, Kali stopped and looked down. In many tellings, she stuck out her tongue in surprise, and her fierce dance became calm. That is why so many pictures show Kali standing on Shiva, with her tongue out."),
    teaches=["Some problems keep growing until you stop them at the root (Raktabija).", "Fierce love protects: Kali is terrifying to evil, but a loving mother to her children.", "Even great power needs calm and balance (Kali and Shiva)."],
    links=[("Meet Kali", "{root}gods/#kali"), ("Mahadevi, the Great Goddess", "{root}gods/#mahadevi"), ("Durga and Mahishasura", "{root}stories/durga-mahishasura/"), ("Navratri", "{root}festivals/#navratri"), ("Diwali", "{root}festivals/#diwali")],
    deep=P("The battle with Chanda, Munda and Raktabija is told in chapters 7 and 8 of the <b>Devi Mahatmya</b>, part of the Markandeya Purana, which families recite during <a href=\"{root}festivals/#navratri\">Navratri</a>. In it, the Goddess is helped by the <b>Matrikas</b>, seven “mother” goddesses who are the powers of the gods.",
           "The picture of Kali standing on Shiva comes from later traditions, especially in Bengal, where <b>Kali Puja</b> is celebrated on the night of Diwali. Devotees call her <b>Ma</b>, “Mother”. She looks frightening to evil, but to those who love her she is the most caring mother of all. Her dark colour is often explained as the endless night sky, from which everything comes, and her name is linked to <i>kala</i>, time, which nothing can escape."),
    source="Devi Mahatmya (Markandeya Purana), chapters 7–8; Bengali tradition")

add(slug="ganesha-birth", title="How Ganesha got his elephant head", dev="गणेश", short="A loyal guard at the door, an angry father and a brand-new head.", age="6+",
    img="parvati", cap="Parvati with baby Ganesha, painted by Abanindranath Tagore.",
    body=P("One day on Mount Kailash, the goddess <b>Parvati</b> wanted to have a bath in peace, but there was no one to guard the door. So she took some turmeric paste, shaped it into a boy, and breathed life into him. “You are my son,” she said. “Guard this door and don't let anyone in.”",
           "The boy stood at the door, proud and serious. Soon a tall figure with matted hair and a trident came striding up. It was <b>Shiva</b>, Parvati's husband, returning home after a long time away. He had never seen the boy before.",
           "“Stop!” said the boy. “My mother says no one may enter.” “This is my home,” said Shiva. “Let me pass.” The boy would not move. Shiva's helpers tried to push past, and the boy fought them all off. At last, in a flash of anger, Shiva struck the boy with his trident, and the boy fell.",
           "Parvati rushed out and saw what had happened. Her sadness and anger shook the whole universe. Shiva realised his terrible mistake. “I will bring him back to life,” he promised. He sent his helpers north with an order: “Bring back the head of the first living creature you find.”",
           "The first creature they found was a wise old elephant. They brought back its head, and Shiva placed it on the boy and brought him back to life. Then Shiva hugged him and said, “From today you are my son too. You will be <b>Ganesha</b>, leader of all my followers, and you will be worshipped first, before any other god, at the start of everything.”",
           "Parvati smiled again, and that is why every puja, wedding and new beginning starts with a prayer to Ganesha."),
    teaches=["Loyalty and doing your duty are honoured.", "Anger can make even great people make mistakes, so say sorry and put things right.", "What makes someone special is not how they look."],
    links=[("Ganesh Chaturthi", "{root}festivals/#ganesh"), ("Meet Ganesha", "{root}gods/#ganesha"), ("Meet Parvati", "{root}gods/#parvati")],
    deep=P("This version comes from the <b>Shiva Purana</b>. Other Puranas tell Ganesha's birth differently. In the Brahma Vaivarta Purana, for example, his head is lost when the planet Shani looks at him. Having several versions is very normal in Hindu storytelling.",
           "The story explains why Ganesha is called <b>Vighnaharta</b> (remover of obstacles) and <b>Pratham Pujya</b> (the one worshipped first)."),
    source="Shiva Purana")

add(slug="ganesha-race", title="The race around the world", dev="गणेश-कार्तिकेय", short="A peacock, a mouse and the cleverest answer ever.", age="6+",
    img="holyfamily", cap="Shiva and Parvati with Ganesha and Kartikeya.",
    body=P("One day the sage <b>Narada</b> brought a special mango to Mount Kailash. It was a fruit of wisdom, and only one person could eat it. Shiva and Parvati's two sons, <b>Ganesha</b> and <b>Kartikeya</b>, both wanted it.",
           "“Let's have a race,” said Shiva. “Whoever goes around the whole world three times and comes back first wins the mango.”",
           "Kartikeya grinned. He was fast and strong, and he rode a swift peacock. He leapt onto it and shot off into the sky before anyone could say “go”.",
           "Ganesha looked at his own vehicle, a tiny mouse, and thought hard. Then he stood up, folded his hands, and walked slowly around his mother and father, once, twice, three times. He bowed and said, “I've finished.”",
           "“But you haven't gone anywhere!” laughed Shiva. Ganesha smiled. “You and Mother are my whole world. Going around you is the same as going around the world.”",
           "Shiva and Parvati were delighted with his wisdom and gave him the mango. When Kartikeya landed, tired and dusty, and found the race was over, he was very upset. In the version told in South India, he went off to live on a hill in the south, where he is worshipped as Murugan."),
    teaches=["Thinking cleverly can beat being the fastest.", "Our parents are a world to us; honour them.", "It's not always the obvious answer that is right."],
    links=[("Meet Ganesha", "{root}gods/#ganesha"), ("Values: respect", "{root}values/#respect")],
    deep=P("This is one of the most popular children's stories about Ganesha, and it is told in many forms. Some versions make the prize a mango, others a fruit of knowledge, and some say the winner would be honoured first in every puja.",
           "Kartikeya, also called Skanda or Murugan, is especially loved in Tamil Nadu. His temple at Palani, on a hill, is linked to this very story."),
    source="Popular tradition, especially in Tamil Nadu; a related version in the Shiva Purana")

add(slug="ganga-to-earth", title="How Ganga came to Earth", dev="गंगावतरण", short="A king's long prayer, a river from heaven and Shiva's tangled hair.", age="6+",
    img="gangadescent", cap="Ganga falls from heaven into Shiva's hair.",
    body=P("Long ago, a king called <b>Sagara</b> had sixty thousand sons. During a great ceremony they angered a powerful sage named Kapila, who turned them all to ashes with one look. Their souls could not find peace. Only the holy river <b>Ganga</b>, who flowed in heaven, could wash their ashes and set them free.",
           "Generations passed. Then a king called <b>Bhagiratha</b> decided he would bring Ganga down to Earth, whatever it took. He gave up his palace and prayed in the Himalayas for years and years. At last Ganga agreed to come.",
           "But there was a problem. Ganga was so powerful that if she fell from heaven all at once, she would smash the Earth to pieces. Bhagiratha prayed again, this time to <b>Shiva</b>. Shiva agreed to help. He stood on a Himalayan peak and spread out his long, tangled hair.",
           "Ganga came rushing down from heaven with a roar, but she fell straight into Shiva's hair and got lost in its tangles! Shiva then let her out gently, in small streams. Ganga flowed out of the mountains, with Bhagiratha leading the way in his chariot, all the way across the plains to the ashes of his ancestors. She washed over them, and at last they were free.",
           "That is why one of Ganga's names is <b>Bhagirathi</b>, and why a huge effort is still called a “Bhagirath prayatna”, a Bhagiratha effort."),
    teaches=["Never give up on something good, even if it takes a long time.", "Great power needs to be handled carefully (Shiva taming Ganga).", "Care for those who came before us, and for those who come after."],
    links=[("Meet Shiva", "{root}gods/#shiva"), ("Haridwar", "{root}holy-places/#haridwar"), ("Varanasi", "{root}holy-places/#varanasi")],
    deep=P("The story is told in the <b>Valmiki Ramayana</b> (Bala Kanda), where the sage Vishvamitra tells it to young Rama, and in several Puranas. The festival of <b>Ganga Dussehra</b> celebrates the day Ganga is said to have come down.",
           "Geography fits the story beautifully: the river really does begin as melting ice high in the Himalayas, then splits into many streams before joining together. One of its two main headstreams is still called the Bhagirathi."),
    source="Valmiki Ramayana, Bala Kanda; Bhagavata Purana")

add(slug="churning-ocean", title="The churning of the ocean", dev="समुद्र मंथन", short="Gods and demons, a mountain, a serpent and a pot of nectar.", age="6+",
    img="manthan", cap="The gods and demons churn the ocean of milk.",
    body=P("Once, the gods lost their strength and the demons, called <b>asuras</b>, grew powerful. The gods asked Vishnu what to do. “Churn the great ocean of milk,” said Vishnu. “Deep inside is <b>amrit</b>, the nectar that keeps you strong for ever. But you will need the asuras' help to churn it.”",
           "So the gods and the asuras agreed to work together. They used the huge mountain <b>Mandara</b> as a churning stick and the giant serpent <b>Vasuki</b> as the rope. The asuras held the serpent's head, the gods held its tail, and they pulled back and forth. But the mountain began to sink into the ocean! So Vishnu turned into a giant turtle, <b>Kurma</b>, and held the mountain up on his back.",
           "As they churned, wonderful things came out of the ocean: the wish-granting cow, a magical tree, a white elephant, the moon, and the goddess <b>Lakshmi</b>, seated on a lotus, who chose Vishnu as her husband.",
           "But then something terrible came up: <b>halahala</b>, a poison so strong it could destroy the world. Everyone panicked. <b>Shiva</b> calmly scooped it up and drank it. Parvati quickly held his throat so that the poison could not go down, and it stayed there, turning his throat blue. That is why Shiva is called <b>Neelkanth</b>, the blue-throated one.",
           "At last the doctor of the gods, <b>Dhanvantari</b>, rose up holding a pot of amrit. The asuras grabbed it and ran! So Vishnu turned into <b>Mohini</b>, an enchanting woman, and offered to share the nectar fairly. While the asuras watched her dance, she gave all the amrit to the gods, who became strong again.",
           "As the pot was carried away, a few drops of amrit are said to have fallen at four places on Earth: <b>Prayagraj</b>, <b>Haridwar</b>, <b>Ujjain</b> and <b>Nashik</b>. That is where the giant <a href=\"{root}holy-places/#prayagraj\">Kumbh Mela</a> festival is held."),
    teaches=["Great things need teamwork and patience.", "Good and difficult things come together in life: be ready for both.", "Sometimes being a hero means taking on a hard job to protect others (Shiva)."],
    links=[("Kumbh Mela", "{root}holy-places/#prayagraj"), ("Meet Lakshmi", "{root}gods/#lakshmi"), ("Meet Shiva", "{root}gods/#shiva"), ("Vishnu's avatars", "{root}gods/#avatars")],
    deep=P("The story appears in the Mahabharata, the Ramayana and several Puranas, including the Vishnu and Bhagavata Puranas. Dhanvantari, who carries the amrit, is honoured as the god of medicine. His day, <b>Dhanteras</b>, begins the five days of Diwali.",
           "Many teachers read the story as a picture of the mind: when we “churn” ourselves through hard work or meditation, both bad things (the poison) and good things (the treasures) come up, and patience brings the sweetest reward at the end."),
    source="Bhagavata Purana, book 8; Vishnu Purana; Mahabharata")

add(slug="sati-shakti-peethas", title="Sati and the Shakti Peethas", dev="सती और शक्तिपीठ", short="Shiva's first wife, a proud king's insult, and how the holy places of the Goddess came to be.", age="8+",
    img="sati", cap="Sati, Shiva's first wife.",
    body=P("Long ago, King <b>Daksha</b>, a son of Brahma, had a daughter called <b>Sati</b>. From the time she was a little girl, Sati loved <b>Shiva</b>, the great yogi of Mount Kailash. She prayed to him with all her heart, and in time Shiva married her. They lived happily together on Kailash.",
           "But Daksha did not like his son-in-law. “Shiva wears ash and snakes and wanders with ghosts,” he grumbled. “He is not good enough for my daughter.” Daksha was proud, and he wanted everyone to bow to him.",
           "One day Daksha held a grand <b>yagna</b>, a great fire ceremony. He invited all the gods, the sages and the kings: everyone except Shiva and Sati. When Sati heard about it, she wanted to go. “He is my father,” she said. “A daughter doesn't need an invitation to her own father's home.” Shiva gently warned her: “Your father will not welcome you. Please stay.” But Sati's heart pulled her home, and she went.",
           "At the yagna, Daksha would not even look at her. Then, in front of all the guests, he began to mock and insult Shiva. Sati was heartbroken. She could not bear to hear her husband dishonoured, and she no longer wanted the body her father had given her. Sitting by the sacred fire, she closed her eyes and, through the power of her yoga, gave up her life.",
           "When Shiva heard, his sorrow and anger shook the mountains. From a lock of his hair sprang a fierce warrior, <b>Virabhadra</b>, who rushed to the yagna and broke it apart, and Daksha was punished for his pride. Later, when Shiva's anger cooled, the gods begged him for mercy. Shiva forgave Daksha and brought him back to life, but with the head of a goat! At last Daksha bowed to Shiva, and the yagna was finished properly.",
           "Shiva's grief did not end so easily. He lifted Sati in his arms and wandered across the whole world, lost in sorrow, until the universe began to tremble. To help him, <b>Vishnu</b> sent his spinning disc, the <b>Sudarshana Chakra</b>. Piece by piece, it gently divided Sati's body, and the pieces fell to Earth in many different places. With his burden gone, Shiva grew calm again and returned to meditate on Kailash.",
           "Wherever a part of Sati fell, the land became holy. These places are called the <b>Shakti Peethas</b>, “the seats of the Goddess”, and people still travel to them today. And Sati herself? She was born again as <b>Parvati</b>, daughter of the mountain king, and won Shiva's heart once more. Read what happened next in <a href=\"{root}stories/parvati-shiva/\">Parvati's devotion</a>."),
    teaches=["Pride and disrespect hurt everyone, even the proud person.", "Respect the people your family loves, even if they are different from you.", "True love does not end: Sati and Shiva found each other again."],
    links=[("Meet Shiva", "{root}gods/#shiva"), ("Meet Parvati", "{root}gods/#parvati"), ("Mahadevi, the Great Goddess", "{root}gods/#mahadevi"), ("Navratri", "{root}festivals/#navratri")],
    deep=P("The story is told in the Shiva Purana, the Bhagavata Purana and the Devi Bhagavata Purana, and the versions differ in their details. The best-known lists count <b>51 Shakti Peethas</b>, often linked to the 51 letters of the Sanskrit alphabet; other lists count 52, or even 108. Shiva is said to guard each one in his form as <b>Bhairava</b>, and Virabhadra is one of <a href=\"{root}gods/#shiva-avatars\">Shiva's avatars</a>.",
           "Some famous Shakti Peethas: <b>Jwala Ji</b> in Kangra, Himachal Pradesh, where natural flames burn from the rock and Sati's tongue is said to have fallen; <b>Naina Devi</b> in Himachal Pradesh, linked to her eyes; <b>Kalighat</b> in Kolkata, linked to the toes of her right foot; and <b>Kamakhya</b> in Assam, one of the most important of all. Many people also count <a href=\"{root}holy-places/#vaishno\">Vaishno Devi</a>. Pilgrims crowd these temples during <a href=\"{root}festivals/#navratri\">Navratri</a>."),
    source="Shiva Purana; Bhagavata Purana, book 4; Devi Bhagavata Purana")

add(slug="parvati-shiva", title="Parvati's devotion", dev="पार्वती-शिव", short="How the mountain princess won the heart of the great yogi.", age="6+",
    img="shivaparvati", cap="Shiva and Parvati with Nandi the bull.",
    body=P("High in the Himalayas lived the mountain king <b>Himavan</b> and his daughter <b>Parvati</b>. From the time she was a little girl, Parvati loved only one person: <b>Shiva</b>, the great yogi who sat meditating in the snow, his eyes closed, thinking of nothing but God.",
           "Parvati went every day to Shiva's cave to bring him flowers and fruit and to sweep the ground. But Shiva never opened his eyes. The gods also wanted Shiva to marry, so they sent <b>Kamadeva</b>, the god of love, to shoot a flower-arrow at him. Shiva opened his third eye in anger, and a flash of fire turned Kamadeva to ash.",
           "Parvati realised that beauty and tricks would never win Shiva's heart. So she decided to become a yogi herself. She went deep into the forest and prayed for years. She ate only leaves, and later not even leaves. She stood in freezing water in winter and among fires in summer. Even the sages were amazed.",
           "One day a young holy man came to her. “Why waste your life on Shiva?” he said. “He lives in graveyards, wears snakes and has no money!” Parvati was furious. “Don't say a word against him,” she said. “I love him for who he is.” The holy man smiled and changed shape. It was Shiva himself! He had come to test her love.",
           "Shiva and Parvati were married in a great celebration attended by all the gods. Shiva also brought Kamadeva back to life. Together, Shiva and Parvati are a picture of perfect balance: stillness and energy, calm and love."),
    teaches=["Real love sees past how someone looks or what they own.", "Patience and hard work can achieve what tricks cannot.", "Discipline makes us strong."],
    links=[("Before this: Sati", "{root}stories/sati-shakti-peethas/"), ("Maha Shivaratri", "{root}festivals/#shivaratri"), ("Meet Parvati", "{root}gods/#parvati"), ("Meet Shiva", "{root}gods/#shiva")],
    deep=P("This story is told in the Shiva Purana and in the great Sanskrit poem <b>Kumarasambhava</b> by the poet Kalidasa. Parvati's long prayer, or <i>tapas</i>, earned her the name <b>Aparna</b>, “the one who did not even eat leaves”.",
           "Many people celebrate the marriage of Shiva and Parvati on <b>Maha Shivaratri</b>, and women in North India honour Parvati's devotion during <b>Teej</b> and <b>Karva Chauth</b>."),
    source="Shiva Purana; Kalidasa's Kumarasambhava")

add(slug="dhruva", title="Dhruva, the pole star", dev="ध्रुव", short="A little boy whose determination put him in the sky.", age="6+",
    img="dhruva", cap="Vishnu appears to the young Dhruva.",
    body=P("King <b>Uttanapada</b> had two wives and two sons. The king loved his younger queen, <b>Suruchi</b>, and her son <b>Uttama</b>, much more than his older queen, <b>Suniti</b>, and her son <b>Dhruva</b>.",
           "One day, five-year-old Dhruva saw Uttama sitting happily on their father's lap. He wanted to sit there too. But Suruchi pulled him away. “You can't sit there,” she said coldly. “If you want your father's lap, go and pray to God to be born as my son!”",
           "Dhruva ran to his mother, crying. Suniti hugged him. “Don't be angry,” she said. “If you want a place that no one can take away, pray to Lord Vishnu. He loves everyone equally.”",
           "So little Dhruva walked into the forest, all alone. On the way he met the sage <b>Narada</b>, who taught him a mantra: <i>Om Namo Bhagavate Vasudevaya</i>. Dhruva sat down and repeated it. He prayed through rain and heat, eating less and less, his mind fixed only on Vishnu. His concentration was so strong that the whole universe felt it.",
           "At last <b>Vishnu</b> himself appeared. Dhruva opened his eyes and was so full of joy that all his anger simply disappeared. “Ask for anything,” said Vishnu. Dhruva said, “I came wanting my father's lap, but now that I've seen you, I don't want anything else.”",
           "Vishnu blessed him. Dhruva went home, his father welcomed him with love, and he grew up to be a wise king. When his life ended, Vishnu gave him a place in the sky that would never move and that no one could take away. He became <b>Dhruva Tara</b>, the Pole Star, the one star that stays still while all the others turn around it."),
    teaches=["Determination and focus can achieve amazing things, even for a child.", "Kindness heals; unkind words hurt.", "When you find something truly great, small jealousies fade away."],
    links=[("Meet Vishnu", "{root}gods/#vishnu"), ("Mantras", "{root}daily-puja/#mantras")],
    deep=P("Dhruva's story is told in the <b>Bhagavata Purana</b> and the Vishnu Purana. The mantra Narada teaches him, <i>Om Namo Bhagavate Vasudevaya</i>, is still one of the most popular Vishnu mantras.",
           "The Sanskrit word <i>dhruva</i> means “fixed” or “firm”. The Pole Star does seem to stay still because it sits almost exactly above Earth's North Pole, so sailors and travellers have used it to find north for thousands of years."),
    source="Bhagavata Purana, book 4; Vishnu Purana")

add(slug="shravan-kumar", title="Shravan Kumar", dev="श्रवण कुमार", short="The son who carried his parents on a pilgrimage.", age="6+",
    img="shravan", cap="Shravan Kumar carries his blind parents in two baskets.",
    body=P("Long ago there lived a boy called <b>Shravan Kumar</b>. His mother and father were old and blind, and Shravan looked after them with great love. He cooked for them, helped them walk, and read the holy books aloud to them.",
           "One day his parents said, “Before we die, we would love to visit the holy places and bathe in the sacred rivers.” They were too old and weak to walk so far. Shravan thought for a moment. Then he took a long bamboo pole, hung a basket from each end, sat one parent in each basket, and lifted the pole onto his shoulders. And off they went, mile after mile, on their pilgrimage.",
           "After many days they reached a forest near the river Sarayu, close to Ayodhya. His parents were thirsty, so Shravan went down to the river to fill a pot with water.",
           "That evening <b>King Dasharatha</b>, Rama's father, was hunting in the forest. In the dim light he heard a gurgling sound by the river and thought it was a deer drinking. He shot an arrow towards the sound. But it was Shravan, filling his pot. Shravan was badly hurt. Dasharatha ran to him, horrified at his mistake.",
           "With his last breath, Shravan asked only one thing: “Please take water to my parents. They are thirsty.” Then he did not survive. Dasharatha carried the water to the old couple and, with a heavy heart, told them what had happened. In their deep sorrow they said to him, “One day you too will know the pain of being parted from your son.” Many years later, when Rama was sent away to the forest, those words came true."),
    teaches=["Love and care for your parents and grandparents, especially when they are old.", "Think carefully before you act: some mistakes cannot be undone.", "Even in pain, Shravan thought of others first."],
    links=[("The Ramayana", "{root}stories/ramayana/"), ("Values: respect for elders", "{root}values/#respect")],
    deep=P("The story is told in the <b>Valmiki Ramayana</b> (Ayodhya Kanda). Dasharatha remembers it on the night he dies, after Rama has gone to the forest. It shows how actions, even accidental ones, have results, the idea of <a href=\"{root}big-ideas/#karma\">karma</a>.",
           "In India, someone who looks after their parents with great devotion is still called “a real Shravan Kumar”."),
    source="Valmiki Ramayana, Ayodhya Kanda; the name Shravan Kumar: later retellings")

STORY_CAST = {'kali-raktabija': ['kali', 'durga', 'shiva'], 'sati-shakti-peethas': ['sati', 'shiva'], 'hanuman-sun': ['hanuman'], 'shravan-kumar': ['shravan'], 'krishna-vrindavan': ['krishna', 'radha'], 'mahabharata': ['arjuna'], 'prahlad-holika': ['vishnu'], 'durga-mahishasura': ['durga', 'kali'], 'ganesha-birth': ['parvati', 'ganesha', 'shiva'], 'ganesha-race': ['ganesha', 'kartikeya', 'shiva'], 'ganga-to-earth': ['ganga', 'shiva'], 'churning-ocean': ['manthan'], 'parvati-shiva': ['parvati', 'shiva'], 'dhruva': ['vishnu'], 'ramayana': ['rama', 'sita', 'hanuman']}

# Library order (also used for the Stories menu and the previous/next links)
STORY_ORDER = ["ramayana", "mahabharata", "krishna-vrindavan", "ganesha-birth", "churning-ocean",
               "hanuman-sun", "ganesha-race", "durga-mahishasura", "kali-raktabija", "sati-shakti-peethas", "parvati-shiva", "prahlad-holika",
               "dhruva", "shravan-kumar", "ganga-to-earth"]
assert sorted(STORY_ORDER) == sorted(x["slug"] for x in STORIES)
STORIES.sort(key=lambda x: STORY_ORDER.index(x["slug"]))

def story_page(i, s):
    prev_s = STORIES[i - 1] if i > 0 else None
    next_s = STORIES[i + 1] if i < len(STORIES) - 1 else None
    top = ""
    if s["slug"] in STORY_CAST and s["slug"] not in ("ramayana", "mahabharata"):
        top = f'<div class="float-fig">{cast(STORY_CAST[s["slug"]])}</div>'
    elif s["img"]:
        top = f'<div class="float-fig">{fig(s["img"], s["cap"], "contain", 560)}</div>'
    links = " ".join(f'<a class="pill" href="{h}">{l}</a>' for l, h in s["links"])
    nav = '<nav class="story-nav">'
    if prev_s: nav += f'<a href="{root}stories/{prev_s["slug"]}/">← {prev_s["title"]}</a>'
    nav += f'<a href="{root}stories/">All stories</a>'
    if next_s: nav += f'<a href="{root}stories/{next_s["slug"]}/">{next_s["title"]} →</a>'
    nav += '</nav>'
    body = f'''<style>.story-nav{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;margin-top:28px;padding-top:16px;border-top:2px dashed var(--sand)}}.story-nav a{{font:800 1rem var(--font-display)}}.storytext{{font-size:1.08rem}}.chapter{{margin-bottom:30px}}</style>
<p class="muted small">Best for ages {s["age"]} · <a href="#where-from">Where this story comes from</a></p>
<div class="storytext clearfix">{top}{s["body"]}</div>
{teaches(s["teaches"])}
{srcbox(STORY_SRC[s["slug"]][0], note=STORY_SRC[s["slug"]][1]) if s["slug"] in STORY_SRC else ""}
<p><b>Linked to:</b> {links}</p>
{deeper(s["deep"])}
{nav}'''
    return page(f"stories/{s['slug']}/", s["title"], M, body, kicker="Stories", lede=s["short"],
                h1=f'{esc(s["title"])} <span class="dev" style="font-size:.6em;color:var(--marigold)">{s["dev"]}</span>',
                desc=s["short"])

def library():
    cards = []
    for s in STORIES:
        from lib import img_url
        sc = STORY_CAST.get(s["slug"])
        src = f"{root}assets/gods/{sc[0]}.svg" if sc else img_url(s["img"], 400)
        cls = "thumb drawn-thumb" if sc else "thumb"
        cards.append(f'''<li><a href="{root}stories/{s["slug"]}/"><img class="{cls}" src="{src}" alt="" loading="lazy" crossorigin="anonymous" data-retry>
<span class="t">{s["title"]}</span><span class="d">{s["short"]}</span><span class="go">Read · ages {s["age"]}</span></a></li>''')
    body = f'''<style>.tiles .thumb{{width:calc(100% + 32px);max-width:none;margin:-16px -16px 8px;height:170px;object-fit:cover;border-radius:16px 16px 0 0;background:#f4e4c4}}.tiles .drawn-thumb{{object-position:50% 18%}}</style>
<p class="intro">Fifteen of the best-loved Hindu stories, retold simply. Each one ends with what it teaches, links to the festival or place it belongs to, and a blue “Go deeper” box for older readers.</p>
<ul class="tiles">{"".join(cards)}</ul>
{tryit('<p>After you read a story, tell it back to someone in your own words, or act it out with your family. Then try <a href="{root}who-am-i/">Who Am I?</a>, where every clue comes from these stories.</p>')}'''
    return page("stories/", "Stories", M, body, lede="Fifteen stories from the Ramayana, the Mahabharata and the Puranas, retold for young readers.",
                desc="Fifteen Hindu stories for children: the Ramayana and the Mahabharata in chapters, Krishna, Ganesha, Hanuman, Durga, Kali, Prahlad and more.")

def build():
    out = [library()]
    for i, s in enumerate(STORIES):
        out.append(story_page(i, s))
    return out
