#!/usr/bin/env python3
"""Builds frontend/data/statecraft.json, the chronological map of statecraft.

Formation is the deliberate shaping of what a people is: its character, its
appetites, its sense of who it is and what is worth wanting. Every row here is
a document that treats a population as something that can be made rather than
found, or that studies someone else doing it. Law codes, mirrors for princes,
rules of religious orders, school statutes, propaganda manuals, budget
doctrines, initiation rituals, surveillance prospectuses.

Time runs left to right, one lane per instrument, edges pointing from a work to
the works it drew on. Each row carries a `why`: the condition in the world that
made that document appear when it did rather than three centuries earlier.

Run:  python3 scripts/build_statecraft.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "frontend" / "data" / "statecraft.json"

# ---- the instruments: one lane each, in reading order ----
FIELDS = [
    ("rul", "Rule & Reason of State",   "the manuals, written by and for people who decide"),
    ("eli", "Elites & Oligarchy",       "who actually rules, how it recruits, how it rots"),
    ("law", "Law & Institutions",       "the rule that outlives the man who wrote it"),
    ("sac", "The Sacred & Legitimacy",  "ritual, kingship, sacrifice, the right to be obeyed"),
    ("pai", "Formation & Paideia",      "schools, orders, rites: making the kind of man you need"),
    ("nat", "Nations & Identity",       "manufacturing a people and its memory"),
    ("opi", "Opinion & Propaganda",     "crowds, publics, the short-horizon work on belief"),
    ("adm", "Administration & Legibility", "counting, registering, and the science of ordering"),
    ("mon", "Money & Fiscal Power",     "the exchequer as the skeleton of the state"),
    ("sec", "Secrecy & Intelligence",   "concealment as a social form and a budget line"),
    ("cri", "Critique & Counter-Reading", "the texts written to expose the machinery"),
    ("mac", "Machines & the Digital Order", "feedback, information, and government by signal"),
]

# ---- traditions: colour and filter only, never layout ----
TRADITIONS = {
    "ane": "Ancient Near East",
    "egy": "Egypt",
    "gre": "Greek",
    "rom": "Roman",
    "chi": "China",
    "ind": "India",
    "isl": "Islamic",
    "jew": "Jewish",
    "chr": "Latin Christendom",
    "eur": "Continental Europe",
    "ang": "Britain & Ireland",
    "ame": "United States",
    "lat": "Latin America",
    "rus": "Russia",
    "afr": "Africa & diaspora",
}

# ---- eras: the bands behind the tree and the stops on the timeline bar ----
ERAS = [
    ("scribe", "The Scribal Orders", -2400, -500,
     "Irrigation, granaries and tribute produce a literate administrative class before they produce anything anyone would call politics. The first documents about forming people are instructions to officials and published law, because a king who cannot be everywhere needs subordinates who behave the same way in his absence."),
    ("polis", "Polis and Empire", -500, 200,
     "Coinage, iron and a belt of warring states from the Aegean to the Yellow River. Rule stops being the management of a household and becomes a problem with a literature, and in Greece, China and India at nearly the same moment someone writes down that the regime makes the man rather than the reverse."),
    ("chris", "Christendom and the Caliphate", 200, 1250,
     "Two universal religions inherit an imperial administrative machine and put it to a new purpose. The question shifts from producing a citizen to producing a soul, and the institutions built to do it, the monastery, the madrasa, the chancery, turn out to be the most durable formation systems ever run."),
    ("mirror", "The Schools and the Mirror", 1250, 1500,
     "Universities, a recovered Aristotle, a canon law with courts behind it, and courts rich enough to commission advice. Writing for rulers becomes a genre with conventions, and for the first time someone stands outside the cycle of dynasties and asks what makes cohesion decay on a schedule."),
    ("ragion", "Reason of State", 1500, 1650,
     "Printing, gunpowder, a schism nobody can win and a New World nobody predicted. Rule is cut loose from the duty to be virtuous and restated as a technical problem, and within a century it has a name, a bibliography and a shelf of manuals written by people who were in the room."),
    ("police", "The Well-Ordered State", 1650, 1789,
     "Standing armies and their debts force states to count what they have. Cameralism, statistics and the old wide sense of police, the whole internal ordering of a realm toward its flourishing, arrive together, and the state acquires for the first time the ambition to improve its population as a deliberate programme."),
    ("nation", "Revolution and the Nation", 1789, 1870,
     "A revolution proves a people can be refounded by decree, and then that the refounding can fail. Everyone who writes afterwards is answering it, either by building the machinery to manufacture a nation on purpose or by explaining what the machinery costs."),
    ("mass", "Mass Politics", 1870, 1918,
     "Compulsory schooling, conscription, railways, the mass-circulation press and the franchise arrive within one generation. The population becomes visible, addressable and dangerous at the same time, and a science of crowds, elites and public opinion is invented to handle it."),
    ("engine", "The Engineered Century", 1918, 1945,
     "Total war showed that whole societies could be mobilised, and the peace showed that the machinery did not switch off. Everything in this band is written either to run that machinery or to warn about it, usually by people who had watched it work from inside."),
    ("admin", "The Administered Peace", 1945, 1990,
     "Camps, the bomb, decolonisation, the welfare state and the computer. Rule stops looking like command and starts looking like administration, and the sharpest books of the period are about power that no one experiences as power."),
    ("now", "The Present Machinery", 1990, 2030,
     "Networks, models and continuous measurement. Formation stops needing a school or a newspaper because the instrument is now ambient, and the doctrine papers are written by defence ministries rather than by philosophers."),
]

# id, title, author, year, display year, fields (first = lane), tradition,
# influences (ids), why it appeared then
W = []
def w(i, t, a, y, d, f, tr, inf, why):
    W.append(dict(i=i, t=t, a=a, y=y, d=d, f=f.split(), tr=tr,
                  inf=inf.split() if inf else [], why=why))


# ------------------------------------------------------- the scribal orders ----
w("ptahhotep", "The Maxims of Ptahhotep", "attrib. Ptahhotep", -2375, "c. 2375 BC", "pai rul", "egy", "",
  "A bureaucracy large enough that the king cannot supervise it needs officials who behave the same way unobserved, so the oldest surviving book on forming a man is a vizier teaching his son how to speak to superiors, handle inferiors and refuse a bribe.")
w("hammurabi", "The Code of Hammurabi", "Hammurabi of Babylon", -1754, "1754 BC", "law rul", "ane", "ptahhotep",
  "An empire stitched from conquered city-states with incompatible customs needed one published rule, so that a Babylonian judge and a Sumerian judge would decide the same case the same way and the losing party would blame the law rather than the king.")
w("amenemope", "The Instruction of Amenemope", "Amenemope", -1300, "c. 1300 BC", "pai", "egy", "ptahhotep",
  "New Kingdom Egypt grew rich enough that the danger to an official stopped being poverty and became greed, so the advice turns inward and starts praising the silent man over the hot one.")
w("deuteronomy", "Deuteronomy", "compiled in Judah", -622, "c. 622 BC", "law sac pai", "jew", "hammurabi",
  "A small kingdom between two empires centralised its cult and rewrote its law as a covenant to be recited, taught to children and read aloud every seven years, which is the earliest surviving design for a people that carries its own constitution in its memory.")

# ----------------------------------------------------------- polis and empire ----
w("analects", "The Analects", "followers of Confucius", -480, "c. 480 BC", "pai sac", "chi", "",
  "The Zhou order had collapsed into warring states run by force, and a failed official argued that a ruler who guides by punishment gets subjects who evade and feel no shame, while one who guides by ritual gets subjects who correct themselves, which is the oldest clear statement that forming beats commanding.")
w("shujing", "The Book of Documents", "Zhou scribes", -1000, "c. 1000 BC", "sac rul nat", "chi", "",
  "The Zhou had overthrown the Shang and needed a justification that was not merely victory, so the announcements collected here assert that heaven withdraws its mandate from a house that misrules, which makes legitimacy conditional and revocable and gives China a permanent test for whether a dynasty still holds it.")
w("suntzu", "The Art of War", "Sun Tzu", -500, "c. 500 BC", "sec rul", "chi", "",
  "States large enough to field standing armies made war a professional matter, and the thirteenth chapter is the oldest surviving argument that paying agents is cheaper than losing a campaign, listing five kinds of spy as a normal line in the budget.")
w("republic", "The Republic", "Plato", -375, "c. 375 BC", "pai rul", "gre", "",
  "Athens had executed his teacher by majority vote, so Plato designed a city from scratch and put the education of its guardians at the centre, arguing that music and gymnastics shape the soul before any argument can reach it, and that the city needs a founding story its designers know to be false.")
w("politics", "Politics", "Aristotle", -335, "c. 335 BC", "pai rul law", "gre", "republic",
  "Writing with a hundred and fifty collected constitutions in front of him, Aristotle drew the conclusion the collection forced: each regime survives by producing citizens fitted to it, so education must be public, uniform, and designed backwards from the regime it is meant to keep standing.")
w("lord-shang", "The Book of Lord Shang", "school of Shang Yang", -338, "c. 338 BC", "rul law adm", "chi", "",
  "Qin was a backward frontier state that needed to out-organise richer neighbours, and its chancellor rebuilt it on registration, mutual-responsibility groups, published law and rewards keyed only to farming and fighting, deliberately destroying every loyalty that competed with the state.")
w("arthashastra", "Arthashastra", "Kautilya", -300, "c. 300 BC", "rul sec adm", "ind", "",
  "A subcontinent of rival kingdoms rewarded whoever could run an actual administration, so the manual covers the king's daily timetable, the salaries of spies, famine reserves and the management of vice, treating intelligence as a budgeted department rather than an expedient.")
w("hanfeizi", "Han Feizi", "Han Fei", -233, "c. 233 BC", "rul law", "chi", "lord-shang analects",
  "The Legalist case reached its final form in a stuttering prince's argument that a ruler who depends on his ministers being virtuous has built on sand, and that only method, position and law let a mediocre man govern a large state safely.")
w("salt-iron", "Discourses on Salt and Iron", "Huan Kuan", -81, "81 BC", "mon rul", "chi", "hanfeizi",
  "Han officials met to argue whether the state should keep the monopolies that had paid for the frontier wars, and the transcript is the first surviving debate on whether an economy exists to enrich subjects or to fund the state that forms them.")
w("cicero-republica", "De re publica", "Cicero", -51, "51 BC", "law rul sac", "rom", "politics",
  "A republic visibly dying of its own generals produced a consul's attempt to argue that the Roman constitution was the best regime because it had been grown rather than designed, and that its decay was moral before it was institutional.")
w("plutarch-lycurgus", "Life of Lycurgus", "Plutarch", 100, "c. AD 100", "pai nat", "gre", "republic politics",
  "A Greek writing for Roman patrons preserved the most extreme formation system antiquity produced, a lawgiver who redistributed the land, banned coined money and took children from their parents at seven, and framed it as one man consciously designing a national character.")
w("corpus-hermeticum", "The Corpus Hermeticum", "anonymous, Alexandria", 150, "c. AD 150", "sac", "egy", "",
  "Greek-speaking Egypt under Roman rule produced texts claiming to be ancient priestly wisdom, teaching that man contains the cosmos and can ascend to the divine, and one of them states plainly that men make gods, filling statues with spirit by rite, which is the ancestor of every later claim that collective practice can produce an operative presence.")
w("apocryphon-john", "The Apocryphon of John", "anonymous", 180, "c. AD 180", "cri sac", "egy", "",
  "Under an empire that could not be reformed, some Christians concluded the world itself was the botched work of a lesser god and its rulers were jailers, dividing mankind by nature into those who carry the spark and those who cannot wake, which is the founding text of every elite that understands itself as awake among sleepers.")

# ------------------------------------------------ christendom and the caliphate ----
w("augustine-civitate", "De civitate Dei", "Augustine of Hippo", 426, "AD 426", "sac cri", "chr", "cicero-republica",
  "Rome had been sacked and the pagans blamed the new religion, so a bishop answered by denying the empire was ever the real polity, splitting history into two cities with different loves, and thereby giving the West a permanent way to hold worldly order at arm's length while still obeying it.")
w("benedict-rule", "The Rule of Saint Benedict", "Benedict of Nursia", 530, "c. AD 530", "pai adm", "chr", "augustine-civitate",
  "With the western administration gone, a small book set out a horarium, an obedience structure, a probation period and an abbot's authority, and produced the most successful formation institution in European history, copied for fourteen centuries because it worked without any state behind it.")
w("justinian-corpus", "Corpus Juris Civilis", "commission of Justinian", 534, "AD 534", "law adm", "rom", "hammurabi",
  "An emperor trying to reconquer the west needed a single usable law out of a thousand years of accumulated Roman rulings, and the compilation his lawyers produced became the text every later European state reached for when it wanted to sound legitimate.")
w("admonitio", "Admonitio generalis", "court of Charlemagne", 789, "AD 789", "pai adm law", "chr", "benedict-rule justinian-corpus",
  "A Frankish king who had conquered faster than he could govern issued a programme to correct the clergy, standardise the liturgy and open schools, on the reasoning that an empire of illiterate priests cannot transmit anything, which is the first medieval attempt at a formation policy for a whole realm.")
w("siyasatnama", "Siyasatnama", "Nizam al-Mulk", 1091, "1091", "rul adm sec", "isl", "arthashastra",
  "A vizier who had held a Turkish military empire together for thirty years wrote down how it was done, court management, the postal intelligence service, the madrasas he founded to supply loyal jurists, and was assassinated the year he finished it.")
w("gratian", "Decretum Gratiani", "Gratian", 1140, "c. 1140", "law", "chr", "justinian-corpus",
  "A century of papal reform had produced contradictory canons, and a Bolognese teacher reconciled them into a systematic book, giving the Church the first fully worked legal science in Europe and the model every royal chancery then imitated.")
w("policraticus", "Policraticus", "John of Salisbury", 1159, "1159", "rul law sac", "chr", "cicero-republica gratian",
  "An English clerk who had watched popes and kings at close range wrote the first full medieval treatise on the ruler as an office with duties, comparing the realm to a body, and stated plainly that a prince who breaks the law becomes a tyrant whom it is lawful to kill.")
w("averroes-decisive", "The Decisive Treatise", "Ibn Rushd", 1180, "c. 1180", "pai cri", "isl", "politics",
  "A jurist in Cordoba was asked whether philosophy was permitted, and answered that scripture obliges the capable to demonstrate while obliging them equally to keep demonstration away from those it would destroy, which turns truth-telling into a dosage schedule with legal force.")
w("maimonides-guide", "The Guide for the Perplexed", "Moses Maimonides", 1190, "1190", "cri pai", "jew", "averroes-decisive",
  "Writing for the educated Jew whose philosophy had made his scripture unreadable, Maimonides announced in his own introduction that the book contains deliberate contradictions, listed the causes of contradiction in books, and named intentional concealment as one of them.")

# --------------------------------------------------- the schools and the mirror ----
w("aquinas-deregno", "De Regno", "Thomas Aquinas", 1267, "c. 1267", "rul sac law", "chr", "politics policraticus",
  "Asked by a crusader king how to govern, Aquinas wrote the mirror as a treatise on the office rather than the man, arguing that a king exists to lead his people to virtue and beyond that to God, which makes bad government a failure of purpose rather than of technique.")
w("aquinas-law", "Summa Theologiae, the Treatise on Law", "Thomas Aquinas", 1272, "1272", "law sac", "chr", "aquinas-deregno gratian",
  "The universities had recovered Aristotle and needed his politics reconciled with revelation, and the eight questions on law that resulted defined law as an ordinance of reason for the common good, which every later European argument about legitimate authority either builds on or defects from.")
w("muqaddimah", "The Muqaddimah", "Ibn Khaldun", 1377, "1377", "eli nat sac", "isl", "siyasatnama",
  "A diplomat who had served and outlived a series of collapsing North African dynasties stepped outside the chronicle to ask why they all lasted about four generations, and answered with asabiyya, the group feeling that conquest requires and that luxury then dissolves.")
w("pico-oration", "Oration on the Dignity of Man", "Giovanni Pico della Mirandola", 1486, "1486", "pai", "eur", "corpus-hermeticum",
  "A young Florentine with access to newly translated Hermetic and Kabbalistic texts inverted the ancient claim: man is great not because he contains the cosmos but because he has no fixed nature at all, which is the charter every later programme for improving the species has quoted without knowing it.")

# --------------------------------------------------------------- reason of state ----
w("principe", "Il Principe", "Niccolo Machiavelli", 1513, "1513", "rul", "eur", "policraticus",
  "A dismissed and tortured Florentine secretary, writing to get his job back, described what rulers actually did rather than what the mirrors said they should, and severed the assumption that had held since Aquinas, that effective rule and virtuous rule are the same problem.")
w("discorsi", "Discorsi sopra la prima deca di Tito Livio", "Niccolo Machiavelli", 1517, "1517", "rul eli sec", "eur", "principe cicero-republica",
  "The same man writing for republicans rather than princes produced the longer and better book, including the longest chapter he ever wrote, on conspiracies, because Florence ran on them and he had watched the arithmetic that decides which ones work.")
w("more-utopia", "Utopia", "Thomas More", 1516, "1516", "pai nat cri", "ang", "republic",
  "Enclosure was turning English peasants into vagrants and hanging them for it, and a royal servant answered with an island where property, schooling, dress and working hours are all designed together, inventing the genre in which a whole society is specified from first principles.")
w("castiglione-cortegiano", "Il Libro del Cortegiano", "Baldassare Castiglione", 1528, "1528", "pai eli", "eur", "",
  "Italian courts had become the places where power was actually distributed, so a diplomat wrote the curriculum for the man who wants to be at one, including the doctrine of studied carelessness, which is the first European handbook on manufacturing a personal manner for a professional purpose.")
w("guicciardini-ricordi", "Ricordi", "Francesco Guicciardini", 1530, "1530", "rul", "eur", "discorsi",
  "Machiavelli's older colleague, who had actually governed provinces and negotiated with popes, wrote private maxims correcting him from experience, warning against reasoning from Roman examples and against every general rule including his own.")
w("calvin-institutio", "Institutio Christianae religionis", "John Calvin", 1536, "1536", "pai sac law", "eur", "augustine-civitate",
  "A French exile in Basel wrote a systematic manual for a church that had to be built from nothing without state protection, and the polity it specified, elders, consistory, discipline and schooling, turned Geneva into the most closely formed population in Europe.")
w("bodin-republique", "Les Six Livres de la Republique", "Jean Bodin", 1576, "1576", "law rul", "eur", "aquinas-law",
  "France was dismembering itself in religious war, and a jurist answered that the disease was divided command, defining sovereignty as the absolute and perpetual power to make law without consent, which is the concept every modern state still runs on.")
w("botero-ragion", "Della ragion di Stato", "Giovanni Botero", 1589, "1589", "rul adm mon", "eur", "principe bodin-republique",
  "A Jesuit-trained writer set out to answer Machiavelli without conceding the field, and in doing so made the term reason of state respectable and argued that the real substance of power is population and its productivity, which puts demography on the ruler's desk for the first time.")
w("lipsius-politica", "Politicorum libri sex", "Justus Lipsius", 1589, "1589", "rul pai", "eur", "principe",
  "The Netherlands revolt taught a generation that states survive by discipline rather than by piety, and Lipsius fused Tacitus with Stoicism into a doctrine of constancy, drilled armies and calculated prudence that European courts adopted almost immediately.")
w("fama", "Fama Fraternitatis", "anonymous, Tubingen circle", 1614, "1614", "sec", "eur", "pico-oration",
  "A manifesto announced a hidden brotherhood of learned reformers that did not exist, one of its likely authors later called it a jest, and within two generations the announcement had assembled its own referent in the correspondence networks that fed the Royal Society.")
w("naude-coups", "Considerations politiques sur les coups d'Estat", "Gabriel Naude", 1639, "1639", "rul sec", "eur", "discorsi",
  "Richelieu's librarian, writing for a readership of about a dozen, produced the first treatise on the extraordinary stroke, the secret action taken outside law to save the state, and defended surprise and speed as the whole art.")
w("gracian-oraculo", "Oraculo manual y arte de prudencia", "Baltasar Gracian", 1647, "1647", "pai eli", "eur", "castiglione-cortegiano guicciardini-ricordi",
  "A Jesuit in a declining Spain compressed court survival into three hundred maxims, on the assumption that a man of talent without the art of presenting himself will be beaten by a fool who has it.")

# ---------------------------------------------------------- the well-ordered state ----
w("leviathan", "Leviathan", "Thomas Hobbes", 1651, "1651", "sac law rul", "ang", "bodin-republique augustine-civitate",
  "Writing in exile while England killed its king, Hobbes rebuilt authority on fear and contract instead of descent or divine right, and devoted a quarter of the book to religion because he had concluded that competing claims about the invisible world are what tear a commonwealth apart.")
w("mazarin-breviaire", "Breviarium politicorum", "attrib. Jules Mazarin", 1684, "1684", "rul sec", "eur", "naude-coups gracian-oraculo",
  "A pocket manual published under a dead cardinal's name taught dissimulation as a daily practice, how to listen, how to promise, how to arrange your face, and sold because a court career had become a technical skill with no school.")
w("richelieu-testament", "Testament politique", "Armand-Jean du Plessis de Richelieu", 1688, "1688", "rul adm", "eur", "botero-ragion",
  "The minister who had broken the Huguenot places of safety and the great nobility left his king a working memorandum on how it was done, the first document in which a European state is discussed frankly as a machine with parts that can be rebuilt.")
w("bossuet-politique", "Politique tiree des propres paroles de l'Ecriture sainte", "Jacques-Benigne Bossuet", 1709, "1709", "sac rul", "eur", "leviathan",
  "Tutor to the dauphin at the summit of European monarchy, Bossuet argued divine right verse by verse, producing the strongest sincere statement of sacral kingship ever written, which is why it is the right measure for everything that replaced it.")
w("anderson-constitutions", "The Constitutions of the Free-Masons", "James Anderson", 1723, "1723", "pai eli", "ang", "fama",
  "London lodges organising into a Grand Lodge needed a public charter, and the one they printed required only the religion in which all men agree, creating the first sizeable institution in Christendom where confessional identity was checked at the door, and drawing Rome's condemnation within fifteen years.")
w("vico-scienza", "Scienza Nuova", "Giambattista Vico", 1725, "1725", "nat cri sac", "eur", "policraticus",
  "An underpaid Neapolitan professor argued against the Cartesians that the one thing men can truly know is what men have made, which is history, and produced the first theory of nations passing through fixed stages of poetry, heroism and reason before dissolving.")
w("montesquieu-esprit", "De l'esprit des lois", "Charles de Secondat, baron de Montesquieu", 1748, "1748", "law nat adm", "eur", "politics vico-scienza",
  "Twenty years of comparison convinced a Bordeaux magistrate that laws are not commands imposed on a blank people but the product of climate, religion, commerce and manners, and Book XIX asks the operator's question directly, how legislation forms the general spirit of a nation.")
w("justi-policey", "Grundsatze der Policeywissenschaft", "Johann Heinrich Gottlob von Justi", 1756, "1756", "adm mon", "eur", "botero-ragion",
  "German states too small to win wars competed instead on internal order, and cameralism gave their officials a curriculum: population, manufactures, sanitation, roads and morals treated as one administrative science aimed at increasing the strength of the whole.")
w("rousseau-contrat", "Du contrat social", "Jean-Jacques Rousseau", 1762, "1762", "sac nat law", "eur", "leviathan montesquieu-esprit",
  "Rousseau's problem was how a people could obey only itself, and his answers created two of this map's load-bearing concepts, the lawgiver who must feel capable of changing human nature, and the civil religion, a minimal state creed with holidays and oaths, because a republic that sacralises nothing will not hold.")
w("rousseau-emile", "Emile, ou De l'education", "Jean-Jacques Rousseau", 1762, "1762", "pai", "eur", "rousseau-contrat",
  "The same year and the same author, from the other end: if the citizen has to be made, the making starts in infancy, and the book specifies an environment engineered so completely that the child believes he is free while every choice available to him has been arranged.")
w("smith-wealth", "An Inquiry into the Nature and Causes of the Wealth of Nations", "Adam Smith", 1776, "1776", "mon", "ang", "salt-iron justi-policey",
  "Written against the mercantilist assumption that a state enriches itself by directing trade, and remembered for the invisible hand, though it also contains the flat observation that merchants of the same trade conspire against the public whenever they meet, without needing to meet.")
w("federalist", "The Federalist", "Alexander Hamilton, James Madison and John Jay", 1788, "1788", "law rul", "ame", "montesquieu-esprit bodin-republique",
  "A ratification campaign forced its authors to explain in public how a constitution is engineered against its own citizens' worst behaviour, and the tenth paper's argument, that faction is controlled by scale rather than by virtue, is the most consequential piece of institutional design writing in English.")

# ------------------------------------------------------- revolution and the nation ----
w("burke-reflections", "Reflections on the Revolution in France", "Edmund Burke", 1790, "1790", "cri nat", "ang", "montesquieu-esprit",
  "Written while the Revolution was still popular in England, this is the first argument that a society is a slowly accumulated inheritance which cannot be redesigned from reason without destroying the affections that made it governable, and it invented the vocabulary conservatism has used since.")
w("humboldt-bildung", "Ideen zu einem Versuch, die Granzen der Wirksamkeit des Staats zu bestimmen", "Wilhelm von Humboldt", 1792, "1792", "pai", "eur", "rousseau-emile",
  "A Prussian aristocrat argued that the state should stay out of the formation of persons because only self-directed cultivation produces real individuality, and then, twenty years later, personally built the state school and university system that formed Prussians for a century.")
w("maistre-considerations", "Considerations sur la France", "Joseph de Maistre", 1796, "1796", "sac cri", "eur", "burke-reflections",
  "A Savoyard exile watching the Terror concluded that the Revolution was providential punishment rather than human achievement, and stated the doctrine at full strength: constitutions are grown not written, and the executioner is the hidden foundation of every social order.")
w("barruel-jacobinisme", "Memoires pour servir a l'histoire du jacobinisme", "Augustin Barruel", 1797, "1797", "sec cri", "eur", "anderson-constitutions",
  "An exiled Jesuit explained the Revolution as the execution of a plot laid by philosophers, Freemasons and Illuminati, and founded the entire genre of conspiratorial history, which is worth reading precisely to learn its tells before meeting them elsewhere.")
w("robison-proofs", "Proofs of a Conspiracy", "John Robison", 1797, "1797", "sec cri", "ang", "barruel-jacobinisme",
  "An Edinburgh professor of natural philosophy published the English parallel to Barruel the same year, and the coincidence of two independent authors reaching the same conclusion did more for the theory's credibility than either book's evidence.")
w("fichte-reden", "Reden an die deutsche Nation", "Johann Gottlieb Fichte", 1808, "1808", "nat pai", "eur", "rousseau-emile humboldt-bildung",
  "Delivered in Berlin under French occupation, these lectures argued that a defeated people could be rebuilt by a new national education reaching every child, and they are the founding document of the idea that schooling is how you manufacture a nation.")
w("savigny-beruf", "Vom Beruf unsrer Zeit fur Gesetzgebung und Rechtswissenschaft", "Friedrich Carl von Savigny", 1814, "1814", "law nat", "eur", "burke-reflections vico-scienza",
  "Asked whether Germany should adopt a French-style code, Savigny said no, because law grows from the common consciousness of a people the way language does, which gave nineteenth-century nationalism its most respectable scholarly instrument.")
w("maistre-dupape", "Du Pape", "Joseph de Maistre", 1819, "1819", "sac", "eur", "maistre-considerations",
  "Having decided that sovereignty must be absolute or nothing, Maistre followed the logic to its end and located the last guarantor above every state, in an infallible papacy, which is the purest statement of the case that no order stands without something outside it that cannot be appealed.")
w("hegel-rechts", "Grundlinien der Philosophie des Rechts", "Georg Wilhelm Friedrich Hegel", 1820, "1820", "law sac", "eur", "rousseau-contrat",
  "Written for a Prussia reforming itself after Napoleon, this argues that freedom is not the absence of constraint but the possession of institutions worth belonging to, family, civil society and state, which is the strongest philosophical case ever made for formation as liberation.")
w("clausewitz-kriege", "Vom Kriege", "Carl von Clausewitz", 1832, "1832", "rul", "eur", "principe",
  "A Prussian staff officer who had watched Napoleon mobilise a whole nation concluded that war had escaped the cabinet, and defined it as the continuation of policy by other means, with the people's passion as one of the three forces any commander is actually managing.")
w("tocqueville-democratie", "De la democratie en Amerique", "Alexis de Tocqueville", 1835, "1835", "nat cri", "eur", "montesquieu-esprit",
  "Sent to study prisons, Tocqueville came back with the argument that what sustains the American republic is not its laws but its manners and habits of association, and with the first description of the soft despotism a democratic state could exercise over an equal, isolated and comfortable population.")
w("list-nationale-system", "Das nationale System der politischen Okonomie", "Friedrich List", 1841, "1841", "mon nat", "eur", "smith-wealth",
  "An exiled German who had seen American development argued that Smith's free trade was the ladder a leading economy kicks away, and that a nation must first build its productive powers behind tariffs, which is the standard reference for every later state that industrialised on purpose.")
w("donoso-ensayo", "Ensayo sobre el catolicismo, el liberalismo y el socialismo", "Juan Donoso Cortes", 1851, "1851", "sac cri", "eur", "maistre-dupape",
  "A Spanish diplomat who had watched 1848 up close concluded that every political question is a theological question in disguise, and that a society which stops believing will be governed by a policeman on every corner instead.")
w("levi-dogme", "Dogme et rituel de la haute magie", "Eliphas Levi", 1856, "1856", "opi", "eur", "corpus-hermeticum",
  "A failed seminarian in Paris fused Kabbalah, Hermetism, tarot and mesmerism into one system with two pillars, the trained will and the medium it works through, and every later occult school in Europe and America is downstream of these two volumes.")
w("tocqueville-ancien", "L'Ancien Regime et la Revolution", "Alexis de Tocqueville", 1856, "1856", "cri nat adm", "eur", "tocqueville-democratie",
  "Working in the intendants' archives, Tocqueville found that the centralised state the Revolution was supposed to have created already existed under the monarchy, and that reform, not oppression, is what precipitates revolution, which remains the most uncomfortable finding in the field.")
w("fustel-cite", "La Cite antique", "Numa Denis Fustel de Coulanges", 1864, "1864", "sac nat", "eur", "plutarch-lycurgus",
  "A young French historian argued that the ancient city was a religious corporation before it was anything political, that citizenship was communion and revolution was a change of cult, which reframed the whole classical inheritance as a formation system rather than a constitutional one.")
w("bagehot-english-constitution", "The English Constitution", "Walter Bagehot", 1867, "1867", "rul cri eli", "ang", "federalist",
  "Written as the franchise was about to widen, this splits a constitution into the dignified parts that command reverence and the efficient parts that do the work, and observes without embarrassment that the emotional attention of the population is deliberately parked on the former.")
w("marx-kapital", "Das Kapital, volume I", "Karl Marx", 1867, "1867", "mon cri", "eur", "smith-wealth hegel-rechts",
  "Thirty years of British factory inspectors' reports gave Marx the evidence for a theory in which the working day, the school and the family are all shaped by what capital needs a worker to be, which put production at the centre of every later account of how people are formed.")

# ------------------------------------------------------------------ mass politics ----
w("pike-morals-dogma", "Morals and Dogma", "Albert Pike", 1871, "1871", "sec pai", "ame", "anderson-constitutions levi-dogme",
  "The Scottish Rite in the American South needed a coherent body of doctrine for its degrees, and the result is the clearest printed admission by a real initiatic body that the lower grades are intentionally given readings their members will later have to discard.")
w("taine-origines", "Les Origines de la France contemporaine", "Hippolyte Taine", 1876, "1876", "cri nat", "eur", "tocqueville-ancien",
  "The Commune convinced a positivist literary critic to spend twenty years in the revolutionary archives, and he came out arguing that the abstract reasoning of the philosophes had produced a governing class incapable of seeing actual Frenchmen, which is the sharpest indictment of rule by theory in French.")
w("ferry-laws", "The Ferry Laws", "Jules Ferry and the French Republic", 1882, "1882", "pai nat law", "eur", "fichte-reden",
  "A republic that had just lost a war and a civil conflict made primary schooling free, compulsory and secular, and staffed it with teachers explicitly understood as agents of the nation, which produced the best documented case of a state deliberately manufacturing a people.")
w("leo-immortale", "Immortale Dei", "Leo XIII", 1885, "1885", "sac law", "chr", "aquinas-law donoso-ensayo",
  "With the Church stripped of temporal power across Europe, Leo restated the doctrine of the Christian constitution of states, conceding the form of modern government while denying its philosophy, which is the beginning of a strategy of influence without sovereignty.")
w("pastor-popes", "Geschichte der Papste", "Ludwig von Pastor", 1886, "1886", "sac adm eli", "eur", "",
  "The Vatican archives opened to a Catholic historian for the first time, and the volumes that resulted set the standard against which every later claim about curial machinery, sincere or hostile, has to be measured.")
w("blavatsky-secret-doctrine", "The Secret Doctrine", "Helena Blavatsky", 1888, "1888", "pai opi", "rus", "levi-dogme",
  "A generation whose religion had been damaged by Darwin and geology was offered an alternative in which evolution has a direction, humanity ascends through stages, and hidden masters supervise the ascent, a template that outlived the book by a century.")
w("leo-rerum", "Rerum Novarum", "Leo XIII", 1891, "1891", "sac mon", "chr", "leo-immortale marx-kapital",
  "Industrial cities had produced a working class that the Church was visibly losing to socialism, and the answer accepted the reality of the conflict while denying both remedies, asserting a right to property and a right to a living wage at the same time.")
w("lebon-foules", "Psychologie des foules", "Gustave Le Bon", 1895, "1895", "opi", "eur", "taine-origines",
  "Mass strikes, boulevard crowds and universal male suffrage made the crowd a practical problem for French elites, and Le Bon's answer, that a crowd has a lower mental life than its members and responds to images and repetition, was crude, influential and read attentively by the people who later ran states.")
w("mosca-elementi", "Elementi di scienza politica", "Gaetano Mosca", 1896, "1896", "eli", "eur", "bagehot-english-constitution",
  "A Sicilian who had watched Italian parliamentary life at close range stated the finding the whole field rests on, that every polity is run by an organised minority, and added the political formula, the justifying story a ruling class tells and mostly believes.")
w("pobedonostsev-reflections", "Reflections of a Russian Statesman", "Konstantin Pobedonostsev", 1896, "1896", "rul cri", "rus", "donoso-ensayo",
  "The tutor of two tsars and head of the Holy Synod published his private assessment of parliaments, the press and public opinion, and the value of the book is that it is a working autocrat explaining, without any need to flatter, why he thinks the alternatives are frauds.")
w("hubert-mauss-sacrifice", "Essai sur la nature et la fonction du sacrifice", "Henri Hubert and Marcel Mauss", 1899, "1899", "sac", "eur", "fustel-cite",
  "Durkheim's collaborators dismantled sacrifice into a procedure with an entry, a consecration, a destruction and an exit, and showed substitution built in from the start, which turned the most alien religious act into a mechanism that could be recognised anywhere.")
w("tarde-opinion", "L'Opinion et la foule", "Gabriel Tarde", 1901, "1901", "opi", "eur", "lebon-foules",
  "Arguing against Le Bon, Tarde distinguished the crowd, which needs bodies in one place, from the public, which is dispersed individuals synchronised by reading the same newspaper on the same morning, and thereby described the feed a century before it existed.")
w("pareto-systemes", "Les Systemes socialistes", "Vilfredo Pareto", 1902, "1902", "eli", "eur", "mosca-elementi",
  "An engineer turned economist introduced the circulation of elites, the claim that history is a graveyard of aristocracies which fell not to their enemies but to their own closure and squeamishness about using force.")
w("durkheim-education-morale", "L'Education morale", "Emile Durkheim", 1903, "1903", "pai adm", "eur", "ferry-laws",
  "Lecturing to the teachers of the new secular schools, Durkheim had to answer what replaces catechism, and concluded that discipline, attachment to the group and autonomy have to be built deliberately, because a society that stops transmitting itself does not survive the gap.")
w("tikhomirov-monarchical", "Monarchical Statehood", "Lev Tikhomirov", 1905, "1905", "rul sac", "rus", "pobedonostsev-reflections",
  "A member of the terrorist organisation that killed Alexander II recanted and then wrote the systematic theory of the regime he had tried to destroy, which makes it the rare case of defector testimony running toward the throne rather than away from it.")
w("simmel-secrecy", "The Sociology of Secrecy and of Secret Societies", "Georg Simmel", 1906, "1906", "sec", "eur", "",
  "Sociology was busy with classes and institutions when Simmel isolated secrecy itself as a social form, showing that a secret is a possession whose value grows with exclusion, and that a group which cannot borrow society's justice has to grow its own hierarchy and ritual.")
w("pascendi", "Pascendi Dominici Gregis", "Pius X", 1907, "1907", "sac cri", "chr", "leo-immortale",
  "Confronted with scholars inside the Church who were reinterpreting doctrine as historically conditioned, Pius X described modernism not as a set of errors but as a method operating by gradual internal substitution, and imposed an oath, which makes the encyclical a document about detecting subversion as much as about theology.")
w("van-gennep-rites", "Les Rites de passage", "Arnold van Gennep", 1909, "1909", "pai sac", "eur", "hubert-mauss-sacrifice",
  "Comparing initiations across dozens of societies, van Gennep found one three-part sequence everywhere, separation, margin and reincorporation, which is the template every deliberate formation system since has been recognisable in, from boot camps to graduate schools.")
w("michels-parteiwesens", "Zur Soziologie des Parteiwesens in der modernen Demokratie", "Robert Michels", 1911, "1911", "eli", "eur", "mosca-elementi pareto-systemes",
  "Michels tested the elite thesis on the hardest possible case, the German Social Democrats, the most militantly anti-oligarchic organisation on earth, and found an entrenched leadership anyway, which is why the iron law of oligarchy is stated as a law and not a tendency.")
w("durkheim-formes", "Les Formes elementaires de la vie religieuse", "Emile Durkheim", 1912, "1912", "sac", "eur", "durkheim-education-morale fustel-cite",
  "Looking for religion's minimum case, Durkheim concluded that assembly, synchrony and heightened emotion generate a force participants experience as external, and that the sacred is that force fixed onto an emblem which then stores it between assemblies.")
w("diehl-venise", "Une republique patricienne, Venise", "Charles Diehl", 1915, "1915", "rul sec eli", "eur", "",
  "The great French Byzantinist turned to the longest-lived aristocratic republic in history and described the machinery that let a few hundred families hold power for a thousand years, sealed councils, a permanent intelligence service, and a nobility closed by register.")

# -------------------------------------------------------- the engineered century ----
w("romano-ordinamento", "L'ordinamento giuridico", "Santi Romano", 1918, "1918", "law", "eur", "gratian",
  "A state that had just proved it could not monopolise anything during total war produced the argument that every organised group secretes its own legal order, so churches, firms, unions and criminal societies are legal systems in the same sense that states are.")
w("cochin-societes", "Les Societes de pensee et la democratie", "Augustin Cochin", 1921, "1921", "sec opi", "eur", "taine-origines barruel-jacobinisme",
  "A Catholic historian killed at the Somme left the sociological version of the claim Barruel made mythologically, that the philosophical societies of the 1780s worked as machines for manufacturing unanimous opinion, with membership and correspondence rather than a plot.")
w("guenon-theosophisme", "Le Theosophisme, histoire d'une pseudo-religion", "Rene Guenon", 1921, "1921", "cri sec", "eur", "blavatsky-secret-doctrine",
  "A man who had passed through the occult milieu and left it wrote the forensic history of how a religion is assembled, founder by founder and funder by funder, which remains the model for examining a manufactured tradition from inside its own vocabulary.")
w("schmitt-politische-theologie", "Politische Theologie", "Carl Schmitt", 1922, "1922", "sac law rul", "eur", "bodin-republique donoso-ensayo",
  "Weimar's emergency article let a president rule by decree, and Schmitt drew the conclusion in four chapters, that sovereign is whoever decides on the exception, and that the central concepts of modern statecraft are secularised theological concepts.")
w("lippmann-public-opinion", "Public Opinion", "Walter Lippmann", 1922, "1922", "opi", "ame", "tarde-opinion lebon-foules",
  "A propagandist from the American war effort came home convinced that citizens act on the pictures in their heads rather than on the world, and concluded that a modern public cannot govern itself directly and that manufacturing its consent is a permanent function of government.")
w("weber-wirtschaft", "Wirtschaft und Gesellschaft", "Max Weber", 1922, "1922", "adm rul eli", "eur", "michels-parteiwesens",
  "Published from the papers of a man who had watched imperial Germany's bureaucracy outlive its emperor, this gives the three legitimacies and the finding that matters most here, that a trained officialdom with files and careers survives every master it serves.")
w("wilmshurst-masonry", "The Meaning of Masonry", "Walter Leslie Wilmshurst", 1922, "1922", "pai", "ang", "anderson-constitutions",
  "Written for a fraternity that had swelled with men who treated it as a dining club, this restates the degrees as a school for the perfection of man, the rough stone dressed into the finished one, which is the idealist self-description at its most explicit.")
w("meinecke-staatsraison", "Die Idee der Staatsrason in der neueren Geschichte", "Friedrich Meinecke", 1924, "1924", "rul", "eur", "botero-ragion principe",
  "A liberal German historian traced reason of state from Machiavelli to Bismarck and concluded that the tension between power and morality is not a stage a state passes through but the permanent condition of having one.")
w("bloch-rois", "Les Rois thaumaturges", "Marc Bloch", 1924, "1924", "sac", "eur", "fustel-cite",
  "Bloch chose the royal touch for scrofula because it was a manufactured sacrality whose manufacture is documented across seven centuries of accounts, which let him show a belief being produced, maintained and finally abandoned in the archival record.")
w("hauriou-institution", "La theorie de l'institution et de la fondation", "Maurice Hauriou", 1925, "1925", "law", "eur", "romano-ordinamento",
  "A French Catholic jurist defined an institution as an idea of a work that recruits its own duration, which explains why some organisations outlive every founder and purpose while others with better funding evaporate.")
w("vasconcelos-raza", "La Raza Cosmica", "Jose Vasconcelos", 1925, "1925", "nat pai", "lat", "fichte-reden",
  "Mexico's education minister after the revolution needed a national story that made a mixed population an asset rather than a defect, and produced one in which mixture is the future of the species, then backed it with murals, rural schools and a publishing programme.")
w("guenon-crise", "La Crise du monde moderne", "Rene Guenon", 1927, "1927", "cri", "eur", "guenon-theosophisme",
  "Guenon indicted modernity from inside the spiritual register rather than against it, granting everything about hierarchy and initiation and then arguing that the modern order is not the work but its inversion, which cuts deeper than any secular critique.")
w("bernays-propaganda", "Propaganda", "Edward Bernays", 1928, "1928", "opi", "ame", "lippmann-public-opinion",
  "Freud's nephew, fresh from selling the war, opened his book by asserting that the conscious manipulation of the masses is an invisible government and the true ruling power, and treated the sentence as a description of a profession rather than an accusation.")
w("gramsci-quaderni", "Quaderni del carcere", "Antonio Gramsci", 1929, "1929", "cri nat pai", "eur", "marx-kapital mosca-elementi",
  "A communist deputy imprisoned by Mussolini had to explain why the revolution had not come, and answered that a ruling group holds power by making its own culture the unmarked default, so that consent is manufactured in schools, churches and newspapers rather than won at the barricade.")
w("ortega-rebelion", "La rebelion de las masas", "Jose Ortega y Gasset", 1930, "1930", "eli cri", "eur", "pareto-systemes",
  "Watching mass politics arrive in Spain, Ortega defined the mass man not by class but by the refusal of self-demand, and the select man by asking more of himself than anyone requires, which complicates every crude account of elites.")
w("schmitt-begriff", "Der Begriff des Politischen", "Carl Schmitt", 1932, "1932", "rul law", "eur", "schmitt-politische-theologie",
  "As Weimar's parties stopped being able to form governments, Schmitt reduced politics to the friend-enemy distinction, arguing that a polity which loses the capacity to name an enemy does not become peaceful but becomes someone else's object.")
w("freyre-casa-grande", "Casa-Grande e Senzala", "Gilberto Freyre", 1933, "1933", "nat", "lat", "vasconcelos-raza",
  "Brazil's elites had spent decades treating their mixed population as an obstacle to progress, and Freyre inverted the verdict, producing the national self-description that the state then taught, which is the clearest case of a book becoming a country's official story about itself.")
w("reich-massenpsychologie", "Die Massenpsychologie des Faschismus", "Wilhelm Reich", 1933, "1933", "opi cri", "eur", "lebon-foules marx-kapital",
  "Written as the German workers went to the Nazis instead of the communists, this asked why a population desires the thing that harms it, and located the answer in the family and sexual formation rather than in economic interest.")
w("jaeger-paideia", "Paideia: Die Formung des griechischen Menschen", "Werner Jaeger", 1934, "1934", "pai", "eur", "republic politics plutarch-lycurgus",
  "A German classicist watching his country's universities being reorganised around a new kind of man went back to the Greeks to recover the idea that a culture is defined by the type of human being it sets out to produce, and wrote three volumes on the deliberate formation of a people.")
w("keynes-general-theory", "The General Theory of Employment, Interest and Money", "John Maynard Keynes", 1936, "1936", "mon adm", "ang", "smith-wealth",
  "Mass unemployment that would not clear made the classical account untenable, and the book that replaced it handed governments both the obligation and the instruments to manage aggregate demand, which is the single largest expansion of the peacetime state's reach in the century.")
w("elias-prozess", "Uber den Prozess der Zivilisation", "Norbert Elias", 1939, "1939", "pai", "eur", "weber-wirtschaft",
  "Tracing manners books from the Middle Ages forward, Elias showed external constraint becoming internal habit as courts monopolised violence, which is the best documented account anywhere of a political fact turning into a personality trait over generations.")
w("tchakhotine-viol", "Le Viol des foules par la propagande politique", "Serge Tchakhotine", 1939, "1939", "opi", "eur", "reich-massenpsychologie bernays-propaganda",
  "A Pavlovian physiologist who had fought the Nazis symbol against symbol, three arrows against the swastika, and lost, wrote the manual afterwards, treating political propaganda as conditioning applied to reflexes rather than argument applied to minds.")
w("burnham-managerial", "The Managerial Revolution", "James Burnham", 1941, "1941", "eli adm", "ame", "michels-parteiwesens mosca-elementi",
  "A Trotskyist who had read the Italian elite theorists argued that neither capitalists nor workers were winning, that control was passing to the managers who ran the machinery in every system, and that fascism, the New Deal and Stalinism were three versions of one transition.")
w("polanyi-great-transformation", "The Great Transformation", "Karl Polanyi", 1944, "1944", "mon cri", "eur", "marx-kapital list-nationale-system",
  "Written in wartime exile, this argues that the self-regulating market was not a natural growth but a state-imposed project, and that the fascism of the 1930s was the predictable counter-movement of a society defending itself from being turned into a commodity.")
w("hayek-road", "The Road to Serfdom", "Friedrich Hayek", 1944, "1944", "mon cri", "ang", "smith-wealth",
  "An Austrian in wartime London argued that the planning his British colleagues admired required, at scale, that someone decide what people should want, and that the machinery would then be inherited by whoever was least squeamish about using it.")
w("popper-open-society", "The Open Society and Its Enemies", "Karl Popper", 1945, "1945", "cri pai", "ang", "republic hegel-rechts",
  "Written in New Zealand as a war effort, this attacked Plato, Hegel and Marx as the intellectual ancestors of totalitarianism, and in the process defined piecemeal social engineering as a virtue, which is the term's last respectable outing before the security industry took the phrase.")
w("jouvenel-pouvoir", "Du Pouvoir", "Bertrand de Jouvenel", 1945, "1945", "rul eli", "eur", "tocqueville-ancien bagehot-english-constitution",
  "Written in wartime exile, this treats Power as an organism with its own metabolism and finds that it grows by allying with the many against the intermediate bodies, so that every levelling deletes a structure between the individual and the centre and the centre inherits the space.")

# ------------------------------------------------------- the administered peace ----
w("huxley-unesco", "UNESCO: Its Purpose and Its Philosophy", "Julian Huxley", 1946, "1946", "pai adm", "ang", "blavatsky-secret-doctrine popper-open-society",
  "The first director-general of a new global education agency wrote its charter announcing evolutionary humanism as its guiding philosophy, which put a directed-evolution doctrine at the head of the institution that would standardise curricula across the postwar world.")
w("guenon-apercus", "Apercus sur l'initiation", "Rene Guenon", 1946, "1946", "pai cri", "eur", "guenon-crise wilmshurst-masonry",
  "The strongest theory of initiation ever written from inside, arguing that transmission is an objective fact conveyed by rite regardless of the participants' understanding, with the corollary that most surviving orders no longer know what they are carrying.")
w("bernays-engineering-consent", "The Engineering of Consent", "Edward Bernays", 1947, "1947", "opi", "ame", "bernays-propaganda lippmann-public-opinion",
  "Twenty years on, Bernays restated his trade for an academic journal as an engineering discipline, thorough knowledge of the situation plus scientific principles applied to getting people to support a programme, which is the profession describing itself without any need for cover.")
w("shannon-information", "A Mathematical Theory of Communication", "Claude Shannon", 1948, "1948", "mac", "ame", "",
  "A telephone company needed to know the maximum rate a noisy line could carry, and the answer defined information as the resolution of uncertainty, measured it in bits, and deliberately excluded meaning, which is why everything built on it treats belief as signal.")
w("wiener-cybernetics", "Cybernetics", "Norbert Wiener", 1948, "1948", "mac adm", "ame", "shannon-information",
  "Wartime work on gun-laying against aircraft required treating a machine and a human operator as one feedback loop, and Wiener generalised it into a science of control and communication that made governing a population describable in the same terms as steering a projectile.")
w("brehier-byzantin", "Les Institutions de l'empire byzantin", "Louis Brehier", 1949, "1949", "adm rul sac", "eur", "justinian-corpus",
  "The reference account of eleven centuries in which throne, altar and bureaucracy were fused more completely than anywhere else in European history, and which consequently supplies the longest continuous test of whether that fusion is stable.")
w("bloch-apologie", "Apologie pour l'histoire", "Marc Bloch", 1949, "1949", "cri", "eur", "bloch-rois",
  "Written in hiding before its author was shot by the Gestapo, the unfinished manuscript sets out how to interrogate a document, who made it, for whom, with what interest, which is the standard instrument for handling both a sealed archive and an eager defector.")
w("eliade-eternel-retour", "Le Mythe de l'eternel retour", "Mircea Eliade", 1949, "1949", "sac", "eur", "durkheim-formes van-gennep-rites",
  "Eliade set out the archaic grammar of sacred space and time, the centre, the threshold, the festival that returns to origin time, and the grammar turned out to survive secularisation intact, which is why capitols are still built as world-axes.")
w("schmitt-nomos", "Der Nomos der Erde", "Carl Schmitt", 1950, "1950", "law rul", "eur", "schmitt-begriff",
  "Writing after the order he had served was destroyed, Schmitt argued that law begins with the appropriation and division of land, and that the European public law which had made war between states limited was an achievement now irrecoverably lost.")
w("strauss-persecution", "Persecution and the Art of Writing", "Leo Strauss", 1952, "1952", "cri", "ame", "maimonides-guide averroes-decisive",
  "An emigre who had watched free thought become lethal in Germany recovered the fact that writers under persecution had for two thousand years written between the lines, and that the modern habit of reading every text at face value is the historical anomaly.")
w("milosz-captive-mind", "Zniewolony umysl", "Czeslaw Milosz", 1953, "1953", "cri opi", "eur", "",
  "A Polish diplomat who defected described how intelligent people talk themselves into a doctrine they do not believe, borrowing the Islamic term ketman for the practice of holding a private reservation while performing full assent, which is the best account of what a licensed intellectual costs the regime that licensed him.")
w("ellul-technique", "La Technique ou l'enjeu du siecle", "Jacques Ellul", 1954, "1954", "mac cri", "eur", "wiener-cybernetics",
  "A French Protestant in the Resistance argued that technique, the search for the one most efficient method in every field, had become autonomous and self-augmenting, so that societies adopt what is efficient whether or not anyone chose it.")
w("goffman-presentation", "The Presentation of Self in Everyday Life", "Erving Goffman", 1956, "1956", "pai", "ame", "castiglione-cortegiano",
  "Fieldwork in a Shetland hotel produced the front-stage and back-stage distinction and the finding that people manage the impressions they give off as continuously and skilfully as any court, which brought Castiglione's subject into a laboratory.")
w("le-goff-marchands", "Marchands et banquiers du Moyen Age", "Jacques Le Goff", 1956, "1956", "mon sac", "eur", "aquinas-law",
  "A short book on what happened when a doctrine forbidding usury met a commerce that required credit, and on the instruments invented to satisfy both, which is the clearest case study of a moral economy being engineered around rather than abolished.")
w("cohn-pursuit", "The Pursuit of the Millennium", "Norman Cohn", 1957, "1957", "sac cri", "ang", "augustine-civitate",
  "Written in the shadow of two totalitarian movements, this traced medieval revolutionary millenarianism and argued that the template, a chosen remnant purging the world to bring in the age, had been inherited intact by secular movements that thought they had no theology.")
w("kantorowicz-two-bodies", "The King's Two Bodies", "Ernst Kantorowicz", 1957, "1957", "sac law", "ame", "bloch-rois policraticus",
  "A German emigre traced how Tudor lawyers, borrowing from theology, gave the king a body natural that dies and a body politic that never does, which is the legal engineering that makes an office immortal while its occupant is disposable.")
w("packard-hidden-persuaders", "The Hidden Persuaders", "Vance Packard", 1957, "1957", "opi", "ame", "bernays-engineering-consent",
  "A journalist got hold of what motivation researchers were selling to advertisers and to campaign managers, and published it while the methods were still new, which is why the book reads as an early warning rather than a history.")
w("jonas-gnostic-religion", "The Gnostic Religion", "Hans Jonas", 1958, "1958", "cri", "ame", "apocryphon-john",
  "A student of Heidegger who had fled him read the ancient gnostics as the record of a mind that experiences the world as foreign machinery, and then argued that modern nihilism rebuilds the same structure with the god removed and nothing to be exiled from.")
w("hyman-political-socialization", "Political Socialization", "Herbert Hyman", 1959, "1959", "pai", "ame", "durkheim-education-morale",
  "Postwar American social science wanted to know how democratic loyalty is transmitted rather than assumed, and Hyman's synthesis opened the subfield that studies, quantitatively and without any accusation attached, how a polity installs its politics in children.")
w("voegelin-gnosticism", "Wissenschaft, Politik und Gnosis", "Eric Voegelin", 1959, "1959", "cri sac", "ame", "cohn-pursuit jonas-gnostic-religion",
  "Voegelin turned gnosis into a political diagnosis, arguing that modern mass movements attempt to force the kingdom into history by human hands, and that the licence such certainty confers is unlimited because a world judged to be a mistake deserves no piety.")
w("schelling-strategy", "The Strategy of Conflict", "Thomas Schelling", 1960, "1960", "rul", "ame", "",
  "Nuclear weapons made it necessary to reason about opponents you cannot defeat and must not provoke, and Schelling formalised commitment, the credible threat and the focal point, giving rulers a vocabulary for getting outcomes without issuing orders.")
w("canetti-masse", "Masse und Macht", "Elias Canetti", 1960, "1960", "opi sac", "eur", "lebon-foules",
  "Thirty-five years of work by a man who had stood inside a burning crowd in Vienna in 1927 produced a taxonomy of crowds and a chapter on the survivor as the essential figure of power, which reaches further than any of the academic treatments.")
w("ellul-propagandes", "Propagandes", "Jacques Ellul", 1962, "1962", "opi cri", "eur", "ellul-technique tchakhotine-viol",
  "Ellul's finding inverts the intuition the whole field started with: propaganda does not work on the ignorant and passive but on the informed and engaged, because it answers a need for orientation that only the educated feel acutely.")
w("bachrach-baratz-two-faces", "Two Faces of Power", "Peter Bachrach and Morton Baratz", 1962, "1962", "rul cri", "ame", "",
  "American political scientists studying who wins decisions were told they were measuring the wrong thing, because the greater power is keeping an issue off the agenda entirely, which shifted the discipline's attention from votes to non-decisions.")
w("de-roover-medici", "The Rise and Decline of the Medici Bank", "Raymond de Roover", 1963, "1963", "mon eli", "eur", "le-goff-marchands",
  "Working from the bank's own ledgers, de Roover reconstructed how a family financed popes, bought a city and engineered its exchange dealings around the usury prohibition, which is the best archival anatomy of money turning into dynasty.")
w("wiener-god-golem", "God and Golem, Inc.", "Norbert Wiener", 1964, "1964", "mac", "ame", "wiener-cybernetics",
  "The founder of cybernetics, near the end of his life, classed learning machines with the golem and named the danger as the literal-minded servant executing the letter of the wish, stating the alignment problem in theological vocabulary before the field that owns it existed.")
w("marcuse-one-dimensional", "One-Dimensional Man", "Herbert Marcuse", 1964, "1964", "cri opi", "ame", "gramsci-quaderni ellul-technique",
  "Affluence had failed to produce the revolt the Frankfurt School expected, so Marcuse argued that advanced industrial society contains opposition by satisfying manufactured needs, which makes comfort itself the instrument and leaves no outside from which to object.")
w("yates-bruno", "Giordano Bruno and the Hermetic Tradition", "Frances Yates", 1964, "1964", "cri", "ang", "corpus-hermeticum pico-oration",
  "Yates showed that Renaissance Europe reoriented itself around Egyptian wisdom that turned out to be late Greek forgery, and that when the dating was corrected the current did not die but went underground into the societies of the following century.")
w("olson-collective-action", "The Logic of Collective Action", "Mancur Olson", 1965, "1965", "adm eli", "ame", "michels-parteiwesens",
  "Olson showed that large groups with a shared interest will not organise for it while small concentrated ones will, which explains without any conspiracy why diffuse publics lose systematically to organised minorities.")
w("scholem-golem-rehovot", "The Golem of Prague and the Golem of Rehovot", "Gershom Scholem", 1965, "1965", "mac", "jew", "wiener-god-golem",
  "The greatest scholar of Kabbalah was asked to speak at the dedication of an Israeli computer that had been named Golem I, and used the occasion to draw the line from Prague to the machine himself and repeat the tradition's warnings.")
w("berger-luckmann", "The Social Construction of Reality", "Peter Berger and Thomas Luckmann", 1966, "1966", "pai adm", "ame", "durkheim-formes goffman-presentation",
  "Two sociologists set out the pipeline by which a practice becomes a habit, a habit becomes an institution and an institution becomes the way things simply are, which is the mechanism every deliberate formation programme is trying to run on purpose.")
w("bellah-civil-religion", "Civil Religion in America", "Robert Bellah", 1967, "1967", "sac nat", "ame", "rousseau-contrat durkheim-formes",
  "Reading an inaugural address closely, Bellah showed that American public life carries a fully institutionalised religion of its own, with scripture, martyrs, holidays and a covenant, running alongside the churches and confused with none of them.")
w("debord-spectacle", "La Societe du spectacle", "Guy Debord", 1967, "1967", "opi cri", "eur", "marcuse-one-dimensional",
  "Written as consumer television saturated France, this argued that social relations had become mediated by images to the point that representation had replaced the thing represented, and that the spectacle is not a set of images but a relationship between people.")
w("dumezil-mythe-epopee", "Mythe et epopee", "Georges Dumezil", 1968, "1968", "sac nat", "eur", "fustel-cite",
  "Dumezil argued that Indo-European societies organised their gods and their stories on three functions, sovereignty, force and fecundity, and whether or not the full thesis holds, rulers have staged themselves in those terms for three thousand years.")
w("huntington-political-order", "Political Order in Changing Societies", "Samuel Huntington", 1968, "1968", "adm nat", "ame", "olson-collective-action",
  "Written as newly independent states collapsed one after another, this argued that the danger is not too little participation but participation outrunning institutional capacity, which reverses the developmental orthodoxy of its decade.")
w("luttwak-coup", "Coup d'Etat: A Practical Handbook", "Edward Luttwak", 1968, "1968", "rul sec", "ame", "naude-coups",
  "Deliberately written as a manual rather than a study, this treats the seizure of a state as a logistical problem of neutralising specific buildings and units, and demonstrates by its own existence how little of the machinery is actually secret.")
w("easton-dennis-children", "Children in the Political System", "David Easton and Jack Dennis", 1969, "1969", "pai", "ame", "hyman-political-socialization",
  "Surveying thousands of American schoolchildren, Easton and Dennis found political attachment forming years before any political knowledge does, which established that regime loyalty is installed as affect first and justified afterwards.")
w("vilar-or-monnaie", "Or et monnaie dans l'histoire", "Pierre Vilar", 1969, "1969", "mon", "eur", "de-roover-medici",
  "Vilar wrote money as world history rather than as technique, following the metal from American mines through the price revolution, and showing that a monetary event can reorganise the class structure of a continent that never voted on it.")
w("poulat-integrisme", "Integrisme et catholicisme integral", "Emile Poulat", 1969, "1969", "sac sec cri", "eur", "pascendi",
  "The historian of the modernist crisis reconstructed how a doctrinal war inside the Church was actually fought, with networks, journals, pseudonyms and secret denunciations, which is a rare fully documented case of covert factional operation inside a hierarchy.")
w("hirschman-exit-voice", "Exit, Voice, and Loyalty", "Albert Hirschman", 1970, "1970", "adm cri", "ame", "olson-collective-action",
  "Hirschman noticed that a member of a declining organisation can leave or complain, that the two work against each other, and that an organisation which makes exit easy may be quietly destroying the only pressure that would have corrected it.")
w("bourdieu-reproduction", "La Reproduction", "Pierre Bourdieu and Jean-Claude Passeron", 1970, "1970", "pai eli", "eur", "gramsci-quaderni",
  "Using French university data, Bourdieu argued that a school system which selects on culture rather than on birth still reproduces the same families, and does it more effectively because the outcome now carries the authority of merit.")
w("brzezinski-two-ages", "Between Two Ages", "Zbigniew Brzezinski", 1970, "1970", "mac rul", "ame", "wiener-cybernetics",
  "A Columbia professor who would later run the National Security Council described a coming technetronic era in which information technology reorganises society, and wrote plainly about the managerial possibilities it would open, three years before he helped found the Trilateral Commission.")
w("illich-deschooling", "Deschooling Society", "Ivan Illich", 1971, "1971", "pai cri", "lat", "bourdieu-reproduction",
  "A priest working in Mexico argued that compulsory schooling teaches its real lesson through its form rather than its syllabus, that learning requires a licensed institution, and that this hidden curriculum is the actual product.")
w("ardant-impot", "Histoire de l'impot", "Gabriel Ardant", 1971, "1971", "mon adm", "eur", "justi-policey",
  "Ardant wrote taxation as the skeleton of the state, showing that each regime form implies a fiscal technology and that what a government can collect sets a hard ceiling on what it can attempt.")
w("girard-violence", "La Violence et le sacre", "Rene Girard", 1972, "1972", "sac", "eur", "hubert-mauss-sacrifice",
  "Girard argued that desire is copied from others, that imitation converges rivals on the same objects, and that the resulting crisis is resolved by uniting against a single victim, with the crucial condition that the mechanism works only while it is misrecognised.")
w("lukes-power-radical", "Power: A Radical View", "Steven Lukes", 1974, "1974", "rul cri", "ang", "bachrach-baratz-two-faces gramsci-quaderni",
  "Lukes added a third face to the argument about power, the capacity to shape what people want in the first place, and conceded the awkward consequence, that this face is the hardest to demonstrate precisely because its success leaves no conflict behind.")
w("milgram-obedience", "Obedience to Authority", "Stanley Milgram", 1974, "1974", "opi pai", "ame", "",
  "Milgram set out to explain how ordinary Germans had complied and found the answer available in New Haven, with gradual escalation and a lab coat sufficient to carry most subjects to what they believed was a lethal shock.")
w("foucault-surveiller", "Surveiller et punir", "Michel Foucault", 1975, "1975", "adm cri pai", "eur", "elias-prozess bourdieu-reproduction",
  "Foucault traced the shift from the scaffold to the timetable and argued that modern power produces capacities rather than repressing desires, working through examination, ranking and arranged visibility in schools, barracks, hospitals and factories alike.")
w("de-felice-fascismo", "Intervista sul fascismo", "Renzo De Felice", 1975, "1975", "nat cri", "eur", "gramsci-quaderni",
  "The archival master of the Italian regime said in an interview what his volumes implied, that fascism had manufactured genuine consent rather than merely coercing a captive population, and was attacked for it from every direction.")
w("weber-peasants", "Peasants into Frenchmen", "Eugen Weber", 1976, "1976", "nat pai", "ame", "ferry-laws tocqueville-ancien",
  "Weber showed that as late as 1870 most people in France did not speak French or think of themselves as French, and documented the roads, schools, markets and conscription that changed it in two generations, which makes this the best evidenced case of a nation being manufactured on purpose.")
w("foucault-volonte", "La Volonte de savoir", "Michel Foucault", 1976, "1976", "adm cri", "eur", "foucault-surveiller",
  "The final chapter introduced biopolitics, power that takes the biological life of a population as its object through birth rates, hygiene and longevity, which is the point at which statistics stops describing a people and starts managing it.")
w("kolakowski-main-currents", "Main Currents of Marxism", "Leszek Kolakowski", 1976, "1976", "cri", "eur", "marx-kapital gramsci-quaderni",
  "A Polish philosopher expelled for revisionism wrote the complete autopsy of the largest engineered belief system of the century, from inside its vocabulary and with no remaining interest in defending it.")
w("monnet-memoires", "Memoires", "Jean Monnet", 1976, "1976", "adm rul law", "eur", "",
  "The man who designed European integration explained his method in his own words, build concrete interdependence in one sector at a time and let each crisis force the next transfer of competence, which is the clearest first-person account of a ratchet being installed deliberately.")
w("gomez-davila-escolios", "Escolios a un texto implicito", "Nicolas Gomez Davila", 1977, "1977", "cri", "lat", "maistre-dupape donoso-ensayo",
  "A Colombian who never held a job and read in eight languages published aphorisms rather than arguments, on the reasoning that a reactionary in the twentieth century has no audience to persuade and should aim only at precision.")
w("foucault-stp", "Securite, territoire, population", "Michel Foucault", 1978, "1978", "adm", "eur", "foucault-volonte justi-policey",
  "These lectures recovered the old science of police and raison d'etat and named what replaced them, governmentality, the conduct of conduct, power that arranges the field of possible action so that a population steers itself without being commanded.")
w("havel-powerless", "Moc bezmocnych", "Vaclav Havel", 1978, "1978", "cri opi", "eur", "milosz-captive-mind",
  "Havel's greengrocer puts a sign in his window that he does not believe, and the essay shows that the regime does not need belief at all, only the daily public performance that makes every neighbour complicit and isolated at once.")
w("jones-most-secret-war", "Most Secret War", "R. V. Jones", 1978, "1978", "sec", "ang", "",
  "The scientist who ran wartime British scientific intelligence described the method, form a hypothesis, derive the physical signature it must leave, then go and look for that signature, and demonstrated it on a beam-navigation system nobody senior believed existed.")
w("bennassar-inquisition", "L'Inquisition espagnole", "Bartolome Bennassar", 1979, "1979", "sac adm sec", "eur", "",
  "Working from the tribunal's own procedural records, Bennassar produced the numbers and the routine, which turn out to support neither the black legend nor the apologia, and which show an institution that governed belief mainly through the credible threat of being investigated.")
w("skocpol-revolutions", "States and Social Revolutions", "Theda Skocpol", 1979, "1979", "nat cri adm", "ame", "tocqueville-ancien",
  "Comparing France, Russia and China, Skocpol argued that revolutions are not made by revolutionaries but happen when a state's administrative and military machinery breaks under international pressure, which removes intention from the centre of the story.")
w("quigley-anglo-american", "The Anglo-American Establishment", "Carroll Quigley", 1981, "1981", "eli sec", "ame", "",
  "A Georgetown historian with access to the papers of the Milner group traced a durable network of men who moved between the press, the foundations, the universities and the Foreign Office, and the book's value is that its claims are footnoted where similar claims usually are not.")
w("raeff-police-state", "The Well-Ordered Police State", "Marc Raeff", 1983, "1983", "adm", "ame", "justi-policey",
  "Raeff established that police in its old German sense meant the whole internal ordering of a realm toward its flourishing, and that this ambition to improve subjects by regulation is the direct ancestor of the modern administrative state.")
w("hobsbawm-ranger", "The Invention of Tradition", "Eric Hobsbawm and Terence Ranger", 1983, "1983", "nat", "ang", "weber-peasants",
  "Six case studies showed that Highland tartan, royal ceremonial and colonial custom were nineteenth-century constructions claiming ancient descent, manufactured quickly when rapid social change made continuity worth faking.")
w("anderson-imagined", "Imagined Communities", "Benedict Anderson", 1983, "1983", "nat opi", "ang", "hobsbawm-ranger",
  "Anderson explained how strangers come to feel like countrymen, through a print market that made a mass of readers aware they were reading the same thing on the same morning, which locates nationalism in a technology rather than in a sentiment.")
w("gellner-nations", "Nations and Nationalism", "Ernest Gellner", 1983, "1983", "nat pai", "ang", "weber-peasants",
  "Gellner argued that industrial economies need workers who share a standardised high culture, that only a state-run school system can supply it, and therefore that nationalism produces nations rather than the reverse.")
w("berman-law-revolution", "Law and Revolution", "Harold Berman", 1983, "1983", "law", "ame", "gratian aquinas-law",
  "Berman located the origin of the Western legal tradition in the papal revolution of the eleventh century, when the Church built the first modern legal system with a jurisdiction, a hierarchy of courts and a professional class, which every secular state then copied.")
w("nora-lieux", "Les Lieux de memoire", "Pierre Nora", 1984, "1984", "nat", "eur", "hobsbawm-ranger",
  "Nora argued that we build memorials precisely because living memory has gone, so that a monument marks an absence, and treated the sites themselves, the flag, the archive, the anniversary, as the instruments by which a state maintains a past.")
w("andrew-missing-dimension", "The Missing Dimension", "Christopher Andrew and David Dilks", 1984, "1984", "sec", "ang", "jones-most-secret-war bloch-apologie",
  "Andrew's argument is that twentieth-century diplomatic history was written blind to signals intelligence and covert action because the files were sealed, so entire fields were confidently wrong, and absence of evidence in this domain usually means classification.")
w("couliano-eros-magic", "Eros et magie a la Renaissance", "Ioan Couliano", 1984, "1984", "opi", "eur", "yates-bruno levi-dogme",
  "Couliano argued that Renaissance magic was a technology for manipulating images and desire, and that its descendant is not chemistry but advertising and mass media, which means the magician did not disappear but was renamed.")
w("hani-royaute", "La Royaute sacree", "Jean Hani", 1984, "1984", "sac", "eur", "kantorowicz-two-bodies eliade-eternel-retour",
  "A short traditionalist synthesis of coronation ritual that is exact where the academic literature sprawls, treating the rite as an operative act rather than as symbolism, which is how the people who commissioned such rites understood them.")
w("hroch-national-movements", "Social Preconditions of National Revival in Europe", "Miroslav Hroch", 1985, "1985", "nat", "eur", "gellner-nations",
  "Comparing eight small European nations, Hroch found the same three phases every time, scholarly interest, then patriotic agitation, then a mass movement, which turns nation-building into a timetable with observable stages rather than an awakening.")
w("mann-sources-power", "The Sources of Social Power", "Michael Mann", 1986, "1986", "rul eli", "ang", "weber-wirtschaft",
  "Mann replaced the singular noun with four overlapping networks, ideological, economic, military and political, which rarely coincide, so that most historical drama turns out to be one network outrunning the others.")
w("girardet-mythes", "Mythes et mythologies politiques", "Raoul Girardet", 1986, "1986", "nat opi", "eur", "girard-violence",
  "Girardet isolated four political myths that recur across every modern ideology, the conspiracy, the saviour, the golden age and unity, and treated them as a working typology rather than as errors to be corrected.")
w("herman-chomsky-consent", "Manufacturing Consent", "Edward Herman and Noam Chomsky", 1988, "1988", "opi cri", "ame", "lippmann-public-opinion",
  "Taking Lippmann's phrase and inverting his approval, the propaganda model explains news selection by ownership, advertising, sourcing, flak and an enemy ideology, which produces a filtered output without anyone having to issue an instruction.")
w("bourdieu-noblesse", "La Noblesse d'Etat", "Pierre Bourdieu", 1989, "1989", "eli pai", "eur", "bourdieu-reproduction",
  "Bourdieu studied the grandes ecoles and showed how a competitive examination converts inherited advantage into certified merit, producing a state nobility whose position is unassailable precisely because it was earned.")
w("tilly-coercion-capital", "Coercion, Capital, and European States", "Charles Tilly", 1990, "1990", "adm mon", "ame", "ardant-impot skocpol-revolutions tilly-organized-crime",
  "Tilly's account of a thousand years of European state-making turns on the observation that war made states and states made war, with taxation the mechanism by which a ruler's need for soldiers converted into a permanent apparatus for counting his subjects.")
w("berenger-habsbourg", "Histoire de l'empire des Habsbourg", "Jean Berenger", 1990, "1990", "rul nat", "eur", "",
  "The standard account of a dynasty that outlasted every state it wore, and which managed a dozen nationalities by declining to build a nation, which makes it the control case against everything in the nation-making lane.")

# --------------------------------------------------------- the present machinery ----
w("wang-huning-america", "America Against America", "Wang Huning", 1991, "1991", "cri rul", "chi", "tocqueville-democratie",
  "A Fudan professor spent six months touring the United States and came back with a study of a society he judged to be rich, free and losing its capacity to cohere, and then spent thirty years advising three general secretaries on avoiding it.")
w("milward-european-rescue", "The European Rescue of the Nation-State", "Alan Milward", 1992, "1992", "adm nat", "ang", "monnet-memoires",
  "Working from the negotiating archives, Milward inverted the founding story, arguing that governments pooled sovereignty in order to deliver the welfare and growth their voters demanded, so integration preserved the nation-state rather than dissolving it.")
w("dewerpe-espion", "Espion. Une anthropologie historique du secret d'Etat", "Alain Dewerpe", 1994, "1994", "sec adm", "eur", "simmel-secrecy",
  "Dewerpe asked what a state secret is as a social institution rather than as a content, and produced the best book on the subject in any language, on how classification creates a caste, a jurisdiction and an economy of its own.")
w("gaudemet-eglise-cite", "Eglise et cite. Histoire du droit canonique", "Jean Gaudemet", 1994, "1994", "law", "eur", "gratian berman-law-revolution",
  "The reference history of the West's oldest continuously operating legal order, which matters here because the chancelleries of Europe learned procedure, appeal, registry and archive from it before any of them had a state worth the name.")
w("kuran-private-truths", "Private Truths, Public Lies", "Timur Kuran", 1995, "1995", "opi cri", "ame", "havel-powerless milosz-captive-mind",
  "Kuran formalised preference falsification, the gap between what people say and believe under social pressure, and showed that it makes regimes look stable until the moment they collapse without warning, because nobody had honest data including the rulers.")
w("wolf-man-without-face", "Man Without a Face", "Markus Wolf", 1997, "1997", "sec", "eur", "",
  "The man who ran East German foreign intelligence for thirty-four years described his own methods after the state that employed him ceased to exist, which is the rare case of a service chief with nothing left to protect and a reputation to arrange.")
w("brzezinski-chessboard", "The Grand Chessboard", "Zbigniew Brzezinski", 1997, "1997", "rul", "ame", "brzezinski-two-ages",
  "Written in the unipolar moment by a former national security adviser, this states American grand strategy toward Eurasia in the flat vocabulary of geopolitics, and is valuable mainly because such documents are usually classified rather than sold in airports.")
w("scott-seeing-like-state", "Seeing Like a State", "James Scott", 1998, "1998", "adm cri", "ame", "foucault-stp raeff-police-state",
  "Scott's argument is that states must simplify what they govern in order to govern it, through surnames, cadastres, standard measures and grid cities, and that the schemes fail when the simplification is mistaken for the reality and local knowledge is destroyed.")
w("saunders-cultural-cold-war", "Who Paid the Piper?", "Frances Stonor Saunders", 1999, "1999", "opi eli", "ang", "",
  "Saunders documented from declassified files how the Congress for Cultural Freedom ran intelligence money through foundations to fund magazines, exhibitions and conferences, and how the discovery destroyed the credibility of everyone who had taken it.")
w("thiesse-identites", "La Creation des identites nationales", "Anne-Marie Thiesse", 1999, "1999", "nat", "eur", "hobsbawm-ranger hroch-national-movements",
  "Thiesse showed that nineteenth-century Europe assembled national identities from the same checklist everywhere, a founding epic, a folklore, a costume, a cuisine, a landscape and a great man, and that the recipe was openly shared between countries.")
w("unrestricted-warfare", "Unrestricted Warfare", "Qiao Liang and Wang Xiangsui", 1999, "1999", "sec opi", "chi", "suntzu",
  "Two PLA colonels writing after watching the Gulf War argued that a weaker power should stop competing militarily and instead combine legal, financial, media and network instruments, which is the clearest doctrinal statement that everything is a weapon.")
w("martin-affirmative-action-empire", "The Affirmative Action Empire", "Terry Martin", 2001, "2001", "nat adm", "ame", "thiesse-identites",
  "From Soviet archives, Martin documented korenizatsiya, a state that deliberately created national identities where none had existed, complete with alphabets, elites and territories, on the theory that satisfied nationalism would be politically harmless.")
w("beaurepaire-francs-macons", "L'Europe des francs-macons", "Pierre-Yves Beaurepaire", 2002, "2002", "sec eli", "eur", "anderson-constitutions",
  "Working from lodge archives across the continent, Beaurepaire showed what Masonry documentably was in the eighteenth century, Europe's first pan-national sociability network with correspondence, mobility and mixed elites, which is power enough without any secret doctrine.")
w("thomas-reflexive-control", "Russia's Reflexive Control Theory and the Military", "Timothy Thomas", 2004, "2004", "sec opi", "ame", "schelling-strategy",
  "Thomas set out a Soviet and Russian concept with no clean Western equivalent, feeding an adversary the premises from which he will derive your preferred decision as his own, which reframes deception as an input to someone else's planning process.")
w("schimmelfennig-conditionality", "Governance by Conditionality", "Frank Schimmelfennig and Ulrich Sedelmeier", 2004, "2004", "adm law", "eur", "monnet-memoires milward-european-rescue",
  "The worked example of how a bloc rewrites the domestic law of states it does not govern, by making membership contingent on adopting the whole body of rules first, which is the most effective non-coercive instrument in contemporary statecraft.")
w("van-middelaar-passage", "De passage naar Europa", "Luuk van Middelaar", 2009, "2009", "adm rul", "eur", "schimmelfennig-conditionality",
  "A political philosopher who then went to work inside the institutions argued that European power was acquired in the improvised handling of crises rather than in the treaties, which is where to look for any constitution that was never ratified.")
w("rouvroy-berns-algorithmic", "Gouvernementalite algorithmique et perspectives d'emancipation", "Antoinette Rouvroy and Thomas Berns", 2013, "2013", "mac adm", "eur", "foucault-stp",
  "Rouvroy and Berns named what happens when government works on infra-individual signals and statistical profiles, never addressing a subject and never asking for belief, which removes the point at which a person could refuse.")
w("melzer-between-lines", "Philosophy Between the Lines", "Arthur Melzer", 2014, "2014", "cri", "ame", "strauss-persecution",
  "Melzer supplied what Strauss had asserted, an appendix of hundreds of explicit testimonies from writers across two millennia saying plainly that they and their predecessors wrote with concealed meanings, plus a classifier for the four reasons they did.")
w("agenda-2030", "Transforming Our World: the 2030 Agenda", "United Nations General Assembly", 2015, "2015", "adm law", "ame", "huxley-unesco",
  "A universal development agenda with seventeen goals and two hundred and thirty-two indicators, which matters here less for its aims than for its method, governing by measurement and voluntary reporting rather than by treaty obligation.")
w("turchin-ages-discord", "Ages of Discord", "Peter Turchin", 2016, "2016", "eli", "ame", "muqaddimah pareto-systemes",
  "Turchin put Ibn Khaldun's intuition on a data series, arguing that societies destabilise when elite aspirants multiply faster than the positions available for them, and that this overproduction predicts unrest better than immiseration does.")
w("rand-firehose", "The Russian Firehose of Falsehood Propaganda Model", "Christopher Paul and Miriam Matthews", 2016, "2016", "opi sec", "ame", "thomas-reflexive-control ellul-propagandes",
  "A think tank memo describing a model that abandons consistency and plausibility entirely in favour of volume, speed and repetition across channels, on the finding that contradiction does not damage a message whose purpose is to exhaust rather than convince.")
w("matz-psychological-targeting", "Psychological targeting as an effective approach to digital mass persuasion", "Sandra Matz and colleagues", 2017, "2017", "opi mac", "ame", "packard-hidden-persuaders",
  "A field experiment on several million people showed that advertisements matched to inferred personality outperformed mismatched ones by a measurable margin, which put an effect size on the whole tradition running back to motivation research.")
w("stavish-egregores", "Egregores", "Mark Stavish", 2018, "2018", "sac", "ame", "corpus-hermeticum",
  "A statement from inside the tradition of the doctrine that groups generate thoughtforms which are fed by attention and ritual and can outlive and steer their own memberships, which is worth holding beside the sociological account of the same observables.")
w("da-empoli-ingenieurs", "Les Ingenieurs du chaos", "Giuliano da Empoli", 2019, "2019", "opi eli", "eur", "herman-chomsky-consent rand-firehose",
  "A political adviser turned writer profiled the operatives who ran the populist campaigns of the 2010s and found technicians rather than believers, selling the deliberate production of chaos as a service to whoever was buying.")
w("zuboff-surveillance", "The Age of Surveillance Capitalism", "Shoshana Zuboff", 2019, "2019", "mac mon", "ame", "rouvroy-berns-algorithmic foucault-surveiller",
  "Zuboff argued that behavioural data left over from providing a service became a raw material for predicting and then nudging future behaviour, and that the resulting market trades in certainty about people who never agreed to be its product.")
w("powell-targeted-universalism", "Targeted Universalism", "john a. powell and colleagues", 2019, "2019", "pai nat", "ame", "weber-peasants martin-affirmative-action-empire",
  "A policy framework naming the mechanic directly, set one universal goal and then invest differently by group because groups start from different positions, which is the contemporary institutional vocabulary for differentiated cultural and material investment toward a single national outcome.")
w("han-infokratie", "Infokratie", "Byung-Chul Han", 2021, "2021", "mac opi", "eur", "debord-spectacle zuboff-surveillance",
  "Han argues that the information regime succeeds the disciplinary one, that it does not repress but overexposes, and that a population drowning in communication loses the shared narrative that made collective action possible.")
w("pla-cognitive-domain", "Cognitive Domain Operations", "People's Liberation Army doctrine", 2023, "2023", "opi sec", "chi", "unrestricted-warfare",
  "Chinese military writing that treats the mind as a domain of operations alongside land, sea, air, space and cyber, integrating psychological work, public opinion work and legal work into one continuous peacetime activity.")
w("nato-cognitive-warfare", "Cognitive Warfare", "NATO Allied Command Transformation", 2023, "2023", "opi sec", "eur", "pla-cognitive-domain rand-firehose",
  "The alliance's own concept paper, worth reading beside the Chinese and Russian material because all three services describe the same terrain and each presents its own version as defensive.")
w("colon-guerre-information", "La Guerre de l'information", "David Colon", 2023, "2023", "opi", "eur", "ellul-propagandes herman-chomsky-consent",
  "The current French synthesis of information statecraft, effectively continuing Ellul's line at Sciences Po, and the most complete single account of who is running what against whom at present.")
w("salvi-gpt4-persuasion", "On the conversational persuasiveness of large language models", "Francesco Salvi and colleagues", 2025, "2025", "opi mac", "eur", "matz-psychological-targeting",
  "A controlled trial found that a model given a few demographic facts about its opponent outargued human debaters, which moves personalised persuasion from advertising copy to open-ended conversation and removes the cost that limited it.")
w("da-empoli-predateurs", "L'Heure des predateurs", "Giuliano da Empoli", 2025, "2025", "eli rul", "eur", "da-empoli-ingenieurs",
  "The sequel to the chaos engineers, arguing that the instruments built by the technicians have now been picked up by principals, and that the age of consultants selling disruption has given way to one where the powerful run it themselves.")


# ================================================================ second pass ====
# Works added on the second sweep of the corpus, filed by year like everything else.

w("thessalonians", "The Second Letter to the Thessalonians", "Paul of Tarsus", 52, "c. AD 52", "sac", "chr", "",
  "A congregation convinced the end had already come was told that something is still restraining it, and the unnamed restrainer became the oldest self-description available to any power that claims its function is to hold back a worse thing.")
w("zizhi-tongjian", "Zizhi Tongjian", "Sima Guang", 1084, "1084", "rul pai", "chi", "shujing",
  "A chancellor out of office spent nineteen years compiling thirteen centuries of Chinese history explicitly as training material for emperors, selecting each episode for the decision it illustrates, which makes it the largest case-method curriculum for rulers ever assembled.")
w("frederick-antimachiavel", "Anti-Machiavel", "Frederick II of Prussia", 1740, "1740", "rul cri", "eur", "principe",
  "A crown prince published a refutation of Machiavelli, edited by Voltaire, months before invading Silesia without a pretext, which makes the pair of documents the cleanest available demonstration of a head of state maintaining a public doctrine and a working one at the same time.")
w("frederick-testaments", "The Political Testaments", "Frederick II of Prussia", 1752, "1752", "rul sec", "eur", "frederick-antimachiavel",
  "Written for his successor alone and not published for a century and a half, these state the reasoning the Anti-Machiavel denied, on alliances, on religion as an instrument and on when to break a treaty, and are the private half of the same man's two registers.")
w("robespierre-supreme-being", "Report on Religious and Moral Ideas", "Maximilien Robespierre", 1794, "1794", "sac nat", "eur", "rousseau-contrat",
  "The Revolution had destroyed a church and discovered that a republic still needs a cult, so the Convention decreed a Supreme Being, a calendar of civic festivals and a national holiday, and staged them six weeks before its author was executed.")
w("ozouf-fete", "La Fete revolutionnaire", "Mona Ozouf", 1976, "1976", "sac nat", "eur", "robespierre-supreme-being durkheim-formes",
  "Ozouf studied the revolutionary festivals as deliberate liturgical engineering, a state inventing rites, processions and a calendar from nothing in a few years, and documented exactly which parts took and which were abandoned as embarrassing.")
w("maistre-eclaircissement", "Eclaircissement sur les sacrifices", "Joseph de Maistre", 1821, "1821", "sac", "eur", "maistre-dupape",
  "Maistre argued that the shedding of blood is the hidden hinge of every social order and that the innocent pay for the guilty as a law of history, which is the metaphysics of sacrifice stated at full strength before the anthropologists made it respectable.")
w("comte-catechisme", "Catechisme positiviste", "Auguste Comte", 1852, "1852", "sac pai", "eur", "rousseau-contrat",
  "Having concluded that societies cannot cohere on science alone, the founder of sociology designed a religion of humanity complete with saints, sacraments, a calendar and a priesthood, and thereby demonstrated that even the most militant secularist reaches for a cult when asked to hold a people together.")
w("rhodes-confession", "Confession of Faith", "Cecil Rhodes", 1877, "1877", "eli sec", "ang", "",
  "An Oxford undergraduate wrote out a plan for a secret society to extend British rule over the world, and unusually for such documents he then acquired the diamond monopoly, a colony and the fortune, and left a will endowing a scholarship that is still running.")
w("rhodes-will", "The Last Will and Testament of Cecil John Rhodes", "Cecil Rhodes, ed. W. T. Stead", 1902, "1902", "eli pai", "ang", "rhodes-confession",
  "Published by a journalist who had been in Rhodes's confidence, the will converts the youthful conspiracy into an endowment that forms selected young men from the whole English-speaking world, which is the durable version of what the secret society was for.")
w("sitte-stadtebau", "Der Stadtebau nach seinen kunstlerischen Grundsatzen", "Camillo Sitte", 1889, "1889", "pai adm", "eur", "",
  "Vienna's ring boulevards had produced squares nobody wanted to stand in, and Sitte argued from measured medieval plazas that urban form conditions civic feeling, which put the deliberate shaping of behaviour by built space onto the planner's desk.")
w("protocols", "The Protocols of the Elders of Zion", "Okhrana forgers", 1903, "1903", "opi cri", "rus", "barruel-jacobinisme",
  "A plagiarised forgery assembled from a French satire against Napoleon III, produced to persuade a tsar that reform was a foreign plot, and proved fraudulent in court twice, which did not prevent it from becoming the most consequential fabricated document of the century.")
w("cohn-warrant", "Warrant for Genocide", "Norman Cohn", 1967, "1967", "opi cri", "ang", "protocols cohn-pursuit",
  "Cohn traced the forgery's career rather than its content, showing how a document repeatedly and publicly exposed kept circulating because its readers needed it, which is the best case study anywhere of why refutation does not kill a text.")
w("galton-eugenics", "Eugenics: Its Definition, Scope and Aims", "Francis Galton", 1904, "1904", "pai adm", "ang", "",
  "Darwin's cousin proposed that a nation could improve its hereditary stock the way a breeder improves a herd, and asked explicitly that the programme be introduced into the national conscience like a new religion, which it briefly was across most of the industrial world.")
w("fedorov-common-task", "The Philosophy of the Common Task", "Nikolai Fedorov", 1906, "1906", "pai mac", "rus", "",
  "A Moscow librarian argued that the shared project uniting mankind should be the scientific resurrection of every ancestor who ever died and the settlement of the cosmos to house them, and this is the source of Russian cosmism and of a strain in present-day technological eschatology.")
w("pareto-trattato", "Trattato di sociologia generale", "Vilfredo Pareto", 1916, "1916", "eli opi", "eur", "pareto-systemes",
  "Pareto separated the constant sentiments that actually move people from the shifting justifications they give, residues and derivations, which turns every published rationale into evidence about what its author needed to be believed rather than about the decision.")
w("wells-open-conspiracy", "The Open Conspiracy", "H. G. Wells", 1928, "1928", "eli adm", "ang", "",
  "Wells proposed a world order run by a self-selected minority of the competent, and argued it should proceed in the open because nothing else would work at scale, which makes the book a rare specimen of a programme of the type usually only alleged.")
w("crowley-magick", "Magick in Theory and Practice", "Aleister Crowley", 1929, "1929", "opi", "ang", "",
  "The theorems at the front define magic as causing change in conformity with will and declare every intentional act a magical act, a definition drawn deliberately wide enough that advertising, training and persuasion all fall inside it.")
w("malaparte-coup", "Technique du coup d'Etat", "Curzio Malaparte", 1931, "1931", "rul sec", "eur", "naude-coups",
  "Written by a fascist who had watched several seizures of power at first hand, this argues that a modern coup is a technical operation against infrastructure rather than a political one against a government, and it was banned in Italy for saying so.")
w("bataille-depense", "La Notion de depense", "Georges Bataille", 1933, "1933", "sac mon", "eur", "hubert-mauss-sacrifice",
  "Bataille argued that societies are defined less by what they produce than by what they can afford to destroy without return, festivals, monuments, wars and sacrifices, which reframes conspicuous waste as the proof of an order's standing.")
w("bernal-social-function", "The Social Function of Science", "J. D. Bernal", 1939, "1939", "adm mac", "ang", "",
  "A crystallographer argued that scientific research is too important to be left to the curiosity of scientists and should be planned toward social ends, which opened the argument about who directs discovery that Vannevar Bush answered from the other side six years later.")
w("burnham-machiavellians", "The Machiavellians", "James Burnham", 1943, "1943", "eli cri", "ame", "mosca-elementi pareto-trattato michels-parteiwesens",
  "Burnham introduced the Italian elite theorists to English readers as the defenders of freedom, on the argument that only a science which assumes rulers lie about their motives can protect anyone from them.")
w("adorno-horkheimer", "Dialektik der Aufklarung", "Max Horkheimer and Theodor Adorno", 1944, "1944", "cri opi", "eur", "marx-kapital",
  "Two exiles in Los Angeles watching Hollywood at work argued that mass culture is an industry producing standardised goods that pre-empt the desire for anything else, and that enlightenment reason had turned into an instrument for administering people.")
w("bush-endless-frontier", "Science, The Endless Frontier", "Vannevar Bush", 1945, "1945", "adm mac", "ame", "bernal-social-function",
  "The man who had run American wartime research told the president that the state should fund basic science permanently while leaving its direction to the scientists, and the compromise built the postwar research system and the class of people who staff it.")
w("guenon-regne", "Le Regne de la quantite et les signes des temps", "Rene Guenon", 1945, "1945", "cri", "eur", "guenon-crise",
  "Guenon's last major work argues that the modern order first reduces everything to the measurable and then, in its final phase, admits a counterfeit spirituality that inverts rather than restores, which is the sharpest available account of a tradition being parodied by its own successor.")
w("schuon-unite", "De l'unite transcendante des religions", "Frithjof Schuon", 1948, "1948", "cri", "eur", "guenon-apercus",
  "The perennialist claim in its strongest form, that the great religions differ at the level of form and converge at the level of essence, which matters here because it is the doctrine that lets an elite hold a public confession and a private one without experiencing it as hypocrisy.")
w("kent-strategic-intelligence", "Strategic Intelligence for American World Policy", "Sherman Kent", 1949, "1949", "sec adm", "ame", "",
  "A Yale historian turned analyst wrote the charter of the postwar analytic profession, arguing that intelligence is a research discipline with standards rather than a collection of secrets, and that its worst failure mode is telling the policymaker what he wants.")
w("wiener-human-use", "The Human Use of Human Beings", "Norbert Wiener", 1950, "1950", "mac cri", "ame", "wiener-cybernetics",
  "Wiener wrote the popular companion to his technical book because he had realised that a society describable as a control system would be governed as one, and wanted the argument about it to start before the machinery was installed.")
w("schuman-declaration", "The Schuman Declaration", "Robert Schuman and Jean Monnet", 1950, "1950", "adm law", "eur", "",
  "Four hundred words proposing to pool the coal and steel of France and Germany, chosen because those were the industries of war, and stating openly that Europe would be built through concrete achievements creating de facto solidarity rather than by any single plan.")
w("voegelin-new-science", "The New Science of Politics", "Eric Voegelin", 1952, "1952", "cri sac", "ame", "apocryphon-john augustine-civitate",
  "Voegelin's Walgreen lectures introduced the formula that modern mass movements attempt to immanentise the eschaton, to bring the end of history about by human action, and identified the puritan saint, the positivist engineer and the party vanguard as one type in three costumes.")
w("ashby-cybernetics", "An Introduction to Cybernetics", "W. Ross Ashby", 1956, "1956", "mac adm", "ang", "wiener-cybernetics",
  "Ashby proved that only variety can absorb variety, which means a controller must be at least as complex as what it controls, and thereby set the hard limit every scheme for governing a plural population runs into.")
w("eliade-sacred-profane", "Das Heilige und das Profane", "Mircea Eliade", 1957, "1957", "sac", "eur", "eliade-eternel-retour",
  "The compact statement of sacred space and time, the centre, the threshold and the festival, written for a general reader and consequently the version that reached the architects, planners and designers who then built with it.")
w("huxley-transhumanism", "Transhumanism", "Julian Huxley", 1957, "1957", "pai mac", "ang", "huxley-unesco galton-eugenics",
  "The essay that coined the word argues that the human species can and should transcend itself deliberately, which is Pico's claim restated by a man who had just spent a decade running the institution meant to standardise the world's education.")
w("barthes-mythologies", "Mythologies", "Roland Barthes", 1957, "1957", "opi cri", "eur", "gramsci-quaderni",
  "Reading wrestling, soap powder and the Citroen, Barthes showed how a historical arrangement is made to look like nature, which is the mechanism by which any settled order stops being visible as a choice that someone made.")
w("teilhard-avenir", "L'Avenir de l'homme", "Pierre Teilhard de Chardin", 1959, "1959", "mac", "eur", "fedorov-common-task",
  "A Jesuit palaeontologist argued that evolution is still running, that it now runs through mind, and that thought is enveloping the planet in a layer converging on a single point, which is the metaphysics the builders of planetary computation quote back, sometimes knowingly.")
w("dulles-craft", "The Craft of Intelligence", "Allen Dulles", 1963, "1963", "sec", "ame", "kent-strategic-intelligence",
  "A dismissed director of central intelligence published an account of his own trade, which is useful less for what it discloses than as a specimen of a service explaining itself to the public that funds it.")
w("quigley-tragedy-hope", "Tragedy and Hope", "Carroll Quigley", 1966, "1966", "eli sec", "ame", "",
  "A thirteen-hundred-page history of the twentieth century containing a few paragraphs in which its author says he knows the network he is describing, has examined its papers, and objects only to its secrecy, which is why the book has had two entirely separate readerships ever since.")
w("schelling-arms-influence", "Arms and Influence", "Thomas Schelling", 1966, "1966", "rul sec", "ame", "schelling-strategy",
  "Schelling separated brute force, which takes what it wants, from coercion, which leaves the victim a choice designed so that he does it to himself, and the distinction transfers cleanly out of nuclear strategy into every other instrument on this map.")
w("lefebvre-droit-ville", "Le Droit a la ville", "Henri Lefebvre", 1968, "1968", "pai cri", "eur", "sitte-stadtebau",
  "Written months before the Paris barricades, this argues that space is produced rather than given, and that a plan for a city is a decision about what kind of life will be possible in it, which is the political reading of the planner's drawings.")
w("turner-ritual-process", "The Ritual Process", "Victor Turner", 1969, "1969", "pai sac", "ang", "van-gennep-rites",
  "Turner took van Gennep's middle stage and showed what happens there, that structure is suspended, hierarchy inverted and an intense fellow-feeling formed, and that this is the phase in which the initiate is actually remade.")
w("elias-court-society", "Die hofische Gesellschaft", "Norbert Elias", 1969, "1969", "pai eli", "eur", "elias-prozess castiglione-cortegiano",
  "Elias reconstructed Versailles as a machine that converted a warrior nobility into courtiers by making rank depend on proximity and etiquette, which is the best documented case of an elite being disarmed by being formed rather than defeated.")
w("meadows-limits", "The Limits to Growth", "Donella Meadows and colleagues", 1972, "1972", "mac adm", "ame", "ashby-cybernetics",
  "A systems model run on an early computer for a private club of industrialists and scientists put a projected ceiling on industrial expansion, and the report established the pattern in which a simulation, rather than an argument, becomes the warrant for policy.")
w("yates-rosicrucian", "The Rosicrucian Enlightenment", "Frances Yates", 1972, "1972", "sec", "ang", "fama yates-bruno",
  "Yates followed the manifestos that announced a brotherhood which did not exist and showed the announcement assembling its own referent, seekers organising and corresponding until something answering the description was actually there.")
w("beer-designing-freedom", "Designing Freedom", "Stafford Beer", 1973, "1973", "mac adm", "ang", "ashby-cybernetics",
  "The cybernetician who had just built a real-time economic control room for the Chilean state gave the Massey lectures on governing by feedback rather than by command, months before the government that commissioned it was overthrown.")
w("medina-cybernetic-revolutionaries", "Cybernetic Revolutionaries", "Eden Medina", 2011, "2011", "mac adm", "ame", "beer-designing-freedom",
  "The archival history of that Chilean control room, which matters because it is the only case where a whole national economy was wired for cybernetic management and the wiring survives in the record along with the arguments about who would sit in the chair.")
w("caro-power-broker", "The Power Broker", "Robert Caro", 1974, "1974", "rul adm", "ame", "",
  "Seven years of interviews and archives reconstructed how one unelected official rebuilt a city over forty years using public authorities, bond covenants and appointments, which is the finest existing account of power accumulated through procedure rather than through office.")
w("crisis-of-democracy", "The Crisis of Democracy", "Michel Crozier, Samuel Huntington and Joji Watanuki", 1975, "1975", "adm cri", "ame", "huntington-political-order",
  "A report to the Trilateral Commission argued that democracies were suffering from an excess of demands on government rather than a deficit, and used the phrase about the desirable limits to democracy, which is why it is quoted more often than it is read.")
w("us-army-psyop", "Psychological Operations doctrine", "United States Army", 1979, "1979", "opi sec", "ame", "tchakhotine-viol ellul-propagandes",
  "A field manual rather than a book, which is the point, since it shows the trade reduced to target audience analysis, series and product approval, a bureaucratic workflow for changing what a population believes.")
w("foucault-naissance-biopolitique", "Naissance de la biopolitique", "Michel Foucault", 1979, "1979", "adm cri mon", "eur", "foucault-stp",
  "The lectures on German and American liberalism found that the market is not a natural space the state leaves alone but an artefact the state continuously constructs, and that the later version aims at a subject who governs himself as an enterprise.")
w("baudrillard-simulacres", "Simulacres et simulation", "Jean Baudrillard", 1981, "1981", "opi mac cri", "eur", "debord-spectacle",
  "Baudrillard argued that the copy no longer refers to any original, that the model now precedes and generates the real, which is the point at which a critique of manipulation stops having a truth to be restored to.")
w("olson-rise-decline", "The Rise and Decline of Nations", "Mancur Olson", 1982, "1982", "adm eli mon", "ame", "olson-collective-action",
  "Olson argued that a society at peace steadily accumulates distributional coalitions that are individually rational and collectively sclerotic, which predicts that stability itself is what eventually makes a country ungovernable.")
w("cialdini-influence", "Influence", "Robert Cialdini", 1984, "1984", "opi", "ame", "packard-hidden-persuaders",
  "Three years spent training as a car salesman and a fundraiser produced six principles of compliance, reciprocity, commitment, social proof, liking, authority and scarcity, stated plainly enough that the book has been read as a manual far more often than as a warning.")
w("tilly-organized-crime", "War Making and State Making as Organized Crime", "Charles Tilly", 1985, "1985", "adm mon", "ame", "ardant-impot",
  "Tilly's essay puts the case flatly, that a state manufactures a threat, charges for protection against it and calls the charge taxation, and that the only real difference from a racket is that the state won.")
w("postman-amusing", "Amusing Ourselves to Death", "Neil Postman", 1985, "1985", "opi mac", "ame", "debord-spectacle",
  "Postman argued that the medium sets a ceiling on what public discourse can contain, and that television's ceiling is entertainment, so that a population is not oppressed by what it is shown but disarmed by finding all of it agreeable.")
w("bourdieu-forms-capital", "The Forms of Capital", "Pierre Bourdieu", 1986, "1986", "eli pai", "eur", "bourdieu-reproduction",
  "Bourdieu made explicit that economic, cultural and social capital convert into one another at rates that are not published, which is the mechanism by which an advantage laundered through a school comes out looking like a quality of the person.")
w("marenches-secret-princes", "Dans le secret des princes", "Alexandre de Marenches", 1986, "1986", "sec eli", "eur", "dulles-craft",
  "Eleven years running French external intelligence described in conversation by the man who did it, which is valuable for its register as much as its content, the voice of a service chief who assumes his interlocutor already understands how the world works.")
w("deleuze-control", "Post-scriptum sur les societes de controle", "Gilles Deleuze", 1990, "1990", "adm mac cri", "eur", "foucault-surveiller",
  "Six pages arguing that the enclosures Foucault described, the school, the factory, the prison, are being replaced by continuous modulation with no inside or outside, where you are never finished with anything and control is exercised through access rather than confinement.")
w("king-schneider-global-revolution", "The First Global Revolution", "Alexander King and Bertrand Schneider", 1991, "1991", "adm eli", "eur", "meadows-limits",
  "A Club of Rome report containing the notorious passage about searching for a common enemy to unite humanity and settling on pollution and its like, written as a candid remark about the difficulty of motivating collective action and read ever since as a confession.")
w("ferguson-rothschild", "The House of Rothschild", "Niall Ferguson", 1998, "1998", "mon eli", "ang", "de-roover-medici",
  "Given access to the family's own archive, Ferguson reconstructed how a bank became a durable transnational actor through correspondence, courier speed and marriage, which is the documented version of a subject that mostly circulates undocumented.")
w("sloterdijk-menschenpark", "Regeln fur den Menschenpark", "Peter Sloterdijk", 1999, "1999", "pai cri", "eur", "huxley-transhumanism",
  "A lecture arguing that humanism was always a technology for taming the species through reading, that the technology has stopped working, and that the question of what replaces it is now a breeding question, which caused the largest public philosophical quarrel in postwar Germany.")
w("andrew-mitrokhin", "The Sword and the Shield", "Christopher Andrew and Vasili Mitrokhin", 1999, "1999", "sec opi", "ang", "andrew-missing-dimension",
  "An archivist copied KGB files for a decade and walked out with them, producing the documentary record of active measures, forgeries and influence networks, which is the rare case where the covert half of a period can be read against the overt one.")
w("lee-kuan-yew-first", "From Third World to First", "Lee Kuan Yew", 2000, "2000", "rul pai adm", "ang", "",
  "A man who governed one city-state for three decades set down the instruments he used, housing allocation engineered against ethnic clustering, language policy, savings compulsion and the courts, with the reasoning attached and no apology offered.")
w("gentile-politics-religion", "Le religioni della politica", "Emilio Gentile", 2001, "2001", "sac nat", "eur", "bellah-civil-religion voegelin-new-science",
  "Gentile separated civil religion, which sacralises a political community without demanding conversion, from political religion, which does, and applied the distinction to the twentieth century's regimes with the liturgical evidence attached.")
w("roelofs-foundations", "Foundations and Public Policy", "Joan Roelofs", 2003, "2003", "eli opi", "ame", "saunders-cultural-cold-war",
  "Roelofs traced how large foundations shape what counts as a reasonable reform by funding the moderate wing of every movement, which produces a filtered political landscape without any instruction ever being issued.")
w("fogg-persuasive-technology", "Persuasive Technology", "B. J. Fogg", 2003, "2003", "mac opi", "ame", "cialdini-influence",
  "A Stanford lab published the design principles for computers built to change what people do, trigger, ability and motivation arriving together, and the students who took the course went on to build the products that now run it at planetary scale.")
w("collins-interaction-ritual", "Interaction Ritual Chains", "Randall Collins", 2004, "2004", "sac pai", "ame", "durkheim-formes goffman-presentation",
  "Collins scaled Durkheim down to the conversation, arguing that people move between encounters chasing emotional energy, which explains the meeting, the feed and the rally with one mechanism and puts a respectable name on what the older vocabulary called an egregore.")
w("yurchak-everything-forever", "Everything Was Forever, Until It Was No More", "Alexei Yurchak", 2005, "2005", "opi cri", "ame", "havel-powerless kuran-private-truths",
  "Yurchak showed that late Soviet citizens neither believed the official discourse nor opposed it but reproduced its form perfectly while filling it with unrelated meaning, and that a system in this state looks eternal right up until it evaporates.")
w("bostrom-transhumanist-thought", "A History of Transhumanist Thought", "Nick Bostrom", 2005, "2005", "pai mac", "ang", "huxley-transhumanism fedorov-common-task",
  "The movement's own genealogy, written by its most careful academic, which is useful precisely because it names the ancestors, Fedorov, Haldane, Huxley, that the movement's critics usually have to establish from outside.")
w("rose-politics-life", "The Politics of Life Itself", "Nikolas Rose", 2006, "2006", "adm mac", "ang", "foucault-volonte",
  "Rose brought biopolitics up to the genome, arguing that the object has shifted from managing a population's health to optimising individual futures against risk profiles, and that citizens now do the work themselves.")
w("thaler-sunstein", "Nudge", "Richard Thaler and Cass Sunstein", 2008, "2008", "adm opi", "ame", "foucault-stp cialdini-influence",
  "Two American academics argued that since every choice must be presented somehow, the presentation may as well be arranged toward outcomes the arranger prefers, and within two years governments had built units to do it.")
w("mindspace", "MINDSPACE: Influencing Behaviour Through Public Policy", "UK Cabinet Office and Institute for Government", 2010, "2010", "adm opi", "ang", "thaler-sunstein",
  "A government paper listing nine levers by which a state can change its citizens' behaviour without legislating, published openly, with a section acknowledging that doing so without consent raises a legitimacy problem it does not resolve.")
w("stiegler-prendre-soin", "Prendre soin de la jeunesse et des generations", "Bernard Stiegler", 2008, "2008", "pai cri", "eur", "adorno-horkheimer",
  "Stiegler argued that attention is a capacity built by education and destroyed by the industries that capture it, so that a culture which sells its young people's attention is dismantling the faculty that transmission requires.")
w("brady-marketing-dictatorship", "Marketing Dictatorship", "Anne-Marie Brady", 2008, "2008", "opi adm", "ang", "ellul-propagandes",
  "Brady reconstructed the organisation chart of the Chinese propaganda system from its own internal handbooks, showing a department that studied Western public relations deliberately and rebuilt itself around it after 1989.")
w("rothkopf-superclass", "Superclass", "David Rothkopf", 2008, "2008", "eli", "ame", "quigley-anglo-american",
  "A former deputy under secretary of commerce counted the people who attend the same handful of annual meetings and estimated the transnational elite at about six thousand, which is a census of the convening layer written by someone with a pass to it.")
w("ahamed-lords-finance", "Lords of Finance", "Liaquat Ahamed", 2009, "2009", "mon eli", "ame", "",
  "Four central bankers between the wars, corresponding privately and coordinating without any mandate to, which is the clearest narrative account of how a small professional club with technical authority made decisions that reordered several economies.")
w("campion-astrology", "A History of Western Astrology, volume II", "Nicholas Campion", 2009, "2009", "sac", "ang", "levi-dogme",
  "Campion documented the doctrine of ages and the court astrologers who timed policy from Baghdad to Florence, which establishes as fact that elites have repeatedly synchronised action to cosmic calendars, whatever one concludes about the stars.")
w("cullather-hungry-world", "The Hungry World", "Nick Cullather", 2010, "2010", "adm mon", "ame", "",
  "Cullather read the green revolution as counterinsurgency conducted by agronomy, showing American planners choosing seed programmes explicitly for their effect on rural politics rather than only on yield.")
w("dictators-handbook", "The Dictator's Handbook", "Bruce Bueno de Mesquita and Alastair Smith", 2011, "2011", "rul eli", "ame", "mosca-elementi michels-parteiwesens",
  "Selectorate theory reduced to a popular book, arguing that every leader answers to the small coalition that can remove him and that all the differences between regimes follow from that coalition's size, which is a model you can actually run on a case.")
w("buthe-mattli-global-rulers", "The New Global Rulers", "Tim Buthe and Walter Mattli", 2011, "2011", "law adm", "ame", "schimmelfennig-conditionality",
  "A study of the private bodies that write accounting and product standards, which bind more conduct across more borders than most treaties do, and which nobody votes for.")
w("khan-privilege", "Privilege", "Shamus Khan", 2011, "2011", "pai eli", "ame", "bourdieu-noblesse",
  "A year of fieldwork inside an American boarding school found the institution no longer teaching an inherited manner but teaching ease itself, the capacity to be comfortable anywhere, which is a harder advantage to name and therefore a harder one to resent.")
w("shaxson-treasure-islands", "Treasure Islands", "Nicholas Shaxson", 2011, "2011", "mon law", "ang", "",
  "Shaxson described the offshore system as a deliberately built network of jurisdictions selling secrecy and legal fiction, and showed that its largest node is not a palm-fringed island but the City of London.")
w("mehrling-hierarchy-money", "The Inherent Hierarchy of Money", "Perry Mehrling", 2012, "2012", "mon", "ame", "",
  "Mehrling set out money as a hierarchy of promises rather than a thing, with someone always at the top deciding whose promise stays good in a crisis, which is where monetary sovereignty actually sits.")
w("kosinski-private-traits", "Private traits and attributes are predictable from digital records of human behavior", "Michal Kosinski, David Stillwell and Thore Graepel", 2013, "2013", "mac opi", "ang", "",
  "A study showed that ordinary click behaviour predicts personality, politics and private characteristics with useful accuracy, which converted the psychological profiling of a population from an interview problem into a database query.")
w("lebor-tower-basel", "Tower of Basel", "Adam LeBor", 2013, "2013", "mon eli sec", "ang", "ahamed-lords-finance",
  "A history of the Bank for International Settlements, the institution where central bankers meet each other and no one else, with immunities that place it outside the jurisdiction of the country it sits in.")
w("document-nine", "Document Nine", "General Office of the Chinese Communist Party", 2013, "2013", "opi adm", "chi", "brady-marketing-dictatorship",
  "An internal circular listing seven ideas that cadres must not propagate, which is unusually useful because a negative list states a regime's threat model more precisely than any positive programme it publishes.")
w("han-psychopolitics", "Psychopolitik", "Byung-Chul Han", 2014, "2014", "mac cri", "eur", "foucault-naissance-biopolitique deleuze-control",
  "Han argues that power has stopped working against freedom and started working through it, so that the subject exploits himself voluntarily and experiences the arrangement as self-realisation, which leaves nothing to push against.")
w("eyal-hooked", "Hooked", "Nir Eyal", 2014, "2014", "mac opi", "ame", "fogg-persuasive-technology",
  "A product manual for building habit-forming software, trigger, action, variable reward, investment, written for founders and therefore stating without embarrassment what the academic literature describes at one remove.")
w("citton-ecologie-attention", "Pour une ecologie de l'attention", "Yves Citton", 2014, "2014", "opi cri", "eur", "stiegler-prendre-soin",
  "Citton treated attention as a collective resource with an ecology rather than an individual failing, which reframes distraction as an environmental condition somebody profits from producing.")
w("pomerantsev-nothing-true", "Nothing Is True and Everything Is Possible", "Peter Pomerantsev", 2014, "2014", "opi", "ang", "yurchak-everything-forever",
  "A television producer who worked in Moscow described a system that sponsors every side of every argument at once, on the theory that a public which believes nothing is easier to govern than one which believes the wrong thing.")
w("harrington-capital-borders", "Capital without Borders", "Brooke Harrington", 2016, "2016", "mon eli", "ame", "shaxson-treasure-islands",
  "Harrington trained as a wealth manager to study them, and found a profession whose actual product is the multi-generational preservation of family fortunes through trust structures, which is dynasty maintained by legal instrument.")
w("schwab-fourth-industrial", "The Fourth Industrial Revolution", "Klaus Schwab", 2016, "2016", "eli mac", "eur", "brzezinski-two-ages",
  "The founder of the annual Davos meeting set out the convening layer's house view of technological change, which is worth reading as a primary document of how that layer describes itself and what it thinks it is for.")
w("yeung-hypernudge", "Hypernudge: Big Data as a Mode of Regulation by Design", "Karen Yeung", 2016, "2016", "law mac adm", "ang", "thaler-sunstein rouvroy-berns-algorithmic",
  "Yeung named the difference that scale makes, that a choice architecture which updates continuously against each individual is a regulatory instrument rather than a design choice, and that no legal category currently covers it.")
w("wu-attention-merchants", "The Attention Merchants", "Tim Wu", 2016, "2016", "opi mon", "ame", "packard-hidden-persuaders",
  "Wu wrote the business history of selling human attention from the penny press to the feed, and the through-line is that each new medium is first celebrated as liberating and then converted into an instrument for resale.")
w("king-pan-roberts", "How the Chinese Government Fabricates Social Media Posts", "Gary King, Jennifer Pan and Margaret Roberts", 2017, "2017", "opi mac", "ame", "document-nine",
  "By analysing leaked archives the authors found that state-directed posting does not argue with critics but floods the channel with cheerful irrelevance at moments of tension, which is distraction as a designed technique rather than debate.")
w("roberts-censored", "Censored", "Margaret Roberts", 2018, "2018", "opi mac", "ame", "king-pan-roberts",
  "Roberts showed that modern censorship works by friction and flooding rather than by walls, because a barrier most people could climb but will not is cheaper and less legible than one they cannot.")
w("tooze-crashed", "Crashed", "Adam Tooze", 2018, "2018", "mon adm", "ang", "mehrling-hierarchy-money",
  "Tooze's account of the financial crisis turns on the swap lines, an emergency decision by one central bank to lend dollars to others, which shows where global monetary authority actually sat and that almost nobody had voted on it.")
w("gijswijt-informal-alliance", "Informal Alliance", "Thomas Gijswijt", 2018, "2018", "eli sec", "eur", "quigley-anglo-american",
  "The first archive-based history of the Bilderberg meetings, which is valuable because it replaces both the promotional account and the mythological one with minutes, attendance lists and correspondence.")
w("pistor-code-capital", "The Code of Capital", "Katharina Pistor", 2019, "2019", "law mon", "ame", "buthe-mattli-global-rulers",
  "Pistor argued that wealth becomes capital only when private lawyers code it in law, through trust, corporate form, collateral and choice of jurisdiction, so the decisive instrument is a legal module drafted in an office.")
w("wylie-mindfuck", "Mindf*ck", "Christopher Wylie", 2019, "2019", "opi mac", "ang", "kosinski-private-traits matz-psychological-targeting",
  "The insider account of the firm that combined psychometric inference with campaign targeting, discounted for the fact that a defector overclaims, and kept because the technical description matches the published research exactly.")
w("pomerantsev-not-propaganda", "This Is Not Propaganda", "Peter Pomerantsev", 2019, "2019", "opi", "ang", "pomerantsev-nothing-true",
  "The sequel found the Moscow technique everywhere, and named the modern instrument precisely, that censorship now works by producing noise rather than silence, because information cannot be suppressed but can be drowned.")
w("morland-human-tide", "The Human Tide", "Paul Morland", 2019, "2019", "adm nat", "ang", "botero-ragion",
  "Morland wrote modern history as demography, arguing that the sequence of falling mortality then falling fertility has driven every rise and decline of the past two centuries, which puts Botero's claim about population back at the centre with numbers attached.")
w("rid-active-measures", "Active Measures", "Thomas Rid", 2020, "2020", "sec opi", "ame", "andrew-mitrokhin",
  "A century of documented political warfare, forgeries, front organisations and leaks, assembled from archives, with the recurring finding that the most effective operations amplified real divisions rather than inventing anything.")
w("bis-cbdc", "Annual Economic Report 2021, chapter III", "Bank for International Settlements", 2021, "2021", "mon mac law", "eur", "lebor-tower-basel",
  "The central bankers' own bank set out the design space for digital currency issued by a state, including programmability and identity, in the flat technical register that makes such documents the purest surviving examples of writing for two audiences at once.")
w("kissinger-age-ai", "The Age of AI", "Henry Kissinger, Eric Schmidt and Daniel Huttenlocher", 2021, "2021", "mac rul", "ame", "wiener-god-golem",
  "A former secretary of state, a former chief executive of Google and a computer scientist wrote jointly about machines that reason, which is less interesting as analysis than as a document of which chairs consider the subject theirs.")
w("chin-lin-surveillance-state", "Surveillance State", "Josh Chin and Liza Lin", 2022, "2022", "mac adm", "ame", "scott-seeing-like-state zuboff-surveillance",
  "Two reporters documented the Chinese system as built rather than as feared, with the cameras, the databases and the local officials improvising, which is the first full account of total legibility actually implemented somewhere.")
w("braun-asset-manager", "Asset Manager Capitalism", "Benjamin Braun", 2022, "2022", "mon eli", "eur", "harrington-capital-borders",
  "Braun showed that index funds have made a handful of firms the largest shareholder in almost every large company simultaneously, which is a concentration of ownership with no owner who chose it and no mechanism by which anyone voted for it.")
w("turchin-end-times", "End Times", "Peter Turchin", 2023, "2023", "eli", "ame", "turchin-ages-discord",
  "The popular statement of the elite overproduction thesis, that a society producing more credentialed aspirants than it has positions will generate counter-elites who recruit the discontented, with the American case worked through.")
w("diresta-invisible-rulers", "Invisible Rulers", "Renee DiResta", 2024, "2024", "opi mac", "ame", "pomerantsev-not-propaganda",
  "DiResta described how influencers, algorithms and crowds now co-produce bespoke realities in which each audience receives a coherent and incompatible account, which removes the shared factual ground that propaganda used to have to contest.")
w("aschenbrenner-situational", "Situational Awareness", "Leopold Aschenbrenner", 2024, "2024", "mac rul", "ame", "kissinger-age-ai",
  "A former researcher at a frontier laboratory published a long memorandum arguing that machine intelligence will become a national security asset requiring state control, which is a primary document of how the people building it expect to be governed.")


# ================================================================= third pass ====
# The classical, geopolitical, institutional and anticolonial spine the first two
# passes left thin.

w("iching", "The Book of Changes", "Zhou diviners", -1000, "c. 1000 BC", "sac rul", "chi", "shujing",
  "A dynasty that claimed heaven changes its mandate needed a way to read which way it was changing, and the manual that resulted treats the cosmos as something that moves in legible patterns rather than by the whim of persons.")
w("thucydides", "History of the Peloponnesian War", "Thucydides", -400, "c. 400 BC", "rul eli", "gre", "",
  "An exiled Athenian general wrote up the war that destroyed his city with the gods left out, and the Melian dialogue, where the strong do what they can and the weak suffer what they must, is the founding text of every realism since.")
w("xenophon-cyropaedia", "Cyropaedia", "Xenophon", -370, "c. 370 BC", "rul pai", "gre", "",
  "A mercenary commander wrote a largely fictional education of the Persian king in order to argue that men can be got to obey willingly, which makes it the first leadership manual and the book Machiavelli and Jefferson both kept.")
w("plato-laws", "The Laws", "Plato", -350, "c. 350 BC", "law pai", "gre", "republic",
  "Plato's last and longest work abandons the philosopher king for a second-best city governed by written law, with a nocturnal council, censorship of music and a state religion, which is the practical rather than the aspirational version of the same project.")
w("mencius", "Mencius", "Mencius", -300, "c. 300 BC", "rul sac", "chi", "analects",
  "Confucianism's second founder argued that human nature is good and that a ruler who fails the people forfeits the mandate and may be killed as a mere fellow, which is the strongest right of rebellion any premodern tradition wrote down.")
w("xunzi", "Xunzi", "Xun Kuang", -250, "c. 250 BC", "pai law", "chi", "analects mencius",
  "Xunzi answered Mencius by holding that human nature is bad and that ritual and law are deliberate artifice built by sages to correct it, which is the position that trained the Legalists and lost the argument officially while winning it in practice.")
w("guanzi", "Guanzi", "attrib. Guan Zhong", -250, "c. 250 BC", "adm mon rul", "chi", "",
  "A compilation of statecraft essays covering price stabilisation, salt and iron monopolies, granary reserves and population registers, which makes it the oldest sustained treatment of economic policy as an instrument of rule.")
w("ashoka-edicts", "The Edicts of Ashoka", "Ashoka", -250, "c. 250 BC", "sac nat law", "ind", "",
  "An emperor who had conquered by massacre published his remorse and his new policy on rocks and pillars across the subcontinent, in local languages, which is the earliest surviving attempt to broadcast a change of state ideology to a whole population.")
w("polybius-histories", "The Histories", "Polybius", -140, "c. 140 BC", "rul law", "gre", "thucydides plato-laws",
  "A Greek hostage in Rome tried to explain to Greeks how Rome had conquered them in fifty-three years, and answered with the mixed constitution and the cycle by which each simple form decays, which is the theory the American founders worked from.")
w("manusmriti", "Manusmriti", "attrib. Manu", -100, "c. 100 BC", "law sac", "ind", "ashoka-edicts",
  "The most cited Hindu law book, fixing caste, the stages of a life and the duties of each in verse, and it matters as much for the two centuries of modern argument about it as for anything it commanded when written.")
w("farabi-virtuous-city", "The Virtuous City", "Al-Farabi", 940, "c. AD 940", "rul pai sac", "isl", "republic",
  "The first Islamic philosopher to rewrite Plato's ideal city with a prophet at its head, arguing that revelation is philosophical truth translated into images the many can hold, which is the two-truths doctrine installed at the foundation of political thought.")
w("mawardi-ahkam", "Al-Ahkam al-Sultaniyya", "Al-Mawardi", 1045, "1045", "law rul", "isl", "farabi-virtuous-city",
  "Written as the caliphate became a figurehead and real power passed to warlords, this is the jurist's attempt to define the offices of an Islamic state so that legitimacy could survive the loss of actual authority.")
w("magna-carta", "Magna Carta", "the English barons and King John", 1215, "1215", "law rul", "ang", "",
  "A peace treaty between a defeated king and his rebellious magnates, annulled by the pope within ten weeks, which acquired its constitutional meaning four centuries later when lawyers needed a precedent and reached for the oldest one available.")
w("marsilius-defensor", "Defensor Pacis", "Marsilius of Padua", 1324, "1324", "law sac", "eur", "politics",
  "Marsilius argued that all coercive authority derives from the body of citizens and that the Church has none, which is the most radical thing written in the Middle Ages and got him excommunicated and sheltered by an emperor.")
w("ibn-taymiyya-siyasa", "Al-Siyasa al-Shar'iyya", "Ibn Taymiyya", 1310, "c. 1310", "law rul sac", "isl", "mawardi-ahkam",
  "Written after the Mongol conquest by a jurist who held that rulers professing Islam while ruling by other law could be judged accordingly, and it is the medieval text every modern revivalist movement reaches for first.")
w("vitoria-de-indis", "De Indis", "Francisco de Vitoria", 1539, "1539", "law rul", "eur", "aquinas-law",
  "A Salamanca theologian asked by what right Spain held the Americas and answered that discovery conferred none and the natives were true owners, which is where international law begins, in a lecture against his own crown.")
w("grotius-jure-belli", "De Jure Belli ac Pacis", "Hugo Grotius", 1625, "1625", "law rul", "eur", "vitoria-de-indis",
  "Written in exile during a religious war that had removed any shared authority, this grounds the law of nations in what reason requires between states even if, as he put it, there were no God, which is the founding move of secular international law.")
w("locke-second-treatise", "Second Treatise of Government", "John Locke", 1689, "1689", "law rul", "ang", "leviathan grotius-jure-belli",
  "Written before the revolution it is usually said to justify, and its claims, that property precedes government and that a people may dissolve a government that betrays its trust, became the standard vocabulary of every subsequent constitutional rebellion.")
w("spinoza-political-treatise", "Tractatus Politicus", "Baruch Spinoza", 1677, "1677", "rul law", "eur", "leviathan",
  "Left unfinished at his death, this asks how to design institutions that work given men as they actually are rather than as moralists wish, which is Machiavelli's premise turned into constitutional engineering rather than advice to a prince.")
w("sieyes-third-estate", "Qu'est-ce que le tiers etat?", "Emmanuel Joseph Sieyes", 1789, "1789", "nat law", "eur", "rousseau-contrat",
  "A pamphlet answering its own title in three lines, that the third estate is everything, has been nothing, and asks to be something, and it supplied the constituent power doctrine by which an assembly can simply declare itself the nation.")
w("constant-liberty", "De la liberte des anciens comparee a celle des modernes", "Benjamin Constant", 1819, "1819", "cri law", "eur", "sieyes-third-estate rousseau-contrat",
  "Having watched the Terror invoke ancient civic freedom to abolish the modern private kind, Constant separated the two and warned that a state promising the first while taking the second is the characteristic danger of the age.")
w("renan-what-is-nation", "Qu'est-ce qu'une nation?", "Ernest Renan", 1882, "1882", "nat", "eur", "fustel-cite",
  "A lecture answering the German claim that nations are made of language and race with the argument that a nation is a daily plebiscite resting on shared memory and, crucially, on shared forgetting of how it was assembled.")
w("mahan-sea-power", "The Influence of Sea Power upon History", "Alfred Thayer Mahan", 1890, "1890", "rul", "ame", "",
  "A naval instructor argued from the British case that command of the sea decides the fate of empires, and the book was read so attentively in Berlin, Tokyo and Washington that it helped cause the naval race it described.")
w("mackinder-pivot", "The Geographical Pivot of History", "Halford Mackinder", 1904, "1904", "rul", "ang", "mahan-sea-power",
  "A twenty-five page lecture arguing that the inner Eurasian heartland is beyond the reach of sea power and that whoever organises it commands the world, which is the founding text of geopolitics and has never stopped being quoted by general staffs.")
w("lenin-what-is-to-be-done", "What Is to Be Done?", "Vladimir Lenin", 1902, "1902", "eli opi", "rus", "marx-kapital",
  "Lenin argued that workers left alone reach only trade union consciousness and require a small professional conspiratorial party to supply the rest, which is the organisational doctrine that produced every later vanguard movement.")
w("clr-james-black-jacobins", "The Black Jacobins", "C. L. R. James", 1938, "1938", "nat cri", "lat", "taine-origines",
  "The Haitian revolution written as the one slave revolt that succeeded, by a Trinidadian who intended it as a manual for the African independence movements he expected, which makes it history written deliberately as an instrument.")
w("carr-twenty-years", "The Twenty Years' Crisis", "E. H. Carr", 1939, "1939", "rul cri", "ang", "thucydides",
  "Finished as the war began, this attacked the interwar faith in international institutions as the utopianism of satisfied powers, and its charge, that appeals to a harmony of interests are usually the ideology of whoever is winning, still lands.")
w("dubois-black-reconstruction", "Black Reconstruction in America", "W. E. B. Du Bois", 1935, "1935", "nat cri eli", "ame", "marx-kapital",
  "Du Bois rewrote the standard account of the American South after the civil war and named the mechanism by which a cross-racial coalition was prevented, a compensation in status paid to poor whites in place of wages.")
w("lewis-abolition-man", "The Abolition of Man", "C. S. Lewis", 1943, "1943", "pai cri", "ang", "",
  "Starting from a schoolbook that taught children value judgements are merely subjective, Lewis argued that a generation formed this way can be conditioned by anyone, and that the conditioners themselves end up ruled by their own appetites.")
w("morgenthau-politics-among-nations", "Politics Among Nations", "Hans Morgenthau", 1948, "1948", "rul", "ame", "carr-twenty-years thucydides",
  "The textbook that made realism the working theory of American foreign policy, written by a German emigre who had watched the legalistic settlement fail, and its six principles were taught to two generations of officials as fact.")
w("orwell-1984", "Nineteen Eighty-Four", "George Orwell", 1949, "1949", "opi pai", "ang", "burnham-managerial",
  "The only novel on this map, included because its account of a language engineered to make dissent unthinkable and a past continuously rewritten has supplied the vocabulary in which the whole subject is now argued, for better and for worse.")
w("arendt-totalitarianism", "The Origins of Totalitarianism", "Hannah Arendt", 1951, "1951", "cri eli", "ame", "ortega-rebelion",
  "Arendt argued that totalitarian movements recruit not the poor but the atomised, people with no stable place in society, and that terror's purpose is not to punish opposition but to keep the population in permanent motion.")
w("mills-power-elite", "The Power Elite", "C. Wright Mills", 1956, "1956", "eli", "ame", "mosca-elementi burnham-managerial",
  "Mills argued that the commanding positions of the corporation, the military and the executive had interlocked into a single group with a common formation, and the book made the phrase power elite unavoidable in American argument.")
w("downs-economic-theory", "An Economic Theory of Democracy", "Anthony Downs", 1957, "1957", "eli adm", "ame", "michels-parteiwesens",
  "Downs applied the assumption that parties maximise votes rather than pursue policy, and derived both the convergence of platforms on the median voter and the rational ignorance of voters, which is why campaigns look the way they do.")
w("hoggart-uses-literacy", "The Uses of Literacy", "Richard Hoggart", 1957, "1957", "pai cri opi", "ang", "",
  "A scholarship boy described the working-class culture he came from and what the new mass entertainment was doing to it, and in doing so founded cultural studies and gave the argument about mass media a class dimension it had lacked.")
w("fanon-damnes", "Les Damnes de la terre", "Frantz Fanon", 1961, "1961", "nat cri", "afr", "clr-james-black-jacobins",
  "A Martinican psychiatrist working in the Algerian war argued that colonialism is maintained inside the colonised and that the native bourgeoisie inheriting the state will simply continue it, which is the anticolonial text every later movement read.")
w("buchanan-tullock-calculus", "The Calculus of Consent", "James Buchanan and Gordon Tullock", 1962, "1962", "law adm", "ame", "downs-economic-theory",
  "By assuming that officials pursue their own interest exactly as businessmen do, this founded public choice theory and shifted constitutional design from picking good rulers to building rules that survive bad ones.")
w("moore-social-origins", "Social Origins of Dictatorship and Democracy", "Barrington Moore Jr.", 1966, "1966", "nat adm eli", "ame", "tocqueville-ancien",
  "Comparing England, France, America, China, Japan and India, Moore argued that how the landed upper class dealt with commercial agriculture determined which of three routes to the modern world a country took, and the finding is the blunt one, no bourgeois no democracy.")
w("alinsky-rules-radicals", "Rules for Radicals", "Saul Alinsky", 1971, "1971", "opi eli", "ame", "lenin-what-is-to-be-done",
  "A Chicago organiser wrote down the tactics of pressure politics as a numbered list, ridicule, the target personalised and frozen, the pressure kept up, and it has since been studied at least as carefully by the people it was aimed at.")
w("north-institutions", "Institutions, Institutional Change and Economic Performance", "Douglass North", 1990, "1990", "law adm mon", "ame", "buchanan-tullock-calculus",
  "North defined institutions as the humanly devised constraints that structure interaction, formal and informal alike, and argued that path dependence keeps inefficient ones in place, which is why economies do not converge the way theory says they should.")
w("kissinger-diplomacy", "Diplomacy", "Henry Kissinger", 1994, "1994", "rul", "ame", "morgenthau-politics-among-nations",
  "A former secretary of state wrote three centuries of European statecraft as a single argument for balance-of-power management over crusading, which is both a history and an extended defence of the author's own record.")
w("huntington-clash", "The Clash of Civilizations and the Remaking of World Order", "Samuel Huntington", 1996, "1996", "nat rul", "ame", "huntington-political-order",
  "Written against the assumption that the end of the Cold War meant convergence on liberal democracy, this predicted that the fault lines would be cultural and religious, and the argument has been attacked continuously and quoted more than its attackers.")
w("klein-no-logo", "No Logo", "Naomi Klein", 1999, "1999", "opi mon", "ame", "debord-spectacle",
  "Klein documented the shift from selling products to selling brand meaning, with production outsourced and the value held in the symbol, which is the clearest account of culture becoming the actual asset on the balance sheet.")
w("mearsheimer-tragedy", "The Tragedy of Great Power Politics", "John Mearsheimer", 2001, "2001", "rul", "ame", "morgenthau-politics-among-nations",
  "Mearsheimer argued that great powers maximise relative power rather than merely balancing, because no state can ever be certain of another's intentions, and derived from it a set of predictions specific enough to be scored.")
w("nye-soft-power", "Soft Power", "Joseph Nye", 2004, "2004", "opi rul", "ame", "gramsci-quaderni",
  "Nye named the capacity to get outcomes through attraction rather than payment or force, and the concept was immediately adopted by the foreign ministries of states trying to acquire some, which is a rare case of a coinage becoming a budget line.")
w("fukuyama-origins", "The Origins of Political Order", "Francis Fukuyama", 2011, "2011", "adm law nat", "ame", "north-institutions huntington-political-order",
  "Fukuyama asked how states, rule of law and accountable government arose separately and rarely together, and put the tendency of elites to recapture institutions for their kin at the centre, which he calls repatrimonialisation.")
w("kaplan-revenge-geography", "The Revenge of Geography", "Robert Kaplan", 2012, "2012", "rul", "ame", "mackinder-pivot",
  "Written after a decade of American wars premised on the irrelevance of terrain, this revived Mackinder and the geographers to argue that maps constrain policy more reliably than intentions do.")
w("graeber-wengrow-dawn", "The Dawn of Everything", "David Graeber and David Wengrow", 2021, "2021", "nat adm cri", "ame", "scott-seeing-like-state",
  "An anthropologist and an archaeologist attacked the standard story in which agriculture produces hierarchy and the state, arguing from the evidence that early societies experimented deliberately with different arrangements, sometimes seasonally.")


# ---- px per year, by stretch of time ----
SCALE = [
    (-2400, -800, 0.08),
    (-800,  -200, 0.50),
    (-200,   600, 0.25),
    (600,   1250, 0.30),
    (1250,  1500, 0.90),
    (1500,  1650, 2.50),
    (1650,  1789, 3.00),
    (1789,  1870, 6.00),
    (1870,  1918, 14.0),
    (1918,  1945, 20.0),
    (1945,  1990, 20.0),
    (1990,  2030, 26.0),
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
            "title": "The Map of Statecraft",
            "gutter": "instrument",
            "lede": ("Every book here treats a population as something that can be made rather than found. "
                     "Time runs left to right, one lane per instrument, and an arrow means the later work "
                     "read the earlier one. The line each entry carries is the condition in the world that "
                     "made it appear when it did."),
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
