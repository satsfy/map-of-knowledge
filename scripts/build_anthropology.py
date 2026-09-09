#!/usr/bin/env python3
"""Builds frontend/data/anthropology.json, the chronological map of anthropology.

Every row is a document produced by the attempt to describe other human
beings as they live. Traveller reports, evolutionist schemes, fieldwork
monographs, kinship algebra, structural analyses of myth, medical and
linguistic work, the archaeology of what people left behind, and the long
reckoning with the colonial conditions that made the fieldwork possible.

Time runs left to right, one lane per kind of question, edges pointing from a
work to the works it drew on. Each row carries a `why`: the condition in the
world that made that document appear when it did.

Run:  python3 scripts/build_anthropology.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "frontend" / "data" / "anthropology.json"

FIELDS = [
    ("fld", "Fieldwork & Method",       "how you find out, and what you are allowed to claim"),
    ("kin", "Kinship & Descent",        "who counts as a relative, and what follows"),
    ("xch", "Exchange & Value",         "what moves between people, and on what terms"),
    ("rit", "Ritual & Religion",        "what is done, and what it is held to do"),
    ("myt", "Myth & Symbol",            "the stories a people tells about itself"),
    ("lng", "Language & Communication", "speech as the material of social life"),
    ("pwr", "Power, Law & Order",       "how order holds where there is no state"),
    ("bdy", "Body, Health & Person",    "the self as a cultural artefact"),
    ("evo", "Human Evolution",          "what kind of animal this is"),
    ("arc", "Archaeology & Material",   "reading the people who left no account"),
    ("sub", "Ecology & Subsistence",    "how a group gets its living from a place"),
    ("col", "Colonialism & Reckoning",  "the conditions that made the discipline possible"),
    ("cnt", "The Contemporary",         "fieldwork on the world that produced the fieldworker"),
]

TRADITIONS = {
    "pre": "Before the Discipline",
    "vic": "Victorian Evolutionist",
    "bou": "Boasian",
    "brf": "British Functionalist",
    "fra": "French",
    "stc": "Structuralist",
    "sym": "Symbolic & Interpretive",
    "mat": "Materialist & Ecological",
    "mrx": "Marxist & Political Economy",
    "fem": "Feminist",
    "pos": "Postcolonial & Reflexive",
    "med": "Medical & Psychological",
    "lin": "Linguistic",
    "arq": "Archaeological",
    "bio": "Biological & Primatology",
    "ind": "Indigenous & Native Scholarship",
}

ERAS = [
    ("report", "The Report from Elsewhere", -450, 1850,
     "There is no discipline, only people who went somewhere and wrote it down. Greek historians, Chinese envoys, Arab travellers, friars in Mexico and naturalists on ships produce descriptions of other peoples that are shaped entirely by what the writer's own society wanted from the encounter, and a few of them are still the only record that exists."),
    ("armch", "The Armchair and the Ladder", 1850, 1900,
     "Museums and colonial administrations are accumulating objects and reports faster than anyone can absorb them, and the men who sort them arrange all human societies on a single ladder from savagery to their own drawing rooms. Nobody in this generation does sustained fieldwork, and the scheme they build gets demolished by the first people who do."),
    ("field", "Fieldwork", 1900, 1945,
     "Two men on opposite sides of the Atlantic insist that you must live with a people, learn the language, and describe their institutions as a working whole rather than as a stage. The comparative ladder is replaced by the intensive monograph, and cultural relativism becomes the discipline's working assumption and its political position."),
    ("system", "Systems and Structures", 1945, 1965,
     "The empires that funded the fieldwork are ending, and the discipline is at its most confident and most formal. Kinship becomes an algebra, myth becomes a logic of binary contrasts, and cultural ecology tries to explain a way of life from the calories available."),
    ("meaning", "Meaning and Its Discontents", 1965, 1985,
     "Interpretation displaces function, cultures are read as texts rather than solved as systems, and at the same moment the discipline is confronted with the fact that its own conditions of work were colonial. Feminism asks who was talked to, and Marxism asks who paid."),
    ("after", "After Authority", 1985, 2005,
     "The monograph's claim to speak for a people is attacked from inside, and writing itself becomes a subject. Fieldwork moves home, into laboratories, hospitals, refugee camps and offices, and the boundary between describing a culture and describing a global process stops holding."),
    ("nowanth", "The Present", 2005, 2030,
     "Multi-sited and digital fieldwork, ontology as a live argument, ancient DNA rewriting prehistory faster than the interpretive literature can absorb it, and a running dispute over the discipline's obligations to the people it studies."),
]

W = []
def w(i, t, a, y, d, f, tr, inf, why):
    W.append(dict(i=i, t=t, a=a, y=y, d=d, f=f.split(), tr=tr,
                  inf=inf.split() if inf else [], why=why))


# ------------------------------------------------------ the report from elsewhere ----
w("herodotus-histories", "The Histories", "Herodotus", -430, "c. 430 BC", "fld rit col", "pre", "",
  "A Greek explaining a war against Persia had to explain the Persians, and the digressions on Scythian burial and Egyptian priesthood are the first sustained attempt to describe foreign custom without simply condemning it.")
w("germania", "Germania", "Tacitus", 98, "98", "kin pwr", "pre", "herodotus-histories",
  "A Roman senator described the tribes beyond the Rhine as continent and free in order to shame his own city, which is the earliest clear case of the noble savage used as a domestic weapon.")
w("ibn-fadlan", "Risala", "Ahmad ibn Fadlan", 922, "922", "rit fld", "pre", "",
  "An Abbasid envoy to the Volga Bulgars recorded a Rus ship burial in detail because he was disgusted by it, and the disgust is why the description is exact enough to be the main source on the subject.")
w("marco-polo", "Il Milione", "Marco Polo", 1300, "c. 1300", "fld xch", "pre", "",
  "Dictated in a Genoese prison by a merchant who had lived in Yuan China, and the mixture of accurate administrative detail with hearsay monsters is exactly what a report becomes when nobody can check it.")
w("sahagun-florentine", "Historia general de las cosas de Nueva Espana", "Bernardino de Sahagun", 1577, "1577", "fld rit lng", "pre", "",
  "A friar trained Nahua students to interview elders in Nahuatl about a world his own church was destroying, which produced both the fullest record of Aztec life and the first fieldwork done with local research assistants.")
w("las-casas-apologetica", "Apologetica historia sumaria", "Bartolome de las Casas", 1550, "c. 1550", "col pwr", "pre", "",
  "Written to argue before the Spanish crown that American peoples had rational institutions and could not be enslaved, which makes the first comparative ethnography a legal brief for the defence.")
w("montaigne-cannibals", "Des cannibales", "Michel de Montaigne", 1580, "1580", "col myt", "pre", "las-casas-apologetica",
  "After talking with Tupinamba men brought to Rouen, Montaigne concluded that we call barbarism whatever is not our own practice, and that burning a man alive is worse than eating him dead.")
w("lafitau-moeurs", "Moeurs des sauvages ameriquains", "Joseph-Francois Lafitau", 1724, "1724", "kin rit fld", "pre", "sahagun-florentine",
  "A Jesuit among the Iroquois compared their clans and initiations with ancient Greek practice on the assumption of a common origin, and in doing so produced the first systematic comparative method and the first description of matrilineal descent.")
w("rousseau-inegalite", "Discours sur l'origine de l'inegalite", "Jean-Jacques Rousseau", 1755, "1755", "col pwr", "pre", "montaigne-cannibals lafitau-moeurs",
  "Reasoned backwards from the travellers' reports to a state of man before property, in order to argue that inequality is an institution rather than a fact of nature, which set the question every later origins theory answers.")
w("humboldt-kawi", "Ueber die Verschiedenheit des menschlichen Sprachbaues", "Wilhelm von Humboldt", 1836, "1836", "lng", "pre", "",
  "Argued that each language embodies a distinct way of constituting the world rather than a different label set, which is the source of everything later argued under linguistic relativity.")

# --------------------------------------------------------- the armchair and the ladder ----
w("maine-ancient-law-anth", "Ancient Law", "Henry Maine", 1861, "1861", "kin pwr", "vic", "lafitau-moeurs",
  "A jurist comparing Roman, Hindu and Irish material argued that society began in patriarchal families bound by status, which set the terms of the argument and was contradicted the same year by the next entry.")
w("bachofen-mutterrecht", "Das Mutterrecht", "Johann Jakob Bachofen", 1861, "1861", "kin myt", "vic", "",
  "Read classical myth as the memory of an earlier stage of mother right overthrown by fathers, which is unsupported as history and became the founding text of every later argument about original matriarchy.")
w("tylor-primitive-culture", "Primitive Culture", "Edward Burnett Tylor", 1871, "1871", "rit myt", "vic", "maine-ancient-law-anth",
  "Gave the discipline its definition of culture as the complex whole acquired by man as a member of society, and explained religion as animism, a mistaken inference from dreams that survives as a leftover in the modern world.")
w("morgan-ancient-society-anth", "Ancient Society", "Lewis Henry Morgan", 1877, "1877", "kin evo", "vic", "maine-ancient-law-anth bachofen-mutterrecht",
  "A lawyer adopted by the Seneca assembled kinship terminologies from around the world and hung them on universal stages keyed to technology, and the stages are wrong while the terminological data is still in use.")
w("morgan-consanguinity", "Systems of Consanguinity and Affinity", "Lewis Henry Morgan", 1871, "1871", "kin fld", "vic", "",
  "A worldwide questionnaire on what people call their relatives, which established that kinship terminologies fall into a small number of types, and is the first large comparative dataset the discipline ever had.")
w("frazer-golden-bough", "The Golden Bough", "James Frazer", 1890, "1890", "rit myt", "vic", "tylor-primitive-culture",
  "Assembled a global catalogue of dying gods and sacred kings from other men's reports to argue that magic precedes religion which precedes science, and it was read by everyone, believed by nobody after 1920, and shaped modern literature more than modern anthropology.")
w("robertson-smith-semites", "Lectures on the Religion of the Semites", "William Robertson Smith", 1889, "1889", "rit", "vic", "tylor-primitive-culture",
  "Argued that in ancient religion the rite is primary and the belief a later rationalisation, and that sacrifice is a communal meal that renews the bond of the group, which is the claim Durkheim built on.")
w("boas-study-geography", "The Study of Geography", "Franz Boas", 1887, "1887", "fld", "bou", "",
  "Written after an Arctic year among the Inuit convinced a trained physicist that a people's world is organised by their own categories, this essay states the case for describing a phenomenon in its own terms against subsuming it under a law.")
w("cushing-zuni", "My Adventures in Zuni", "Frank Hamilton Cushing", 1882, "1882", "fld rit", "bou", "",
  "A Smithsonian collector stayed four and a half years, learned the language and was initiated into a priesthood, which is participant observation two decades before the method was named and it cost him his standing in Washington.")
w("torres-straits", "Reports of the Cambridge Anthropological Expedition to Torres Straits", "Alfred Cort Haddon and others", 1901, "1898 expedition", "fld bdy", "brf", "",
  "A team of natural scientists went to test perception and sensory acuity with instruments and came back convinced that the interesting variation was social, which converted several of them into the first generation of British field anthropologists.")

# --------------------------------------------------------------------------- fieldwork ----
w("boas-mind-primitive", "The Mind of Primitive Man", "Franz Boas", 1911, "1911", "col evo", "bou", "boas-study-geography",
  "Written against American immigration restriction and race science, it separates race, language and culture as independent variables and shows head form changing in one generation on a new diet, which is the empirical destruction of the ladder.")
w("van-gennep-rites", "Les rites de passage", "Arnold van Gennep", 1909, "1909", "rit", "fra", "robertson-smith-semites",
  "Noticed that ceremonies marking a change of status everywhere have the same three-part shape, separation, margin and reincorporation, which is the first structural regularity found across unrelated societies.")
w("durkheim-formes-anth", "Les formes elementaires de la vie religieuse", "Emile Durkheim", 1912, "1912", "rit myt", "fra", "robertson-smith-semites",
  "Using Australian material he never saw, Durkheim argued that the totem is the group representing itself to itself, which gives ritual a function and gave British anthropology its programme for forty years.")
w("malinowski-argonauts", "Argonauts of the Western Pacific", "Bronislaw Malinowski", 1922, "1922", "fld xch", "brf", "torres-straits",
  "Interned in the Trobriands as an enemy alien for the duration of the war, Malinowski made the constraint into a method and described the kula ring of shell valuables exchanged in a circle for prestige rather than profit.")
w("mauss-essai-don", "Essai sur le don", "Marcel Mauss", 1925, "1925", "xch rit", "fra", "malinowski-argonauts durkheim-formes-anth",
  "Reading Melanesian and Northwest Coast material together, Mauss argued that giving, receiving and returning form one obligation and that the gift carries something of the giver, which is the founding text of economic anthropology.")
w("mead-coming-age", "Coming of Age in Samoa", "Margaret Mead", 1928, "1928", "bdy fld", "bou", "boas-mind-primitive",
  "Sent by Boas to test whether adolescent turmoil is biological, Mead reported that Samoan girls had an easy one, which made cultural determinism a public argument in America and drew a hostile reanalysis fifty years later.")
w("benedict-patterns", "Patterns of Culture", "Ruth Benedict", 1934, "1934", "myt bdy", "bou", "boas-mind-primitive",
  "Three cultures presented as coherent personalities selecting from an arc of human possibility, which sold enormously, taught relativism to a generation, and understated conflict inside any of the societies described.")
w("evans-pritchard-witchcraft", "Witchcraft, Oracles and Magic among the Azande", "Edward Evan Evans-Pritchard", 1937, "1937", "rit pwr", "brf", "malinowski-argonauts",
  "Showed that Zande witchcraft belief is a coherent system answering why misfortune struck this man now, a question science does not address, so the belief is not a failed physics and cannot be refuted from outside its own idiom.")
w("evans-pritchard-nuer", "The Nuer", "Edward Evan Evans-Pritchard", 1940, "1940", "pwr kin sub", "brf", "evans-pritchard-witchcraft",
  "Commissioned by a colonial administration that had just bombed the Nuer, it describes a society with no chiefs held together by segmentary lineage and cattle, and the fieldwork conditions are stated in the book more honestly than the discipline later admitted.")
w("fortes-tallensi", "The Dynamics of Clanship among the Tallensi", "Meyer Fortes", 1945, "1945", "kin rit", "brf", "evans-pritchard-nuer",
  "Descent worked out as the skeleton of a political system where there is no state, which with the Nuer sets the British programme of explaining order by unilineal descent groups.")
w("radcliffe-brown-structure", "Structure and Function in Primitive Society", "Alfred Radcliffe-Brown", 1952, "essays from 1922", "pwr kin fld", "brf", "durkheim-formes-anth",
  "Argued that anthropology is a natural science of society whose object is social structure, which set British work against American cultural interpretation for thirty years and lost.")
w("sapir-language", "Language", "Edward Sapir", 1921, "1921", "lng", "lin", "boas-mind-primitive humboldt-kawi",
  "A linguist trained by Boas set out how languages can be described in their own terms rather than through Latin grammar, and the drift toward the relativity thesis that carries his name starts here.")
w("whorf-language-thought", "Language, Thought, and Reality", "Benjamin Lee Whorf", 1956, "papers from 1939", "lng myt", "lin", "sapir-language",
  "A fire insurance inspector turned Hopi scholar argued that grammatical categories shape habitual thought, and the strong version is false while the weak version keeps being confirmed by experiment.")
w("herskovits-myth-negro", "The Myth of the Negro Past", "Herskovits", 1941, "1941", "col rit", "bou", "boas-mind-primitive",
  "Argued against the received view that slavery had erased African culture, tracing survivals in religion, music and family across the Americas, which founded the study of the African diaspora as a continuity rather than a rupture.")
w("hurston-mules-men", "Mules and Men", "Zora Neale Hurston", 1935, "1935", "myt fld", "bou", "boas-mind-primitive",
  "Boas sent a black novelist back to the Florida town she grew up in to collect folklore, and the resulting book is both an ethnography and the first sustained argument that being from the place changes what you can be told.")

# ------------------------------------------------------------- systems and structures ----
w("levi-strauss-elementaires", "Les structures elementaires de la parente", "Claude Levi-Strauss", 1949, "1949", "kin xch", "stc", "mauss-essai-don durkheim-formes-anth",
  "Recast the incest prohibition as a positive rule requiring you to give your sisters away, so kinship is a system of exchange between groups, which turned marriage rules into an algebra and moved the centre of the field to Paris.")
w("levi-strauss-tristes", "Tristes tropiques", "Claude Levi-Strauss", 1955, "1955", "fld col", "stc", "levi-strauss-elementaires",
  "A memoir opening with a declaration of hatred for travel, written by a man who knew he was recording peoples being destroyed by the same expansion that carried him to them, and it is the discipline's first honest account of its own melancholy.")
w("levi-strauss-pensee", "La Pensee sauvage", "Claude Levi-Strauss", 1962, "1962", "myt", "stc", "levi-strauss-tristes",
  "Argued that so-called primitive classification is a rigorous science of the concrete rather than a failed version of ours, and introduced bricolage, which removed the last respectable ground for a hierarchy of minds.")
w("levi-strauss-cru", "Le Cru et le cuit", "Claude Levi-Strauss", 1964, "1964", "myt", "stc", "levi-strauss-pensee",
  "Eight hundred South American myths treated as transformations of one another around the cooking of food, which is the fullest demonstration that myth has a logic, and also the point at which readers began to ask what would falsify it.")
w("steward-cultural-ecology", "Theory of Culture Change", "Julian Steward", 1955, "1955", "sub arc", "mat", "boas-mind-primitive",
  "Proposed that the technology used to exploit a particular environment shapes the social forms around it, which is multilinear evolution rather than a single ladder and gave archaeology a mechanism to argue with.")
w("white-evolution-culture", "The Evolution of Culture", "Leslie White", 1959, "1959", "evo sub", "mat", "morgan-ancient-society-anth",
  "Revived evolution as energy captured per capita, which was unfashionable to the point of professional isolation and is the direct ancestor of every later attempt to explain social complexity by energetics.")
w("lee-devore-hunter", "Man the Hunter", "Richard Lee and Irven DeVore", 1968, "1968", "sub evo", "mat", "steward-cultural-ecology",
  "The conference that reported hunter-gatherers working about twenty hours a week with adequate nutrition, which inverted the assumption that foraging was a desperate existence and put the original affluent society into circulation.")
w("sahlins-stone-age", "Stone Age Economics", "Marshall Sahlins", 1972, "1972", "xch sub", "mat", "lee-devore-hunter mauss-essai-don",
  "Argued that foragers are affluent because their wants are few, and that a domestic mode of production systematically underproduces, which is a direct attack on the assumption of scarcity that economics starts from.")
w("douglas-purity", "Purity and Danger", "Mary Douglas", 1966, "1966", "rit myt", "sym", "durkheim-formes-anth levi-strauss-pensee",
  "Dirt is matter out of place, so the pig is unclean because it falls between the categories of the Levitical scheme, which makes pollution rules a defence of a classification rather than a hygiene or a superstition.")
w("turner-forest-symbols", "The Forest of Symbols", "Victor Turner", 1967, "1967", "rit myt", "sym", "van-gennep-rites",
  "Ndembu ritual analysed symbol by symbol as it is used, and the liminal phase of van Gennep's scheme is expanded into communitas, the temporary dissolution of rank that a society needs and cannot tolerate for long.")
w("goodenough-componential", "Componential Analysis and the Study of Meaning", "Ward Goodenough", 1956, "1956", "lng kin", "lin", "sapir-language morgan-consanguinity",
  "Kin terms decomposed into features the way phonemes are, which launched cognitive anthropology and the attempt to write out the rules a member of a culture must know to behave acceptably.")
w("berlin-kay-colour", "Basic Color Terms", "Brent Berlin and Paul Kay", 1969, "1969", "lng myt", "lin", "whorf-language-thought",
  "Twenty languages tested with colour chips showed basic terms appear in a fixed order, which was the strongest evidence against strong linguistic relativity and remains contested on the sampling.")
w("wolf-peasant-wars", "Peasant Wars of the Twentieth Century", "Eric Wolf", 1969, "1969", "pwr col", "mrx", "steward-cultural-ecology",
  "Six revolutions compared to show that the middle peasant with just enough land to lose is the revolutionary actor, written while American anthropologists were being asked to advise on counterinsurgency.")
w("leach-highland-burma", "Political Systems of Highland Burma", "Edmund Leach", 1954, "1954", "pwr kin", "brf", "radcliffe-brown-structure",
  "Kachin communities oscillate over generations between egalitarian and hierarchical forms, which destroys the assumption that a society is a bounded thing in equilibrium and makes the tribe a category the ethnographer imposed.")
w("gluckman-custom-conflict", "Custom and Conflict in Africa", "Max Gluckman", 1955, "1955", "pwr rit", "brf", "evans-pritchard-nuer",
  "Argued that cross-cutting loyalties and even ritual rebellion hold a society together by dividing it along many lines at once, which is functionalism absorbing conflict rather than treating it as breakdown.")
w("barth-swat", "Political Leadership among Swat Pathans", "Fredrik Barth", 1959, "1959", "pwr xch", "brf", "leach-highland-burma",
  "Political structure derived from individuals making choices about whom to follow, which introduced transactional and game-theoretic reasoning and set the terms for methodological individualism in the discipline.")

# ------------------------------------------------------------ meaning and its discontents ----
w("geertz-interpretation", "The Interpretation of Cultures", "Clifford Geertz", 1973, "1973", "myt fld", "sym", "douglas-purity turner-forest-symbols levi-strauss-pensee",
  "Culture is a web of meanings that people themselves have spun, so the job is thick description rather than explanation, which moved anthropology toward the humanities and made the Balinese cockfight the most read essay in the discipline.")
w("barth-ethnic-groups", "Ethnic Groups and Boundaries", "Fredrik Barth", 1969, "1969", "col pwr", "brf", "barth-swat",
  "Ethnicity is maintained by the boundary rather than by the cultural content inside it, so groups persist while everything about them changes, which is the standard finding that every later work on identity restates.")
w("asad-colonial-encounter", "Anthropology and the Colonial Encounter", "Talal Asad", 1973, "1973", "col fld", "pos", "evans-pritchard-nuer levi-strauss-tristes",
  "A collection stating plainly that British social anthropology was practised under a power relation that made the fieldwork possible and shaped what could be asked, which the discipline had treated as background.")
w("said-orientalism-anth", "Orientalism", "Edward Said", 1978, "1978", "col myt", "pos", "asad-colonial-encounter",
  "The scholarly description of the East analysed as an apparatus that produced the object it claimed to study, which forced every discipline that describes other people to examine its own archive.")
w("rosaldo-lamphere-women", "Woman, Culture and Society", "Michelle Rosaldo and Louise Lamphere", 1974, "1974", "bdy kin", "fem", "mead-coming-age",
  "The volume that asked whether female subordination is universal and proposed the domestic and public split to explain it, which is a hypothesis that was refuted by later fieldwork and organised a decade of it.")
w("ortner-female-male", "Is Female to Male as Nature Is to Culture?", "Sherry Ortner", 1974, "1974", "bdy myt", "fem", "rosaldo-lamphere-women levi-strauss-pensee",
  "Argued that women are everywhere symbolically associated with a nature that culture must subordinate, which is a structuralist explanation of a universal that later work showed is not universal.")
w("weiner-women-value", "Women of Value, Men of Renown", "Annette Weiner", 1976, "1976", "xch kin bdy", "fem", "malinowski-argonauts",
  "Returned to Malinowski's Trobriands and found an entire women's exchange of banana leaf bundles that he had not recorded, which is the clearest single demonstration that the ethnographer's sex determined the ethnography.")
w("harris-cows-pigs", "Cows, Pigs, Wars and Witches", "Marvin Harris", 1974, "1974", "sub rit", "mat", "steward-cultural-ecology white-evolution-culture",
  "Sacred cows and pork taboos explained by the calorie and protein economics of the regions that hold them, which is cultural materialism at its most aggressive and its most testable.")
w("rappaport-pigs-ancestors", "Pigs for the Ancestors", "Roy Rappaport", 1968, "1968", "sub rit", "mat", "steward-cultural-ecology",
  "A New Guinea ritual cycle measured in calories and pig populations and presented as a homeostat regulating land, warfare and protein, which is the high point of the attempt to treat culture as an ecological mechanism.")
w("bourdieu-outline-anth", "Esquisse d'une theorie de la pratique", "Pierre Bourdieu", 1972, "1972", "fld pwr", "fra", "levi-strauss-elementaires mauss-essai-don",
  "Built from Kabyle fieldwork, it attacks the structuralist habit of mistaking the observer's map for the actor's practice, and offers habitus and the strategic timing of the gift in its place.")
w("scott-moral-economy", "The Moral Economy of the Peasant", "James Scott", 1976, "1976", "sub pwr", "mrx", "wolf-peasant-wars",
  "Peasants rebel when a change violates a subsistence ethic that guaranteed survival rather than when they are simply poorest, which explains the timing of revolts that immiseration cannot.")
w("taussig-devil", "The Devil and Commodity Fetishism in South America", "Michael Taussig", 1980, "1980", "xch rit", "mrx", "mauss-essai-don scott-moral-economy",
  "Bolivian miners and Colombian cane cutters make devil contracts precisely where wage labour is new, which reads the belief as a moral commentary by people on their own proletarianisation.")
w("fabian-time-other", "Time and the Other", "Johannes Fabian", 1983, "1983", "col fld", "pos", "asad-colonial-encounter said-orientalism-anth",
  "Names the denial of coevalness, the habit of writing about people you just shared a year with as if they lived in an earlier time, which turns the ethnographic present from a convention into an accusation.")
w("wolf-europe-people", "Europe and the People without History", "Eric Wolf", 1982, "1982", "col xch", "mrx", "wolf-peasant-wars taussig-devil",
  "Traces the fur trade, the slave trade and plantation labour to show that the societies anthropologists studied as isolated had been inside a world market for centuries, which removes the pristine village from the discipline.")
w("mintz-sweetness", "Sweetness and Power", "Sidney Mintz", 1985, "1985", "xch sub col", "mrx", "wolf-europe-people",
  "The history of sugar from Caribbean slave plantation to English working-class tea, showing a taste being manufactured to fit a labour regime, which is how a commodity chain becomes an anthropological object.")

# ------------------------------------------------------------------------ after authority ----
w("clifford-marcus-writing", "Writing Culture", "James Clifford and George Marcus", 1986, "1986", "fld col", "pos", "geertz-interpretation fabian-time-other",
  "A seminar volume arguing that ethnographies are constructed texts using rhetorical devices to produce authority, which was received as either an overdue honesty or as the end of the discipline's claim to know anything.")
w("abu-lughod-veiled", "Veiled Sentiments", "Lila Abu-Lughod", 1986, "1986", "bdy lng", "fem", "clifford-marcus-writing rosaldo-lamphere-women",
  "Bedouin women's oral poetry expresses attachments their public conduct denies, which shows honour and modesty as a discourse people move within strategically rather than a code they obey.")
w("scott-weapons-weak", "Weapons of the Weak", "James Scott", 1985, "1985", "pwr sub", "mrx", "scott-moral-economy",
  "Foot dragging, pilfering and slander described as the everyday politics of people who cannot afford open revolt, which is where resistance stops meaning rebellion and starts meaning what actually happens.")
w("appadurai-social-life-things", "The Social Life of Things", "Arjun Appadurai", 1986, "1986", "xch cnt", "pos", "mauss-essai-don mintz-sweetness",
  "Follows objects through the phases in which they are and are not commodities, which gave the discipline a way to study value in a world where the same thing is a gift here and a purchase there.")
w("strathern-gender-gift", "The Gender of the Gift", "Marilyn Strathern", 1988, "1988", "kin xch bdy", "fem", "weiner-women-value mauss-essai-don",
  "Argues that Melanesian persons are composed of relations rather than being individuals who then have relations, so Western categories of gender and of property cannot be carried in unaltered.")
w("scheper-hughes-death", "Death without Weeping", "Nancy Scheper-Hughes", 1992, "1992", "bdy fld", "med", "taussig-devil abu-lughod-veiled",
  "Mothers in a Brazilian shantytown withholding attachment from infants unlikely to live, described as a rational and terrible adaptation, and the book is also an argument that the ethnographer must take a position.")
w("kleinman-illness-narratives", "The Illness Narratives", "Arthur Kleinman", 1988, "1988", "bdy", "med", "geertz-interpretation",
  "A psychiatrist distinguished the disease the doctor treats from the illness the patient lives, which made the patient's account clinical evidence and founded medical anthropology as a practice-facing field.")
w("farmer-infections", "Infections and Inequalities", "Paul Farmer", 1999, "1999", "bdy col cnt", "med", "scheper-hughes-death kleinman-illness-narratives",
  "Traces tuberculosis and HIV in Haiti to structural violence rather than to culture or behaviour, written by a doctor running clinics, and it made the phrase a working category in global health.")
w("ong-spirits-resistance", "Spirits of Resistance and Capitalist Discipline", "Aihwa Ong", 1987, "1987", "cnt bdy pwr", "fem", "taussig-devil scott-weapons-weak",
  "Spirit possession on Malaysian electronics assembly lines read as the idiom in which young village women contest a factory discipline they cannot strike against.")
w("tsing-diamond-queen", "In the Realm of the Diamond Queen", "Anna Tsing", 1993, "1993", "col cnt bdy", "pos", "clifford-marcus-writing wolf-europe-people",
  "Fieldwork in an out-of-the-way Indonesian place shows marginality being produced by the state rather than being a leftover, which is how the periphery gets studied without treating it as untouched.")
w("comaroff-revelation", "Of Revelation and Revolution", "Jean Comaroff and John Comaroff", 1991, "1991", "col rit", "pos", "asad-colonial-encounter wolf-europe-people",
  "Nonconformist missionaries among the Tswana described as a colonisation of consciousness working through clothing, hygiene and the plough, which shows that conquest is mostly conducted in domestic detail.")
w("herzfeld-cultural-intimacy", "Cultural Intimacy", "Michael Herzfeld", 1997, "1997", "cnt pwr", "sym", "geertz-interpretation",
  "The embarrassing things a nation says about itself in private turn out to be what holds it together, which is how a state and its citizens share a rueful self-knowledge that no official account can carry.")
w("gupta-ferguson-place", "Beyond Culture", "Akhil Gupta and James Ferguson", 1992, "1992", "cnt col fld", "pos", "clifford-marcus-writing appadurai-social-life-things",
  "Attacks the assumption that a culture sits in a place, written when refugees, migrants and media made the assumption plainly untenable, and it is the argument that produced multi-sited fieldwork.")
w("appadurai-modernity-large", "Modernity at Large", "Arjun Appadurai", 1996, "1996", "cnt col", "pos", "gupta-ferguson-place appadurai-social-life-things",
  "Globalisation described as five uneven flows of people, media, technology, finance and ideology rather than as homogenisation, with imagination treated as a social practice rather than an escape from one.")
w("ferguson-anti-politics", "The Anti-Politics Machine", "James Ferguson", 1990, "1990", "cnt pwr col", "pos", "scott-weapons-weak",
  "A failed World Bank project in Lesotho analysed to show that development discourse works by rendering a political situation technical, and that the failure still expanded state administration, which was the real effect.")
w("latour-laboratory-life", "Laboratory Life", "Bruno Latour and Steve Woolgar", 1979, "1979", "fld myt cnt", "pos", "geertz-interpretation",
  "Two years observing a Salk Institute lab as if it were a foreign tribe, showing facts being constructed out of instruments, inscriptions and rhetoric, which turned science into a legitimate field site.")
w("martin-woman-body", "The Woman in the Body", "Emily Martin", 1987, "1987", "bdy", "fem", "geertz-interpretation",
  "American medical texts describe menstruation as failed production and the egg as passive, and Martin shows working-class and middle-class women resisting those metaphors differently, which is how a scientific description becomes an ethnographic object.")

# ------------------------------------------------ evolution, bones and material things ----
w("darwin-descent", "The Descent of Man", "Charles Darwin", 1871, "1871", "evo", "bio", "",
  "Darwin finally applied his own theory to his own species and predicted that the earliest human fossils would be found in Africa, which was rejected for sixty years in favour of Asia because of what people wanted to be true.")
w("dubois-pithecanthropus", "Pithecanthropus erectus", "Eugene Dubois", 1894, "1894", "evo arc", "bio", "darwin-descent",
  "A Dutch army surgeon went to Java specifically to dig for the missing link, found a skullcap and a femur, and produced the first fossil hominin discovered by deliberate search rather than by accident.")
w("dart-taung", "Australopithecus africanus", "Raymond Dart", 1925, "1925", "evo", "bio", "darwin-descent",
  "A child's skull from a South African quarry with a small brain and upright posture, which was dismissed for two decades because the Piltdown forgery had convinced everyone the brain came first.")
w("washburn-new-physical", "The New Physical Anthropology", "Sherwood Washburn", 1951, "1951", "evo bdy", "bio", "boas-mind-primitive",
  "Argued that measuring skulls to sort races was a dead end and that the field should study process and adaptation instead, which is the point at which physical anthropology stops serving racial classification.")
w("goodall-chimpanzees", "The Behaviour of Free-living Chimpanzees", "Jane Goodall", 1968, "1968", "evo", "bio", "washburn-new-physical",
  "Reported chimpanzees making and using tools, which forced a redefinition of the human and demonstrated that long habituation in the field yields what caged observation cannot.")
w("johanson-lucy", "Lucy, The Beginnings of Humankind", "Donald Johanson and Maitland Edey", 1981, "1981", "evo", "bio", "dart-taung",
  "Forty percent of one Afar skeleton three million years old, bipedal with an ape-sized brain, which settled that walking upright came first and made the fossil record a public argument.")
w("haraway-primate-visions", "Primate Visions", "Donna Haraway", 1989, "1989", "evo bdy", "fem", "goodall-chimpanzees washburn-new-physical",
  "Shows that each generation of primatology found in monkeys the social arrangement it expected in people, which is a history of a science written as an argument about how origin stories get used.")
w("hrdy-mother-nature", "Mother Nature", "Sarah Blaffer Hrdy", 1999, "1999", "evo kin", "bio", "haraway-primate-visions goodall-chimpanzees",
  "Maternal love reconsidered as a conditional strategy, with infanticide and abandonment as part of the mammalian repertoire, which removed the sentimental default from evolutionary accounts of the family.")
w("childe-man-makes-himself", "Man Makes Himself", "Vere Gordon Childe", 1936, "1936", "arc sub", "arq", "morgan-ancient-society-anth",
  "Named the neolithic and urban revolutions and treated prehistory as a sequence of economic transformations, which gave archaeology a narrative it could argue about rather than a typology of pots.")
w("binford-new-archaeology", "Archaeology as Anthropology", "Lewis Binford", 1962, "1962", "arc fld", "arq", "childe-man-makes-himself steward-cultural-ecology",
  "Demanded that archaeologists test hypotheses about behaviour rather than build culture histories from artefact styles, which is the processual turn and the reason excavation reports started containing statistics.")
w("hodder-reading-past", "Reading the Past", "Ian Hodder", 1986, "1986", "arc myt", "arq", "binford-new-archaeology geertz-interpretation",
  "The reply that material culture is meaningfully constituted and cannot be read off from function alone, which brought interpretation back into archaeology and started a twenty-year methodological argument.")
w("renfrew-archaeology-language", "Archaeology and Language", "Colin Renfrew", 1987, "1987", "arc lng", "arq", "binford-new-archaeology",
  "Proposed that Indo-European spread with farming from Anatolia rather than with horsemen from the steppe, which was the sharpest form of the question ancient DNA later answered against him.")
w("reich-who-we-are", "Who We Are and How We Got Here", "David Reich", 2018, "2018", "evo arc", "bio", "renfrew-archaeology-language",
  "Ancient genomes showing that every population is a mixture of earlier mixtures, which rewrote European and Indian prehistory in a decade and put a laboratory in the middle of arguments archaeologists had been having with pottery.")
w("graeber-wengrow-dawn", "The Dawn of Everything", "David Graeber and David Wengrow", 2021, "2021", "arc pwr", "arq", "childe-man-makes-himself rousseau-inegalite lee-devore-hunter",
  "Argues from recent archaeology that early societies experimented with seasonal hierarchy and deliberate refusal of the state, which attacks the shared premise of both the Hobbesian and Rousseauian origin stories.")
w("scott-against-grain", "Against the Grain", "James Scott", 2017, "2017", "arc pwr sub", "mrx", "scott-weapons-weak childe-man-makes-himself",
  "The early state described as a machine for concentrating grain because grain can be counted and taxed, with walls that kept people in, which makes barbarians look like people who opted out.")

# ---------------------------------------------------------------------------- present ----
w("viveiros-perspectivism", "Cosmological Deixis and Amerindian Perspectivism", "Eduardo Viveiros de Castro", 1998, "1998", "myt rit", "stc", "levi-strauss-cru",
  "Amazonian thought treated as holding one culture and many natures, the inverse of the modern settlement, which is the paper that turned the ontological turn from a slogan into an argument with content.")
w("descola-par-dela", "Par-dela nature et culture", "Philippe Descola", 2005, "2005", "myt sub", "stc", "viveiros-perspectivism levi-strauss-pensee",
  "Four ways of drawing the line between self and world, animism, totemism, analogism and naturalism, with the modern nature and culture split as one option among four rather than the ground everyone stands on.")
w("kohn-forests-think", "How Forests Think", "Eduardo Kohn", 2013, "2013", "myt sub", "stc", "descola-par-dela viveiros-perspectivism",
  "Runa fieldwork used to argue that representation is not a human monopoly and that an ethnography can include what is beyond the human, which is either the frontier of the discipline or a category error.")
w("tsing-mushroom", "The Mushroom at the End of the World", "Anna Tsing", 2015, "2015", "cnt xch sub", "pos", "tsing-diamond-queen appadurai-social-life-things",
  "Follows matsutake from Oregon forests to Tokyo markets through pickers who are refugees and veterans, which is a supply chain ethnography and an argument about what living in ruined landscapes requires.")
w("boellstorff-second-life", "Coming of Age in Second Life", "Tom Boellstorff", 2008, "2008", "cnt fld", "pos", "gupta-ferguson-place mead-coming-age",
  "Two years of fieldwork conducted entirely inside a virtual world using only its own methods, which tests whether the discipline's techniques survive when the field site has no physical location.")
w("miller-tales-facebook", "Tales from Facebook", "Daniel Miller", 2011, "2011", "cnt", "pos", "boellstorff-second-life",
  "Trinidadian use of one platform shows that the same software produces different institutions depending on what a place already does with visibility and gossip, which is the standing correction to talking about the internet as one thing.")
w("bourgois-righteous-dopefiend", "Righteous Dopefiend", "Philippe Bourgois and Jeff Schonberg", 2009, "2009", "bdy cnt fld", "med", "scheper-hughes-death",
  "Twelve years with homeless heroin injectors in San Francisco, with photographs, arguing that the abscesses and the withdrawal are produced by policing and clinic rules as much as by the drug.")
w("biehl-vita", "Vita", "Joao Biehl", 2005, "2005", "bdy cnt", "med", "scheper-hughes-death farmer-infections",
  "One woman abandoned in a Brazilian zone of social abandonment, followed for years until her untreated genetic disease was identified, which shows how a person is made to disappear by families, clinics and the state acting reasonably.")
w("stevenson-life-beside", "Life Beside Itself", "Lisa Stevenson", 2014, "2014", "bdy col cnt", "ind", "biehl-vita fabian-time-other",
  "Inuit tuberculosis evacuation and the later suicide epidemic examined through the bureaucratic care that keeps people alive without regard to who they are, which is a critique of care rather than of neglect.")
w("simpson-mohawk", "Mohawk Interruptus", "Audra Simpson", 2014, "2014", "col pwr", "ind", "asad-colonial-encounter tsing-diamond-queen",
  "A Kahnawake scholar writes about refusal, both her people's refusal of Canadian citizenship and her own refusal to disclose everything to the discipline, which puts a limit on ethnographic knowledge as a political position.")
w("tuhiwai-smith-decolonizing", "Decolonizing Methodologies", "Linda Tuhiwai Smith", 1999, "1999", "col fld", "ind", "said-orientalism-anth asad-colonial-encounter",
  "A Maori scholar sets out research protocols from the position of the researched, on the argument that research is one of the dirtiest words in the indigenous vocabulary, and it reorganised ethics review across the Pacific.")
w("todd-indigenous-ontology", "An Indigenous Feminist's Take on the Ontological Turn", "Zoe Todd", 2016, "2016", "col myt", "ind", "descola-par-dela tuhiwai-smith-decolonizing",
  "Points out that European theorists rediscovering that animals have perspectives are restating what indigenous thinkers say without citing them, which is a claim about citation as a form of extraction.")
w("nading-mosquito", "Mosquito Trails", "Alex Nading", 2014, "2014", "bdy sub cnt", "med", "farmer-infections",
  "Dengue control in Nicaragua where health workers and householders live in the same entanglement with mosquitoes, which shows public health as a negotiated practice rather than an intervention delivered to a population.")
w("ho-liquidated", "Liquidated", "Karen Ho", 2009, "2009", "cnt xch", "pos", "latour-laboratory-life",
  "Fieldwork among Wall Street bankers showing that their own job insecurity is what they export as shareholder value, which is an ethnography of a group that is usually the explanation rather than the subject.")
w("zaloom-out-of-pits", "Out of the Pits", "Caitlin Zaloom", 2006, "2006", "cnt xch", "pos", "latour-laboratory-life",
  "Traders in Chicago and London as the trading floor became a screen, showing a technical change remaking what counts as skill and nerve in a body trained for the pit.")
w("rabinow-making-pcr", "Making PCR", "Paul Rabinow", 1996, "1996", "cnt fld", "pos", "latour-laboratory-life",
  "The invention of a laboratory technique told as an ethnography of a company, which is where anthropology of science becomes anthropology of biotechnology as an industry.")
w("hayden-when-nature", "When Nature Goes Public", "Cori Hayden", 2003, "2003", "cnt col sub", "pos", "rabinow-making-pcr appadurai-social-life-things",
  "Bioprospecting in Mexico examined to show how a plant with local uses is turned into a sample with an owner, and how benefit sharing agreements decide who counts as a community.")
w("ferguson-give-man-fish", "Give a Man a Fish", "James Ferguson", 2015, "2015", "cnt pwr xch", "pos", "ferguson-anti-politics",
  "Southern African cash transfer programmes examined as a distributive politics for economies that do not need most people's labour, which is a serious argument for the basic income made from fieldwork rather than from theory.")
w("mbembe-necropolitics", "Necropolitique", "Achille Mbembe", 2003, "2003", "col pwr", "pos", "fanon-anth said-orientalism-anth",
  "Argues that sovereignty in the colony and its successors is exercised as the power to expose populations to death, which extends the analysis of power past discipline into the administration of who may live.")
w("fanon-anth", "Peau noire, masques blancs", "Frantz Fanon", 1952, "1952", "col bdy", "pos", "",
  "A Martinican psychiatrist in France describing what the colonial gaze does to a person's relation to his own body, which is the clinical case for treating racism as a psychic structure rather than an opinion.")
w("malinowski-diary", "A Diary in the Strict Sense of the Term", "Bronislaw Malinowski", 1967, "posthumous, 1914 to 1918", "fld col", "brf", "malinowski-argonauts",
  "The field diary his widow published, full of boredom, lust and contempt for the people he was describing, which destroyed the image of the empathetic fieldworker and forced the discipline to think about what the monograph leaves out.")

SCALE = [
    (-450, 1850, 0.09),
    (1850, 1900, 5.00),
    (1900, 1945, 12.0),
    (1945, 1965, 20.0),
    (1965, 1985, 24.0),
    (1985, 2005, 26.0),
    (2005, 2030, 26.0),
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
            "title": "The Map of Anthropology",
            "gutter": "kind of question",
            "lede": ("The attempt to describe other human beings as they live, and the reckoning with "
                     "the conditions that made the attempt possible. Time runs left to right, one lane "
                     "per kind of question, and an arrow means the later work read the earlier one. The "
                     "line each entry carries is the condition in the world that made it appear when it did."),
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
