"""Play: Quizzes, Be the Pandit-ji, Who Am I? The game logic lives in assets/*.js; this file holds the data."""
import json
from lib import page, families, safety, tryit, img_url, esc
import art
from p_gods import DEITIES

M = "Play"
root = "{root}"

def jdata(obj):
    return '<script type="application/json" id="game-data">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + '</script>'

# ---------------------------------------------------------------- Quiz bank
# Each question: (question, [correct, wrong, wrong, wrong], explanation)
Q = {
 "beliefs": {
  "title": "Core Beliefs", "page": "big-ideas/",
  "easy": [
   ("What do many Hindus call their religion?", ["Sanatana Dharma", "Vedanta Mela", "Ramayana", "Kumbh Mela"], "Sanatana Dharma means “the eternal way”."),
   ("What is the soul inside every living being called?", ["Atman", "Avatar", "Aarti", "Ashram"], "The Atman is the real, unchanging “you” inside."),
   ("What is the naming ceremony called?", ["Namkaran", "Annaprashan", "Mundan", "Vivah"], "Nama means name."),
   ("How many samskaras are in the traditional list?", ["16", "7", "12", "108"], "Sixteen, from before birth to the last rites."),
   ("Which yuga, or age of time, do Hindus believe we are living in now?", ["Kali Yuga", "Satya Yuga", "Treta Yuga", "Dvapara Yuga"], "We live in Kali Yuga, the fourth and shortest age."),
   ("How many yugas are there in one turn of the wheel of time?", ["Four", "Two", "Seven", "Ten"], "Satya, Treta, Dvapara and Kali: four ages, and then the wheel turns again."),
   ("What is the difference between Brahman and Brahma?", ["Brahman is the one great reality; Brahma is the creator god", "They are two names for the same god", "Brahman is a river; Brahma is a mountain", "Brahma is the soul; Brahman is a festival"], "Brahman is everywhere and has no shape. Brahma is one god, the four-headed creator."),
   ("What does the word “karma” mean?", ["Action", "Prayer", "Temple", "Festival"], "Karma means action: every action has a result, like a seed growing."),
   ("Which word means doing what is right?", ["Dharma", "Moksha", "Mantra", "Murti"], "Dharma is your duty, doing the right thing."),
   ("The one great reality behind everything is called…", ["Brahman", "Brahma", "Bhima", "Bhagiratha"], "Brahman is the one reality. Brahma (without the n) is the creator god."),
   ("How many great elements make up everything, according to Hindu teachers?", ["Five", "Three", "Seven", "Ten"], "The Pancha Mahabhuta: earth, water, fire, air and space."),
   ("Which of these is NOT one of the five elements?", ["Gold", "Fire", "Water", "Air"], "The five are earth, water, fire, air and space."),
   ("The Bhagavad Gita is a conversation between Arjuna and…", ["Krishna", "Rama", "Hanuman", "Shiva"], "Krishna, driving Arjuna's chariot, teaches him the Gita."),
   ("Children are in which of the four stages of life?", ["Brahmacharya, the student stage", "Grihastha, the householder stage", "Vanaprastha, the forest stage", "Sannyasa, the renouncer stage"], "Brahmacharya is the time for learning and good habits."),
  ],
  "challenge": [
   ("What is the soul's final goal, freedom from the wheel of rebirth?", ["Moksha", "Artha", "Kama", "Samsara"], "Moksha means freedom; samsara is the wheel itself."),
   ("How many times do a bride and groom walk around the sacred fire?", ["Seven", "Three", "Nine", "Sixteen"], "The seven pheras, each with a promise."),
   ("What is a baby's first taste of rice called?", ["Annaprashan", "Namkaran", "Karnavedh", "Vidyarambh"], "Anna means food or grain."),
   ("What is the sacred thread ceremony called in Hindi?", ["Janeu", "Rakhi", "Mala", "Mehendi"], "Its Sanskrit name is Upanayana."),
   ("In which yuga did Rama live?", ["Treta Yuga", "Satya Yuga", "Dvapara Yuga", "Kali Yuga"], "Rama lived in Treta Yuga, the second age; Krishna lived in Dvapara Yuga."),
   ("In the old stories dharma is a bull. On how many legs does it stand in Kali Yuga?", ["One", "Four", "Three", "Two"], "It loses one leg in each age: four, three, two, and just one today."),
   ("Which of these has no shape, no beginning and no end?", ["Brahman", "Lord Brahma", "Lord Vishnu's conch", "Mount Kailash"], "Brahman, the one great reality, has no form. Lord Brahma has four heads and sits on a lotus."),
   ("Which of these is one of the four goals of life?", ["Artha", "Avatar", "Arjuna", "Aarti"], "The four goals are dharma, artha (honest work and wealth), kama and moksha."),
   ("Which Upanishad tells the story of Nachiketa?", ["Katha Upanishad", "Chandogya Upanishad", "Mandukya Upanishad", "Isha Upanishad"], "Yama teaches Nachiketa in the Katha Upanishad."),
   ("What does “tat tvam asi” mean?", ["You are that", "Truth alone wins", "Peace be with you", "Lead me to the light"], "Uddalaka tells his son that the hidden reality in everything is also in him."),
   ("In Gita 2.47, Krishna says your right is…", ["To do your work, not to its results", "To win every battle", "To pray only on festivals", "To give up all work"], "Do your best and let go of worrying about the reward."),
   ("Which element is linked with the sense of hearing?", ["Space (Akasha)", "Earth (Prithvi)", "Water (Jal)", "Fire (Agni)"], "Sound travels through space, so space goes with hearing."),
   ("How many verses does the Bhagavad Gita have?", ["700", "108", "1,000", "24,000"], "700 verses in 18 chapters. 24,000 is the Ramayana."),
   ("Which texts are “Shruti”, what was heard?", ["The Vedas and Upanishads", "The Ramayana and Mahabharata", "The Puranas", "The Ramcharitmanas"], "Shruti texts were heard by ancient sages; the epics are Smriti."),
   ("Who wrote the Ramcharitmanas?", ["Tulsidas", "Valmiki", "Vyasa", "Kalidasa"], "Tulsidas wrote it in Awadhi in the 1500s. Valmiki wrote the Sanskrit Ramayana."),
   ("A form of God that a person chooses as their own special focus is called…", ["Ishta devata", "Avatar", "Guru", "Tirtha"], "Ishta devata means “chosen deity”."),
   ("Which of the four stages of life is the householder stage?", ["Grihastha", "Brahmacharya", "Vanaprastha", "Sannyasa"], "Householders work, raise families and support everyone else."),
   ("In which stage of life do people give up possessions to focus fully on God?", ["Sannyasa", "Vanaprastha", "Grihastha", "Brahmacharya"], "Sannyasis often wear saffron and travel from place to place."),
  ]},
 "gods": {
  "title": "Gods and Goddesses", "page": "gods/",
  "easy": [
   ("Who has an elephant head?", ["Ganesha", "Hanuman", "Shiva", "Brahma"], "Ganesha got his elephant head from his father Shiva."),
   ("Which god rides a peacock and carries a spear called the vel?", ["Kartikeya", "Ganesha", "Hanuman", "Rama"], "Kartikeya, Ganesha's brother, is the commander of the gods' army."),
   ("Which goddess do students pray to before exams?", ["Saraswati", "Lakshmi", "Kali", "Durga"], "Saraswati is the goddess of learning and music."),
   ("Which god plays the flute?", ["Krishna", "Rama", "Vishnu", "Shiva"], "Krishna's flute music enchanted everyone in Vrindavan."),
   ("Who rides a lion or a tiger?", ["Durga", "Lakshmi", "Saraswati", "Sita"], "Durga rides a lion or tiger into battle."),
   ("What does Ganesha ride?", ["A mouse", "A peacock", "A swan", "A bull"], "His mouse is called Mushak. The peacock belongs to his brother Kartikeya."),
   ("Who is the mighty monkey who served Rama?", ["Hanuman", "Sugriva", "Jambavan", "Garuda"], "Hanuman is Rama's greatest devotee. Sugriva was the monkey king."),
   ("Which goddess do families welcome at Diwali for good fortune?", ["Lakshmi", "Ganga", "Saraswati", "Parvati"], "Lakshmi Puja is the main night of Diwali."),
   ("Who has a blue throat?", ["Shiva", "Krishna", "Vishnu", "Rama"], "Shiva drank the poison from the ocean, and it turned his throat blue."),
   ("What does Shiva ride?", ["Nandi the bull", "Garuda the eagle", "A mouse", "A swan"], "Nandi the bull often sits facing Shiva's shrine in temples."),
   ("Who is Rama's wife in the Ramayana?", ["Sita", "Radha", "Parvati", "Draupadi"], "Sita, daughter of King Janaka."),
   ("Durga and Kali are forms of which Great Goddess?", ["Mahadevi", "Ganga Maa", "Radha", "Sita"], "Mahadevi, the Great Goddess (also called Adi Shakti), takes many forms, gentle and fierce."),
  ],
  "challenge": [
   ("Which god has four heads?", ["Brahma", "Vishnu", "Shiva", "Ganesha"], "Brahma's four heads face the four directions."),
   ("Garuda the eagle carries which god?", ["Vishnu", "Indra", "Shiva", "Brahma"], "Garuda is Vishnu's vahana."),
   ("Which is Vishnu's seventh avatar?", ["Rama", "Krishna", "Narasimha", "Vamana"], "Rama is seventh; Krishna is eighth."),
   ("Which avatar of Vishnu was a turtle?", ["Kurma", "Matsya", "Varaha", "Vamana"], "Kurma held up the mountain during the churning of the ocean."),
   ("Which god is called Neelkanth?", ["Shiva", "Krishna", "Vishnu", "Indra"], "Neelkanth means “blue-throated”."),
   ("Which avatar is still to come?", ["Kalki", "Parashurama", "Vamana", "Balarama"], "Kalki will come on a white horse at the end of this dark age."),
   ("Which two things does Vishnu hold?", ["A conch and a discus", "A flute and a feather", "A trident and a drum", "A veena and a book"], "Vishnu holds a conch, a discus, a mace and a lotus."),
   ("Which of these do many traditions call an avatar of Shiva, the eleventh Rudra?", ["Hanuman", "Ganesha", "Krishna", "Vamana"], "The Shiva Purana counts Hanuman among Shiva's avatars."),
   ("Mahadevi, the Great Goddess, is also called Adi Shakti. What does Adi Shakti mean?", ["The first power", "Shiva's drum", "The first avatar of Vishnu", "A kind of temple"], "Shakti means power or energy, and adi means first."),
   ("Which god is called Sankat Mochan, the rescuer from trouble?", ["Hanuman", "Ganesha", "Brahma", "Krishna"], "Hanuman rescues people from trouble; Tuesdays are his special day."),
   ("Brahma, Vishnu and Shiva together are called…", ["The Trimurti", "The Navadurga", "The Dashavatara", "The Char Dham"], "Trimurti means “three forms”: creator, preserver and transformer."),
   ("The nine forms of Durga honoured during Navratri are called…", ["Navadurga", "Ashta Lakshmi", "Saptarishi", "Dashavatara"], "Nava means nine. Ashta Lakshmi are Lakshmi's eight forms."),
  ]},
 "stories": {
  "title": "Stories", "page": "stories/",
  "easy": [
   ("How long did Rama live in the forest?", ["14 years", "7 years", "12 years", "40 years"], "Rama kept his father's promise and lived in the forest for fourteen years."),
   ("Who leapt across the ocean to Lanka?", ["Hanuman", "Lakshmana", "Jatayu", "Sugriva"], "Hanuman made the great leap to find Sita."),
   ("Which fierce goddess sprang from Durga's forehead to fight the demons?", ["Kali", "Lakshmi", "Saraswati", "Sita"], "Kali defeated Chanda, Munda and Raktabija."),
   ("Who was Shiva's first wife, later born again as Parvati?", ["Sati", "Sita", "Radha", "Saraswati"], "Sati was the daughter of King Daksha. She was born again as Parvati."),
   ("What did little Krishna love to steal?", ["Butter", "Mangoes", "Laddoos", "Flowers"], "That's why he's called Makhan Chor, the butter thief."),
   ("What did Krishna lift on his little finger?", ["Govardhan hill", "A chariot", "A lotus", "Mount Kailash"], "He held up the hill like an umbrella during a seven-day storm."),
   ("Who was saved from the fire when Holika burned?", ["Prahlad", "Dhruva", "Lakshmana", "Arjuna"], "The magic shawl flew from Holika to Prahlad."),
   ("How did Ganesha win the race around the world?", ["He walked around his parents", "He rode a peacock", "He flew on Garuda", "He took a shortcut"], "“You are my whole world,” Ganesha said."),
   ("Who carried his blind parents in two baskets?", ["Shravan Kumar", "Lakshmana", "Dhruva", "Bharata"], "Shravan Kumar carried them on a pilgrimage."),
   ("What did baby Hanuman think the rising sun was?", ["A ripe fruit", "A ball", "A lamp", "A flower"], "He thought it was a big, juicy mango and leapt up to eat it."),
   ("Who became the Pole Star?", ["Dhruva", "Prahlad", "Arjuna", "Hanuman"], "Vishnu gave Dhruva a place in the sky that no one can take away."),
   ("Who had ten heads?", ["Ravana", "Kamsa", "Mahishasura", "Duryodhana"], "Ravana, the king of Lanka."),
  ],
  "challenge": [
   ("What was special about the demon Raktabija?", ["Every drop of his blood that touched the ground became a new demon", "He had ten heads", "He could only be defeated at twilight", "He could fly faster than the wind"], "Kali caught every drop before it could touch the ground."),
   ("Why did Yudhishthira refuse to enter heaven at first?", ["He would not leave his faithful dog behind", "He wanted to wait for Krishna", "He was afraid of Indra", "He wanted one more game of dice"], "The dog was really Dharma, testing him."),
   ("Whose sandals did Bharata place on the throne?", ["Rama's", "Dasharatha's", "Lakshmana's", "Janaka's"], "Bharata ruled only as Rama's helper until he returned."),
   ("Which brave bird fought Ravana to save Sita?", ["Jatayu", "Garuda", "Sampati", "Hamsa"], "Jatayu fought bravely. Sampati was his brother."),
   ("What did the gods and demons use as the churning rope?", ["The serpent Vasuki", "The serpent Kaliya", "A golden chain", "Shiva's hair"], "Vasuki was wrapped around Mount Mandara."),
   ("Why is Shiva's throat blue?", ["He drank the poison from the ocean", "He swallowed the moon", "Ganga froze it", "Kamadeva's arrow hit it"], "Parvati held his throat so the poison stayed there."),
   ("How many days did Durga fight Mahishasura?", ["Nine", "Three", "Fourteen", "Eighteen"], "That's why Navratri has nine nights."),
   ("What could Arjuna see when Drona asked about the wooden bird?", ["Only the bird's eye", "The whole tree", "The sky", "His cousins"], "Arjuna's perfect focus made him the finest archer."),
   ("Where does Hanuman’s name come from?", ["Hanu means jaw: Indra’s thunderbolt struck his jaw", "Hanu means monkey", "Hanu means strong", "Hanu means the wind"], "The vajra hit his jaw (hanu) when he swallowed the sun."),
   ("Who brought Ganga down to Earth with years of prayer?", ["Bhagiratha", "Sagara", "Janaka", "Dasharatha"], "That's why a huge effort is called a Bhagiratha effort."),
   ("When baby Hanuman was hurt, what did his father Vayu take away from the world?", ["The air", "The rain", "The light", "The fire"], "Without the wind nobody could breathe, so the gods hurried to help."),
   ("Whom did Krishna and Balarama free from Kamsa's prison in Mathura?", ["Devaki and Vasudeva", "Yashoda and Nanda", "Kaushalya and Dasharatha", "Sita and Rama"], "Krishna's birth parents had been locked up by Kamsa for years."),
   ("At what time of day did Narasimha defeat Hiranyakashipu?", ["Twilight", "Midnight", "Noon", "Sunrise"], "Twilight is neither day nor night, so the blessing was kept."),
  ]},
 "life": {
  "title": "Day to Day Life", "page": "daily-puja/",
  "easy": [
   ("What is the most sacred sound in Hinduism?", ["Om", "Swaha", "Namaste", "Jai"], "Om is the sound of the universe; most mantras begin with it."),
   ("Which flower grows in muddy water but stays clean and beautiful?", ["Lotus", "Rose", "Marigold", "Jasmine"], "The lotus reminds Hindus to stay pure even when life is messy."),
   ("Which sacred beads are linked to Shiva and said to have grown from his tears?", ["Rudraksha", "Tulsi", "Kumkum", "Akshat"], "Rudraksha means “the eye of Rudra”, another name for Shiva."),
   ("What is the small lamp lit during puja called?", ["Diya", "Kalash", "Shankh", "Tulsi"], "A diya is a little lamp with a wick in oil or ghee."),
   ("Which festival is the festival of lights?", ["Diwali", "Holi", "Lohri", "Raksha Bandhan"], "Diwali celebrates Rama's return to Ayodhya."),
   ("Which festival is celebrated with colours?", ["Holi", "Diwali", "Janmashtami", "Chhath"], "Holi is spring's festival of colours."),
   ("On Raksha Bandhan, what do sisters tie on their brothers' wrists?", ["A rakhi", "A janeu", "A mala", "A garland"], "The rakhi is a thread of love and protection."),
   ("Whose birthday is Janmashtami?", ["Krishna's", "Rama's", "Ganesha's", "Hanuman's"], "Krishna was born at midnight."),
   ("What is food that is offered to God and then shared called?", ["Prasad", "Tilak", "Aarti", "Mantra"], "Prasad is a blessed gift to share."),
   ("What is the song sung while waving a lamp to God?", ["Aarti", "Havan", "Mundan", "Vrat"], "Om Jai Jagdish Hare is a famous aarti."),
   ("Which festival burns huge effigies of Ravana?", ["Dussehra", "Diwali", "Holi", "Lohri"], "Dussehra celebrates Rama's victory."),
   ("Which god do Hindus usually pray to first, before anything new?", ["Ganesha", "Shiva", "Brahma", "Surya"], "Ganesha removes obstacles."),
   ("What colour do people wear on Basant Panchami?", ["Yellow", "Black", "Blue", "Grey"], "Yellow, like the mustard flowers of spring."),
  ],
  "challenge": [
   ("In a simple puja, the incense stands for which element?", ["Air", "Fire", "Earth", "Water"], "Incense fills the air with fragrance. The diya stands for fire."),
   ("What is the full moon called in the Hindu calendar?", ["Purnima", "Amavasya", "Ekadashi", "Tithi"], "Amavasya is the new moon; Diwali falls on one."),
   ("Which festival honours the sun god with offerings in rivers at sunset and sunrise?", ["Chhath Puja", "Lohri", "Basant Panchami", "Ganesh Chaturthi"], "Chhath is especially loved in Bihar."),
   ("What does the Gayatri Mantra ask God for?", ["To guide our minds", "To bring rain", "To win a battle", "To make us rich"], "It asks God’s pure, divine light to guide our minds on the right path."),
   ("What is a vrat?", ["A fast: going without some foods for a day as an offering to God", "A kind of temple bell", "A festival sweet", "A string of prayer beads"], "Many families keep a vrat on special days, such as Ekadashi or Navratri."),
   ("Which festival is celebrated in Punjab with a bonfire, songs and dancing in January?", ["Lohri", "Chhath", "Onam", "Teej"], "Lohri marks the end of winter and the harvest of sugarcane."),
   ("Which value means not harming any living being?", ["Ahimsa", "Satya", "Seva", "Daan"], "Ahimsa means non-violence, in actions, words and even thoughts."),
   ("What does seva mean?", ["Selfless service: helping without expecting anything back", "A temple song", "A holy river", "A kind of fast"], "Hanuman’s service to Rama is the great example of seva."),
   ("What does “Satyameva Jayate”, India’s national motto, mean?", ["Truth alone wins", "The whole world is one family", "I bow to you", "Lead me to the light"], "Satya means truth, and jayate means wins."),
   ("What does “Vasudhaiva Kutumbakam” mean?", ["The whole world is one family", "Truth alone wins", "I bow to you", "Peace, peace, peace"], "A much-loved Hindu saying."),
  ]},
 "sites": {
  "title": "Sacred Sites", "page": "holy-places/",
  "easy": [
   ("What is a Hindu temple called?", ["Mandir", "Ashram", "Ghat", "Gurukul"], "A mandir is a home for God on Earth."),
   ("What do you take off before entering a temple?", ["Your shoes", "Your watch", "Your coat", "Your glasses"], "Shoes stay outside to keep the temple clean."),
   ("What do people ring as they enter a temple?", ["A bell", "A conch", "A drum", "A gong"], "The bell wakes up the mind."),
   ("Which city is Rama's birthplace?", ["Ayodhya", "Mathura", "Varanasi", "Haridwar"], "Ayodhya, on the river Sarayu."),
   ("Where did Krishna grow up?", ["Vrindavan", "Ayodhya", "Lanka", "Kashi"], "He was born in Mathura and grew up in Gokul and Vrindavan."),
   ("Which river flows past Varanasi?", ["Ganga", "Yamuna", "Sarayu", "Shipra"], "Varanasi's ghats line the Ganga."),
   ("Which way do you walk around a temple shrine?", ["Clockwise", "Anticlockwise", "Zigzag", "Backwards"], "Clockwise, keeping God on your right."),
   ("Varanasi is also called…", ["Kashi", "Braj", "Mithila", "Lanka"], "Kashi, the city of Shiva."),
   ("Which city is one of the homes of the Kumbh Mela?", ["Prayagraj", "Pushkar", "Kedarnath", "Amarnath"], "The others are Haridwar, Ujjain and Nashik."),
   ("What is the small, dark room with the main murti called?", ["Garbhagriha", "Mandapa", "Shikhara", "Jagati"], "Garbhagriha means “womb house”."),
  ],
  "challenge": [
   ("What does “jyotirlinga” mean?", ["A lingam of light", "A river of milk", "A golden chariot", "A temple bell"], "Shiva appeared to Brahma and Vishnu as an endless pillar of light."),
   ("How many jyotirlingas of Shiva are there?", ["Twelve", "Four", "Fifty-one", "Eight"], "They stretch from Kedarnath to Rameswaram, and from Somnath to Vaidyanath."),
   ("What is the tall tower of a North Indian temple called?", ["Shikhara", "Gopuram", "Mandapa", "Amalaka"], "Gopurams are the gateway towers of South Indian temples."),
   ("Which place has one of the very few temples to Brahma?", ["Pushkar", "Ujjain", "Ayodhya", "Badrinath"], "Pushkar, beside its holy lake in Rajasthan."),
   ("Where did Krishna speak the Gita?", ["Kurukshetra", "Vrindavan", "Dwarka", "Hastinapura"], "On the battlefield of Kurukshetra."),
   ("Which temple to Vishnu stands beside the Alaknanda river?", ["Badrinath", "Kedarnath", "Amarnath", "Mahakaleshwar"], "Kedarnath, Amarnath and Mahakaleshwar are all Shiva shrines."),
   ("Which three rivers meet at the Triveni Sangam?", ["Ganga, Yamuna and Saraswati", "Ganga, Sarayu and Shipra", "Yamuna, Narmada and Kaveri", "Ganga, Brahmaputra and Indus"], "The Saraswati is said to flow there unseen."),
   ("Where does a natural ice lingam form in a mountain cave?", ["Amarnath", "Vaishno Devi", "Kedarnath", "Pushkar"], "Pilgrims visit in the summer month of Shravan."),
   ("Which of these is in the all-India Char Dham?", ["Puri", "Haridwar", "Ayodhya", "Vrindavan"], "Badrinath, Dwarka, Puri and Rameswaram."),
   ("At Puri’s Rath Yatra, which god rides out on a giant chariot?", ["Jagannath", "Ganesha", "Hanuman", "Brahma"], "Jagannath, a form of Krishna, rides out with his brother and sister."),
   ("Which temple style has huge gateway towers called gopurams?", ["Dravida (South Indian)", "Nagara (North Indian)", "Vesara", "Shikhara"], "Nagara temples have curved shikhara towers instead."),
   ("Angkor Wat, first built as a temple to Vishnu, is in…", ["Cambodia", "Nepal", "Bali", "Sri Lanka"], "It is the largest religious monument in the world."),
   ("What is the famous dawn aarti at Ujjain's Mahakaleshwar temple called?", ["Bhasma Aarti", "Ganga Aarti", "Sandhya Aarti", "Shayan Aarti"], "Bhasma means sacred ash."),
  ]},
}

