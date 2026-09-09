#!/usr/bin/env python3
"""Builds frontend/data/spirituality.json, the chronological map of spirituality.

Every row is a document men have treated as holy, or written in order to
explain, defend, systematise, attack or replace something holy. Scriptures,
creeds, commentaries, rules of life, liturgies, mystical treatises, grimoires,
polemics, and the modern literature that studies all of it from outside.

Time runs left to right, one lane per kind of religious work, edges pointing
from a work to the works it drew on. Each row carries a `why`: the condition in
the world that made that document appear when it did.

The map is not written from inside any one tradition, and it does not pretend
the traditions agree. Where a text is a forgery, a fabrication or a later
attribution, the `why` says so.

Run:  python3 scripts/build_spirituality.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "frontend" / "data" / "spirituality.json"

# ---- the lanes: what kind of work it is, not which religion it belongs to ----
FIELDS = [
    ("rev", "Scripture & Revelation",    "the texts received as given rather than composed"),
    ("can", "Canon & Transmission",      "how a scripture got fixed, translated and carried"),
    ("doc", "Theology & Doctrine",       "working out what the revelation commits you to"),
    ("mys", "Mysticism & Contemplation", "the interior ascent, and the reports brought back"),
    ("lit", "Liturgy & Ritual",          "what is actually done, and the theory of doing it"),
    ("hal", "Sacred Law & Community",    "how a revealed order governs a life and a people"),
    ("ini", "Esoteric & Initiatic",      "transmission by degree, to those judged ready"),
    ("mag", "Magic & Divination",        "the operative claim, that the rite compels"),
    ("apo", "Apologetics & Polemic",     "defending the faith, and naming the heresy"),
    ("esc", "Eschatology & Millennium",  "the end, and the people who set a date for it"),
    ("nrm", "New Religious Movements",   "religions with a known founding date"),
    ("stu", "Study of Religion",         "the outside view, once there was one"),
    ("unb", "Unbelief & Secularity",     "the case against, and the world it produced"),
]

# ---- traditions: colour and filter only, never layout ----
TRADITIONS = {
    "ane": "Ancient Near East",
    "egy": "Egypt",
    "ira": "Iran & Zoroastrian",
    "jew": "Jewish",
    "chr": "Early & Catholic Christian",
    "orth": "Orthodox Christian",
    "pro": "Protestant",
    "isl": "Islamic",
    "ind": "Hindu & Indic",
    "bud": "Buddhist",
    "chi": "Chinese",
    "jap": "Japanese",
    "gre": "Greek",
    "rom": "Roman",
    "eur": "Continental Europe",
    "ang": "Britain & Ireland",
    "ame": "United States",
    "lat": "Latin America",
    "afr": "Africa & diaspora",
    "rus": "Russia",
}

# ---- eras ----
ERAS = [
    ("temple", "Cult and Temple", -3000, -800,
     "Religion is a civic function performed by a professional priesthood on behalf of a city or a king, and what gets written down is what the ritual requires, the offerings, the spells for the dead, the account of how the god founded the order. Nobody is arguing about belief because nobody has proposed that belief is the point."),
    ("axial", "The Axial Turn", -800, -200,
     "Within four centuries, in Israel, Greece, Iran, India and China, someone stands outside the inherited cult and asks whether it is true and whether it is good. Coinage, writing and cities full of strangers made the old local cult insufficient, and every tradition that still has adherents today either begins here or was reorganised here."),
    ("reveal", "Revelation and Late Antiquity", -200, 700,
     "Two empires and a religious market. Salvation cults compete across the Mediterranean and Persia, the winners acquire canons, creeds and bishops, and the losers are preserved mostly in the polemics written against them. Greek metaphysics is annexed by three scriptural religions in turn."),
    ("school", "The Scholastic Age", 700, 1400,
     "Islam inherits the Greek library and argues with it first, then Jewish and Latin Christian thinkers do the same, and the arguments cross between the three. Institutions arrive to hold the argument, the madrasa, the yeshiva, the university, and with them a professional class whose job is doctrine."),
    ("reform", "Reformations", 1400, 1650,
     "Printing, a recovered antiquity, and a schism nobody can win. Every tradition in reach of Europe is forced to say what its authority actually rests on, and the esoteric currents that the Church had absorbed for a millennium are pushed outside it and become a separate thing with its own lineage."),
    ("enlight", "Enlightenment and Its Enemies", 1650, 1800,
     "For the first time it is possible to publish, and survive, the claim that scripture is a human document. Religion becomes something with a natural history, and simultaneously produces its most inward movements, Pietism, Hasidism, Methodism, as if the pressure outward forced a compensation inward."),
    ("revival", "Revival and Comparison", 1800, 1900,
     "Colonial administration and philology put the world's scriptures on one shelf in translation, which creates comparative religion and, at the same moment, an occult revival that treats the same shelf as a set of interchangeable techniques. Darwin and geology remove the literal reading for anyone who wanted it removed."),
    ("crisis", "The Century of Crisis", 1900, 1965,
     "Two wars, two totalitarianisms and the camps. Liberal theology's confidence collapses, the sociology and psychology of religion mature into real disciplines, and the traditionalist school argues that the whole modern settlement is not a stage of progress but an inversion."),
    ("after", "After the Council", 1965, 2000,
     "Rome reforms its liturgy and the argument about whether it survived the reform begins immediately. Secularisation is announced as inevitable, then fails to arrive on schedule outside Europe, and revivalist Islam, Pentecostalism and the New Age each grow faster than anyone predicted."),
    ("present", "The Present", 2000, 2030,
     "The secularisation thesis is abandoned by the people who wrote it, religion returns as a political variable everyone has to model, and the fastest-growing spiritual practices have no institution, no clergy and no name."),
]

W = []
def w(i, t, a, y, d, f, tr, inf, why):
    W.append(dict(i=i, t=t, a=a, y=y, d=d, f=f.split(), tr=tr,
                  inf=inf.split() if inf else [], why=why))


# -------------------------------------------------------------- cult and temple ----
w("pyramid-texts", "The Pyramid Texts", "priests of Saqqara", -2350, "c. 2350 BC", "lit esc", "egy", "",
  "A dead king was a political emergency, so the oldest religious corpus in existence is a set of spells carved inside a tomb to get one particular man through the sky and keep the state functioning across the gap.")
w("enuma-elish", "Enuma Elish", "Babylonian priests", -1750, "c. 1750 BC", "rev lit", "ane", "",
  "Babylon had risen over older and more prestigious cities, so its priests wrote a creation account in which their own god wins the war among the gods and builds the world from the corpse, and had it recited annually at the new year festival.")
w("book-dead", "The Book of the Dead", "Egyptian priests", -1550, "c. 1550 BC", "lit esc", "egy", "pyramid-texts",
  "Salvation spread from the pharaoh to anyone who could pay a scribe, and with it the weighing of the heart against a feather, which is the first appearance in writing of a life being assessed against a standard after death.")
w("rigveda", "The Rig Veda", "the rishis", -1500, "c. 1500 BC", "rev lit", "ind", "",
  "Pastoral clans moving into the Punjab carried an oral liturgy that had to be transmitted with absolute phonetic accuracy, and the machinery built to preserve it, generations of specialists memorising sound rather than sense, is why it survives at all.")
w("gathas", "The Gathas", "Zarathustra", -1200, "c. 1200 BC", "rev doc", "ira", "",
  "A pastoral people raided by chariot warriors produced a prophet who reorganised a crowded pantheon into a single war between truth and the lie, made every person's choice a move in that war, and thereby invented the moral dualism that Judaism, Christianity and Islam all later run on.")
w("shujing", "The Book of Documents", "Zhou scribes", -1000, "c. 1000 BC", "rev hal", "chi", "",
  "The Zhou had overthrown the Shang and needed better justification than victory, so these announcements assert that heaven withdraws its mandate from a house that misrules, which makes legitimacy conditional and gives China a permanent theological test for its rulers.")
w("iching", "The Book of Changes", "Zhou diviners", -1000, "c. 1000 BC", "mag rev", "chi", "",
  "A dynasty that claimed heaven changes its mind needed a way to read which way it was changing, and the manual that resulted treats the cosmos as something that moves in legible patterns rather than by the whim of persons.")

# ------------------------------------------------------------------ the axial turn ----
w("torah", "The Torah", "compiled in Judah and Babylon", -600, "c. 600 BC", "rev hal", "jew", "enuma-elish",
  "Exile removed the temple and the king at once, so a people had to become portable, and the law was edited into a book that could be carried, recited and obeyed anywhere, which is the first religion designed to survive the loss of its own country.")
w("isaiah", "Isaiah", "Isaiah and later hands", -540, "c. 540 BC", "rev esc", "jew", "torah",
  "Under Assyrian and then Babylonian pressure the older claim that the national god was strongest became untenable, and the later chapters make the far harder claim instead, that he is the only one there is and that the empires are his instruments.")
w("upanishads", "The Principal Upanishads", "forest teachers", -600, "c. 600 BC", "mys doc", "ind", "rigveda",
  "Ritual specialists whose sacrifices had grown ruinously expensive were challenged by renouncers who simply walked into the forest, and the argument produced the claim that the self and the ground of the world are one thing, which makes the whole sacrificial apparatus optional.")
w("analects", "The Analects", "followers of Confucius", -480, "c. 480 BC", "hal lit", "chi", "shujing",
  "With the Zhou order collapsed into warring states, a failed official argued that ritual propriety is not decoration on government but the mechanism by which a person is made good, and that a ruler who guides by punishment gets subjects who evade rather than subjects who are ashamed.")
w("pali-suttas", "The Pali Suttas", "the early Buddhist community", -400, "c. 400 BC", "rev doc", "bud", "upanishads",
  "A north Indian society with an expensive priesthood and a live renouncer culture produced a teacher who accepted the diagnosis of suffering and rebirth but denied the self that was supposed to be liberated, which removed the need for both the priest and the soul.")
w("daodejing", "The Dao De Jing", "attrib. Laozi", -400, "c. 400 BC", "mys doc", "chi", "",
  "Written in the same collapse that produced Confucius and taking the opposite line, that the more a ruler does the worse it gets, and that the way things actually work is by yielding, which becomes the permanent alternative inside Chinese thought.")
w("zhuangzi", "The Zhuangzi", "Zhuang Zhou and later hands", -300, "c. 300 BC", "mys", "chi", "daodejing",
  "The Daoist argument made playful and much harder to answer, since a book that undercuts the standpoint from which any judgement is made cannot be refuted from a standpoint, and this is the text Chan and Zen later run on.")
w("bhagavad-gita", "The Bhagavad Gita", "attrib. Vyasa", -200, "c. 200 BC", "rev doc", "ind", "upanishads",
  "Set on a battlefield where a warrior refuses to fight his kinsmen, it reconciles the renouncer's insight with the householder's duty by relocating detachment from the action to the attachment, which is why it became the text every later Indian movement had to comment on.")
w("yogasutras", "The Yoga Sutras", "Patanjali", -150, "c. 150 BC", "mys lit", "ind", "upanishads",
  "Contemplative technique had accumulated for centuries without a syllabus, and Patanjali compressed it into a numbered method with eight limbs and a stated goal, which is why it is the one Indian text that transplanted intact into modern secular practice.")
w("daniel", "Daniel", "anonymous, in Judea", -165, "165 BC", "esc rev", "jew", "isaiah",
  "Written during a persecution that had made ordinary prophecy useless, it invented the apocalyptic genre, a coded vision of empires as beasts ending in a decisive intervention, which is the template every later end-times literature has followed.")
w("enoch", "The Book of Enoch", "anonymous", -200, "c. 200 BC", "esc ini", "jew", "isaiah",
  "A cosmology of fallen angels who taught mankind metallurgy, cosmetics and astrology, written outside any canon and preserved intact only by the Ethiopian church, which is why it reads like a secret history even though it was widely known.")

# -------------------------------------------------- revelation and late antiquity ----
w("gospels", "The Gospels", "Mark, Matthew, Luke, John", 70, "c. AD 70", "rev", "chr", "isaiah daniel",
  "An executed teacher's followers had to explain both why he died and why they were still there, and the four accounts that survived the sorting are the ones that made the death itself the point rather than an embarrassment to be explained away.")
w("pauline-letters", "The Letters of Paul", "Paul of Tarsus", 55, "c. AD 55", "doc hal", "chr", "torah",
  "Written before any gospel, to congregations of gentiles who were being told they had to become Jews first, and Paul's answer, that the law was a custodian now superseded, is the decision that turned a Jewish sect into a universal religion.")
w("revelation", "The Apocalypse of John", "John of Patmos", 95, "c. AD 95", "esc rev", "chr", "daniel enoch",
  "Written under Roman pressure in a code its readers could follow and a censor could not, and its afterlife is the whole problem of the genre, since a text designed to comfort one persecuted community has been read as a timetable by every century since.")
w("mishnah", "The Mishnah", "Judah ha-Nasi", 200, "c. AD 200", "hal", "jew", "torah",
  "With the temple destroyed and the priesthood gone, the rabbis wrote down the oral law to keep a religion running that no longer had the sacrifices its scripture required, and in doing so made study itself the central act of Jewish life.")
w("apocryphon-john", "The Apocryphon of John", "anonymous", 180, "c. AD 180", "ini rev", "gre", "",
  "Under an empire that could not be reformed, some Christians concluded that the world itself was the botched work of a lesser god and its rulers were jailers, and divided mankind by nature into those who carry the spark and those who cannot wake.")
w("gospel-thomas", "The Gospel of Thomas", "anonymous", 140, "c. AD 140", "ini rev", "gre", "gospels",
  "A collection of sayings with no crucifixion, no resurrection and no narrative at all, addressed to a reader who will understand, and its tone, the serene insider speaking to those who already know, is the recognisable register of every later awakened minority.")
w("irenaeus-heresies", "Against Heresies", "Irenaeus of Lyon", 180, "c. AD 180", "apo doc", "chr", "apocryphon-john gospels",
  "The first systematic heresiology, written to refute the gnostics and inadvertently preserving them, and its method, appeal to a public succession of bishops against a claimed secret transmission, is the move that created orthodoxy as a category.")
w("chaldean-oracles", "The Chaldean Oracles", "Julian the Theurgist", 180, "c. AD 180", "mag ini", "gre", "",
  "A set of hexameter revelations that gave later Platonists what philosophy could not, a rite that acts rather than an argument that persuades, and thereby founded theurgy as the operative wing of a contemplative tradition.")
w("corpus-hermeticum", "The Corpus Hermeticum", "anonymous, Alexandria", 150, "c. AD 150", "ini mys", "egy", "",
  "Greek-speaking Egypt under Roman rule produced texts claiming to be priestly wisdom older than Greece, teaching that man contains the cosmos and can ascend, and one of them says plainly that men make gods by filling statues with spirit through rite.")
w("origen-first-principles", "On First Principles", "Origen of Alexandria", 230, "c. AD 230", "doc mys", "chr", "pauline-letters",
  "The first attempt at a complete Christian system, written by a man who read scripture on three levels and speculated about the pre-existence of souls, which is why he was indispensable for three centuries and condemned after that.")
w("plotinus-enneads", "The Enneads", "Plotinus, ed. Porphyry", 270, "c. AD 270", "mys doc", "gre", "upanishads",
  "The last great pagan synthesis, arguing that reality descends by overflow from a One beyond being and can be reascended by the soul in this life, and every Christian, Jewish and Muslim mystic afterwards is working with his vocabulary.")
w("mani-writings", "The Writings of Mani", "Mani", 270, "c. AD 270", "rev nrm", "ira", "gathas apocryphon-john",
  "A Persian prophet deliberately founded a religion designed to be universal, writing his own scripture so it could not be corrupted and having it translated on principle, which made Manichaeism the first consciously engineered world religion and the most hated.")
w("sefer-yetzirah", "Sefer Yetzirah", "anonymous", 300, "c. AD 300", "ini mys", "jew", "",
  "A few pages claiming that creation runs on thirty-two paths, ten numbers and twenty-two letters, engraved and permuted, which makes the world a text and hands every later tradition the premise that reality has a source code.")
w("iamblichus-mysteries", "On the Mysteries", "Iamblichus", 300, "c. AD 300", "mag lit", "gre", "chaldean-oracles plotinus-enneads",
  "Answering a fellow Platonist who thought ritual beneath a philosopher, Iamblichus argued that the gods are reached by acts rather than by thought because the soul is too weak to ascend on its own, which is the classic defence of rite over understanding.")
w("nicene-creed", "The Nicene Creed", "the Council of Nicaea", 325, "AD 325", "doc lit", "chr", "gospels pauline-letters athanasius-incarnation",
  "An emperor who had just legalised Christianity found it tearing itself apart over whether the Son was made, and convened the bishops to settle it, which produced both the first ecumenical definition and the precedent that the state convenes such things.")
w("athanasius-incarnation", "On the Incarnation", "Athanasius of Alexandria", 318, "c. AD 318", "doc apo", "chr", "origen-first-principles",
  "The case for why God had to become man rather than simply forgive, argued by the bishop who spent seventeen years in exile for refusing to compromise on it, and it is the shortest complete statement of the logic the creed encodes.")
w("nagarjuna-mmk", "Mulamadhyamakakarika", "Nagarjuna", 200, "c. AD 200", "doc mys", "bud", "pali-suttas",
  "Buddhist scholasticism had rebuilt a metaphysics of ultimate constituents, and Nagarjuna dismantled it with a method that finds contradiction in any claim of independent existence, including his own, which is the intellectual foundation of all Mahayana.")
w("lotus-sutra", "The Lotus Sutra", "anonymous", 100, "c. AD 100", "rev doc", "bud", "pali-suttas",
  "A movement that had departed substantially from the early teaching needed authorisation, and found it in the doctrine of skilful means, that the Buddha taught simpler things earlier to people not ready for this, which legitimises development by revelation.")
w("heart-sutra", "The Heart Sutra", "anonymous", 400, "c. AD 400", "rev mys", "bud", "nagarjuna-mmk",
  "The whole perfection-of-wisdom literature compressed into a page that can be chanted, which is why it is the most recited Buddhist text in East Asia and the one that non-Buddhists most often encounter.")
w("visuddhimagga", "Visuddhimagga", "Buddhaghosa", 430, "c. AD 430", "mys hal", "bud", "pali-suttas",
  "The Theravada meditation manual, a complete graded curriculum of concentration and insight with the stages, the obstacles and the diagnostics, written in Sri Lanka to systematise a practice that had been transmitted personally.")
w("augustine-confessions", "Confessions", "Augustine of Hippo", 400, "AD 400", "mys doc", "chr", "plotinus-enneads pauline-letters",
  "A bishop wrote his own interior history as a prayer, and in doing so invented the introspective autobiography, along with the assumption that the shape of one soul's turning is theologically informative.")
w("augustine-civitate", "De civitate Dei", "Augustine of Hippo", 426, "AD 426", "apo esc", "chr", "augustine-confessions revelation",
  "Rome had been sacked and pagans blamed the new religion, so Augustine denied that the empire was ever the real polity, split history into two cities with different loves, and in the process shut down the expectation of an imminent end for a thousand years.")
w("talmud-bavli", "The Babylonian Talmud", "the Amoraim", 500, "c. AD 500", "hal doc", "jew", "mishnah",
  "Two centuries of argument about the Mishnah recorded with the disagreements intact and unresolved, which makes the central document of rabbinic Judaism a transcript of a debate rather than a code, and trains its readers accordingly.")
w("dionysius-mystical", "The Mystical Theology", "Pseudo-Dionysius", 500, "c. AD 500", "mys doc", "orth", "plotinus-enneads",
  "A Syrian monk writing under the name of Paul's Athenian convert produced the negative theology of the Christian tradition, that God is better approached by denying every predicate than by affirming any, and the false attribution gave it near-apostolic authority for a millennium.")
w("benedict-rule", "The Rule of Saint Benedict", "Benedict of Nursia", 530, "c. AD 530", "hal lit", "chr", "augustine-confessions",
  "With the western administration gone, a short book laid out an hourly timetable, an obedience structure and an abbot's authority, and produced the institution that preserved literacy in Europe by accident while trying to save souls on purpose.")
w("quran", "The Quran", "recited by Muhammad", 632, "AD 632", "rev hal", "isl", "torah gospels",
  "Delivered over twenty-two years to a trading city on the edge of two exhausted empires, and its claim is not that it corrects the earlier scriptures on details but that it restores what they were before their communities altered them.")

# ------------------------------------------------------------- the scholastic age ----
w("shafii-risala", "Al-Risala", "Muhammad ibn Idris al-Shafi'i", 820, "c. AD 820", "hal", "isl", "quran",
  "A rapidly expanded empire had jurists deciding cases by local custom and personal judgement, and al-Shafi'i imposed a hierarchy of sources, Quran then prophetic practice then consensus then analogy, which is the moment Islamic law became a discipline with rules of procedure.")
w("bukhari-sahih", "Sahih al-Bukhari", "Muhammad al-Bukhari", 846, "c. AD 846", "rev hal", "isl", "quran",
  "Reports of what the Prophet said and did had multiplied to the point where forgery was the norm, so Bukhari travelled for sixteen years assessing chains of transmitters and kept about seven thousand out of several hundred thousand.")
w("shankara-brahmasutra", "Brahmasutrabhasya", "Adi Shankara", 800, "c. AD 800", "doc mys", "ind", "upanishads bhagavad-gita",
  "Buddhism had been winning the argument in India for centuries, and Shankara answered by reading the Upanishads as teaching a single reality with the world's plurality as appearance, which recovered the ground by conceding most of the Buddhist analysis.")
w("platform-sutra", "The Platform Sutra", "attrib. Huineng", 760, "c. AD 760", "rev mys", "chi", "zhuangzi heart-sutra",
  "The only Chinese text given the rank of sutra, and the founding document of the Chan claim that awakening is sudden and available to an illiterate southerner, told as the story of a lineage dispute that the illiterate southerner wins.")
w("shantideva-bodhicaryavatara", "Bodhicaryavatara", "Shantideva", 700, "c. AD 700", "mys hal", "bud", "nagarjuna-mmk lotus-sutra",
  "The Mahayana vow to postpone one's own liberation until everyone else is free, argued as a practical curriculum rather than an aspiration, and still the most read devotional text in Tibetan Buddhism.")
w("picatrix", "Picatrix", "attrib. al-Majriti", 1000, "c. AD 1000", "mag ini", "isl", "chaldean-oracles corpus-hermeticum",
  "An Arabic compendium of astral magic, talismans made under specific configurations to draw down specific powers, which translated into Latin in the thirteenth century and became the operative handbook the Renaissance magicians actually used.")
w("emerald-tablet", "The Emerald Tablet", "attrib. Hermes Trismegistus", 800, "c. AD 800", "ini mag", "isl", "corpus-hermeticum",
  "A single page circulating first in Arabic compressed the doctrine of correspondence into a formula short enough to memorise, which is why it works in the tradition as a key that unlocks recognition in alchemical plates, lodge boards and modern logos alike.")
w("ghazali-ihya", "Ihya Ulum al-Din", "Abu Hamid al-Ghazali", 1105, "c. 1105", "mys hal", "isl", "quran shafii-risala",
  "A celebrated jurist abandoned his chair, spent a decade wandering, and came back to write the book that reconciled Sufi interior practice with legal orthodoxy, which is why Sufism became mainstream Islam rather than a suspect fringe.")
w("ghazali-incoherence", "The Incoherence of the Philosophers", "Abu Hamid al-Ghazali", 1095, "1095", "apo doc", "isl", "plotinus-enneads",
  "The philosophers had made God a necessary cause who could not act freely, and Ghazali attacked twenty of their theses on their own logical ground, which is the most effective demolition one tradition has ever performed on another from inside its method.")
w("averroes-incoherence", "The Incoherence of the Incoherence", "Ibn Rushd", 1180, "c. 1180", "apo doc", "isl", "ghazali-incoherence",
  "Cordoba's chief judge answered Ghazali point by point eighty years later, and the reply was more influential in Latin Europe, where it was read, than in the Islamic east, where it was not.")
w("averroes-decisive", "The Decisive Treatise", "Ibn Rushd", 1180, "c. 1180", "ini apo", "isl", "quran",
  "Asked whether philosophy was permitted, a jurist answered that scripture obliges the capable to demonstrate while obliging them equally to keep demonstration away from those it would destroy, which turns truth-telling into a dosage schedule with legal force.")
w("anselm-proslogion", "Proslogion", "Anselm of Canterbury", 1078, "1078", "doc apo", "chr", "augustine-confessions",
  "Written as a prayer rather than a treatise, and containing the argument that has refused to die for nine hundred years, that the concept of that than which nothing greater can be conceived cannot be merely a concept.")
w("maimonides-mishneh", "Mishneh Torah", "Moses Maimonides", 1180, "1180", "hal", "jew", "talmud-bavli",
  "The Talmud recorded arguments without deciding them, and Maimonides wrote a complete code that simply states the law with no sources and no debate, which is why it was attacked immediately as an attempt to make the Talmud unnecessary.")
w("maimonides-guide", "The Guide for the Perplexed", "Moses Maimonides", 1190, "1190", "ini doc", "jew", "maimonides-mishneh averroes-decisive",
  "Written for the educated Jew whose philosophy had made his scripture unreadable, and it announces in its own introduction that it contains deliberate contradictions, lists the causes of contradiction in books, and names intentional concealment as one of them.")
w("aquinas-summa", "Summa Theologiae", "Thomas Aquinas", 1274, "1274", "doc apo", "chr", "averroes-incoherence anselm-proslogion",
  "The universities had recovered Aristotle through Arabic commentary and Christianity had to either absorb him or ban him, and Aquinas absorbed him so thoroughly that the synthesis became the standard against which Catholic theology has measured itself since.")
w("zohar", "The Zohar", "attrib. Moses de Leon", 1280, "c. 1280", "ini mys", "jew", "sefer-yetzirah",
  "Castilian Jews under intensifying pressure produced a vast commentary written in an artificial Aramaic and attributed to a second-century sage, in which the divine unfolds through ten faces and human action affects the inner life of God.")
w("eckhart-sermons", "The German Sermons", "Meister Eckhart", 1320, "c. 1320", "mys doc", "eur", "dionysius-mystical",
  "A Dominican master preached the negative theology in German to lay audiences including women's communities, which is what made it dangerous, since a doctrine of the soul's ground being identical with God's is safer in Latin.")
w("palamas-triads", "The Triads", "Gregory Palamas", 1338, "1338", "mys doc", "orth", "dionysius-mystical",
  "Defending monks who claimed to see the uncreated light, Palamas distinguished God's unknowable essence from his participable energies, which is the doctrinal core of Orthodoxy and one of the sharpest points of difference with the Latin west.")
w("cloud-unknowing", "The Cloud of Unknowing", "anonymous", 1375, "c. 1375", "mys", "ang", "dionysius-mystical",
  "An English director wrote for one pupil a practical method for the apophatic ascent, a single word held against every thought, which is contemplative technique stripped of metaphysics and consequently still in use.")
w("tibetan-book-dead", "Bardo Thodol", "attrib. Padmasambhava", 1350, "c. 1350", "esc lit", "bud", "visuddhimagga",
  "A manual read aloud to the dying and the recently dead to guide them through the intermediate state, presented as a text hidden centuries earlier and recovered when the time was right, which is a whole genre in Tibetan religion.")
w("dogen-shobogenzo", "Shobogenzo", "Dogen", 1253, "1253", "mys doc", "jap", "platform-sutra",
  "A Japanese monk who had trained in China argued that sitting is not a means to awakening but its enactment, which removes the goal and with it the ladder, and wrote it in Japanese rather than Chinese so it could not be read as scholarship.")

# ------------------------------------------------------------------- reformations ----
w("kempis-imitation", "The Imitation of Christ", "Thomas a Kempis", 1418, "c. 1418", "mys", "eur", "benedict-rule",
  "Written for a movement of devout laity who wanted the interior life without the monastery, and it became the most printed Christian book after the Bible precisely because it contains almost no theology to disagree with.")
w("ficino-devita", "De Vita Libri Tres", "Marsilio Ficino", 1489, "1489", "mag ini", "eur", "picatrix corpus-hermeticum",
  "A priest and physician wrote a medical book whose third volume is astral magic, drawing planetary influence through music, scent and images, and spent the rest of his life explaining why this was not what it looked like.")
w("pico-oration", "Oration on the Dignity of Man", "Giovanni Pico della Mirandola", 1486, "1486", "ini doc", "eur", "corpus-hermeticum zohar",
  "A young Florentine with access to newly translated Hermetic and Kabbalistic texts inverted the ancient claim: man is great not because he contains the cosmos but because he has no fixed nature at all and must make himself.")
w("luther-95", "The Ninety-Five Theses", "Martin Luther", 1517, "1517", "apo doc", "pro", "pauline-letters augustine-confessions",
  "A monk objected to a specific fundraising practice for a specific building, in Latin, expecting an academic disputation, and printing turned a technical protest into a European schism inside two years.")
w("luther-bondage", "De servo arbitrio", "Martin Luther", 1525, "1525", "doc apo", "pro", "luther-95",
  "Answering Erasmus, Luther refused the moderate position on purpose, arguing that a will able to turn toward God unaided makes grace a reward, and he later said this was the only one of his books worth keeping.")
w("agrippa-occulta", "De Occulta Philosophia", "Heinrich Cornelius Agrippa", 1533, "1533", "mag ini", "eur", "ficino-devita picatrix trithemius-steganographia",
  "The complete system of Renaissance magic in three books, natural, celestial and ceremonial, assembled by a soldier and physician who also wrote a treatise arguing that all human learning including his own was vanity.")
w("calvin-institutio", "Institutio Christianae religionis", "John Calvin", 1536, "1536", "doc hal", "pro", "luther-bondage augustine-civitate",
  "A French exile in Basel wrote a systematic manual for churches that had to be built from nothing without state protection, and the polity it specified turned Geneva into the most closely disciplined population in Europe.")
w("ignatius-exercises", "The Spiritual Exercises", "Ignatius of Loyola", 1548, "1548", "mys lit", "chr", "kempis-imitation",
  "A wounded soldier wrote not a book to be read but a thirty-day programme to be administered by a director, with daily meditations, examinations and rules for discerning which interior movements come from where, and it formed the order that ran Catholic education for four centuries.")
w("dee-monas", "Monas Hieroglyphica", "John Dee", 1564, "1564", "ini mag", "ang", "agrippa-occulta",
  "Elizabeth's astrologer compressed his whole cosmology into a single glyph and twenty-four theorems explaining it, deliberately written so that only a reader who already understood would understand, which is the two-truths method in its purest form.")
w("trent-canons", "The Canons and Decrees of the Council of Trent", "the Council of Trent", 1563, "1563", "doc hal", "chr", "luther-95 calvin-institutio",
  "Rome's answer took eighteen years and defined against the Protestants everything that had previously been left usefully vague, which resolved the doctrine, hardened the division permanently, and reformed the abuses that had started it.")
w("shulchan-aruch", "Shulchan Aruch", "Joseph Karo", 1565, "1565", "hal", "jew", "maimonides-mishneh",
  "Written after the expulsion from Spain had scattered communities with incompatible customs, this is the code that made a single Jewish practice possible again, with Ashkenazi glosses printed alongside so that both could use one book.")
w("teresa-castle", "El Castillo Interior", "Teresa of Avila", 1577, "1577", "mys", "chr", "ignatius-exercises",
  "A reforming nun under investigation by the Inquisition described the interior life as seven concentric mansions, which gave the tradition a map of contemplative progress precise enough that her directors could check her against it.")
w("john-cross-night", "La noche oscura", "John of the Cross", 1585, "c. 1585", "mys", "chr", "teresa-castle dionysius-mystical",
  "Written partly in a cell where his own order had imprisoned him, this describes the withdrawal of consolation not as failure but as the necessary purification, which is the most useful thing the tradition has said to anyone whose practice has stopped working.")
w("fama", "Fama Fraternitatis", "anonymous, Tubingen circle", 1614, "1614", "ini nrm", "eur", "pico-oration",
  "A manifesto announced a hidden brotherhood of learned reformers that did not exist, one likely author later called it a jest, and within two generations the announcement had assembled its own referent in the correspondence networks of the learned.")
w("casaubon-exercitationes", "De rebus sacris et ecclesiasticis exercitationes", "Isaac Casaubon", 1614, "1614", "stu apo", "eur", "corpus-hermeticum",
  "By reading the Greek closely a scholar showed that the Hermetic writings taken for pre-Mosaic Egyptian wisdom were late antique, which should have killed the tradition and instead drove it underground, where it did better.")
w("boehme-aurora", "Aurora", "Jakob Boehme", 1612, "1612", "mys ini", "eur", "eckhart-sermons",
  "A shoemaker with no education described a vision of the divine as containing its own dark ground, in a private vocabulary that made him unreadable and irresistible, and German idealism a century later is still working on him.")
w("luria-etz-chaim", "Etz Chaim", "Hayyim Vital, from Isaac Luria", 1573, "1573", "ini mys", "jew", "zohar",
  "Recorded by a disciple from a teacher who published nothing, this is the schema of divine self-contraction, the shattering of the vessels and the human task of repair, and it is the version of Kabbalah that everything later runs on.")

# ------------------------------------------------ enlightenment and its enemies ----
w("spinoza-tractatus", "Tractatus Theologico-Politicus", "Baruch Spinoza", 1670, "1670", "unb stu", "jew", "maimonides-guide",
  "Published anonymously and banned everywhere, this argued from internal evidence that Moses did not write the Pentateuch and that prophecy is imagination rather than knowledge, which founds biblical criticism and modern unbelief in one book.")
w("pascal-pensees", "Pensees", "Blaise Pascal", 1670, "1670", "apo mys", "chr", "augustine-confessions",
  "Fragments of an unfinished apologetic by a mathematician who had had one overwhelming religious experience and sewn the record of it into his coat, and its method, start from the wretchedness the reader already feels, is why it still works on unbelievers.")
w("hume-dialogues", "Dialogues concerning Natural Religion", "David Hume", 1779, "1779", "unb apo", "ang", "spinoza-tractatus",
  "Held back until after his death, and it dismantles the argument from design so thoroughly that the natural theology of the following century had to be rebuilt on different ground entirely.")
w("swedenborg-heaven-hell", "De Caelo et Inferno", "Emanuel Swedenborg", 1758, "1758", "nrm mys", "eur", "boehme-aurora",
  "A distinguished mining engineer and anatomist began, at fifty-six, to report conversations with angels, and described the other world with the same descriptive precision he had brought to metallurgy, which is exactly why he was believed.")
w("toldot-yaakov-yosef", "Toldot Yaakov Yosef", "Jacob Joseph of Polonne", 1780, "1780", "mys nrm", "jew", "luria-etz-chaim",
  "The first book to print the teachings of the Baal Shem Tov, and thereby the founding publication of Hasidism, a movement that made ecstatic prayer and attachment to a holy man available to Jews who could not become scholars.")
w("tanya", "Tanya", "Shneur Zalman of Liadi", 1797, "1797", "mys doc", "jew", "toldot-yaakov-yosef luria-etz-chaim",
  "Written for the ordinary man who has discovered he will never be a saint, this makes the permanent struggle itself the achievement, and it is the systematic book that let Hasidism survive its opponents' charge of anti-intellectualism.")
w("philokalia", "The Philokalia", "Nikodemos and Makarios", 1782, "1782", "mys lit", "orth", "palamas-triads",
  "An anthology of a millennium of Greek ascetic writing on the prayer of the heart, compiled on Mount Athos and translated into Slavonic within a decade, which is what carried hesychast practice into Russia and eventually into the modern west.")
w("anderson-constitutions", "The Constitutions of the Free-Masons", "James Anderson", 1723, "1723", "ini nrm", "ang", "fama",
  "London lodges organising into a Grand Lodge printed a charter requiring only the religion in which all men agree, which created the first sizeable institution in Christendom where confessional identity was checked at the door, and drew Rome's condemnation within fifteen years.")

# ------------------------------------------------------- revival and comparison ----
w("schleiermacher-reden", "Uber die Religion", "Friedrich Schleiermacher", 1799, "1799", "doc stu", "pro", "hume-dialogues",
  "Addressed to educated Germans who had decided religion was superstition, this relocated it from doctrine and morals to a feeling of absolute dependence, which saved it from the Enlightenment critique by conceding everything the critique had attacked.")
w("feuerbach-essence", "Das Wesen des Christentums", "Ludwig Feuerbach", 1841, "1841", "unb stu", "eur", "schleiermacher-reden",
  "The argument that theology is anthropology, that God is the human essence projected outward and worshipped as other, which is the hinge every later reductive account of religion turns on, Marx and Freud included.")
w("kierkegaard-fear-trembling", "Frygt og Baeven", "Soren Kierkegaard", 1843, "1843", "doc mys", "eur", "luther-bondage",
  "Taking Abraham ordered to kill his son as the case, Kierkegaard argued that faith is not the completion of ethics but its suspension, and that a Christendom where everyone is a Christian by default has made the category meaningless.")
w("newman-development", "An Essay on the Development of Christian Doctrine", "John Henry Newman", 1845, "1845", "doc apo", "ang", "trent-canons",
  "Written while its author was deciding whether to become Catholic, and it solves the problem that the early church plainly did not teach later doctrine by arguing that a living idea unfolds, with seven tests for telling growth from corruption.")
w("kardec-livre-esprits", "Le Livre des Esprits", "Allan Kardec", 1857, "1857", "nrm mag", "eur", "swedenborg-heaven-hell",
  "A French educator systematised the table-rapping craze into a doctrine with reincarnation and moral progress, which failed in France and took root in Brazil, where it now has more adherents than anywhere else on earth.")
w("levi-dogme", "Dogme et rituel de la haute magie", "Eliphas Levi", 1856, "1856", "mag ini", "eur", "agrippa-occulta zohar",
  "A failed seminarian fused Kabbalah, Hermetism, tarot and mesmerism into one system with two pillars, the trained will and the medium it works through, and every later occult school in Europe and America is downstream of these volumes.")
w("muller-science-religion", "Introduction to the Science of Religion", "Friedrich Max Muller", 1873, "1873", "stu", "ang", "",
  "The philologist who edited fifty volumes of eastern scriptures in translation argued that religions must be compared as languages are, and coined the discipline's founding slogan, that he who knows one knows none.")
w("tylor-primitive-culture", "Primitive Culture", "Edward Burnett Tylor", 1871, "1871", "stu", "ang", "",
  "Tylor proposed that religion begins as animism, a reasonable inference from dreams and death to a soul, and that later religions are survivals of it, which set the evolutionary frame that anthropology spent the next century dismantling.")
w("blavatsky-isis", "Isis Unveiled", "Helena Blavatsky", 1877, "1877", "nrm ini", "rus", "levi-dogme muller-science-religion",
  "Arriving just as translated eastern scriptures met a public whose Christianity had been damaged by geology, this offered an ancient wisdom underlying all religions, and had the enormous advantage of requiring its readers to abandon nothing.")
w("blavatsky-secret-doctrine", "The Secret Doctrine", "Helena Blavatsky", 1888, "1888", "nrm ini", "rus", "blavatsky-isis",
  "The full system, with root races, cycles and hidden masters supervising human ascent, and its influence is out of all proportion to its readability because it supplied a template, that evolution has a direction and custodians, which outlived the book.")
w("nietzsche-genealogie", "Zur Genealogie der Moral", "Friedrich Nietzsche", 1887, "1887", "unb stu", "eur", "feuerbach-essence",
  "Rather than asking whether Christian morality is true, Nietzsche asked where it came from and whose interest it served, and the answer, that it was the revenge of the weak reclassified as virtue, changed what a critique of religion could be.")
w("frazer-golden-bough", "The Golden Bough", "James George Frazer", 1890, "1890", "stu mag", "ang", "tylor-primitive-culture",
  "Frazer assembled a global catalogue of dying and rising gods and ritual kings to argue that magic precedes religion which precedes science, and though the thesis collapsed his evidence and his implication about Christianity did the damage.")
w("way-of-pilgrim", "The Way of a Pilgrim", "anonymous", 1884, "1884", "mys", "rus", "philokalia",
  "An anonymous Russian account of a wanderer learning the ceaseless Jesus Prayer, which carried hesychasm out of the monasteries to a lay readership and then, in translation, to the twentieth-century west.")
w("vivekananda-raja-yoga", "Raja Yoga", "Swami Vivekananda", 1896, "1896", "mys nrm", "ind", "yogasutras",
  "Written after his success at the Chicago parliament of religions, this presented Patanjali to a western audience as a scientific method requiring no belief, which is the moment Indian practice became exportable and the modern yoga industry became possible.")

# ---------------------------------------------------------- the century of crisis ----
w("james-varieties", "The Varieties of Religious Experience", "William James", 1902, "1902", "stu mys", "ame", "schleiermacher-reden",
  "James collected conversion and mystical accounts as data and judged them by their fruits rather than their causes, which made personal religious experience a legitimate object of study and remains the most sympathetic book any psychologist has written on the subject.")
w("weber-protestant-ethic", "Die protestantische Ethik", "Max Weber", 1905, "1905", "stu unb", "eur", "calvin-institutio",
  "Weber argued that a doctrine about salvation nobody could verify produced a disciplined worldly asceticism that built capitalism and then discarded the doctrine, which is the founding case study in unintended religious consequences.")
w("crowley-liber-al", "Liber AL vel Legis", "Aleister Crowley", 1904, "1904", "rev mag", "ang", "levi-dogme",
  "Received in Cairo over three days and presented as dictated rather than written, it announces a new aeon whose law is the discovery and execution of one's true will, and it is the closest thing the modern occult revival has to a scripture.")
w("otto-heilige", "Das Heilige", "Rudolf Otto", 1917, "1917", "stu doc", "pro", "schleiermacher-reden james-varieties",
  "Otto isolated what is left of religion when you subtract morality and doctrine, an encounter with something overwhelming and fascinating at once, and gave it a name, the numinous, which the study of religion has not managed to replace.")
w("aurobindo-life-divine", "The Life Divine", "Sri Aurobindo", 1919, "1919", "mys doc", "ind", "bhagavad-gita upanishads",
  "A Cambridge-educated revolutionary turned yogi argued that evolution is consciousness ascending and has not finished, which is Indian metaphysics restated in a nineteenth-century developmental frame and the source of most later integral spirituality.")
w("buber-ich-du", "Ich und Du", "Martin Buber", 1923, "1923", "doc mys", "jew", "toldot-yaakov-yosef",
  "Buber distinguished the relation in which the other is an object to be used from the one in which the other is met, and located God as the eternal instance of the second, which made a Jewish mystical insight portable into every tradition.")
w("barth-romerbrief", "Der Romerbrief", "Karl Barth", 1922, "1922", "doc apo", "pro", "kierkegaard-fear-trembling luther-bondage",
  "A Swiss pastor whose liberal teachers had signed the Kaiser's war declaration threw the whole cultural Protestantism over and reasserted a God wholly other who is not the highest human value, which ended one era of theology in a single commentary.")
w("freud-illusion", "Die Zukunft einer Illusion", "Sigmund Freud", 1927, "1927", "unb stu", "eur", "feuerbach-essence",
  "Freud's account of religion as a wish for the protective father projected onto the universe, offered as a diagnosis rather than an argument, which is both its rhetorical power and the reason it persuades nobody who was not already persuaded.")
w("crowley-magick", "Magick in Theory and Practice", "Aleister Crowley", 1929, "1929", "mag ini", "ang", "crowley-liber-al",
  "The theorems define magic as causing change in conformity with will and declare every intentional act a magical act, a definition drawn deliberately wide enough that training, advertising and persuasion all fall inside it.")
w("evola-rivolta", "Rivolta contro il mondo moderno", "Julius Evola", 1934, "1934", "ini apo", "eur", "blavatsky-secret-doctrine",
  "A traditionalist who took the political turn Guenon refused argued that history is a fall from a solar spiritual order through successive degradations, and the book's later career on the political right is inseparable from what it says.")
w("fortune-mystical-qabalah", "The Mystical Qabalah", "Dion Fortune", 1935, "1935", "ini mag", "ang", "levi-dogme zohar",
  "The clearest exposition of the tree of life as a psychological and magical filing system rather than a Jewish theology, written by a trained analyst, and it is how nearly every English-speaking occultist since has learned the material.")
w("guenon-crise", "La Crise du monde moderne", "Rene Guenon", 1927, "1927", "apo ini", "eur", "",
  "Guenon indicted modernity from inside the spiritual register rather than against it, granting everything about hierarchy and initiation and then arguing that the modern order is not the work but its inversion, which cuts deeper than any secular critique.")
w("guenon-theosophisme", "Le Theosophisme, histoire d'une pseudo-religion", "Rene Guenon", 1921, "1921", "apo stu", "eur", "blavatsky-secret-doctrine",
  "A man who had passed through the occult milieu and left it wrote the forensic history of how a religion gets assembled, founder by founder and funder by funder, which remains the model for examining a manufactured tradition.")
w("bonhoeffer-nachfolge", "Nachfolge", "Dietrich Bonhoeffer", 1937, "1937", "doc hal", "pro", "barth-romerbrief",
  "Written as most German churches accommodated the regime, this attacked cheap grace, forgiveness preached without repentance required, and its author was hanged eight years later, which is why the book is read as a life rather than an argument.")
w("scholem-major-trends", "Major Trends in Jewish Mysticism", "Gershom Scholem", 1941, "1941", "stu ini", "jew", "zohar luria-etz-chaim",
  "Scholem turned a body of material that his own discipline had dismissed as an embarrassment into serious history, and established that the mystical current was not marginal to Judaism but repeatedly its engine.")
w("soloveitchik-halakhic-man", "Ish ha-Halakhah", "Joseph B. Soloveitchik", 1944, "1944", "doc hal", "jew", "shulchan-aruch",
  "Against the assumption that the legal scholar is the unspiritual type, this argues that the man who meets the world with a system of law in his head is engaged in a cognitive and creative act, not a submissive one.")
w("jung-psychology-alchemy", "Psychologie und Alchemie", "Carl Gustav Jung", 1944, "1944", "stu ini", "eur", "boehme-aurora",
  "Jung read the alchemists as having projected the stages of psychic integration onto matter, which rescued the corpus for the twentieth century, and did so by a reinterpretation that historians of chemistry have been correcting ever since.")
w("guenon-regne", "Le Regne de la quantite et les signes des temps", "Rene Guenon", 1945, "1945", "apo ini", "eur", "guenon-crise",
  "Guenon's last major work argues that modernity first reduces everything to the measurable and then, in its final phase, admits a counterfeit spirituality that inverts rather than restores, which is the sharpest account of a tradition being parodied by its successor.")
w("guenon-apercus", "Apercus sur l'initiation", "Rene Guenon", 1946, "1946", "ini", "eur", "guenon-crise anderson-constitutions",
  "The strongest theory of initiation ever written from inside, arguing that transmission is an objective fact conveyed by rite regardless of the participants' understanding, with the corollary that most surviving orders no longer know what they carry.")
w("schuon-unite", "De l'unite transcendante des religions", "Frithjof Schuon", 1948, "1948", "ini doc", "eur", "guenon-apercus",
  "The perennialist claim in its strongest form, that the great religions differ at the level of form and converge at the level of essence, which every orthodox tradition rejects precisely because it makes their disagreements decorative.")
w("campbell-hero", "The Hero with a Thousand Faces", "Joseph Campbell", 1949, "1949", "stu", "ame", "frazer-golden-bough jung-psychology-alchemy",
  "Campbell compressed the world's myths into one journey with one shape, which scholars of every individual tradition consider a flattening and which has nevertheless shaped more storytelling than any work of religious studies ever written.")
w("hubbard-dianetics", "Dianetics", "L. Ron Hubbard", 1950, "1950", "nrm", "ame", "freud-illusion",
  "Published first as a self-help psychology in a pulp science magazine, and reorganised as a church three years later, which makes it the best documented case anywhere of a religion's founding visible in the commercial record.")
w("lewis-mere-christianity", "Mere Christianity", "C. S. Lewis", 1952, "1952", "apo", "ang", "chesterton-orthodoxy",
  "Assembled from wartime radio talks aimed at a general audience with no theology, and its strategy, argue only for what all the churches share and let the reader sort out the rest later, is why it has outsold every rival.")
w("chesterton-orthodoxy", "Orthodoxy", "G. K. Chesterton", 1908, "1908", "apo", "ang", "newman-development",
  "Chesterton described his own reasoning toward Christianity as the discovery that the heresy he had invented was an old creed, and made the case in paradox and joke rather than argument, which reaches readers that argument does not.")
w("eliade-eternel-retour", "Le Mythe de l'eternel retour", "Mircea Eliade", 1949, "1949", "stu lit", "eur", "otto-heilige",
  "Eliade set out the archaic grammar of sacred space and time, the centre, the threshold, the festival that returns to origin time, and the grammar turns out to survive secularisation intact, which is why capitols are still built as world axes.")
w("eliade-sacred-profane", "Das Heilige und das Profane", "Mircea Eliade", 1957, "1957", "stu lit", "eur", "eliade-eternel-retour",
  "The compact statement written for a general reader, and consequently the version that reached the architects, planners and designers who then built with it, which is why the categories turn up in buildings that intend nothing religious.")
w("qutb-milestones", "Ma'alim fi al-Tariq", "Sayyid Qutb", 1964, "1964", "hal apo", "isl", "ibn-taymiyya-siyasa",
  "Written in an Egyptian prison, this declared that nominally Muslim societies had reverted to pre-Islamic ignorance and could be treated accordingly, and its author's execution two years later made the argument far more durable than his life.")
w("ibn-taymiyya-siyasa", "Al-Siyasa al-Shar'iyya", "Ibn Taymiyya", 1310, "c. 1310", "hal apo", "isl", "shafii-risala",
  "Written after the Mongol conquest by a jurist who held that rulers professing Islam while ruling by other law could be judged, and it is the medieval text every modern revivalist movement reaches for first.")
w("vatican-ii-lumen", "Lumen Gentium", "the Second Vatican Council", 1964, "1964", "doc hal", "chr", "newman-development trent-canons",
  "The Council redescribed the Church as the people of God before describing it as a hierarchy, and the argument over whether that reordering was a development or a rupture has occupied Catholicism ever since.")

# ----------------------------------------------------------- after the council ----
w("geertz-religion-cultural", "Religion as a Cultural System", "Clifford Geertz", 1966, "1966", "stu", "ame", "weber-protestant-ethic",
  "Geertz defined religion as a system of symbols that makes a people's moods and motivations seem uniquely realistic, which shifted the discipline from asking whether religion is true to asking what it does to those inside it.")
w("berger-sacred-canopy", "The Sacred Canopy", "Peter Berger", 1967, "1967", "stu unb", "ame", "geertz-religion-cultural",
  "The classic statement of secularisation theory, that plurality itself undermines plausibility because a belief everyone around you shares needs no defence and one they do not does, and Berger spent his later career retracting the prediction.")
w("ratzinger-einfuhrung", "Einfuhrung in das Christentum", "Joseph Ratzinger", 1968, "1968", "doc apo", "chr", "vatican-ii-lumen",
  "Lectures given to students of every faculty in the year the universities were on fire, and its opening move, that the believer and the unbeliever each carry the other's doubt permanently, is why it survived its author's later office.")
w("lindsey-late-great", "The Late Great Planet Earth", "Hal Lindsey", 1970, "1970", "esc nrm", "ame", "revelation daniel",
  "The best-selling non-fiction book of the 1970s in America read current geopolitics as prophecy on a short fuse, and its commercial success established end-times speculation as a permanent mass-market genre.")
w("girard-things-hidden", "Des choses cachees depuis la fondation du monde", "Rene Girard", 1978, "1978", "stu doc", "eur", "frazer-golden-bough",
  "Girard argued that religion originates in a real murder that restores peace and is then repeated as ritual, and then made the claim that lost him most anthropologists, that the gospels expose the mechanism rather than performing it.")
w("carroll-liber-null", "Liber Null", "Peter Carroll", 1978, "1978", "mag ini", "ang", "crowley-magick",
  "Chaos magic stripped the occult of its metaphysics and kept the operation, treating belief itself as a tool adopted and discarded by results, which is why it spread among engineers and traders who would have refused the original.")
w("nasr-knowledge-sacred", "Knowledge and the Sacred", "Seyyed Hossein Nasr", 1981, "1981", "ini doc", "isl", "schuon-unite ghazali-ihya",
  "The Gifford Lectures given by a Persian traditionalist, arguing that the desacralisation of knowledge is the root modern catastrophe, which is Guenon's case made by someone standing inside a living tradition rather than outside all of them.")
w("faivre-esoterisme", "Acces de l'esoterisme occidental", "Antoine Faivre", 1986, "1986", "stu ini", "eur", "scholem-major-trends",
  "Faivre gave the esoteric corpus academic definitions and lineages, correspondence, living nature, imagination and transmutation, so the terrain could be named precisely by scholars with no intention of joining it.")
w("asad-genealogies", "Genealogies of Religion", "Talal Asad", 1993, "1993", "stu unb", "ang", "geertz-religion-cultural",
  "Asad argued that the very category of religion, as a private matter of belief separable from politics, is a Christian and specifically post-Reformation invention, which means every comparative study using it has been importing a verdict.")
w("hine-condensed-chaos", "Condensed Chaos", "Phil Hine", 1995, "1995", "mag ini", "ang", "carroll-liber-null",
  "The practical handbook of the stripped tradition, which matters because it is the form the operative current took once it had to recruit from people who would refuse anything requiring faith.")
w("bahai-kitab-aqdas", "Kitab-i-Aqdas", "Baha'u'llah", 1873, "1873", "rev nrm hal", "ira", "quran",
  "A Persian exile wrote a book of laws for a religion he was founding, claiming to fulfil rather than replace the previous revelations, which makes it the clearest modern case of a new scripture produced in full historical daylight.")
w("smith-book-mormon", "The Book of Mormon", "Joseph Smith", 1830, "1830", "rev nrm", "ame", "revelation",
  "A young man in upstate New York published a scripture describing an ancient American civilisation, in a region so saturated with revivalism it was called the burned-over district, and founded the most successful religion the United States has produced.")
w("eddy-science-health", "Science and Health", "Mary Baker Eddy", 1875, "1875", "nrm", "ame", "",
  "Written after a recovery its author attributed to scripture rather than medicine, this made healing the test of doctrine, and built a church, a publishing house and an international newspaper on the claim.")
w("ifa-corpus", "The Odu Ifa", "Yoruba babalawo", 1600, "c. 1600", "mag rev", "afr", "",
  "An oral divination corpus of two hundred and fifty-six figures, each with its own body of verse memorised by initiates over decades, and it crossed the Atlantic in the slave ships to become the substrate of Candomble, Santeria and Vodou.")
w("bastide-candomble", "Le Candomble de Bahia", "Roger Bastide", 1958, "1958", "stu lit", "lat", "ifa-corpus durkheim-formes",
  "A French sociologist who was initiated himself described the Bahian houses from inside, and established that what looked like syncretism was often deliberate concealment, one cult worn over another for protection.")
w("durkheim-formes", "Les Formes elementaires de la vie religieuse", "Emile Durkheim", 1912, "1912", "stu lit", "eur", "tylor-primitive-culture",
  "Looking for religion's minimum case, Durkheim concluded that assembly, synchrony and heightened emotion generate a force participants feel as external, and that the sacred is that force fixed onto an emblem which stores it between assemblies.")
w("van-gennep-rites", "Les Rites de passage", "Arnold van Gennep", 1909, "1909", "lit stu", "eur", "",
  "Comparing initiations across dozens of societies, van Gennep found one sequence everywhere, separation, margin and reincorporation, which is the template every deliberate formation system since is recognisable in.")
w("turner-ritual-process", "The Ritual Process", "Victor Turner", 1969, "1969", "lit stu", "ang", "van-gennep-rites",
  "Turner took the middle stage and showed what happens there, structure suspended, hierarchy inverted and an intense fellow feeling formed, and that this is the phase in which the initiate is actually remade.")
w("otto-idea-holy-note", "The Sacred and the Profane in Ritual Studies", "Catherine Bell", 1992, "1992", "lit stu", "ame", "turner-ritual-process",
  "Bell argued that ritual is not a category of action but a strategy for making some actions count differently from others, which dissolved a century of attempts to define it and gave the field a working question instead.")

# ------------------------------------------------------------------- the present ----
w("taylor-secular-age", "A Secular Age", "Charles Taylor", 2007, "2007", "stu unb doc", "chr", "berger-sacred-canopy asad-genealogies",
  "Taylor rejected the subtraction story, that modernity is what remains when belief is removed, and told instead how belief became one option among many, which is the most serious account of unbelief written by someone who does not share it.")
w("dawkins-god-delusion", "The God Delusion", "Richard Dawkins", 2006, "2006", "unb apo", "ang", "freud-illusion hume-dialogues",
  "Written in the years after September 2001 by a biologist who had concluded that respectful silence was itself the problem, and its commercial scale, rather than its arguments, is what made unbelief a public identity with a shelf in the shop.")
w("hanegraaff-esotericism", "Esotericism and the Academy", "Wouter Hanegraaff", 2012, "2012", "stu ini", "eur", "faivre-esoterisme",
  "Hanegraaff showed that western esotericism exists as a field because Protestant and Enlightenment polemicists needed a category for everything they were rejecting, so the subject was defined by its enemies before it was studied.")
w("stavish-egregores", "Egregores", "Mark Stavish", 2018, "2018", "ini mag", "ame", "corpus-hermeticum crowley-magick",
  "A statement from inside the tradition of the doctrine that groups generate thoughtforms fed by attention and rite, which can outlive and steer their own memberships, and which is worth holding beside the sociological account of the same observables.")
w("principe-secrets-alchemy", "The Secrets of Alchemy", "Lawrence Principe", 2013, "2013", "stu ini", "ame", "jung-psychology-alchemy",
  "A chemist and historian reproduced alchemical recipes in a working laboratory and established that alchemy was mostly serious material practice, and that reading it as always-really-spiritual was a nineteenth-century invention.")
w("pew-religious-landscape", "The Global Religious Landscape", "Pew Research Center", 2012, "2012", "stu", "ame", "",
  "The first survey to count the world's religious populations on one consistent method, and its headline finding, that the religiously unaffiliated are the third largest group and also mostly not atheists, broke both of the standing narratives at once.")
w("ogieblyn-god-human", "God, Human, Animal, Machine", "Meghan O'Gieblyn", 2021, "2021", "unb stu", "ame", "taylor-secular-age",
  "A writer raised fundamentalist and trained at a Bible college traced how the questions she was taught to ask about the soul reappeared unchanged in the literature on machine consciousness, with the theological vocabulary intact and unacknowledged.")


# ================================================================ second pass ====

w("didache", "The Didache", "anonymous", 100, "c. AD 100", "lit hal", "chr", "gospels",
  "The oldest surviving church order, covering baptism, fasting, the eucharist and how to tell a genuine travelling prophet from a freeloader, which shows a movement already needing administrative rules within a lifetime of its founder.")
w("ptolemy-tetrabiblos", "Tetrabiblos", "Claudius Ptolemy", 150, "c. AD 150", "mag stu", "gre", "",
  "The astronomer who mapped the heavens also wrote the textbook that made astrology respectable for fourteen centuries, by arguing it was simply physics applied to influences too subtle to measure directly.")
w("tattvartha-sutra", "Tattvartha Sutra", "Umasvati", 200, "c. AD 200", "doc hal", "ind", "",
  "The one text accepted by every Jain sect, compressing a demanding metaphysics and a more demanding ethic of non-injury into aphorisms, from a tradition that took the renouncer's logic further than any other and survived doing it.")
w("milindapanha", "The Questions of King Milinda", "anonymous", -100, "c. 100 BC", "doc apo", "bud", "pali-suttas",
  "A Greek king in Bactria interrogates a Buddhist monk, and the chariot analogy for the absent self is delivered here in a form clear enough that it remains the standard teaching example two thousand years later.")
w("manusmriti", "Manusmriti", "attrib. Manu", -100, "c. 100 BC", "hal", "ind", "rigveda",
  "The most cited Hindu law book, fixing caste, stages of life and the duties of each in verse, and it matters as much for the modern arguments about it as for anything it commanded when it was written.")
w("vasubandhu-trimsika", "Trimsika", "Vasubandhu", 350, "c. AD 350", "doc mys", "bud", "nagarjuna-mmk",
  "Thirty verses founding the mind-only school, which answered Nagarjuna's emptiness with an account of how appearance is generated, and became the philosophical basis of most East Asian Buddhism.")
w("gregory-nyssa-moses", "The Life of Moses", "Gregory of Nyssa", 390, "c. AD 390", "mys doc", "orth", "origen-first-principles",
  "Gregory read the ascent of Sinai into cloud and darkness as the pattern of the soul's approach, and concluded that since God is infinite the ascent never ends, which is the most optimistic thing anyone has said about spiritual progress.")
w("kojiki", "Kojiki", "O no Yasumaro", 712, "AD 712", "rev hal", "jap", "",
  "Compiled at imperial command to fix a single account of the descent of the ruling house from the sun goddess, which makes Japan's oldest book simultaneously its scripture and its dynastic charter.")
w("baopuzi", "Baopuzi", "Ge Hong", 320, "c. AD 320", "mag ini", "chi", "daodejing",
  "The systematic manual of Daoist alchemy, external and internal, written by an official who treated immortality as a technical problem with recipes, and it is the closest thing China has to the Western hermetic corpus.")
w("maximus-ambigua", "Ambigua", "Maximus the Confessor", 630, "c. AD 630", "doc mys", "orth", "dionysius-mystical gregory-nyssa-moses",
  "Maximus reconciled Dionysian negative theology with the incarnation and had his tongue and right hand cut off for refusing to concede that Christ had only one will, which is the most literal case of a doctrine costing its defender.")
w("bundahishn", "Bundahishn", "Zoroastrian priests", 900, "c. AD 900", "rev esc", "ira", "gathas",
  "Written centuries after the Islamic conquest to preserve a cosmology that was ceasing to have adherents, which makes it a rescue document, and it is the fullest account we have of the dualist scheme that shaped everything downstream.")
w("saadia-emunot", "Emunot ve-Deot", "Saadia Gaon", 933, "933", "doc apo", "jew", "talmud-bavli",
  "The first systematic Jewish theology, written in Arabic against sectarians who rejected the oral law and against Muslim and Christian polemic, which set the pattern of defending revelation with the opponent's own philosophical tools.")
w("nahj-balagha", "Nahj al-Balagha", "compiled by al-Sharif al-Radi", 1009, "1009", "hal mys", "isl", "quran",
  "Sermons and letters attributed to Ali, collected three and a half centuries after his death, and it is the central non-Quranic text of Shia Islam and the finest Arabic prose most Sunnis will admit to admiring.")
w("bahya-duties", "Al-Hidaya ila Faraid al-Qulub", "Bahya ibn Paquda", 1080, "c. 1080", "mys hal", "jew", "saadia-emunot",
  "A Spanish rabbi argued that Jewish law governs the limbs but the duties of the heart are also commanded, and drew openly on Sufi sources to say so, which is the clearest case of devotional technique crossing between the two religions.")
w("halevi-kuzari", "The Kuzari", "Judah Halevi", 1140, "c. 1140", "apo doc", "jew", "saadia-emunot",
  "Framed as a Khazar king interviewing a philosopher, a Christian, a Muslim and a rabbi, and its argument is anti-philosophical on purpose, that the evidence for revelation is a nation's collective memory rather than a proof.")
w("attar-conference", "Mantiq al-Tayr", "Farid ud-Din Attar", 1177, "c. 1177", "mys", "isl", "ghazali-ihya",
  "Thirty birds cross seven valleys to find their king and discover they are him, which is the Sufi doctrine of annihilation in God delivered as a story that survives translation into any tradition.")
w("bahir", "Sefer ha-Bahir", "anonymous", 1176, "c. 1176", "ini mys", "jew", "sefer-yetzirah",
  "The first text to present the divine powers as a structured group of ten, appearing in Provence with no traceable ancestry, which is the moment Kabbalah becomes recognisable as itself.")
w("ibn-arabi-fusus", "Fusus al-Hikam", "Ibn Arabi", 1229, "1229", "mys ini", "isl", "attar-conference",
  "The most systematic and most contested statement of the unity of being, that nothing exists but God and the world is his self-disclosure, and Sunni orthodoxy has been arguing about whether its author was a saint or an unbeliever for eight centuries.")
w("rumi-masnavi", "The Masnavi", "Jalal al-Din Rumi", 1273, "1273", "mys", "isl", "attar-conference ibn-arabi-fusus",
  "Twenty-six thousand couplets dictated over decades, called the Quran in Persian by its admirers, and the reason a thirteenth-century Anatolian jurist is currently the best-selling poet in the United States.")
w("bonaventure-itinerarium", "Itinerarium Mentis in Deum", "Bonaventure", 1259, "1259", "mys doc", "chr", "dionysius-mystical",
  "Written on the mountain where Francis received the stigmata, this maps the soul's ascent through six stages to a seventh where the intellect gives out, and is the Franciscan counterweight to the Dominican confidence in argument.")
w("mumonkan", "The Gateless Gate", "Wumen Huikai", 1228, "1228", "mys lit", "chi", "platform-sutra",
  "Forty-eight cases collected as a curriculum, each an anecdote engineered to defeat the reasoning it provokes, which turned awakening into something a monastery could examine a student on.")
w("tannisho", "Tannisho", "Yuien", 1290, "c. 1290", "doc mys", "jap", "lotus-sutra",
  "Recording Shinran's teaching that even the good man is saved, how much more the wicked, since the wicked cannot fool himself that he is doing the saving, which is the sharpest statement of pure grace in any tradition.")
w("julian-revelations", "Revelations of Divine Love", "Julian of Norwich", 1395, "c. 1395", "mys", "ang", "cloud-unknowing",
  "The first book in English known to be written by a woman, recording sixteen visions received during an illness and then pondered for twenty years, and its conclusion, that all shall be well, is reached through the problem of hell rather than around it.")
w("cusa-docta-ignorantia", "De Docta Ignorantia", "Nicholas of Cusa", 1440, "1440", "doc mys", "eur", "dionysius-mystical eckhart-sermons",
  "A cardinal argued that God is the coincidence of opposites and can only be approached by learned ignorance, using mathematical infinities to make the point, which is negative theology given a method a century before the telescope.")
w("guru-granth", "Guru Granth Sahib", "compiled by Guru Arjan", 1604, "1604", "rev lit", "ind", "quran bhagavad-gita",
  "A scripture compiled by the community's own living leader, containing hymns by Hindu and Muslim saints alongside the Sikh gurus, and installed as the permanent guru itself once the line of human ones was closed.")
w("trithemius-steganographia", "Steganographia", "Johannes Trithemius", 1499, "1499", "ini mag", "eur", "picatrix",
  "An abbot wrote what appears to be a book of angel magic and is partly a cipher manual, so that the occult text conceals a cryptographic one, which is the two-truths structure implemented in the object itself.")
w("paracelsus-paragranum", "Das Buch Paragranum", "Paracelsus", 1530, "c. 1530", "mag doc", "eur", "ficino-devita",
  "A physician burned the standard medical textbooks in public and argued that healing comes from reading the signatures God wrote into nature, which is the moment alchemy turns decisively toward medicine and away from gold.")
w("key-of-solomon", "Clavicula Salomonis", "anonymous", 1500, "c. 1500", "mag", "eur", "picatrix",
  "The most copied grimoire in Europe, giving the circles, the hours, the names and the tools for compelling spirits, and its long manuscript life is the evidence that operative magic had a continuous practitioner base the official record denies.")
w("book-common-prayer", "The Book of Common Prayer", "Thomas Cranmer", 1549, "1549", "lit hal", "ang", "luther-95",
  "One vernacular book replaced the whole Latin apparatus of an English parish, and by prescribing exactly what everyone would say and hear it shaped the religion, the language and the national temper together.")
w("roman-missal", "Missale Romanum", "the Roman Curia", 1570, "1570", "lit hal", "chr", "trent-canons",
  "Trent's answer to liturgical variety was one book imposed on the whole Latin church except where a use was already four centuries old, and it stood with small changes until 1969, which is why the argument about replacing it is still live.")
w("tulsidas-ramcharitmanas", "Ramcharitmanas", "Tulsidas", 1574, "1574", "rev lit", "ind", "bhagavad-gita",
  "The Ramayana retold in vernacular Hindi rather than Sanskrit, which put the story in the mouths of people the priesthood had excluded from it, and it remains the most performed religious text in northern India.")
w("nostradamus-propheties", "Les Propheties", "Michel de Nostredame", 1555, "1555", "esc mag", "eur", "",
  "Four-line verses in mangled French, Latin and anagram, vague enough that four and a half centuries of readers have found their own decade in them, which is the whole technique and the reason for the durability.")
w("lilly-christian-astrology", "Christian Astrology", "William Lilly", 1647, "1647", "mag", "ang", "ptolemy-tetrabiblos",
  "The first major astrology textbook in English, published during a civil war in which both sides consulted him, and it is the reference text for horary practice to this day because it shows the judgements worked rather than asserted.")
w("fludd-utriusque-cosmi", "Utriusque Cosmi Historia", "Robert Fludd", 1617, "1617", "ini mag", "ang", "agrippa-occulta fama",
  "An enormous illustrated cosmology of the two worlds, macrocosm and man, defended in public argument against Kepler, which is the clearest surviving picture of the moment the hermetic and the scientific accounts stopped being compatible.")
w("kircher-oedipus", "Oedipus Aegyptiacus", "Athanasius Kircher", 1652, "1652", "ini stu", "eur", "casaubon-exercitationes",
  "A Jesuit polymath produced a vast decipherment of the hieroglyphs which was entirely wrong, on the assumption they encoded hermetic wisdom, and the failure is instructive because his method was the standard one of his century.")
w("westminster-confession", "The Westminster Confession of Faith", "the Westminster Assembly", 1646, "1646", "doc hal", "pro", "calvin-institutio",
  "Drafted by an assembly convened by a parliament at war with its king, and it became the doctrinal standard of English-speaking Presbyterianism, which is a reminder that creeds are written by whoever is winning at the time.")
w("mulla-sadra-asfar", "Al-Asfar al-Arba'a", "Mulla Sadra", 1640, "c. 1640", "doc mys", "ira", "ibn-arabi-fusus",
  "Safavid Iran produced a synthesis of philosophy, mysticism and Shia theology arguing that existence is prior to essence and is graded in intensity, which is the last great original system in the Islamic philosophical tradition.")
w("nathan-gaza-treatise", "Treatise on the Menorah", "Nathan of Gaza", 1666, "1666", "esc ini", "jew", "luria-etz-chaim",
  "The theologian of the Sabbatian movement explained, using Lurianic categories, why the messiah's conversion to Islam was the deepest stage of the redemption, which is the classic case of a doctrine absorbing its own disconfirmation.")
w("bunyan-pilgrims-progress", "The Pilgrim's Progress", "John Bunyan", 1678, "1678", "mys apo", "ang", "westminster-confession",
  "Written in a jail by an unlicensed preacher, and its allegory was so exactly calibrated to the Puritan interior life that for two centuries English-speaking Protestants read it immediately after the Bible and often instead of it.")
w("edwards-religious-affections", "A Treatise Concerning Religious Affections", "Jonathan Edwards", 1746, "1746", "doc mys", "ame", "calvin-institutio wesley-journal",
  "Written after a revival had produced mass emotion and mass backsliding, this asks how to tell a genuine work of grace from a psychological event, and it is still the most careful thing written on the question by someone who believed in both.")
w("wesley-journal", "The Journal of John Wesley", "John Wesley", 1738, "1738", "mys nrm", "ang", "book-common-prayer",
  "The record of a priest who found assurance at a meeting in Aldersgate Street and then rode a quarter of a million miles preaching it, and the movement he built is the ancestor of most global evangelical Protestantism.")
w("eckartshausen-cloud", "Die Wolke uber dem Heiligtum", "Karl von Eckartshausen", 1795, "1795", "ini", "eur", "boehme-aurora",
  "Letters describing an interior church of the awakened existing inside and beneath the visible one, which supplied the modern occult revival with its central organising image of a hidden order of adepts.")
w("scofield-bible", "The Scofield Reference Bible", "Cyrus Scofield", 1909, "1909", "esc doc", "ame", "revelation daniel",
  "By printing an interpretive scheme in the margins of the King James text, this made dispensational end-times theology look like the plain sense of scripture to millions of readers who never knew they were reading a commentary.")
w("miller-evidence", "Evidence from Scripture and History of the Second Coming of Christ", "William Miller", 1838, "1838", "esc nrm", "ame", "daniel",
  "A farmer calculated the date of the second coming from Daniel, tens of thousands sold their property, and the failure of the date produced Adventism, which is the best documented case of a movement surviving a falsified prediction.")
w("strauss-leben-jesu", "Das Leben Jesu", "David Friedrich Strauss", 1835, "1835", "stu unb", "eur", "spinoza-tractatus",
  "Strauss treated the gospel miracles as neither fact nor fraud but myth, the community's convictions expressed as narrative, which cost him his career and set the terms for a century of historical Jesus research.")
w("renan-vie-jesus", "Vie de Jesus", "Ernest Renan", 1863, "1863", "stu unb", "eur", "strauss-leben-jesu",
  "A former seminarian wrote a bestselling biography of a Jesus with no miracles, in prose designed for a general reader, and its commercial success did more to spread historical criticism than any German monograph.")
w("robertson-smith-semites", "Lectures on the Religion of the Semites", "William Robertson Smith", 1889, "1889", "stu lit", "ang", "tylor-primitive-culture",
  "Smith argued that ancient religion was ritual practice with belief attached afterwards rather than the reverse, and that the sacrificial meal was communion with the god, which is the idea Durkheim and Freud both built on.")
w("azusa-street", "The Apostolic Faith", "William J. Seymour", 1906, "1906", "nrm lit", "ame", "wesley-journal",
  "A newsletter from a revival in a Los Angeles warehouse led by the one-eyed son of former slaves, and the movement that came out of it now has perhaps six hundred million adherents, which makes it the fastest-growing religion of the century.")
w("harnack-wesen", "Das Wesen des Christentums", "Adolf von Harnack", 1900, "1900", "doc stu", "pro", "schleiermacher-reden",
  "The most eminent church historian of his day reduced the gospel to the fatherhood of God and the infinite value of the soul, and Barth's generation spent its career attacking exactly this as the theology that could not resist anything.")
w("golden-dawn-cipher", "The Cipher Manuscripts", "anonymous", 1888, "1888", "ini mag", "ang", "levi-dogme",
  "Sixty pages in a simple cipher, of disputed provenance, out of which three London Freemasons constructed the ritual system that trained Yeats, Crowley and Fortune and shaped nearly all subsequent Western ceremonial magic.")
w("regardie-golden-dawn", "The Golden Dawn", "Israel Regardie", 1937, "1937", "ini mag", "ame", "golden-dawn-cipher",
  "Regardie published the order's complete secret rituals on the argument that the system would die with its ageing members otherwise, which broke every oath he had taken and is why the material exists to be studied.")
w("rosenzweig-stern", "Der Stern der Erlosung", "Franz Rosenzweig", 1921, "1921", "doc mys", "jew", "halevi-kuzari",
  "Begun on postcards from the trenches by a man who had decided to convert and then, after one Yom Kippur service, decided not to, and it argues for revelation as an event between persons rather than a deposit of propositions.")
w("guardini-liturgie", "Vom Geist der Liturgie", "Romano Guardini", 1918, "1918", "lit doc", "eur", "roman-missal",
  "The founding text of the liturgical movement, arguing that the rite is play rather than instruction, purposeless in the way art is, and it stands behind both the twentieth-century reform and much of the later objection to how the reform went.")
w("dix-shape-liturgy", "The Shape of the Liturgy", "Gregory Dix", 1945, "1945", "lit stu", "ang", "didache guardini-liturgie",
  "Dix isolated a four-action structure underlying every eucharistic rite in every tradition, take, bless, break, give, which reorganised liturgical scholarship and every subsequent revision of every prayer book.")
w("evans-pritchard-azande", "Witchcraft, Oracles and Magic among the Azande", "E. E. Evans-Pritchard", 1937, "1937", "stu mag", "ang", "frazer-golden-bough",
  "By showing that Azande witchcraft beliefs were internally coherent and self-sealing, and that his own household ran on them while he lived there, Evans-Pritchard ended the era of treating other people's magic as a failure of reasoning.")
w("van-der-leeuw-phanomenologie", "Phanomenologie der Religion", "Gerardus van der Leeuw", 1933, "1933", "stu", "eur", "otto-heilige",
  "The most ambitious attempt to describe religious phenomena from inside the believer's intention while suspending the question of truth, which is the method that made religious studies possible and that later scholars attack as a smuggled theology.")
w("russell-not-christian", "Why I Am Not a Christian", "Bertrand Russell", 1927, "1927", "unb apo", "ang", "hume-dialogues",
  "A lecture that goes through the standard proofs in order and then adds the argument Russell thought decisive, that the churches have been the principal enemy of moral progress, which set the tone for popular unbelief for fifty years.")
w("camus-sisyphe", "Le Mythe de Sisyphe", "Albert Camus", 1942, "1942", "unb doc", "eur", "nietzsche-genealogie",
  "Camus began from the one serious philosophical problem, whether to go on living in a universe that does not answer, and refused both suicide and the leap to faith, which is the most honest account of unbelief as a condition rather than a position.")
w("merton-seven-storey", "The Seven Storey Mountain", "Thomas Merton", 1948, "1948", "mys", "ame", "augustine-confessions",
  "A worldly young writer entered a silent Trappist monastery and then published a bestseller about it, which filled American monasteries for a decade and made contemplative practice a live option for people who had never considered it.")
w("de-lubac-surnaturel", "Surnaturel", "Henri de Lubac", 1946, "1946", "doc", "chr", "aquinas-summa",
  "De Lubac argued that the standard textbook account of a self-sufficient natural order with grace added on top was a late misreading of Aquinas, and the resulting controversy silenced him and then shaped the council that vindicated him.")
w("heschel-god-in-search", "God in Search of Man", "Abraham Joshua Heschel", 1955, "1955", "doc mys", "jew", "buber-ich-du",
  "Heschel inverted the usual question and asked what it would mean to be sought rather than to seek, and wrote it in English prose good enough that it reached a Christian readership larger than his Jewish one.")
w("huxley-doors", "The Doors of Perception", "Aldous Huxley", 1954, "1954", "mys nrm", "ang", "james-varieties",
  "A famously cerebral novelist took mescaline under observation and reported what he took to be the perception the brain normally filters out, which is the document that connected chemistry to mysticism for the rest of the century.")
w("watts-way-of-zen", "The Way of Zen", "Alan Watts", 1957, "1957", "mys stu", "ang", "platform-sutra mumonkan",
  "A former Anglican priest explained Zen to a western audience with more charm and less discipline than the tradition contains, which is exactly why it worked, and it is how most westerners first met the material.")
w("gardner-witchcraft-today", "Witchcraft Today", "Gerald Gardner", 1954, "1954", "nrm mag", "ang", "frazer-golden-bough crowley-magick",
  "Gardner announced a surviving pagan witch cult he had been initiated into, which historians have shown he largely assembled himself from Crowley, Freemasonry and Frazer, and it founded the fastest-growing new religion in the English-speaking world.")
w("levinas-totalite", "Totalite et Infini", "Emmanuel Levinas", 1961, "1961", "doc", "jew", "rosenzweig-stern buber-ich-du",
  "A survivor whose family was murdered argued that ethics precedes ontology, that the face of the other commands before any theory can account for it, which is the most influential piece of Jewish thought in secular philosophy.")
w("douglas-purity-danger", "Purity and Danger", "Mary Douglas", 1966, "1966", "stu lit", "ang", "durkheim-formes",
  "Douglas argued that dietary and pollution rules are not hygiene or superstition but a classification system defending its own boundaries, and that dirt is simply matter out of place, which made the strangest passages of Leviticus legible.")
w("castaneda-don-juan", "The Teachings of Don Juan", "Carlos Castaneda", 1968, "1968", "nrm mys", "ame", "huxley-doors",
  "Submitted as anthropology and later shown to be substantially invented, which did not stop it selling millions and shaping a generation's idea of indigenous knowledge, and it is the best case study of a fabrication becoming a tradition.")
w("lavey-satanic-bible", "The Satanic Bible", "Anton LaVey", 1969, "1969", "nrm mag", "ame", "crowley-magick",
  "A showman assembled a religion of self-interest and theatrical ritual with no supernatural claims, and its durability comes precisely from being an atheist religion whose adherents know the devil is a symbol.")
w("gutierrez-teologia", "Teologia de la liberacion", "Gustavo Gutierrez", 1971, "1971", "doc hal", "lat", "vatican-ii-lumen",
  "A Peruvian priest argued that theology must begin from the situation of the poor and that salvation includes their material liberation, which produced a continental movement, a Vatican investigation, and a permanent argument about Marxism in the Church.")
w("cone-black-theology", "A Black Theology of Liberation", "James Cone", 1970, "1970", "doc apo", "ame", "barth-romerbrief",
  "Written in the year after the assassinations, this argued that a theology which is not on the side of the oppressed is not Christian, and it forced American seminaries to treat the question as doctrinal rather than social.")
w("ram-dass-be-here-now", "Be Here Now", "Ram Dass", 1971, "1971", "mys nrm", "ame", "huxley-doors vivekananda-raja-yoga",
  "A Harvard psychologist fired for drug research came back from India as a devotee and published a book in hand-lettered pages, and it is the single most effective transmission of Indian devotional practice into American counterculture.")
w("divine-principle", "Divine Principle", "Sun Myung Moon", 1966, "1966", "rev nrm", "ame", "smith-book-mormon",
  "A Korean founder's reworking of Christian history around the failure of the first coming and the necessity of a new messiah with a family, which built a global movement and is the standard example in the academic study of new religions.")
w("cao-dai-canon", "The Cao Dai Canon", "Ngo Van Chieu and the founders", 1926, "1926", "nrm rev", "lat", "kardec-livre-esprits",
  "A Vietnamese religion founded by spirit communication that formally syncretises Buddhism, Confucianism, Daoism and Catholicism, canonises Victor Hugo, and had its own army, which makes it the most self-aware fusion religion on record.")
w("smart-dimensions", "Dimensions of the Sacred", "Ninian Smart", 1996, "1996", "stu", "ang", "van-der-leeuw-phanomenologie",
  "Smart replaced the search for religion's essence with seven dimensions, doctrinal, mythic, ethical, ritual, experiential, institutional and material, which is the framework almost every religious studies syllabus still uses.")
w("stark-rise-christianity", "The Rise of Christianity", "Rodney Stark", 1996, "1996", "stu", "ame", "weber-protestant-ethic",
  "A sociologist applied growth arithmetic and network theory to the early church and showed that a plausible forty per cent per decade needs no mass conversions at all, which removed the miracle from a question theologians had monopolised.")
w("hitchens-god-not-great", "God Is Not Great", "Christopher Hitchens", 2007, "2007", "unb apo", "ang", "dawkins-god-delusion",
  "The most rhetorically effective of the new atheist books because its author argued from history and literature rather than biology, and because he was willing to attack the religions that his readership considered off limits.")
w("pollan-change-mind", "How to Change Your Mind", "Michael Pollan", 2018, "2018", "stu mys", "ame", "huxley-doors",
  "A sceptical food writer reported the clinical trials showing that a single supervised psychedelic session reliably produces experiences subjects rank among the most meaningful of their lives, which returned Huxley's claim to respectable company.")
w("nongbri-before-religion", "Before Religion", "Brent Nongbri", 2013, "2013", "stu unb", "ame", "asad-genealogies",
  "Nongbri showed that no ancient language has a word for religion in the modern sense, which means the category is a modern instrument being applied backwards, and that every ancient religion is partly an artefact of the scholars who named it.")
w("wang-yangming-instructions", "Chuanxilu", "Wang Yangming", 1518, "c. 1518", "doc mys", "chi", "analects platform-sutra",
  "A general and official argued against the reigning orthodoxy that principle is found in the mind rather than in external things, and that knowing and doing are one act, which is Confucianism absorbing the Chan critique and becoming interior.")
w("zhu-xi-reflections", "Jinsilu", "Zhu Xi and Lu Zuqian", 1175, "1175", "doc hal", "chi", "analects",
  "The anthology that fixed neo-Confucian orthodoxy, and because the imperial examinations were set on Zhu Xi's readings for six centuries, this book shaped the mind of every educated East Asian official until 1905.")
w("hakuin-orategama", "Orategama", "Hakuin Ekaku", 1750, "c. 1750", "mys lit", "jap", "mumonkan",
  "Hakuin rebuilt Rinzai Zen around a graded koan curriculum and the great doubt, and attacked the quietism he saw everywhere, which is why every Japanese Rinzai master alive descends from him.")
w("ramakrishna-gospel", "Sri Sri Ramakrishna Kathamrita", "Mahendranath Gupta", 1902, "1902", "mys nrm", "ind", "bhagavad-gita",
  "A disciple's shorthand record of a Bengali temple priest's daily conversation, including his claim to have practised Islam and Christianity and reached the same goal, which is the source of modern Hindu universalism and of Vivekananda.")
w("iqbal-reconstruction", "The Reconstruction of Religious Thought in Islam", "Muhammad Iqbal", 1930, "1930", "doc apo", "isl", "ghazali-ihya rumi-masnavi",
  "A philosopher trained in Munich argued that Islam contains its own principle of movement and must reopen interpretation, and he is the rare modern figure claimed simultaneously by reformists, nationalists and mystics.")
w("poetic-edda", "The Poetic Edda", "anonymous", 1270, "c. 1270", "rev esc", "eur", "",
  "Written down in Christian Iceland two and a half centuries after conversion, which means the fullest record of Norse religion was preserved by people who no longer practised it, and every modern reconstruction depends on that accident.")
w("ibn-ishaq-sira", "Sirat Rasul Allah", "Ibn Ishaq", 760, "c. AD 760", "rev hal", "isl", "quran",
  "The earliest biography of Muhammad, surviving only through a later editor who says he removed material he found objectionable, which makes the foundational narrative of Islam a text we possess only in a censored recension.")
w("bhagavata-purana", "Bhagavata Purana", "anonymous", 900, "c. AD 900", "rev mys", "ind", "bhagavad-gita",
  "The text that made devotion to a personal God the dominant form of Hinduism, by telling Krishna's childhood with enough tenderness that love rather than knowledge or duty became the accessible path.")
w("ramanuja-sribhasya", "Sribhasya", "Ramanuja", 1100, "c. 1100", "doc apo", "ind", "shankara-brahmasutra bhagavata-purana",
  "Ramanuja attacked Shankara's non-dualism on the ground that a God with no attributes cannot be loved, and argued for a qualified unity instead, which gave the devotional movements the philosophy they had been missing.")
w("abu-mashar-introduction", "Kitab al-Mudkhal al-Kabir", "Abu Ma'shar", 850, "c. AD 850", "mag stu", "isl", "ptolemy-tetrabiblos",
  "The great introduction that carried Hellenistic astrology into Arabic and then, in Latin translation, back into Europe, complete with the theory of great conjunctions that rulers used to time policy for six centuries.")
w("comte-catechisme", "Catechisme positiviste", "Auguste Comte", 1852, "1852", "unb nrm", "eur", "feuerbach-essence",
  "Having concluded that societies cannot cohere on science alone, the founder of sociology designed a religion of humanity with saints, sacraments, a calendar and a priesthood, which demonstrates that even militant secularism reaches for a cult.")
w("cohn-pursuit", "The Pursuit of the Millennium", "Norman Cohn", 1957, "1957", "esc stu", "ang", "augustine-civitate revelation",
  "Cohn traced medieval revolutionary millenarianism and argued that its template, a chosen remnant purging the world to bring in the age, was inherited intact by secular movements that believed they had no theology at all.")
w("berger-desecularization", "The Desecularization of the World", "Peter Berger", 1999, "1999", "stu", "ame", "berger-sacred-canopy",
  "The man who had written the standard account of secularisation announced that he and almost everyone else in the field had been wrong, that the world is furiously religious, and that the exception needing explanation is Europe.")


# ================================================================= third pass ====
# The Bible as a made object, the councils, and the traditions the first two
# passes covered too thinly.

# --- canon, translation, transmission ---
w("septuagint", "The Septuagint", "the seventy translators", -250, "c. 250 BC", "can rev", "jew", "torah",
  "Alexandrian Jews who no longer read Hebrew had their scriptures put into Greek, which created the first translated sacred book, fixed a canon wider than the later Hebrew one, and gave the apostles the version they quote.")
w("dead-sea-scrolls", "The Dead Sea Scrolls", "the Qumran community", -150, "c. 150 BC", "can rev", "jew", "torah isaiah",
  "A sectarian library hidden in caves and found in 1947, which pushed the oldest Hebrew manuscripts back a thousand years and showed that the text was more fluid, and the Judaism of the period more various, than either synagogue or church had assumed.")
w("muratorian-fragment", "The Muratorian Fragment", "anonymous", 180, "c. AD 180", "can", "chr", "gospels pauline-letters",
  "The oldest surviving list of which Christian writings a church actually read aloud, and it is an argument rather than a decree, which is what canon formation looked like for the two centuries before anyone had the authority to settle it.")
w("athanasius-39th", "The Thirty-Ninth Festal Letter", "Athanasius of Alexandria", 367, "AD 367", "can hal", "chr", "muratorian-fragment",
  "A bishop's Easter letter lists exactly the twenty-seven books of the New Testament and no others, which is the first time the canon appears in its final form, and it is a pastoral instruction rather than a council's ruling.")
w("vulgate", "The Vulgate", "Jerome", 405, "c. AD 405", "can", "chr", "septuagint athanasius-39th",
  "Commissioned by a pope who wanted one Latin text instead of the many in circulation, and Jerome insisted on translating the Old Testament from Hebrew rather than Greek, which set the Latin west arguing with the Greek east about which books count.")
w("masoretic-text", "The Masoretic Text", "the Masoretes of Tiberias", 920, "c. AD 920", "can", "jew", "septuagint",
  "Generations of scribes added vowels, accents and marginal counts to a consonantal text so that nothing could drift, counting the letters of each book and marking the middle one, which is the most successful data-integrity system ever built by hand.")
w("wycliffe-bible", "The Wycliffe Bible", "John Wycliffe and associates", 1382, "c. 1382", "can apo", "ang", "vulgate",
  "The first complete English Bible, made from the Latin by a movement that held scripture should judge the Church rather than the reverse, and its makers were condemned and its author's bones later dug up and burned.")
w("gutenberg-bible", "The Gutenberg Bible", "Johannes Gutenberg", 1455, "1455", "can", "eur", "vulgate",
  "The first substantial book printed with movable type in Europe was the Vulgate, which meant that from the outset the technology that would break the Church's control of the text was demonstrated on the Church's own book.")
w("erasmus-novum", "Novum Instrumentum omne", "Desiderius Erasmus", 1516, "1516", "can stu", "eur", "vulgate",
  "Erasmus printed the Greek New Testament with his own Latin beside it, and the differences from the Vulgate were the ammunition the reformers used the following year, which is why a humanist edition is a cause of the Reformation.")
w("tyndale-nt", "The New Testament in English", "William Tyndale", 1526, "1526", "can", "ang", "erasmus-novum",
  "Translated from Greek rather than Latin and smuggled into England in bales of cloth, and its author was strangled and burned for it, after which about eighty per cent of his wording was taken into the version the crown authorised.")
w("luther-bibel", "Die Bibel", "Martin Luther", 1534, "1534", "can", "pro", "erasmus-novum luther-95",
  "Luther translated into a German a miner's son could read aloud, demoted the books he found unhelpful to an appendix, and in the process fixed the literary form of the German language for four centuries.")
w("kjv", "The King James Version", "the translators of King James", 1611, "1611", "can lit", "ang", "tyndale-nt",
  "A committee of forty-seven working to rules that forbade marginal notes, commissioned by a king who wanted a Bible without the Geneva edition's anti-monarchical glosses, and the result shaped English prose more than any other book.")
w("douay-rheims", "The Douay-Rheims Bible", "the English College at Douai", 1610, "1610", "can apo", "chr", "vulgate",
  "The Catholic answer in English, translated from the Vulgate on the argument that the Latin was more reliable than the available Greek, and deliberately literal to the point of obscurity so that no doctrine could slip in through the phrasing.")
w("pali-canon-written", "The Pali Canon", "the Fourth Council, Sri Lanka", -29, "29 BC", "can rev", "bud", "pali-suttas",
  "Four centuries of oral transmission were written down on palm leaves during a famine that threatened to kill the monks who carried it, which is the clearest case of a canon being fixed because the living memory looked like failing.")
w("chinese-tripitaka", "The Chinese Buddhist Canon", "translators at Chang'an and after", 1000, "c. AD 1000", "can", "chi", "lotus-sutra heart-sutra",
  "Centuries of translation from Sanskrit into Chinese, then carved onto printing blocks, which made East Asian Buddhism a religion of a printed canon several centuries before Europe printed anything.")
w("diamond-sutra-print", "The Diamond Sutra", "printed by Wang Jie", 868, "AD 868", "can rev", "chi", "heart-sutra",
  "The oldest dated printed book in existence is a Buddhist scripture with a colophon saying it was made for free distribution, which means mass printing was invented in the service of merit rather than commerce.")
w("uthmanic-codex", "The Uthmanic Codex", "the committee of Uthman", 650, "c. AD 650", "can", "isl", "quran",
  "Within twenty years of the Prophet's death the caliph had one recension prepared and the competing copies burned, which is the most decisive canon-fixing act on this map and the reason the Quran has almost no textual variants to argue about.")
w("catechism-catholic-church", "Catechismus Catholicae Ecclesiae", "the Holy See", 1992, "1992", "can doc", "chr", "trent-canons vatican-ii-lumen",
  "The first universal Catholic catechism since Trent, commissioned to settle what the Council had actually taught after twenty-five years of both sides claiming it, and structured on creed, sacraments, commandments and prayer.")

# --- councils, creeds and rulings ---
w("chalcedon-definition", "The Definition of Chalcedon", "the Council of Chalcedon", 451, "AD 451", "doc", "chr", "nicene-creed",
  "The formula that Christ is one person in two natures without confusion or division was meant to end the argument and instead split off the Armenian, Coptic, Syriac and Ethiopian churches permanently, which they remain.")
w("nicaea-ii", "The Decree of the Second Council of Nicaea", "the Second Council of Nicaea", 787, "AD 787", "lit doc", "orth", "chalcedon-definition",
  "After a century of imperial iconoclasm the council ruled that images may be venerated because the honour passes to the prototype, which is the decision that makes Orthodox and Catholic worship look the way it does.")
w("dictatus-papae", "Dictatus Papae", "Gregory VII", 1075, "1075", "hal doc", "chr", "",
  "Twenty-seven terse propositions asserting that the pope may depose emperors and that the Roman church has never erred, jotted into a register, and the investiture conflict that followed remade the relation of church and state in the west.")
w("unam-sanctam", "Unam Sanctam", "Boniface VIII", 1302, "1302", "hal doc", "chr", "dictatus-papae",
  "The high-water mark of papal claims, declaring submission to the Roman pontiff necessary for salvation, issued while its author was losing a fight with the French king who would shortly have him seized.")
w("augsburg-confession", "The Augsburg Confession", "Philipp Melanchthon", 1530, "1530", "doc apo", "pro", "luther-95",
  "Presented to the emperor as a statement of what the Lutherans actually believed and how little it differed from the old faith, and its conciliatory tone failed to prevent the split it was written to avert.")
w("schleitheim", "The Schleitheim Confession", "Michael Sattler and the Swiss Brethren", 1527, "1527", "doc hal", "pro", "luther-95",
  "The radicals who thought Luther and Zwingli had stopped halfway set out adult baptism, refusal of the sword and separation from the world, and its principal author was executed within months by Catholics and hunted by Protestants.")
w("39-articles", "The Thirty-Nine Articles", "the Church of England", 1571, "1571", "doc hal", "ang", "augsburg-confession calvin-institutio",
  "A settlement written to be signable by as many English Christians as possible, ambiguous exactly where the country was divided, which is why Anglicanism has spent four centuries arguing about what its own formularies mean.")
w("dort-canons", "The Canons of Dort", "the Synod of Dort", 1619, "1619", "doc apo", "pro", "calvin-institutio",
  "An international synod answered the Arminian objections point by point and produced the five heads of doctrine later remembered by an English acronym, which fixed what Calvinism means for everyone who came after.")
w("syllabus-errorum", "The Syllabus of Errors", "Pius IX", 1864, "1864", "apo doc", "chr", "unam-sanctam",
  "Eighty condemned propositions ending with the refusal to reconcile with progress, liberalism and modern civilisation, published as the papal states were being annexed, and it defined the Church's posture toward modernity for a century.")
w("pastor-aeternus", "Pastor Aeternus", "the First Vatican Council", 1870, "1870", "doc hal", "chr", "syllabus-errorum",
  "Papal infallibility defined while Italian troops were closing on Rome, and the council was suspended when they arrived, which means the most expansive claim about papal authority was made at the moment of its greatest temporal weakness.")
w("dignitatis-humanae", "Dignitatis Humanae", "the Second Vatican Council", 1965, "1965", "doc hal", "chr", "vatican-ii-lumen syllabus-errorum",
  "The declaration on religious liberty is the single hardest text to reconcile with the nineteenth-century condemnations, which is why the argument about whether the Council developed or reversed doctrine concentrates here.")
w("nostra-aetate", "Nostra Aetate", "the Second Vatican Council", 1965, "1965", "doc apo", "chr", "vatican-ii-lumen",
  "Five paragraphs that ended the charge of collective Jewish guilt and affirmed what is true in other religions, drafted under pressure from a pope who had seen the camps, and it changed Catholic relations with Judaism and Islam more than any document since.")
w("sacrosanctum-concilium", "Sacrosanctum Concilium", "the Second Vatican Council", 1963, "1963", "lit hal", "chr", "guardini-liturgie roman-missal",
  "The first document the Council passed authorised liturgical reform in careful language that preserved Latin and Gregorian chant, and the reform that followed went considerably further, which is the origin of the liturgy wars still running.")
w("humanae-vitae", "Humanae Vitae", "Paul VI", 1968, "1968", "hal doc", "chr", "vatican-ii-lumen",
  "A pope overruled his own commission's majority and reaffirmed the prohibition on contraception, and the scale of the dissent that followed is the moment Catholic laity in the west stopped treating papal teaching as decisive.")

# --- scripture and tradition, filling out ---
w("psalms", "The Psalms", "attrib. David and the temple singers", -500, "c. 500 BC", "rev lit", "jew", "torah",
  "The hymn book of the temple became the daily prayer of the synagogue, then of the monastery, then of every reformed household, which makes it the most continuously recited text in the western world by a wide margin.")
w("job", "Job", "anonymous", -500, "c. 500 BC", "rev doc", "jew", "torah",
  "A book in which the pious sufferer is proved right, his orthodox comforters wrong, and God answers not with a reason but with a tour of the wild animals, which is the sharpest thing scripture says about explanation itself.")
w("song-of-songs", "The Song of Songs", "anonymous", -400, "c. 400 BC", "rev mys", "jew", "",
  "Erotic poetry with no mention of God, admitted to the canon on the argument that it is an allegory of divine love, and it consequently became the single most commented-on book by Jewish and Christian mystics alike.")
w("ecclesiastes", "Ecclesiastes", "Qoheleth", -300, "c. 300 BC", "rev unb", "jew", "job",
  "A canonical book that concludes everything is vapour, the wise die like the fool, and there is nothing better than to eat your bread, which is why every later religious tradition has had to explain what it is doing in scripture.")
w("acts-apostles", "The Acts of the Apostles", "Luke", 85, "c. AD 85", "rev hal", "chr", "gospels pauline-letters",
  "The only narrative account of how the movement got from Jerusalem to Rome, written to show the expansion as divinely directed, and it is the text every later church reaches for when arguing about how a church should be organised.")
w("apostolic-fathers", "The Letters of Ignatius", "Ignatius of Antioch", 110, "c. AD 110", "hal doc", "chr", "acts-apostles",
  "Written on the way to be killed in Rome, and they are the earliest evidence for a single bishop over each city, insisted on so hard that the insistence suggests the arrangement was new and contested.")
w("ramayana", "The Ramayana", "attrib. Valmiki", -300, "c. 300 BC", "rev lit", "ind", "rigveda",
  "The story of an exiled prince and a stolen wife became the model for kingship, marriage and duty across South and Southeast Asia, and its retellings in a dozen languages are the actual religion of far more people than the Vedas.")
w("mahabharata", "The Mahabharata", "attrib. Vyasa", -300, "c. 300 BC", "rev hal", "ind", "ramayana",
  "The longest poem ever composed, a dynastic war in which every party is compromised, and it contains the Gita, which means the central devotional text of Hinduism sits inside a story about the impossibility of clean choices.")
w("vijnana-bhairava", "Vijnana Bhairava Tantra", "anonymous", 800, "c. AD 800", "mys lit", "ind", "yogasutras",
  "A hundred and twelve short techniques for entering awareness, given as a dialogue between Shiva and the goddess, with no metaphysics attached, which is why it transplanted into modern secular meditation more easily than any other tantric text.")
w("tsongkhapa-lamrim", "Lamrim Chenmo", "Tsongkhapa", 1402, "1402", "doc mys hal", "bud", "shantideva-bodhicaryavatara nagarjuna-mmk",
  "The graded path to enlightenment set out as a complete curriculum from beginner to buddhahood, which founded the Gelug school and is why Tibetan Buddhism is organised around a scholastic syllabus rather than a lineage of shocks.")
w("milarepa-songs", "The Hundred Thousand Songs of Milarepa", "attrib. Milarepa", 1100, "c. 1100", "mys", "bud", "",
  "A murderer who became Tibet's most beloved yogi taught in improvised songs from caves, and the tradition kept them because they show the doctrine being lived by someone with a great deal to atone for.")
w("suzuki-essays-zen", "Essays in Zen Buddhism", "D. T. Suzuki", 1927, "1927", "mys stu", "jap", "platform-sutra mumonkan",
  "A Japanese scholar with excellent English presented Zen to the west as an experience beyond doctrine and beyond Buddhism itself, a framing later scholars have shown was shaped by his own nationalist and modernist moment.")
w("suzuki-zen-mind", "Zen Mind, Beginner's Mind", "Shunryu Suzuki", 1970, "1970", "mys lit", "ame", "dogen-shobogenzo",
  "Talks by a Japanese priest to Californian students, transcribed, and they succeeded where the scholarship did not because they describe posture, breath and attitude rather than explaining a philosophy.")
w("trungpa-spiritual-materialism", "Cutting Through Spiritual Materialism", "Chogyam Trungpa", 1973, "1973", "mys nrm", "bud", "tsongkhapa-lamrim",
  "A Tibetan lama told western students that the ego cheerfully collects spiritual attainments as it collects anything else, which is the most useful warning in the whole modern literature and was issued by a teacher whose own conduct supplied further evidence.")
w("nisargadatta-i-am-that", "I Am That", "Nisargadatta Maharaj", 1973, "1973", "mys", "ind", "shankara-brahmasutra",
  "A Bombay cigarette seller answered visitors' questions for years, and the transcripts became the most uncompromising statement of non-dual teaching available in English, with no practice recommended and no comfort offered.")
w("yogananda-autobiography", "Autobiography of a Yogi", "Paramahansa Yogananda", 1946, "1946", "nrm mys", "ind", "vivekananda-raja-yoga",
  "An Indian teacher's account of his own training, full of miracles reported flatly, which sold in the millions and is the book that put Kriya Yoga and the figure of the guru into American middle-class awareness.")
w("krishnamurti-dissolution", "The Dissolution of the Order of the Star", "Jiddu Krishnamurti", 1929, "1929", "nrm mys", "ind", "blavatsky-secret-doctrine",
  "The young man the Theosophists had raised to be the world teacher stood up before three thousand followers and dissolved the organisation, saying truth is a pathless land, which is the most complete public refusal of a role on this map.")
w("kitab-al-kafi", "Al-Kafi", "Muhammad al-Kulayni", 941, "c. AD 941", "rev hal", "isl", "quran",
  "The earliest of the four books of Shia hadith, collecting reports from the imams rather than only the Prophet, which is the point at which Shia and Sunni Islam acquire separately transmitted bodies of authority.")
w("ibn-sina-shifa", "Kitab al-Shifa", "Ibn Sina", 1020, "c. 1020", "doc", "isl", "plotinus-enneads",
  "The most complete philosophical system produced in the Islamic world, arguing to a necessary being whose existence is identical with its essence, and it is the target Ghazali attacks and the source Aquinas quietly uses.")
w("ibn-abd-al-wahhab-tawhid", "Kitab al-Tawhid", "Muhammad ibn Abd al-Wahhab", 1740, "c. 1740", "doc apo", "isl", "ibn-taymiyya-siyasa",
  "A short treatise arguing that most self-described Muslims had lapsed into associating others with God through saint veneration and tomb visits, and its alliance with a local emir produced the state that still carries that family's name.")
w("khomeini-velayat", "Velayat-e Faqih", "Ruhollah Khomeini", 1970, "1970", "hal doc", "ira", "kitab-al-kafi qutb-milestones",
  "Lectures given in exile arguing that in the absence of the hidden imam the qualified jurist should rule directly, which broke with Shia quietism and is the constitutional theory of the Islamic Republic.")
w("corbin-imagination", "L'Imagination creatrice dans le soufisme d'Ibn Arabi", "Henry Corbin", 1958, "1958", "stu ini", "eur", "ibn-arabi-fusus",
  "Corbin introduced the imaginal world, a real order between sense and intellect where visions actually occur, and it is the concept that made Islamic esotericism intelligible to European readers without reducing it to psychology.")
w("mendelssohn-jerusalem", "Jerusalem", "Moses Mendelssohn", 1783, "1783", "hal unb", "jew", "spinoza-tractatus",
  "A Jewish philosopher argued for a state with no coercive power over belief and for a Judaism that is revealed law rather than revealed doctrine, which is the founding document of Jewish emancipation and of the argument about its price.")
w("hirsch-nineteen-letters", "Neunzehn Briefe uber Judenthum", "Samson Raphael Hirsch", 1836, "1836", "doc hal", "jew", "mendelssohn-jerusalem",
  "Written as young German Jews were leaving observance in numbers, this argued that the law could be kept fully while living entirely inside modern culture, which is the programme of modern Orthodoxy.")
w("kook-orot", "Orot", "Abraham Isaac Kook", 1920, "1920", "mys doc", "jew", "luria-etz-chaim",
  "The first chief rabbi of Palestine read secular Zionist pioneers as unknowingly performing a holy work, which is a Lurianic reading of a political movement and the theological basis of religious Zionism.")
w("rubenstein-after-auschwitz", "After Auschwitz", "Richard Rubenstein", 1966, "1966", "doc unb", "jew", "kook-orot",
  "The first sustained Jewish argument that the covenant theology could not survive the camps, that a God who acts in history had failed the test, and the ferocity of the response defined post-Holocaust theology for both sides.")
w("heschel-sabbath", "The Sabbath", "Abraham Joshua Heschel", 1951, "1951", "lit mys", "jew", "talmud-bavli",
  "Heschel argued that Judaism builds cathedrals in time rather than space, and made a weekly legal obligation legible to readers with no obligations, which is why the book is quoted far outside its own tradition.")
w("zwingli-67-articles", "The Sixty-Seven Articles", "Huldrych Zwingli", 1523, "1523", "doc apo", "pro", "erasmus-novum",
  "Zurich's reform proceeded by public disputation before the city council rather than by princely protection, and the articles argued there took the break further than Luther on images and the eucharist, which split the reformation immediately.")
w("fox-journal", "The Journal of George Fox", "George Fox", 1694, "1694", "mys nrm", "ang", "bunyan-pilgrims-progress",
  "The founder of the Quakers recorded a religion with no clergy, no sacraments and no liturgy, resting on an inner light available to anyone in silence, and the movement's refusal of oaths and hat honour got thousands jailed.")
w("finney-revivals", "Lectures on Revivals of Religion", "Charles Finney", 1835, "1835", "nrm lit", "ame", "wesley-journal",
  "Finney argued that a revival is not a miracle but the right use of means, and set out the techniques, protracted meetings, the anxious bench, direct address, which turned conversion into a repeatable procedure.")
w("schweitzer-quest", "Von Reimarus zu Wrede", "Albert Schweitzer", 1906, "1906", "stu doc", "eur", "strauss-leben-jesu renan-vie-jesus",
  "Schweitzer reviewed a century of attempts to recover the historical Jesus and concluded that each author had found his own face at the bottom of the well, then argued the real figure was an apocalyptic prophet who expected the end and was wrong.")
w("fundamentals", "The Fundamentals", "various, funded by Lyman Stewart", 1910, "1910", "apo doc", "ame", "scofield-bible",
  "Ninety essays defending inerrancy, the virgin birth and the resurrection, mailed free to every pastor and student in the English-speaking world by an oil millionaire, and the movement took its name from the pamphlets.")
w("machen-christianity-liberalism", "Christianity and Liberalism", "J. Gresham Machen", 1923, "1923", "apo doc", "ame", "fundamentals harnack-wesen",
  "Machen's argument was not that liberal theology is wrong but that it is a different religion using the same vocabulary, which is the sharpest framing of the modernist split and was made by its most academically respectable opponent.")
w("niebuhr-moral-man", "Moral Man and Immoral Society", "Reinhold Niebuhr", 1932, "1932", "doc apo", "ame", "augustine-civitate",
  "Niebuhr argued that groups are permanently more selfish than the individuals composing them, so that appeals to conscience fail at scale and coercion is unavoidable, which made him the theologian American policymakers actually read.")
w("bultmann-demythologizing", "Neues Testament und Mythologie", "Rudolf Bultmann", 1941, "1941", "doc stu", "pro", "schweitzer-quest",
  "Bultmann proposed stripping the first-century cosmology from the message on the grounds that nobody using electric light believes in a three-storey universe, and the argument about what survives the stripping has not ended.")
w("tillich-systematic", "Systematic Theology", "Paul Tillich", 1951, "1951", "doc", "ame", "schleiermacher-reden",
  "Tillich reworked God as the ground of being rather than a being among others, on the method of correlating existential questions with theological answers, which made him legible to a mid-century readership that had stopped believing in a person.")
w("moltmann-theology-hope", "Theologie der Hoffnung", "Jurgen Moltmann", 1964, "1964", "doc esc", "pro", "barth-romerbrief",
  "A former prisoner of war put the future rather than the past at the centre, arguing that Christian hope is a promise that makes the present provisional, which supplied the theological engine for the liberation movements of the next decade.")
w("weil-attente-dieu", "Attente de Dieu", "Simone Weil", 1950, "1950", "mys", "eur", "john-cross-night",
  "Letters and essays by a woman who worked in factories, fought in Spain, refused baptism on principle and starved herself in wartime England, and her account of attention as the substance of prayer is unlike anything else written in the century.")
w("underhill-mysticism", "Mysticism", "Evelyn Underhill", 1911, "1911", "stu mys", "ang", "james-varieties",
  "The book that made the mystics a coherent subject in English, with a five-stage map of the mystic way drawn from the sources themselves, and it is still the doorway most English readers come through.")
w("climacus-ladder", "The Ladder of Divine Ascent", "John Climacus", 600, "c. AD 600", "mys hal", "orth", "benedict-rule",
  "Thirty steps of monastic ascent written by a Sinai abbot and read aloud in Orthodox monasteries every Lent since, which makes it the most continuously used practical manual in Christian history.")
w("symeon-hymns", "The Hymns of Divine Love", "Symeon the New Theologian", 1020, "c. 1020", "mys", "orth", "climacus-ladder",
  "Symeon insisted that conscious experience of the divine light is available now and necessary, against a hierarchy that preferred it safely in the past, and he was exiled for saying so before being canonised for it.")
w("isaac-syrian-homilies", "The Ascetical Homilies", "Isaac of Nineveh", 690, "c. AD 690", "mys", "orth", "climacus-ladder",
  "A Syriac bishop who resigned after five months to live alone wrote on the merciful heart that burns for all creation including the demons, and he is read across Orthodox, Catholic and even Sufi traditions.")
w("catherine-dialogue", "Il Dialogo della Divina Provvidenza", "Catherine of Siena", 1378, "1378", "mys hal", "chr", "eckhart-sermons",
  "Dictated in ecstasy by an illiterate laywoman who also browbeat a pope into returning from Avignon, and the combination of visionary text and successful political intervention is why she is a doctor of the Church.")
w("brother-lawrence-practice", "The Practice of the Presence of God", "Nicolas Herman, Brother Lawrence", 1691, "1691", "mys", "chr", "teresa-castle",
  "Conversations with a monastery cook who claimed to be as close to God among his pots as at the altar, which is the most compressed statement anywhere that contemplation does not require withdrawal from work.")
w("caussade-abandonment", "L'Abandon a la Providence divine", "Jean-Pierre de Caussade", 1741, "c. 1741", "mys", "chr", "ignatius-exercises",
  "The doctrine of the sacrament of the present moment, that whatever the next hour brings is the material of sanctity, written by a Jesuit director for nuns and published a century after his death.")
w("therese-histoire", "Histoire d'une ame", "Therese of Lisieux", 1898, "1898", "mys", "chr", "john-cross-night",
  "A Carmelite who died at twenty-four described a little way of confidence and small acts for people with no capacity for heroic asceticism, and it made her the most popular saint of the modern era within twenty years.")

# --- scholarship, cognition, and the wider world ---
w("mbiti-african-religions", "African Religions and Philosophy", "John Mbiti", 1969, "1969", "stu doc", "afr", "van-der-leeuw-phanomenologie",
  "A Kenyan theologian argued that African traditional religion is a coherent system rather than a stage on the way to something else, and his claim that Africans are notoriously religious set the terms for the field he was founding.")
w("popol-vuh", "Popol Vuh", "K'iche' Maya scribes", 1554, "c. 1554", "rev lit", "lat", "",
  "The Maya creation account written down in the Latin alphabet by converts a generation after the conquest, in order to save it, which makes the survival of Mesoamerican cosmology dependent on the script of the people who suppressed it.")
w("black-elk-speaks", "Black Elk Speaks", "Black Elk and John Neihardt", 1932, "1932", "rev stu", "ame", "",
  "An Oglala holy man's visions and the destruction of his people's world, recorded through his son's translation and a poet's shaping, and the layers of mediation are exactly why it has been fought over since.")
w("metraux-vodou", "Le Vaudou haitien", "Alfred Metraux", 1958, "1958", "stu lit", "lat", "ifa-corpus",
  "The first serious ethnography of Haitian Vodou, written by a Swiss anthropologist who attended the ceremonies, and it replaced a century of horror writing with an account of a functioning religious system.")
w("rappaport-ritual-religion", "Ritual and Religion in the Making of Humanity", "Roy Rappaport", 1999, "1999", "stu lit", "ame", "durkheim-formes",
  "Rappaport argued that ritual is the social act basic to humanity because performing a liturgy is itself the acceptance of an order, which lets a group establish conventions no lie can undermine, since the doing is the accepting.")
w("boyer-religion-explained", "Religion Explained", "Pascal Boyer", 2001, "2001", "stu unb", "eur", "durkheim-formes",
  "Boyer argued that religious concepts spread because they are minimally counterintuitive, violating just enough expectation to be memorable, which explains the recurring shapes of gods without appealing to need or function.")
w("atran-in-gods-we-trust", "In Gods We Trust", "Scott Atran", 2002, "2002", "stu unb", "ame", "boyer-religion-explained",
  "Atran treated religion as a by-product of ordinary cognitive systems, agency detection and coalition psychology, and argued that costly ritual works as a hard-to-fake signal of commitment.")
w("wilson-darwins-cathedral", "Darwin's Cathedral", "David Sloan Wilson", 2002, "2002", "stu", "ame", "durkheim-formes",
  "Against the by-product accounts, Wilson argued that religion is a group-level adaptation that makes cooperation possible, and used Calvin's Geneva as his worked case, which put group selection back into a live argument.")
w("norenzayan-big-gods", "Big Gods", "Ara Norenzayan", 2013, "2013", "stu", "ame", "atran-in-gods-we-trust wilson-darwins-cathedral",
  "Norenzayan's thesis is that watched people are nice people, that belief in moralising high gods let strangers cooperate at scale, and that the societies which built secular institutions to do the same job are the ones now losing the belief.")
w("bellah-religion-human-evolution", "Religion in Human Evolution", "Robert Bellah", 2011, "2011", "stu", "ame", "durkheim-formes eliade-eternel-retour",
  "Bellah's last book traced religion from the palaeolithic to the axial age, arguing that ritual and play precede belief and that nothing is ever lost, only reorganised, which is the most ambitious synthesis anyone has attempted in the field.")
w("masuzawa-world-religions", "The Invention of World Religions", "Tomoko Masuzawa", 2005, "2005", "stu unb", "ame", "asad-genealogies muller-science-religion",
  "Masuzawa showed that the tidy list of world religions was assembled in nineteenth-century European scholarship for European purposes, which means the shelf itself is an artefact rather than a discovery.")
w("josephson-storm-myth-disenchantment", "The Myth of Disenchantment", "Jason Josephson-Storm", 2017, "2017", "stu unb", "ame", "masuzawa-world-religions weber-protestant-ethic",
  "Storm showed that the founders of the disenchantment thesis were themselves involved in occultism and spiritualism, and that magic never went away, which undercuts the story modernity tells about its own origins.")
w("katz-mysticism-context", "Language, Epistemology and Mysticism", "Steven Katz", 1978, "1978", "stu mys", "ame", "underhill-mysticism otto-heilige",
  "Katz argued that there is no unmediated mystical experience, that a Kabbalist has Kabbalistic experiences and a Buddhist Buddhist ones, which demolished the perennialist assumption that the mystics all report the same thing.")
w("zaehner-mysticism", "Mysticism Sacred and Profane", "R. C. Zaehner", 1957, "1957", "stu mys", "ang", "huxley-doors",
  "Written directly against Huxley, arguing that drug experience, nature mysticism and theistic union are three different things and that collapsing them is a category error, which is the founding statement of the case Katz later formalised.")


# ---- px per year, by stretch of time ----
SCALE = [
    (-3000, -800, 0.06),
    (-800,  -200, 0.50),
    (-200,   700, 0.50),
    (700,   1400, 0.50),
    (1400,  1650, 1.40),
    (1650,  1800, 2.50),
    (1800,  1900, 7.00),
    (1900,  1965, 13.0),
    (1965,  2000, 16.0),
    (2000,  2030, 20.0),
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

    for r in works:
        r["e"] = next((e[0] for e in ERAS if e[2] <= r["y"] < e[3]), ERAS[-1][0])

    edges = sum(len(r["inf"]) for r in works)
    per_field = {f[0]: 0 for f in FIELDS}
    for r in works:
        for f in r["f"]:
            per_field[f] += 1

    doc = {
        "meta": {
            "title": "The Map of Spirituality",
            "gutter": "kind of work",
            "lede": ("What men have held sacred, and what they wrote to explain, defend, systematise, "
                     "attack or replace it. Time runs left to right, one lane per kind of work, and an "
                     "arrow means the later work read the earlier one. The line each entry carries is "
                     "the condition in the world that made it appear when it did."),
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
