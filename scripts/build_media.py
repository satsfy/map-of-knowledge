#!/usr/bin/env python3
"""Builds frontend/data/media.json, the chronological map of communication and
media.

Every row is a document about how a message gets from one person to many.
Rhetorics, printing controversies, journalism codes, propaganda analyses,
audience studies, semiotics, medium theory, political economy of ownership,
network research and the current literature on platforms.

Time runs left to right, one lane per kind of question, edges pointing from a
work to the works it drew on. Each row carries a `why`: the condition in the
world that made that document appear when it did.

Run:  python3 scripts/build_media.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "frontend" / "data" / "media.json"

FIELDS = [
    ("rhe", "Rhetoric & Persuasion",    "how to move an audience on purpose"),
    ("prt", "Print & the Public",       "what happens when copies become cheap"),
    ("jrn", "Journalism & the News",    "the trade that decides what happened"),
    ("pro", "Propaganda & Influence",   "communication run as an operation"),
    ("aud", "Audience & Effects",       "what it actually does to the people receiving it"),
    ("sem", "Sign & Meaning",           "how a message carries what it carries"),
    ("cui", "Culture Industry",         "entertainment produced on an industrial basis"),
    ("med", "Medium & Technology",      "the claim that the channel is the message"),
    ("own", "Ownership & Institutions", "who holds the transmitter"),
    ("pcm", "Political Communication",  "campaigns, publics and opinion"),
    ("vis", "Image, Film & the Visual", "the picture as an argument"),
    ("plt", "Networks & Platforms",     "many to many, and who runs the pipes"),
    ("flw", "Global Flows",             "whose culture moves which way"),
]

TRADITIONS = {
    "anc": "Ancient Rhetoric",
    "prs": "Print & Enlightenment",
    "chi": "Chicago & Pragmatist",
    "mas": "Mass Communication Research",
    "frk": "Frankfurt School",
    "sms": "Semiotics & Structuralism",
    "tor": "Toronto Medium Theory",
    "cus": "Cultural Studies",
    "pem": "Political Economy of Media",
    "fem": "Feminist & Queer",
    "pos": "Postcolonial & Global",
    "nts": "Network & Internet Studies",
    "jos": "Journalism Studies",
    "mps": "Media Psychology",
    "sts": "Science & Technology Studies",
}

ERAS = [
    ("oral", "Speech and the Scroll", -450, 1450,
     "Communication at scale means one man in front of a crowd, so the theory of it is a theory of speaking. Athens invents rhetoric because a citizen has to plead his own case, Rome turns it into the core of education, and the church spends a millennium arguing about how a text should be read and who is allowed to read it."),
    ("print", "Print", 1450, 1800,
     "Movable type makes identical copies cheap, and within seventy years it has broken the church's monopoly on interpretation. States respond with licensing and censorship, the counter-argument for a free press is written, and coffee houses and newspapers produce something that begins to behave like a public."),
    ("masspress", "The Mass Press", 1800, 1920,
     "Steam presses, cheap paper, the telegraph and universal schooling produce a newspaper sold to millions and paid for by advertising. The reporter becomes a profession with a code, the crowd becomes something to be feared and studied, and photography and film arrive as evidence and as spectacle."),
    ("propag", "Propaganda", 1920, 1945,
     "Two states discover during one war that populations can be moved by coordinated messaging, and the men who ran those campaigns write the manuals afterwards. Radio puts a voice in every house, and the study of what it does to listeners begins with money from broadcasters and foundations that want to know."),
    ("effects", "Effects", 1945, 1965,
     "American social science tries to measure what media do with surveys and experiments and keeps finding less than expected, which produces the limited effects settlement. Meanwhile exiles from Germany argue that the whole apparatus is doing something the surveys are not built to see."),
    ("medium", "Medium and Meaning", 1965, 1990,
     "Two attacks on the effects tradition at once. One says the channel itself reorganises a society regardless of content, the other says a message is a code that an audience decodes from its own position. Ownership becomes a subject, and the flow of programmes from a few countries to everyone else becomes a political question."),
    ("network", "The Network", 1990, 2010,
     "Many-to-many communication arrives at consumer prices, the audience starts producing, and the assumptions of the whole field about scarcity, gatekeeping and one-way flow have to be rewritten while the newspaper business collapses underneath them."),
    ("platform", "Platforms", 2010, 2030,
     "A handful of firms own the distribution, ranking is done by systems nobody can inspect, and attention becomes the thing being sold. The field argues about whether the effects are large and about whether anyone outside the companies can measure them at all."),
]

W = []
def w(i, t, a, y, d, f, tr, inf, why):
    W.append(dict(i=i, t=t, a=a, y=y, d=d, f=f.split(), tr=tr,
                  inf=inf.split() if inf else [], why=why))


# ---------------------------------------------------------------- speech and the scroll ----
w("gorgias-helen", "Encomium of Helen", "Gorgias", -414, "c. 414 BC", "rhe", "anc", "",
  "A sophist argued that speech is a powerful lord that can compel the soul as a drug compels the body, and used the defence of Helen to demonstrate that any position can be made persuasive, which is the claim Plato spent his life attacking.")
w("plato-phaedrus", "Phaedrus", "Plato", -370, "c. 370 BC", "rhe med", "anc", "gorgias-helen",
  "Contains the complaint that writing produces forgetfulness and the appearance of wisdom without the substance, which is the first argument that a medium changes the mind of its user and it is made against the newest technology of the day.")
w("aristotle-rhetoric", "Rhetoric", "Aristotle", -340, "c. 340 BC", "rhe aud", "anc", "gorgias-helen plato-phaedrus",
  "Persuasion analysed as character, emotion and argument, with a full account of what different audiences believe and want, which makes it the first systematic study of an audience as a variable.")
w("cicero-de-oratore", "De Oratore", "Cicero", -55, "55 BC", "rhe", "anc", "aristotle-rhetoric",
  "Written by the republic's best speaker as its politics collapsed, arguing that an orator must know everything, which is the case for rhetoric as general education and it is what Roman schooling then became.")
w("quintilian-institutio", "Institutio Oratoria", "Quintilian", 95, "c. 95", "rhe", "anc", "cicero-de-oratore",
  "A twelve-book curriculum for producing a good man skilled in speaking, written under an emperor where public speech had no political function left, which is a syllabus outliving the thing it was for.")
w("augustine-doctrina", "De Doctrina Christiana", "Augustine", 426, "426", "rhe sem", "anc", "cicero-de-oratore",
  "A trained rhetorician working out how a Christian should read a text and then preach it, with a theory of signs that is the earliest sustained semiotics in the Latin tradition.")
w("dunhuang-diamond-sutra", "The Diamond Sutra print", "Wang Jie", 868, "868", "med prt", "anc", "",
  "The oldest dated printed book, made in China to be given away for free merit six centuries before Gutenberg, which shows that printing alone does not produce a reformation without the rest of the conditions.")
w("al-jahiz-bayan", "Kitab al-Bayan wa-l-Tabyin", "al-Jahiz", 860, "c. 860", "rhe prt", "anc", "",
  "A Basran writer in a bookselling culture set out Arabic eloquence for a reading public rather than a listening one, which is what rhetoric becomes when a manuscript trade already exists.")

# ------------------------------------------------------------------------------- print ----
w("gutenberg-bible", "The 42-line Bible", "Johannes Gutenberg", 1455, "1455", "med prt", "prs", "dunhuang-diamond-sutra",
  "Movable metal type, an oil-based ink and a wine press adapted to paper, financed by a loan that ruined him, and the identical copy is the invention rather than the book.")
w("luther-95-theses", "Disputatio pro declaratione virtutis indulgentiarum", "Martin Luther", 1517, "1517", "prt pro", "prs", "gutenberg-bible",
  "An academic notice in Latin was translated, printed and distributed across Germany within weeks without its author's intention, which is the first demonstration that print can turn a local dispute into a mass movement.")
w("index-librorum", "Index Librorum Prohibitorum", "the Roman Inquisition", 1559, "1559", "own prt", "prs", "luther-95-theses",
  "A list of forbidden books issued because the church had discovered it could no longer control interpretation by controlling the pulpit, which is censorship arriving as the direct answer to cheap copies.")
w("areopagitica", "Areopagitica", "John Milton", 1644, "1644", "prt own", "prs", "index-librorum",
  "Written against a licensing order passed by the parliament Milton supported, arguing that truth wins an open encounter, and the pamphlet exempted Catholics from the freedom it demanded.")
w("acta-diurna-gazettes", "Relation aller Fuernemmen und gedenckwuerdigen Historien", "Johann Carolus", 1605, "1605", "jrn prt", "prs", "gutenberg-bible",
  "A Strasbourg printer who had been copying newsletters by hand for wealthy subscribers started printing them weekly instead, which is the first newspaper and it exists because manuscript copying was the bottleneck.")
w("addison-spectator", "The Spectator", "Joseph Addison and Richard Steele", 1711, "1711", "prt pcm", "prs", "acta-diurna-gazettes",
  "A daily essay written to bring philosophy out of the closet into the coffee houses, which is where a commercial press starts deliberately manufacturing a polite reading public rather than serving one.")
w("cato-letters", "Cato's Letters", "John Trenchard and Thomas Gordon", 1720, "1720", "prt pcm", "prs", "areopagitica",
  "Written after the South Sea collapse, arguing that free speech is the bulwark of liberty and that public men must be exposed, and the American colonists quoted it more than they quoted Locke.")
w("zenger-trial", "A Brief Narrative of the Case and Trial of John Peter Zenger", "James Alexander", 1736, "1736", "jrn own", "prs", "cato-letters",
  "A New York printer acquitted of seditious libel because the jury accepted that truth is a defence, which is a legal result achieved against the judge's instruction and became the founding story American journalism tells about itself.")
w("wilkes-north-briton", "The North Briton, number 45", "John Wilkes", 1763, "1763", "pcm prt", "prs", "cato-letters",
  "An attack on the king's speech that produced general warrants, riots and the eventual right to report parliamentary debates, which is press freedom won by a scandalous MP rather than by an argument.")

# -------------------------------------------------------------------------- the mass press ----
w("tocqueville-press", "De la democratie en Amerique, on newspapers", "Alexis de Tocqueville", 1835, "1835", "pcm prt", "prs", "addison-spectator",
  "Observed that in a country of equals with no fixed authority, the newspaper is what allows scattered people to act together, so a democracy necessarily multiplies its papers.")
w("penny-press-sun", "The New York Sun", "Benjamin Day", 1833, "1833", "jrn own cui", "chi", "acta-diurna-gazettes",
  "Sold for a cent on the street rather than by subscription and paid for by advertising, which changed the customer from the reader to the advertiser and made the content follow the crowd.")
w("associated-press-founding", "The Associated Press dispatch style", "New York publishers", 1848, "1848", "jrn med", "jos", "penny-press-sun",
  "A cooperative formed to share telegraph costs had to write copy acceptable to papers of every party, and the flat impersonal wire style that resulted is where objectivity begins as an accounting convenience.")
w("brady-photographs", "The Dead of Antietam", "Mathew Brady studio", 1862, "1862", "vis jrn", "chi", "",
  "Photographs of unburied corpses exhibited in a New York gallery brought the reality of a battlefield into a city for the first time, and the images were also arranged and the bodies sometimes moved.")
w("lebon-crowd-media", "Psychologie des foules", "Gustave Le Bon", 1895, "1895", "aud pro", "mas", "",
  "Argued that a crowd loses individual judgement and can be led by images and repeated assertion, which is bad psychology and was read carefully by every propagandist and advertiser of the next fifty years.")
w("tarde-opinion", "L'opinion et la foule", "Gabriel Tarde", 1901, "1901", "pcm aud", "mas", "lebon-crowd-media",
  "Answered Le Bon by distinguishing the crowd from the public, which is created by newspapers and exists only through reading, and traced opinion from conversation through the press to politics.")
w("scott-psychology-advertising", "The Psychology of Advertising", "Walter Dill Scott", 1908, "1908", "aud pro cui", "mps", "lebon-crowd-media",
  "A Wundt-trained psychologist sold suggestion and association to American advertisers, which is the first systematic attempt to build persuasion on laboratory results and it created a market for effects research.")
w("griffith-birth-nation", "The Birth of a Nation", "David Wark Griffith", 1915, "1915", "vis pro cui", "chi", "brady-photographs",
  "The film that established the grammar of narrative cinema and did it in the service of a lie about Reconstruction that revived the Klan, which is the clearest case anywhere of technique and content being separable and inseparable at once.")
w("park-immigrant-press", "The Immigrant Press and Its Control", "Robert Park", 1922, "1922", "flw jrn", "chi", "tarde-opinion",
  "A former reporter turned sociologist found that foreign-language papers helped immigrants become American rather than keeping them apart, which is the first serious empirical study of a media institution.")
w("dewey-public-problems", "The Public and Its Problems", "John Dewey", 1927, "1927", "pcm prt", "chi", "lippmann-public-opinion",
  "Dewey's answer to Lippmann, that a public is created by communication and conversation rather than being a fixed body to be informed, so the task is improving the conditions of debate rather than replacing it with experts.")
w("lippmann-public-opinion", "Public Opinion", "Walter Lippmann", 1922, "1922", "pcm jrn aud", "jos", "lebon-crowd-media park-immigrant-press",
  "Written by a man who had run wartime propaganda, arguing that citizens act on the pictures in their heads rather than on the world, and concluding that democracy needs expert intelligence bureaus because the press cannot supply what the theory requires.")

# --------------------------------------------------------------------------- propaganda ----
w("bernays-propaganda", "Propaganda", "Edward Bernays", 1928, "1928", "pro pcm", "mas", "lippmann-public-opinion",
  "Freud's nephew, who had worked on the American war committee, wrote that the conscious manipulation of the masses is an invisible government and a necessary feature of democracy, and he meant it as a business proposition.")
w("lasswell-propaganda-technique", "Propaganda Technique in the World War", "Harold Lasswell", 1927, "1927", "pro aud", "mas", "lippmann-public-opinion",
  "The first systematic content analysis of a propaganda campaign, which turned the material of persuasion into countable units and gave the field its method before it had a theory.")
w("hitler-mein-kampf-propaganda", "Mein Kampf, on war propaganda", "Adolf Hitler", 1925, "1925", "pro", "mas", "lebon-crowd-media",
  "Two chapters arguing that propaganda must aim at the least intelligent, repeat a few points endlessly and never concede anything, drawn from reading British wartime material and stated as an operational doctrine.")
w("cantril-invasion-mars", "The Invasion from Mars", "Hadley Cantril", 1940, "1940", "aud pro", "mas", "lasswell-propaganda-technique",
  "Interviews with people who panicked at the Welles broadcast found that susceptibility depended on whether they checked other sources, which is the first study to show an audience is differentiated rather than a mass.")
w("lazarsfeld-peoples-choice", "The People's Choice", "Paul Lazarsfeld, Bernard Berelson and Hazel Gaudet", 1944, "1944", "aud pcm", "mas", "cantril-invasion-mars",
  "A panel survey through the 1940 campaign found almost nobody changed their vote because of media, and that influence ran through opinion leaders in conversation, which produced the two-step flow and the limited effects settlement.")
w("horkheimer-adorno-culture", "Dialektik der Aufklaerung, the culture industry", "Max Horkheimer and Theodor Adorno", 1944, "1944", "cui pro", "frk", "bernays-propaganda",
  "Written in Los Angeles exile, arguing that film and radio produce standardised products that sell people their own pacification, and that the freedom offered is the freedom to choose what is always the same.")
w("innis-empire-communications", "Empire and Communications", "Harold Innis", 1950, "1950", "med own flw", "tor", "",
  "An economic historian of the fur trade argued that empires organised around durable media control time and those on light media control space, which is the founding claim that the channel shapes the polity.")
w("shannon-weaver-communication", "The Mathematical Theory of Communication", "Claude Shannon and Warren Weaver", 1949, "1949", "med sem", "mas", "",
  "A transmission model built for telephone engineering, source, encoder, channel, noise, receiver, which had nothing to do with meaning and became the diagram in every communication textbook for forty years.")

# ------------------------------------------------------------------------------ effects ----
w("hovland-communication-persuasion", "Communication and Persuasion", "Carl Hovland and others", 1953, "1953", "aud pro", "mps", "lasswell-propaganda-technique",
  "Wartime experiments on army training films continued at Yale, isolating source credibility, order of argument and fear appeals, which is persuasion turned into a laboratory variable.")
w("katz-lazarsfeld-personal", "Personal Influence", "Elihu Katz and Paul Lazarsfeld", 1955, "1955", "aud plt", "mas", "lazarsfeld-peoples-choice",
  "Interviews with Decatur women traced influence on fashion and voting through friends rather than through media, confirming the two-step flow and putting interpersonal networks at the centre of the field.")
w("klapper-effects", "The Effects of Mass Communication", "Joseph Klapper", 1960, "1960", "aud", "mas", "katz-lazarsfeld-personal",
  "Summarised two decades to conclude that media mostly reinforce existing positions, which was written by a researcher who then went to work for CBS and became the industry's standard defence.")
w("wright-mills-mass-society", "The Power Elite, on the mass society", "Charles Wright Mills", 1956, "1956", "own pcm", "pem", "horkheimer-adorno-culture",
  "Argues that a public of people who argue has been replaced by a mass of people who receive, and that the media supply identity and aspiration rather than information.")
w("four-theories-press", "Four Theories of the Press", "Fred Siebert, Theodore Peterson and Wilbur Schramm", 1956, "1956", "own jrn", "jos", "areopagitica",
  "Sorted world press systems into authoritarian, libertarian, social responsibility and Soviet, which is a cold war document that organised comparative media study for thirty years before being dismantled.")
w("boorstin-image", "The Image", "Daniel Boorstin", 1962, "1962", "jrn pcm vis", "jos", "lippmann-public-opinion",
  "Named the pseudo-event, something staged in order to be reported, and argued that a public trained on them prefers the copy to the thing, which is written before television news had fully arrived.")
w("mcluhan-gutenberg-galaxy", "The Gutenberg Galaxy", "Marshall McLuhan", 1962, "1962", "med prt", "tor", "innis-empire-communications",
  "Argues that phonetic literacy and then print produced the linear, individual, detached Western mind, and that electric media are dissolving it, which is a history of consciousness written from the technology up.")
w("mcluhan-understanding-media", "Understanding Media", "Marshall McLuhan", 1964, "1964", "med aud", "tor", "mcluhan-gutenberg-galaxy",
  "The medium is the message, meaning that the scale and pace a technology imposes matter more than any programme it carries, which was dismissed by social scientists and turned out to describe the next sixty years.")
w("barthes-mythologies", "Mythologies", "Roland Barthes", 1957, "1957", "sem cui vis", "sms", "",
  "Wrestling, soap powder and a photograph of a black soldier saluting read as second-order signs that make a historical arrangement look natural, which is ideology critique done on the material of the week.")
w("eco-opera-aperta", "Opera aperta", "Umberto Eco", 1962, "1962", "sem aud", "sms", "barthes-mythologies",
  "Argued that a work is completed by the reader's interpretation rather than delivering a fixed content, which is the earliest continental statement of the active audience.")

# --------------------------------------------------------------------- medium and meaning ----
w("mccombs-shaw-agenda", "The Agenda-Setting Function of Mass Media", "Maxwell McCombs and Donald Shaw", 1972, "1972", "pcm aud", "mas", "klapper-effects lippmann-public-opinion",
  "Compared what Chapel Hill voters said mattered with what the papers covered, and found the rankings matched, which rescued media effects by moving the claim from what to think to what to think about.")
w("gerbner-cultivation", "Living with Television", "George Gerbner and Larry Gross", 1976, "1976", "aud vis", "mas", "klapper-effects",
  "Heavy viewers overestimate crime and distrust strangers, which Gerbner called cultivation and explained as the slow effect of a consistent story world rather than of any one programme.")
w("noelle-neumann-spiral", "The Spiral of Silence", "Elisabeth Noelle-Neumann", 1974, "1974", "pcm aud", "mas", "lazarsfeld-peoples-choice",
  "People who believe their view is losing keep quiet, which makes it appear to lose faster, and the author's own wartime record is part of why the theory is read as being about how a consensus is manufactured.")
w("hall-encoding-decoding", "Encoding and Decoding in the Television Discourse", "Stuart Hall", 1973, "1973", "sem aud cui", "cus", "barthes-mythologies horkheimer-adorno-culture",
  "A message is encoded with a preferred meaning and decoded from the viewer's own position, dominant, negotiated or oppositional, which reopens the audience without giving up the claim that the message has a politics.")
w("morley-nationwide", "The Nationwide Audience", "David Morley", 1980, "1980", "aud cui", "cus", "hall-encoding-decoding",
  "Showed different occupational groups watching the same programme and reading it differently, which is Hall's model tested and the start of ethnographic audience research.")
w("williams-television", "Television, Technology and Cultural Form", "Raymond Williams", 1974, "1974", "med cui", "cus", "mcluhan-understanding-media",
  "Attacks McLuhan's determinism by showing broadcasting was shaped by the social needs of a mobile privatised society, and names flow, the continuous sequence that a viewer actually experiences instead of discrete programmes.")
w("smythe-audience-commodity", "Communications, Blindspot of Western Marxism", "Dallas Smythe", 1977, "1977", "own cui aud", "pem", "horkheimer-adorno-culture",
  "Argued that the product of commercial broadcasting is the audience, sold to advertisers, and that watching is therefore work, which is the single most useful idea for understanding what platforms later did.")
w("schiller-mass-communications", "Mass Communications and American Empire", "Herbert Schiller", 1969, "1969", "flw own pro", "pem", "innis-empire-communications",
  "Documented how American broadcasting, advertising and satellite policy carried commercial media systems abroad, which set the terms of the cultural imperialism argument and of the demand for a new information order.")
w("nwico-macbride", "Many Voices, One World", "Sean MacBride and others", 1980, "1980", "flw own", "pos", "schiller-mass-communications",
  "A UNESCO commission on the imbalance of news flow between north and south, which produced a call for a new information order and caused the United States and Britain to leave the organisation over it.")
w("tuchman-making-news", "Making News", "Gaye Tuchman", 1978, "1978", "jrn own", "jos", "associated-press-founding",
  "Newsroom fieldwork showing that objectivity is a set of routines protecting reporters from complaint, and that the news net is cast where officials already are, so it catches official events.")
w("gans-deciding-whats-news", "Deciding What's News", "Herbert Gans", 1979, "1979", "jrn", "jos", "tuchman-making-news",
  "Ten years inside network newsrooms and magazines, identifying the enduring values behind supposedly neutral selection, altruistic democracy, responsible capitalism, small-town pastoralism.")
w("hall-policing-crisis", "Policing the Crisis", "Stuart Hall and others", 1978, "1978", "cui pcm jrn", "cus", "hall-encoding-decoding",
  "Traces a mugging panic from a single crime through press amplification to a shift in policing, which is the model for how a moral panic manufactures consent for authority it did not previously have.")
w("cohen-folk-devils", "Folk Devils and Moral Panics", "Stanley Cohen", 1972, "1972", "aud jrn", "cus", "",
  "The mods and rockers coverage examined to show that reporting created the confrontation it described, which named the moral panic and gave it a sequence that can be checked against any later case.")
w("mulvey-visual-pleasure", "Visual Pleasure and Narrative Cinema", "Laura Mulvey", 1975, "1975", "vis cui sem", "fem", "barthes-mythologies",
  "Classical Hollywood analysed as constructing a male look at a female object, which is a psychoanalytic argument that changed how films were taught more thoroughly than any empirical finding.")
w("radway-reading-romance", "Reading the Romance", "Janice Radway", 1984, "1984", "aud cui", "fem", "morley-nationwide",
  "Interviews with romance readers found the act of taking time for oneself mattered as much as the plots, which complicates both the dismissal of the genre and the celebration of the active audience.")
w("ang-watching-dallas", "Het geval Dallas", "Ien Ang", 1985, "1985", "aud flw cui", "cus", "radway-reading-romance nwico-macbride",
  "Letters from Dutch viewers about an American soap show them enjoying it while disowning it, which is what cultural imperialism actually looks like at the level of a living room.")
w("meyrowitz-no-sense-place", "No Sense of Place", "Joshua Meyrowitz", 1985, "1985", "med aud", "tor", "mcluhan-understanding-media",
  "Combines medium theory with Goffman to argue that television merged social situations that used to be separate, which is why children saw adult behaviour and authority lost its backstage.")
w("postman-amusing", "Amusing Ourselves to Death", "Neil Postman", 1985, "1985", "med pcm cui", "tor", "mcluhan-understanding-media boorstin-image",
  "Argues that television makes entertainment the format of every subject including news and politics, and that the danger is Huxley's rather than Orwell's, which is the most quoted media argument of the decade.")
w("herman-chomsky-manufacturing", "Manufacturing Consent", "Edward Herman and Noam Chomsky", 1988, "1988", "own pro jrn", "pem", "smythe-audience-commodity lippmann-public-opinion",
  "A propaganda model in which ownership, advertising, sourcing, flak and anticommunism filter the news without any need for instruction, tested by paired comparisons of how similar atrocities were covered.")
w("habermas-strukturwandel", "Strukturwandel der Oeffentlichkeit", "Juergen Habermas", 1962, "1962", "prt pcm own", "frk", "addison-spectator horkheimer-adorno-culture",
  "The coffee house public sphere described as a real historical achievement of private people reasoning in public, and then as something the commercial press and public relations refeudalised into a stage.")

# --------------------------------------------------------------------------- the network ----
w("rheingold-virtual-community", "The Virtual Community", "Howard Rheingold", 1993, "1993", "plt", "nts", "",
  "An account from inside a Bay Area bulletin board of people who had never met caring for each other's sick children, written before the web, which set the optimistic frame that the next twenty years argued with.")
w("barlow-declaration", "A Declaration of the Independence of Cyberspace", "John Perry Barlow", 1996, "1996", "plt own", "nts", "rheingold-virtual-community",
  "Written in Davos against a new American telecommunications act, asserting that governments have no sovereignty online, which was wrong immediately and is the clearest statement of the ideology the industry was built on.")
w("lessig-code", "Code and Other Laws of Cyberspace", "Lawrence Lessig", 1999, "1999", "plt own", "nts", "barlow-declaration",
  "Answers Barlow by showing that software architecture regulates behaviour as effectively as law, so the question is who writes the code and in whose interest, which founded internet law as a field.")
w("castells-network-society", "The Rise of the Network Society", "Manuel Castells", 1996, "1996", "plt own flw", "nts", "innis-empire-communications",
  "Argues that a space of flows has been laid over the space of places, so power now lies in the switches between networks rather than in territories, which is the most ambitious synthesis the field has produced.")
w("benkler-wealth-networks", "The Wealth of Networks", "Yochai Benkler", 2006, "2006", "plt own", "nts", "lessig-code",
  "Commons-based peer production explained as a third mode alongside firms and markets, with free software and Wikipedia as the proof, written at the last moment when that looked like the direction of travel.")
w("shirky-here-comes-everybody", "Here Comes Everybody", "Clay Shirky", 2008, "2008", "plt", "nts", "benkler-wealth-networks",
  "Argues that collapsing coordination costs let groups form without organisations, which described the flash mob and the protest accurately and underrated how quickly the same tools would be captured.")
w("jenkins-convergence", "Convergence Culture", "Henry Jenkins", 2006, "2006", "cui plt aud", "cus", "morley-nationwide",
  "Fans described as participants who extend and rework a franchise across media, which is the active audience thesis arriving at the moment the industry started designing for it.")
w("boczkowski-digitizing-news", "Digitizing the News", "Pablo Boczkowski", 2004, "2004", "jrn plt", "jos", "tuchman-making-news",
  "Fieldwork in newspaper online departments through the 1990s showing that they treated the web as a way to repackage print, which is why an industry with a decade of warning still lost.")
w("mcchesney-rich-media", "Rich Media, Poor Democracy", "Robert McChesney", 1999, "1999", "own pcm", "pem", "herman-chomsky-manufacturing",
  "Documented the consolidation of American media ownership and the deregulation that permitted it, arguing that the market cannot supply the journalism a democracy needs and that this is a policy choice.")
w("thussu-international-comm", "International Communication", "Daya Kishan Thussu", 2000, "2000", "flw own", "pos", "nwico-macbride schiller-mass-communications",
  "Maps the flow of news and entertainment after satellite and deregulation, including the contra-flow from India, Brazil and the Gulf, which complicates the one-way picture the earlier literature drew.")
w("appadurai-mediascapes", "Disjuncture and Difference in the Global Cultural Economy", "Arjun Appadurai", 1990, "1990", "flw plt", "pos", "ang-watching-dallas",
  "Global culture described as five uneven flows that do not line up, with mediascapes supplying the images people use to imagine lives elsewhere, which replaces homogenisation with something harder to predict.")
w("baudrillard-simulacres", "Simulacres et simulation", "Jean Baudrillard", 1981, "1981", "sem vis", "sms", "barthes-mythologies boorstin-image",
  "The sign detaches from any referent until the map precedes the territory, which is either the sharpest account of a media-saturated culture or an unfalsifiable pose, and both readings have been sustained for forty years.")
w("chomsky-media-control", "Media Control", "Noam Chomsky", 1991, "1991", "pro pcm", "pem", "herman-chomsky-manufacturing",
  "The propaganda model restated for a general audience around the first Gulf War, which is where the argument left the academy and became the standard vocabulary of media criticism online.")

# ----------------------------------------------------------------------------- platforms ----
w("gillespie-politics-platforms", "The Politics of Platforms", "Tarleton Gillespie", 2010, "2010", "plt own", "nts", "lessig-code",
  "Shows that the word platform was chosen to suggest a neutral surface while the companies were making editorial decisions constantly, which is a naming strategy with legal and political consequences.")
w("pariser-filter-bubble", "The Filter Bubble", "Eli Pariser", 2011, "2011", "plt aud pcm", "nts", "gillespie-politics-platforms",
  "Argued that personalisation encloses each user in a self-confirming information environment, which named a real mechanism and the empirical work since has found the effect smaller and the self-selection larger.")
w("vaidhyanathan-googlization", "The Googlization of Everything", "Siva Vaidhyanathan", 2011, "2011", "plt own", "pem", "mcchesney-rich-media",
  "A private ranking function became the world's default arbiter of relevance with no public accountability, which is an infrastructure argument made before search had competitors worth naming.")
w("boyd-its-complicated", "It's Complicated", "danah boyd", 2014, "2014", "plt aud", "nts", "jenkins-convergence",
  "Interviews with American teenagers found them managing collapsed audiences and adult surveillance rather than being addicted, which is the corrective to a decade of panic written from actual fieldwork.")
w("tufekci-twitter-teargas", "Twitter and Tear Gas", "Zeynep Tufekci", 2017, "2017", "plt pcm", "nts", "shirky-here-comes-everybody",
  "Movements can now assemble a million people without building anything, and that is exactly why they collapse under pressure, which is the correction to the social media revolution literature by someone who was in the squares.")
w("noble-algorithms-media", "Algorithms of Oppression", "Safiya Umoja Noble", 2018, "2018", "plt sem", "fem", "vaidhyanathan-googlization",
  "Search results reproducing racist and sexist framing, traced to advertising markets rather than to intent, which locates discrimination in a ranking system that nobody experiences as an editorial decision.")
w("zuboff-surveillance-media", "The Age of Surveillance Capitalism", "Shoshana Zuboff", 2019, "2019", "own plt aud", "pem", "smythe-audience-commodity vaidhyanathan-googlization",
  "Behavioural surplus taken as free raw material and sold as prediction, which is Smythe's audience commodity carried to the point where the product is influence over what the user will do next.")
w("wardle-derakhshan-disorder", "Information Disorder", "Claire Wardle and Hossein Derakhshan", 2017, "2017", "pro jrn", "jos", "lasswell-propaganda-technique",
  "Separates false information spread in error, spread deliberately, and true information weaponised, which is the distinction that made the word fake news unusable in serious work.")
w("benkler-network-propaganda", "Network Propaganda", "Yochai Benkler, Robert Faris and Hal Roberts", 2018, "2018", "pro pcm plt", "nts", "benkler-wealth-networks wardle-derakhshan-disorder",
  "Four million stories mapped to show that the asymmetry in American misinformation follows the structure of the right-wing media ecosystem rather than the design of any platform, which contradicts the standard technology explanation.")
w("bail-breaking-prism", "Breaking the Social Media Prism", "Christopher Bail", 2021, "2021", "plt pcm aud", "nts", "pariser-filter-bubble",
  "Paid people to follow accounts from the other side and found their views hardened, which kills the contact hypothesis as a platform fix and points at status seeking rather than at information.")
w("gillespie-custodians", "Custodians of the Internet", "Tarleton Gillespie", 2018, "2018", "plt own", "nts", "gillespie-politics-platforms",
  "Content moderation described as the central product of a platform rather than an afterthought, done at impossible scale by underpaid contractors and by rules that cannot be published without being gamed.")
w("roberts-behind-screen", "Behind the Screen", "Sarah Roberts", 2019, "2019", "plt own", "pos", "gillespie-custodians",
  "Interviews with commercial content moderators in Manila and California, whose labour is what keeps the feed usable and whose existence the companies concealed for years.")
w("nielsen-local-news", "The Uncertain Future of Local News", "Rasmus Kleis Nielsen and others", 2015, "2015", "jrn own", "jos", "boczkowski-digitizing-news mcchesney-rich-media",
  "Documents the collapse of local reporting as classified advertising left, and the research since has linked the gaps to lower turnout and higher municipal borrowing costs.")
w("marwick-lewis-manipulation", "Media Manipulation and Disinformation Online", "Alice Marwick and Rebecca Lewis", 2017, "2017", "pro plt", "nts", "cohen-folk-devils",
  "Traces how small networked groups feed stories into mainstream coverage by exploiting the incentives of both, which is a moral panic sequence run deliberately rather than emerging.")
w("phillips-oxygen-amplification", "The Oxygen of Amplification", "Whitney Phillips", 2018, "2018", "jrn pro", "jos", "marwick-lewis-manipulation",
  "Interviews with reporters about how covering extremist material spreads it, which is a practical dilemma the objectivity routines were never built for and it has changed newsroom policy.")
w("bucher-if-then", "If...Then", "Taina Bucher", 2018, "2018", "plt sem", "sts", "gillespie-politics-platforms",
  "Studies what people believe about the algorithm ranking them and how they act on that belief, which makes the folk theory a real force regardless of what the system actually does.")
w("srnicek-platform-capitalism", "Platform Capitalism", "Nick Srnicek", 2016, "2016", "own plt", "pem", "castells-network-society",
  "Classifies platforms by what they extract and argues the model is a response to the long slowdown rather than a technological arrival, which puts the whole subject back inside economic history.")
w("hwang-subprime-attention", "Subprime Attention Crisis", "Tim Hwang", 2020, "2020", "own cui plt", "pem", "srnicek-platform-capitalism",
  "Argues programmatic advertising is an opaque market trading an asset whose value is unverified, and draws the analogy to mortgage securities, which if right undermines the revenue of most of the web.")
w("crawford-atlas-ai", "Atlas of AI", "Kate Crawford", 2021, "2021", "plt own flw", "sts", "roberts-behind-screen",
  "Follows machine learning back to lithium mines, labelled data and classification schemes, which puts the material and labour cost of an automated media system on the same page as its outputs.")
w("hindman-internet-trap", "The Internet Trap", "Matthew Hindman", 2018, "2018", "plt own jrn", "nts", "hindman-myth-digital",
  "Shows that the economics of attention favour scale so strongly that the long tail never supported the independent media the early literature promised, using traffic data rather than rhetoric.")
w("hindman-myth-digital", "The Myth of Digital Democracy", "Matthew Hindman", 2008, "2008", "plt pcm", "nts", "benkler-wealth-networks",
  "Link and traffic analysis found online political attention more concentrated than in print, which was the first hard evidence against the flattening story and was largely ignored for a decade.")

# ---------------------------------------------------------- more rhetoric and the image ----
w("rhetorica-herennium", "Rhetorica ad Herennium", "anonymous", -85, "c. 85 BC", "rhe", "anc", "aristotle-rhetoric",
  "The oldest surviving Latin handbook, containing the memory palace, and it was attributed to Cicero for a thousand years, which is why its five-part scheme became the shape of European education.")
w("ramus-dialectic", "Dialecticae Institutiones", "Petrus Ramus", 1543, "1543", "rhe prt", "prs", "quintilian-institutio",
  "Stripped invention and arrangement out of rhetoric and gave them to logic, leaving style, and the branching diagrams he taught with spread because they printed well, which is a pedagogy shaped by a press.")
w("blair-lectures-rhetoric", "Lectures on Rhetoric and Belles Lettres", "Hugh Blair", 1783, "1783", "rhe prt", "prs", "ramus-dialectic",
  "An Edinburgh professor taught provincial Scots how to write and speak like Londoners, which is rhetoric turned into taste and social mobility and the model for composition teaching in the English-speaking world.")
w("burke-rhetoric-motives", "A Rhetoric of Motives", "Kenneth Burke", 1950, "1950", "rhe sem", "sms", "blair-lectures-rhetoric",
  "Replaced persuasion with identification as the central term, so rhetoric is wherever people are induced to see themselves as sharing a substance, which covers advertising and ideology in the same frame.")
w("perelman-new-rhetoric", "La nouvelle rhetorique", "Chaim Perelman and Lucie Olbrechts-Tyteca", 1958, "1958", "rhe", "sms", "burke-rhetoric-motives",
  "A logician who could not derive justice formally turned to argument as it actually convinces an audience, which recovered rhetoric as a study of reasoning rather than of ornament.")
w("benjamin-kunstwerk", "Das Kunstwerk im Zeitalter seiner technischen Reproduzierbarkeit", "Walter Benjamin", 1936, "1936", "vis cui med", "frk", "",
  "Mechanical reproduction strips a work of the aura that came from being in one place, which frees art from ritual and makes it available to politics, and the essay closes on fascism aestheticising war.")
w("kracauer-caligari", "From Caligari to Hitler", "Siegfried Kracauer", 1947, "1947", "vis cui", "frk", "benjamin-kunstwerk",
  "Weimar cinema read as the collective disposition of a nation heading for authoritarianism, which is an argument that films are symptoms rather than causes and it is the founding text of film as evidence about a society.")
w("bazin-ontologie", "Ontologie de l'image photographique", "Andre Bazin", 1945, "1945", "vis sem", "sms", "",
  "The photographic image satisfies the desire to embalm time because it is made by a machine rather than by a hand, which is the argument behind an entire tradition of realist film criticism.")
w("berger-ways-seeing", "Ways of Seeing", "John Berger", 1972, "1972", "vis sem cui", "cus", "benjamin-kunstwerk barthes-mythologies",
  "A television series and a small book arguing that oil painting and advertising both address a spectator who is invited to own, and it taught a generation to read an image as a proposition.")
w("sontag-on-photography", "On Photography", "Susan Sontag", 1977, "1977", "vis", "jos", "berger-ways-seeing",
  "Argues that photographing an event is a way of refusing to intervene in it and that repeated images anaesthetise, written while war photography was at its most celebrated.")
w("barthes-chambre-claire", "La chambre claire", "Roland Barthes", 1980, "1980", "vis sem", "sms", "barthes-mythologies sontag-on-photography",
  "Written after his mother's death, locating the force of a photograph in the detail that pierces the viewer rather than in what it depicts, which is the most personal book in the whole semiotic tradition.")

SCALE = [
    (-450, 1450, 0.14),
    (1450, 1800, 1.00),
    (1800, 1920, 4.00),
    (1920, 1945, 14.0),
    (1945, 1965, 20.0),
    (1965, 1990, 24.0),
    (1990, 2010, 26.0),
    (2010, 2030, 28.0),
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
            "title": "The Map of Communication & Media",
            "gutter": "kind of question",
            "lede": ("How a message gets from one person to many, and what that does. Time runs left to "
                     "right, one lane per kind of question, and an arrow means the later work read the "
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