def quiz():
    order = ("gods", "stories", "life", "sites", "beliefs")
    data = {k: {"title": Q[k]["title"], "page": Q[k]["page"], "easy": [list(x) for x in Q[k]["easy"]], "challenge": [list(x) for x in Q[k]["challenge"]]} for k in order}
    body = f'''<link rel="stylesheet" href="{root}assets/games.css">
<div class="game card" id="quiz-app" aria-live="polite">
  <div class="screen" data-screen="start">
    <h2>Choose your quiz</h2>
    <p>First choose your level, then tap a topic to start. Each quiz has 10 questions; the Grand Quiz has 15 from every topic. Score 8 out of 10 or better to win a badge.</p>
    <div class="level-row" role="radiogroup" aria-label="Level">
      <button type="button" class="level on" data-level="easy" aria-pressed="true">Easy<span class="vh"> · </span> <small>Ages 6–9</small></button>
      <button type="button" class="level" data-level="challenge" aria-pressed="false">Challenge<span class="vh"> · </span> <small>Ages 10–15</small></button>
    </div>
    <div class="choice-grid" id="quiz-topics"></div>
  </div>
  <div class="screen" data-screen="play" hidden>
    <div class="qbar"><span id="q-topic"></span><span id="q-count"></span><span id="q-score"></span></div>
    <div class="progress"><i id="q-progress"></i></div>
    <h2 id="q-text" class="qtext"></h2>
    <div class="answers" id="q-answers"></div>
    <div class="feedback" id="q-feedback" hidden></div>
    <div class="btn-row"><button type="button" class="btn" id="q-next" hidden>Next question</button></div>
  </div>
  <div class="screen" data-screen="end" hidden>
    <h2 id="end-title"></h2>
    <p class="stars" id="end-stars" aria-hidden="true"></p>
    <p id="end-text"></p>
    <div id="end-review"></div>
    <div class="btn-row"><button type="button" class="btn" id="again">Play again</button><button type="button" class="btn alt" id="other">Choose another quiz</button></div>
  </div>
</div>
{jdata(data)}
{tryit('<p>Stuck on a question? Every quiz topic links to the page where the answers are. Read it, then come back and beat your score.</p>', "Tip")}'''
    return page("quiz/", "Quizzes", M, body, lede="Test what you know about gods and goddesses, stories, daily life, sacred places and core beliefs, at two levels.",
                desc="Hinduism quizzes for children at two levels.", scripts=["quiz.js"], emblem=lambda: art.bell("qe"))

