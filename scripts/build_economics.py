#!/usr/bin/env python3
"""Builds frontend/data/economics.json, the chronological map of economics.

Every row is a document that tried to explain how a people feeds, clothes,
lends to and taxes itself. Household manuals, tax treatises, bullion pamphlets,
systems of political economy, marginalist theory, national accounts,
econometrics, growth models, and the heterodox literature that keeps arguing
the whole apparatus measures the wrong thing.

Time runs left to right, one lane per kind of question, edges pointing from a
work to the works it drew on. Each row carries a `why`: the condition in the
world that made that document appear when it did.

Run:  python3 scripts/build_economics.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "frontend" / "data" / "economics.json"

# ---- the lanes: the kind of question the book is answering ----
FIELDS = [
    ("val", "Value & Price",            "what a thing is worth, and what fixes it"),
    ("mny", "Money & Credit",           "what money is, who issues it, what it does to prices"),
    ("fin", "Finance & Speculation",    "claims on future income, and the manias in them"),
    ("trd", "Trade & the World Economy", "exchange across borders, and who gains from it"),
    ("lab", "Labour & Distribution",    "who gets which share, and why"),
    ("fir", "Firm, Market & Competition", "how production is organised short of a market"),
    ("fis", "Public Finance & Taxation", "what the state extracts and what it spends"),
    ("cyc", "Crisis & the Cycle",       "why the whole thing periodically stops"),
    ("grw", "Growth & Development",     "why some places got rich and others did not"),
    ("pln", "Planning & Its Critics",   "whether an economy can be run on purpose"),
    ("ins", "Institutions & Property",  "the rules underneath the market"),
    ("mth", "Method & Measurement",     "what counts as evidence in this subject"),
    ("beh", "Choice & Behaviour",       "the model of the agent, and its failures"),
]

# ---- traditions: colour and filter only, never layout ----
TRADITIONS = {
    "anc": "Ancient & Classical",
    "isl": "Islamic",
    "asi": "Chinese & Indic",
    "sch": "Scholastic & Salamanca",
    "mer": "Mercantilist",
    "phy": "Physiocratic",
    "cla": "Classical Political Economy",
    "soc": "Socialist & Utopian",
    "mrx": "Marxian",
    "his": "Historical & Institutional",
    "mrg": "Marginalist & Neoclassical",
    "aus": "Austrian",
    "key": "Keynesian & Post-Keynesian",
    "chg": "Chicago & Monetarist",
    "pch": "Public Choice",
    "sta": "Statistical & Econometric",
    "dev": "Development & Global South",
    "bhv": "Behavioural & Experimental",
    "eco": "Ecological & Heterodox",
    "his2": "Economic History",
}

# ---- eras ----
ERAS = [
    ("house", "Household and Tribute", -800, 500,
     "There is no economy to theorise about, because production is a household and a temple matter and surplus moves as tribute rather than as price. What gets written is management advice for an estate, a manual for a treasury, and the first arguments about whether making money from money is a legitimate activity at all."),
    ("just", "Land, Law and the Just Price", 500, 1500,
     "Christian and Islamic jurists inherit a commercial world their scriptures did not anticipate, and have to decide what a fair price is, whether interest is theft, and what a coin belongs to. The answers are legal rather than analytic, but they contain the first clear statements that prices come from common estimation rather than from the labour in a thing."),
    ("bull", "Bullion and the Company", 1500, 1750,
     "American silver floods Europe and prices triple, chartered companies acquire armies, and states discover they can borrow at scale. Writers who are usually merchants or officials argue about the balance of trade because that is where policy lives, and in the course of it stumble on the quantity theory of money, national income accounting and the demand curve."),
    ("polec", "Political Economy", 1750, 1870,
     "Manufacturing detaches output from harvests for the first time, and a new class owns the machinery. A body of writing appears that treats the whole national product as one system with laws of its own, then splits at once over what those laws imply, since the same theory of value that justified free trade also grounded the claim that profit is unpaid labour."),
    ("marg", "The Marginal Revolution", 1870, 1918,
     "Three men in three countries independently relocate value from the cost of making a thing to the satisfaction of the last unit consumed, which makes the subject mathematical and dissolves the classical distinction between classes. At the same moment industry concentrates into trusts and empires, and a rival literature insists the new theory cannot see either."),
    ("depr", "Depression and Plan", 1918, 1945,
     "Mass unemployment persists for a decade in economies the theory said would clear, while two states run without a price system at all. Macroeconomics, national accounts and econometrics are invented within twenty years of each other because governments now need numbers monthly and a theory that permits them to act."),
    ("mgd", "The Managed Economy", 1945, 1973,
     "Bretton Woods, full employment and decolonisation. The subject formalises into general equilibrium and grows a development branch to advise the new states, while the profession's confidence that it can steer an economy reaches a height it has not returned to."),
    ("libz", "Inflation and Liberalisation", 1973, 2000,
     "Stagflation destroys the postwar consensus in about five years, expectations enter every model, and the argument shifts from what the state should do to what it is capable of doing. Finance is deregulated, the Soviet system ends, and the remaining question becomes why institutions differ."),
    ("aftr", "After the Crisis", 2000, 2030,
     "A financial collapse that the dominant models could not represent, followed by inequality, China and climate arriving as first-order variables. The field turns empirical, credibility replaces theory as the currency, and the distributional questions the marginalists had closed reopen."),
]

W = []
def w(i, t, a, y, d, f, tr, inf, why):
    W.append(dict(i=i, t=t, a=a, y=y, d=d, f=f.split(), tr=tr,
                  inf=inf.split() if inf else [], why=why))


# ------------------------------------------------------- household and tribute ----
w("works-days", "Works and Days", "Hesiod", -700, "c. 700 BC", "lab val", "anc", "",
  "A smallholder in a Boeotia where land was being divided among heirs and litigated over wrote the first surviving argument that work is the condition of eating, addressed to a brother who had bribed the judges instead.")
w("guanzi", "The Guanzi", "attrib. Guan Zhong, Qi compilers", -300, "c. 300 BC", "mny fis pln", "asi", "",
  "Warring-state finance ministers needed revenue without visible taxation, so they worked out that a state which buys grain cheap and sells it dear controls the price level and taxes the population through the market instead of against it.")
w("oeconomicus", "Oikonomikos", "Xenophon", -362, "362 BC", "fir lab", "anc", "works-days",
  "Written for Athenian gentlemen whose wealth was an estate run by slaves and a wife, it treats management as a teachable skill and is the reason the word economy means household administration and not markets.")
w("arthashastra-ec", "The Arthashastra", "Kautilya", -300, "c. 300 BC", "fis pln ins", "asi", "",
  "A manual for a state that owned mines, forests and brothels and taxed all of them, written when the Mauryan conquest had produced an administration large enough to need a schedule of rates and an audit procedure.")
w("politics-i", "Politics, Book I", "Aristotle", -330, "c. 330 BC", "val mny ins", "anc", "oeconomicus",
  "Athens had a functioning money economy and an aristocracy embarrassed by it, and Aristotle rationalised the embarrassment by splitting acquisition into the natural provisioning of a household and the unlimited pursuit of money, which fixed the moral suspicion of finance in Western thought for two thousand years.")
w("cato-agri", "De Agri Cultura", "Cato the Elder", -160, "c. 160 BC", "fir lab", "anc", "oeconomicus",
  "Roman conquest had turned Italian farming into slave-worked plantations producing for sale, and this is the first account of one written as a cost sheet by an owner deciding what to buy and what to work to death.")
w("salt-iron", "Discourses on Salt and Iron", "Huan Kuan", -81, "81 BC", "fis pln", "asi", "guanzi",
  "A transcript of a court debate over whether the Han state should keep its monopolies on salt and iron, and the first document in which the case for state enterprise and the case against it are set out by their own advocates on the same page.")
w("shiji-money", "Records of the Grand Historian, the money-makers", "Sima Qian", -100, "c. 100 BC", "trd fir", "asi", "",
  "A court historian who had watched merchants outlive dynasties wrote biographies of men who got rich, and concluded that people pursue profit the way water runs downhill and that the best policy is to leave them alone, which is the earliest statement of that position anywhere.")
w("digest-contract", "The Digest, on sale and interest", "jurists under Justinian", 533, "533", "ins val", "anc", "politics-i",
  "Six centuries of Roman legal opinion on contracts was compressed into one code at the moment the Western economy it governed had already collapsed, and it survived as a ready-made law of property and exchange for whoever recovered it.")

# -------------------------------------------------- land, law and the just price ----
w("kharaj", "Kitab al-Kharaj", "Abu Yusuf", 798, "798", "fis ins", "isl", "",
  "The Abbasid caliph asked his chief judge how to tax conquered farmland without ruining it, and got back an argument for proportional crop shares over fixed rents on the grounds that a peasant who is destroyed once does not pay again.")
w("wang-anshi", "The New Policies memorials", "Wang Anshi", 1069, "1069", "fis mny pln", "asi", "guanzi salt-iron",
  "A Song chancellor facing a military budget the land tax could not cover had the state lend to farmers at sowing and take repayment at harvest, and the ferocious opposition it drew is the first full argument over whether a government should be in the credit business.")
w("dimashqi-trade", "The Beauties of Commerce", "al-Dimashqi", 1100, "c. 1100", "trd val", "isl", "",
  "Written for merchants in a Muslim world whose long-distance trade already ran on credit and partnership, it grades goods by durability and risk and states plainly that price is what the market will bear, with no appeal to justice at all.")
w("liber-abaci", "Liber Abaci", "Leonardo Fibonacci", 1202, "1202", "fin mth", "sch", "dimashqi-trade",
  "A Pisan merchant's son who had learned Arabic numerals in Bugia brought back the arithmetic that makes compound interest, currency conversion and profit division calculable, which is why commercial mathematics in Europe starts here and not with the Romans.")
w("summa-price", "Summa Theologiae, on buying and selling", "Thomas Aquinas", 1270, "c. 1270", "val ins", "sch", "politics-i digest-contract",
  "A church that condemned usury was financing itself through Italian bankers, and the scholastic resolution was to say the just price is the common estimation of the market, which quietly conceded that value is social rather than intrinsic.")
w("hisba-taymiyya", "Al-Hisba fi al-Islam", "Ibn Taymiyya", 1300, "c. 1300", "val ins", "isl", "kharaj",
  "A jurist in Mamluk Damascus asked when the market inspector should fix a price, and answered that he should not unless sellers have colluded, which is a competition doctrine four centuries before there was a word for it.")
w("de-moneta", "De Moneta", "Nicole Oresme", 1360, "c. 1360", "mny fis", "sch", "summa-price",
  "French kings had been debasing the coinage to pay for the English war, and a bishop replied that the money belongs to the community rather than the prince, which makes debasement a form of theft and not a prerogative.")
w("muqaddimah-ec", "The Muqaddimah", "Ibn Khaldun", 1377, "1377", "fis grw trd", "isl", "kharaj",
  "A north African official who had served four failing dynasties explained their failure as a fiscal cycle, since a new regime taxes lightly and grows the base, then its descendants raise rates to fund luxury until enterprise stops, which is the argument later rediscovered on a napkin.")
w("summa-pacioli", "Summa de arithmetica", "Luca Pacioli", 1494, "1494", "fir mth", "sch", "liber-abaci",
  "Venetian merchants had been keeping double-entry books for a century without anyone writing the method down, and once it was printed a firm became something whose profit could be separated from its owner's pocket.")

# --------------------------------------------------------- bullion and the company ----
w("azpilcueta", "Comentario resolutorio de cambios", "Martin de Azpilcueta", 1556, "1556", "mny val", "sch", "summa-price",
  "Salamanca theologians watching Spanish prices rise as American silver landed noticed that money is abundant where goods are scarce and worthless where it is plentiful, which is the quantity theory stated as a moral case about currency exchange.")
w("bodin-response", "Response to the Paradoxes of Malestroit", "Jean Bodin", 1568, "1568", "mny val", "mer", "azpilcueta",
  "French officials blamed the price rise on debasement, and Bodin answered that the coin had not changed enough to explain it and the silver had, which is the first public argument won by pointing at a monetary aggregate.")
w("mercado-tratos", "Suma de tratos y contratos", "Tomas de Mercado", 1571, "1571", "trd fin", "sch", "azpilcueta",
  "A Dominican who had lived in Mexico wrote a merchant's casuistry for the Seville trade, working out which of the new colonial contracts were disguised loans, and in doing so priced risk as something distinct from interest.")
w("serra-breve", "Breve trattato", "Antonio Serra", 1613, "1613", "trd grw", "mer", "bodin-response",
  "Written from a Naples prison by a man explaining why Venice had money and Naples did not, it locates the answer in manufacturing rather than mines because manufactures have increasing returns and agriculture does not, which is the oldest surviving statement of the industrial policy case.")
w("misselden-circle", "The Circle of Commerce", "Edward Misselden", 1623, "1623", "trd mny", "mer", "bodin-response",
  "An East India Company man defending the export of bullion against the charge of draining England invented the balance of trade as an accounting statement, so that the country could be argued about as a single set of books.")
w("mun-treasure", "England's Treasure by Forraign Trade", "Thomas Mun", 1664, "written c. 1630", "trd mny", "mer", "misselden-circle",
  "A director of the company that shipped silver to Asia had to show that money sent out returns multiplied, and the resulting argument that the nation should be judged on its total balance rather than each transaction is what mercantilism actually claimed.")
w("graunt-bills", "Natural and Political Observations upon the Bills of Mortality", "John Graunt", 1662, "1662", "mth lab", "mer", "",
  "London parishes had been counting plague deaths for decades as an alarm system, and a haberdasher realised the accumulated sheets could yield the age structure of a population, which is the first time a social quantity was inferred from records collected for another purpose.")
w("child-trade", "A New Discourse of Trade", "Josiah Child", 1668, "1668", "trd fin", "mer", "mun-treasure",
  "The richest man in the East India Company argued that the Dutch beat England because their interest rate was lower, and proposed a legal ceiling on it, which is a policy that treats the price of capital as a lever rather than a result.")
w("petty-arithmetick", "Political Arithmetick", "William Petty", 1690, "written 1676", "mth fis val", "mer", "graunt-bills",
  "A physician who had surveyed conquered Ireland for redistribution concluded that a country could be measured like a body, and set out to argue policy in number, weight and measure rather than in comparative and superlative words.")
w("north-discourses", "Discourses upon Trade", "Dudley North", 1691, "1691", "trd mny", "mer", "child-trade",
  "A Turkey merchant who had lived where the coin was foreign wrote the first thoroughly free-trade tract in English, arguing that the world trades as one nation and that no country can be enriched by a law forbidding its subjects to buy.")
w("barbon-discourse", "A Discourse of Trade", "Nicholas Barbon", 1690, "1690", "val beh", "mer", "petty-arithmetick",
  "A London builder who made his fortune rebuilding after the Fire argued that the value of a thing is its use to the buyer and that fashion and appetite are the engine of production, which is a demand theory written by a developer defending consumption.")
w("locke-interest", "Some Considerations of the Lowering of Interest", "John Locke", 1692, "1692", "mny ins", "mer", "petty-arithmetick",
  "Parliament wanted to legislate the interest rate down and Locke replied that it would only drive lending underground, then argued during the recoinage that a silver coin must be restored to its full weight because the money is a natural quantity and not a state's declaration.")
w("king-scheme", "Scheme of the Income and Expence of the Families of England", "Gregory King", 1696, "1696", "mth lab", "mer", "petty-arithmetick",
  "A herald with access to the hearth tax returns built the first national income table in existence, breaking the whole population into ranks with an income and a consumption for each, which made inequality a thing with a shape.")
w("law-money-trade", "Money and Trade Considered", "John Law", 1705, "1705", "mny fin", "mer", "locke-interest",
  "A Scottish gambler and convicted duellist argued that money is a claim rather than a metal and that a bank issuing notes against land would end scarcity of credit, then got France to try it, and the collapse set European monetary policy back a century.")
w("fable-bees", "The Fable of the Bees", "Bernard Mandeville", 1714, "1714", "beh val", "mer", "barbon-discourse",
  "A Dutch physician in London put the case, in doggerel, that private vices produce public benefits and that a nation of frugal honest men would be a poor one, which forced every subsequent moral philosopher to answer whether commerce needs virtue.")
w("cantillon-essai", "Essai sur la nature du commerce en general", "Richard Cantillon", 1755, "written c. 1730", "val mny trd", "phy", "law-money-trade petty-arithmetick",
  "A banker who had made a fortune shorting Law's scheme and lost his life to arson wrote the first coherent system of the whole economy, with an entrepreneur bearing uncertainty and new money raising prices unevenly depending on where it enters.")
w("galiani-moneta", "Della Moneta", "Ferdinando Galiani", 1751, "1751", "val mny", "sch", "azpilcueta",
  "A twenty-one-year-old Neapolitan abbe explained the value of money by utility and scarcity together, which is the marginalist answer arrived at from the Italian scholastic tradition a hundred and twenty years before the marginalists.")
w("hume-discourses", "Political Discourses", "David Hume", 1752, "1752", "mny trd", "cla", "bodin-response",
  "Against the fear that a country could be drained of its money, Hume showed that a trade surplus raises domestic prices until the surplus disappears, which makes the mercantilist objective self-defeating and puts a self-correcting mechanism at the centre of the subject.")
w("steuart-principles", "An Inquiry into the Principles of Political Oeconomy", "James Steuart", 1767, "1767", "pln fis", "mer", "cantillon-essai",
  "A Jacobite exile who had watched continental administration produced the last great systematic defence of a managed economy in English, with a statesman constantly adjusting demand, and it was buried within a decade by the book that came next.")
w("tableau", "Tableau Economique", "Francois Quesnay", 1758, "1758", "grw val fis", "phy", "cantillon-essai",
  "The court physician to Louis XV drew the circulation of the national product as a zigzag between three classes, because a doctor who understood blood flow could see that output is a circuit rather than a stock, and because France taxed the wrong class.")
w("turgot-reflections", "Reflexions sur la formation et la distribution des richesses", "Anne Robert Jacques Turgot", 1766, "1766", "val fin lab", "phy", "tableau",
  "A provincial intendant about to become finance minister compressed the physiocratic system into a hundred short sections and added what it lacked, an account of capital advanced in every sector and of interest as the price of time.")

# ------------------------------------------------------------- political economy ----
w("moral-sentiments", "The Theory of Moral Sentiments", "Adam Smith", 1759, "1759", "beh ins", "cla", "fable-bees",
  "Smith's answer to Mandeville, that self-interest is restrained not by reason but by an imagined impartial spectator we carry around, which is the psychological foundation the later book takes for granted and readers of it usually miss.")
w("wealth-nations", "An Inquiry into the Nature and Causes of the Wealth of Nations", "Adam Smith", 1776, "1776", "val grw trd", "cla", "moral-sentiments tableau turgot-reflections hume-discourses steuart-principles",
  "Written in a Scotland where the division of labour was visibly making pins and men cheaper, it argued that wealth is annual produce rather than accumulated metal, which reframed the object of policy and made the mercantile system look like a scheme by merchants rather than a plan for a nation.")
w("bentham-usury", "Defence of Usury", "Jeremy Bentham", 1787, "1787", "fin ins", "cla", "wealth-nations",
  "Bentham caught Smith approving a legal ceiling on interest and pointed out that his own principles forbade it, since a rate cap denies capital to exactly the projectors on whom improvement depends.")
w("condorcet-progres", "Esquisse d'un tableau historique des progres", "Nicolas de Condorcet", 1795, "1795", "grw mth", "cla", "turgot-reflections",
  "Written in hiding from the Terror that killed him, it asserted that population, knowledge and welfare improve without limit, and it is the specific optimism the next entry was composed to destroy.")
w("malthus-population", "An Essay on the Principle of Population", "Thomas Robert Malthus", 1798, "1798", "grw lab", "cla", "condorcet-progres wealth-nations",
  "A curate replying to his father's enthusiasm for Condorcet argued that subsistence grows arithmetically and mouths geometrically, which turned poverty from a policy failure into a natural law and gave the poor law reformers their argument for a generation.")
w("say-traite", "Traite d'economie politique", "Jean-Baptiste Say", 1803, "1803", "val cyc", "cla", "wealth-nations",
  "A French manufacturer systematising Smith for the continent stated that products are bought with products, so a general glut is impossible, and that proposition organised macroeconomic argument until 1936.")
w("thornton-credit", "An Enquiry into the Nature and Effects of the Paper Credit of Great Britain", "Henry Thornton", 1802, "1802", "mny fin", "cla", "hume-discourses",
  "A banker and MP writing during the suspension of gold convertibility described how a central bank should behave in a panic, lending freely to solvent houses, sixty years before anyone else noticed he had written it.")
w("ricardo-bullion", "The High Price of Bullion", "David Ricardo", 1810, "1810", "mny", "cla", "thornton-credit hume-discourses",
  "A retired stockjobber intervened in the wartime inflation with the flat claim that the Bank of England had issued too many notes, and won the argument so completely that the currency school position became the default for a century.")
w("ricardo-principles", "On the Principles of Political Economy and Taxation", "David Ricardo", 1817, "1817", "val lab trd", "cla", "wealth-nations malthus-population say-traite",
  "The Corn Laws made landlords rich while manufacturers paid for it in wages, and Ricardo built a model in which rent is a residual and wages and profits move inversely, which made class conflict a deduction from the theory rather than an accusation against it.")
w("owen-new-view", "A New View of Society", "Robert Owen", 1813, "1813", "lab pln", "soc", "",
  "A cotton master who had raised productivity at New Lanark by shortening hours and schooling children argued that character is formed by circumstance, and therefore that the factory owner is responsible for what his workers become.")
w("sismondi-nouveaux", "Nouveaux principes d'economie politique", "Jean Charles Leonard de Sismondi", 1819, "1819", "cyc lab", "soc", "ricardo-principles say-traite",
  "After the postwar slump filled England with unsold cloth and unemployed weavers, a Swiss historian denied Say's law outright, arguing that production can outrun the incomes that must buy it, which is underconsumption stated before there was a business cycle to name.")
w("fourier-quatre", "Theorie des quatre mouvements", "Charles Fourier", 1808, "1808", "pln lab", "soc", "",
  "A travelling salesman who hated commerce designed a community in which work is allocated by passion rather than need, and the design is unhinged, but the diagnosis that industrial labour is organised so as to be hateful was taken up by everyone who followed.")
w("saint-simon-industriel", "Du systeme industriel", "Henri de Saint-Simon", 1821, "1821", "pln ins", "soc", "tableau",
  "A ruined aristocrat argued that the age of governing men was over and the age of administering things had begun, and that engineers and bankers should run the state, which is the ancestor of both technocracy and the planned economy.")
w("thunen-isolated", "Der isolierte Staat", "Johann Heinrich von Thunen", 1826, "1826", "val lab mth", "his", "ricardo-principles",
  "A Mecklenburg landowner who kept exact accounts for ten years put a single city in an empty plain and derived land use rings from transport cost, and in the second volume produced the marginal productivity theory of wages decades early.")
w("babbage-machinery", "On the Economy of Machinery and Manufactures", "Charles Babbage", 1832, "1832", "fir lab", "cla", "wealth-nations",
  "The calculating-engine man toured factories and worked out that the real saving from dividing labour is that you can then buy each skill separately at its own price, which is the mechanism Smith described but did not identify.")
w("senior-outline", "An Outline of the Science of Political Economy", "Nassau Senior", 1836, "1836", "mth val", "cla", "ricardo-principles",
  "The first attempt to fence the subject off as a deductive science resting on four postulates, written by the man who also told the Factory Commission that all the profit came from the last hour of the working day.")
w("cournot-recherches", "Recherches sur les principes mathematiques", "Antoine Augustin Cournot", 1838, "1838", "fir mth val", "mrg", "",
  "A mathematician wrote demand as a function, differentiated it, and solved for monopoly and duopoly output, and it sold so badly that the subject had to arrive at the same results independently thirty years later.")
w("list-national", "Das nationale System der politischen Oekonomie", "Friedrich List", 1841, "1841", "trd grw", "his", "wealth-nations serra-breve",
  "A German exile who had seen American manufacturing argued that free trade is the policy of the country that is already ahead, and that a nation must build productive powers behind tariffs first, which became the standard programme of every late industrialiser.")
w("proudhon-property", "Qu'est-ce que la propriete", "Pierre-Joseph Proudhon", 1840, "1840", "ins lab", "soc", "ricardo-principles",
  "A printer's compositor answered his own title with the word theft, and the argument underneath it, that the owner charges for the extra product of men working together which no individual produced, is the surplus argument before Marx made it a system.")
w("engels-condition", "The Condition of the Working Class in England", "Friedrich Engels", 1845, "1845", "lab", "mrx", "",
  "The son of a Manchester mill owner walked the courts and cellars of the city his family profited from and reported what industrialisation actually did to the people inside it, which supplied the evidence the theory later needed.")
w("bastiat-sophismes", "Sophismes economiques", "Frederic Bastiat", 1845, "1845", "trd", "cla", "say-traite",
  "A French free trader fighting protectionist deputies invented the reductio as an economic instrument, with candlemakers petitioning against the sun, and taught the profession to look for the cost that does not appear in the newspaper.")
w("manifesto", "Manifest der Kommunistischen Partei", "Karl Marx and Friedrich Engels", 1848, "1848", "lab ins", "mrx", "engels-condition ricardo-principles proudhon-property",
  "Commissioned by a small emigre league weeks before the barricades went up across Europe, it compressed a theory of history into a pamphlet and made class the unit of political analysis for everyone who came after, opponents included.")
w("mill-principles", "Principles of Political Economy", "John Stuart Mill", 1848, "1848", "val lab fis", "cla", "ricardo-principles wealth-nations sismondi-nouveaux",
  "The textbook that held the field for forty years, and the first to separate the laws of production, which it treats as physical, from the laws of distribution, which it says are a human institution and can be changed, which is the opening every later reformer used.")
w("roscher-grundriss", "Grundriss zu Vorlesungen ueber die Staatswirthschaft", "Wilhelm Roscher", 1843, "1843", "mth ins", "his", "list-national",
  "German professors facing English theory that did not describe their fragmented and agrarian country answered that economies have histories and stages rather than laws, which opened the methodological war that ran for the rest of the century.")
w("leplay-ouvriers", "Les Ouvriers europeens", "Frederic Le Play", 1855, "1855", "mth lab", "his", "",
  "A mining engineer collected household budgets across Europe family by family, and the monograph method he built to do it is where empirical social investigation separates from armchair statistics.")
w("grundrisse", "Grundrisse", "Karl Marx", 1858, "written 1857", "val lab", "mrx", "manifesto",
  "Notebooks written in a British Museum reading room during the first world commercial crisis, containing the machinery fragment on automation making labour time an absurd measure of wealth, and unpublished for eighty years.")
w("coal-question", "The Coal Question", "William Stanley Jevons", 1865, "1865", "grw trd", "mrg", "malthus-population",
  "Britain's advantage rested on cheap coal, and Jevons argued the seams would deplete and, more sharply, that improving the efficiency of an engine increases total consumption rather than reducing it, which is still the hardest objection to efficiency as climate policy.")
w("capital-i", "Das Kapital, Volume I", "Karl Marx", 1867, "1867", "val lab cyc", "mrx", "grundrisse ricardo-principles engels-condition",
  "Taking the classical labour theory of value at its word and asking where profit comes from if everything trades at value, it answers that the worker sells a capacity worth less than what it produces, which turns the reigning economics into an indictment of its own subject.")

# ---------------------------------------------------------- the marginal revolution ----
w("jevons-theory", "The Theory of Political Economy", "William Stanley Jevons", 1871, "1871", "val beh mth", "mrg", "coal-question cournot-recherches",
  "Jevons declared that value depends entirely on the final degree of utility and that economics must be a mathematics of pleasure and pain, which cuts the ground from under the labour theory by making cost irrelevant to price at the margin.")
w("menger-grundsatze", "Grundsaetze der Volkswirthschaftslehre", "Carl Menger", 1871, "1871", "val beh", "aus", "galiani-moneta",
  "The same discovery made in Vienna without mathematics, deriving value from an individual ranking his wants and imputing it backwards to the means of production, which is why the Austrians end up with a subjective theory that resists formalisation.")
w("walras-elements", "Elements d'economie politique pure", "Leon Walras", 1874, "1874", "val mth", "mrg", "cournot-recherches",
  "The third independent discovery, and the only one that asked whether all markets can clear at once, which produced a system of simultaneous equations and made general equilibrium the skeleton of the subject for the next century.")
w("bagehot-lombard", "Lombard Street", "Walter Bagehot", 1873, "1873", "mny fin cyc", "cla", "thornton-credit",
  "An editor of the Economist writing after the Overend Gurney failure told the Bank of England what it refused to admit, that it was the lender of last resort and must in a panic lend freely at a penalty rate on good security.")
w("george-progress", "Progress and Poverty", "Henry George", 1879, "1879", "lab ins fis", "cla", "ricardo-principles mill-principles",
  "A San Francisco printer asked why poverty deepened as California grew rich, blamed the private capture of land rent, and proposed a single tax on it, and the book outsold everything except the Bible in the English-speaking 1880s.")
w("edgeworth-psychics", "Mathematical Psychics", "Francis Ysidro Edgeworth", 1881, "1881", "mth val", "mrg", "jevons-theory",
  "Introduced the indifference curve and the contract curve, and showed that bilateral bargaining has a range of outcomes rather than a point unless competition is large, which is the first proof that markets need numbers to be determinate.")
w("menger-untersuchungen", "Untersuchungen ueber die Methode der Socialwissenschaften", "Carl Menger", 1883, "1883", "mth", "aus", "menger-grundsatze roscher-grundriss",
  "Menger attacked the historical school for denying that economics has theoretical laws, Schmoller reviewed it contemptuously, and the resulting Methodenstreit split German-language economics permanently and drove the Austrians into exile intellectually before they went physically.")
w("bohm-capital", "Kapital und Kapitalzins", "Eugen von Bohm-Bawerk", 1884, "1884", "fin val", "aus", "menger-grundsatze turgot-reflections",
  "Interest explained as the discount people place on the future, and production as a structure of stages of varying length, which is the one Austrian contribution that later macroeconomics could not simply absorb and ignore.")
w("booth-life-labour", "Life and Labour of the People in London", "Charles Booth", 1889, "1889", "mth lab", "his", "leplay-ouvriers king-scheme",
  "A shipowner who thought socialist claims about London poverty were exaggerated hired investigators to prove it, found a third of the city below his own poverty line, and produced the street-by-street coloured maps that made destitution a measured fact.")
w("marshall-principles", "Principles of Economics", "Alfred Marshall", 1890, "1890", "val fir mth", "mrg", "jevons-theory walras-elements mill-principles",
  "Marshall reconciled the marginalists with the classics by making supply and demand two blades of a scissors and adding time, and he buried the mathematics in appendices because he wanted businessmen to read it, which is why partial equilibrium became how economists actually think.")
w("bohm-close", "Karl Marx and the Close of His System", "Eugen von Bohm-Bawerk", 1896, "1896", "val", "aus", "capital-i bohm-capital",
  "Written the year after the third volume of Capital appeared, it argued that the volume contradicts the first, since prices there deviate from values in a way the labour theory cannot fix, and no Marxist answer has ever fully closed it.")
w("wicksell-interest", "Geldzins und Gueterpreise", "Knut Wicksell", 1898, "1898", "mny cyc", "mrg", "bohm-capital ricardo-bullion",
  "Wicksell separated the market rate of interest from the natural rate that would equate saving and investment, and showed that a gap between them moves prices cumulatively, which is the framework every inflation-targeting central bank still runs on.")
w("clark-distribution", "The Distribution of Wealth", "John Bates Clark", 1899, "1899", "lab val", "mrg", "thunen-isolated marshall-principles",
  "Written in an America frightened by strikes and by Henry George, it claims each factor receives exactly what it adds at the margin, which converts distribution from a political question into an accounting identity and has been contested on those grounds ever since.")
w("veblen-leisure", "The Theory of the Leisure Class", "Thorstein Veblen", 1899, "1899", "beh lab", "his", "",
  "A Norwegian farmer's son observing the American new rich argued that consumption above subsistence is display of the ability to waste, which puts status competition rather than utility at the centre of demand and is why the marginalists could not answer him in their own language.")
w("simmel-money", "Philosophie des Geldes", "Georg Simmel", 1900, "1900", "mny beh", "his", "",
  "A sociologist asked what money does to a person rather than to prices, and answered that by making everything commensurable it enlarges freedom and hollows out qualitative judgement at the same rate.")
w("rowntree-poverty", "Poverty, A Study of Town Life", "Seebohm Rowntree", 1901, "1901", "mth lab", "his", "booth-life-labour",
  "A chocolate manufacturer surveyed every working-class household in York against a nutritionally costed minimum, and produced both the poverty line as a measurable object and the life cycle showing that the same family is poor in childhood, in child-rearing and in old age.")
w("hobson-imperialism", "Imperialism, A Study", "John Atkinson Hobson", 1902, "1902", "trd cyc", "soc", "sismondi-nouveaux",
  "A journalist who had covered the Boer War argued that empire is driven by surplus capital that cannot find profitable outlets at home because wages are too low to absorb the output, an underconsumption case that Lenin took over wholesale.")
w("sombart-kapitalismus", "Der moderne Kapitalismus", "Werner Sombart", 1902, "1902", "grw ins", "his", "capital-i roscher-grundriss",
  "The book that put the word capitalism into general use as the name of a historical system with an origin and presumably an end, written to do for the historical school what Marx had done without it.")
w("business-enterprise", "The Theory of Business Enterprise", "Thorstein Veblen", 1904, "1904", "fir fin", "his", "veblen-leisure",
  "Veblen split the engineer's interest in making goods from the businessman's interest in capitalised earning power, and argued the second routinely sabotages the first, which is the earliest clear statement that finance and industry are adversaries.")
w("protestant-ethic", "Die protestantische Ethik und der Geist des Kapitalismus", "Max Weber", 1905, "1905", "ins grw", "his", "sombart-kapitalismus",
  "Against explanations of capitalism by greed or technology, Weber argued that a specifically ascetic and methodical attitude to work had to be invented, and located its invention in a Calvinist anxiety about election that nobody intended as an economic doctrine.")
w("pareto-manuale", "Manuale di economia politica", "Vilfredo Pareto", 1906, "1906", "val mth beh", "mrg", "walras-elements edgeworth-psychics",
  "Pareto removed measurable utility from the theory, leaving only ordered preferences, defined the efficiency criterion that carries his name, and separately found that income distributions everywhere follow the same skewed curve regardless of politics.")
w("fisher-capital-income", "The Nature of Capital and Income", "Irving Fisher", 1906, "1906", "fin val mth", "mrg", "bohm-capital",
  "Fisher defined capital as a stock and income as a flow discounted from it, which sounds like bookkeeping and is in fact the foundation of every asset valuation done since.")
w("fisher-purchasing", "The Purchasing Power of Money", "Irving Fisher", 1911, "1911", "mny", "mrg", "fisher-capital-income azpilcueta",
  "The quantity theory written as an equation of exchange with a stable velocity, which gave the monetary side of economics an algebra and gave later monetarism its starting point.")
w("hilferding-finance", "Das Finanzkapital", "Rudolf Hilferding", 1910, "1910", "fin fir", "mrx", "capital-i business-enterprise",
  "An Austrian Marxist described how German banks came to own and direct industry, and concluded that capitalism was concentrating into a form that could in principle be seized whole, which shaped both Leninist strategy and the study of corporate control.")
w("schumpeter-development", "Theorie der wirtschaftlichen Entwicklung", "Joseph Schumpeter", 1911, "1911", "grw fir cyc", "aus", "walras-elements bohm-capital",
  "Equilibrium theory has no room for anything new, so Schumpeter inserted an entrepreneur who recombines existing means, financed by bank credit created for the purpose, and made the disruption of the existing structure the engine rather than the friction.")
w("taylor-scientific", "The Principles of Scientific Management", "Frederick Winslow Taylor", 1911, "1911", "fir lab", "his", "babbage-machinery",
  "An engineer who had timed men shovelling pig iron proposed that the knowledge in a craftsman's hands be transferred to a planning department, which raised output and made the labour process itself a permanent site of conflict.")
w("mitchell-cycles", "Business Cycles", "Wesley Clair Mitchell", 1913, "1913", "cyc mth", "his", "leplay-ouvriers",
  "Rather than theorise the cycle, Mitchell measured hundreds of series through successive American downturns and described what actually moves and in what order, which founded the empirical tradition that became the National Bureau.")
w("luxemburg-accumulation", "Die Akkumulation des Kapitals", "Rosa Luxemburg", 1913, "1913", "trd cyc", "mrx", "capital-i hobson-imperialism",
  "Luxemburg argued that capitalism cannot realise its surplus inside itself and must keep absorbing non-capitalist territory, which makes imperial expansion a condition of survival rather than a policy choice and predicts a terminal date.")
w("lenin-imperialism", "Imperialism, the Highest Stage of Capitalism", "Vladimir Lenin", 1916, "1916", "trd fin", "mrx", "hobson-imperialism hilferding-finance",
  "Written in Zurich to explain why the workers of Europe were shooting each other, it fused Hobson's surplus capital with Hilferding's bank monopoly and gave the twentieth century's anti-colonial movements their economic theory.")

# ---------------------------------------------------------------- depression and plan ----
w("keynes-consequences", "The Economic Consequences of the Peace", "John Maynard Keynes", 1919, "1919", "trd fis", "key", "",
  "A Treasury official resigned from the Versailles delegation and published, in four months, the argument that the reparations demanded exceeded what Germany could transfer without wrecking Europe, which made him famous and was correct.")
w("knight-risk", "Risk, Uncertainty and Profit", "Frank Knight", 1921, "1921", "fir beh", "chg", "schumpeter-development",
  "Knight separated risk, which is insurable because the odds are known, from uncertainty, which is not, and located profit entirely in the second, which explains why a firm exists and why competitive theory cannot account for its earnings.")
w("pigou-welfare", "The Economics of Welfare", "Arthur Cecil Pigou", 1920, "1920", "fis ins", "mrg", "marshall-principles",
  "Marshall's successor at Cambridge showed that private and social cost diverge when a factory smokes on its neighbours, and proposed a tax equal to the damage, which is the entire framework of environmental economics stated once and correctly.")
w("mises-calculation", "Die Wirtschaftsrechnung im sozialistischen Gemeinwesen", "Ludwig von Mises", 1920, "1920", "pln val", "aus", "menger-grundsatze bohm-capital",
  "Mises argued that without private ownership of the means of production there are no prices for them, and without those prices a planner cannot know which of two technically feasible methods is cheaper, which is not an efficiency complaint but a claim of impossibility.")
w("mises-socialism", "Die Gemeinwirtschaft", "Ludwig von Mises", 1922, "1922", "pln ins", "aus", "mises-calculation",
  "The calculation argument expanded into a full account of why a socialist commonwealth cannot function, published while Vienna was governed by socialists who were about to try, and it converted a generation of young economists including the man who wrote the next one.")
w("keynes-tract", "A Tract on Monetary Reform", "John Maynard Keynes", 1923, "1923", "mny", "key", "fisher-purchasing keynes-consequences",
  "Written amid the German hyperinflation, it argued that stable prices matter more than a stable exchange rate and called the gold standard a barbarous relic, and it contains the line about all of us being dead in the long run, which was a methodological point about useless theory.")
w("chayanov-peasant", "The Theory of Peasant Economy", "Alexander Chayanov", 1925, "1925", "lab fir grw", "his", "",
  "A Russian agronomist showed that a family farm balances drudgery against consumption need rather than maximising profit, so it works harder as prices fall, which is why peasant agriculture does not behave like a firm, and Stalin had him shot.")
w("kondratiev-waves", "The Long Waves in Economic Life", "Nikolai Kondratiev", 1925, "1925", "cyc grw", "his", "mitchell-cycles",
  "A Soviet statistician found fifty-year price and output waves in Western data, which implied capitalism recovers from its crises rather than collapsing, and this was not a survivable conclusion in Moscow.")
w("preobrazhensky-new", "The New Economics", "Yevgeni Preobrazhensky", 1926, "1926", "pln grw fis", "mrx", "capital-i",
  "Faced with industrialising a peasant country without foreign capital, he proposed extracting the surplus from agriculture by price scissors and called it primitive socialist accumulation, and Stalin killed him and then did it.")
w("sraffa-returns", "The Laws of Returns under Competitive Conditions", "Piero Sraffa", 1926, "1926", "fir val", "key", "marshall-principles",
  "An Italian in Cambridge showed that Marshall's supply curve is incoherent, since constant costs make the firm's size indeterminate and rising costs contradict competition, which forced the profession to build imperfect competition to escape the hole.")
w("ramsey-taxation", "A Contribution to the Theory of Taxation", "Frank Ramsey", 1927, "1927", "fis mth", "mrg", "pigou-welfare",
  "A twenty-four-year-old philosopher answered Pigou's question of how to raise a given revenue with least distortion and derived the inverse elasticity rule, then died two years later having also written the optimal saving model everyone still uses.")
w("berle-means", "The Modern Corporation and Private Property", "Adolf Berle and Gardiner Means", 1932, "1932", "fir ins", "his", "hilferding-finance business-enterprise",
  "By counting the shareholdings of the two hundred largest American corporations they showed ownership had dispersed until managers controlled firms they did not own, which detaches the corporation from the property theory that justified it.")
w("robbins-essay", "An Essay on the Nature and Significance of Economic Science", "Lionel Robbins", 1932, "1932", "mth", "mrg", "menger-untersuchungen pareto-manuale",
  "Robbins defined economics as the study of allocating scarce means among competing ends, which detached the subject from any particular subject matter, made it applicable to everything, and ruled interpersonal comparisons of welfare out of bounds.")
w("robinson-imperfect", "The Economics of Imperfect Competition", "Joan Robinson", 1933, "1933", "fir val", "key", "sraffa-returns marshall-principles",
  "Robinson took Sraffa's demolition and rebuilt price theory around firms that face downward-sloping demand, which gave the profession marginal revenue, monopsony, and the result that employers with wage-setting power pay below the marginal product.")
w("chamberlin-monopolistic", "The Theory of Monopolistic Competition", "Edward Chamberlin", 1933, "1933", "fir", "mrg", "sraffa-returns",
  "The same year and independently, an American argued that products are differentiated by design and advertising, so every seller is a small monopolist, which made brand and selling cost part of price theory rather than a nuisance outside it.")
w("kalecki-cycle", "Proba teorii koniunktury", "Michal Kalecki", 1933, "1933", "cyc lab", "key", "capital-i luxemburg-accumulation",
  "A Polish engineer with no formal economics training derived effective demand and the investment cycle from a Marxian starting point three years before the General Theory, and added the sharper point that capitalists get what they spend.")
w("fisher-debt-deflation", "The Debt-Deflation Theory of Great Depressions", "Irving Fisher", 1933, "1933", "cyc fin mny", "mrg", "fisher-purchasing",
  "Fisher had lost his fortune in 1929 after saying stocks had reached a permanent plateau, and worked out why, that liquidating debt lowers prices, which raises the real value of the remaining debt, so the harder debtors pay the more they owe.")
w("kuznets-national-income", "National Income, 1929-1932", "Simon Kuznets", 1934, "1934", "mth fis", "sta", "king-scheme petty-arithmetick mitchell-cycles",
  "Congress asked how much the economy had shrunk and nobody could say, so Kuznets built the first official national accounts, together with the warning in the same report that the welfare of a nation can scarcely be inferred from this measure.")
w("general-theory", "The General Theory of Employment, Interest and Money", "John Maynard Keynes", 1936, "1936", "cyc mny fis", "key", "keynes-tract wicksell-interest sismondi-nouveaux malthus-population",
  "Seven years of unemployment that would not clear forced the claim that an economy can rest indefinitely below full employment because saving and investment are done by different people for different reasons, which makes the total level of demand a policy variable and creates macroeconomics.")
w("lange-socialism", "On the Economic Theory of Socialism", "Oskar Lange", 1936, "1936", "pln val", "soc", "mises-calculation walras-elements",
  "Lange answered Mises by having a central board announce prices and adjust them by observed shortage, which is Walrasian tatonnement run by a bureaucracy, and the reply concedes that the socialists had to borrow the marginalist apparatus to argue at all.")
w("coase-firm", "The Nature of the Firm", "Ronald Coase", 1937, "1937", "fir ins", "chg", "knight-risk",
  "A twenty-something asked why, if markets allocate efficiently, so much production happens inside hierarchies where nobody bids, and answered that using the market has a cost, which put transaction costs into the theory and was ignored for thirty years.")
w("hicks-classics", "Mr Keynes and the Classics", "John Hicks", 1937, "1937", "cyc mth", "key", "general-theory",
  "Hicks reduced the General Theory to two curves crossing, which made it teachable and policy-usable within a year and stripped out the uncertainty that Keynes thought was the point, and the profession has argued about the trade ever since.")
w("hicks-value-capital", "Value and Capital", "John Hicks", 1939, "1939", "val mth", "mrg", "pareto-manuale walras-elements",
  "The general equilibrium apparatus rewritten in a form Anglophone economists could use, with substitution effects, temporary equilibrium and elasticity of expectations, which is where postwar microeconomics actually starts.")
w("harrod-dynamic", "An Essay in Dynamic Theory", "Roy Harrod", 1939, "1939", "grw cyc", "key", "general-theory",
  "Harrod extended Keynes past the short run and found that the growth rate keeping capacity fully used need not equal the one keeping labour employed, and that the path between them is unstable, which is the knife-edge later growth theory was built to remove.")
w("tinbergen-testing", "Statistical Testing of Business-Cycle Theories", "Jan Tinbergen", 1939, "1939", "mth cyc", "sta", "mitchell-cycles",
  "The League of Nations commissioned the first full econometric model of a national economy, Keynes reviewed it savagely on the ground that the method assumes what it should prove, and the profession went with Tinbergen anyway.")
w("clark-conditions", "The Conditions of Economic Progress", "Colin Clark", 1940, "1940", "grw mth", "sta", "kuznets-national-income",
  "The first comparison of national incomes across many countries on a common basis, which made the gap between rich and poor countries a measured quantity and thereby created development as a subject with a target.")
w("leontief-structure", "The Structure of American Economy", "Wassily Leontief", 1941, "1941", "pln mth fir", "sta", "tableau walras-elements",
  "Leontief turned Quesnay's circulation diagram into a matrix of what each industry buys from every other, which let a planner or a war board compute what a given output of tanks requires from steel and coal, and it was used to do exactly that.")
w("beveridge-report", "Social Insurance and Allied Services", "William Beveridge", 1942, "1942", "fis lab", "key", "rowntree-poverty general-theory",
  "A wartime government that was asking everything of its population commissioned a plan for after, and got a universal contributory scheme against the five giants, which sold six hundred thousand copies and made the welfare state a war aim.")
w("schumpeter-csd", "Capitalism, Socialism and Democracy", "Joseph Schumpeter", 1942, "1942", "grw fir pln", "aus", "schumpeter-development capital-i mises-socialism",
  "Schumpeter argued that competition that matters is the new commodity destroying the old rather than price shading, and then predicted capitalism would die anyway because its own success breeds an intellectual class hostile to it.")
w("neumann-morgenstern", "Theory of Games and Economic Behavior", "John von Neumann and Oskar Morgenstern", 1944, "1944", "beh mth", "mrg", "cournot-recherches edgeworth-psychics",
  "Written by a mathematician and an Austrian economist who thought the calculus borrowed from physics was the wrong tool, it modelled the economy as strategic interaction between people who know they are interacting, and supplied the expected utility axioms as an afterthought.")
w("haavelmo-probability", "The Probability Approach in Econometrics", "Trygve Haavelmo", 1944, "1944", "mth", "sta", "tinbergen-testing",
  "Haavelmo answered Keynes's objection by arguing that economic data must be treated as one draw from a joint probability distribution, which gave econometrics a foundation and set the identification problem that occupies it still.")
w("great-transformation", "The Great Transformation", "Karl Polanyi", 1944, "1944", "ins trd", "eco", "protestant-ethic sombart-kapitalismus",
  "Written in wartime exile to explain the collapse of the nineteenth-century order, it argues that a self-regulating market is a state project rather than a natural growth, and that treating land, labour and money as commodities provokes a protective counter-movement which in the 1930s took fascist form.")
w("road-serfdom", "The Road to Serfdom", "Friedrich Hayek", 1944, "1944", "pln ins", "aus", "mises-socialism mises-calculation",
  "Addressed to British socialists who admired German efficiency, it argues that planning an economy requires agreement on a ranking of ends that a free people will never supply, so the plan must eventually be imposed, and a Reader's Digest condensation made it the most-read economics book of the century.")
w("hayek-knowledge", "The Use of Knowledge in Society", "Friedrich Hayek", 1945, "1945", "pln val ins", "aus", "mises-calculation lange-socialism",
  "The calculation debate's sharpest move, that the knowledge needed to run an economy exists only as dispersed, local and largely unstatable fragments, so a price is not a datum for the planner but a device that transmits what nobody knows in full.")

# ------------------------------------------------------------- the managed economy ----
w("samuelson-foundations", "Foundations of Economic Analysis", "Paul Samuelson", 1947, "1947", "mth val", "mrg", "hicks-value-capital walras-elements",
  "A doctoral thesis arguing that most of economics is the same maximisation problem under different constraints, which unified the subject as mathematics and made the ability to do the mathematics the entry condition to the profession.")
w("samuelson-economics", "Economics, An Introductory Analysis", "Paul Samuelson", 1948, "1948", "mth cyc", "mrg", "hicks-classics general-theory samuelson-foundations",
  "The textbook that taught Keynesian macro and marginalist micro side by side to four decades of students, and the neoclassical synthesis it invented to hold them together was a teaching device that became the profession's actual position.")
w("simon-administrative", "Administrative Behavior", "Herbert Simon", 1947, "1947", "beh fir", "bhv", "knight-risk",
  "A political scientist studying how organisations actually decide replaced maximisation with satisficing, because a real decision maker cannot enumerate alternatives, and this is where bounded rationality enters the social sciences.")
w("nash-equilibrium", "Equilibrium Points in N-Person Games", "John Nash", 1950, "1950", "beh mth", "mrg", "neumann-morgenstern",
  "Two pages proving that every finite game has a point where no player can improve unilaterally, which extended game theory past the zero-sum case and thereby made it usable for economics rather than only for war.")
w("prebisch-latin", "The Economic Development of Latin America and Its Principal Problems", "Raul Prebisch", 1950, "1950", "trd grw", "dev", "list-national clark-conditions",
  "An Argentine central banker argued that the terms of trade move against primary exporters over time, so a country that specialises by comparative advantage in commodities converges on relative poverty, and built the case for import substitution across a continent.")
w("arrow-social-choice", "Social Choice and Individual Values", "Kenneth Arrow", 1951, "1951", "beh mth", "mrg", "pareto-manuale robbins-essay",
  "Arrow proved that no rule for aggregating individual rankings into a social one can satisfy a short list of obviously reasonable conditions, which means there is no such thing as the will of the people that behaves like a person's.")
w("markowitz-portfolio", "Portfolio Selection", "Harry Markowitz", 1952, "1952", "fin mth", "mrg", "fisher-capital-income",
  "A graduate student noticed that investors care about the variance of a portfolio and not only its expected return, so diversification has a mathematical optimum, which turned investing from judgement into a constrained optimisation.")
w("friedman-positive", "Essays in Positive Economics", "Milton Friedman", 1953, "1953", "mth", "chg", "robbins-essay",
  "Friedman defended models with false assumptions on the ground that only predictive accuracy matters, which licensed a generation to build agents nobody resembles and is still the standard reply to the charge that the assumptions are absurd.")
w("arrow-debreu", "Existence of an Equilibrium for a Competitive Economy", "Kenneth Arrow and Gerard Debreu", 1954, "1954", "val mth", "mrg", "walras-elements nash-equilibrium",
  "Eighty years after Walras posed it, a proof using fixed-point topology that a set of prices clearing all markets simultaneously exists, and the conditions the proof needs, complete markets for every good in every state and date, are the standing indictment of the result.")
w("lewis-unlimited", "Economic Development with Unlimited Supplies of Labour", "Arthur Lewis", 1954, "1954", "grw lab", "dev", "ricardo-principles chayanov-peasant",
  "A St Lucian economist modelled a poor country as a modern sector drawing on a countryside where the marginal product of a worker is near zero, so industry can expand at a constant wage until the reserve runs out, which is how the Asian miracles were later read.")
w("solow-growth", "A Contribution to the Theory of Economic Growth", "Robert Solow", 1956, "1956", "grw mth", "mrg", "harrod-dynamic clark-distribution",
  "Solow removed Harrod's instability by letting capital and labour substitute, then found in the data that most growth was not explained by either factor, leaving a residual called technical progress that the model treats as falling from the sky.")
w("downs-democracy", "An Economic Theory of Democracy", "Anthony Downs", 1957, "1957", "beh ins", "pch", "arrow-social-choice",
  "Voters and parties treated as self-interested maximisers, which yields both the convergence of parties on the median voter and the result that gathering political information is irrational for an individual whose vote will not decide anything.")
w("becker-discrimination", "The Economics of Discrimination", "Gary Becker", 1957, "1957", "lab beh", "chg", "friedman-positive",
  "Becker modelled prejudice as a taste that costs money to indulge, predicting that competition erodes discrimination and that segregated markets pay for themselves, and more importantly opened the door to applying price theory to everything outside markets.")
w("galbraith-affluent", "The Affluent Society", "John Kenneth Galbraith", 1958, "1958", "beh fis", "his", "veblen-leisure keynes-consequences",
  "Galbraith argued that in a rich country wants are manufactured by the firms that satisfy them, so private abundance sits beside public squalor, and the phrase conventional wisdom was coined here to describe what he was attacking.")
w("modigliani-miller", "The Cost of Capital, Corporation Finance and the Theory of Investment", "Franco Modigliani and Merton Miller", 1958, "1958", "fin fir", "mrg", "fisher-capital-income markowitz-portfolio",
  "The proof that under stated conditions a firm's value does not depend on how it is financed, which is false in the world and useful precisely because tracing why it fails, tax and bankruptcy and information, is what corporate finance now studies.")
w("phillips-curve", "The Relation between Unemployment and the Rate of Change of Money Wage Rates", "Alban William Phillips", 1958, "1958", "cyc lab mth", "sta", "general-theory",
  "A New Zealand engineer fitted a curve to a century of British wage and unemployment data, and within a few years policymakers were reading his statistical regularity as a menu they could choose a point on.")
w("hirschman-strategy", "The Strategy of Economic Development", "Albert Hirschman", 1958, "1958", "grw", "dev", "prebisch-latin lewis-unlimited",
  "Against balanced-growth plans that required doing everything at once in countries that could not do anything at once, Hirschman argued for deliberately unbalancing the economy so that shortages create pressure and induce the next investment.")
w("debreu-theory-value", "Theory of Value", "Gerard Debreu", 1959, "1959", "val mth", "mrg", "arrow-debreu",
  "A hundred pages of axioms with no numbers and no discussion, which is general equilibrium presented as pure mathematics, and it set the standard of rigour that governed theoretical economics for the next twenty-five years.")
w("sraffa-commodities", "Production of Commodities by Means of Commodities", "Piero Sraffa", 1960, "1960", "val lab", "key", "ricardo-principles capital-i sraffa-returns",
  "Thirty years of work compressed into ninety pages showing prices and distribution can be determined from technical coefficients and one distributive variable, with no marginal utility anywhere, which was the opening shot of the Cambridge capital controversy.")
w("coase-social-cost", "The Problem of Social Cost", "Ronald Coase", 1960, "1960", "ins fis", "chg", "coase-firm pigou-welfare",
  "Coase argued that with clear property rights and no bargaining costs the parties to a nuisance will negotiate the efficient outcome regardless of who is liable, so the real question is always which arrangement of rights costs least, not who caused the harm.")
w("triffin-gold", "Gold and the Dollar Crisis", "Robert Triffin", 1960, "1960", "mny trd", "key", "keynes-tract",
  "Triffin pointed out that the world needed dollars for reserves, which required American deficits, which would eventually destroy confidence in the dollar's gold convertibility, and the system collapsed eleven years later exactly as described.")
w("mundell-currency", "A Theory of Optimum Currency Areas", "Robert Mundell", 1961, "1961", "mny trd", "mrg", "triffin-gold",
  "Asked what makes a region the right size for one currency and answered labour mobility and fiscal transfers, which is the paper every subsequent argument about the euro has had to start from.")
w("vickrey-auctions", "Counterspeculation, Auctions, and Competitive Sealed Tenders", "William Vickrey", 1961, "1961", "fir mth", "mrg", "nash-equilibrium",
  "Showed that a sealed second-price auction makes honest bidding the dominant strategy, which is the founding result of mechanism design and, decades later, how online advertising is sold.")
w("buchanan-tullock", "The Calculus of Consent", "James Buchanan and Gordon Tullock", 1962, "1962", "ins fis", "pch", "downs-democracy arrow-social-choice",
  "Politicians and bureaucrats modelled with the same self-interest economists assume for businessmen, which removes the benevolent planner from welfare economics and turns constitutional rules into the real object of choice.")
w("friedman-capitalism-freedom", "Capitalism and Freedom", "Milton Friedman", 1962, "1962", "pln ins", "chg", "road-serfdom friedman-positive",
  "Lectures from 1956 arguing economic freedom is a precondition of political freedom, with school vouchers, a negative income tax, floating exchange rates and drug legalisation, most of which sounded fringe then and are now policy somewhere.")
w("gerschenkron-backwardness", "Economic Backwardness in Historical Perspective", "Alexander Gerschenkron", 1962, "1962", "grw ins", "his2", "list-national",
  "Against the idea that every country repeats the English path, Gerschenkron showed that the more backward the country the more the substitute for missing capital had to be an institution, banks in Germany and the state in Russia, which makes late development structurally different rather than merely later.")
w("chandler-strategy", "Strategy and Structure", "Alfred Chandler", 1962, "1962", "fir ins", "his2", "berle-means",
  "Four case histories showing that American firms adopted the multidivisional form because their strategy of diversification made the old functional structure unmanageable, which is where business history becomes an argument about organisation rather than about founders.")
w("cyert-march", "A Behavioral Theory of the Firm", "Richard Cyert and James March", 1963, "1963", "fir beh", "bhv", "simon-administrative",
  "Firms described as coalitions with conflicting goals that use rules of thumb and avoid uncertainty rather than optimising, based on watching them, which is the alternative to profit maximisation that the profession acknowledged and then declined to adopt.")
w("monetary-history", "A Monetary History of the United States", "Milton Friedman and Anna Schwartz", 1963, "1963", "mny cyc", "chg", "fisher-purchasing mitchell-cycles",
  "Ninety years of monetary data marshalled to show that the Federal Reserve turned a recession into the Depression by letting the money stock fall by a third, which relocated the blame from capitalism to a policy error and made monetarism respectable.")
w("mandelbrot-speculative", "The Variation of Certain Speculative Prices", "Benoit Mandelbrot", 1963, "1963", "fin mth", "sta", "markowitz-portfolio",
  "Cotton price changes turned out to have infinite variance, so the normal distribution underlying portfolio theory understates extreme moves badly, and finance noted the objection and kept the normal distribution because the mathematics was easier.")
w("becker-human-capital", "Human Capital", "Gary Becker", 1964, "1964", "lab grw", "chg", "becker-discrimination solow-growth",
  "Schooling and training treated as investment with a rate of return, which explains age-earnings profiles and why firms will not pay for general training, and which converted education policy into a portfolio problem.")
w("schultz-traditional", "Transforming Traditional Agriculture", "Theodore Schultz", 1964, "1964", "grw lab", "dev", "chayanov-peasant becker-human-capital",
  "Against the assumption that peasants are irrational or lazy, Schultz argued they are efficient but poor, allocating well within the technology they have, so the constraint is the absence of better inputs and the answer is research and schooling.")
w("olson-collective", "The Logic of Collective Action", "Mancur Olson", 1965, "1965", "ins beh", "pch", "buchanan-tullock",
  "Groups with a common interest do not automatically act on it, because each member gains from the others' effort, so small concentrated groups organise and large diffuse ones do not, which explains why producers get tariffs and consumers do not get them removed.")
w("baran-sweezy", "Monopoly Capital", "Paul Baran and Paul Sweezy", 1966, "1966", "fir cyc", "mrx", "hilferding-finance capital-i hobson-imperialism",
  "American Marxists argued that in an economy of giant firms the problem is not falling profit but a surplus too large to absorb, which is why advertising, military spending and waste become structurally necessary rather than incidental.")
w("frank-underdevelopment", "Capitalism and Underdevelopment in Latin America", "Andre Gunder Frank", 1967, "1967", "grw trd", "dev", "prebisch-latin baran-sweezy",
  "Frank argued the poor countries are not backward but actively underdeveloped, drained by a chain of metropoles running from the world city down to the provincial town, which made development a question of exit from the system rather than of catching up inside it.")
w("galbraith-industrial-state", "The New Industrial State", "John Kenneth Galbraith", 1967, "1967", "fir pln", "his", "galbraith-affluent berle-means",
  "The large corporation described as a planning organisation run by a technostructure that manages demand and prices to secure its own survival, which means the market is a story told about an economy that is in fact administered.")
w("hardin-commons", "The Tragedy of the Commons", "Garrett Hardin", 1968, "1968", "ins grw", "eco", "olson-collective",
  "A biologist's parable of herdsmen destroying a shared pasture, published as an argument for population control, which became the standard justification for privatising or nationalising every common resource and was largely wrong about how commons actually work.")
w("friedman-role", "The Role of Monetary Policy", "Milton Friedman", 1968, "1968", "mny cyc lab", "chg", "monetary-history phillips-curve",
  "Friedman told the profession that the Phillips trade-off vanishes once people expect the inflation, leaving a natural rate of unemployment that policy cannot beat, and inflation obliged by rising with unemployment within five years.")
w("sen-collective-choice", "Collective Choice and Social Welfare", "Amartya Sen", 1970, "1970", "beh mth", "dev", "arrow-social-choice",
  "Sen showed Arrow's impossibility is softened by allowing some interpersonal comparison, and proved separately that a minimal liberalism is inconsistent with the Pareto principle, which puts rights and welfare into direct formal conflict.")
w("akerlof-lemons", "The Market for Lemons", "George Akerlof", 1970, "1970", "fir beh", "mrg", "arrow-debreu",
  "If sellers know more than buyers about quality, buyers offer an average price, the good goods withdraw, and the market can collapse entirely, which is the paper that put asymmetric information at the centre and was rejected by three journals for triviality.")
w("fama-efficient", "Efficient Capital Markets", "Eugene Fama", 1970, "1970", "fin mth", "chg", "markowitz-portfolio friedman-positive",
  "Prices already reflect available information, so nobody beats the market except by luck or by bearing risk, which is simultaneously the best-supported claim in finance and the one that made the crash of 2008 unthinkable.")
w("hirschman-exit", "Exit, Voice and Loyalty", "Albert Hirschman", 1970, "1970", "ins beh", "dev", "hirschman-strategy",
  "Faced with decline, members of any organisation can leave or complain, and Hirschman's point is that the easy availability of exit destroys the voice that would have fixed the problem, which is why competition can make a school or a country worse.")
w("georgescu-entropy", "The Entropy Law and the Economic Process", "Nicholas Georgescu-Roegen", 1971, "1971", "grw", "eco", "coal-question",
  "A Romanian mathematician argued that production is a one-way conversion of low entropy into waste, so an economy is embedded in a physical process that cannot be run backwards, and that growth models with reproducible capital ignore the only irreversible thing in the system.")
w("kornai-anti-equilibrium", "Anti-Equilibrium", "Janos Kornai", 1971, "1971", "pln mth", "his", "debreu-theory-value lange-socialism",
  "A Hungarian who had actually worked in a planning office attacked general equilibrium as descriptively empty, and went on to characterise the socialist economy by chronic shortage arising from soft budget constraints rather than from bad plans.")
w("limits-growth", "The Limits to Growth", "Donella Meadows and others", 1972, "1972", "grw mth", "eco", "malthus-population georgescu-entropy",
  "A system dynamics model run on an MIT computer for the Club of Rome projected overshoot and collapse within a century, and economists attacked the absence of prices in it while the physical trajectories tracked closer than the attacks did.")
w("emmanuel-unequal", "L'echange inegal", "Arghiri Emmanuel", 1972, "1972", "trd grw lab", "dev", "prebisch-latin sraffa-commodities",
  "Argued that wage differences between countries, not productivity, drive the terms of trade, so trade transfers value from poor to rich even when it is voluntary and both sides gain in their own accounting.")
w("alchian-demsetz", "Production, Information Costs, and Economic Organization", "Armen Alchian and Harold Demsetz", 1972, "1972", "fir ins", "chg", "coase-firm",
  "The firm reinterpreted as a nexus of contracts with a residual claimant who monitors team production, which denies that an employer has any authority a customer lacks and became the standard neoclassical answer to Coase.")
w("black-scholes", "The Pricing of Options and Corporate Liabilities", "Fischer Black and Myron Scholes", 1973, "1973", "fin mth", "mrg", "fama-efficient modigliani-miller",
  "A formula for the price of an option derived by constructing a portfolio that replicates it, published the year the Chicago options exchange opened, and it did not so much describe the market as bring it into existence at scale.")
w("kirzner-entrepreneurship", "Competition and Entrepreneurship", "Israel Kirzner", 1973, "1973", "fir val", "aus", "hayek-knowledge mises-socialism",
  "Kirzner relocated the entrepreneur from Schumpeter's disruption to alertness to a price gap nobody else has noticed, which makes competition a discovery process rather than a state of affairs and makes equilibrium something markets move toward rather than sit in.")
w("schumacher-small", "Small Is Beautiful", "Ernst Friedrich Schumacher", 1973, "1973", "grw", "eco", "georgescu-entropy limits-growth",
  "An economist who had advised the National Coal Board and Burma argued for intermediate technology and production by the masses rather than mass production, treating scale itself as the variable that development policy had got wrong.")
w("rothbard-man-economy", "Man, Economy, and State", "Murray Rothbard", 1962, "1962", "val pln", "aus", "mises-socialism bohm-capital",
  "Mises's system rewritten as a treatise for Americans, pushed to the conclusion that no state function including money and law is exempt from the argument, which is where economics turns into anarcho-capitalism.")

# ------------------------------------------------------- inflation and liberalisation ----
w("lucas-neutrality", "Expectations and the Neutrality of Money", "Robert Lucas", 1972, "1972", "cyc mny beh", "chg", "friedman-role nash-equilibrium",
  "If people form expectations using the same model the economist does, then only unanticipated money moves output, which removes the policy trade-off entirely and forces every macro model afterwards to specify how agents think.")
w("north-thomas-rise", "The Rise of the Western World", "Douglass North and Robert Thomas", 1973, "1973", "ins grw", "his2", "coase-social-cost gerschenkron-backwardness",
  "Explained European growth by the emergence of property rights that made private return approach social return, which relocated the question of why some places got rich from resources and technology to the rules governing them.")
w("kindleberger-world-depression", "The World in Depression", "Charles Kindleberger", 1973, "1973", "cyc trd fin", "his2", "monetary-history keynes-consequences",
  "Argued the Depression was so deep and long because Britain could no longer stabilise the world economy and America would not yet, which makes hegemonic willingness rather than domestic policy the missing variable.")
w("wallerstein-world-system", "The Modern World-System", "Immanuel Wallerstein", 1974, "1974", "trd ins grw", "dev", "frank-underdevelopment great-transformation",
  "A single capitalist world economy since the sixteenth century, divided into core, semi-periphery and periphery by the kind of labour control each uses, which makes the nation state the wrong unit of analysis for the whole subject.")
w("barro-bonds", "Are Government Bonds Net Wealth?", "Robert Barro", 1974, "1974", "fis beh", "chg", "lucas-neutrality",
  "If households anticipate the taxes that will repay today's deficit and save against them, debt-financed spending has no effect, a proposition Ricardo raised and rejected and which Barro revived to constrain fiscal policy.")
w("nozick-anarchy", "Anarchy, State, and Utopia", "Robert Nozick", 1974, "1974", "ins", "pch", "coase-social-cost",
  "The argument that a distribution is just if it arose from just steps regardless of the pattern it makes, with the Wilt Chamberlain case showing that any patterned principle requires continuous interference to maintain.")
w("fogel-engerman", "Time on the Cross", "Robert Fogel and Stanley Engerman", 1974, "1974", "mth lab grw", "sta", "kuznets-national-income",
  "Plantation records processed statistically to argue American slavery was profitable and productive rather than a dying system, which was ferociously attacked, partly corrected, and established that quantitative method would now be applied to anything.")
w("williamson-markets", "Markets and Hierarchies", "Oliver Williamson", 1975, "1975", "fir ins", "his", "coase-firm simon-administrative alchian-demsetz",
  "Transaction cost economics made operational by identifying asset specificity as the thing that turns a market relation into a hostage situation, which predicts when a firm will buy its supplier instead of contracting with it.")
w("minsky-keynes", "John Maynard Keynes", "Hyman Minsky", 1975, "1975", "fin cyc", "key", "general-theory fisher-debt-deflation",
  "Minsky read the General Theory as a book about financing positions in assets under uncertainty, and drew from it the claim that stability breeds the leverage that ends it, which nobody wanted to hear until 2008.")
w("lucas-critique", "Econometric Policy Evaluation, A Critique", "Robert Lucas", 1976, "1976", "mth cyc", "chg", "lucas-neutrality haavelmo-probability",
  "The estimated relations in a macro model are not structural, because people's decision rules change when policy changes, which invalidated the big forecasting models governments were using and forced macroeconomics to rebuild on stated preferences and technology.")
w("jensen-meckling", "Theory of the Firm, Managerial Behavior, Agency Costs and Ownership Structure", "Michael Jensen and William Meckling", 1976, "1976", "fir fin", "chg", "berle-means alchian-demsetz",
  "Recast the Berle and Means problem as an agency cost to be minimised by aligning managers' pay with the share price, which is the intellectual source of stock-option compensation and shareholder value as an operating doctrine.")
w("hirschman-passions", "The Passions and the Interests", "Albert Hirschman", 1977, "1977", "ins beh", "his", "moral-sentiments fable-bees",
  "Recovers the seventeenth-century argument that commerce was defended not as efficient but as a calm passion that would restrain the violent ones, which means the case for capitalism was originally political and has been forgotten by its supporters.")
w("dixit-stiglitz", "Monopolistic Competition and Optimum Product Diversity", "Avinash Dixit and Joseph Stiglitz", 1977, "1977", "fir mth trd", "mrg", "chamberlin-monopolistic",
  "A tractable model of many differentiated goods with increasing returns, which is a technical device rather than a theory and which subsequently made new trade theory, new growth theory and economic geography possible.")
w("kydland-prescott-rules", "Rules Rather than Discretion", "Finn Kydland and Edward Prescott", 1977, "1977", "mny fis pln", "chg", "lucas-critique",
  "Showed that a policymaker free to reoptimise each period gets a worse outcome than one bound in advance, because the public anticipates the temptation, which is the argument that produced independent central banks across the world.")
w("kindleberger-manias", "Manias, Panics, and Crashes", "Charles Kindleberger", 1978, "1978", "fin cyc", "his2", "minsky-keynes kindleberger-world-depression",
  "A historian's catalogue of four centuries of bubbles organised on Minsky's stages, written when the profession held that bubbles cannot exist, and it is the reason the word Minsky was known outside heterodox circles at all.")
w("schelling-micromotives", "Micromotives and Macrobehavior", "Thomas Schelling", 1978, "1978", "beh ins", "bhv", "nash-equilibrium",
  "Showed with coins on a chessboard that mild individual preferences about neighbours produce complete segregation, which is the clearest demonstration anywhere that aggregate outcomes need not resemble anyone's intention.")
w("prospect-theory", "Prospect Theory, An Analysis of Decision under Risk", "Daniel Kahneman and Amos Tversky", 1979, "1979", "beh mth", "bhv", "neumann-morgenstern simon-administrative",
  "Two psychologists showed experimentally that people evaluate gains and losses from a reference point and weight probabilities nonlinearly, which violates expected utility systematically rather than randomly and therefore could not be dismissed as noise.")
w("heckman-selection", "Sample Selection Bias as a Specification Error", "James Heckman", 1979, "1979", "mth", "sta", "haavelmo-probability",
  "Wages are only observed for people who chose to work, so any regression on the employed is biased, and the correction Heckman derived made economists permanently aware that the sample is itself an outcome.")
w("hayek-law-legislation", "Law, Legislation and Liberty", "Friedrich Hayek", 1979, "1979", "ins pln", "aus", "hayek-knowledge road-serfdom",
  "The distinction between an order that is made and one that grows, extended into a claim that social justice is a category error because a spontaneous order has no distributor to be just or unjust.")
w("sims-macroeconomics", "Macroeconomics and Reality", "Christopher Sims", 1980, "1980", "mth cyc", "sta", "lucas-critique tinbergen-testing",
  "Sims called the identifying restrictions in large macro models incredible and proposed vector autoregressions that impose almost nothing, which is the empirical wing of the same revolt that Lucas led on the theory side.")
w("thaler-consumer", "Toward a Positive Theory of Consumer Choice", "Richard Thaler", 1980, "1980", "beh", "bhv", "prospect-theory",
  "Thaler collected the anomalies economists explained away, the endowment effect, sunk costs, mental accounting, and argued they are the regularity rather than the exception, which turned a psychology result into an economics research programme.")
w("stiglitz-weiss", "Credit Rationing in Markets with Imperfect Information", "Joseph Stiglitz and Andrew Weiss", 1981, "1981", "fin mny", "mrg", "akerlof-lemons",
  "Raising the interest rate attracts riskier borrowers, so lenders ration credit rather than clear the market on price, which means an unsatisfied borrower is an equilibrium and not a sign of interference.")
w("sen-poverty-famines", "Poverty and Famines", "Amartya Sen", 1981, "1981", "grw lab", "dev", "sen-collective-choice",
  "Sen showed that the great Bengal and Bangladesh famines happened with adequate food in the country, because entitlements to food collapsed for particular groups, which moves famine from a supply problem to a distribution and political one.")
w("shiller-volatility", "Do Stock Prices Move Too Much to Be Justified by Subsequent Changes in Dividends?", "Robert Shiller", 1981, "1981", "fin mth", "bhv", "fama-efficient",
  "Shiller compared actual prices with the discounted dividends that later arrived and found prices far too volatile to be rational forecasts, which is the first hard statistical attack on market efficiency from inside finance.")
w("kydland-prescott-time", "Time to Build and Aggregate Fluctuations", "Finn Kydland and Edward Prescott", 1982, "1982", "cyc mth", "chg", "kydland-prescott-rules solow-growth lucas-critique",
  "A model in which the business cycle is the optimal response of rational agents to technology shocks, with no role for money or demand, calibrated rather than estimated, which took over macroeconomics for two decades on grounds of method rather than fit.")
w("nelson-winter", "An Evolutionary Theory of Economic Change", "Richard Nelson and Sidney Winter", 1982, "1982", "fir grw", "his", "schumpeter-development cyert-march",
  "Firms modelled as bundles of routines that are selected on by markets rather than as optimisers, which recovers Schumpeter formally and explains persistent differences in productivity between firms doing the same thing.")
w("olson-rise-decline", "The Rise and Decline of Nations", "Mancur Olson", 1982, "1982", "ins grw", "pch", "olson-collective",
  "Stable societies accumulate distributional coalitions that slow growth by protecting their members, which is why defeated and occupied countries grew fastest after the war and why long-settled institutions ossify.")
w("leamer-con", "Let's Take the Con Out of Econometrics", "Edward Leamer", 1983, "1983", "mth", "sta", "sims-macroeconomics",
  "Leamer described what applied economists actually do, running specifications until one looks good and reporting that one, and demanded sensitivity analysis instead, which is the earliest full statement of the problem the credibility revolution later addressed.")
w("piore-sabel", "The Second Industrial Divide", "Michael Piore and Charles Sabel", 1984, "1984", "fir lab", "his", "chandler-strategy",
  "Argued mass production was a choice rather than a destiny and that flexible specialisation by networks of small firms was a live alternative, written while Detroit was losing to exactly such a network in northern Italy and Japan.")
w("williamson-institutions", "The Economic Institutions of Capitalism", "Oliver Williamson", 1985, "1985", "fir ins", "his", "williamson-markets",
  "The mature statement of governance structures chosen to economise on transaction costs, with the credible commitment and hostage analysis that made the theory testable against actual contracts.")
w("minsky-stabilizing", "Stabilizing an Unstable Economy", "Hyman Minsky", 1986, "1986", "fin cyc", "key", "minsky-keynes kindleberger-manias",
  "The financial instability hypothesis in full, with hedge, speculative and Ponzi finance as stages a boom passes through automatically, published to near silence and reprinted in 2008 when it stopped being a minority view.")
w("romer-increasing", "Increasing Returns and Long-Run Growth", "Paul Romer", 1986, "1986", "grw", "mrg", "solow-growth dixit-stiglitz",
  "Romer put the Solow residual inside the model by making knowledge a good that spills over, so investment need not run into diminishing returns and rich countries need never be caught, which turns growth into something policy can affect.")
w("de-soto-other-path", "El otro sendero", "Hernando de Soto", 1986, "1986", "grw ins", "dev", "north-thomas-rise",
  "A Peruvian team timed how long it took to register a small business legally, found it took months and bribes, and argued the informal sector is a rational response to legal exclusion rather than a failure of the poor.")
w("engle-granger", "Co-integration and Error Correction", "Robert Engle and Clive Granger", 1987, "1987", "mth", "sta", "sims-macroeconomics",
  "Two nonstationary series can be regressed on each other and produce a strong result that means nothing, and cointegration is the test for when the relation is real, which cleaned up a large part of applied macroeconomics.")
w("soros-alchemy", "The Alchemy of Finance", "George Soros", 1987, "1987", "fin beh", "eco", "shiller-volatility",
  "A speculator's argument that market prices influence the fundamentals they are supposed to reflect, so equilibrium is not the resting point, written by someone whose returns were the evidence he offered.")
w("hayek-fatal-conceit", "The Fatal Conceit", "Friedrich Hayek", 1988, "1988", "pln ins", "aus", "hayek-law-legislation",
  "The last statement of the case, that the extended order rests on inherited rules nobody designed and cannot justify to reason, which is an evolutionary rather than an efficiency defence of the market.")
w("lucas-mechanics", "On the Mechanics of Economic Development", "Robert Lucas", 1988, "1988", "grw", "chg", "romer-increasing becker-human-capital",
  "Lucas asked why capital does not flow from rich to poor countries given the return differential the standard model implies, and answered with human capital externalities, and the question has organised development economics since.")
w("amsden-next-giant", "Asia's Next Giant", "Alice Amsden", 1989, "1989", "grw", "dev", "gerschenkron-backwardness list-national",
  "Korea got rich by deliberately getting prices wrong, subsidising firms and disciplining them against export performance, which is a direct empirical refutation of the account being sold to the rest of the world at the time.")
w("ostrom-commons", "Governing the Commons", "Elinor Ostrom", 1990, "1990", "ins grw", "his", "hardin-commons olson-collective",
  "Field studies of Swiss pastures, Japanese forests and Spanish irrigation showed communities have managed shared resources for centuries without privatising or nationalising them, and Ostrom extracted the design rules that make it work.")
w("north-institutions", "Institutions, Institutional Change and Economic Performance", "Douglass North", 1990, "1990", "ins grw", "his2", "north-thomas-rise williamson-institutions",
  "North separated formal rules from the informal norms that enforce or defeat them, and argued institutions persist through path dependence even when inefficient, which explains why transplanting a constitution rarely transplants the outcome.")
w("wade-governing-market", "Governing the Market", "Robert Wade", 1990, "1990", "grw pln", "dev", "amsden-next-giant johnson-miti",
  "Taiwan examined in detail to show the state was steering investment into sectors the market would not have chosen, at the moment the World Bank was publishing that East Asia proved the opposite.")
w("romer-endogenous", "Endogenous Technological Change", "Paul Romer", 1990, "1990", "grw fir", "mrg", "romer-increasing dixit-stiglitz",
  "Ideas are nonrival and partly excludable, so growth comes from people deliberately making them for monopoly profit, which puts patents, research subsidies and market size at the centre of long-run growth.")
w("krugman-geography", "Increasing Returns and Economic Geography", "Paul Krugman", 1991, "1991", "trd grw", "mrg", "dixit-stiglitz thunen-isolated",
  "With increasing returns and transport costs, industry concentrates wherever it happens to start and stays there, which explains why economic activity clusters and why no comparative advantage argument is needed to produce a rich region and a poor one.")
w("grossman-helpman", "Innovation and Growth in the Global Economy", "Gene Grossman and Elhanan Helpman", 1991, "1991", "trd grw", "mrg", "romer-endogenous krugman-geography",
  "Endogenous growth put into an open economy, which produces the uncomfortable result that trade can lock a country into a sector with no learning in it and thereby lower its long-run growth.")
w("tirole-io", "The Theory of Industrial Organization", "Jean Tirole", 1988, "1988", "fir mth", "mrg", "nash-equilibrium dixit-stiglitz",
  "Industrial organisation rewritten entirely in game theory, which turned a field of loose empirical generalisations into a body of models and gave competition authorities the language they now use.")
w("mankiw-romer-weil", "A Contribution to the Empirics of Economic Growth", "Gregory Mankiw, David Romer and David Weil", 1992, "1992", "grw mth", "mrg", "solow-growth becker-human-capital",
  "Showed that Solow's model fits cross-country data well once human capital is added as a third factor, which was a rearguard defence of the neoclassical model against endogenous growth and started the convergence literature.")
w("card-krueger", "Minimum Wages and Employment", "David Card and Alan Krueger", 1994, "1994", "lab mth", "sta", "leamer-con heckman-selection",
  "Fast food employment on both sides of the New Jersey border after one state raised its minimum wage, which found no job losses, outraged the profession, and demonstrated that a natural experiment could beat a theory.")
w("rodrik-globalization", "Has Globalization Gone Too Far?", "Dani Rodrik", 1997, "1997", "trd lab ins", "dev", "wallerstein-world-system olson-rise-decline",
  "Argued from inside the mainstream that trade openness strains the social bargain by making labour substitutable across borders, and that the compensation required is exactly what fiscal competition erodes.")
w("landes-wealth-poverty", "The Wealth and Poverty of Nations", "David Landes", 1998, "1998", "grw", "his2", "protestant-ethic north-institutions",
  "A frankly culturalist answer to why Europe, arguing that curiosity, work discipline and the diffusion of technical knowledge account for the divergence, published just as the field was moving to institutions and geography.")
w("sen-development-freedom", "Development as Freedom", "Amartya Sen", 1999, "1999", "grw beh", "dev", "sen-poverty-famines",
  "Development redefined as the expansion of what people are actually able to do rather than as income, which is the argument underneath the Human Development Index and the standing objection to using GDP as a welfare measure.")
w("de-soto-mystery", "The Mystery of Capital", "Hernando de Soto", 2000, "2000", "ins grw fin", "dev", "de-soto-other-path north-institutions",
  "The poor hold trillions in assets they cannot mortgage because their title is informal, so the missing ingredient is a functioning property register, an argument that produced a wave of titling programmes with mixed results.")
w("pomeranz-divergence", "The Great Divergence", "Kenneth Pomeranz", 2000, "2000", "grw trd", "his2", "landes-wealth-poverty wallerstein-world-system",
  "Compared the Yangzi delta with England and found them similar in 1750, attributing the split to coal near the surface and colonial land, which removed the assumption that Europe had been pulling ahead for centuries.")
w("shiller-exuberance", "Irrational Exuberance", "Robert Shiller", 2000, "2000", "fin beh", "bhv", "shiller-volatility prospect-theory",
  "Published within weeks of the dot-com peak, arguing that the market was a feedback loop of stories and attention rather than a discounting machine, and the timing did more for behavioural finance than the argument.")

# ------------------------------------------------------------------ after the crisis ----
w("acemoglu-colonial", "The Colonial Origins of Comparative Development", "Daron Acemoglu, Simon Johnson and James Robinson", 2001, "2001", "ins grw mth", "his2", "north-institutions",
  "Used settler mortality three centuries ago as an instrument for institutions today, arguing Europeans built extractive states where they could not safely live, which made institutional quality look causal and set the template for a decade of identification-driven macro history.")
w("easterly-elusive", "The Elusive Quest for Growth", "William Easterly", 2001, "2001", "grw", "dev", "lucas-mechanics",
  "A World Bank economist listed fifty years of failed development panaceas, financing gaps, population control, adjustment lending, and argued that people respond to incentives and that the aid apparatus mostly did not offer any.")
w("stiglitz-discontents", "Globalization and Its Discontents", "Joseph Stiglitz", 2002, "2002", "trd grw pln", "dev", "stiglitz-weiss rodrik-globalization",
  "The former chief economist of the World Bank described the IMF's response to the Asian crisis as raising interest rates into a collapse for ideological reasons, which broke the institutional consensus from inside.")
w("chang-ladder", "Kicking Away the Ladder", "Ha-Joon Chang", 2002, "2002", "trd grw", "dev", "list-national amsden-next-giant",
  "Documented that Britain and America industrialised behind the highest tariffs in the world and then preached free trade to everyone else, which turns the standard policy advice into a historical claim that can be checked and fails.")
w("milgrom-auction", "Putting Auction Theory to Work", "Paul Milgrom", 2004, "2004", "fir mth", "mrg", "vickrey-auctions tirole-io",
  "Written by the man who designed the spectrum auctions, it is the point where economics stops describing markets and starts building them to specification for governments and firms.")
w("stern-review", "The Economics of Climate Change", "Nicholas Stern", 2006, "2006", "grw fis", "eco", "pigou-welfare limits-growth",
  "A British Treasury report concluding that early action costs about one percent of output and inaction far more, and the entire argument that followed was about the discount rate, which is a moral choice dressed as a parameter.")
w("taleb-black-swan", "The Black Swan", "Nassim Nicholas Taleb", 2007, "2007", "fin beh mth", "eco", "mandelbrot-speculative knight-risk",
  "A former options trader argued that the consequential events are outside the distribution the models are fitted to, and that dressing uncertainty as risk is how institutions blow up, published one year before the demonstration.")
w("nakamoto-bitcoin", "Bitcoin, A Peer-to-Peer Electronic Cash System", "Satoshi Nakamoto", 2008, "2008", "mny fin ins", "aus", "hayek-fatal-conceit",
  "Nine pages posted to a cryptography list weeks after the bank rescues, solving double spending without a trusted third party, which is a monetary proposal whose premise is that the institutions issuing money cannot be trusted to limit it.")
w("thaler-sunstein-nudge", "Nudge", "Richard Thaler and Cass Sunstein", 2008, "2008", "beh fis", "bhv", "thaler-consumer prospect-theory",
  "Since a choice must be presented somehow, the presenter may as well arrange defaults that help, which gave governments a cheap instrument and drew the objection that it treats citizens as subjects to be managed.")
w("angrist-pischke", "Mostly Harmless Econometrics", "Joshua Angrist and Jorn-Steffen Pischke", 2009, "2009", "mth", "sta", "card-krueger heckman-selection leamer-con",
  "The manual of the credibility revolution, which teaches applied economists to hunt for a source of variation as good as random and to distrust anything else, and reorganised what a young economist is trained to do.")
w("reinhart-rogoff", "This Time Is Different", "Carmen Reinhart and Kenneth Rogoff", 2009, "2009", "fin cyc fis", "his2", "kindleberger-manias",
  "Eight centuries of defaults and banking crises assembled into one dataset showing they rhyme, and its influence on austerity policy survived the discovery of a spreadsheet error in the debt threshold result.")
w("akerlof-shiller-spirits", "Animal Spirits", "George Akerlof and Robert Shiller", 2009, "2009", "beh cyc", "bhv", "general-theory shiller-exuberance akerlof-lemons",
  "Two of the people who built the information and behavioural literature argued that confidence, fairness and stories are macroeconomic variables, which is a recovery of the part of Keynes that the synthesis had removed.")
w("gorton-slapped", "Slapped by the Invisible Hand", "Gary Gorton", 2010, "2010", "fin cyc mny", "his2", "reinhart-rogoff minsky-stabilizing",
  "Explained 2008 as a classic bank run that nobody saw because it happened in repo markets rather than at teller windows, which means the crisis was a familiar phenomenon in an unregulated new location.")
w("graeber-debt", "Debt, The First 5000 Years", "David Graeber", 2011, "2011", "mny ins", "eco", "great-transformation politics-i",
  "An anthropologist argued the barter origin story of money never happened anywhere, that credit precedes coin, and that debt is a moral relation states enforce, which attacks economics at the founding myth rather than at the models.")
w("banerjee-duflo", "Poor Economics", "Abhijit Banerjee and Esther Duflo", 2011, "2011", "grw mth beh", "bhv", "angrist-pischke sen-development-freedom",
  "Randomised trials of deworming, bed nets and micro-loans, arguing that development should be attacked one testable problem at a time, which raised the standard of evidence and drew the charge that it abandoned the big questions.")
w("acemoglu-why-nations-fail", "Why Nations Fail", "Daron Acemoglu and James Robinson", 2012, "2012", "ins grw", "his2", "acemoglu-colonial north-institutions olson-rise-decline",
  "Inclusive against extractive institutions as the whole explanation of prosperity, with elites blocking growth because it would cost them power, which is a political theory of economics aimed at a general audience.")
w("mazzucato-entrepreneurial", "The Entrepreneurial State", "Mariana Mazzucato", 2013, "2013", "pln grw fir", "eco", "romer-endogenous amsden-next-giant",
  "Traced the components of the iPhone to publicly funded research and argued the state bears the early risk and collects none of the return, which reframes industrial policy as a question of who owns the upside.")
w("piketty-capital", "Le Capital au XXIe siecle", "Thomas Piketty", 2013, "2013", "lab fin grw", "his2", "ricardo-principles capital-i kuznets-national-income",
  "Two centuries of tax records showing that when the return on capital exceeds growth, inherited wealth outruns earned income, and that the mid-century compression was the effect of war and policy rather than a stage of development.")
w("admati-hellwig", "The Bankers' New Clothes", "Anat Admati and Martin Hellwig", 2013, "2013", "fin ins", "mrg", "modigliani-miller gorton-slapped",
  "Applied the Modigliani and Miller result to banks to show that requiring far more equity would not raise the cost of lending, and catalogued the arguments the industry uses against it, each of which is false.")
w("autor-china", "The China Syndrome", "David Autor, David Dorn and Gordon Hanson", 2013, "2013", "trd lab", "sta", "card-krueger rodrik-globalization",
  "Measured what Chinese import competition did to specific American local labour markets and found the displaced did not move or retrain, which broke the profession's standing assurance that trade adjustment is smooth.")
w("mian-sufi", "House of Debt", "Atif Mian and Amir Sufi", 2014, "2014", "fin cyc", "sta", "fisher-debt-deflation reinhart-rogoff",
  "County-level data showing the recession was driven by the collapse in spending of the most indebted households, which implies the rescue was aimed at creditors when the problem was on the debtor side.")
w("coyle-gdp", "GDP, A Brief but Affectionate History", "Diane Coyle", 2014, "2014", "mth", "sta", "kuznets-national-income",
  "The history of a statistic invented for wartime planning and then used as the target of policy, including what it cannot see, unpaid work, depletion, and quality change in things that are getting cheaper.")
w("brynjolfsson-mcafee", "The Second Machine Age", "Erik Brynjolfsson and Andrew McAfee", 2014, "2014", "lab grw", "mrg", "babbage-machinery solow-growth",
  "Argued digital technology substitutes for cognitive work the way steam substituted for muscle, so the gains concentrate on capital and on a few skills, and the historical reassurance that new jobs always appear is a claim about the past.")
w("roth-who-gets-what", "Who Gets What and Why", "Alvin Roth", 2015, "2015", "fir ins", "mrg", "milgrom-auction vickrey-auctions",
  "Written by the designer of the kidney exchange and the medical residency match, about markets where money is not allowed to clear, which is where the theory has to supply what the price system usually does.")
w("milanovic-global", "Global Inequality", "Branko Milanovic", 2016, "2016", "lab trd", "sta", "piketty-capital wallerstein-world-system",
  "The elephant curve showing that the past thirty years enriched the Asian middle and the global top one percent while the Western working class stagnated, which explains a political result that surprised everyone in 2016.")
w("gordon-rise-fall", "The Rise and Fall of American Growth", "Robert Gordon", 2016, "2016", "grw", "his2", "solow-growth brynjolfsson-mcafee",
  "Argued the century from 1870 delivered once-only transformations, indoor plumbing, electricity, the internal combustion engine, that cannot repeat, so the slow growth since 1970 is the norm and the postwar boom was the anomaly.")
w("baldwin-convergence", "The Great Convergence", "Richard Baldwin", 2016, "2016", "trd grw", "dev", "krugman-geography grossman-helpman",
  "Distinguishes the cost of moving goods from the cost of moving ideas, and argues that when the second fell, production stages could be offshored individually, which is why industrialisation now arrives as a slice rather than as a sector.")
w("raworth-doughnut", "Doughnut Economics", "Kate Raworth", 2017, "2017", "grw", "eco", "georgescu-entropy limits-growth sen-development-freedom",
  "Proposes a target that is a band rather than a maximum, above a social floor and below ecological ceilings, written as an attack on growth as the default objective of the discipline's teaching.")
w("tooze-crashed", "Crashed", "Adam Tooze", 2018, "2018", "fin cyc mny", "his2", "gorton-slapped reinhart-rogoff",
  "A history of 2008 as a transatlantic dollar funding crisis rescued by Federal Reserve swap lines to foreign central banks, which shows the world monetary system is run by one national institution acting outside its mandate.")
w("philippon-great-reversal", "The Great Reversal", "Thomas Philippon", 2019, "2019", "fir ins", "mrg", "tirole-io",
  "Documented that American markets are now less competitive than European ones and that the reversal came from lobbying and lax merger enforcement, which inverts the assumption both continents had been operating on.")
w("zuboff-surveillance", "The Age of Surveillance Capitalism", "Shoshana Zuboff", 2019, "2019", "fir ins", "eco", "great-transformation berle-means",
  "Argues that behavioural data taken as free raw material and sold as prediction is a new form of accumulation, so the product is not the service and the user is not the customer.")
w("saez-zucman", "The Triumph of Injustice", "Emmanuel Saez and Gabriel Zucman", 2019, "2019", "fis lab", "sta", "piketty-capital",
  "Reconstructed effective tax rates by wealth group and found the richest Americans now pay a lower total rate than the bottom half, with the mechanism being offshore profit shifting rather than headline rates.")
w("case-deaton", "Deaths of Despair and the Future of Capitalism", "Anne Case and Angus Deaton", 2020, "2020", "lab", "sta", "milanovic-global autor-china",
  "Mortality among middle-aged white Americans without a degree started rising in the 1990s from suicide, overdose and alcohol, which is a labour market and health insurance outcome showing up in a demographic series.")
w("kelton-deficit", "The Deficit Myth", "Stephanie Kelton", 2020, "2020", "mny fis", "eco", "graeber-debt general-theory",
  "The modern monetary argument put for a general reader, that a currency issuer faces an inflation constraint rather than a financing one, which reframes the question from whether we can afford it to what is available to buy.")
w("pettis-klein", "Trade Wars Are Class Wars", "Matthew Klein and Michael Pettis", 2020, "2020", "trd lab fin", "eco", "milanovic-global hobson-imperialism",
  "Argues that trade imbalances are caused by domestic suppression of household income in surplus countries, so the conflict is between classes within nations rather than between nations, and the deficits are the accounting shadow of it.")
w("deaton-great-escape", "The Great Escape", "Angus Deaton", 2013, "2013", "grw", "dev", "sen-development-freedom easterly-elusive",
  "Two hundred and fifty years of escape from poverty and disease told as a story that necessarily creates inequality, with a closing argument that aid to poor-country governments weakens exactly the accountability that produced the escape.")
w("hausmann-hidalgo", "The Atlas of Economic Complexity", "Ricardo Hausmann and Cesar Hidalgo", 2011, "2011", "trd grw mth", "sta", "krugman-geography",
  "Measures a country by the diversity and rarity of what it exports, treating capability rather than capital as the constraint, and predicts growth better than institutions or schooling do.")
w("nordhaus-casino", "The Climate Casino", "William Nordhaus", 2013, "2013", "grw fis", "mrg", "pigou-welfare stern-review",
  "The integrated assessment model that made climate an optimisation with a carbon price as the answer, and the same framework's low damage estimates are the reason its policy conclusions are milder than the physics suggests.")
w("johnson-miti", "MITI and the Japanese Miracle", "Chalmers Johnson", 1982, "1982", "pln grw ins", "dev", "gerschenkron-backwardness list-national",
  "Named the developmental state by describing a bureaucracy that set targets and allocated credit while leaving ownership private, which is neither a plan nor a market and had no place in the categories on offer.")
w("boserup-women", "Woman's Role in Economic Development", "Ester Boserup", 1970, "1970", "grw lab", "dev", "chayanov-peasant",
  "Showed that plough agriculture and colonial extension services pushed women out of farming they had done, so development projects were systematically reducing the position of half the population they were meant to help.")
w("waring-counted", "If Women Counted", "Marilyn Waring", 1988, "1988", "mth lab", "eco", "kuznets-national-income boserup-women",
  "A New Zealand MP examined the national accounting rules and found that childcare, subsistence farming and housework are defined as outside production, so the measure that governs policy records the largest body of work in the world as nothing.")
w("yunus-banker", "Banker to the Poor", "Muhammad Yunus", 1999, "1999", "fin grw", "dev", "stiglitz-weiss de-soto-other-path",
  "Group liability replaced collateral, which made lending to the landless workable and spread worldwide before the trials showed the effects on income are far smaller than the movement claimed.")
w("kornai-shortage", "Economics of Shortage", "Janos Kornai", 1980, "1980", "pln", "his", "kornai-anti-equilibrium mises-calculation",
  "Shortage in socialist economies traced not to planning errors but to enterprises that cannot go bankrupt and therefore demand inputs without limit, which is a systemic diagnosis rather than a complaint about incompetence.")
w("posner-law-economics", "Economic Analysis of Law", "Richard Posner", 1973, "1973", "ins", "chg", "coase-social-cost becker-discrimination",
  "Applied price theory to torts, contracts, crime and procedure, arguing the common law already tends toward efficiency, and it reorganised American legal education more thoroughly than any economics book changed economics.")
w("becker-family", "A Treatise on the Family", "Gary Becker", 1981, "1981", "beh lab", "chg", "becker-human-capital",
  "Marriage, children and divorce modelled as investment and specialisation decisions, which is either the final proof that the method applies to everything or the clearest demonstration of its limits, depending on the reader.")
w("baumol-contestable", "Contestable Markets and the Theory of Industry Structure", "William Baumol", 1982, "1982", "fir", "chg", "alchian-demsetz",
  "If entry and exit are costless, even a monopolist prices competitively, which supplied the intellectual case for airline and telecoms deregulation and depended on an assumption about sunk costs that the airlines then disproved.")
w("sargent-wallace", "Rational Expectations and the Theory of Economic Policy", "Thomas Sargent and Neil Wallace", 1975, "1975", "cyc mny", "chg", "lucas-neutrality",
  "Showed that under rational expectations a systematic monetary rule cannot affect output at all, which is the strongest form of the policy ineffectiveness claim and the high point of the counter-revolution.")

# ---- px per year for each stretch of time ----
SCALE = [
    (-800,   500, 0.35),
    (500,   1500, 0.45),
    (1500,  1750, 1.60),
    (1750,  1870, 5.00),
    (1870,  1918, 10.0),
    (1918,  1945, 17.0),
    (1945,  1973, 20.0),
    (1973,  2000, 22.0),
    (2000,  2030, 24.0),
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
            "title": "The Map of Economics",
            "gutter": "kind of question",
            "lede": ("How a people feeds, lends to and taxes itself, and the documents that tried to "
                     "explain it. Time runs left to right, one lane per kind of question, and an arrow "
                     "means the later work read the earlier one. The line each entry carries is the "
                     "condition in the world that made it appear when it did."),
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
