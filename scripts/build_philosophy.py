#!/usr/bin/env python3
"""Builds frontend/data/philosophy.json, the chronological map of philosophy.

Every row is one document: a book, treatise, dialogue, sermon, paper or
manifesto that changed what came after it. The renderer lays them out as a
tech tree, time running left to right, one lane per field of philosophy,
edges pointing from a work to the works it drew on.

Each row carries a `why`: the condition in the world that made that book
appear when it did rather than three centuries earlier or later. That is the
column the map exists for. The rest is bookkeeping.

Run:  python3 scripts/build_philosophy.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "frontend" / "data" / "philosophy.json"

# ---- fields of philosophy: one lane each, in reading order ----
FIELDS = [
    ("met", "Metaphysics",            "what there is"),
    ("epi", "Epistemology",           "how anyone could know it"),
    ("log", "Logic & Language",       "valid form, meaning, reference"),
    ("sci", "Nature & Science",       "the natural world and the method that reads it"),
    ("min", "Mind & Consciousness",   "the inside of a head"),
    ("eth", "Ethics",                 "how to live and what is owed"),
    ("pol", "Political & Legal",      "power, law, obligation, the state"),
    ("soc", "Society & Critique",     "the social order held up for inspection"),
    ("rel", "Religion & Theology",    "God, revelation, and their absence"),
    ("exi", "Existence & the Self",   "being someone, being mortal, meaning"),
    ("aes", "Aesthetics",             "beauty, art, taste, the sublime"),
    ("tec", "Technology & Information", "artefacts that think, media that shape"),
]

# ---- traditions: colour and filter only, never layout ----
TRADITIONS = {
    "ane":   "Ancient Near East",
    "egy":   "Egypt",
    "gre":   "Greek",
    "rom":   "Roman",
    "ind":   "India",
    "chi":   "China",
    "jap":   "Japan",
    "isl":   "Islamic",
    "jew":   "Jewish",
    "chr":   "Christian",
    "eur":   "Continental Europe",
    "ang":   "Britain & Ireland",
    "ame":   "Americas",
    "afr":   "Africa & diaspora",
    "rus":   "Russia",
}

# ---- eras: the bands behind the tree and the stops on the timeline bar ----
ERAS = [
    ("orig", "The First Writing",       -3200,  -800,
     "Cities, granaries and temples produce a scribal class with a surplus to think on. The earliest texts are law codes, funeral instructions and advice to a son, because those are the problems a settled bureaucracy actually has."),
    ("axial", "The Axial Age",           -800,  -300,
     "Iron, coinage, alphabetic writing and a belt of warring states from the Aegean to the Yellow River. Old tribal cults stop explaining a world of strangers, markets and conquest, and within three centuries Greece, Israel, India, Persia and China each produce a teacher who asks what a person is for."),
    ("hell", "Hellenistic & Roman",      -300,   200,
     "Alexander and then Rome dissolve the city-state that Plato and Aristotle wrote for. Philosophy retools for a subject of an empire who cannot change anything, and becomes a therapy of the individual soul."),
    ("late", "Late Antiquity",            200,   600,
     "A collapsing empire converts. The urgent question stops being how to be happy and becomes how a soul is saved, and Greek metaphysics is annexed to answer it."),
    ("med", "Faith and Falsafa",          600,  1200,
     "Islam inherits the Greek library and translates it in Baghdad while Latin Europe has lost it. Three scriptural religions all discover they have to argue with Aristotle, and the arguments cross between them."),
    ("schol", "The Schools",             1200,  1450,
     "Universities, a recovered Aristotle in Latin, and a Church rich enough to fund an argument. Thinking becomes an institution with a syllabus, a disputation format and a career."),
    ("ren", "Renaissance & Reformation", 1450,  1600,
     "Printing, fallen Constantinople's refugee Greek manuscripts, a New World that no ancient authority described, and a schism nobody could win. Authority as such stops being self-evident."),
    ("scirev", "The Scientific Revolution", 1600, 1690,
     "Telescope, mathematics applied to motion, and religious war so ruinous that a foundation everyone could check looked like a political necessity, not just an intellectual one."),
    ("enl", "The Enlightenment",         1690,  1789,
     "Newton had done it, so the question was whether the same method could be turned on the mind, on morals and on government. Coffee houses, salons and a press outside clerical control gave it an audience."),
    ("rev", "Revolution & Idealism",     1789,  1848,
     "Two revolutions, one industrial and one political, both claiming reason. Philosophy has to explain either how freedom is real or how history could produce a Terror."),
    ("ind", "Industry and Suspicion",    1848,  1900,
     "Factories, Darwin, statistics and mass politics. The three great suspicions arrive together, that belief is really economics, really biology, or really repressed desire."),
    ("cris", "Crisis and the Analytic Turn", 1900, 1945,
     "Mathematics finds its own foundations shaky, physics abandons absolute space and time, and Europe destroys itself twice. Some philosophers respond with formal rigour, others with the question of what it is to exist at all."),
    ("post", "After the War",            1945,  1980,
     "Camps, the bomb, decolonisation and the computer. Every inherited claim about reason, progress and the West is on trial, and the trial happens in the university, now a mass institution."),
    ("cont", "The Present",              1980,  2030,
     "Networks, genomes, climate and machines that talk. Old questions about mind, personhood and justice stop being thought experiments and become engineering specifications."),
]

# id, title, author, year, display year, fields (first = lane), tradition,
# influences (ids), why it appeared then
W = []
def w(i, t, a, y, d, f, tr, inf, why):
    W.append(dict(i=i, t=t, a=a, y=y, d=d, f=f.split(), tr=tr,
                  inf=inf.split() if inf else [], why=why))

# ---------------------------------------------------------------- origins ----
w("ptahhotep", "The Maxims of Ptahhotep", "attrib. Ptahhotep", -2375, "c. 2375 BC", "eth pol", "egy", "",
  "Egypt's bureaucracy needed officials who would behave in the king's absence, so the first surviving ethics is a senior administrator teaching his son how to speak to superiors, handle inferiors and not be corrupted.")
w("pyramid-texts", "The Pyramid Texts", "priests of Saqqara", -2350, "c. 2350 BC", "rel met", "egy", "",
  "A dead king is a political emergency, and these spells are the earliest attempt to write down what happens after death so that the state could keep functioning through the gap.")
w("gilgamesh", "The Epic of Gilgamesh", "Sin-leqi-unninni and others", -2100, "c. 2100 BC", "exi rel", "ane", "",
  "Walled cities made death visible as a statistical fact rather than a family event, and this is the first text where a man refuses to accept it, searches for a way out and is told there is none.")
w("hammurabi", "The Code of Hammurabi", "Hammurabi of Babylon", -1754, "1754 BC", "pol eth", "ane", "ptahhotep",
  "An empire stitched from conquered city-states with different customs needed one published rule so that a Babylonian judge and a Sumerian judge would decide the same case the same way.")
w("book-dead", "The Book of the Dead", "Egyptian priests", -1550, "c. 1550 BC", "rel eth", "egy", "pyramid-texts",
  "Salvation spread from the pharaoh to anyone who could pay a scribe, and with it the idea that a life gets weighed against a standard, which is moral accountability with a courtroom attached.")
w("rigveda", "The Rig Veda", "the rishis", -1500, "c. 1500 BC", "rel met", "ind", "",
  "Pastoral clans moving into the Punjab carried an oral liturgy that had to be memorised with perfect accuracy, and the effort of preserving it produced the first sustained speculation about where the world came from.")
w("amenemope", "The Instruction of Amenemope", "Amenemope", -1300, "c. 1300 BC", "eth", "egy", "ptahhotep",
  "New Kingdom Egypt grew rich enough that the danger to an official was no longer poverty but greed, so the advice turns inward and praises the quiet man over the hot one.")
w("gathas", "The Gathas", "Zarathustra", -1200, "c. 1200 BC", "rel eth met", "ane", "",
  "A pastoral society raided by chariot warriors got a prophet who reorganised a crowded pantheon into a single war between truth and the lie, and made every person's choice a move in it.")
w("theodicy", "The Babylonian Theodicy", "Saggil-kinam-ubbib", -1100, "c. 1100 BC", "rel exi", "ane", "gilgamesh",
  "Once the gods were said to be just, the visible prosperity of scoundrels became a scandal that needed an answer, and a temple scribe wrote the first dialogue on it.")
w("iching", "The Book of Changes", "Zhou diviners", -1000, "c. 1000 BC", "met epi", "chi", "",
  "The Zhou justified overthrowing the Shang by claiming heaven changes its mandate, which turns the cosmos into something that moves in patterns, and a manual for reading those patterns follows.")
w("dialogue-pessimism", "The Dialogue of Pessimism", "anonymous", -1000, "c. 1000 BC", "exi eth", "ane", "theodicy",
  "A literate class with leisure and no power produced the first written nihilism, a master and servant agreeing that every course of action and its opposite are equally pointless.")
w("iliad", "The Iliad", "Homer", -750, "c. 750 BC", "eth aes exi", "gre", "",
  "Greeks emerging from a dark age with a new alphabet fixed their oral inheritance in writing, and it became the shared moral vocabulary every later Greek philosopher argued against.")
w("hesiod", "Theogony and Works and Days", "Hesiod", -700, "c. 700 BC", "met eth", "gre", "iliad",
  "A working farmer cheated by his brother and by corrupt local lords wrote the first Greek account of where the gods came from and the first argument that justice pays better than force.")
w("torah", "The Torah", "compiled in Judah and Babylon", -600, "c. 600 BC", "rel pol eth", "jew", "hammurabi gathas",
  "Exile removed the temple and the king, so a people had to become portable, and the law was edited into a book that could be carried and obeyed anywhere.")

# ------------------------------------------------------------ axial age ----
w("upanishads", "The Principal Upanishads", "forest teachers", -700, "c. 700 BC", "met epi exi", "ind", "rigveda",
  "Ritual specialists whose sacrifices had grown enormously expensive were challenged by renouncers who walked into the forest, and the argument produced the claim that the self and the ground of the world are one thing.")
w("anaximander", "On Nature", "Anaximander of Miletus", -546, "c. 546 BC", "met sci", "gre", "hesiod",
  "Miletus traded with Egypt and Babylon and could compare their incompatible creation stories, which made a Milesian look for one impersonal source underneath all of them instead of picking a myth.")
w("xenophanes", "The Fragments", "Xenophanes of Colophon", -530, "c. 530 BC", "rel epi", "gre", "anaximander",
  "A refugee poet who had seen how each people drew its gods in its own image produced the first argument that religion is a projection, and the first admission that all human claims are guesswork.")
w("sunzi", "The Art of War", "Sun Tzu", -510, "c. 510 BC", "pol eth epi", "chi", "",
  "Chinese warfare shifted from aristocratic chariot duels to mass conscript campaigns that could ruin a state, so a general wrote war down as a calculable art whose highest form is winning without fighting.")
w("heraclitus", "On Nature", "Heraclitus of Ephesus", -500, "c. 500 BC", "met log", "gre", "anaximander xenophanes",
  "Ephesus under Persian pressure gave a nobleman contempt for the crowd and a conviction that stability is an illusion, so he wrote in deliberate riddles that everything holds together by tension.")
w("parmenides", "On Nature", "Parmenides of Elea", -485, "c. 485 BC", "met log epi", "gre", "heraclitus anaximander",
  "Against the flux, a colonist in Italy applied strict deduction to the word is and concluded that change and plurality are literally unthinkable, which is the first time argument openly overrules the senses.")
w("analects", "The Analects", "Confucius and his students", -479, "compiled c. 450 BC", "eth pol", "chi", "iching",
  "The Zhou order was disintegrating into competing states, and a failed office-seeker taught that the ritual forms holding society together are not empty if they are inhabited sincerely.")
w("pythagoras", "On Nature", "Philolaus of Croton", -470, "c. 470 BC", "met sci log", "gre", "anaximander",
  "The discovery that musical intervals are whole-number ratios suggested that number is not a tool for describing the world but the substance of it, and a secretive brotherhood built a way of life on it.")
w("zeno-elea", "The Paradoxes", "Zeno of Elea", -460, "c. 460 BC", "log met", "gre", "parmenides",
  "Defending a teacher whose conclusions looked absurd, Zeno invented reductio ad absurdum, showing that the commonsense alternative generates paradoxes worse than the doctrine it rejects.")
w("anaxagoras", "On Nature", "Anaxagoras", -450, "c. 450 BC", "met sci min", "gre", "parmenides anaximander",
  "A meteorite fell at Aegospotami and an Ionian in Athens took it as evidence that the sun is a hot stone, then had to add Mind as a separate cause to get an inert universe moving.")
w("empedocles", "On Nature and Purifications", "Empedocles", -450, "c. 450 BC", "met sci rel", "gre", "parmenides pythagoras",
  "Sicilian medicine and ritual purification met Eleatic logic, producing four indestructible elements mixed and separated by love and strife, the first theory that saves change without denying permanence.")
w("panini", "The Ashtadhyayi", "Panini", -450, "c. 450 BC", "log", "ind", "rigveda",
  "Sacred recitation had to survive unchanged while everyday speech drifted away from it, so a grammarian wrote a generative rule system for Sanskrit that is the first formal language ever specified.")
w("protagoras", "Truth and On the Gods", "Protagoras", -440, "c. 440 BC", "epi eth soc", "gre", "heraclitus xenophanes",
  "Democratic Athens paid well for men who could teach persuasion, and the most famous of them concluded that since every case has two sides, the human being is the measure and there is no view from outside.")
w("suttas", "The Early Discourses", "the Buddha and his order", -440, "taught c. 450 BC", "eth min exi met", "ind", "upanishads",
  "Urbanisation in the Ganges plain broke the village and the caste guarantee at once, and a wandering teacher told the displaced that suffering has a cause inside them and therefore an exit.")
w("mahavira", "The Jain Agamas", "Mahavira and successors", -430, "taught c. 450 BC", "eth met epi", "ind", "upanishads",
  "The same crisis produced a rival renouncer who pushed non-harm to its limit and argued that every claim is true only from a standpoint, the first systematic pluralism about truth.")
w("gorgias", "On Not-Being and the Encomium of Helen", "Gorgias of Leontini", -427, "c. 427 BC", "log epi aes", "gre", "parmenides protagoras",
  "A Sicilian ambassador who dazzled Athens showed that Eleatic method can prove nothing exists, which turns philosophy into rhetoric and makes speech itself the power worth studying.")
w("mozi", "The Mozi", "Mo Di and his followers", -420, "c. 420 BC", "eth pol log", "chi", "analects",
  "An artisan class that built the siege engines saw war as waste, and produced China's first argument from impartial benefit plus its first explicit rules for what makes a claim testable.")
w("democritus", "The Atomist Fragments", "Leucippus and Democritus", -420, "c. 420 BC", "met sci min", "gre", "parmenides empedocles",
  "To keep motion without giving up Parmenides, two Abderites split being into indivisible pieces and let the void be real, which is materialism complete with an account of why colour and taste are not out there.")
w("hippocratic", "On the Sacred Disease", "the Hippocratic school", -410, "c. 410 BC", "sci min rel", "gre", "anaxagoras democritus",
  "Doctors competing with faith healers for paying patients had a professional interest in the claim that epilepsy has a natural cause like everything else, and wrote the first attack on supernatural explanation.")
w("thucydides", "The History of the Peloponnesian War", "Thucydides", -400, "c. 400 BC", "pol soc eth", "gre", "protagoras",
  "An exiled Athenian general watched his democracy destroy itself and wrote history without gods, as a study of how fear, honour and interest make states do what they do.")
w("laozi", "The Daodejing", "attrib. Laozi", -400, "c. 400 BC", "met eth pol", "chi", "iching analects",
  "Against the Confucian project of fixing society with more ritual and more rules, a counter-tradition argued that every intervention makes it worse and that the ruler who acts least governs best.")
w("apology", "The Apology of Socrates", "Plato", -399, "c. 395 BC", "eth epi", "gre", "protagoras gorgias",
  "Athens lost a war, purged itself, and executed a man for asking questions, and his students spent the rest of their lives arguing that this proved the city, not the man, was diseased.")
w("euthyphro", "Euthyphro", "Plato", -395, "c. 395 BC", "rel eth log", "gre", "apology",
  "With the trial fresh, the first question was whether piety is anything more than what the gods happen to want, and the dilemma it raises has never since been closed.")
w("gorgias-d", "Gorgias", "Plato", -387, "c. 387 BC", "eth pol", "gre", "gorgias apology",
  "Rhetoric had just killed Socrates and run the war, so Plato argued that a power to persuade without knowledge is not a skill but a knack, like cookery.")
w("meno", "Meno", "Plato", -385, "c. 385 BC", "epi min", "gre", "pythagoras apology",
  "If nobody can say what virtue is, teaching it is impossible, so Plato answered with a slave boy doing geometry and the claim that learning is remembering what the soul already had.")
w("phaedo", "Phaedo", "Plato", -380, "c. 380 BC", "met min rel", "gre", "meno pythagoras parmenides",
  "The death scene demanded a reason not to fear death, and produced the Forms, the argument that a body is a temporary container, and the founding split of Western thought into two worlds.")
w("symposium", "Symposium", "Plato", -380, "c. 380 BC", "aes eth met", "gre", "phaedo",
  "Athenian drinking parties were a real institution and Plato used one to turn erotic desire into the engine that carries a mind from a beautiful body up to beauty itself.")
w("republic", "The Republic", "Plato", -375, "c. 375 BC", "pol eth met epi", "gre", "phaedo gorgias-d thucydides",
  "Having watched democracy convict Socrates and oligarchy murder citizens, Plato asked what a city would look like if the people who least wanted power held it, and had to build a theory of knowledge to justify the answer.")
w("theaetetus", "Theaetetus", "Plato", -369, "c. 369 BC", "epi", "gre", "protagoras republic",
  "Once the Forms were on the table someone had to say what knowledge actually is, and the dialogue rejects every answer it tries, leaving the question open for two thousand years.")
w("parmenides-d", "Parmenides", "Plato", -365, "c. 365 BC", "met log", "gre", "republic parmenides",
  "Plato turned his own strongest weapon on the Forms and let an old Eleatic take his theory apart, which is the earliest example of a philosopher publishing the best objections to himself.")
w("timaeus", "Timaeus", "Plato", -360, "c. 360 BC", "met sci rel", "gre", "republic pythagoras empedocles",
  "Greek astronomy and geometry had matured enough to demand a story of how a rational craftsman could impose mathematical order on unruly matter, and that story ruled cosmology until Galileo.")
w("laws", "The Laws", "Plato", -348, "c. 348 BC", "pol rel eth", "gre", "republic",
  "Old age and a failed attempt to tutor a Sicilian tyrant produced a second-best city, run not by philosopher kings but by written law and a state religion nobody may question.")

# ------------------------------------------- aristotle and the hellenistic ----
w("organon", "Categories and On Interpretation", "Aristotle", -350, "c. 350 BC", "log met", "gre", "parmenides-d theaetetus",
  "Twenty years in Plato's Academy of dialectical combat made it obvious that most disputes were about words, so Aristotle wrote down what kinds of thing can be said of what.")
w("prior-analytics", "The Prior Analytics", "Aristotle", -350, "c. 350 BC", "log", "gre", "organon zeno-elea",
  "Argument had become a competitive sport with no agreed rules, and Aristotle produced the first formal system in history by noticing that validity depends on shape and not on content.")
w("posterior-analytics", "The Posterior Analytics", "Aristotle", -348, "c. 348 BC", "epi log sci", "gre", "prior-analytics",
  "Once you can test an inference you have to ask where the premises come from, and the answer, that a real science is a deductive tree from first principles, is the blueprint Euclid then executed.")
w("physics", "The Physics", "Aristotle", -347, "c. 347 BC", "sci met", "gre", "parmenides democritus empedocles",
  "Someone had to explain change without either denying it or reducing it to atoms in a void, and the four causes gave Europe its physics for the next nineteen hundred years.")
w("metaphysics", "The Metaphysics", "Aristotle", -345, "c. 345 BC", "met", "gre", "physics organon parmenides-d",
  "Having catalogued every particular science, Aristotle found nothing that studied being as such, invented the subject, and named it only by where the editor filed the scrolls.")
w("de-anima", "On the Soul", "Aristotle", -340, "c. 340 BC", "min met sci", "gre", "physics phaedo",
  "A biologist dissecting animals could not believe Plato's separable soul, so he made the soul the form of a living body, which is the ancestor of every functionalist theory of mind.")
w("nicomachean", "The Nicomachean Ethics", "Aristotle", -340, "c. 340 BC", "eth", "gre", "republic de-anima",
  "Athens still had citizens who had to decide how to spend a free life, and Aristotle answered with habituated character rather than rules, arguing that ethics cannot be more exact than its subject.")
w("politics", "The Politics", "Aristotle", -335, "c. 335 BC", "pol soc", "gre", "nicomachean republic laws",
  "With 158 collected constitutions on the shelf, Aristotle worked comparatively rather than utopianly, and asked which regimes actually survive rather than which would be ideal.")
w("rhetoric", "The Rhetoric", "Aristotle", -335, "c. 335 BC", "log aes pol", "gre", "gorgias-d prior-analytics",
  "Rather than banning persuasion as Plato had, Aristotle treated it as the reasoning available when certainty is not, which is the first theory of arguing well under uncertainty.")
w("poetics", "The Poetics", "Aristotle", -335, "c. 335 BC", "aes", "gre", "republic iliad",
  "Plato had exiled the poets, and his student answered that tragedy is a structured machine for producing and discharging emotion, giving art its first defence on functional grounds.")
w("diogenes", "The Cynic Anecdotes", "Diogenes of Sinope", -330, "c. 330 BC", "eth soc exi", "gre", "apology",
  "A currency forger exiled to Athens turned poverty into a doctrine, living in public to show that everything the polis called necessary was convention a dog could do without.")
w("arthashastra", "The Arthashastra", "Kautilya", -320, "c. 320 BC", "pol eth", "ind", "sunzi",
  "The Mauryas were assembling India's first subcontinental empire and needed an operating manual, so a minister wrote one on spies, taxes, famine reserves and when treaties should be broken.")
w("zhuangzi", "The Zhuangzi", "Zhuang Zhou", -320, "c. 320 BC", "met epi exi aes", "chi", "laozi analects",
  "Warring States politics had become lethal for anyone competent enough to be recruited, and Zhuangzi made refusal into a philosophy by showing that every standpoint, including the one that judges standpoints, is partial.")
w("mencius", "The Mencius", "Meng Ke", -310, "c. 310 BC", "eth pol", "chi", "analects mozi",
  "Confucianism had to answer Mohist calculation and Yangist self-interest, so Mencius grounded morality in a spontaneous reaction anyone can verify, the pang you feel when a child falls into a well.")
w("euclid", "The Elements", "Euclid", -300, "c. 300 BC", "log sci epi", "gre", "posterior-analytics pythagoras",
  "Alexandria's new library gathered scattered geometrical results, and Euclid organised them from explicit axioms, producing the object every later philosopher pointed at when asked what certainty looks like.")
w("epicurus", "Letter to Menoeceus and the Principal Doctrines", "Epicurus", -300, "c. 300 BC", "eth met rel", "gre", "democritus",
  "Alexander's successors had made political life pointless for ordinary Greeks, so Epicurus offered a private garden, atoms with no gods watching, and the argument that death is nothing to us.")
w("stoic-old", "The Old Stoa", "Zeno of Citium and Chrysippus", -300, "c. 300 BC", "eth log met", "gre", "heraclitus diogenes apology",
  "A Phoenician merchant shipwrecked in Athens built a system for people with no control over events, locating the whole of the good in the one thing an imperial subject still owns, his own judgement.")
w("pyrrho", "The Pyrrhonist Sayings", "Pyrrho and Timon", -300, "c. 300 BC", "epi", "gre", "protagoras democritus",
  "A Greek who marched to India with Alexander came back having seen sages who lived well on beliefs incompatible with his own, and concluded that suspending judgement is what produces calm.")
w("xunzi", "The Xunzi", "Xun Kuang", -250, "c. 250 BC", "eth pol epi", "chi", "mencius mozi",
  "As the wars got worse Mencius looked naive, and Xunzi argued that human nature is bad and that ritual and education are deliberate human inventions for containing it.")
w("gita", "The Bhagavad Gita", "inserted into the Mahabharata", -200, "c. 200 BC", "eth rel exi", "ind", "upanishads suttas",
  "Renouncer religions were draining householders out of society, and the Gita answered by making action without attachment to results a spiritual path, so a warrior could fight and still be free.")
w("hanfeizi", "The Han Feizi", "Han Fei", -233, "c. 233 BC", "pol eth", "chi", "xunzi laozi sunzi",
  "The state that was about to conquer all the others needed a doctrine that did not depend on ministers being good, and got one built entirely from law, technique and raw position.")
w("cicero-republic", "On the Commonwealth", "Cicero", -51, "51 BC", "pol eth", "rom", "republic politics stoic-old",
  "The Roman Republic was visibly dying and a consul who had fought its enemies wrote to persuade Romans that their mixed constitution was the best regime ever built and worth saving.")
w("de-natura-deorum", "On the Nature of the Gods", "Cicero", -45, "45 BC", "rel epi", "rom", "epicurus stoic-old pyrrho",
  "Rome had absorbed every Greek school and Cicero staged them against each other on the gods, which is how a sceptical survey of religious argument entered the Latin curriculum.")
w("de-officiis", "On Duties", "Cicero", -44, "44 BC", "eth pol", "rom", "stoic-old nicomachean",
  "Written to his son in the months after Caesar's murder, it asks whether the useful and the honourable can ever really conflict, and it became the most read ethics book in Europe for sixteen centuries.")
w("lucretius", "On the Nature of Things", "Lucretius", -55, "c. 55 BC", "sci met rel", "rom", "epicurus democritus",
  "Civil war made Romans fearful and superstitious, and a poet answered with six books of atoms in a void, arguing that fear of the gods is the disease and physics is the cure.")
w("philo", "On the Creation of the World", "Philo of Alexandria", 30, "c. 30 AD", "rel met", "jew", "timaeus torah stoic-old",
  "Alexandria's Greek-speaking Jews could no longer read scripture as their neighbours read Homer, so Philo invented systematic allegory and fused Genesis with Plato.")
w("seneca", "Letters to Lucilius", "Seneca", 65, "c. 65 AD", "eth exi", "rom", "stoic-old epicurus",
  "The richest man in Rome, tutor to Nero and eventually ordered to kill himself, wrote philosophy as correspondence because under a paranoid emperor the private letter was the safest genre.")
w("epictetus", "The Discourses and the Handbook", "Epictetus", 125, "c. 125 AD", "eth exi", "rom", "stoic-old seneca",
  "A freed slave with a crippled leg taught the distinction that made Stoicism portable, that some things are up to us and most are not, and that misery is confusing the two.")
w("aurelius", "The Meditations", "Marcus Aurelius", 175, "c. 175 AD", "eth exi", "rom", "epictetus stoic-old",
  "An emperor on a plague-struck frontier wrote a private notebook to keep himself from becoming what absolute power usually makes of a man.")
w("ptolemy", "The Almagest", "Claudius Ptolemy", 150, "c. 150 AD", "sci", "gre", "euclid timaeus",
  "Centuries of Babylonian and Greek observation had piled up in Alexandria, and Ptolemy fitted them into circles that predicted the sky well enough to make the earth-centred cosmos look proven.")
w("nagarjuna", "The Fundamental Verses on the Middle Way", "Nagarjuna", 150, "c. 150 AD", "met log epi", "ind", "suttas mahavira",
  "Buddhist scholastics had turned the teaching into a list of ultimately real elements, and Nagarjuna used pure dialectic to show that nothing whatever has independent existence, including his own thesis.")
w("sextus", "The Outlines of Pyrrhonism", "Sextus Empiricus", 200, "c. 200 AD", "epi", "gre", "pyrrho protagoras",
  "A doctor in a world of warring dogmatic schools catalogued every argument for suspending judgement, and when the manuscript surfaced again in the 1500s it detonated the Renaissance.")

# ------------------------------------------------------- late antiquity ----
w("origen", "On First Principles", "Origen", 230, "c. 230 AD", "rel met", "chr", "philo timaeus",
  "Christianity had grown educated enough to be embarrassed by its own scriptures, and Origen wrote the first systematic theology by reading them on three levels, the literal one being the lowest.")
w("enneads", "The Enneads", "Plotinus", 270, "c. 270 AD", "met rel min", "gre", "parmenides-d timaeus republic",
  "Third-century collapse made the material world look like something to escape, and Plotinus rebuilt Plato as a descent from an ineffable One, giving mysticism its metaphysics for the next millennium.")
w("isagoge", "The Isagoge", "Porphyry", 270, "c. 270 AD", "log met", "gre", "organon enneads",
  "A short introduction to Aristotle's Categories asked in passing whether genera and species exist outside the mind, then declined to answer, and that deferred question became the central medieval dispute.")
w("augustine-free", "On Free Choice of the Will", "Augustine", 395, "395 AD", "eth rel met", "chr", "enneads origen",
  "A convert who had spent nine years as a Manichaean needed an account of evil that did not make God its author, and located it in the will rather than in matter.")
w("confessions", "The Confessions", "Augustine", 398, "398 AD", "exi rel min", "chr", "enneads augustine-free",
  "The first book in which a person examines his own memory, desire and sense of time as the primary evidence, because the drama that mattered had moved from the city to the interior.")
w("city-of-god", "The City of God", "Augustine", 426, "426 AD", "pol rel soc", "chr", "confessions republic thucydides",
  "Rome was sacked in 410 and pagans blamed the Christians, so Augustine answered with a philosophy of history in which no earthly city is the point and empires are large bands of robbers.")
w("vasubandhu", "The Twenty Verses", "Vasubandhu", 380, "c. 380 AD", "min met epi", "ind", "nagarjuna suttas",
  "Buddhist meditators reported experience without objects, and Vasubandhu built the argument that what we take for an external world is consciousness appearing to itself.")
w("yoga-sutras", "The Yoga Sutras", "Patanjali", 400, "c. 400 AD", "min exi rel", "ind", "upanishads suttas",
  "Competing schools of practice needed a compressed technical manual, and this one defines the goal as stilling the movements of the mind and describes the eight stages that get there.")
w("proclus", "The Elements of Theology", "Proclus", 450, "c. 450 AD", "met rel log", "gre", "enneads euclid",
  "The last head of Plato's Academy wrote metaphysics in Euclid's format, 211 propositions each proved from the last, and the form itself became the model for later systematic theology.")
w("dionysius", "The Mystical Theology", "Pseudo-Dionysius", 500, "c. 500 AD", "rel met", "chr", "proclus enneads",
  "Someone forged a first-century apostolic name onto late Neoplatonism, and under that authority the claim that God is best described by denying every description entered Christianity permanently.")
w("boethius", "The Consolation of Philosophy", "Boethius", 524, "524 AD", "eth exi rel met", "chr", "aurelius enneads isagoge",
  "A Roman consul awaiting execution on a false charge wrote a dialogue with Philosophy about fortune, providence and freedom, and it became the most copied secular book of the Middle Ages.")
w("philoponus", "Against Aristotle on the Eternity of the World", "John Philoponus", 529, "529 AD", "sci met rel", "chr", "physics city-of-god",
  "A Christian in Alexandria could not accept a universe without a beginning, and to break Aristotle he had to attack his physics, producing the impetus theory that eventually became inertia.")
w("dignaga", "The Compendium of Valid Cognition", "Dignaga", 550, "c. 550 AD", "log epi", "ind", "nagarjuna vasubandhu",
  "Indian debate had formal rules and public stakes, and Dignaga responded by fixing exactly what counts as a valid source of knowledge and what makes an inference sound.")
w("quran", "The Quran", "recited by Muhammad", 632, "610 to 632 AD", "rel eth pol", "isl", "torah",
  "Trading Arabia sat between two exhausted empires with a hybrid religious vocabulary, and a text arrived claiming to correct the earlier scriptures and to constitute a community with a law.")
w("dharmakirti", "The Commentary on Valid Cognition", "Dharmakirti", 650, "c. 650 AD", "log epi met", "ind", "dignaga",
  "Buddhists arguing against Brahmin realists needed epistemology sharp enough to defend momentariness, and Dharmakirti produced the most technical logic written anywhere before the modern period.")
w("platform-sutra", "The Platform Sutra", "attrib. Huineng", 780, "c. 780 AD", "min rel exi", "chi", "suttas zhuangzi nagarjuna",
  "Buddhism had become an enormous literate monastic institution in Tang China, and a story about an illiterate southerner beating the head monk made sudden insight, not scholarship, the point.")
w("shankara", "The Commentary on the Brahma Sutras", "Adi Shankara", 800, "c. 800 AD", "met epi rel", "ind", "upanishads nagarjuna gita",
  "Buddhism had out-argued Brahmanical philosophy for centuries, so Shankara absorbed its dialectic and used it to defend one reality without a second, which is why rivals called him a crypto-Buddhist.")
w("kindi", "On First Philosophy", "al-Kindi", 850, "c. 850 AD", "met rel sci", "isl", "metaphysics enneads quran",
  "Baghdad's caliphs were paying to have the entire Greek library translated, and the first Arab philosopher had to argue that this imported science was compatible with revelation at all.")
w("saadia", "The Book of Beliefs and Opinions", "Saadia Gaon", 933, "933 AD", "rel epi eth", "jew", "kindi quran torah",
  "Jews in Baghdad were reading Muslim rational theology and losing arguments, so the head of the academy wrote the first systematic Jewish philosophy in Arabic to give them the tools.")
w("farabi", "The Virtuous City", "al-Farabi", 940, "c. 940 AD", "pol met rel", "isl", "republic kindi enneads",
  "Islam had a prophet-legislator and Plato had a philosopher king, and al-Farabi's fusion made prophecy an intellectual achievement rather than a bare miracle.")
w("avicenna", "The Book of Healing", "Ibn Sina", 1027, "1027", "met min sci log", "isl", "farabi metaphysics de-anima",
  "A working court physician and vizier wrote the encyclopedia that made Aristotle a system, distinguished essence from existence, and set the agenda for Latin scholasticism a century before Latin Europe knew his name.")
w("anselm", "The Proslogion", "Anselm of Canterbury", 1078, "1078", "rel log met", "chr", "augustine-free boethius dionysius",
  "Monastic schools had recovered enough logic to want a single argument for God needing no premise from the world, and Anselm produced one from the concept alone that nobody has managed to bury.")
w("ghazali", "The Incoherence of the Philosophers", "al-Ghazali", 1095, "1095", "rel met epi sci", "isl", "avicenna farabi",
  "The most respected theologian in Islam mastered the philosophers' own method to show that on twenty questions they had proved nothing, and in doing so wrote the first real critique of causation.")
w("ghazali-error", "The Deliverance from Error", "al-Ghazali", 1100, "c. 1100", "epi rel exi", "isl", "ghazali sextus",
  "After a breakdown that left him unable to lecture, he wrote the first intellectual autobiography, doubting the senses and reason in turn and finding certainty only in direct experience.")
w("abelard", "Sic et Non", "Peter Abelard", 1120, "c. 1120", "log rel epi", "eur", "isagoge boethius anselm",
  "Cathedral schools had accumulated authorities that contradicted each other, and Abelard lined up 158 such contradictions without resolving them, forcing method to replace citation.")
w("abelard-ethics", "Know Thyself", "Peter Abelard", 1139, "1139", "eth rel", "eur", "abelard confessions",
  "Confession was becoming compulsory and annual, which made the question of what exactly makes an act sinful urgent, and Abelard answered that it is consent and intention, not the deed.")

# ------------------------------------------------------------ the schools ----
w("ibn-tufayl", "Hayy ibn Yaqzan", "Ibn Tufayl", 1160, "c. 1160", "epi rel met", "isl", "avicenna ghazali farabi",
  "To ask whether reason alone reaches the truths of revelation, a philosopher in Almohad Spain invented the thought experiment of a child raised by a gazelle on an empty island, and with it the philosophical novel.")
w("ramanuja", "The Sri Bhashya", "Ramanuja", 1150, "c. 1150", "met rel", "ind", "shankara gita upanishads",
  "Devotional movements needed a God you could love rather than an impersonal absolute, and Ramanuja rewrote Vedanta so that the world and souls are God's real body, not an illusion.")
w("averroes-decisive", "The Decisive Treatise", "Ibn Rushd", 1178, "1178", "rel epi pol", "isl", "ghazali farabi",
  "A judge in Cordoba had to rule on whether studying philosophy was lawful, and answered as a jurist that scripture commands it and that where the two clash, the verse is the thing that must be read allegorically.")
w("averroes-incoherence", "The Incoherence of the Incoherence", "Ibn Rushd", 1180, "1180", "met sci rel", "isl", "ghazali avicenna metaphysics",
  "Ghazali's demolition had been standing unanswered for eighty years and was winning, so Averroes replied line by line and in the process produced the commentaries that Latin Europe read as Aristotle himself.")
w("maimonides", "The Guide for the Perplexed", "Moses Maimonides", 1190, "1190", "rel met log", "jew", "averroes-incoherence farabi torah avicenna",
  "Jewish students trained in Arabic philosophy could no longer read a God with hands and anger, and their physician wrote them a private guide arguing that every such phrase is a concession to the vulgar.")
w("zhuxi", "Reflections on Things at Hand", "Zhu Xi", 1175, "1175", "met eth epi", "chi", "analects mencius iching",
  "Buddhism had held the metaphysical high ground in China for seven centuries, and Zhu Xi took it back by giving Confucian ethics a cosmology of pattern and vital force, then made it the exam syllabus.")
w("ibn-arabi", "The Bezels of Wisdom", "Ibn Arabi", 1229, "1229", "met rel exi", "isl", "ghazali-error enneads quran",
  "Sufi practice had run far ahead of any theory that could hold it, and Ibn Arabi supplied one in which there is only one being and every creature is a name it takes.")
w("grosseteste", "On Light", "Robert Grosseteste", 1225, "c. 1225", "sci met", "ang", "philoponus euclid avicenna",
  "Arabic optics arrived in Oxford together with Aristotle, and a bishop who could do the mathematics proposed that light is the first form of body and that nature should be read geometrically.")
w("dogen", "The Shobogenzo", "Dogen", 1253, "1253", "met exi min rel", "jap", "platform-sutra suttas",
  "A Japanese monk went to China to resolve why practice is needed if everyone already has buddha-nature, came back with the answer that sitting is not a means to enlightenment but its enactment.")
w("bonaventure", "The Journey of the Mind to God", "Bonaventure", 1259, "1259", "rel min met", "chr", "augustine-free dionysius anselm",
  "As Aristotle flooded Paris, the Franciscan minister general answered with an Augustinian route in which the world is a set of signs and the mind climbs through them rather than dissecting them.")
w("summa-gentiles", "The Summa contra Gentiles", "Thomas Aquinas", 1264, "1264", "rel met epi", "chr", "averroes-incoherence maimonides avicenna metaphysics",
  "Missionaries in Spain faced Muslims and Jews who did not accept the Bible, so Aquinas wrote a case that runs on reason alone until the last book, where it hands over to revelation.")
w("opus-majus", "The Opus Majus", "Roger Bacon", 1267, "1267", "sci epi tec", "ang", "grosseteste averroes-incoherence",
  "A friar wrote directly to the pope arguing that the Church was losing ground for want of languages, mathematics and experiment, and made the earliest sustained case for experience over authority.")
w("summa-theologiae", "The Summa Theologiae", "Thomas Aquinas", 1274, "1265 to 1274", "rel met eth pol", "chr", "summa-gentiles nicomachean physics augustine-free",
  "The universities had turned theology into a discipline with a method, and Aquinas built the cathedral version, every question stated with the best objections first, reconciling Aristotle with the faith.")
w("rumi", "The Masnavi", "Jalal al-Din Rumi", 1273, "1273", "rel exi aes", "isl", "ibn-arabi quran",
  "Mongol devastation drove refugees and scholars into Konya, and out of that dislocation came a poem of twenty-five thousand lines arguing that separation itself is the engine of the search.")
w("condemnations", "The Condemnation of 1277", "Etienne Tempier", 1277, "1277", "rel sci met", "chr", "summa-theologiae averroes-incoherence",
  "The bishop of Paris banned 219 propositions to stop Aristotle limiting what God could have done, and the unintended effect was licence to imagine a vacuum, other worlds and a moving earth.")
w("scotus", "The Ordinatio", "John Duns Scotus", 1300, "c. 1300", "met log rel", "eur", "summa-theologiae avicenna condemnations",
  "After 1277 the emphasis moved to God's freedom, and Scotus rebuilt metaphysics around a concept of being that applies to God and creatures alike and around the sheer thisness of an individual.")
w("eckhart", "The German Sermons", "Meister Eckhart", 1320, "c. 1320", "rel met exi", "eur", "dionysius scotus enneads",
  "Preaching to literate laywomen in the vernacular rather than to clerics in Latin, Eckhart said that the ground of the soul and the ground of God are one, and was tried for it.")
w("dante-monarchia", "On Monarchy", "Dante Alighieri", 1313, "c. 1313", "pol rel", "eur", "politics city-of-god summa-theologiae",
  "Exiled by a faction backed by the pope, Dante argued that imperial authority comes straight from God and not through the Church, which is the case for a secular political sphere.")
w("ockham", "The Summa Logicae", "William of Ockham", 1323, "c. 1323", "log met epi", "ang", "scotus isagoge prior-analytics",
  "Scotus had multiplied formal distinctions until the ontology groaned, and Ockham cut it back to individuals and signs, which made logic a theory of language rather than a map of reality.")
w("defensor-pacis", "The Defender of the Peace", "Marsilius of Padua", 1324, "1324", "pol rel", "eur", "politics dante-monarchia",
  "Italian cities were being torn apart by papal interdicts, and Marsilius located all coercive authority in the body of citizens, denying the clergy any earthly jurisdiction whatever.")
w("buridan", "Questions on the Physics", "Jean Buridan", 1350, "c. 1350", "sci met", "eur", "philoponus ockham condemnations",
  "Aristotle's account of a thrown stone never convinced anyone who had thrown one, and Buridan revived impetus as a quantity impressed on the body, three hundred years before momentum.")
w("muqaddimah", "The Muqaddimah", "Ibn Khaldun", 1377, "1377", "soc pol sci", "isl", "averroes-decisive arthashastra",
  "A diplomat who had watched North African dynasties rise and collapse on a four-generation cycle wrote the first attempt to explain history by social forces rather than by the virtue of rulers.")
w("cusa", "On Learned Ignorance", "Nicholas of Cusa", 1440, "1440", "met epi rel sci", "eur", "eckhart dionysius proclus",
  "A churchman who had failed to reunite Greek and Latin Christendom argued that the infinite can only be approached by knowing you do not know it, and casually removed the universe's centre.")

# ------------------------------------------- renaissance and reformation ----
w("ficino", "The Platonic Theology", "Marsilio Ficino", 1482, "1482", "met rel min", "eur", "enneads timaeus cusa",
  "Refugees from fallen Constantinople brought the complete Plato to Florence, and a Medici-funded priest translated it and argued that the soul's immortality is what makes it the hinge of the universe.")
w("pico", "The Oration on the Dignity of Man", "Pico della Mirandola", 1486, "1486", "exi rel eth", "eur", "ficino ibn-arabi",
  "A twenty-three-year-old proposed to debate nine hundred theses from every tradition at once, and prefaced them with the claim that man alone has no fixed nature and must choose what to become.")
w("machiavelli-prince", "The Prince", "Niccolo Machiavelli", 1513, "written 1513", "pol eth", "eur", "thucydides muqaddimah politics",
  "A republican civil servant tortured and sacked by the returning Medici wrote a job application describing how power is actually taken and kept, and severed politics from the virtues for good.")
w("utopia", "Utopia", "Thomas More", 1516, "1516", "pol soc eth", "ang", "republic machiavelli-prince",
  "Enclosure was turning English peasants into hanged vagrants, and More answered with an island of common property described by a traveller whose name means dispenser of nonsense.")
w("luther-theses", "The Ninety-Five Theses", "Martin Luther", 1517, "1517", "rel pol", "eur", "augustine-free ockham",
  "A friar objecting to indulgence sales posted debating points that the new printing presses turned into a European event within weeks, which is the first mass media political crisis.")
w("wang-yangming", "Instructions for Practical Living", "Wang Yangming", 1518, "1518", "eth min epi", "chi", "zhuxi platform-sutra mencius",
  "A general and exiled official found Zhu Xi's programme of investigating external things useless in a jungle posting, and concluded that moral knowledge is innate and inseparable from acting on it.")
w("machiavelli-discourses", "The Discourses on Livy", "Niccolo Machiavelli", 1531, "1531", "pol soc", "eur", "machiavelli-prince cicero-republic politics",
  "The same author's longer and more sincere book argues that conflict between the classes, not harmony, is what kept Rome free, which is republicanism founded on institutionalised antagonism.")
w("bondage-will", "On the Bondage of the Will", "Martin Luther", 1525, "1525", "rel eth met", "eur", "luther-theses augustine-free erasmus-free",
  "Erasmus had finally attacked, and Luther answered that if salvation depended at all on human choice nobody would be saved, splitting the Reformation from humanism permanently.")
w("erasmus-free", "On Free Will", "Erasmus of Rotterdam", 1524, "1524", "rel eth", "eur", "luther-theses abelard-ethics",
  "Pressed by Rome to condemn Luther, the greatest scholar in Europe chose the one issue where he could defend human responsibility without defending indulgences.")
w("calvin", "The Institutes of the Christian Religion", "John Calvin", 1536, "1536", "rel pol eth", "eur", "bondage-will augustine-free",
  "The reform needed a systematic textbook rather than pamphlets, and a French lawyer supplied one so orderly that it organised churches, schools and eventually republics.")
w("vitoria", "On the American Indians", "Francisco de Vitoria", 1539, "1539", "pol eth", "eur", "summa-theologiae",
  "Spain had conquered peoples no ancient authority had described, and a Dominican in Salamanca lectured that they owned their lands by natural right, which is where international law starts.")
w("copernicus", "On the Revolutions of the Heavenly Spheres", "Nicolaus Copernicus", 1543, "1543", "sci met", "eur", "ptolemy cusa buridan",
  "Calendar reform demanded better prediction, and a canon found that putting the sun at the centre made the wandering planets fall into a simple order, at the cost of moving the earth.")
w("las-casas", "In Defence of the Indians", "Bartolome de las Casas", 1550, "1550", "pol eth soc", "eur", "vitoria",
  "A former slave owner turned bishop debated at Valladolid against the claim that American peoples were natural slaves, the first time an empire formally argued about the rights of those it conquered.")
w("bodin", "The Six Books of the Commonwealth", "Jean Bodin", 1576, "1576", "pol", "eur", "defensor-pacis machiavelli-discourses",
  "France was disintegrating in religious civil war, and Bodin answered with sovereignty, one undivided and perpetual power above the law, because a divided command had produced the massacre.")
w("montaigne", "The Essays", "Michel de Montaigne", 1580, "1580", "epi exi eth", "eur", "sextus seneca plutarch-lives",
  "A magistrate retired from a country tearing itself apart over certainties withdrew to a tower, invented a form for watching his own mind change, and asked what do I know.")
w("bruno", "On the Infinite Universe and Worlds", "Giordano Bruno", 1584, "1584", "met sci rel", "eur", "copernicus cusa lucretius",
  "Copernicus had removed the centre and Bruno removed the edge, populating an infinite universe with other suns and worlds, which is one of the things he was burned for.")
w("suarez", "The Metaphysical Disputations", "Francisco Suarez", 1597, "1597", "met log pol", "eur", "summa-theologiae scotus vitoria",
  "Catholic seminaries facing Protestant argument needed metaphysics taught as a subject rather than as commentary, and Suarez wrote the textbook that Descartes and Leibniz actually learned from.")

# a few Roman and Greek entries that later rows lean on
w("plutarch-lives", "The Parallel Lives and the Moralia", "Plutarch", 100, "c. 100 AD", "eth aes soc", "gre", "nicomachean stoic-old",
  "A Greek priest under Roman rule wrote paired biographies to argue that character is the unit of history, and gave every later moralist from Montaigne to Emerson their stock of examples.")
w("diogenes-laertius", "Lives of the Eminent Philosophers", "Diogenes Laertius", 230, "c. 230 AD", "epi soc", "gre", "plutarch-lives epicurus stoic-old",
  "By the third century the schools were old enough to have a history, and a compiler preserved the doctrines and gossip of every one of them, which is why we have Epicurus at all.")
w("aristophanes-clouds", "The Clouds", "Aristophanes", -423, "423 BC", "soc eth aes", "gre", "protagoras",
  "A comic poet put Socrates in a basket teaching students to argue their way out of debts, and the caricature was still doing damage at the trial twenty-four years later.")

# ------------------------------------------- the scientific revolution ----
w("advancement", "The Advancement of Learning", "Francis Bacon", 1605, "1605", "epi sci soc", "ang", "opus-majus montaigne",
  "A lawyer angling for royal patronage argued that knowledge had stalled because it was organised for disputation rather than for use, and proposed a survey of what was actually missing.")
w("kepler", "The New Astronomy", "Johannes Kepler", 1609, "1609", "sci met", "eur", "copernicus ptolemy",
  "Tycho's observations of Mars were eight minutes of arc off any circle, and Kepler trusted the data over two thousand years of assumed perfection and took the ellipse.")
w("assayer", "The Assayer", "Galileo Galilei", 1623, "1623", "sci epi met", "eur", "kepler copernicus democritus",
  "In a quarrel over comets Galileo laid down that the book of nature is written in mathematics and that colour, taste and smell exist only in the sensing animal.")
w("novum-organum", "The New Organon", "Francis Bacon", 1620, "1620", "epi sci", "ang", "advancement prior-analytics",
  "Aristotle's logic could not generate anything new, so Bacon proposed replacing it with tables of instances and a catalogue of the mind's standing biases, and named induction as the engine of progress.")
w("grotius", "On the Law of War and Peace", "Hugo Grotius", 1625, "1625", "pol eth", "eur", "vitoria suarez thucydides",
  "The Thirty Years War was consuming Europe with no shared authority to appeal to, and an exiled Dutch jurist grounded a law between states in nature alone, valid even if there were no God.")
w("new-atlantis", "The New Atlantis", "Francis Bacon", 1627, "1627", "tec soc sci", "ang", "novum-organum utopia",
  "Bacon's last book imagined a state-funded research institution with divided labour and secret laboratories, and the Royal Society was founded thirty-three years later citing it.")
w("dialogue-two-systems", "Dialogue Concerning the Two Chief World Systems", "Galileo Galilei", 1632, "1632", "sci met rel", "eur", "assayer copernicus kepler",
  "Told he could discuss Copernicus hypothetically, Galileo wrote a dialogue in Italian where the losing side speaks for the pope, and the trial that followed defined the science and religion quarrel.")
w("discourse-method", "The Discourse on Method", "Rene Descartes", 1637, "1637", "epi sci min", "eur", "montaigne sextus dialogue-two-systems",
  "Galileo's condemnation had just shown what happens to a physics with no philosophical armour, so Descartes published his method in French, for anyone, and kept the physics quiet.")
w("meditations-fp", "The Meditations on First Philosophy", "Rene Descartes", 1641, "1641", "epi met min", "eur", "discourse-method augustine-free sextus suarez",
  "To beat the sceptics he took their side, doubted everything including his own body, and found one thing left standing, which made the thinking self rather than the world the starting point of modern philosophy.")
w("de-cive", "On the Citizen", "Thomas Hobbes", 1642, "1642", "pol eth", "ang", "grotius machiavelli-prince euclid",
  "As England slid into civil war, Hobbes published the political third of his system first, because it was the part the crisis demanded.")
w("leviathan", "Leviathan", "Thomas Hobbes", 1651, "1651", "pol met min eth", "ang", "de-cive galileo-motion meditations-fp",
  "Having watched a kingdom dissolve, Hobbes built the state out of frightened matter in motion, arguing that any sovereign is better than the war of all against all, and offended every faction at once.")
w("galileo-motion", "The Two New Sciences", "Galileo Galilei", 1638, "1638", "sci", "eur", "dialogue-two-systems buridan",
  "Under house arrest and smuggling the manuscript to Leiden, Galileo wrote the mathematics of falling bodies and materials, which is the physics his cosmology had been missing.")
w("pascal", "The Pensees", "Blaise Pascal", 1670, "1670", "rel exi epi", "eur", "montaigne meditations-fp",
  "A mathematician who had invented probability turned it on belief itself, and left fragments arguing that the heart has reasons reason does not know and that the silence of infinite space terrifies him.")
w("tractatus-theologico", "The Theological-Political Treatise", "Baruch Spinoza", 1670, "1670", "rel pol soc", "jew", "leviathan maimonides descartes-principles",
  "A man expelled from his own synagogue published anonymously that scripture is a historical document, that prophecy is imagination, and that a free state must let people say so.")
w("descartes-principles", "The Principles of Philosophy", "Rene Descartes", 1644, "1644", "sci met", "eur", "meditations-fp galileo-motion",
  "The textbook version, written to displace the Aristotle taught in every college, explaining the whole visible universe as extended matter in vortices with no purposes anywhere in it.")
w("malebranche", "The Search After Truth", "Nicolas Malebranche", 1674, "1674", "met min epi rel", "eur", "meditations-fp augustine-free",
  "Descartes had left mind and body unable to touch, and an Oratorian priest solved it by letting God do all the causing, which makes every event in nature a divine act.")
w("spinoza-ethics", "The Ethics", "Baruch Spinoza", 1677, "published 1677", "met eth rel min", "jew", "descartes-principles tractatus-theologico maimonides",
  "Written in Euclid's format and published only after his death, it identifies God with nature, denies free will and final causes, and ends with a blessedness available to a mind that understands necessity.")
w("principia", "The Mathematical Principles of Natural Philosophy", "Isaac Newton", 1687, "1687", "sci met", "ang", "kepler galileo-motion descartes-principles",
  "Halley asked what curve an inverse square force would give, and the answer turned out to unify falling apples and planets, which is the single most consequential book in the history of science.")
w("locke-essay", "An Essay Concerning Human Understanding", "John Locke", 1690, "1690", "epi min log", "ang", "meditations-fp principia leviathan",
  "A conversation with friends stalled because nobody could say what the mind was equipped to settle, so a physician spent twenty years arguing that it starts empty and that most disputes are about words.")
w("two-treatises", "The Two Treatises of Government", "John Locke", 1689, "1689", "pol eth", "ang", "leviathan grotius vitoria",
  "Written during a plot against a Catholic king and published after he was deposed, it grounds property in labour and makes government a trust that a people may revoke.")
w("locke-toleration", "A Letter Concerning Toleration", "John Locke", 1689, "1689", "pol rel", "ang", "tractatus-theologico two-treatises",
  "A century of religious killing had proved that force cannot produce belief, and Locke drew the institutional conclusion that the magistrate has no business with the care of souls.")
w("bayle", "The Historical and Critical Dictionary", "Pierre Bayle", 1697, "1697", "epi rel soc", "eur", "sextus montaigne locke-toleration",
  "A Huguenot refugee wrote a reference work whose footnotes quietly dismantle every article above them, and it became the most read book in the private libraries of the next century.")

# ------------------------------------------------------- the enlightenment ----
w("leibniz-discourse", "The Discourse on Metaphysics", "G. W. Leibniz", 1686, "1686", "met log rel", "eur", "descartes-principles suarez spinoza-ethics",
  "A diplomat trying to reunite the churches needed a metaphysics both sides could accept, and produced one where every substance contains its whole history and God chose the best of all possible worlds.")
w("leibniz-theodicy", "The Theodicy", "G. W. Leibniz", 1710, "1710", "rel met eth", "eur", "leibniz-discourse bayle augustine-free",
  "Bayle had made the problem of evil the fashionable argument against religion, and Leibniz replied with the only book he published in his lifetime, which Voltaire then ridiculed for fifty years.")
w("berkeley-principles", "The Principles of Human Knowledge", "George Berkeley", 1710, "1710", "met epi min", "ang", "locke-essay malebranche",
  "Locke had left a material substance nobody could perceive, and a young Irish cleric removed it, arguing that to exist is to be perceived and that this is the shortest route back to God.")
w("new-essays", "The New Essays on Human Understanding", "G. W. Leibniz", 1704, "written 1704", "epi min log", "eur", "locke-essay leibniz-discourse",
  "Leibniz wrote a paragraph-by-paragraph reply to Locke arguing that nothing is in the intellect except what was in the senses, apart from the intellect itself, then shelved it when Locke died.")
w("mandeville", "The Fable of the Bees", "Bernard Mandeville", 1714, "1714", "eth soc pol", "ang", "leviathan",
  "A Dutch doctor in commercial London argued in doggerel that private vices are public benefits and that a nation of genuinely virtuous people would be poor, which scandalised everyone and convinced the economists.")
w("monadology", "The Monadology", "G. W. Leibniz", 1714, "1714", "met", "eur", "leibniz-discourse new-essays",
  "In ninety numbered paragraphs Leibniz reduced the universe to windowless perceiving points running in pre-established harmony, the last great rationalist system before Kant took the tools away.")
w("vico", "The New Science", "Giambattista Vico", 1725, "1725", "soc epi met", "eur", "bayle grotius muqaddimah",
  "A poorly paid Neapolitan professor of rhetoric argued against Descartes that we can truly know only what we have made, which means history is more knowable than nature.")
w("amo", "On the Impassivity of the Human Mind", "Anton Wilhelm Amo", 1734, "1734", "min met", "afr", "meditations-fp malebranche",
  "A man taken from the Gold Coast as a child and educated in Germany took his degree by arguing against Descartes that the mind does not sense at all, the body does.")
w("hume-treatise", "A Treatise of Human Nature", "David Hume", 1739, "1739", "epi min met eth", "ang", "locke-essay berkeley-principles bayle newton-optics",
  "A twenty-six-year-old set out to be the Newton of the mind and found that the method dissolves causation, the self and the derivation of ought from is, then watched the book fall dead-born from the press.")
w("montesquieu", "The Spirit of the Laws", "Montesquieu", 1748, "1748", "pol soc", "eur", "machiavelli-discourses two-treatises muqaddimah",
  "A magistrate spent twenty years comparing legal systems and concluded that laws fit climates, economies and manners, and that liberty survives only where power is divided against itself.")
w("hume-enquiry", "An Enquiry Concerning Human Understanding", "David Hume", 1748, "1748", "epi sci rel", "ang", "hume-treatise",
  "Rewriting his failed masterpiece for readers, Hume sharpened the argument that we never observe necessity, only constant conjunction, and added the essay on miracles that made him unemployable.")
w("la-mettrie", "Man a Machine", "Julien Offray de La Mettrie", 1747, "1747", "min met sci", "eur", "descartes-principles leviathan",
  "A military physician who had watched his own reason dissolve in a fever concluded that thought is a property of organised matter, and had to flee to Berlin for saying it.")
w("baumgarten", "The Aesthetica", "Alexander Baumgarten", 1750, "1750", "aes epi", "eur", "monadology poetics",
  "A Wolffian professor noticed that rationalism had no account of the vivid confused knowledge we get from art, named the missing science aesthetics, and gave the field its charter.")
w("encyclopedie", "The Encyclopedie", "Diderot, d'Alembert and others", 1751, "1751 to 1772", "soc tec sci", "eur", "advancement bayle locke-essay",
  "A translation project turned into a twenty-eight-volume conspiracy to reorganise all knowledge without the Church, with cross-references that let readers find the heresy the censor had missed.")
w("smith-sentiments", "The Theory of Moral Sentiments", "Adam Smith", 1759, "1759", "eth soc min", "ang", "hume-treatise mandeville",
  "Commercial society had strangers dealing with strangers, and Smith explained how morality survives it through sympathy and an impartial spectator we build inside ourselves.")
w("candide", "Candide", "Voltaire", 1759, "1759", "rel eth aes", "eur", "leibniz-theodicy bayle",
  "The Lisbon earthquake killed tens of thousands at Mass on All Saints Day, and Voltaire answered the best of all possible worlds with a hundred pages of catastrophe and the advice to cultivate the garden.")
w("rousseau-inequality", "The Discourse on Inequality", "Jean-Jacques Rousseau", 1755, "1755", "pol soc eth", "eur", "leviathan two-treatises montesquieu",
  "Against everyone who read progress as improvement, Rousseau argued that the arts, sciences and property had made humanity worse, and that inequality begins the day someone fences a field.")
w("burke-sublime", "A Philosophical Enquiry into the Sublime and Beautiful", "Edmund Burke", 1757, "1757", "aes min", "ang", "locke-essay baumgarten",
  "A young Irishman in London separated the beautiful, which relaxes, from the sublime, which is terror at a safe distance, and made aesthetics a matter of the nervous system.")
w("social-contract", "The Social Contract", "Jean-Jacques Rousseau", 1762, "1762", "pol", "eur", "rousseau-inequality two-treatises leviathan",
  "Having shown that society corrupts, Rousseau had to show how it could be legitimate, and answered with a general will that obeys only itself, a formula both revolutions and dictatorships would claim.")
w("emile", "Emile", "Jean-Jacques Rousseau", 1762, "1762", "eth soc min", "eur", "rousseau-inequality locke-essay",
  "If institutions corrupt, everything depends on how a child meets them, so Rousseau wrote the book that invented childhood as a stage with its own laws and got itself burned in Paris and Geneva.")
w("beccaria", "On Crimes and Punishments", "Cesare Beccaria", 1764, "1764", "pol eth", "eur", "montesquieu social-contract mandeville",
  "A twenty-six-year-old Milanese argued that torture proves only endurance and that deterrence depends on certainty rather than severity, and within twenty years monarchs were abolishing the rack.")
w("voltaire-dictionary", "The Philosophical Dictionary", "Voltaire", 1764, "1764", "rel soc pol", "eur", "bayle candide locke-toleration",
  "Pocket-sized, alphabetical and anonymous so it could be smuggled, it was designed to be read in an hour and to make the reader unable to take a priest seriously afterwards.")
w("reid", "An Inquiry into the Human Mind", "Thomas Reid", 1764, "1764", "epi min", "ang", "hume-treatise berkeley-principles",
  "A Scottish minister took Hume's conclusions as a reductio of the theory of ideas that produced them, and defended the principles of common sense as things no argument could be more certain than.")
w("holbach", "The System of Nature", "Baron d'Holbach", 1770, "1770", "met sci rel", "eur", "la-mettrie lucretius encyclopedie",
  "Published under a dead man's name, this is the first fully explicit atheism in print, a universe of matter and motion with no soul, no purpose and no God, which frightened even Voltaire.")
w("herder-language", "Treatise on the Origin of Language", "Johann Gottfried Herder", 1772, "1772", "log min soc", "eur", "vico rousseau-inequality",
  "Answering a Berlin prize question, Herder denied that language was either divine or invented and made it grow out of human reflection itself, which ties thought to a particular people's tongue.")
w("wealth-of-nations", "The Wealth of Nations", "Adam Smith", 1776, "1776", "pol soc eth", "ang", "smith-sentiments montesquieu mandeville",
  "Mercantilist states were regulating trade to hoard bullion, and Smith showed that the division of labour and free exchange produce wealth without anyone intending it.")
w("declaration-independence", "The Declaration of Independence", "Thomas Jefferson and the Congress", 1776, "1776", "pol", "ame", "two-treatises social-contract montesquieu",
  "Thirteen colonies needed foreign recognition and so had to justify rebellion to the world, and did it by asserting self-evident rights rather than English liberties.")
w("hume-dialogues", "Dialogues Concerning Natural Religion", "David Hume", 1779, "published 1779", "rel epi", "ang", "hume-enquiry de-natura-deorum",
  "Held back for twenty-five years and published after his death, it takes apart the argument from design just as the design argument was at its most confident.")
w("critique-pure-reason", "The Critique of Pure Reason", "Immanuel Kant", 1781, "1781", "epi met", "eur", "hume-treatise leibniz-discourse principia",
  "Woken from dogmatic slumber by Hume and unwilling to give up Newton's necessity, Kant proposed that the mind supplies the form of experience, which saves science by fencing metaphysics off from things in themselves.")
w("what-is-enlightenment", "An Answer to the Question: What Is Enlightenment?", "Immanuel Kant", 1784, "1784", "pol soc eth", "eur", "critique-pure-reason voltaire-dictionary",
  "A newspaper question let Kant define the age as the exit from a self-imposed immaturity and defend the public use of reason under a king who allowed argument but demanded obedience.")
w("groundwork", "The Groundwork of the Metaphysics of Morals", "Immanuel Kant", 1785, "1785", "eth", "eur", "critique-pure-reason rousseau-inequality",
  "If nature is a closed causal order, morality needs a source outside it, and Kant located it in the form of a rational will legislating for itself, which is autonomy as the ground of all dignity.")
w("critique-practical", "The Critique of Practical Reason", "Immanuel Kant", 1788, "1788", "eth rel", "eur", "groundwork critique-pure-reason",
  "The first critique had made freedom unknowable, so the second argues that the moral law is the one fact of reason that proves it, and postulates God and immortality as its conditions.")
w("bentham", "An Introduction to the Principles of Morals and Legislation", "Jeremy Bentham", 1789, "1789", "eth pol", "ang", "hume-treatise beccaria smith-sentiments",
  "Reformers needed a standard for rewriting a chaotic body of English law, and Bentham gave them one calculation, the greatest happiness, with pain and pleasure as the only real quantities.")

w("newton-optics", "The Opticks", "Isaac Newton", 1704, "1704", "sci epi", "ang", "principia assayer",
  "Written in English with the experiments described so anyone could repeat them, it showed a generation what an experimental science looks like from the inside, and the queries at the back set the research agenda for a century.")

# --------------------------------------------- revolution and idealism ----
w("critique-judgment", "The Critique of Judgment", "Immanuel Kant", 1790, "1790", "aes sci met", "eur", "critique-practical burke-sublime baumgarten",
  "Nature described by physics and freedom demanded by morality had no bridge, and Kant built one out of the two experiences where purpose seems to appear without being asserted, beauty and living organisms.")
w("burke-reflections", "Reflections on the Revolution in France", "Edmund Burke", 1790, "1790", "pol soc", "ang", "montesquieu social-contract burke-sublime",
  "A Whig who had defended the American rebels turned on the French one within a year, arguing that a society is an inheritance and that reasoning from first principles about it is how you get the guillotine.")
w("rights-of-man", "The Rights of Man", "Thomas Paine", 1791, "1791", "pol soc", "ame", "burke-reflections two-treatises declaration-independence",
  "Paine answered Burke in language a labourer could read, sold hundreds of thousands of copies and was convicted of seditious libel in absentia for it.")
w("gouges", "The Declaration of the Rights of Woman", "Olympe de Gouges", 1791, "1791", "pol eth soc", "eur", "declaration-independence social-contract",
  "The Assembly had declared the rights of man and of the citizen and meant it literally, so a playwright rewrote it clause by clause for women, and was guillotined two years later.")
w("wollstonecraft", "A Vindication of the Rights of Woman", "Mary Wollstonecraft", 1792, "1792", "pol eth soc", "ang", "rights-of-man emile locke-essay",
  "Talleyrand's education plan proposed schooling boys and domesticating girls, and Wollstonecraft replied that a mind kept ignorant cannot be virtuous, only obedient.")
w("kant-religion", "Religion within the Boundaries of Mere Reason", "Immanuel Kant", 1793, "1793", "rel eth", "eur", "critique-practical",
  "Kant put revealed religion inside the limits of ethics, was ordered by the Prussian king to stop writing on the subject, and complied only until the king died.")
w("fichte", "The Foundations of the Science of Knowledge", "J. G. Fichte", 1794, "1794", "met epi exi", "eur", "critique-pure-reason critique-practical",
  "Kant's unknowable thing in itself looked like an unpaid debt, so Fichte cancelled it and derived the whole of experience from an I that posits itself, which makes freedom the first fact rather than a postulate.")
w("perpetual-peace", "Perpetual Peace", "Immanuel Kant", 1795, "1795", "pol eth", "eur", "kant-religion groundwork grotius",
  "Written as a mock treaty during the wars after the revolution, it argues that republics with commerce and a federation of states could end war, and it is the ancestor of every international organisation since.")
w("condorcet", "Sketch for a Historical Picture of the Progress of the Human Mind", "Nicolas de Condorcet", 1795, "1795", "soc pol sci", "eur", "encyclopedie montesquieu turgot-progress",
  "Written in hiding while the revolution he had served was hunting him, it is the purest statement of indefinite human progress, finished months before its author died in a cell.")
w("malthus", "An Essay on the Principle of Population", "Thomas Malthus", 1798, "1798", "soc sci pol", "ang", "condorcet wealth-of-nations",
  "A curate answered utopian projections with arithmetic, arguing that population grows faster than food and that misery is therefore structural, which put a hard limit into every later social theory.")
w("schleiermacher", "On Religion: Speeches to its Cultured Despisers", "Friedrich Schleiermacher", 1799, "1799", "rel exi", "eur", "kant-religion spinoza-ethics",
  "Educated Berliners had written religion off as bad metaphysics plus bad ethics, and a young preacher relocated it in a feeling of absolute dependence that neither argument could touch.")
w("schelling", "The System of Transcendental Idealism", "F. W. J. Schelling", 1800, "1800", "met sci aes", "eur", "fichte spinoza-ethics critique-judgment",
  "If Fichte's I makes nature, nature looks arbitrary, so Schelling made mind and nature two expressions of one absolute, and gave art the job of showing what philosophy can only argue.")
w("phenomenology-spirit", "The Phenomenology of Spirit", "G. W. F. Hegel", 1807, "1807", "met epi soc exi", "eur", "fichte schelling critique-pure-reason",
  "Finished as Napoleon's guns fired at Jena, it narrates consciousness working through every inadequate shape of itself, and contains the master and slave passage that the next two centuries kept rewriting.")
w("science-of-logic", "The Science of Logic", "G. W. F. Hegel", 1816, "1812 to 1816", "log met", "eur", "phenomenology-spirit critique-pure-reason",
  "Kant had made the categories a fixed list found by inspection, and Hegel tried to derive them from each other, so that contradiction becomes the engine of thought rather than its failure.")
w("world-as-will", "The World as Will and Representation", "Arthur Schopenhauer", 1818, "1818", "met exi aes eth", "eur", "critique-pure-reason upanishads suttas",
  "The first European to read the Upanishads seriously identified Kant's thing in itself with a blind striving will, concluded that existence is suffering, and sold almost no copies for thirty years.")
w("philosophy-of-right", "The Philosophy of Right", "G. W. F. Hegel", 1821, "1821", "pol eth soc", "eur", "science-of-logic social-contract wealth-of-nations",
  "Restoration Prussia was building a modern bureaucracy, and Hegel argued that freedom is not the absence of constraint but the institutions of family, civil society and state in which a will is at home.")
w("hegel-history", "The Lectures on the Philosophy of History", "G. W. F. Hegel", 1837, "delivered 1822 to 1831", "soc pol rel", "eur", "philosophy-of-right phenomenology-spirit vico",
  "With Europe's map redrawn twice in a generation, Hegel read the whole record as the progress of the consciousness of freedom, which is the most influential and most attacked philosophy of history ever written.")
w("comte", "The Course in Positive Philosophy", "Auguste Comte", 1830, "1830 to 1842", "sci epi soc", "eur", "condorcet encyclopedie hume-enquiry",
  "A secretary to Saint-Simon proposed that every science passes from theological to metaphysical to positive, invented sociology to complete the sequence, and later tried to found a church on it.")
w("tocqueville", "Democracy in America", "Alexis de Tocqueville", 1835, "1835 and 1840", "pol soc", "eur", "montesquieu burke-reflections",
  "A French aristocrat sent to study American prisons came back with the argument that equality of condition is irreversible, and that its danger is not tyranny by a despot but a soft conformity of opinion.")
w("emerson-nature", "Nature", "Ralph Waldo Emerson", 1836, "1836", "met exi aes rel", "ame", "schelling upanishads plutarch-lives",
  "A minister who had resigned rather than serve communion published the manifesto of American transcendentalism, arguing that revelation is available first-hand to anyone standing in a field.")
w("bolzano", "The Theory of Science", "Bernard Bolzano", 1837, "1837", "log epi", "eur", "science-of-logic leibniz-discourse",
  "A Catholic priest removed from his chair for political reasons worked out propositions in themselves and the modern notion of logical consequence, then went unread for sixty years.")
w("proudhon", "What Is Property?", "Pierre-Joseph Proudhon", 1840, "1840", "pol soc eth", "eur", "rousseau-inequality wealth-of-nations",
  "A printer's apprentice answered his own title with property is theft, and gave the first self-described anarchist argument that ownership of what one does not use is the root of the rest.")
w("feuerbach", "The Essence of Christianity", "Ludwig Feuerbach", 1841, "1841", "rel soc min", "eur", "hegel-history xenophanes holbach",
  "The Hegelian left needed to get from spirit back to earth, and Feuerbach did it by reading theology as anthropology, God being the human essence enlarged and projected outward.")
w("emerson-self-reliance", "Self-Reliance", "Ralph Waldo Emerson", 1841, "1841", "eth exi", "ame", "emerson-nature montaigne",
  "A country with no aristocracy and a moving frontier produced the argument that imitation is suicide and that a foolish consistency is the hobgoblin of little minds.")
w("mill-logic", "A System of Logic", "John Stuart Mill", 1843, "1843", "log epi sci", "ang", "hume-enquiry comte bentham",
  "Mill set out to defend a fully empirical account of knowledge, including mathematics, and produced the century's standard treatment of induction and the methods for finding causes.")
w("either-or", "Either/Or", "Soren Kierkegaard", 1843, "1843", "exi eth aes", "eur", "hegel-history socratic-irony",
  "A man who had broken his own engagement staged the choice between an aesthetic life of possibility and an ethical life of commitment, under pseudonyms, so that no reader could take the answer on authority.")
w("fear-trembling", "Fear and Trembling", "Soren Kierkegaard", 1843, "1843", "rel eth exi", "eur", "either-or kant-religion",
  "Against a Christendom where everyone was a Christian by birth certificate, Kierkegaard used Abraham on the mountain to show that faith cannot be assimilated to ethics and cannot be explained to anyone.")
w("stirner", "The Ego and Its Own", "Max Stirner", 1844, "1844", "eth pol exi", "eur", "feuerbach fichte",
  "A Berlin schoolteacher told the Hegelian left that they had replaced God with Man, Humanity and the State, and that all of them were still ghosts, leaving only the unique individual and what he can take.")
w("marx-1844", "The Economic and Philosophic Manuscripts", "Karl Marx", 1844, "written 1844", "soc pol exi", "eur", "feuerbach philosophy-of-right wealth-of-nations",
  "A young editor banned from journalism read the British economists in Paris and found alienation, the worker made poorer by the thing he makes, then left the notebooks unpublished for ninety years.")
w("german-ideology", "The German Ideology", "Karl Marx and Friedrich Engels", 1846, "written 1846", "soc pol epi", "eur", "marx-1844 feuerbach stirner hegel-history",
  "Settling accounts with their former philosophical conscience, Marx and Engels inverted Hegel so that life determines consciousness, and abandoned the manuscript to the gnawing criticism of the mice.")

w("turgot-progress", "On the Successive Advances of the Human Mind", "A. R. J. Turgot", 1750, "1750", "soc sci", "eur", "vico bayle",
  "A future finance minister, still a student of theology, gave the first clear statement that the whole human race advances through stages, which is the idea Condorcet and Comte would build on.")
w("socratic-irony", "On the Concept of Irony", "Soren Kierkegaard", 1841, "1841", "exi log aes", "eur", "apology hegel-history",
  "A dissertation on Socrates written while Hegelianism owned the Danish university, arguing that irony is a position that clears ground without standing anywhere, which is where its author then had to stand.")

# ------------------------------------------------ industry and suspicion ----
w("communist-manifesto", "The Communist Manifesto", "Karl Marx and Friedrich Engels", 1848, "1848", "pol soc", "eur", "german-ideology proudhon",
  "Commissioned by a small London society weeks before revolutions broke out across Europe, it compressed a theory of history into a pamphlet ending in an instruction.")
w("civil-disobedience", "Civil Disobedience", "Henry David Thoreau", 1849, "1849", "pol eth", "ame", "emerson-self-reliance",
  "Jailed for a night over a poll tax he would not pay to a government waging war on Mexico and holding slaves, Thoreau argued that a just man's place under an unjust state is prison.")
w("douglass-july", "What to the Slave Is the Fourth of July?", "Frederick Douglass", 1852, "1852", "pol eth soc", "afr", "declaration-independence civil-disobedience",
  "Invited to celebrate independence by a country that legally owned his relatives, an escaped slave turned the founding documents into the prosecution's evidence.")
w("walden", "Walden", "Henry David Thoreau", 1854, "1854", "exi eth aes", "ame", "civil-disobedience emerson-nature",
  "As railways and factories reorganised New England, a man built a cabin to find out experimentally how little a life actually requires and how much of the rest is bought with time.")
w("boole", "An Investigation of the Laws of Thought", "George Boole", 1854, "1854", "log", "ang", "prior-analytics euclid",
  "A self-taught schoolmaster wrote logic as algebra, which is the moment reasoning became something a machine could in principle perform.")
w("origin-species", "On the Origin of Species", "Charles Darwin", 1859, "1859", "sci met rel", "ang", "malthus principia",
  "Twenty years of delay ended when a letter from Wallace arrived with the same idea, and the result removed design from biology and put humanity inside nature rather than above it.")
w("on-liberty", "On Liberty", "John Stuart Mill", 1859, "1859", "pol soc eth", "ang", "tocqueville bentham mill-logic",
  "With the franchise widening, Mill's fear moved from kings to majorities, and he defended one principle, that power over an adult is only legitimate to prevent harm to others.")
w("utilitarianism", "Utilitarianism", "John Stuart Mill", 1863, "1863", "eth", "ang", "bentham on-liberty smith-sentiments",
  "Bentham's calculus was being mocked as a doctrine fit for pigs, so Mill answered with higher and lower pleasures and a proof of the principle that philosophers have picked at ever since.")
w("notes-underground", "Notes from Underground", "Fyodor Dostoevsky", 1864, "1864", "exi pol min", "rus", "stirner social-contract",
  "Against Russian radicals promising a rational society, a spiteful clerk in a basement insists he would smash the crystal palace just to prove he is not a piano key.")
w("capital", "Capital, Volume One", "Karl Marx", 1867, "1867", "soc pol sci", "eur", "communist-manifesto wealth-of-nations science-of-logic",
  "Twenty years in the British Museum reading factory inspectors' reports produced an anatomy of the commodity, surplus value and the working day, written as both economics and indictment.")
w("subjection-women", "The Subjection of Women", "John Stuart Mill", 1869, "1869", "pol eth soc", "ang", "wollstonecraft on-liberty",
  "Written with Harriet Taylor's arguments throughout, it makes the legal subordination of women the last surviving relic of the law of the strongest in a society that claims to have abolished it.")
w("descent-man", "The Descent of Man", "Charles Darwin", 1871, "1871", "sci eth min", "ang", "origin-species smith-sentiments",
  "Having avoided the subject for twelve years, Darwin applied his own theory to humans and derived the moral sense itself from social instincts, which is the first evolutionary ethics.")
w("birth-tragedy", "The Birth of Tragedy", "Friedrich Nietzsche", 1872, "1872", "aes met exi", "eur", "world-as-will",
  "A twenty-seven-year-old professor of classics argued that Greek art was born from the collision of order and intoxication and that Socrates killed it, which ended his academic career.")
w("bakunin", "Statism and Anarchy", "Mikhail Bakunin", 1873, "1873", "pol soc", "rus", "proudhon communist-manifesto",
  "Expelled from the International by Marx, Bakunin predicted that a workers' state would produce a new ruling class of ex-workers, which is the anarchist objection that the next century tested.")
w("brentano", "Psychology from an Empirical Standpoint", "Franz Brentano", 1874, "1874", "min epi log", "eur", "de-anima descartes-principles",
  "As psychology went to the laboratory, a former priest defined the mental by intentionality, that thoughts are always about something, and handed phenomenology its founding concept.")
w("fixation-belief", "The Fixation of Belief", "Charles Sanders Peirce", 1877, "1877", "epi log sci", "ame", "mill-logic origin-species boole",
  "A working scientist compared four ways of settling opinion and argued that only the method of science lets the result be corrected by something outside the believer.")
w("how-to-make-ideas-clear", "How to Make Our Ideas Clear", "C. S. Peirce", 1878, "1878", "epi log", "ame", "fixation-belief",
  "Peirce proposed that the whole meaning of a concept is the practical difference it would make, which is the pragmatic maxim, later borrowed and softened by James.")
w("begriffsschrift", "The Begriffsschrift", "Gottlob Frege", 1879, "1879", "log", "eur", "boole euclid bolzano",
  "To settle whether arithmetic rests on logic alone, Frege invented quantifiers and variables, the first genuinely new logic since Aristotle, and almost nobody read it for twenty years.")
w("human-all-too-human", "Human, All Too Human", "Friedrich Nietzsche", 1878, "1878", "eth soc epi", "eur", "birth-tragedy origin-species",
  "Breaking with Wagner and with metaphysics at once, Nietzsche switched to aphorisms and began asking not whether beliefs are true but what kind of person needs them.")
w("brothers-karamazov", "The Brothers Karamazov", "Fyodor Dostoevsky", 1880, "1880", "rel eth exi pol", "rus", "notes-underground feuerbach",
  "A father's murder becomes the frame for the sharpest statement of the problem of evil ever put in fiction, and for the warning that if God is dead everything is permitted.")
w("gay-science", "The Gay Science", "Friedrich Nietzsche", 1882, "1882", "exi rel eth", "eur", "human-all-too-human feuerbach",
  "In a Europe that still went to church but no longer believed, Nietzsche had a madman announce that we have killed God and ask who will wipe the blood off us.")
w("dilthey", "Introduction to the Human Sciences", "Wilhelm Dilthey", 1883, "1883", "soc epi", "eur", "vico hegel-history comte",
  "Positivism was annexing history to natural science, and Dilthey answered that we explain nature but we understand mind, which needs a different method and gives hermeneutics its charter.")
w("zarathustra", "Thus Spoke Zarathustra", "Friedrich Nietzsche", 1883, "1883 to 1885", "exi eth aes", "eur", "gay-science world-as-will",
  "Written in ten-day bursts by a sick man with no readers, it puts the overman, the eternal return and the death of God in the mouth of a prophet parodying scripture.")
w("mach", "The Science of Mechanics", "Ernst Mach", 1883, "1883", "sci epi", "eur", "hume-enquiry comte",
  "Mach reread Newton historically and argued that absolute space and time are metaphysical residue, an objection that Einstein later said had made relativity thinkable.")
w("foundations-arithmetic", "The Foundations of Arithmetic", "Gottlob Frege", 1884, "1884", "log met epi", "eur", "begriffsschrift mill-logic",
  "Attacking psychologism and Mill's pebbles, Frege insisted that numbers are objective without being physical, and that meaning must be sought in the context of a whole sentence.")
w("beyond-good-evil", "Beyond Good and Evil", "Friedrich Nietzsche", 1886, "1886", "eth epi pol", "eur", "zarathustra human-all-too-human",
  "Nietzsche turned on philosophy itself, arguing that every great system is the involuntary memoir of its author and that the will to truth has never been examined.")
w("genealogy-morals", "On the Genealogy of Morals", "Friedrich Nietzsche", 1887, "1887", "eth soc rel", "eur", "beyond-good-evil descent-man",
  "Three essays asking where our moral vocabulary came from, arguing that the slave revolt in morals invented guilt out of debt and made weakness a merit.")
w("bergson-time", "Time and Free Will", "Henri Bergson", 1889, "1889", "min met exi", "eur", "critique-pure-reason mach",
  "Psychophysics was measuring sensations, and Bergson objected that lived duration is not a line of measurable instants, which puts freedom back where clock time had removed it.")
w("james-psychology", "The Principles of Psychology", "William James", 1890, "1890", "min epi", "ame", "brentano origin-species how-to-make-ideas-clear",
  "Twelve years of work in the first American psychology laboratory produced the stream of consciousness, the account of habit, and the admission that the discipline had no laws yet.")
w("rerum-novarum", "Rerum Novarum", "Pope Leo XIII", 1891, "1891", "pol eth rel soc", "chr", "capital summa-theologiae",
  "With socialists organising the industrial poor and liberals denying there was a problem, the papacy affirmed both private property and a living wage, founding Catholic social teaching.")
w("sense-reference", "On Sense and Reference", "Gottlob Frege", 1892, "1892", "log", "eur", "foundations-arithmetic",
  "Two names for one planet cannot mean the same thing or an astronomical discovery would be trivial, and the distinction Frege drew to fix that organised a century of philosophy of language.")
w("durkheim-rules", "The Rules of Sociological Method", "Emile Durkheim", 1895, "1895", "soc sci", "eur", "comte montesquieu",
  "To get a chair for a discipline that did not exist, Durkheim insisted that social facts are things, external to individuals and coercive, which cannot be explained by psychology.")
w("will-to-believe", "The Will to Believe", "William James", 1896, "1896", "epi rel", "ame", "james-psychology how-to-make-ideas-clear pascal",
  "Against the rule that belief must always wait for evidence, James argued that some questions are live, forced and momentous, and that refusing to decide is itself a decision.")
w("durkheim-suicide", "Suicide", "Emile Durkheim", 1897, "1897", "soc sci", "eur", "durkheim-rules",
  "Choosing the most private act imaginable, Durkheim showed with statistics that its rate tracks social integration, which was the field's proof that society is a real object of study.")

# --------------------------------------- crisis and the analytic turn ----
w("interpretation-dreams", "The Interpretation of Dreams", "Sigmund Freud", 1899, "1899", "min soc", "eur", "genealogy-morals brentano",
  "A Viennese neurologist treating hysteria with talk concluded that the mind is mostly not conscious and that its hidden part can be read, which relocated the self behind its own back.")
w("logical-investigations", "The Logical Investigations", "Edmund Husserl", 1900, "1900 to 1901", "epi log min", "eur", "brentano foundations-arithmetic",
  "A mathematician convinced by Frege that logic cannot be psychology turned instead to describing what an act of meaning is, and founded phenomenology by insisting on going back to the things themselves.")
w("varieties-religious", "The Varieties of Religious Experience", "William James", 1902, "1902", "rel min", "ame", "will-to-believe james-psychology",
  "James studied conversion and mysticism as data rather than as doctrine, treating the sick soul and the healthy mind as psychological types with different needs.")
w("souls-black-folk", "The Souls of Black Folk", "W. E. B. Du Bois", 1903, "1903", "soc pol exi", "afr", "hegel-history james-psychology douglass-july",
  "Reconstruction had been rolled back and segregation legalised, and Du Bois named double consciousness, the sense of always seeing yourself through the eyes of a contemptuous other.")
w("principia-ethica", "Principia Ethica", "G. E. Moore", 1903, "1903", "eth log", "ang", "utilitarianism sense-reference",
  "Moore argued that good is a simple indefinable property and that every attempt to reduce it to natural facts commits a fallacy, which set analytic ethics on a metaethical track for fifty years.")
w("principles-mathematics", "The Principles of Mathematics", "Bertrand Russell", 1903, "1903", "log met", "ang", "foundations-arithmetic principia-ethica",
  "Russell announced the logicist programme and, in an appendix, the paradox he had found in it, which forced the entire foundations of mathematics to be rebuilt.")
w("protestant-ethic", "The Protestant Ethic and the Spirit of Capitalism", "Max Weber", 1905, "1905", "soc rel pol", "eur", "capital durkheim-suicide",
  "Against a purely economic explanation of capitalism, Weber traced its discipline to Calvinist anxiety about salvation, and warned that what began as a calling had become an iron cage.")
w("on-denoting", "On Denoting", "Bertrand Russell", 1905, "1905", "log", "ang", "sense-reference principles-mathematics",
  "By analysing the present king of France away into quantifiers, Russell showed that grammatical form hides logical form, which became the founding technique of analytic philosophy.")
w("relativity", "On the Electrodynamics of Moving Bodies", "Albert Einstein", 1905, "1905 and 1916", "sci met", "eur", "mach principia",
  "Maxwell's equations and Newton's mechanics disagreed about light, and a patent clerk resolved it by giving up absolute simultaneity, which broke the Kantian claim that space and time are fixed forms of intuition.")
w("creative-evolution", "Creative Evolution", "Henri Bergson", 1907, "1907", "met sci exi", "eur", "bergson-time origin-species",
  "Darwinism explained adaptation but looked mechanical, and Bergson answered with a vital impulse and the charge that the intellect is built for handling solids, not for understanding life.")
w("pragmatism", "Pragmatism", "William James", 1907, "1907", "epi", "ame", "how-to-make-ideas-clear will-to-believe",
  "Lecturing to a general audience, James defined truth as what works in the way of belief, which made him famous and made Peirce rename his own position out of embarrassment.")
w("hind-swaraj", "Hind Swaraj", "Mohandas Gandhi", 1909, "1909", "pol eth soc", "ind", "civil-disobedience gita walden",
  "Written in ten days on a ship, it argues that India's problem is not British rule but modern civilisation itself, and that only non-violent means can produce a non-violent end.")
w("principia-mathematica", "Principia Mathematica", "Whitehead and Russell", 1910, "1910 to 1913", "log", "ang", "principles-mathematics begriffsschrift",
  "Three volumes and hundreds of pages to prove that one and one make two, undertaken to rebuild mathematics on logic after the paradox, and the model of rigour for everything after.")
w("nishida", "An Inquiry into the Good", "Nishida Kitaro", 1911, "1911", "min met exi", "jap", "james-psychology dogen platform-sutra",
  "Japan had imported Western philosophy wholesale in forty years, and Nishida wrote the first original response, starting from pure experience prior to the split between subject and object.")
w("problems-philosophy", "The Problems of Philosophy", "Bertrand Russell", 1912, "1912", "epi met", "ang", "on-denoting locke-essay",
  "A shilling paperback that taught two generations what analytic philosophy was, and drew the distinction between knowledge by acquaintance and knowledge by description.")
w("ideas-i", "Ideas Pertaining to a Pure Phenomenology", "Edmund Husserl", 1913, "1913", "min epi met", "eur", "logical-investigations meditations-fp",
  "Husserl introduced the bracketing of existence questions so that consciousness could be described exactly as it presents itself, and lost half his followers by sounding like an idealist.")
w("unamuno", "The Tragic Sense of Life", "Miguel de Unamuno", 1913, "1913", "exi rel", "eur", "fear-trembling james-psychology",
  "A Spain in decline and a rector who could neither believe nor stop wanting to made the conflict itself the subject, the man of flesh and bone against his own reason.")
w("saussure", "The Course in General Linguistics", "Ferdinand de Saussure", 1916, "1916", "log soc", "eur", "herder-language",
  "Assembled by students from lecture notes after his death, it argued that a sign is arbitrary and gets its value only from its differences from other signs, which is the seed of structuralism.")
w("state-revolution", "The State and Revolution", "V. I. Lenin", 1917, "1917", "pol soc", "rus", "capital communist-manifesto bakunin",
  "Written in hiding weeks before he took power, it argues that the existing state cannot be captured and must be smashed, and that it will wither away afterwards.")
w("science-vocation", "Science as a Vocation", "Max Weber", 1917, "1917", "sci epi soc", "eur", "protestant-ethic gay-science",
  "Speaking to students returning from the trenches, Weber described a world disenchanted by its own rationalisation, where science can tell you how but never whether it is worth doing.")
w("aurobindo", "The Life Divine", "Sri Aurobindo", 1919, "1914 to 1919", "met rel exi", "ind", "upanishads creative-evolution shankara",
  "A revolutionary who left politics for a Pondicherry ashram read evolution back into Vedanta, arguing that matter is spirit on the way up rather than the illusion Shankara had called it.")
w("tractatus", "The Tractatus Logico-Philosophicus", "Ludwig Wittgenstein", 1921, "1921", "log met", "ang", "principia-mathematica sense-reference",
  "Drafted in the trenches and in a prison camp, seventy-five pages claim to solve every philosophical problem by showing that most of them are attempts to say what can only be shown.")
w("barth-romans", "The Epistle to the Romans", "Karl Barth", 1922, "second edition 1922", "rel", "eur", "fear-trembling schleiermacher",
  "A village pastor whose liberal teachers had all signed the Kaiser's war manifesto concluded that a God continuous with human culture is no God, and dropped a bombshell on the theologians' playground.")
w("political-theology", "Political Theology", "Carl Schmitt", 1922, "1922", "pol", "eur", "leviathan bodin",
  "In a republic governing by emergency decree, Schmitt defined the sovereign as whoever decides on the exception, and claimed that modern political concepts are secularised theological ones.")
w("i-and-thou", "I and Thou", "Martin Buber", 1923, "1923", "exi rel eth", "jew", "feuerbach fear-trembling",
  "Against a world of objects to be used, Buber distinguished two basic ways of relating and argued that the whole of a person is present only in the second.")
w("history-class-consciousness", "History and Class Consciousness", "Georg Lukacs", 1923, "1923", "soc pol epi", "eur", "capital phenomenology-spirit protestant-ethic",
  "The revolutions outside Russia had failed, and Lukacs explained it with reification, the way capitalism makes relations between people look like properties of things.")
w("cassirer", "The Philosophy of Symbolic Forms", "Ernst Cassirer", 1925, "1923 to 1929", "soc epi aes", "eur", "critique-pure-reason saussure",
  "Cassirer widened Kant's question from science to myth, language and art, arguing that each is a form through which humans give the world shape rather than a failed attempt at physics.")
w("being-and-time", "Being and Time", "Martin Heidegger", 1927, "1927", "met exi min", "eur", "ideas-i fear-trembling gay-science",
  "Published to secure a chair, it dropped consciousness for a being already thrown into a world, doing things with tools and running towards its own death, and reset European philosophy.")
w("aufbau", "The Logical Structure of the World", "Rudolf Carnap", 1928, "1928", "epi log sci", "eur", "tractatus principia-mathematica mach",
  "The Vienna Circle wanted a philosophy as public and cumulative as physics, and Carnap tried to construct every concept from a base of elementary experience by explicit definition.")
w("process-reality", "Process and Reality", "A. N. Whitehead", 1929, "1929", "met sci", "ang", "principia-mathematica relativity creative-evolution",
  "The mathematician who had co-written Principia concluded that the new physics needed events rather than substances, and built the last great speculative system in English.")
w("revolt-masses", "The Revolt of the Masses", "Jose Ortega y Gasset", 1930, "1930", "soc pol", "eur", "tocqueville gay-science",
  "As mass parties filled European streets, Ortega described a new human type who takes the achievements of civilisation as natural facts and feels entitled to have opinions without earning them.")
w("civilization-discontents", "Civilization and Its Discontents", "Sigmund Freud", 1930, "1930", "soc min eth", "eur", "interpretation-dreams genealogy-morals",
  "Fifteen years after the trenches, Freud argued that culture is bought by permanent renunciation and that the aggression it dams up returns as guilt.")
w("godel", "On Formally Undecidable Propositions", "Kurt Godel", 1931, "1931", "log met", "eur", "principia-mathematica begriffsschrift",
  "A twenty-five-year-old proved that any consistent system strong enough for arithmetic contains truths it cannot prove, which ended the programme Principia Mathematica existed to complete.")
w("gramsci", "The Prison Notebooks", "Antonio Gramsci", 1935, "written 1929 to 1935", "pol soc", "eur", "history-class-consciousness capital machiavelli-prince",
  "A communist deputy imprisoned by Mussolini asked why the workers had not revolted, and answered with hegemony, rule by consent manufactured in schools, churches and newspapers.")
w("tarski-truth", "The Concept of Truth in Formalized Languages", "Alfred Tarski", 1933, "1933", "log", "eur", "godel principia-mathematica",
  "Tarski showed that truth for a language can be defined rigorously only from outside it, which rescued the concept for logic and set the shape of every later semantic theory.")
w("kelsen", "The Pure Theory of Law", "Hans Kelsen", 1934, "1934", "pol log", "eur", "bentham political-theology",
  "The architect of Austria's constitution tried to describe law with nothing borrowed from morals or sociology, a hierarchy of norms resting on one presupposed basic norm.")
w("logic-scientific-discovery", "The Logic of Scientific Discovery", "Karl Popper", 1934, "1934", "sci epi", "ang", "aufbau hume-enquiry relativity",
  "Watching Marxists and Freudians explain everything while Einstein risked a prediction that could have failed, Popper made falsifiability rather than confirmation the mark of science.")
w("mumford-technics", "Technics and Civilization", "Lewis Mumford", 1934, "1934", "tec soc", "ame", "capital new-atlantis",
  "The first serious history of the machine as a cultural fact, arguing that the clock and not the steam engine is the key machine of the industrial age.")
w("ambedkar", "Annihilation of Caste", "B. R. Ambedkar", 1936, "1936", "pol soc eth rel", "ind", "hind-swaraj on-liberty suttas",
  "An undelivered speech, cancelled by the hosts who had invited him, argues that caste cannot be reformed because it is a religious doctrine, and that political freedom without it is worthless.")
w("language-truth-logic", "Language, Truth and Logic", "A. J. Ayer", 1936, "1936", "log met epi", "ang", "aufbau tractatus hume-enquiry",
  "A twenty-five-year-old brought the Vienna Circle to Britain in readable English, announcing that any statement neither analytic nor verifiable is literally meaningless, ethics and theology included.")
w("crisis-european-sciences", "The Crisis of the European Sciences", "Edmund Husserl", 1936, "1936", "sci epi soc", "eur", "ideas-i being-and-time",
  "Banned from his own university as a Jew, Husserl argued that science had forgotten the lived world it came from, and that this forgetting was part of Europe's collapse.")
w("computable-numbers", "On Computable Numbers", "Alan Turing", 1936, "1936", "tec log min", "ang", "godel principia-mathematica boole",
  "To settle a question in logic Turing had to define what a mechanical procedure is, and the imaginary machine he defined it with turned out to be the specification for the computer.")
w("benjamin-artwork", "The Work of Art in the Age of Mechanical Reproduction", "Walter Benjamin", 1936, "1936", "aes tec soc", "eur", "history-class-consciousness cassirer",
  "Film and photography had made the unique original obsolete, and Benjamin argued that the aura was gone, that this was political, and that fascism was answering it by aestheticising war.")
w("mao-contradiction", "On Contradiction", "Mao Zedong", 1937, "1937", "met pol", "chi", "science-of-logic state-revolution",
  "Written in a cave in Yan'an for a peasant army, it recasts dialectics as a practical instruction for identifying which of several conflicts is the one to act on now.")
w("keynes-general", "The General Theory of Employment, Interest and Money", "John Maynard Keynes", 1936, "1936", "pol soc sci", "ang", "wealth-of-nations principia-ethica",
  "Mass unemployment refused to clear itself for a decade, and Keynes argued that an economy can sit indefinitely below full employment, which makes the state's spending a permanent instrument.")
w("theses-history", "Theses on the Philosophy of History", "Walter Benjamin", 1940, "1940", "soc pol rel", "eur", "benjamin-artwork gramsci",
  "Written after the Hitler-Stalin pact and months before its author's suicide at the border, it attacks progress itself with the image of an angel blown backwards into the future.")

# ------------------------------------------------------- after the war ----
w("myth-sisyphus", "The Myth of Sisyphus", "Albert Camus", 1942, "1942", "exi eth", "eur", "being-and-time gay-science fear-trembling",
  "Written under occupation, it opens by calling suicide the only serious philosophical problem and answers that the absurd is a reason to live without appeal, not a reason to stop.")
w("being-nothingness", "Being and Nothingness", "Jean-Paul Sartre", 1943, "1943", "exi met min", "eur", "being-and-time ideas-i meditations-fp",
  "A prisoner of war turned teacher wrote six hundred pages arguing that consciousness is a nothingness which must invent itself, and that we lie about this constantly.")
w("road-to-serfdom", "The Road to Serfdom", "F. A. Hayek", 1944, "1944", "pol soc epi", "ang", "wealth-of-nations on-liberty",
  "An Austrian in wartime London argued that planning cannot use knowledge that exists only dispersed among individuals, and that the attempt hands power to whoever is willing to use it.")
w("dialectic-enlightenment", "The Dialectic of Enlightenment", "Horkheimer and Adorno", 1944, "1944", "soc aes tec", "eur", "history-class-consciousness civilization-discontents genealogy-morals",
  "Two exiles in Los Angeles asked why an age of reason had produced the camps, and answered that reason bent on domination turns on the people it was supposed to free.")
w("great-transformation", "The Great Transformation", "Karl Polanyi", 1944, "1944", "soc pol", "eur", "capital protestant-ethic",
  "Polanyi argued that a self-regulating market is an artificial construction imposed by states, and that the fascism of the 1930s was society's counter-movement against it.")
w("theory-of-games", "The Theory of Games and Economic Behavior", "von Neumann and Morgenstern", 1944, "1944", "log pol eth", "ame", "leviathan bentham",
  "War planning demanded a mathematics of situations where the best move depends on what the other side does, and the result gave every later social science its model of rational choice.")
w("hempel-confirmation", "Studies in the Logic of Confirmation", "Carl Hempel", 1945, "1945", "epi sci log", "ame", "logic-scientific-discovery aufbau",
  "Trying to formalise how evidence supports a hypothesis, Hempel found that a green shirt confirms that all ravens are black, and the paradox has resisted repair ever since.")
w("open-society", "The Open Society and Its Enemies", "Karl Popper", 1945, "1945", "pol soc", "ang", "logic-scientific-discovery republic hegel-history",
  "Written in New Zealand as his war effort, it traces totalitarianism to Plato, Hegel and Marx, and replaces the question of who should rule with how to remove rulers without bloodshed.")
w("phenomenology-perception", "The Phenomenology of Perception", "Maurice Merleau-Ponty", 1945, "1945", "min met epi", "eur", "ideas-i being-nothingness",
  "Against a subject that is either pure consciousness or pure mechanism, Merleau-Ponty put the lived body first, so that perception is something a body does before anyone thinks about it.")
w("existentialism-humanism", "Existentialism Is a Humanism", "Jean-Paul Sartre", 1946, "1946", "exi eth", "eur", "being-nothingness myth-sisyphus",
  "A public lecture in liberated Paris defending the new philosophy against charges of despair, and the source of the formula that existence precedes essence.")
w("letter-humanism", "The Letter on Humanism", "Martin Heidegger", 1947, "1947", "met exi", "eur", "being-and-time existentialism-humanism",
  "Banned from teaching for his Nazi rectorship, Heidegger answered Sartre by denying he was an existentialist at all and turning from the human subject towards language as the house of being.")
w("ethics-ambiguity", "The Ethics of Ambiguity", "Simone de Beauvoir", 1947, "1947", "eth exi pol", "eur", "being-nothingness myth-sisyphus",
  "Sartre had promised an ethics and never delivered one, and Beauvoir wrote it, arguing that freedom is only real when it wills the freedom of others.")
w("gravity-grace", "Gravity and Grace", "Simone Weil", 1947, "1947", "rel eth exi", "eur", "gita phaedo civil-disobedience",
  "A philosopher who had worked in a factory and starved herself in sympathy with occupied France left notebooks arguing that attention is the rarest form of generosity and that God withdraws in order to make room.")
w("cybernetics", "Cybernetics", "Norbert Wiener", 1948, "1948", "tec sci min", "ame", "computable-numbers theory-of-games",
  "Anti-aircraft prediction taught Wiener that a gunner, a servo and a nervous system are all doing the same thing, and he named the science of control and communication in the animal and the machine.")
w("shannon", "A Mathematical Theory of Communication", "Claude Shannon", 1948, "1948", "tec log", "ame", "boole computable-numbers",
  "Bell Labs needed to know the limits of a telephone line, and Shannon answered by separating information from meaning entirely and measuring it in bits.")
w("second-sex", "The Second Sex", "Simone de Beauvoir", 1949, "1949", "soc pol exi eth", "eur", "ethics-ambiguity phenomenology-perception subjection-women",
  "Asked to write something about herself, Beauvoir found she first had to say what a woman is, and concluded that one is not born but becomes one, which founded modern feminist theory.")
w("sand-county", "A Sand County Almanac", "Aldo Leopold", 1949, "1949", "eth sci", "ame", "walden origin-species",
  "A forester who had shot the wolves and watched the deer strip the mountain argued for a land ethic that extends moral standing to soil, water and communities of species.")
w("human-action", "Human Action", "Ludwig von Mises", 1949, "1949", "soc pol epi", "eur", "road-to-serfdom wealth-of-nations",
  "Mises grounded economics in the logic of purposive action rather than in statistics, and argued that a socialist planner cannot calculate because without prices there is nothing to calculate with.")
w("concept-of-mind", "The Concept of Mind", "Gilbert Ryle", 1949, "1949", "min log", "ang", "tractatus being-and-time",
  "Ryle attacked the ghost in the machine as a category mistake, arguing that mental terms describe dispositions to behave rather than events in a private theatre.")
w("origins-totalitarianism", "The Origins of Totalitarianism", "Hannah Arendt", 1951, "1951", "pol soc", "eur", "revolt-masses dialectic-enlightenment being-and-time",
  "A stateless refugee asked what was new about Nazi and Soviet rule and found it in terror aimed at superfluous people, made possible by imperialism and the collapse of the nation state.")
w("turing-test", "Computing Machinery and Intelligence", "Alan Turing", 1950, "1950", "min tec", "ang", "computable-numbers concept-of-mind cybernetics",
  "Turing replaced the unanswerable question of whether machines think with an operational one about whether a judge could tell, and answered every objection in advance.")
w("two-dogmas", "Two Dogmas of Empiricism", "W. V. O. Quine", 1951, "1951", "log epi met", "ame", "aufbau language-truth-logic tarski-truth",
  "Quine attacked the analytic and synthetic distinction that logical positivism rested on, and left a holism where no single statement faces the tribunal of experience alone.")
w("the-rebel", "The Rebel", "Albert Camus", 1951, "1951", "pol eth exi", "eur", "myth-sisyphus origins-totalitarianism",
  "Camus argued that revolutions which justify present murder by future justice betray the rebellion that started them, and it ended his friendship with Sartre in public.")
w("black-skin-white-masks", "Black Skin, White Masks", "Frantz Fanon", 1952, "1952", "soc exi pol", "afr", "phenomenology-perception being-nothingness souls-black-folk",
  "A Martinican psychiatrist in France described what colonial racism does inside a person's own body image, using phenomenology on the experience of being looked at.")
w("new-science-politics", "The New Science of Politics", "Eric Voegelin", 1952, "1952", "pol rel", "ame", "origins-totalitarianism city-of-god",
  "Voegelin read modern mass movements as gnostic religions promising heaven inside history, which is his answer to why secular politics keeps producing apocalyptic cults.")
w("philosophical-investigations", "The Philosophical Investigations", "Ludwig Wittgenstein", 1953, "published 1953", "log min epi", "ang", "tractatus concept-of-mind",
  "Wittgenstein spent twenty years dismantling his own first book, replacing the picture theory with meaning as use, language games, and the argument that a private language is impossible.")
w("natural-right-history", "Natural Right and History", "Leo Strauss", 1953, "1953", "pol eth epi", "ame", "open-society nicomachean political-theology",
  "A German Jewish emigre argued that the social sciences' refusal to judge between regimes had left liberal democracy unable to say why it was better than what had driven him out.")
w("question-technology", "The Question Concerning Technology", "Martin Heidegger", 1954, "1954", "tec met", "eur", "letter-humanism being-and-time",
  "Heidegger argued that technology is not a set of tools but a way of disclosing the world in which everything, rivers and people included, shows up as a standing reserve to be ordered.")
w("technological-society", "The Technological Society", "Jacques Ellul", 1954, "1954", "tec soc", "eur", "question-technology mumford-technics",
  "A French Protestant lawyer in the resistance argued that technique, the search for the one most efficient method, has become autonomous and now selects the ends as well as the means.")
w("fact-fiction-forecast", "Fact, Fiction and Forecast", "Nelson Goodman", 1955, "1955", "epi log", "ame", "hume-enquiry hempel-confirmation",
  "Goodman invented a predicate that fits all evidence so far and predicts the opposite, showing that induction needs a reason to prefer some predicates, which nothing in logic supplies.")
w("eros-civilization", "Eros and Civilization", "Herbert Marcuse", 1955, "1955", "soc min pol", "ame", "civilization-discontents dialectic-enlightenment marx-1844",
  "Marcuse argued that Freud's necessary repression had become surplus repression kept in place by an economy that no longer needed it, which gave the coming counterculture its theory.")
w("empiricism-philosophy-mind", "Empiricism and the Philosophy of Mind", "Wilfrid Sellars", 1956, "1956", "min epi", "ame", "two-dogmas philosophical-investigations",
  "Sellars named the myth of the given, the idea that experience hands us something already justified, and put knowledge inside a social space of giving and asking for reasons.")
w("syntactic-structures", "Syntactic Structures", "Noam Chomsky", 1957, "1957", "log min", "ame", "panini computable-numbers",
  "Behaviourism could not explain sentences nobody had ever heard, and Chomsky answered with a generative grammar, reopening the case for innate structure in the mind.")
w("intention", "Intention", "Elizabeth Anscombe", 1957, "1957", "min eth", "ang", "philosophical-investigations nicomachean",
  "Anscombe asked what makes a bodily movement an action and answered that it is the description under which the agent knows what they are doing without observing it.")
w("modern-moral-philosophy", "Modern Moral Philosophy", "Elizabeth Anscombe", 1958, "1958", "eth", "ang", "intention nicomachean principia-ethica",
  "Anscombe argued that obligation is a leftover from a divine law nobody believes in any more, and that we should drop it and go back to virtue, which restarted a whole field.")
w("two-concepts-liberty", "Two Concepts of Liberty", "Isaiah Berlin", 1958, "1958", "pol eth", "ang", "on-liberty open-society hegel-history",
  "In the middle of the Cold War Berlin separated freedom from interference from freedom as self-mastery, and argued that the second has a habit of ending in someone else deciding what your real self wants.")
w("human-condition", "The Human Condition", "Hannah Arendt", 1958, "1958", "pol soc exi", "eur", "origins-totalitarianism nicomachean being-and-time",
  "Arendt separated labour, work and action, and argued that a society organised entirely around consumption has lost the public space where anyone could appear and be remembered.")
w("personal-knowledge", "Personal Knowledge", "Michael Polanyi", 1958, "1958", "epi sci", "ang", "logic-scientific-discovery philosophical-investigations",
  "A working chemist argued that science runs on tacit knowledge that no rulebook contains, and that the ideal of impersonal objectivity misdescribes what scientists actually do.")
w("individuals", "Individuals", "P. F. Strawson", 1959, "1959", "met log", "ang", "philosophical-investigations critique-pure-reason",
  "Strawson revived metaphysics inside analytic philosophy by describing the framework we actually use, in which persons and material bodies are the basic particulars.")
w("truth-and-method", "Truth and Method", "Hans-Georg Gadamer", 1960, "1960", "epi soc aes", "eur", "being-and-time dilthey",
  "Gadamer defended prejudice as the condition of understanding rather than its enemy, arguing that we always read from inside a tradition and that this is why reading works at all.")
w("word-and-object", "Word and Object", "W. V. O. Quine", 1960, "1960", "log epi met", "ame", "two-dogmas philosophical-investigations",
  "The linguist in the field cannot tell whether the native means rabbit or undetached rabbit part, and Quine used that to argue that reference itself is indeterminate.")
w("totality-infinity", "Totality and Infinity", "Emmanuel Levinas", 1961, "1961", "eth met rel", "eur", "being-and-time i-and-thou ideas-i",
  "A survivor whose family was killed argued that ontology has been a philosophy of power, and that the face of another person is a command that comes before any theory of being.")
w("wretched-earth", "The Wretched of the Earth", "Frantz Fanon", 1961, "1961", "pol soc", "afr", "black-skin-white-masks phenomenology-spirit",
  "Written while dying of leukaemia during the Algerian war, it analyses colonial violence and the trap waiting for the national bourgeoisie that inherits the state.")
w("concept-of-law", "The Concept of Law", "H. L. A. Hart", 1961, "1961", "pol log", "ang", "kelsen bentham philosophical-investigations",
  "Hart replaced law as the sovereign's threat with a union of primary and secondary rules, and separated the question of what law is from whether it is just.")
w("madness-civilization", "Madness and Civilization", "Michel Foucault", 1961, "1961", "soc min pol", "eur", "genealogy-morals dialectic-enlightenment",
  "Foucault traced how the mad stopped being part of the town and became patients, and used it to show that reason defined itself by what it locked up.")
w("how-to-do-things-words", "How to Do Things with Words", "J. L. Austin", 1962, "1962", "log", "ang", "philosophical-investigations",
  "Austin pointed out that saying I promise is not describing anything, and the resulting theory of speech acts turned a large part of language into a form of action.")
w("structure-scientific-revolutions", "The Structure of Scientific Revolutions", "Thomas Kuhn", 1962, "1962", "sci epi soc", "ame", "logic-scientific-discovery personal-knowledge philosophical-investigations",
  "A physicist who had to teach history found that scientists in different eras were not asking the same questions, and produced paradigms, normal science and the claim that revolutions are not cumulative.")
w("silent-spring", "Silent Spring", "Rachel Carson", 1962, "1962", "eth sci soc", "ame", "sand-county",
  "Post-war chemistry had put DDT everywhere with no one checking, and a marine biologist's book made the environment a political object and got her called hysterical by the industry.")
w("savage-mind", "The Savage Mind", "Claude Levi-Strauss", 1962, "1962", "soc min", "eur", "saussure durkheim-rules",
  "Levi-Strauss argued that so-called primitive classification is as rigorous as science, just aimed at the sensible rather than the abstract, which removed the ladder anthropology had been standing on.")
w("eichmann-jerusalem", "Eichmann in Jerusalem", "Hannah Arendt", 1963, "1963", "eth pol", "eur", "human-condition origins-totalitarianism",
  "Sent to cover a trial, Arendt found a careerist rather than a monster and coined the banality of evil, which cost her many friendships and started a fifty-year argument.")
w("gettier", "Is Justified True Belief Knowledge?", "Edmund Gettier", 1963, "1963", "epi", "ame", "theaetetus problems-philosophy",
  "Three pages by an assistant professor who needed a publication destroyed the definition of knowledge that had stood since Plato, and generated a literature that is still running.")
w("actions-reasons-causes", "Actions, Reasons, and Causes", "Donald Davidson", 1963, "1963", "min log", "ame", "intention concept-of-mind",
  "Against the orthodoxy that reasons cannot be causes, Davidson argued that a reason explains an action precisely by being its cause, which put action theory back inside the natural world.")
w("artworld", "The Artworld", "Arthur Danto", 1964, "1964", "aes", "ame", "philosophical-investigations",
  "Warhol's Brillo boxes looked exactly like the boxes in the stockroom, and Danto concluded that what makes something art is an atmosphere of theory, not anything you can see.")
w("one-dimensional-man", "One-Dimensional Man", "Herbert Marcuse", 1964, "1964", "soc pol tec", "ame", "eros-civilization dialectic-enlightenment technological-society",
  "Affluence had bought off the working class, and Marcuse argued that advanced industrial society contains dissent by satisfying needs it manufactures, leaving no outside to criticise from.")
w("understanding-media", "Understanding Media", "Marshall McLuhan", 1964, "1964", "tec soc aes", "ame", "mumford-technics benjamin-artwork",
  "Television was rewiring a generation, and McLuhan argued that the content of a medium distracts from the medium, which is the part that actually changes the scale and pace of human affairs.")

w("order-of-things", "The Order of Things", "Michel Foucault", 1966, "1966", "epi soc log", "eur", "madness-civilization structure-scientific-revolutions savage-mind",
  "Foucault argued that each period has an underlying order deciding what can count as knowledge, and ended by predicting that man, a recent invention, would be erased like a face in sand.")
w("negative-dialectics", "Negative Dialectics", "Theodor Adorno", 1966, "1966", "met soc epi", "eur", "dialectic-enlightenment science-of-logic",
  "Adorno tried to write a dialectics that never closes, on the ground that any system which reconciles its contradictions is repeating the violence that Auschwitz made unignorable.")
w("society-of-spectacle", "The Society of the Spectacle", "Guy Debord", 1967, "1967", "soc tec aes", "eur", "history-class-consciousness one-dimensional-man understanding-media",
  "Two hundred and twenty-one theses arguing that in a consumer economy life has been replaced by its representation, published a year before the students tore up Paris quoting it.")
w("of-grammatology", "Of Grammatology", "Jacques Derrida", 1967, "1967", "log met", "eur", "saussure being-and-time logical-investigations",
  "Derrida argued that Western philosophy has always treated speech as present and writing as a fallen copy, and that the hierarchy will not hold, which is deconstruction as a reading technique.")
w("foot-double-effect", "The Problem of Abortion and the Doctrine of Double Effect", "Philippa Foot", 1967, "1967", "eth", "ang", "modern-moral-philosophy intention",
  "Foot invented the runaway tram to test whether killing and letting die really differ, and accidentally created the most abused thought experiment in the discipline.")
w("truth-and-meaning", "Truth and Meaning", "Donald Davidson", 1967, "1967", "log", "ame", "tarski-truth word-and-object",
  "Davidson proposed that a theory of meaning for a language just is a Tarskian theory of truth for it, which set the programme for formal semantics.")
w("lynn-white", "The Historical Roots of Our Ecologic Crisis", "Lynn White", 1967, "1967", "eth rel tec", "ame", "silent-spring question-technology",
  "A medieval historian argued in Science that Western Christianity's licence to subdue the earth is the deepest cause of the ecological crisis, and started theology's environmental turn.")
w("difference-repetition", "Difference and Repetition", "Gilles Deleuze", 1968, "1968", "met", "eur", "world-as-will spinoza-ethics genealogy-morals",
  "Deleuze tried to build a metaphysics where difference comes first and identity is the derived effect, reversing the priority that had held since Plato.")
w("knowledge-human-interests", "Knowledge and Human Interests", "Jurgen Habermas", 1968, "1968", "epi soc", "eur", "dialectic-enlightenment interpretation-dreams structure-scientific-revolutions",
  "Habermas argued that different kinds of knowledge answer to different human interests, technical control, mutual understanding and emancipation, which rescued critical theory from Adorno's dead end.")
w("languages-of-art", "Languages of Art", "Nelson Goodman", 1968, "1968", "aes log", "ame", "fact-fiction-forecast artworld",
  "Goodman treated pictures as symbol systems rather than resemblances, and asked what makes a forgery worse than an original when no one can tell them apart.")
w("on-certainty", "On Certainty", "Ludwig Wittgenstein", 1969, "written 1950 to 1951", "epi", "ang", "philosophical-investigations reid",
  "Working in his last months on Moore's proof of an external world, Wittgenstein argued that some propositions are not known but stand fast, forming the riverbed that doubting itself needs.")
w("sovereignty-of-good", "The Sovereignty of Good", "Iris Murdoch", 1970, "1970", "eth aes", "ang", "modern-moral-philosophy gravity-grace phaedo",
  "Against an ethics of choices at moments, Murdoch argued that the moral work is the constant loving attention that decides what you can even see when the moment comes.")
w("aesthetic-theory", "Aesthetic Theory", "Theodor Adorno", 1970, "1970", "aes soc", "eur", "negative-dialectics benjamin-artwork",
  "Left unfinished at his death, it defends art that refuses to communicate on the ground that in an administered world only what resists consumption can still tell the truth.")
w("lakatos", "Falsification and the Methodology of Scientific Research Programmes", "Imre Lakatos", 1970, "1970", "sci epi", "ang", "logic-scientific-discovery structure-scientific-revolutions",
  "Popper was too strict and Kuhn too permissive, so Lakatos moved the unit of appraisal to a research programme judged over time by whether it keeps predicting new facts.")
w("theory-of-justice", "A Theory of Justice", "John Rawls", 1971, "1971", "pol eth", "ame", "social-contract groundwork theory-of-games",
  "Utilitarianism had governed Anglophone political thought for a century, and Rawls displaced it by asking what rules you would pick if you did not know who you would be.")
w("frankfurt-freedom", "Freedom of the Will and the Concept of a Person", "Harry Frankfurt", 1971, "1971", "min eth", "ame", "actions-reasons-causes spinoza-ethics",
  "Frankfurt located personhood in caring about what you want to want, which gave the free will debate a way forward that does not depend on whether determinism is true.")
w("defense-abortion", "A Defense of Abortion", "Judith Jarvis Thomson", 1971, "1971", "eth", "ame", "foot-double-effect theory-of-justice",
  "Thomson granted the fetus a right to life and argued the conclusion still does not follow, using an unconscious violinist plugged into your kidneys, and invented applied ethics as a genre.")
w("deschooling", "Deschooling Society", "Ivan Illich", 1971, "1971", "soc tec pol", "ame", "technological-society one-dimensional-man",
  "A priest working in Latin America argued that institutions built to deliver a good end up monopolising it, so schools teach mainly that learning is something done to you by professionals.")
w("anti-oedipus", "Anti-Oedipus", "Deleuze and Guattari", 1972, "1972", "min soc pol", "eur", "difference-repetition interpretation-dreams capital",
  "After the failure of 1968 two authors asked why people fight for their own repression, and answered by taking desire out of the family triangle and putting it in the social field.")
w("violence-sacred", "Violence and the Sacred", "Rene Girard", 1972, "1972", "soc rel eth", "eur", "genealogy-morals savage-mind",
  "Girard argued that desire is copied from other people, that this makes conflict inevitable, and that archaic religion solved it by killing one victim everyone could agree on.")
w("naess-deep-ecology", "The Shallow and the Deep Ecology Movement", "Arne Naess", 1973, "1973", "eth met sci", "eur", "sand-county lynn-white spinoza-ethics",
  "A Norwegian mountaineer distinguished fixing pollution from changing what counts as valuable, and gave the second position a name and a metaphysics.")
w("counterfactuals", "Counterfactuals", "David Lewis", 1973, "1973", "log met", "ame", "leibniz-discourse word-and-object",
  "To analyse what would have happened, Lewis used similarity between possible worlds, then took the further step of insisting those worlds are as real as this one.")
w("judgment-uncertainty", "Judgment under Uncertainty: Heuristics and Biases", "Kahneman and Tversky", 1974, "1974", "min epi soc", "ame", "theory-of-games fact-fiction-forecast",
  "Two psychologists showed experimentally that people violate the axioms of rational choice in predictable ways, which pulled the ideal reasoner out of economics and ethics alike.")
w("what-is-it-like-bat", "What Is It Like to Be a Bat?", "Thomas Nagel", 1974, "1974", "min met", "ame", "concept-of-mind empiricism-philosophy-mind",
  "As physicalism looked settled, Nagel pointed out that no amount of third-person description tells you what echolocation feels like, and put subjectivity back on the table permanently.")
w("anarchy-state-utopia", "Anarchy, State, and Utopia", "Robert Nozick", 1974, "1974", "pol eth", "ame", "theory-of-justice two-treatises",
  "Written down the hall from Rawls as a direct answer, it argues that any pattern of distribution can only be maintained by continuous interference with what people freely do.")
w("otherwise-than-being", "Otherwise than Being", "Emmanuel Levinas", 1974, "1974", "eth met", "eur", "totality-infinity of-grammatology",
  "Answering Derrida's charge that his first book still used the language of ontology, Levinas pushed responsibility back before consciousness, into a substitution for the other.")
w("against-method", "Against Method", "Paul Feyerabend", 1975, "1975", "sci epi", "eur", "structure-scientific-revolutions lakatos",
  "Feyerabend went through the actual history and found no rule that had not been productively broken, concluding that the only principle that does not inhibit progress is anything goes.")
w("animal-liberation", "Animal Liberation", "Peter Singer", 1975, "1975", "eth", "ame", "bentham utilitarianism defense-abortion",
  "Singer applied the utilitarian requirement that equal interests count equally, found no principled line at the species boundary, and gave a movement its argument.")
w("discipline-punish", "Discipline and Punish", "Michel Foucault", 1975, "1975", "pol soc min", "eur", "order-of-things madness-civilization",
  "Foucault traced how punishment moved from the scaffold to the timetable, and used Bentham's prison design to describe a power that works by making people watch themselves.")
w("meaning-of-meaning", "The Meaning of 'Meaning'", "Hilary Putnam", 1975, "1975", "log min met", "ame", "word-and-object naming-necessity",
  "Putnam imagined a twin earth where water is a different chemical, and concluded that meanings just are not in the head, which tied language to the world rather than to the speaker.")
w("sociobiology", "Sociobiology", "E. O. Wilson", 1975, "1975", "sci eth soc", "ame", "descent-man theory-of-games",
  "An entomologist extended evolutionary explanation of social behaviour up to the human chapter, and the fight over that chapter set the terms of the nature and nurture wars.")
w("selfish-gene", "The Selfish Gene", "Richard Dawkins", 1976, "1976", "sci met soc", "ang", "origin-species sociobiology theory-of-games",
  "Dawkins reframed evolution from the gene's point of view, which explained altruism between relatives and introduced the meme as a second replicator.")
w("history-sexuality", "The History of Sexuality, Volume One", "Michel Foucault", 1976, "1976", "soc pol min", "eur", "discipline-punish interpretation-dreams",
  "Against the story that the Victorians silenced sex, Foucault showed they would not shut up about it, and described a power that produces identities rather than merely forbidding acts.")
w("taking-rights-seriously", "Taking Rights Seriously", "Ronald Dworkin", 1977, "1977", "pol eth", "ame", "concept-of-law theory-of-justice",
  "Against Hart, Dworkin argued that law contains principles as well as rules, so a hard case has a right answer and judges are not legislating when they find it.")
w("orientalism", "Orientalism", "Edward Said", 1978, "1978", "soc pol epi", "ame", "discipline-punish gramsci wretched-earth",
  "Said showed that the scholarship which described the East was inseparable from the power that governed it, and founded postcolonial studies with the demonstration.")
w("mirror-of-nature", "Philosophy and the Mirror of Nature", "Richard Rorty", 1979, "1979", "epi met", "ame", "two-dogmas philosophical-investigations empiricism-philosophy-mind",
  "Rorty argued that the whole project of grounding knowledge rests on a metaphor of the mind reflecting reality, and suggested philosophy should give it up and become conversation.")
w("postmodern-condition", "The Postmodern Condition", "Jean-Francois Lyotard", 1979, "1979", "epi soc tec", "eur", "structure-scientific-revolutions of-grammatology society-of-spectacle",
  "Commissioned as a report on knowledge for a Quebec government, it defined the postmodern as incredulity toward the big stories, and noticed that knowledge was becoming a saleable commodity.")
w("imperative-responsibility", "The Imperative of Responsibility", "Hans Jonas", 1979, "1979", "eth tec", "eur", "question-technology silent-spring being-and-time",
  "A student of Heidegger who had fought against Germany argued that technology gives our acts effects across centuries, so ethics needs a new imperative aimed at people not yet born.")
w("naming-necessity", "Naming and Necessity", "Saul Kripke", 1972, "delivered 1970, book 1980", "log met", "ame", "sense-reference word-and-object",
  "Delivered without notes at thirty, these lectures separated the necessary from the a priori, made names rigid designators, and brought essentialism back from the dead.")
w("minds-brains-programs", "Minds, Brains, and Programs", "John Searle", 1980, "1980", "min tec", "ame", "turing-test computable-numbers",
  "Searle put a man in a room following Chinese instruction books to argue that running the right program is not sufficient for understanding, and the room has been argued about ever since.")
w("thousand-plateaus", "A Thousand Plateaus", "Deleuze and Guattari", 1980, "1980", "met soc tec", "eur", "anti-oedipus difference-repetition",
  "A book designed to be read in any order, whose rhizome, nomad and assemblage gave the next forty years of theory its vocabulary for things without a centre.")

# ------------------------------------------------------- the present ----
w("communicative-action", "The Theory of Communicative Action", "Jurgen Habermas", 1981, "1981", "soc pol log", "eur", "knowledge-human-interests how-to-do-things-words protestant-ethic",
  "Habermas relocated reason in the conditions of ordinary agreement, arguing that anyone who argues at all has already accepted rules that a system of pure power could never satisfy.")
w("after-virtue", "After Virtue", "Alasdair MacIntyre", 1981, "1981", "eth soc", "ang", "modern-moral-philosophy nicomachean genealogy-morals",
  "MacIntyre argued that modern moral debate is interminable because we inherited fragments of a tradition without the framework that made them mean anything, and proposed going back to Aristotle.")
w("simulacra", "Simulacra and Simulation", "Jean Baudrillard", 1981, "1981", "soc tec aes", "eur", "society-of-spectacle understanding-media",
  "As media saturated everyday life Baudrillard argued that copies had stopped referring to originals at all, and that we now live inside a model with no territory under it.")
w("reason-truth-history", "Reason, Truth and History", "Hilary Putnam", 1981, "1981", "epi met log", "ame", "meaning-of-meaning mirror-of-nature",
  "Putnam turned against his own realism, argued that brains in a vat could not truthfully say they were brains in a vat, and defended a truth internal to a scheme of description.")
w("poverty-famines", "Poverty and Famines", "Amartya Sen", 1981, "1981", "pol eth soc", "ind", "theory-of-justice malthus",
  "Sen showed that the great famines happened without any fall in food supply, which moves the explanation from nature to entitlements and makes starvation a political fact.")
w("time-and-narrative", "Time and Narrative", "Paul Ricoeur", 1983, "1983 to 1985", "exi soc epi", "eur", "truth-and-method being-and-time confessions",
  "Ricoeur argued that the gap between lived time and clock time is bridged by telling stories, which is how a life becomes something a person can have rather than merely undergo.")
w("reasons-and-persons", "Reasons and Persons", "Derek Parfit", 1984, "1984", "eth min met", "ang", "hume-treatise suttas theory-of-justice",
  "Parfit used teleportation and split brains to argue that personal identity is not what matters, and then showed that our duties to future generations break every theory we have.")
w("cyborg-manifesto", "A Cyborg Manifesto", "Donna Haraway", 1985, "1985", "tec soc pol", "ame", "second-sex thousand-plateaus discipline-punish",
  "Haraway took the boundary breakdowns of late twentieth century biology and machinery as a resource for feminism rather than a threat, and wrote a manifesto for hybrids over purity.")
w("ethics-limits-philosophy", "Ethics and the Limits of Philosophy", "Bernard Williams", 1985, "1985", "eth", "ang", "utilitarianism groundwork nicomachean",
  "Williams argued that both utilitarianism and Kantianism ask people to abandon the particular attachments that give them a reason to go on at all, and that ethical theory itself is the mistake.")
w("amusing-ourselves", "Amusing Ourselves to Death", "Neil Postman", 1985, "1985", "tec soc pol", "ame", "understanding-media society-of-spectacle",
  "Postman argued that Huxley rather than Orwell had it right, and that a medium built for entertainment cannot carry a serious public argument no matter what is put on it.")
w("view-from-nowhere", "The View from Nowhere", "Thomas Nagel", 1986, "1986", "min met epi eth", "ame", "what-is-it-like-bat reasons-and-persons",
  "Nagel argued that the conflict between seeing yourself as one person among others and seeing the world from inside your own life is not a mistake to be fixed but the permanent shape of the problem.")
w("plurality-worlds", "On the Plurality of Worlds", "David Lewis", 1986, "1986", "met log", "ame", "counterfactuals naming-necessity",
  "Lewis defended the claim that other possible worlds exist exactly as this one does, on the ground that the theoretical work it does is worth the ontological cost.")
w("fragility-goodness", "The Fragility of Goodness", "Martha Nussbaum", 1986, "1986", "eth aes", "ame", "nicomachean ethics-limits-philosophy",
  "Reading tragedy alongside Aristotle, Nussbaum argued that a good life is exposed to luck by the very things that make it good, and that trying to close that exposure impoverishes it.")
w("sublime-object-ideology", "The Sublime Object of Ideology", "Slavoj Zizek", 1989, "1989", "soc pol min", "eur", "history-class-consciousness interpretation-dreams german-ideology",
  "Written as communism collapsed, it argued that ideology is not false consciousness but something we practise while knowing better, using psychoanalysis to explain why knowing does not free us.")
w("crenshaw-intersection", "Demarginalizing the Intersection of Race and Sex", "Kimberle Crenshaw", 1989, "1989", "pol soc eth", "ame", "second-sex souls-black-folk orientalism",
  "Courts kept dismissing discrimination suits by black women because the harm fitted neither the race nor the sex category, and Crenshaw named the structural blind spot intersectionality.")
w("sources-of-self", "Sources of the Self", "Charles Taylor", 1989, "1989", "exi eth soc", "ame", "after-virtue truth-and-method hegel-history",
  "Taylor wrote the history of how we came to be selves with inner depths, arguing that modern identity is held up by moral sources its owners have mostly forgotten.")
w("gender-trouble", "Gender Trouble", "Judith Butler", 1990, "1990", "soc pol min", "ame", "history-sexuality second-sex how-to-do-things-words",
  "Butler argued that gender is not expressed by acts but produced by their repetition, which turned the category feminism organised around into the thing to be explained.")
w("consciousness-explained", "Consciousness Explained", "Daniel Dennett", 1991, "1991", "min tec", "ame", "concept-of-mind turing-test what-is-it-like-bat",
  "Dennett attacked the idea of a place in the brain where it all comes together, and argued that the felt unity of experience is a useful story the system tells about itself.")
w("never-been-modern", "We Have Never Been Modern", "Bruno Latour", 1991, "1991", "sci soc tec", "eur", "structure-scientific-revolutions savage-mind",
  "Latour argued that the modern settlement, nature over here and society over there, was never how anything actually worked, and that hybrids like the ozone hole make the pretence unsustainable.")
w("end-of-history", "The End of History and the Last Man", "Francis Fukuyama", 1992, "1992", "pol soc", "ame", "hegel-history natural-right-history",
  "Written as the Soviet Union dissolved, it argued that liberal democracy had won the argument about legitimacy, and its title has been quoted against it ever since.")
w("making-it-explicit", "Making It Explicit", "Robert Brandom", 1994, "1994", "log epi min", "ame", "empiricism-philosophy-mind philosophical-investigations science-of-logic",
  "Brandom built meaning out of the social practice of keeping score on what people are committed to and entitled to, which is semantics grounded in a normative game rather than in reference.")
w("homo-sacer", "Homo Sacer", "Giorgio Agamben", 1995, "1995", "pol met", "eur", "political-theology origins-totalitarianism discipline-punish",
  "Agamben argued that the camp, not the city, is the hidden model of modern politics, because sovereignty has always worked by producing a life that can be killed without it counting as murder.")
w("facing-up-consciousness", "Facing Up to the Problem of Consciousness", "David Chalmers", 1995, "1995", "min met", "ame", "what-is-it-like-bat consciousness-explained",
  "Chalmers separated the easy problems of explaining function from the hard problem of why any of it is accompanied by experience, and named the thing everyone had been arguing about.")
w("clash-civilizations", "The Clash of Civilizations", "Samuel Huntington", 1996, "1996", "pol soc", "ame", "end-of-history orientalism",
  "Against Fukuyama, Huntington predicted that the next conflicts would run along cultural fault lines rather than ideological ones, a thesis that got much louder after 2001.")
w("sources-normativity", "The Sources of Normativity", "Christine Korsgaard", 1996, "1996", "eth", "ame", "groundwork ethics-limits-philosophy",
  "Korsgaard asked what gives an obligation its grip on someone who asks why bother, and answered from the reflective structure of a mind that has to endorse its own reasons.")
w("racial-contract", "The Racial Contract", "Charles Mills", 1997, "1997", "pol soc eth", "afr", "theory-of-justice social-contract crenshaw-intersection",
  "Mills argued that the social contract tradition had a second unwritten contract running alongside it about who counts as a person, and that ignoring it is not an accident but a requirement.")
w("republicanism", "Republicanism", "Philip Pettit", 1997, "1997", "pol", "ang", "two-concepts-liberty machiavelli-discourses",
  "Pettit revived a third concept of liberty as non-domination, arguing that a slave with a kind master is still unfree even when nobody interferes with him.")
w("extended-mind", "The Extended Mind", "Clark and Chalmers", 1998, "1998", "min tec", "ame", "facing-up-consciousness concept-of-mind cybernetics",
  "If a notebook does what memory does, the authors asked why the skull should be the boundary, and gave cognitive science a reason to look at tools and environments.")
w("what-we-owe", "What We Owe to Each Other", "T. M. Scanlon", 1998, "1998", "eth", "ame", "theory-of-justice sources-normativity",
  "Scanlon grounded right and wrong in principles no one could reasonably reject, which makes morality a matter of justifiability to each person rather than of aggregate good.")
w("development-as-freedom", "Development as Freedom", "Amartya Sen", 1999, "1999", "pol eth soc", "ind", "poverty-famines theory-of-justice",
  "Sen argued that development is the expansion of what people are actually able to do and be, which displaced income per head as the measure and produced the capability approach.")
w("point-of-equality", "What Is the Point of Equality?", "Elizabeth Anderson", 1999, "1999", "pol eth", "ame", "theory-of-justice racial-contract development-as-freedom",
  "Anderson attacked egalitarians who wanted to compensate people for bad luck, arguing that equality is about ending oppression between people rather than evening up a cosmic ledger.")
w("natural-goodness", "Natural Goodness", "Philippa Foot", 2001, "2001", "eth sci", "ang", "modern-moral-philosophy foot-double-effect nicomachean",
  "Foot argued that judging a person good works like judging an oak healthy, a claim about a kind of living thing, which puts ethics back inside natural history without reducing it to feeling.")
w("being-no-one", "Being No One", "Thomas Metzinger", 2003, "2003", "min sci", "eur", "consciousness-explained facing-up-consciousness",
  "Working from phantom limbs and out of body experiences, Metzinger argued that nobody has ever been a self, only a model of one the brain cannot see through.")
w("philosophy-of-information", "The Philosophy of Information", "Luciano Floridi", 2011, "2011", "tec epi met", "eur", "shannon extended-mind computable-numbers",
  "Floridi argued that information is now the level at which the old questions have to be asked, and proposed an ethics in which informational entities as such can be harmed.")
w("thinking-fast-slow", "Thinking, Fast and Slow", "Daniel Kahneman", 2011, "2011", "min epi", "ame", "judgment-uncertainty",
  "Forty years of experiments gathered into two systems, one fast and confident and usually wrong in describable ways, which changed how policy, law and medicine treat human judgement.")
w("on-what-matters", "On What Matters", "Derek Parfit", 2011, "2011", "eth met", "ang", "reasons-and-persons what-we-owe sources-normativity",
  "Parfit spent two volumes arguing that Kantians, contractualists and consequentialists have been climbing the same mountain from different sides, and that if there are no objective reasons nothing matters.")
w("burnout-society", "The Burnout Society", "Byung-Chul Han", 2010, "2010", "soc tec exi", "eur", "discipline-punish society-of-spectacle",
  "Han argued that the disciplinary society of prohibitions has been replaced by an achievement society where people exploit themselves voluntarily, which produces depression rather than resistance.")
w("superintelligence", "Superintelligence", "Nick Bostrom", 2014, "2014", "tec eth met", "ang", "turing-test imperative-responsibility minds-brains-programs",
  "As machine learning started working, Bostrom argued that a system optimising a goal we specified badly is the default outcome rather than a science fiction plot, and put alignment on the agenda.")
w("surveillance-capitalism", "The Age of Surveillance Capitalism", "Shoshana Zuboff", 2019, "2019", "tec pol soc", "ame", "discipline-punish amusing-ourselves great-transformation",
  "Zuboff argued that the raw material of the platform economy is human experience taken without asking, and that predicting behaviour eventually means shaping it.")


# ---- the time scale: px per year, segment by segment ----
# Antiquity gets thin years and the last century gets fat ones, otherwise
# either the Axial Age is a smear or the twentieth century is a wall.
SCALE = [
    (-3300, -800, 0.34),
    (-800,  -300, 5.00),
    (-300,   200, 4.00),
    (200,    600, 3.00),
    (600,   1200, 2.40),
    (1200,  1500, 5.00),
    (1500,  1650, 11.0),
    (1650,  1800, 16.0),
    (1800,  1900, 26.0),
    (1900,  1950, 58.0),
    (1950,  2000, 64.0),
    (2000,  2030, 50.0),
]


def build():
    by_id = {}
    for r in W:
        if r["i"] in by_id:
            sys.exit("duplicate id: " + r["i"])
        by_id[r["i"]] = r

    field_ids = {f[0] for f in FIELDS}
    bad = []
    for r in W:
        for f in r["f"]:
            if f not in field_ids:
                bad.append(r["i"] + " -> unknown field " + f)
        if r["tr"] not in TRADITIONS:
            bad.append(r["i"] + " -> unknown tradition " + r["tr"])
        for k in r["inf"]:
            if k not in by_id:
                bad.append(r["i"] + " -> unknown influence " + k)
            elif by_id[k]["y"] > r["y"]:
                bad.append(r["i"] + " -> influence " + k + " is later in time")
            elif k == r["i"]:
                bad.append(r["i"] + " -> influences itself")
        if not r["why"].strip():
            bad.append(r["i"] + " -> empty why")
    if bad:
        sys.exit("\n".join(bad))

    works = sorted(W, key=lambda r: (r["y"], r["t"]))

    # era membership, purely by year
    for r in works:
        r["e"] = next((e[0] for e in ERAS if e[2] <= r["y"] < e[3]), ERAS[-1][0])

    edges = sum(len(r["inf"]) for r in works)
    per_field = {f[0]: 0 for f in FIELDS}
    for r in works:
        for f in r["f"]:
            per_field[f] += 1

    doc = {
        "meta": {
            "title": "The Map of Philosophy",
            "lede": ("Every book here is a move in an argument that has been running for five thousand years. "
                     "Time runs left to right, one lane per field, and an arrow means the later work read the "
                     "earlier one. The line each entry carries is the condition in the world that made it "
                     "appear when it did."),
            "works": len(works),
            "edges": edges,
            "span": [works[0]["y"], works[-1]["y"]],
        },
        "scale": [{"a": a, "b": b, "px": px} for (a, b, px) in SCALE],
        "fields": [{"k": k, "n": n, "d": d, "c": per_field[k]} for (k, n, d) in FIELDS],
        "traditions": TRADITIONS,
        "eras": [{"k": k, "n": n, "a": a, "b": b, "d": d} for (k, n, a, b, d) in ERAS],
        "works": works,
    }
    OUT.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")))
    print("wrote %s: %d works, %d edges, %d fields, %d eras"
          % (OUT.relative_to(ROOT), len(works), edges, len(FIELDS), len(ERAS)))
    thin = [f for f in FIELDS if per_field[f[0]] < 8]
    if thin:
        print("thin lanes: " + ", ".join(f[0] + "=" + str(per_field[f[0]]) for f in thin))


if __name__ == "__main__":
    build()