# ---------------------------------------------------------------- Pandit-ji (hands-on; steps in pandit_data.py, engine in assets/ritual.js)
def pandit():
    from pandit_data import game_data
    body = f'''<link rel="stylesheet" href="{root}assets/games.css">
<div class="game card" id="pandit-app">
  <div class="pandit-row"><div class="pandit-art">{art.pandit()}</div><div class="bubble" id="pj-say" aria-live="polite">Namaste! I'm Pandit-ji. Shall we lead a puja together? Choose one to begin.</div></div>
  <div class="screen" data-screen="start">
    <div class="choice-grid two">
      <button type="button" class="choice" data-ritual="puja"><span class="ci">🪔</span><b>Ganesh–Lakshmi Puja</b><small>Easy · Ages 6–9 · 8 steps</small><small>Diwali evening at home</small></button>
      <button type="button" class="choice" data-ritual="havan"><span class="ci">🔥</span><b>Havan</b><small>Challenge · Ages 10–15 · 10 steps</small><small>Sunrise on New Year’s morning</small></button>
    </div>
    <p class="note">First gather what you need, then lead every step yourself: drag things into place, light the lamp (with an adult!), wave the aarti and share the prasad. A wrong choice gets a hint from Pandit-ji, never a restart.</p>
  </div>
  <div class="screen" data-screen="play" hidden>
    <div class="qbar"><span id="rt-title"></span><span id="rt-where"></span><span id="rt-miss"></span></div>
    <div class="progress"><i id="rt-progress"></i></div>
    <div id="rt-scene"></div>
    <div class="bubble mini" id="rt-say-m" aria-hidden="true"></div>
    <p id="rt-ins" aria-live="polite"></p>
    <div id="rt-choices" hidden></div>
    <div id="rt-act" hidden></div>
    <p id="rt-hint"></p>
    <div id="rt-tray" aria-label="Your tray of puja things"></div>
    <div class="btn-row"><button type="button" class="btn" id="rt-next" hidden>Next</button><button type="button" class="rt-quit" id="rt-quit">Choose a different one</button></div>
  </div>
  <div class="screen" data-screen="end" hidden>
    <h2 id="pj-end-title"></h2><p class="stars" id="pj-stars" aria-hidden="true"></p><p id="pj-end-text"></p>
    <div id="pj-why"></div>
    <div class="btn-row"><button type="button" class="btn" id="pj-again">Play again</button><button type="button" class="btn alt" id="pj-other">Try the other one</button></div>
  </div>
</div>
{jdata(game_data())}
{safety("<p>In real life, only adults light and look after a havan fire or a diya. Sit at a safe distance, tie back long hair, and keep sleeves and paper away from flames.</p>")}
{families('<p>Pujas and havans are done in many different ways. This game uses one common North Indian order. Your family pandit may do things in a different order, add extra steps, or use other mantras, and that is completely normal. Read more on <a href="{root}daily-puja/">Daily Puja and Prayers</a>.</p>')}'''
    return page("pandit-ji/", "Be the Pandit-ji", M, body, lede="Lead a Ganesh–Lakshmi Puja or a havan with your own hands: gather what you need, light the lamp, offer flowers, wave the aarti and share the prasad.",
                desc="A hands-on game for children: lead a Hindu puja or havan step by step, by dragging things into place.", scripts=["ritual.js"], emblem=lambda: art.pandit())

