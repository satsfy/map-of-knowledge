#!/usr/bin/env python3
"""Builds frontend/data/sociology.json, the chronological map of sociology.

Every row is a document that treated a society as an object with structure of
its own, not reducible to the people in it or to the state above it. Treatises
on solidarity and anomie, surveys of slums and suburbs, studies of bureaucracy,
race, family, deviance, movements and networks, and the theory that keeps
asking whether any of it is a science.

Time runs left to right, one lane per kind of question, edges pointing from a
work to the works it drew on. Each row carries a `why`: the condition in the
world that made that document appear when it did.

Run:  python3 scripts/build_sociology.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "frontend" / "data" / "sociology.json"

FIELDS = [
    ("ord", "Order & Solidarity",       "what holds a society together once tradition stops"),
    ("cls", "Class & Stratification",   "the durable ranking of people, and how it reproduces"),
    ("urb", "City, Place & Migration",  "what happens when strangers live at density"),
    ("fam", "Family & Life Course",     "the smallest institution and the pressure on it"),
    ("dvc", "Deviance & Control",       "who is made a criminal, and by whom"),
    ("org", "Organisation & Bureaucracy", "the rule-governed body that outlives its members"),
    ("rac", "Race & Ethnicity",         "the line drawn by descent, and what it does"),
    ("gen", "Gender & Sexuality",       "the division nobody chose and everyone lives in"),
    ("knw", "Knowledge & Culture",      "why a group believes what it believes"),
    ("mov", "Movements & Conflict",     "collective action, and what makes it possible"),
    ("net", "Interaction & Networks",   "the face-to-face and the tie between two people"),
    ("smt", "Method & Measurement",     "what counts as evidence about a society"),
    ("thy", "Theory & Critique",        "what the discipline thinks it is doing"),
]

TRADITIONS = {
    "pre": "Before the Discipline",
    "pos": "Positivist & Comtean",
    "fre": "French",
    "ger": "German",
    "bri": "Britain & Ireland",
    "chi": "Chicago School",
    "usa": "American Mainstream",
    "mrx": "Marxian & Critical",
    "blk": "Black Sociology",
    "fem": "Feminist",
    "int": "Interactionist & Ethnomethodological",
    "str": "Structuralist & Poststructuralist",
    "net": "Network & Quantitative",
    "gbl": "Global & Postcolonial",
    "his": "Historical & Comparative",
}

ERAS = [
    ("before", "Before the Word", 1300, 1830,
     "There is no discipline, but there are people asking why a whole population behaves as it does. A north African historian, Scottish moral philosophers watching commercial society appear, and English clergymen counting the dead all treat collective life as something with regularities that can be described independently of anyone's intentions."),
    ("found", "The Founding Claim", 1830, 1890,
     "Industry, revolution and the census arrive together. A generation asserts that there is a level of reality above the individual, that it can be studied by the methods of natural science, and that the traditional bonds which held people are dissolving and something must replace them."),
    ("class", "The Classical Settlement", 1890, 1920,
     "Within thirty years the discipline gets its problems and its vocabulary. Solidarity, rationalisation, alienation, the colour line, the metropolis and the crowd are all named, mostly by men writing in the shadow of an industrial order they expect to break."),
    ("survey", "Survey and Street", 1920, 1945,
     "Sociology becomes an American research programme funded by foundations that want the immigrant city explained. Fieldwork, the questionnaire and the community study mature at once, and the Depression supplies both the funding and the subject."),
    ("grand", "The Grand Theory Years", 1945, 1965,
     "A confident and largely American discipline builds a general theory of the social system, an apparatus of variables and scales to test it, and a body of critics who say it describes only the postwar United States and mistakes that for society as such."),
    ("break", "The Break", 1965, 1980,
     "Movements outside the university force race, gender and empire into the discipline, and inside it the assumption that a social fact sits there waiting to be measured is attacked from ethnomethodology, from Marxism and from the study of how knowledge itself is produced."),
    ("recon", "Reconstruction", 1980, 2000,
     "The great syntheses are abandoned and the field rebuilds around mechanisms, practice, networks and comparison. Structure and agency are argued about rather than assumed, historical sociology returns to explain revolutions and states, and quantitative methods get much better at causality."),
    ("nowsoc", "The Present", 2000, 2030,
     "Digital traces make behaviour observable at a scale surveys never reached, inequality returns as the central question, and the discipline argues about whether its findings replicate and whether the platforms that supply its data are also its subject."),
]

W = []
def w(i, t, a, y, d, f, tr, inf, why):
    W.append(dict(i=i, t=t, a=a, y=y, d=d, f=f.split(), tr=tr,
                  inf=inf.split() if inf else [], why=why))


# ------------------------------------------------------------- before the word ----
w("muqaddimah-soc", "The Muqaddimah", "Ibn Khaldun", 1377, "1377", "ord mov thy", "pre", "",
  "A north African official who had watched dynasties rise from the desert and rot in the city argued that group feeling is what makes a conquest possible and that three generations of comfort destroy it, which is a theory of social cohesion with a life cycle attached.")
w("leviathan-soc", "Leviathan", "Thomas Hobbes", 1651, "1651", "ord thy", "pre", "",
  "Written during a civil war that had dissolved English government, it starts from individuals with no bonds at all and asks what could hold them, which sets the problem of order that every later sociologist either accepts or attacks.")
w("graunt-observations", "Natural and Political Observations upon the Bills of Mortality", "John Graunt", 1662, "1662", "smt", "pre", "",
  "Plague counts collected for alarm turned out to yield a stable age structure and a stable ratio of male to female births, which is the first demonstration that regularity exists in a mass of unrelated individual events.")
w("montesquieu-lois", "De l'esprit des lois", "Montesquieu", 1748, "1748", "ord thy", "pre", "",
  "Laws explained by climate, terrain, commerce and the temper of a people rather than by reason or revelation, which makes institutions a dependent variable and is the first comparative method in the subject.")
w("ferguson-civil", "An Essay on the History of Civil Society", "Adam Ferguson", 1767, "1767", "ord cls", "pre", "montesquieu-lois",
  "A Highland chaplain watching commercial Edinburgh argued that the division of labour that makes a nation rich also makes its citizens narrow and unfit to defend it, which is alienation stated eighty years before the word.")
w("smith-moral", "The Theory of Moral Sentiments", "Adam Smith", 1759, "1759", "net ord", "pre", "",
  "Order without a sovereign, produced by each person imagining how an impartial observer would view him, which locates social control inside the individual and is the ancestor of the looking-glass self.")
w("malthus-essay-soc", "An Essay on the Principle of Population", "Thomas Robert Malthus", 1798, "1798", "fam smt", "pre", "graunt-observations",
  "The claim that population presses on subsistence made demography a political argument, and the poor law reform it justified is the first case of a social science proposition being written directly into legislation.")
w("saint-simon-organisateur", "L'Organisateur", "Henri de Saint-Simon", 1819, "1819", "org thy", "pre", "ferguson-civil",
  "Written after the Revolution had destroyed the old order without replacing it, arguing that industrial society needs a new organising class of producers and scientists, which is the immediate source of the next entry and of technocracy generally.")

# ------------------------------------------------------------ the founding claim ----
w("comte-cours", "Cours de philosophie positive", "Auguste Comte", 1830, "1830", "thy smt ord", "pos", "saint-simon-organisateur montesquieu-lois",
  "Comte named the subject and claimed a place for it at the top of the hierarchy of sciences, arguing that societies pass from theological through metaphysical to positive explanation and that the resulting disorder needs a science to manage it.")
w("quetelet-homme", "Sur l'homme et le developpement de ses facultes", "Adolphe Quetelet", 1835, "1835", "smt dvc", "pos", "graunt-observations",
  "A Belgian astronomer found that crimes, marriages and suicides recur in almost constant numbers year after year, and invented the average man to hold them, which made the moral statistics of a nation look like a law of nature.")
w("tocqueville-democracy", "De la democratie en Amerique", "Alexis de Tocqueville", 1835, "1835", "ord mov", "fre", "montesquieu-lois",
  "A French aristocrat sent to inspect American prisons wrote instead about equality of condition, and identified voluntary association as what keeps a society of equals from dissolving into isolated individuals under a mild despotism.")
w("engels-condition-soc", "The Condition of the Working Class in England", "Friedrich Engels", 1845, "1845", "cls urb", "mrx", "",
  "A mill owner's son walked Manchester and reported the cellars, the mortality and the segregation of the classes by street, which is both the first urban ethnography and an indictment written from inside the family that profited.")
w("marx-eighteenth", "Der achtzehnte Brumaire des Louis Bonaparte", "Karl Marx", 1852, "1852", "cls mov", "mrx", "engels-condition-soc",
  "Written weeks after a coup that the theory said should not have happened, it explains how a state can float above the classes and how peasants who share a condition can fail to become a class, which is the first serious account of when class does not act.")
w("spencer-social-statics", "Social Statics", "Herbert Spencer", 1851, "1851", "thy ord", "bri", "comte-cours",
  "Society treated as an organism that evolves from simple to complex without direction, which supplied the language of function and system to the discipline and, in the same breath, the argument that helping the unfit obstructs the process.")
w("le-play-ouvriers-soc", "Les Ouvriers europeens", "Frederic Le Play", 1855, "1855", "fam smt", "fre", "quetelet-homme",
  "A mining engineer built the family budget monograph, going household by household across Europe, because he wanted to know which family form survived industrialisation, and got the first systematic fieldwork method in the process.")
w("maine-ancient-law", "Ancient Law", "Henry Maine", 1861, "1861", "ord fam", "bri", "montesquieu-lois",
  "A colonial jurist comparing Roman, Hindu and Irish law concluded that progressive societies move from status to contract, which is the dichotomy the whole founding generation then rewrote in its own vocabulary.")
w("marx-capital-soc", "Das Kapital, Volume I", "Karl Marx", 1867, "1867", "cls thy", "mrx", "marx-eighteenth engels-condition-soc",
  "The working day, the factory acts and machinery described as a social relation rather than a technique, which gave the discipline its permanent alternative to explaining society by shared values.")
w("morgan-ancient-society", "Ancient Society", "Lewis Henry Morgan", 1877, "1877", "fam ord", "usa", "maine-ancient-law",
  "A Rochester lawyer who had been adopted by the Seneca proposed universal stages from savagery to civilisation keyed to technology and kinship, and it is wrong in nearly every particular and shaped both anthropology and Engels on the family.")
w("engels-family", "Der Ursprung der Familie, des Privateigenthums und des Staats", "Friedrich Engels", 1884, "1884", "fam gen cls", "mrx", "morgan-ancient-society marx-capital-soc",
  "Built on Morgan's stages to argue that monogamy arrived with property in order to secure inheritance, so the subjection of women is the first class relation, which is the claim feminist sociology spent a century arguing with.")
w("tonnies-gemeinschaft", "Gemeinschaft und Gesellschaft", "Ferdinand Tonnies", 1887, "1887", "ord urb", "ger", "maine-ancient-law",
  "The distinction between the community you are born into and the association you contract into, written while German villages were emptying into industrial cities, and it is the founding pair of terms for the whole discipline.")
w("booth-life-labour-soc", "Life and Labour of the People in London", "Charles Booth", 1889, "1889", "smt cls urb", "bri", "le-play-ouvriers-soc",
  "A shipowner set out to disprove socialist estimates of London poverty, found a third of the city below the line, and produced street-level poverty maps that made the class structure of a metropolis visible as a coloured object.")

# --------------------------------------------------------- the classical settlement ----
w("durkheim-division", "De la division du travail social", "Emile Durkheim", 1893, "1893", "ord thy", "fre", "tonnies-gemeinschaft comte-cours spencer-social-statics",
  "Against the fear that specialisation dissolves the bonds between men, Durkheim argued that it creates a new and stronger solidarity out of mutual dependence, and that the crisis of the moment is the transition rather than the end state.")
w("durkheim-rules", "Les regles de la methode sociologique", "Emile Durkheim", 1895, "1895", "smt thy", "fre", "durkheim-division",
  "The manifesto that a social fact is a thing, external to the individual and coercive, which is the claim that gives sociology an object of its own rather than a corner of psychology.")
w("durkheim-suicide", "Le Suicide", "Emile Durkheim", 1897, "1897", "smt ord dvc", "fre", "durkheim-rules quetelet-homme",
  "The most private act imaginable turns out to vary with religion, marriage and political crisis in stable ways across Europe, which is the demonstration the method needed and the reason the book was chosen.")
w("simmel-metropolis", "Die Grossstaedte und das Geistesleben", "Georg Simmel", 1903, "1903", "urb net", "ger", "tonnies-gemeinschaft",
  "Berlin had tripled in a generation, and Simmel argued that the blase attitude is not coldness but a defence against a volume of stimulus no nervous system can absorb, which is the founding text of urban sociology.")
w("simmel-money-soc", "Philosophie des Geldes", "Georg Simmel", 1900, "1900", "net knw", "ger", "tonnies-gemeinschaft",
  "Money analysed as the pure form of exchange that makes all qualities commensurable, which enlarges personal freedom by dissolving the ties that were also supports, and this ambivalence is Simmel's permanent contribution.")
w("weber-protestant", "Die protestantische Ethik und der Geist des Kapitalismus", "Max Weber", 1905, "1905", "knw ord", "ger", "marx-capital-soc",
  "A reply to the claim that ideas are only reflections of interest, arguing that a specific Calvinist anxiety produced a methodical attitude to work that nobody intended and that outlived the belief that generated it.")
w("dubois-philadelphia", "The Philadelphia Negro", "William Edward Burghardt Du Bois", 1899, "1899", "rac urb smt", "blk", "booth-life-labour-soc",
  "Commissioned to explain the problems of a black ward, Du Bois interviewed five thousand households himself and showed the condition was produced by exclusion from work rather than by the people in it, which is the first large empirical urban study in America.")
w("dubois-souls", "The Souls of Black Folk", "William Edward Burghardt Du Bois", 1903, "1903", "rac knw", "blk", "dubois-philadelphia",
  "Named double consciousness, the sense of measuring yourself through the eyes of a world that despises you, and announced that the problem of the century is the colour line, which is a sociological claim delivered as literature because the journals would not carry it.")
w("cooley-human-nature", "Human Nature and the Social Order", "Charles Horton Cooley", 1902, "1902", "net thy", "usa", "smith-moral",
  "The looking-glass self, in which a person's sense of himself is assembled from imagined judgements of others, which makes the individual a social product rather than the unit society is built from.")
w("lebon-foule", "Psychologie des foules", "Gustave Le Bon", 1895, "1895", "mov knw", "fre", "",
  "Written in fear of the Paris crowds by a man who thought a gathering dissolves individual judgement into contagion, and it is bad science that Mussolini, Hitler and the advertising industry all read carefully.")
w("veblen-leisure-soc", "The Theory of the Leisure Class", "Thorstein Veblen", 1899, "1899", "cls knw", "usa", "",
  "Status competition explained as the display of an ability to waste, which turns consumption into a signalling system and gives stratification a mechanism that does not depend on income alone.")
w("sumner-folkways", "Folkways", "William Graham Sumner", 1906, "1906", "knw ord", "usa", "spencer-social-statics",
  "Named mores and ethnocentrism and argued that custom is prior to reasoning about it, which is a relativist premise stated by a man who used it to argue nothing could be reformed.")
w("michels-parties", "Zur Soziologie des Parteiwesens", "Robert Michels", 1911, "1911", "org mov", "ger", "weber-protestant",
  "Michels studied the German Social Democrats, the most internally democratic organisation in Europe, and found an entrenched leadership anyway, concluding that any large organisation produces an oligarchy regardless of its purpose.")
w("durkheim-elementary", "Les formes elementaires de la vie religieuse", "Emile Durkheim", 1912, "1912", "knw ord", "fre", "durkheim-suicide",
  "Using Australian ethnography, Durkheim argued that what a group worships is the group itself, and that ritual periodically regenerates a solidarity that daily life wears down, which makes religion a mechanism rather than an error.")
w("weber-economy-society", "Wirtschaft und Gesellschaft", "Max Weber", 1922, "written to 1920", "org thy ord", "ger", "weber-protestant michels-parties",
  "The unfinished apparatus of the discipline, ideal types, the three grounds of legitimate authority, class against status against party, and the account of bureaucracy as the most efficient and least escapable form of domination.")
w("weber-science-vocation", "Wissenschaft als Beruf", "Max Weber", 1917, "1917", "knw thy", "ger", "weber-protestant",
  "Delivered to students returning from a war their professors had blessed, arguing that the disenchantment of the world is the price of knowledge and that no science can tell anyone how to live, which is where value-free sociology gets its charter and its melancholy.")
w("thomas-znaniecki", "The Polish Peasant in Europe and America", "William Isaac Thomas and Florian Znaniecki", 1918, "1918", "urb smt fam", "chi", "le-play-ouvriers-soc",
  "Built from immigrant letters, court records and one long life history, it treats migration as the disorganisation and reconstruction of a whole way of life, and it is where the personal document enters sociology as evidence.")
w("mead-mind-self", "Mind, Self and Society", "George Herbert Mead", 1934, "posthumous, lectures to 1931", "net thy", "chi", "cooley-human-nature",
  "Reconstructed from students' notes, arguing that the self arises in the exchange of gestures and that thought is internalised conversation, which supplies the philosophical base of everything the interactionists later did.")

# ------------------------------------------------------------------ survey and street ----
w("park-burgess", "Introduction to the Science of Sociology", "Robert Park and Ernest Burgess", 1921, "1921", "urb thy", "chi", "simmel-metropolis thomas-znaniecki",
  "A former newspaperman turned the city into a laboratory and this textbook into a research programme, sending students out to specific streets on the argument that a city sorts people into natural areas the way an ecology does.")
w("park-city", "The City", "Robert Park, Ernest Burgess and Roderick McKenzie", 1925, "1925", "urb", "chi", "park-burgess",
  "Contains the concentric zone model, which is wrong as geography and decisive as an instruction, since it told a generation of students to go and find out what happens in the zone in transition.")
w("wirth-ghetto", "The Ghetto", "Louis Wirth", 1928, "1928", "urb rac", "chi", "park-city",
  "The Jewish quarter studied as an institution with a history rather than a slum, showing that segregation can be sustained from inside as well as imposed from outside, which is the ambivalence every later study of enclaves has to handle.")
w("anderson-hobo", "The Hobo", "Nels Anderson", 1923, "1923", "urb dvc smt", "chi", "park-burgess",
  "Written by a man who had been one, it treats the migrant labourer's world as an organised society with its own institutions, and is the point at which participant observation of one's own former life becomes a method.")
w("lynd-middletown", "Middletown", "Robert Lynd and Helen Lynd", 1929, "1929", "cls fam knw", "usa", "thomas-znaniecki",
  "Muncie, Indiana studied as an anthropologist would study a village, revealing that the business class and the working class of one small city lived in effectively different worlds, and the follow-up after the crash showed which one absorbed it.")
w("mayo-hawthorne", "The Human Problems of an Industrial Civilization", "Elton Mayo", 1933, "1933", "org net", "usa", "durkheim-division",
  "The Hawthorne experiments were meant to find the right lighting level and found instead that the informal group sets the pace, which created human relations management and the observation that being studied changes behaviour.")
w("mertonvfunc", "Social Structure and Anomie", "Robert Merton", 1938, "1938", "dvc ord", "usa", "durkheim-suicide",
  "Deviance explained as the strain between goals a culture makes universal and means it distributes unequally, which relocates crime from the criminal's character to the structure that promises everyone success.")
w("blumer-symbolic", "Social Psychology", "Herbert Blumer", 1937, "1937", "net thy", "int", "mead-mind-self",
  "The essay that named symbolic interactionism and insisted people act toward things on the basis of meanings worked out in interaction, which is a standing refusal of the variable-based sociology then being built.")
w("dollard-caste", "Caste and Class in a Southern Town", "John Dollard", 1937, "1937", "rac cls", "usa", "lynd-middletown",
  "A northern researcher living in Mississippi described the gains white southerners drew from the colour line in money, deference and sex, which named the system as an interest rather than a prejudice.")
w("drake-cayton", "Black Metropolis", "St Clair Drake and Horace Cayton", 1945, "1945", "rac urb cls", "blk", "dubois-philadelphia wirth-ghetto",
  "A full anatomy of black Chicago, including the class structure inside it, produced by a New Deal research project and still the model for what a community study of a segregated city looks like.")
w("myrdal-dilemma", "An American Dilemma", "Gunnar Myrdal", 1944, "1944", "rac ord", "usa", "dollard-caste",
  "A Swede commissioned by a foundation framed segregation as a contradiction between American creed and American practice, and the cumulative causation argument in it was cited when the Supreme Court desegregated the schools.")
w("frankfurt-dialectic", "Dialektik der Aufklaerung", "Max Horkheimer and Theodor Adorno", 1944, "1944", "knw thy", "mrx", "weber-science-vocation marx-capital-soc lebon-foule",
  "Written in Los Angeles exile while Europe burned, arguing that reason used purely as an instrument turns on itself, and naming the culture industry as the mechanism that sells people their own pacification.")
w("polanyi-transformation-soc", "The Great Transformation", "Karl Polanyi", 1944, "1944", "ord cls", "his", "tonnies-gemeinschaft durkheim-division",
  "The market was disembedded from society by deliberate state action, and the resulting damage produced a protective counter-movement which in the 1930s took fascist form, which makes the interwar catastrophe a social rather than an economic event.")

# -------------------------------------------------------------- the grand theory years ----
w("parsons-social-system", "The Social System", "Talcott Parsons", 1951, "1951", "thy ord org", "usa", "durkheim-elementary weber-economy-society",
  "The attempt to state in one abstract vocabulary how any society meets its functional requirements, written in an America that felt like a stable system, and it dominated the field for fifteen years and then collapsed almost overnight.")
w("merton-social-theory", "Social Theory and Social Structure", "Robert Merton", 1949, "1949", "thy smt org", "usa", "mertonvfunc durkheim-rules",
  "Merton argued for theories of the middle range against Parsons's system, and supplied the working tools, manifest and latent function, the self-fulfilling prophecy, reference groups, that the discipline actually uses.")
w("adorno-authoritarian", "The Authoritarian Personality", "Theodor Adorno and others", 1950, "1950", "knw smt", "mrx", "frankfurt-dialectic",
  "Funded by the American Jewish Committee to find out who becomes a fascist, it built a personality scale out of psychoanalysis and survey method, and its measure was attacked for finding only right-wing authoritarians because that is what it was built to find.")
w("riesman-lonely", "The Lonely Crowd", "David Riesman", 1950, "1950", "knw fam", "usa", "tonnies-gemeinschaft",
  "Argued that Americans had shifted from an inner-directed character formed by parents to an other-directed one steered by peers and media, which was the first bestseller by a sociologist and named the postwar suburb's unease.")
w("mills-white-collar", "White Collar", "Charles Wright Mills", 1951, "1951", "cls org", "mrx", "weber-economy-society marx-capital-soc",
  "The new middle class described as people who sell personality rather than labour and who have no independent power, which is where the salaried employee replaces the proletarian as the sociological problem.")
w("mills-power-elite", "The Power Elite", "Charles Wright Mills", 1956, "1956", "cls org mov", "mrx", "mills-white-collar",
  "Argued that corporate, military and political leaderships had interlocked into a single group making the consequential decisions, which is the direct target of the pluralist reply and the origin of the phrase.")
w("mills-imagination", "The Sociological Imagination", "Charles Wright Mills", 1959, "1959", "thy smt", "mrx", "mills-power-elite parsons-social-system merton-social-theory",
  "A frontal attack on grand theory for saying nothing and on abstracted empiricism for measuring nothing, with the definition the discipline still teaches, that its task is to connect personal troubles to public issues.")
w("davis-moore", "Some Principles of Stratification", "Kingsley Davis and Wilbert Moore", 1945, "1945", "cls thy", "usa", "durkheim-division",
  "The functionalist claim that inequality exists because society must motivate the ablest into the most demanding positions, which is the single most attacked proposition in the discipline and the one everyone must answer.")
w("goffman-presentation", "The Presentation of Self in Everyday Life", "Erving Goffman", 1956, "1956", "net", "int", "mead-mind-self simmel-metropolis",
  "Written out of fieldwork in Shetland, it treats ordinary interaction as staged performance with a front and a backstage, and it made the smallest unit of social life, the encounter, a legitimate object of study.")
w("goffman-asylums", "Asylums", "Erving Goffman", 1961, "1961", "org dvc", "int", "goffman-presentation",
  "A year undercover in a Washington mental hospital produced the total institution, and the argument that the patient's disturbed behaviour is largely a rational adjustment to what the institution does to him.")
w("goffman-stigma", "Stigma", "Erving Goffman", 1963, "1963", "dvc net", "int", "goffman-asylums",
  "Spoiled identity analysed as a relation rather than an attribute, with the management of information about oneself as the central problem, which is the framework every later study of concealable difference uses.")
w("whyte-street-corner", "Street Corner Society", "William Foote Whyte", 1943, "1943", "urb net smt", "chi", "anderson-hobo",
  "Three and a half years in an Italian Boston district showed the slum was densely organised rather than disorganised, and the methodological appendix about how he got in became more influential than the findings.")
w("whyte-organization-man", "The Organization Man", "William Hollingsworth Whyte", 1956, "1956", "org fam", "usa", "riesman-lonely mills-white-collar",
  "A Fortune editor described a corporate class that had traded independence for security and a suburb built to match, and identified the social ethic that made this feel like a moral achievement rather than a bargain.")
w("dahl-who-governs", "Who Governs?", "Robert Dahl", 1961, "1961", "mov org", "usa", "mills-power-elite",
  "New Haven examined issue by issue to show different groups prevailing on different questions, which is the pluralist answer to Mills and provoked the reply that the real power is in keeping issues off the agenda.")
w("bell-end-ideology", "The End of Ideology", "Daniel Bell", 1960, "1960", "knw mov", "usa", "riesman-lonely",
  "Announced that the great political passions had been exhausted in the West and technical management remained, published four years before the decade that disproved it, and Bell later argued he had been misread.")
w("lipset-political-man", "Political Man", "Seymour Martin Lipset", 1960, "1960", "cls mov smt", "usa", "michels-parties",
  "Cross-national survey data used to link democracy to economic development and to identify a working-class authoritarianism, which is the moment comparative politics and quantitative sociology fuse.")
w("blau-exchange", "Exchange and Power in Social Life", "Peter Blau", 1964, "1964", "net thy", "usa", "goffman-presentation",
  "Social relations built up from unequal exchanges that generate obligation, which is how power emerges between people with no formal authority and how micro interaction is supposed to aggregate into structure.")
w("berger-luckmann", "The Social Construction of Reality", "Peter Berger and Thomas Luckmann", 1966, "1966", "knw thy", "ger", "mead-mind-self weber-economy-society durkheim-elementary",
  "Institutions described as habits that hardened, were passed to a generation that did not make them, and now confront everyone as objective fact, which is the mechanism the phrase social construction originally named before it was thinned out.")
w("garfinkel-ethnomethodology", "Studies in Ethnomethodology", "Harold Garfinkel", 1967, "1967", "net smt thy", "int", "berger-luckmann goffman-presentation",
  "By having students behave as if they did not understand ordinary remarks, Garfinkel showed how much unstated work everyone does continuously to keep a situation intelligible, which reframes social order as an ongoing accomplishment rather than a structure.")
w("becker-outsiders", "Outsiders", "Howard Becker", 1963, "1963", "dvc net", "int", "blumer-symbolic goffman-stigma",
  "Deviance is not a quality of the act but the consequence of a rule being applied, so the question becomes who made the rule and who enforces it, which turns the sociology of crime toward the people doing the labelling.")
w("cohen-delinquent-boys", "Delinquent Boys", "Albert Cohen", 1955, "1955", "dvc cls", "usa", "mertonvfunc",
  "Working-class boys judged by middle-class standards they cannot meet invert those standards deliberately, which explains why so much delinquency is useless and malicious rather than acquisitive.")
w("sykes-society-captives", "The Society of Captives", "Gresham Sykes", 1958, "1958", "dvc org", "usa", "mertonvfunc",
  "A maximum security prison analysed as a social system where guards hold total formal power and almost no practical means of using it, so order is negotiated, which is why prison reform keeps failing in the same way.")
w("jacobs-death-life", "The Death and Life of Great American Cities", "Jane Jacobs", 1961, "1961", "urb net", "usa", "park-city",
  "A journalist with no credentials attacked the entire planning profession by pointing out that safety on a street comes from continuous ordinary use, and eyes on the street entered the language on the strength of observation alone.")
w("gans-urban-villagers", "The Urban Villagers", "Herbert Gans", 1962, "1962", "urb cls fam", "usa", "whyte-street-corner",
  "Lived in a Boston Italian neighbourhood that was demolished as a slum during the study, and showed it was a functioning working-class community whose destruction was possible because outsiders could not read it.")

# ------------------------------------------------------------------------- the break ----
w("friedan-mystique", "The Feminine Mystique", "Betty Friedan", 1963, "1963", "gen fam", "fem", "riesman-lonely whyte-organization-man",
  "Built from a survey of her own college class, it named the problem that has no name in the suburban housewife and made the household a site of social analysis rather than the private background to it.")
w("fanon-wretched", "Les Damnes de la terre", "Frantz Fanon", 1961, "1961", "rac mov", "gbl", "dubois-souls",
  "A Martinican psychiatrist working in the Algerian war argued colonialism is a relation maintained by violence that deforms coloniser and colonised alike, which put the psychological cost of domination on the agenda of every liberation movement.")
w("blauner-internal-colonialism", "Internal Colonialism and Ghetto Revolt", "Robert Blauner", 1969, "1969", "rac urb mov", "blk", "fanon-wretched drake-cayton",
  "Written after the American riots, it argued black urban districts stand to the country as a colony to a metropole, which reframed the disturbances as revolt rather than pathology.")
w("carmichael-hamilton", "Black Power", "Stokely Carmichael and Charles Hamilton", 1967, "1967", "rac mov", "blk", "fanon-wretched",
  "Named institutional racism as distinct from individual prejudice, which shifted the object of measurement from attitudes to outcomes and is why disparate impact became a category at all.")
w("moynihan-report", "The Negro Family, The Case for National Action", "Daniel Patrick Moynihan", 1965, "1965", "fam rac", "usa", "myrdal-dilemma frazier-negro-family",
  "A government report arguing that family structure was transmitting disadvantage produced a twenty-year fight over whether describing an effect of oppression as a cause of it is analysis or blame, and the fight itself froze the research.")
w("frazier-negro-family", "The Negro Family in the United States", "Edward Franklin Frazier", 1939, "1939", "fam rac", "blk", "dubois-philadelphia",
  "A black sociologist traced family structure to slavery and to migration into cities with no work for men, which is the study Moynihan drew on and the reason the later argument was not simply about race.")
w("liebow-tallys-corner", "Tally's Corner", "Elliot Liebow", 1967, "1967", "rac urb cls", "usa", "whyte-street-corner",
  "A year with unemployed men on a Washington street corner showed they held exactly the conventional values everyone said they lacked, and failed against a labour market that offered nothing worth building a life on.")
w("althusser-ideology", "Ideologie et appareils ideologiques d'Etat", "Louis Althusser", 1970, "1970", "knw thy", "str", "marx-capital-soc frankfurt-dialectic",
  "Argued that school, family and church reproduce the relations of production by constituting people as subjects who consent, which relocates ideology from false belief to routine practice.")
w("bourdieu-reproduction", "La Reproduction", "Pierre Bourdieu and Jean-Claude Passeron", 1970, "1970", "cls knw", "fre", "durkheim-elementary althusser-ideology",
  "French education examined to show the school rewards a cultural inheritance it pretends to teach, so it converts privilege into merit, which is the most durable single finding in the sociology of education.")
w("bourdieu-outline", "Esquisse d'une theorie de la pratique", "Pierre Bourdieu", 1972, "1972", "thy net", "fre", "bourdieu-reproduction",
  "Built from Algerian fieldwork, the habitus is offered as the way structure gets inside a person as a set of dispositions, which is Bourdieu's answer to the standoff between rules and free action.")
w("goffman-frame", "Frame Analysis", "Erving Goffman", 1974, "1974", "net knw", "int", "goffman-presentation garfinkel-ethnomethodology",
  "Asks what makes a person able to answer the question of what is going on here, and the framing vocabulary it produced was taken up by social movement research and by media studies more than by interactionists.")
w("granovetter-weak-ties", "The Strength of Weak Ties", "Mark Granovetter", 1973, "1973", "net cls", "net", "blau-exchange",
  "People find jobs through acquaintances rather than friends, because close ties know what you already know, which is the result that turned network analysis from a formal curiosity into a general instrument.")
w("becker-labeling", "The Sociology of Deviance", "Howard Becker", 1963, "1963", "dvc", "int", "becker-outsiders",
  "The programmatic statement of labelling theory as a research agenda, published alongside Outsiders and responsible for a decade of studies of police, courts and psychiatrists rather than of offenders.")
w("wallerstein-modern-system", "The Modern World-System", "Immanuel Wallerstein", 1974, "1974", "cls thy", "his", "polanyi-transformation-soc fanon-wretched",
  "The unit of analysis is not a society but a world division of labour with a core and a periphery, which denies that poor countries are earlier versions of rich ones and rejects the whole modernisation apparatus.")
w("skocpol-states-revolutions", "States and Social Revolutions", "Theda Skocpol", 1979, "1979", "mov org thy", "his", "wallerstein-modern-system marx-eighteenth",
  "France, Russia and China compared to argue that revolutions are not made by revolutionaries but occur when a state collapses under external pressure while agrarian structure lets peasants revolt.")
w("tilly-mobilization", "From Mobilization to Revolution", "Charles Tilly", 1978, "1978", "mov smt", "his", "marx-eighteenth lebon-foule",
  "Collective violence treated as ordinary politics by other means, with resources and organisation as the variables rather than frustration, which finished off the crowd psychology tradition in serious research.")
w("mcadam-political-process", "Political Process and the Development of Black Insurgency", "Doug McAdam", 1982, "1982", "mov rac", "usa", "tilly-mobilization carmichael-hamilton",
  "The civil rights movement explained by expanding political opportunity, indigenous black institutions and a sense of efficacy, which supplied the standard three-part model of how a movement becomes possible.")
w("willis-learning-labour", "Learning to Labour", "Paul Willis", 1977, "1977", "cls knw", "bri", "bourdieu-reproduction",
  "Ethnography of twelve English lads who reject school and thereby walk into factory work, showing that reproduction happens through their own resistance rather than in spite of it, which is the sharpest answer to determinist accounts.")
w("foucault-surveiller", "Surveiller et punir", "Michel Foucault", 1975, "1975", "dvc org knw", "str", "goffman-asylums althusser-ideology",
  "The move from public execution to timetables and observation is read not as humanity but as a cheaper and more thorough technique, and the panopticon becomes the model for schools, factories and hospitals alike.")
w("foucault-histoire-sexualite", "Histoire de la sexualite, volume I", "Michel Foucault", 1976, "1976", "gen knw", "str", "foucault-surveiller",
  "Against the story of Victorian silence, Foucault argued the era produced an enormous discourse about sex that created identities such as the homosexual, which makes sexual categories historical objects rather than natural kinds.")
w("hochschild-managed-heart", "The Managed Heart", "Arlie Hochschild", 1983, "1983", "gen cls org", "fem", "goffman-presentation mills-white-collar",
  "Flight attendants and debt collectors trained to produce feeling on demand, which names emotional labour and shows that the self is now part of what an employer buys.")
w("smith-everyday-world", "The Everyday World as Problematic", "Dorothy Smith", 1987, "1987", "gen smt thy", "fem", "garfinkel-ethnomethodology mills-imagination",
  "Argued that sociology was written from a standpoint that assumed someone else was doing the domestic work, and proposed starting from the actual daily experience of the person and tracing outward to the relations that organise it.")
w("gilligan-different-voice", "In a Different Voice", "Carol Gilligan", 1982, "1982", "gen fam", "fem", "",
  "Argued that women's moral reasoning was scored as deficient because the scale was built from men's answers, which is a general lesson about instruments that was learned in this case and forgotten elsewhere.")
w("rubin-traffic", "The Traffic in Women", "Gayle Rubin", 1975, "1975", "gen fam thy", "fem", "engels-family",
  "Coined the sex gender system by reading kinship and psychoanalysis together, arguing that biological difference is worked up into a social arrangement, which separates gender from sex as an analytic matter.")
w("hartmann-unhappy", "The Unhappy Marriage of Marxism and Feminism", "Heidi Hartmann", 1979, "1979", "gen cls thy", "fem", "rubin-traffic",
  "Argued that Marxist categories are sex blind, so patriarchy has to be theorised as a separate system with its own material base in men's control of women's labour, and the domestic labour debate follows from it.")

# --------------------------------------------------------------------- reconstruction ----
w("bourdieu-distinction", "La Distinction", "Pierre Bourdieu", 1979, "1979", "cls knw smt", "fre", "bourdieu-outline veblen-leisure-soc",
  "A survey of French taste showing that judgements about music and food track class position exactly, and that taste works as a device for recognising your own kind and disqualifying everyone else while feeling like pure preference.")
w("giddens-constitution", "The Constitution of Society", "Anthony Giddens", 1984, "1984", "thy", "bri", "garfinkel-ethnomethodology bourdieu-outline parsons-social-system",
  "Structuration offered as the resolution of structure against agency, since rules and resources exist only in being drawn on, and the reception showed the field wanted a vocabulary more than a theory.")
w("granovetter-embeddedness", "Economic Action and Social Structure", "Mark Granovetter", 1985, "1985", "net org", "net", "granovetter-weak-ties polanyi-transformation-soc",
  "Economic behaviour is neither atomised nor culturally programmed but embedded in concrete ongoing relations, which founded economic sociology as a field that could argue with economists on their own cases.")
w("dimaggio-powell", "The Iron Cage Revisited", "Paul DiMaggio and Walter Powell", 1983, "1983", "org thy", "usa", "weber-economy-society merton-social-theory",
  "Organisations in a field come to resemble each other through imitation and professional pressure rather than through efficiency, which explains why every university and hospital adopts the same structures regardless of results.")
w("meyer-rowan", "Institutionalized Organizations", "John Meyer and Brian Rowan", 1977, "1977", "org knw", "usa", "berger-luckmann",
  "Formal structure is often a ceremony that secures legitimacy while the real work is buffered from it, which is why organisations adopt programmes they do not implement and why nobody involved is lying.")
w("burt-structural-holes", "Structural Holes", "Ronald Burt", 1992, "1992", "net org", "net", "granovetter-weak-ties",
  "The advantage lies in being the only tie between two groups that are otherwise unconnected, which turns social capital from a stock a person has into a position in a structure.")
w("coleman-social-capital", "Social Capital in the Creation of Human Capital", "James Coleman", 1988, "1988", "net fam knw", "usa", "granovetter-weak-ties",
  "Closure in a community lets adults enforce norms on each other's children, which explains why Catholic school students dropped out less, and it is the version of social capital that the policy world adopted.")
w("wilson-truly-disadvantaged", "The Truly Disadvantaged", "William Julius Wilson", 1987, "1987", "rac urb cls", "blk", "drake-cayton liebow-tallys-corner",
  "Argued that the loss of manufacturing and the departure of the black middle class, not discrimination alone, produced concentrated urban poverty, which made class a live variable inside the study of race and drew fire from every direction.")
w("massey-denton", "American Apartheid", "Douglas Massey and Nancy Denton", 1993, "1993", "rac urb smt", "net", "wilson-truly-disadvantaged",
  "Measured segregation across five dimensions and showed black hypersegregation was distinct in kind from anything other groups experienced, and that it was engineered by lending and real estate practice.")
w("anderson-streetwise", "Streetwise", "Elijah Anderson", 1990, "1990", "rac urb net", "blk", "liebow-tallys-corner",
  "Fieldwork on a boundary between a gentrifying district and a poor black one, on how strangers read each other for danger, which is where the everyday management of racial fear gets described rather than assumed.")
w("hochschild-second-shift", "The Second Shift", "Arlie Hochschild", 1989, "1989", "gen fam cls", "fem", "hochschild-managed-heart",
  "Time diaries showing that women who took paid work kept most of the housework, so the revolution stalled inside the home, and the gap between what couples said and what they did is the finding.")
w("crenshaw-intersectionality", "Demarginalizing the Intersection of Race and Sex", "Kimberle Crenshaw", 1989, "1989", "gen rac thy", "fem", "hartmann-unhappy carmichael-hamilton",
  "Black women lost discrimination cases because courts required them to be harmed as women or as blacks, which showed that categories treated as additive miss the position that exists only at the crossing.")
w("collins-black-feminist", "Black Feminist Thought", "Patricia Hill Collins", 1990, "1990", "gen rac knw", "fem", "crenshaw-intersectionality smith-everyday-world",
  "Argued that a group at the bottom of several hierarchies has an angle on the whole structure that those above it cannot get, which is standpoint epistemology given a specific and defensible subject.")
w("butler-gender-trouble", "Gender Trouble", "Judith Butler", 1990, "1990", "gen thy", "str", "foucault-histoire-sexualite rubin-traffic",
  "Gender treated as something done repeatedly rather than something possessed, which dissolves the category the movement had organised around and set off a fight about whether that helps anyone.")
w("connell-masculinities", "Masculinities", "Raewyn Connell", 1995, "1995", "gen cls", "fem", "butler-gender-trouble hartmann-unhappy",
  "Hegemonic masculinity named as a pattern most men do not embody but all are measured against, which lets the study of men become sociology rather than a complaint about the absence of one.")
w("sassen-global-city", "The Global City", "Saskia Sassen", 1991, "1991", "urb cls", "gbl", "wallerstein-modern-system park-city",
  "New York, London and Tokyo analysed as the control points of a dispersed production system, which explains why the same cities have both the highest incomes and a large low-wage service population serving them.")
w("harvey-postmodernity", "The Condition of Postmodernity", "David Harvey", 1989, "1989", "urb thy cls", "mrx", "wallerstein-modern-system marx-capital-soc",
  "Cultural change since 1970 explained by a shift to flexible accumulation and by the compression of space and time that capital needed, which is a materialist account of a phenomenon everyone else was treating as a mood.")
w("beck-risk-society", "Risikogesellschaft", "Ulrich Beck", 1986, "1986", "knw ord", "ger", "weber-science-vocation",
  "Published weeks before Chernobyl, arguing that industrial society now distributes hazards it produced itself, and that these do not respect class or border, so politics reorganises around the management of manufactured uncertainty.")
w("putnam-making-democracy", "Making Democracy Work", "Robert Putnam", 1993, "1993", "net ord thy", "usa", "tocqueville-democracy coleman-social-capital",
  "Twenty years comparing Italian regional governments to find that performance tracked civic association going back centuries, which is a strong claim about path dependence and the one that launched social capital as a policy word.")
w("putnam-bowling-alone", "Bowling Alone", "Robert Putnam", 2000, "2000", "net ord", "usa", "putnam-making-democracy",
  "Membership of every kind of American association fell from the 1960s, and Putnam pinned most of it on television and generational replacement, which made civic decline a measurable national anxiety.")
w("sampson-collective-efficacy", "Neighborhoods and Violent Crime", "Robert Sampson, Stephen Raudenbush and Felton Earls", 1997, "1997", "urb dvc smt", "net", "park-city wilson-truly-disadvantaged",
  "Surveyed hundreds of Chicago neighbourhoods to show that willingness of residents to intervene predicts violence better than poverty does, which gave the Chicago tradition a measurable mechanism at last.")
w("wacquant-body-soul", "Corps et ame", "Loic Wacquant", 2000, "2000", "urb rac smt", "fre", "bourdieu-outline anderson-streetwise",
  "Three years training in a Chicago boxing gym, written to show that a skill lives in a body rather than in rules, which is habitus demonstrated rather than asserted.")
w("swidler-culture-action", "Culture in Action", "Ann Swidler", 1986, "1986", "knw thy", "usa", "bourdieu-outline",
  "Culture works as a toolkit of strategies rather than as a set of ends, which explains why people hold beliefs they do not act on and why culture matters most in unsettled times.")
w("zelizer-pricing-child", "Pricing the Priceless Child", "Viviana Zelizer", 1985, "1985", "fam knw", "usa", "granovetter-embeddedness",
  "Between 1870 and 1930 children went from economically useful to economically worthless and emotionally priceless, traced through insurance, adoption and wrongful death awards, which shows a market being reshaped by a change in meaning.")
w("bourdieu-forms-capital", "The Forms of Capital", "Pierre Bourdieu", 1986, "1986", "cls knw", "fre", "bourdieu-distinction",
  "Economic, cultural and social capital set out as convertible currencies, which is the apparatus that lets stratification research handle advantages that never appear in an income figure.")

# ---------------------------------------------------------------------- the present ----
w("wacquant-punishing-poor", "Punir les pauvres", "Loic Wacquant", 2004, "2004", "dvc cls rac", "fre", "foucault-surveiller wilson-truly-disadvantaged",
  "Argues that the American welfare rollback and the prison expansion are one policy with two hands, managing the same population, which links the retreat of one state capacity to the growth of another.")
w("western-punishment", "Punishment and Inequality in America", "Bruce Western", 2006, "2006", "dvc cls rac", "net", "wacquant-punishing-poor massey-denton",
  "Quantified mass incarceration as a life stage for black men without a high school diploma and showed that hiding these men from labour statistics had flattered every measure of American progress.")
w("alexander-new-jim-crow", "The New Jim Crow", "Michelle Alexander", 2010, "2010", "rac dvc", "blk", "western-punishment carmichael-hamilton",
  "Argued the drug war rebuilt a legal caste system by attaching lifelong civil disabilities to a felony record, which took an academic literature into public argument and changed the politics of sentencing.")
w("bonilla-silva-racism", "Racism without Racists", "Eduardo Bonilla-Silva", 2003, "2003", "rac knw", "blk", "carmichael-hamilton",
  "Interviews showing how people explain racial inequality through abstract liberalism and cultural difference while disavowing prejudice, which is how a system persists once open defence of it becomes unsayable.")
w("desmond-evicted", "Evicted", "Matthew Desmond", 2016, "2016", "urb cls fam", "usa", "gans-urban-villagers wilson-truly-disadvantaged",
  "A year with tenants and landlords in Milwaukee showing eviction as a cause of poverty rather than a symptom, and it moved housing instability from an unmeasured background condition to a national dataset.")
w("edin-lein-making-ends", "Making Ends Meet", "Kathryn Edin and Laura Lein", 1997, "1997", "cls fam gen", "usa", "liebow-tallys-corner",
  "Budgets from hundreds of welfare and low-wage mothers showing that neither benefits nor the available wages covered survival, which is the evidence that reframed the welfare debate about incentives as a question about arithmetic.")
w("lareau-unequal-childhoods", "Unequal Childhoods", "Annette Lareau", 2003, "2003", "fam cls knw", "usa", "bourdieu-reproduction",
  "Following twelve families in detail found middle-class parents cultivating children through scheduled activity and negotiation while working-class parents let them grow, producing a sense of entitlement that pays off in institutions.")
w("chetty-opportunity", "Where is the Land of Opportunity?", "Raj Chetty and others", 2014, "2014", "cls urb smt", "net", "sampson-collective-efficacy massey-denton",
  "Tax records for millions of children showed intergenerational mobility varies enormously by county and correlates with segregation and family structure, which put administrative data at the centre of stratification research.")
w("hochschild-strangers", "Strangers in Their Own Land", "Arlie Hochschild", 2016, "2016", "mov knw", "usa", "hochschild-second-shift",
  "Five years with Louisiana Tea Party supporters living in a chemical corridor, reconstructing the deep story that makes their politics coherent to them, published as the same electorate surprised the country.")
w("vaisey-dual-process", "Motivation and Justification", "Stephen Vaisey", 2009, "2009", "knw smt thy", "usa", "swidler-culture-action bourdieu-outline",
  "Argues that people act on fast intuition and then narrate reasons, so interview accounts and behaviour diverge systematically, which is a methodological warning aimed at half the discipline's evidence.")
w("watts-strogatz", "Collective Dynamics of Small-World Networks", "Duncan Watts and Steven Strogatz", 1998, "1998", "net smt", "net", "granovetter-weak-ties",
  "A few random long ties are enough to make a large clustered network small, which gave a mechanism for the six degrees result and pulled physicists into the study of social structure.")
w("centola-diffusion", "The Spread of Behavior in an Online Social Network Experiment", "Damon Centola", 2010, "2010", "net smt", "net", "watts-strogatz granovetter-weak-ties",
  "Built artificial networks online to show that behaviours needing social reinforcement spread better through clustered ties than through weak ones, which is the first true experiment on network structure and reverses the usual advice.")
w("lazer-computational", "Computational Social Science", "David Lazer and others", 2009, "2009", "smt net", "net", "watts-strogatz",
  "The announcement that phone, email and platform traces make behaviour observable at population scale, together with the warning that the data belongs to companies and the access will be conditional, which is exactly what happened.")
w("salganik-bit-by-bit", "Bit by Bit", "Matthew Salganik", 2018, "2018", "smt", "net", "lazer-computational vaisey-dual-process",
  "The working manual for doing social research with digital traces, including the music lab experiment showing that success in a cultural market is largely a matter of what early listeners happened to see others choose.")
w("mcpherson-social-isolation", "Social Isolation in America", "Miller McPherson, Lynn Smith-Lovin and Matthew Brashears", 2006, "2006", "net ord", "net", "putnam-bowling-alone",
  "Reported a sharp fall in the number of people Americans discuss important matters with, was contested on instrument effects, and the argument over it is a useful case of how a headline social fact gets built and challenged.")
w("bourgois-respect", "In Search of Respect", "Philippe Bourgois", 1995, "1995", "urb dvc rac", "usa", "anderson-streetwise liebow-tallys-corner",
  "Five years living in East Harlem among crack dealers, showing them as entrepreneurs excluded from an office economy whose deference rules they refuse, and it is the clearest case of street culture as a response to a labour market.")
w("venkatesh-gang-leader", "Gang Leader for a Day", "Sudhir Venkatesh", 2008, "2008", "urb dvc smt", "chi", "whyte-street-corner bourgois-respect",
  "Chicago housing project fieldwork including a gang's actual accounts, which showed most members earned below minimum wage, and it also exposed how much an ethnographer depends on one protector.")
w("goffman-alice-on-run", "On the Run", "Alice Goffman", 2014, "2014", "dvc urb rac", "usa", "venkatesh-gang-leader western-punishment",
  "Six years with young men in Philadelphia managing outstanding warrants, showing how policing itself organises daily life, and the dispute over its verification became the discipline's argument about what ethnography can claim.")
w("zuboff-surveillance-soc", "The Age of Surveillance Capitalism", "Shoshana Zuboff", 2019, "2019", "knw org", "usa", "foucault-surveiller harvey-postmodernity",
  "Behavioural data taken as free raw material and sold as prediction, described as a new form of accumulation whose object is to modify behaviour at scale rather than to serve the user.")
w("noble-algorithms", "Algorithms of Oppression", "Safiya Umoja Noble", 2018, "2018", "rac knw", "blk", "bonilla-silva-racism collins-black-feminist",
  "Search results for black girls returned pornography, and Noble traced the mechanism to advertising markets rather than to malice, which is institutional racism located inside a ranking function.")
w("eubanks-automating", "Automating Inequality", "Virginia Eubanks", 2018, "2018", "cls org dvc", "usa", "noble-algorithms wacquant-punishing-poor",
  "Case studies of benefits eligibility and child welfare scoring showing that automated systems are tested on the poor first because they cannot refuse, which makes them the pilot population for tools later used on everyone.")
w("pugh-tumbleweed", "The Tumbleweed Society", "Allison Pugh", 2015, "2015", "cls fam gen", "usa", "hochschild-managed-heart",
  "Interviews about insecure work found people expecting no loyalty from employers while holding themselves to total commitment at home, which is the moral accounting that makes precarity survivable.")
w("silva-coming-up-short", "Coming Up Short", "Jennifer Silva", 2013, "2013", "cls fam knw", "usa", "lareau-unequal-childhoods hochschild-managed-heart",
  "Working-class young adults with no path to the old markers of adulthood build a private therapeutic self instead, which is how a structural failure gets experienced and narrated as a personal one.")
w("small-unanticipated-gains", "Unanticipated Gains", "Mario Luis Small", 2009, "2009", "net urb fam", "usa", "coleman-social-capital burt-structural-holes",
  "Childcare centres generate ties among mothers who would not otherwise meet, which shows social capital is produced by the organisations people are routinely in rather than by their sociability.")
w("khan-privilege", "Privilege", "Shamus Khan", 2011, "2011", "cls knw", "usa", "bourdieu-distinction lareau-unequal-childhoods",
  "A year teaching at his own former boarding school, where the elite now presents itself as open and hard-working rather than as born, which is a change in the justification of privilege and not in its transmission.")
w("rivera-pedigree", "Pedigree", "Lauren Rivera", 2015, "2015", "cls org", "usa", "khan-privilege bourdieu-forms-capital",
  "Watched elite banks and law firms hire, and found interviewers selecting on cultural similarity and leisure pursuits while believing they were selecting on merit, which is reproduction observed at the point of decision.")
w("cottom-lower-ed", "Lower Ed", "Tressie McMillan Cottom", 2017, "2017", "cls rac org", "blk", "collins-black-feminist bourdieu-forms-capital",
  "For-profit colleges analysed as an industry that grows precisely where good jobs and public education have withdrawn, so the students are making a rational bet in a market designed around their lack of alternatives.")
w("mounk-goffman-media", "Talking to Strangers", "Danielle Allen", 2004, "2004", "rac ord net", "usa", "myrdal-dilemma goffman-presentation",
  "Reads the photograph of Little Rock to argue that democratic citizenship among strangers requires a habit of trust that segregation destroyed and that formal desegregation did not restore.")
w("beckert-imagined-futures", "Imagined Futures", "Jens Beckert", 2016, "2016", "knw org thy", "ger", "granovetter-embeddedness beck-risk-society",
  "Capitalism runs on fictional expectations about a future nobody can know, so narratives and forecasts are causal rather than decorative, which is economic sociology taking uncertainty seriously.")
w("piketty-soc", "Capital et ideologie", "Thomas Piketty", 2019, "2019", "cls knw thy", "his", "bourdieu-distinction wallerstein-modern-system",
  "Inequality across societies presented as always resting on a justifying story about merit or property, which puts ideology back at the centre of stratification and makes the question political rather than technical.")
w("emirbayer-relational", "Manifesto for a Relational Sociology", "Mustafa Emirbayer", 1997, "1997", "thy net", "net", "granovetter-embeddedness bourdieu-outline",
  "Argues the discipline keeps treating entities as prior to relations when the relation is what is real, which is the theoretical statement behind the network turn and the strongest attack on variable-based reasoning.")
w("latour-reassembling", "Reassembling the Social", "Bruno Latour", 2005, "2005", "thy knw net", "str", "garfinkel-ethnomethodology emirbayer-relational",
  "Denies that the social is a substance available to explain anything, and insists on tracing associations including those with objects, which is either a renewal of the discipline or an exit from it depending on who is reading.")
w("burawoy-public-sociology", "For Public Sociology", "Michael Burawoy", 2005, "2005", "thy", "mrx", "mills-imagination",
  "A presidential address dividing the discipline into professional, critical, policy and public work, delivered as an argument that a field paid to describe inequality has an obligation to address someone outside itself.")

SCALE = [
    (1300, 1830, 0.30),
    (1830, 1890, 4.00),
    (1890, 1920, 12.0),
    (1920, 1945, 16.0),
    (1945, 1965, 20.0),
    (1965, 1980, 24.0),
    (1980, 2000, 26.0),
    (2000, 2030, 26.0),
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
            "title": "The Map of Sociology",
            "gutter": "kind of question",
            "lede": ("A society treated as an object with structure of its own. Time runs left to right, "
                     "one lane per kind of question, and an arrow means the later work read the earlier "
                     "one. The line each entry carries is the condition in the world that made it appear "
                     "when it did."),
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
