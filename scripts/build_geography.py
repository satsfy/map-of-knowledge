#!/usr/bin/env python3
"""Builds frontend/data/geography.json, the chronological map of geography and
demography.

Every row is a document produced by the attempt to describe where things are
and how many people there are. Measurements of the earth, itineraries, atlases,
regional monographs, spatial models, life tables, censuses, epidemiological
maps, climate reconstructions and the political ecology that asks who the
description serves.

Time runs left to right, one lane per kind of question, edges pointing from a
work to the works it drew on. Each row carries a `why`: the condition in the
world that made that document appear when it did.

Run:  python3 scripts/build_geography.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "frontend" / "data" / "geography.json"

FIELDS = [
    ("car", "Cartography & Survey",     "putting the earth on a sheet, and the lies that requires"),
    ("exp", "Exploration & Description", "the report from somewhere the writer went"),
    ("phg", "Physical Geography",       "the earth as a system that made the ground"),
    ("clm", "Climate & Environment",    "the atmosphere, and what has been done to it"),
    ("reg", "Region & Place",           "why one part of the world is not another"),
    ("spa", "Spatial Analysis",         "distance and location as variables"),
    ("gpo", "Geopolitics & Territory",  "the map as an instrument of rule"),
    ("stl", "Settlement & Urban",       "where people put themselves, and how densely"),
    ("mig", "Migration & Mobility",     "movement as a demographic force"),
    ("pop", "Population & Fertility",   "how many there will be, and why"),
    ("mrt", "Mortality & Health",       "who dies, of what, and where"),
    ("gis", "Data & Geospatial",        "the machinery that made location computable"),
    ("pec", "Political Ecology",        "who the description serves"),
]

TRADITIONS = {
    "anc": "Ancient & Classical",
    "isl": "Islamic",
    "chn": "Chinese",
    "sai": "Age of Sail",
    "enl": "Enlightenment & Humboldtian",
    "det": "Environmental Determinism",
    "vid": "French Regional",
    "qnt": "Quantitative Revolution",
    "mrx": "Radical & Marxist",
    "fem": "Feminist & Cultural",
    "dem": "Demography",
    "epi": "Epidemiology & Health",
    "clis": "Climate Science",
    "cmp": "Geospatial & Computational",
    "pos": "Postcolonial & Political Ecology",
}

ERAS = [
    ("measure", "Measuring the Earth", -600, 800,
     "A few Greeks establish that the earth is a sphere, measure it to within a few percent, and invent latitude, longitude and the map projection. Rome and Han China build itineraries and registers instead, because an empire needs to know how far the next post station is and how many households owe tax, not what shape the planet is."),
    ("itiner", "Itineraries and Qiblas", 800, 1450,
     "Islamic geography inherits Ptolemy, corrects him with travellers' reports and the practical need to face Mecca from anywhere, and produces the best world descriptions in existence. Chinese and European cartography stay local and administrative, and the portolan chart appears because pilots need coastlines and bearings rather than a globe."),
    ("sail", "The Age of Sail", 1450, 1750,
     "Ocean voyages make longitude a state problem worth a prize, and the flood of new coastlines forces a new kind of map. Projections are invented for navigation rather than for looking at, the atlas becomes a commercial product, and the first bills of mortality show that a population has regularities."),
    ("empire", "Measurement and Empire", 1750, 1870,
     "Triangulation surveys cover whole subcontinents, expeditions bring back systematic instrument readings instead of anecdotes, and geography becomes the science of how the physical and the human parts of a place fit together. The census becomes universal, and statistics of death get mapped for the first time."),
    ("determ", "Determinism and Region", 1870, 1945,
     "Geography enters the university with imperial patronage, and its first big theory is that climate and terrain determine a people's character, which serves the empire that funded it. The French answer with the region as a slowly made human artefact, and geopolitics arrives as advice to states about how to win."),
    ("quant", "The Quantitative Revolution", 1945, 1970,
     "Location theory, gravity models and statistics replace regional description, on the argument that geography needs laws rather than an inventory. At the same time the demographic transition is stated as a model and the world discovers its population is growing faster than it ever has."),
    ("radical", "The Radical Turn", 1970, 1995,
     "The spatial science is attacked for describing patterns produced by capital as though they were natural, and geography acquires a political economy, a feminism and a scepticism about the map. Environmental limits, famine and deforestation become the subject, and the answer usually turns out to be about entitlement rather than about nature."),
    ("georef", "The Georeferenced World", 1995, 2030,
     "Satellites, receivers in every pocket and cheap computation make location a continuous data stream, so the discipline's old scarcity of data becomes an excess of it. Climate attribution matures into a science that names causes, and population projection turns from explosion to ageing and decline."),
]

W = []
def w(i, t, a, y, d, f, tr, inf, why):
    W.append(dict(i=i, t=t, a=a, y=y, d=d, f=f.split(), tr=tr,
                  inf=inf.split() if inf else [], why=why))


# -------------------------------------------------------------- measuring the earth ----
w("anaximander-map", "The world map", "Anaximander", -560, "c. 560 BC", "car exp", "anc", "",
  "A Milesian in a city whose living came from colonising the Black Sea drew the first Greek map of the inhabited world, which is what happens when a trading city needs to think about where its ships go as one picture.")
w("herodotus-geography", "The Histories, the geographical books", "Herodotus", -430, "c. 430 BC", "exp reg", "anc", "anaximander-map",
  "Descriptions of Egypt, Scythia and Libya gathered on the road, with the observation that Egypt is the gift of the river, which is the first attempt to explain a people by the ground they live on.")
w("eratosthenes-measurement", "On the Measurement of the Earth", "Eratosthenes", -240, "c. 240 BC", "car phg", "anc", "anaximander-map",
  "The librarian at Alexandria compared shadow lengths at two Egyptian towns on the same day and got the circumference of the planet to within a few percent, using nothing but a well, a stick and the assumption of a sphere.")
w("strabo-geographica", "Geographica", "Strabo", 20, "c. AD 20", "reg exp gpo", "anc", "herodotus-geography eratosthenes-measurement",
  "Seventeen books describing the known world written explicitly for Roman administrators and generals, which is the point where geography becomes a service to an empire that needs to govern what it has taken.")
w("ptolemy-geographia", "Geographia", "Claudius Ptolemy", 150, "c. 150", "car spa", "anc", "eratosthenes-measurement",
  "A gazetteer of eight thousand places with coordinates plus instructions for projecting a sphere onto a plane, which is the mathematical apparatus of cartography and it was lost to Europe for a thousand years and preserved in Arabic.")
w("pliny-naturalis", "Naturalis Historia", "Pliny the Elder", 77, "77", "exp phg", "anc", "strabo-geographica",
  "An encyclopaedia compiled from two thousand volumes by an admiral who then died investigating Vesuvius, and it transmitted a great deal of accurate description and a great deal of nonsense to Europe as a single package.")
w("peutinger-table", "Tabula Peutingeriana", "Roman surveyors", 400, "c. 400, copy of earlier", "car gpo", "anc", "strabo-geographica",
  "A road map stretched into a strip because what a traveller on the imperial post needs is the sequence of stations and the distance between them, not the shape of the coast.")
w("shui-jing-zhu", "Shui Jing Zhu", "Li Daoyuan", 520, "c. 520", "phg reg", "chn", "",
  "A commentary on the waterways classic that describes over a thousand rivers with their towns and antiquities, produced by an administration for which controlling water was the central problem of government.")

# ------------------------------------------------------------- itineraries and qiblas ----
w("khwarizmi-surat", "Kitab Surat al-Ard", "Muhammad ibn Musa al-Khwarizmi", 833, "c. 833", "car", "isl", "ptolemy-geographia",
  "Ptolemy's coordinates corrected under a caliph who had commissioned a fresh measurement of a degree of latitude, which is the first state-funded geodetic survey since antiquity.")
w("ibn-khordadbeh-masalik", "Kitab al-Masalik wa-l-Mamalik", "Ibn Khordadbeh", 870, "c. 870", "exp gpo", "isl", "",
  "The postmaster of the caliphate wrote down the routes, the stages and the taxes of every province, which is the administrative genre that Islamic geography grew out of and it reaches as far as descriptions of China.")
w("muqaddasi-ahsan", "Ahsan al-Taqasim", "al-Muqaddasi", 985, "985", "reg exp", "isl", "ibn-khordadbeh-masalik",
  "Twenty years of travel produced a regional description of the Muslim world organised by what a place is actually like, its water, its dialects, its markets, written by a man who insisted on going himself.")
w("biruni-india", "Tahqiq ma li-l-Hind", "Abu Rayhan al-Biruni", 1030, "1030", "reg exp", "isl", "khwarizmi-surat",
  "Attached to Mahmud's campaigns, Biruni learned Sanskrit and described Indian science and religion accurately enough to state where it was right, which is a standard of description that nothing in Europe approached for centuries.")
w("idrisi-nuzhat", "Nuzhat al-Mushtaq", "Muhammad al-Idrisi", 1154, "1154", "car reg", "isl", "muqaddasi-ahsan ptolemy-geographia",
  "Fifteen years of interviewing travellers at the Norman court in Palermo produced a world map and gazetteer for a Christian king, which is the best cartography of the century and a product of a place where three cultures overlapped.")
w("ibn-battuta-rihla", "Rihla", "Ibn Battuta", 1355, "1355", "exp", "isl", "muqaddasi-ahsan",
  "Thirty years of travel from Morocco to China dictated to a court scribe, which describes an Islamic world connected enough that a jurist could find employment at every stop, and that connectivity is the finding.")
w("marco-polo-geo", "Il Milione", "Marco Polo", 1300, "c. 1300", "exp gpo", "sai", "",
  "A merchant's account of Yuan China that Europeans mostly disbelieved, and Columbus annotated his copy heavily, which is how an inaccurate estimate of Asia's eastern extent produced an accidental continent.")
w("catalan-atlas", "The Catalan Atlas", "Abraham Cresques", 1375, "1375", "car exp", "sai", "idrisi-nuzhat",
  "A Majorcan Jewish workshop combined portolan coastlines with the Saharan gold routes and Mansa Musa holding a nugget, which is what a chart looks like when it is made for merchants rather than for theologians.")
w("ibn-khaldun-geo", "The Muqaddimah, on climate and settlement", "Ibn Khaldun", 1377, "1377", "reg stl", "isl", "muqaddasi-ahsan",
  "Argued that the temperate zones produce settled civilisation and the arid ones produce the tribes that periodically conquer it, which is environmental explanation used to build a cycle rather than a hierarchy.")
w("zheng-he-charts", "The Mao Kun map", "compilers of Zheng He's voyages", 1430, "c. 1430", "car exp", "chn", "",
  "A strip chart of the route from Nanjing to east Africa with compass bearings and star altitudes, made by a fleet far larger than anything Europe had, and the voyages were then cancelled by an administration that saw no return in them.")

# ---------------------------------------------------------------------- the age of sail ----
w("waldseemuller-map", "Universalis Cosmographia", "Martin Waldseemuller", 1507, "1507", "car exp", "sai", "ptolemy-geographia marco-polo-geo",
  "The first map to show the new lands as a separate continent and to label it America after the man who said it was new, which is a naming decision made by a printer in Lorraine that nobody could undo.")
w("mercator-projection", "Nova et Aucta Orbis Terrae Descriptio", "Gerardus Mercator", 1569, "1569", "car spa", "sai", "ptolemy-geographia",
  "A projection that distorts area enormously in order to make a line of constant bearing a straight line, which is exactly what a pilot needs and is why the world's standard image of itself was designed for navigation.")
w("ortelius-theatrum", "Theatrum Orbis Terrarum", "Abraham Ortelius", 1570, "1570", "car", "sai", "mercator-projection",
  "The first atlas, uniform sheets bound in one volume with the sources credited, which turned maps from commissioned objects into a product a merchant could buy off a shelf in Antwerp.")
w("varenius-geographia", "Geographia Generalis", "Bernhardus Varenius", 1650, "1650", "phg reg", "sai", "ortelius-theatrum",
  "Split the subject into general laws of the earth and particular description of places, which is the distinction the discipline has been arguing about ever since, and Newton edited the Cambridge edition.")
w("graunt-bills-geo", "Natural and Political Observations upon the Bills of Mortality", "John Graunt", 1662, "1662", "mrt pop", "dem", "",
  "Parish plague counts turned into the first life table and the first estimate of a city's population from records kept for another purpose, which is the founding act of demography.")
w("halley-breslau", "An Estimate of the Degrees of the Mortality of Mankind", "Edmond Halley", 1693, "1693", "mrt pop", "dem", "graunt-bills-geo",
  "Breslau kept better registers than London, so Halley could build a proper life table and price an annuity from it, which is where mortality statistics and the insurance industry meet.")
w("harrison-longitude", "The marine chronometer", "John Harrison", 1761, "1761 sea trial", "car", "sai", "mercator-projection",
  "A Yorkshire carpenter solved longitude by building a clock that kept time at sea, against an establishment that expected the answer to come from astronomy, and the prize was paid grudgingly and late.")
w("cassini-carte", "Carte de France", "Cesar-Francois Cassini and successors", 1789, "1744 to 1789", "car gpo", "enl", "harrison-longitude",
  "Four generations triangulated an entire kingdom at one scale, which produced the first accurate national map anywhere and the model every state copied, because you cannot tax or conscript what you cannot locate.")

# --------------------------------------------------------------- measurement and empire ----
w("malthus-essay-geo", "An Essay on the Principle of Population", "Thomas Robert Malthus", 1798, "1798", "pop", "dem", "halley-breslau",
  "The claim that population grows geometrically and food arithmetically, which is empirically wrong for the two centuries since and is the argument every subsequent population debate is conducted inside.")
w("humboldt-kosmos", "Kosmos", "Alexander von Humboldt", 1845, "1845", "phg clm reg", "enl", "varenius-geographia",
  "Five years in the Americas taking instrument readings everywhere he went produced isotherms, vegetation zones by altitude and the argument that nature is a connected whole, which is the founding vision of physical geography.")
w("humboldt-personal-narrative", "Relation historique du voyage aux regions equinoxiales", "Alexander von Humboldt", 1814, "1814", "exp clm", "enl", "",
  "The travel account that made Darwin want to go to sea, and it also contains the first recorded observation that clearing forest around a lake changes the local water balance.")
w("ritter-erdkunde", "Die Erdkunde im Verhaeltnis zur Natur und zur Geschichte des Menschen", "Carl Ritter", 1817, "1817", "reg gpo", "enl", "humboldt-personal-narrative",
  "Argued that each region is a stage designed for the people on it, which is teleology rather than science and made Ritter the first professor of geography in Germany and shaped the discipline's early institutional form.")
w("quetelet-physique-sociale", "Sur l'homme", "Adolphe Quetelet", 1835, "1835", "pop mrt", "dem", "graunt-bills-geo",
  "Found that marriages, crimes and deaths recur in near constant numbers, which established that a population has statistical properties independent of the individuals composing it.")
w("snow-cholera", "On the Mode of Communication of Cholera", "John Snow", 1855, "1855", "mrt gis", "epi", "quetelet-physique-sociale",
  "A physician plotted deaths around a Soho pump and used the accident of two water companies serving the same streets as a natural experiment, which is epidemiology and thematic mapping arriving in the same argument.")
w("great-trigonometrical", "Account of the Great Trigonometrical Survey of India", "George Everest and successors", 1870, "1802 to 1870", "car gpo", "enl", "cassini-carte",
  "Seventy years of triangulation across a subcontinent, costing more lives than most colonial wars, undertaken because a company that had become a government needed to know exactly what it was administering.")
w("marsh-man-nature", "Man and Nature", "George Perkins Marsh", 1864, "1864", "clm pec", "enl", "humboldt-kosmos",
  "An American diplomat who had watched Vermont hillsides erode and Mediterranean deforestation argued that human action is a geological agent, which is the first sustained statement of environmental damage as a general process.")
w("ravenstein-migration", "The Laws of Migration", "Ernst Georg Ravenstein", 1885, "1885", "mig spa", "dem", "quetelet-physique-sociale",
  "Census birthplace data yielded regularities, that most moves are short, that each current produces a counter-current, and that women move more within a country, which is the first statistical model of population movement.")

# ------------------------------------------------------------- determinism and region ----
w("ratzel-anthropogeographie", "Anthropogeographie", "Friedrich Ratzel", 1882, "1882", "gpo reg", "det", "ritter-erdkunde",
  "A zoologist turned geographer treated the state as an organism needing living space, which supplied a vocabulary that German expansion used forty years later and discredited the whole determinist programme with it.")
w("davis-cycle-erosion", "The Geographical Cycle", "William Morris Davis", 1899, "1899", "phg", "det", "humboldt-kosmos",
  "Landscapes described as passing through youth, maturity and old age toward a peneplain, which is an elegant scheme built on almost no measurement and it organised American physical geography for fifty years.")
w("semple-influences", "Influences of Geographic Environment", "Ellen Churchill Semple", 1911, "1911", "reg gpo", "det", "ratzel-anthropogeographie",
  "Ratzel translated for America with the determinism sharpened, arguing mountain peoples are conservative and coastal peoples enterprising, which is the high point of the claim and the reason the next generation had to demolish it.")
w("vidal-tableau", "Tableau de la geographie de la France", "Paul Vidal de la Blache", 1903, "1903", "reg stl", "vid", "ritter-erdkunde",
  "Answered determinism with genres de vie, ways of living slowly worked out by a population in a place, which makes the region a human artefact rather than a container and set French geography apart for sixty years.")
w("mackinder-pivot", "The Geographical Pivot of History", "Halford Mackinder", 1904, "1904", "gpo", "det", "ratzel-anthropogeographie",
  "Argued that railways had made the Eurasian interior defensible against sea power for the first time since the steppe nomads, and that whoever holds it commands the world, which is the paper every subsequent grand strategy argues with.")
w("penck-brueckner-eiszeiten", "Die Alpen im Eiszeitalter", "Albrecht Penck and Eduard Brueckner", 1909, "1909", "phg clm", "clis", "davis-cycle-erosion",
  "Alpine gravel terraces read as four separate glaciations, which established that the ice ages were repeated events and gave Quaternary science its first chronology.")
w("wegener-kontinente", "Die Entstehung der Kontinente und Ozeane", "Alfred Wegener", 1915, "1915", "phg", "clis", "",
  "A meteorologist assembled fossil, glacial and coastline evidence that the continents had moved, was rejected for fifty years for having no mechanism, and was vindicated when the sea floor was surveyed.")
w("sauer-morphology", "The Morphology of Landscape", "Carl Sauer", 1925, "1925", "reg pec", "vid", "vidal-tableau semple-influences",
  "Attacked determinism directly and defined the cultural landscape as nature worked on by a culture over time, which founded American cultural geography and sent its students into fieldwork in Mexico rather than into theory.")
w("christaller-zentrale-orte", "Die zentralen Orte in Sueddeutschland", "Walter Christaller", 1933, "1933", "stl spa", "qnt", "vidal-tableau",
  "Settlements arranged in a hexagonal hierarchy by the range of the services they provide, derived rather than described, which is the first deductive spatial theory and it was picked up by Nazi planners for the occupied east.")
w("weber-industrial-location", "Ueber den Standort der Industrien", "Alfred Weber", 1909, "1909", "spa stl", "qnt", "",
  "Where a factory goes derived from transport cost, labour cost and agglomeration, which is the location triangle and the point at which geography acquires an optimisation problem.")
w("thompson-growth-form", "The Population Problem", "Warren Thompson", 1929, "1929", "pop", "dem", "malthus-essay-geo",
  "Grouped countries by whether their birth and death rates were both high, both falling or both low, which is the demographic transition observed before it was named and long before it was explained.")
w("notestein-transition", "Population, The Long View", "Frank Notestein", 1945, "1945", "pop mig", "dem", "thompson-growth-form",
  "Stated the transition as a model in which mortality falls first and fertility follows after a lag, which is the framework behind every population projection made since and the source of the growth everyone panicked about.")
w("bowman-new-world", "The New World, Problems in Political Geography", "Isiah Bowman", 1921, "1921", "gpo reg", "det", "mackinder-pivot",
  "Written by the chief territorial adviser at Versailles, it is a geographer's account of the borders he had just helped draw, which is as close as the discipline gets to a confession of what it is for.")
w("haushofer-geopolitik", "Bausteine zur Geopolitik", "Karl Haushofer", 1928, "1928", "gpo", "det", "mackinder-pivot ratzel-anthropogeographie",
  "Mackinder and Ratzel turned into advice for a revisionist Germany about living space and continental blocs, which is why the word geopolitics was unusable in English-language scholarship for forty years.")
w("hartshorne-nature", "The Nature of Geography", "Richard Hartshorne", 1939, "1939", "reg", "vid", "sauer-morphology vidal-tableau",
  "A six-hundred-page argument that geography is the study of areal differentiation and should not seek laws, which was the discipline's official self-description and the exact target the next generation attacked.")

# ------------------------------------------------------------ the quantitative revolution ----
w("schaefer-exceptionalism", "Exceptionalism in Geography", "Fred Schaefer", 1953, "1953", "spa reg", "qnt", "hartshorne-nature",
  "A refugee economist attacked Hartshorne's claim that geography is unique among sciences in not seeking laws, and the article was published after his death and started the quantitative revolution as an argument about method.")
w("zipf-least-effort", "Human Behavior and the Principle of Least Effort", "George Kingsley Zipf", 1949, "1949", "spa stl mig", "qnt", "ravenstein-migration",
  "City sizes and trip distances follow the same rank-size and inverse-distance regularities, which supplied the gravity model that transport and migration analysis still runs on.")
w("hagerstrand-innovation", "Innovation Diffusion as a Spatial Process", "Torsten Hagerstrand", 1953, "1953", "spa", "qnt", "zipf-least-effort",
  "Swedish farm subsidies spreading through a network of contacts, simulated on a grid with a Monte Carlo method, which is the first computational model in geography and the ancestor of every diffusion study since.")
w("bunge-theoretical", "Theoretical Geography", "William Bunge", 1962, "1962", "spa", "qnt", "schaefer-exceptionalism christaller-zentrale-orte",
  "The manifesto that geometry is the language of geography, written by a man who was later fired and went on to map infant deaths and child accidents street by street in Detroit.")
w("haggett-locational", "Locational Analysis in Human Geography", "Peter Haggett", 1965, "1965", "spa stl", "qnt", "bunge-theoretical christaller-zentrale-orte",
  "The textbook that made the quantitative programme teachable by organising all of human geography into movement, network, node, hierarchy and surface, which is how a revolution becomes a syllabus.")
w("berry-central-place", "Geography of Market Centers and Retail Distribution", "Brian Berry", 1967, "1967", "stl spa", "qnt", "christaller-zentrale-orte haggett-locational",
  "Christaller's hexagons tested against American retail data with factor analysis, which is the moment the deductive theory meets a computer and survives in modified form.")
w("chorley-kennedy-systems", "Physical Geography, A Systems Approach", "Richard Chorley and Barbara Kennedy", 1971, "1971", "phg spa", "qnt", "davis-cycle-erosion",
  "Landforms treated as open systems with flows of energy and matter rather than as stages in a life cycle, which is what finally replaced Davis and put measurement at the centre of physical geography.")
w("coale-hoover", "Population Growth and Economic Development in Low-Income Countries", "Ansley Coale and Edgar Hoover", 1958, "1958", "pop", "dem", "notestein-transition",
  "Modelled Indian growth to argue that a young dependent population absorbs the savings that would otherwise be invested, which is the analysis that justified family planning programmes across the developing world.")
w("keyfitz-mathematical", "Introduction to the Mathematics of Population", "Nathan Keyfitz", 1968, "1968", "pop mrt", "dem", "halley-breslau notestein-transition",
  "Formalised the projection machinery, showing among other things that a population keeps growing for decades after fertility reaches replacement, which is momentum and is the least intuitive fact in the subject.")
w("ehrlich-population-bomb", "The Population Bomb", "Paul Ehrlich", 1968, "1968", "pop pec", "dem", "malthus-essay-geo coale-hoover",
  "Predicted hundreds of millions of famine deaths in the 1970s, which did not happen because of yields nobody had modelled, and the book moved policy in India and China more than any demographic paper did.")
w("meadows-limits-geo", "The Limits to Growth", "Donella Meadows and others", 1972, "1972", "pec clm pop", "clis", "ehrlich-population-bomb marsh-man-nature",
  "A world model of population, capital, food and pollution run to overshoot, attacked for having no prices in it, and its standard run has tracked observed data more closely than its critics expected.")

# ------------------------------------------------------------------------ the radical turn ----
w("harvey-explanation", "Explanation in Geography", "David Harvey", 1969, "1969", "spa", "qnt", "haggett-locational",
  "The definitive statement of geography as a hypothesis-testing science, published four years before its author repudiated it, which makes the pair the clearest recorded change of mind in the discipline.")
w("harvey-social-justice", "Social Justice and the City", "David Harvey", 1973, "1973", "pec stl", "mrx", "harvey-explanation",
  "Argued that spatial patterns are produced by the circulation of capital and that describing them without saying so is an ideological act, which is where geography acquires a political economy.")
w("harvey-limits-capital", "The Limits to Capital", "David Harvey", 1982, "1982", "pec stl", "mrx", "harvey-social-justice",
  "Marx's crisis theory given a geography, with capital switching into the built environment to postpone a crisis and thereby producing the next one somewhere else, which explains booms in property as a symptom.")
w("smith-uneven-development", "Uneven Development", "Neil Smith", 1984, "1984", "pec stl", "mrx", "harvey-limits-capital",
  "Argues that capital produces spatial unevenness deliberately, seesawing between places, with the rent gap as the mechanism that makes gentrification predictable rather than a matter of taste.")
w("massey-spatial-divisions", "Spatial Divisions of Labour", "Doreen Massey", 1984, "1984", "pec reg", "fem", "harvey-social-justice",
  "Regions understood as layers of successive investment rounds laid over one another, which explains why the same place can be industrial, then abandoned, then a call centre, and why women's work is where it is.")
w("sen-poverty-famines-geo", "Poverty and Famines", "Amartya Sen", 1981, "1981", "pec mrt", "pos", "",
  "Famines occurring with adequate food in the country, because entitlements collapsed for particular groups, which moves the subject from carrying capacity to who can command what and destroys the neo-Malthusian reading.")
w("blaikie-political-economy-erosion", "The Political Economy of Soil Erosion", "Piers Blaikie", 1985, "1985", "pec phg", "pos", "sen-poverty-famines-geo marsh-man-nature",
  "Erosion in developing countries traced to the pressure on smallholders pushed onto marginal land rather than to their ignorance, which is the founding text of political ecology and it names the blame that development projects assign.")
w("hecht-cockburn-forest", "The Fate of the Forest", "Susanna Hecht and Alexander Cockburn", 1989, "1989", "pec clm", "pos", "blaikie-political-economy-erosion",
  "Amazon deforestation traced to cattle subsidies, land speculation and titling rules rather than to poor farmers, written alongside the rubber tappers' movement that made the argument politically live.")
w("cronon-natures-metropolis", "Nature's Metropolis", "William Cronon", 1991, "1991", "stl pec reg", "pos", "sauer-morphology",
  "Chicago and its hinterland described as one system in which grain elevators, futures contracts and railways turned particular wheat into a fungible grade, which is how a commodity market rewrites a landscape.")
w("harley-deconstructing", "Deconstructing the Map", "John Brian Harley", 1989, "1989", "car pec", "pos", "",
  "A cartographic historian argued that maps are rhetorical documents whose silences and hierarchies serve power, which turned the map from a neutral tool into an object of criticism.")
w("rose-feminism-geography", "Feminism and Geography", "Gillian Rose", 1993, "1993", "pec reg", "fem", "massey-spatial-divisions harley-deconstructing",
  "Argues the discipline's fieldwork and its ideal of mastering a landscape by looking at it are structured by a masculine position, which is a claim about how a subject was constituted rather than about who is hired.")
w("hagerstrand-time-geography", "What about People in Regional Science?", "Torsten Hagerstrand", 1970, "1970", "mig spa", "qnt", "hagerstrand-innovation",
  "Individual paths through space and time drawn as trajectories constrained by where a body must be and when, which is the framework behind current mobility and activity research.")
w("tuan-topophilia", "Topophilia", "Yi-Fu Tuan", 1974, "1974", "reg", "fem", "sauer-morphology",
  "The attachment people form to places treated as a subject with its own evidence, which opened humanistic geography as an alternative to both the spatial science and the political economy.")
w("relph-placelessness", "Place and Placelessness", "Edward Relph", 1976, "1976", "reg stl", "fem", "tuan-topophilia",
  "Argues that mass-produced landscapes of highway and franchise erode the distinctiveness that makes a place, which is where the argument about generic development gets its vocabulary.")
w("caldwell-wealth-flows", "Toward a Restatement of Demographic Transition Theory", "John Caldwell", 1976, "1976", "pop", "dem", "notestein-transition",
  "Fertility falls when the net flow of wealth between generations reverses so that children cost rather than pay, which is a mechanism where the transition model had only a correlation.")
w("bongaarts-proximate", "A Framework for Analyzing the Proximate Determinants of Fertility", "John Bongaarts", 1978, "1978", "pop", "dem", "caldwell-wealth-flows",
  "Reduced everything affecting fertility to marriage, contraception, abortion and breastfeeding, which is the accounting device that lets a survey say how much of a decline came from where.")
w("hansen-1988-testimony", "The Greenhouse Effect, Impacts on Current Global Temperature", "James Hansen", 1988, "1988", "clm", "clis", "meadows-limits-geo",
  "Told a Senate committee that warming was already detectable and attributable with high confidence, which is the moment the science left the journals and entered politics, and the projections have held up.")
w("keeling-curve", "The Concentration of Carbon Dioxide in the Atmosphere", "Charles David Keeling", 1960, "1960", "clm", "clis", "",
  "A continuous record from Mauna Loa showing carbon dioxide rising year on year with an annual breathing cycle, which is the single measurement that turned a nineteenth-century hypothesis into an observed fact.")
w("manabe-wetherald", "Thermal Equilibrium of the Atmosphere with a Given Distribution of Relative Humidity", "Syukuro Manabe and Richard Wetherald", 1967, "1967", "clm phg", "clis", "keeling-curve",
  "The first credible calculation of how much the surface warms if carbon dioxide doubles, and the number it gave is close to what models with a million times the computing power give now.")

# ------------------------------------------------------------- the georeferenced world ----
w("tobler-first-law", "A Computer Movie Simulating Urban Growth in the Detroit Region", "Waldo Tobler", 1970, "1970", "spa gis", "cmp", "hagerstrand-innovation",
  "Contains the sentence that everything is related to everything else but near things more than distant things, which is the working assumption of every spatial statistic and was written as an aside in a simulation paper.")
w("tomlinson-cgis", "The Canada Geographic Information System", "Roger Tomlinson", 1968, "1968", "gis car", "cmp", "",
  "Built to inventory Canadian land capability because measuring the maps by hand would have cost more than the computer, which is the first geographic information system and it existed for an accounting reason.")
w("openshaw-maup", "The Modifiable Areal Unit Problem", "Stan Openshaw", 1984, "1984", "gis spa", "cmp", "tobler-first-law",
  "Showed that correlations between mapped variables change, sometimes reversing, depending on how the boundaries are drawn, which means any statistic about areas is partly an artefact of the areas chosen.")
w("goodchild-gisc", "Geographical Information Science", "Michael Goodchild", 1992, "1992", "gis spa", "cmp", "openshaw-maup tomlinson-cgis",
  "Argued that the software raises real research questions about accuracy, scale and representation, which turned a tool into a discipline and settled the fight about whether the machine was doing geography.")
w("pickles-ground-truth", "Ground Truth", "John Pickles", 1995, "1995", "gis pec", "pos", "harley-deconstructing goodchild-gisc",
  "The critical reply, that the systems encode the categories of the agencies that fund them and make some things visible and others not, which is the argument that produced participatory mapping as a response.")
w("anselin-lisa", "Local Indicators of Spatial Association", "Luc Anselin", 1995, "1995", "spa gis", "cmp", "tobler-first-law openshaw-maup",
  "Statistics that find where clustering occurs rather than reporting one number for a whole map, which is what made spatial analysis useful for policy on crime, disease and prices.")
w("sassen-global-city-geo", "The Global City", "Saskia Sassen", 1991, "1991", "stl pec", "mrx", "harvey-limits-capital massey-spatial-divisions",
  "A dispersed production system needs concentrated command points, which is why the same few cities hold both the highest incomes and the low-wage service workers who make them run.")
w("scott-seeing-like-state", "Seeing Like a State", "James Scott", 1998, "1998", "gpo pec car", "pos", "harley-deconstructing",
  "Cadastral maps, scientific forestry and planned capitals shown as attempts to make a population legible by simplifying it, and the argument is that the simplification is what makes the schemes fail.")
w("gregory-colonial-present", "The Colonial Present", "Derek Gregory", 2004, "2004", "gpo pec", "pos", "scott-seeing-like-state",
  "Afghanistan, Palestine and Iraq read through the imaginative geographies that make some places available for intervention, which is Said's argument applied to a war being fought as it was written.")
w("agnew-territorial-trap", "The Territorial Trap", "John Agnew", 1994, "1994", "gpo", "pos", "mackinder-pivot",
  "Names the habit of treating the state as a fixed container of society, which makes almost all political analysis miss flows that cross borders, and it is the standing objection to methodological nationalism.")
w("massey-global-sense-place", "A Global Sense of Place", "Doreen Massey", 1991, "1991", "reg pec", "fem", "massey-spatial-divisions relph-placelessness",
  "Answers the complaint that globalisation destroys place by defining a place as the particular meeting of relations that stretch beyond it, which keeps place without making it a defensive category.")
w("mitchell-rule-experts", "Rule of Experts", "Timothy Mitchell", 2002, "2002", "pec gpo", "pos", "scott-seeing-like-state blaikie-political-economy-erosion",
  "Egyptian irrigation, malaria and land law told as a single story in which the technical and the political cannot be separated, which is political ecology done as history.")
w("davis-planet-slums", "Planet of Slums", "Mike Davis", 2006, "2006", "stl pec mig", "mrx", "sassen-global-city-geo",
  "Urbanisation without industrialisation, so the majority of new city dwellers enter informal settlements and informal work, which breaks the assumption that cities are where people go to get jobs.")
w("glaeser-triumph-city", "Triumph of the City", "Edward Glaeser", 2011, "2011", "stl spa", "qnt", "berry-central-place",
  "The opposite case, that density raises productivity and that restrictions on building are what make cities unaffordable, which is the argument now driving housing politics in rich countries.")
w("ipcc-ar4", "Fourth Assessment Report", "Intergovernmental Panel on Climate Change", 2007, "2007", "clm", "clis", "hansen-1988-testimony manabe-wetherald",
  "The report that stated warming is unequivocal and mostly anthropogenic with quantified confidence language, which is how a scientific consensus gets written so that governments have to negotiate against it.")
w("steffen-anthropocene", "The Anthropocene, Are Humans Now Overwhelming the Great Forces of Nature?", "Will Steffen, Paul Crutzen and John McNeill", 2007, "2007", "clm pec phg", "clis", "marsh-man-nature ipcc-ar4",
  "Proposed that human activity has become a geological force with a datable start, which is a stratigraphic claim doing political work and it has changed the vocabulary of every environmental discipline.")
w("otto-attribution", "Attribution of Extreme Weather Events", "Friederike Otto and others", 2015, "2015", "clm", "clis", "ipcc-ar4",
  "Methods for saying how much more likely a specific heatwave or flood was made by warming, which converts climate from a projection about 2100 into a statement about the event that just happened.")
w("lutz-education-projections", "The Demography of Educational Attainment", "Wolfgang Lutz and others", 2011, "2011", "pop", "dem", "bongaarts-proximate keyfitz-mathematical",
  "Projections disaggregated by schooling, which fit past fertility declines better than income does and predict a lower peak population than the standard United Nations series.")
w("bricker-morland-empty-planet", "Empty Planet", "Darrell Bricker and John Ibbitson", 2019, "2019", "pop mig", "dem", "lutz-education-projections caldwell-wealth-flows",
  "Argues fertility is falling faster than the official projections assume and that the century's problem is decline and ageing, which is the exact inversion of the anxiety the field was built around.")
w("murray-gbd", "Global Burden of Disease Study", "Christopher Murray and others", 1996, "1996", "mrt gis", "epi", "snow-cholera",
  "Every cause of death and disability in every country put on one comparable scale of years lost, which made health policy a comparison across conditions and made the estimates themselves a political object.")
w("marmot-whitehall", "Health Inequalities among British Civil Servants", "Michael Marmot and others", 1991, "1991", "mrt", "epi", "snow-cholera",
  "A gradient in mortality across grades of the civil service, all of whom had healthcare and none of whom were poor, which shows that position itself and not just deprivation is doing the killing.")
w("wilkinson-pickett-spirit", "The Spirit Level", "Richard Wilkinson and Kate Pickett", 2009, "2009", "mrt pec", "epi", "marmot-whitehall",
  "Plotted health and social problems against inequality across rich countries, found a consistent slope, and the causal claim is contested while the scatter plots changed the terms of the political argument.")
w("gonzalez-barabasi-mobility", "Understanding Individual Human Mobility Patterns", "Marta Gonzalez, Cesar Hidalgo and Albert-Laszlo Barabasi", 2008, "2008", "mig gis spa", "cmp", "hagerstrand-time-geography zipf-least-effort",
  "A hundred thousand phone traces showed people follow highly regular and predictable paths, which is Hagerstrand's time geography confirmed with data he could not have imagined and by physicists rather than geographers.")
w("openstreetmap", "OpenStreetMap", "Steve Coast and contributors", 2004, "2004", "gis car pec", "cmp", "goodchild-gisc pickles-ground-truth",
  "Started because British national mapping data was expensive and licensed, and it produced the volunteered geographic base that most non-corporate mapping now depends on.")
w("goodchild-citizens-sensors", "Citizens as Sensors", "Michael Goodchild", 2007, "2007", "gis", "cmp", "openstreetmap goodchild-gisc",
  "Named volunteered geographic information and set out what changes when the people being mapped are also the surveyors, including who is not contributing and therefore what is not on the map.")
w("hansen-global-forest-change", "High-Resolution Global Maps of 21st-Century Forest Cover Change", "Matthew Hansen and others", 2013, "2013", "gis clm pec", "cmp", "hecht-cockburn-forest",
  "Landsat processed on rented computing to give annual forest loss for the whole planet at thirty metres, which made deforestation a monitored quantity rather than a disputed national statistic.")
w("crampton-mapping", "Mapping, A Critical Introduction to Cartography and GIS", "Jeremy Crampton", 2010, "2010", "car pec gis", "pos", "harley-deconstructing pickles-ground-truth",
  "Brings the critique of the map up to satellite navigation and geosurveillance, arguing that mapping is now something done to people continuously rather than a document produced occasionally.")
w("dodge-kitchin-code-space", "Code/Space", "Rob Kitchin and Martin Dodge", 2011, "2011", "gis stl", "cmp", "crampton-mapping",
  "Airport check-in desks and other places that stop functioning as themselves when the software fails, which is the argument that space is now partly constituted by code rather than merely managed with it.")
w("batty-new-science-cities", "The New Science of Cities", "Michael Batty", 2013, "2013", "stl spa gis", "cmp", "haggett-locational tobler-first-law",
  "Cities modelled as networks and flows rather than as places, with scaling laws relating size to infrastructure and output, which is the quantitative programme returning with fifty years more data.")

# ------------------------------------------------------------------- movement of people ----
w("thomas-znaniecki-geo", "The Polish Peasant in Europe and America", "William Isaac Thomas and Florian Znaniecki", 1918, "1918", "mig stl", "dem", "ravenstein-migration",
  "Migration studied through the letters migrants actually wrote, which showed a village and a Chicago district functioning as one social field, and that the move is a long process rather than an event.")
w("lee-theory-migration", "A Theory of Migration", "Everett Lee", 1966, "1966", "mig spa", "dem", "ravenstein-migration zipf-least-effort",
  "Reduced migration to push factors, pull factors, intervening obstacles and personal characteristics, which is a framework simple enough to be used everywhere and vague enough to explain nothing on its own.")
w("todaro-migration-model", "A Model of Labor Migration and Urban Unemployment", "Michael Todaro", 1969, "1969", "mig stl", "dem", "lee-theory-migration",
  "People move to cities for the expected wage discounted by the chance of getting a job, which explains why rural-to-urban migration continues while urban unemployment rises and why job creation in cities can increase it.")
w("massey-worlds-motion", "Worlds in Motion", "Douglas Massey and others", 1998, "1998", "mig", "dem", "todaro-migration-model thomas-znaniecki-geo",
  "Six competing theories of migration tested against evidence from every major regional system, concluding that networks make migration self-sustaining once it starts regardless of what began it.")
w("carling-aspiration-ability", "Migration in the Age of Involuntary Immobility", "Jorgen Carling", 2002, "2002", "mig pec", "pos", "massey-worlds-motion",
  "Separates wanting to move from being able to, which puts the majority who aspire and cannot leave into the analysis and reframes border policy as a producer of immobility.")
w("piguet-climate-migration", "Migration and Climate Change", "Etienne Piguet and others", 2011, "2011", "mig clm", "pos", "massey-worlds-motion ipcc-ar4",
  "Reviewed the evidence behind the large numbers circulating about climate refugees and found most environmental displacement is short distance and internal, which corrects a figure that had been repeated for two decades.")

SCALE = [
    (-600,  800, 0.16),
    (800,  1450, 0.35),
    (1450, 1750, 1.10),
    (1750, 1870, 4.50),
    (1870, 1945, 9.00),
    (1945, 1970, 18.0),
    (1970, 1995, 22.0),
    (1995, 2030, 24.0),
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
            "title": "The Map of Geography & Demography",
            "gutter": "kind of question",
            "lede": ("Where things are and how many people there are. Time runs left to right, one lane "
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