# ---------------------------------------------------------------- Who Am I?
CLUES = {
 "ganesha": (["My mother made me from turmeric paste and asked me to guard her door. I wouldn't let anyone in, not even her husband!", "In a race around the world, I simply walked around my parents and said, “You are my whole world.”"],
             "I have a big round belly and one broken tusk, and I ride a little mouse.", "Families bring me home for up to ten days in Bhadrapad and shout “come back soon next year!”"),
 "kartikeya": (["I raced around the whole world on my peacock, but my brother won the race by walking around our parents!", "Six star-mothers, the Krittikas, looked after me when I was a baby. My name means “of the Krittikas”."],
             "I carry a shining spear called the vel, and I ride a peacock.", "On Skanda Shashti, especially in South India, people celebrate my victory over a mighty demon."),
 "shiva": (["When the ocean was churned, a terrible poison came out. I drank it to save the world, and my throat turned blue.", "I caught the mighty river Ganga in my tangled hair so she wouldn't smash the Earth."],
           "I hold a trident and a small drum, and a snake curls around my neck.", "Devotees stay awake all night for me on my great night in Phalgun."),
 "parvati": (["I prayed in the freezing Himalayas for years, until the great yogi agreed to marry me.", "I made a little boy from turmeric paste to guard my door while I bathed."],
             "I'm the daughter of the mountain king, often shown beside my husband on Mount Kailash.", "Women in North India sing and swing in my honour during Teej, in the monsoon."),
 "vishnu": (["When the ocean was churned, I became a giant turtle and held the mountain on my back.", "A little boy called Dhruva prayed to me so hard that I gave him a place in the sky for ever."],
            "I rest on a coiled serpent in a cosmic ocean, holding a conch, a discus, a mace and a lotus.", "Many people fast for me on Ekadashi, the eleventh day of the moon."),
 "lakshmi": (["I rose out of the churning ocean, seated on a lotus, and chose Vishnu as my husband."],
             "I sit on a pink lotus, gold coins pour from my hand, and elephants shower water over me.", "On the darkest night of autumn, families clean their homes and light lamps to welcome me."),
 "brahma": (["I was born on a lotus that grew from Vishnu's navel, and then I created the world."],
            "I have four heads facing four directions and a white beard, and I ride a swan.", "One of my very few temples stands beside a holy lake in Pushkar."),
 "saraswati": (["Little children write their very first letters in my honour when they begin to learn."],
               "I wear white, sit on a white lotus, play the veena and ride a swan.", "On Basant Panchami, children wear yellow and place their books near me for a blessing."),
 "rama": (["I lifted and broke a giant bow that no one else could even move, and married Sita.", "I lived in the forest for fourteen years to keep my father's promise."],
          "I carry a bow and arrows, and my brother Lakshmana is always by my side.", "I was born at noon on the ninth day of Chaitra, and when I came home, people lit the first Diwali lamps."),
 "sita": (["King Janaka found me as a baby in a furrow of a ploughed field.", "Ravana carried me away to Lanka, but I never stopped believing my husband would come."],
          "I'm shown beside Rama, and I waited under the Ashoka trees in a garden in Lanka.", "My wedding day is remembered on Vivah Panchami, and people greet each other with my name: “Jai Siya Ram”."),
 "hanuman": (["I leapt across the whole ocean to Lanka in one great jump to find Sita.", "I carried a whole mountain of healing herbs to save Lakshmana.", "When I was a baby, I swallowed the sun because I thought it was a mango."],
             "I have a monkey face and carry a mace.", "People recite my Chalisa and wear orange to celebrate my birthday on Chaitra Purnima."),
 "krishna": (["I lifted a whole hill on my little finger to keep the villagers dry.", "As a little boy, I stole so much butter that they called me Makhan Chor.", "I danced on the heads of a poisonous serpent in the Yamuna river."],
             "I play the flute and wear a peacock feather in my crown.", "You celebrate my birthday at midnight, and teams break a high pot of curd."),
 "radha": (["In Vrindavan I am the dearest friend of the flute-playing cowherd. People always say my name first."],
           "I'm always shown with Krishna in the gardens of Vrindavan.", "In my village, Barsana, Holi is played with sticks: Lathmar Holi!"),
 "durga": (["The gods gave me their weapons, and I fought a shape-changing buffalo demon for nine days and nights."],
           "I have many arms holding weapons, and I ride a lion or a tiger.", "During nine nights in autumn, people fast, dance and pray to me."),
 "kali": (["When there were too many demons, I sprang out of Durga's forehead to help her win."],
          "I'm dark like the night sky, my tongue sticks out, and I stand on Shiva, who lies calmly beneath me.", "In Bengal, people worship me on the night of Diwali."),
}
CONFUSE = {"rama": ["krishna", "vishnu"], "krishna": ["rama", "vishnu"], "lakshmi": ["saraswati", "parvati"], "saraswati": ["lakshmi", "parvati"],
           "durga": ["parvati", "kali"], "parvati": ["durga", "sita"], "kali": ["durga", "parvati"], "shiva": ["vishnu", "brahma"], "vishnu": ["krishna", "brahma"],
           "brahma": ["vishnu", "shiva"], "sita": ["radha", "lakshmi"], "radha": ["sita", "lakshmi"], "hanuman": ["ganesha", "rama"], "ganesha": ["hanuman", "shiva"], "kartikeya": ["ganesha", "hanuman"]}

def whoami():
    stories = {}
    deities = []
    for d in DEITIES:
        id_, name, dev, img = d[0], d[1], d[2], d[3]
        st = d[12]
        story, sym, fest = CLUES[id_]
        deities.append({"id": id_, "name": name, "dev": dev, "img": f"{root}assets/gods/{id_}.svg", "story": story, "symbol": sym, "festival": fest,
                        "read": [[t, f"{root}stories/{s}/"] for s, t in st], "card": f"{root}gods/#{id_}", "confuse": CONFUSE[id_]})
    body = f'''<link rel="stylesheet" href="{root}assets/games.css">
<div class="game card" id="who-app" aria-live="polite">
  <div class="screen" data-screen="start">
    <div class="pandit-row"><div class="pandit-art">{art.magnifier()}</div><div class="bubble">A god or goddess is hiding! Read the clues and guess who it is. The fewer clues you need, the more points you win.</div></div>
    <div class="level-row">
      <button type="button" class="level on" data-level="easy" aria-pressed="true">Easy <small>4 choices</small></button>
      <button type="button" class="level" data-level="challenge" aria-pressed="false">Challenge <small>6 choices</small></button>
    </div>
    <p class="note">10 rounds. 3 points if you guess after the first clue, 2 after the second, 1 after the third. Score 20 or more to win the Story Detective badge.</p>
    <div class="btn-row"><button type="button" class="btn" id="w-start">Start</button></div>
  </div>
  <div class="screen" data-screen="play" hidden>
    <div class="qbar"><span>Who Am I?</span><span id="w-count"></span><span id="w-score"></span></div>
    <div class="progress"><i id="w-progress"></i></div>
    <ol class="clues" id="w-clues"></ol>
    <div class="btn-row"><button type="button" class="btn ghost" id="w-more">Show the next clue</button></div>
    <div class="who-grid" id="w-options"></div>
    <div class="feedback" id="w-feedback" hidden></div>
    <div class="btn-row"><button type="button" class="btn" id="w-next" hidden>Next round</button></div>
  </div>
  <div class="screen" data-screen="end" hidden>
    <h2 id="w-end-title"></h2><p class="stars" id="w-stars" aria-hidden="true"></p><p id="w-end-text"></p>
    <div class="btn-row"><button type="button" class="btn" id="w-again">Play again</button><a class="btn alt" href="{root}stories/">Read the stories</a></div>
  </div>
</div>
{jdata(deities)}
{tryit(f'<p>Every story clue comes from the <a href="{root}stories/">Stories</a> page, and the other clues come from <a href="{root}gods/">Gods and Goddesses</a>. Read them first and you&rsquo;ll be a top detective!</p>', "Tip")}'''
    return page("who-am-i/", "Who Am I?", M, body, lede="Guess the god or goddess from clues taken from the stories. Fewer clues, more points!",
                desc="A guessing game for children: identify Hindu gods and goddesses from story clues.", scripts=["whoami.js"], emblem=lambda: art.magnifier())

def build():
    return [quiz(), pandit(), whoami()]
