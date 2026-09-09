#!/usr/bin/env python3
"""Builds frontend/data/psychology.json, the chronological map of psychology.

Every row is a document from the attempt to make the inside of a person into
an object of study. Faculty treatises, psychophysics, reflex experiments,
case histories, intelligence tests, conditioning programmes, cognitive models,
brain lesions, developmental studies and the running argument about whether
any of the findings hold.

Time runs left to right, one lane per kind of question, edges pointing from a
work to the works it drew on. Each row carries a `why`: the condition in the
world that made that document appear when it did.

Run:  python3 scripts/build_psychology.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "frontend" / "data" / "psychology.json"

FIELDS = [
    ("snp", "Sensation & Perception",   "what gets in, and how it is put together"),
    ("lrn", "Learning & Conditioning",  "how behaviour is changed by consequence"),
    ("cog", "Memory & Cognition",       "the machinery between input and output"),
    ("lgt", "Language & Thought",       "the part of mind that runs on symbols"),
    ("dvl", "Development",              "how a mind is assembled over a life"),
    ("prs", "Personality & Difference", "why one person is not another"),
    ("unc", "The Unconscious",          "the part of a person unavailable to that person"),
    ("psy", "Disorder & Therapy",       "what goes wrong, and what is done about it"),
    ("spy", "Social Psychology",        "the person as a function of the situation"),
    ("emo", "Emotion & Motivation",     "what moves a person to act"),
    ("bra", "Brain & Biology",          "the organ, and what damage to it reveals"),
    ("tst", "Measurement & Method",     "how any of this is supposed to be established"),
    ("app", "Applied & Organisational", "psychology sold to an employer or a state"),
]

TRADITIONS = {
    "phi": "Philosophical Prehistory",
    "psx": "Psychophysics & Structuralism",
    "fun": "Functionalism & Pragmatism",
    "bvr": "Behaviourism",
    "psa": "Psychoanalysis",
    "gst": "Gestalt",
    "cgn": "Cognitive",
    "neu": "Neuroscience",
    "dif": "Differential & Psychometric",
    "hum": "Humanistic & Existential",
    "scl": "Social & Cultural",
    "evp": "Evolutionary",
    "cli": "Clinical & Psychiatric",
    "dvp": "Developmental",
    "crt": "Critical & Cross-cultural",
}

ERAS = [
    ("soul", "Before the Laboratory", -350, 1860,
     "The mind belongs to philosophy and to medicine. Faculties are argued about from the armchair, madness is treated as a moral or humoral matter, and the only systematic data come from doctors who noticed that a particular injury took a particular capacity away."),
    ("lab", "The Laboratory", 1860, 1913,
     "German physiologists show that a mental event takes measurable time and that a sensation varies lawfully with a stimulus, and within fifty years there are laboratories, journals and a profession. Everything is measured at once, and the first fights are about whether introspection is evidence."),
    ("schools", "The Warring Schools", 1913, 1945,
     "Three incompatible programmes run in parallel. Behaviourism throws out the mind entirely and gets the funding, psychoanalysis takes the consulting room and the culture, and Gestalt insists the whole is prior to the parts. Meanwhile testing becomes an industry serving armies, schools and immigration boards."),
    ("cogrev", "Cognition and the Clinic", 1945, 1970,
     "War work on radar operators and code produces a vocabulary of channels, storage and information that puts the mind back inside the science, while the same war leaves a generation of damaged men and a psychiatry that will try drugs, therapy and the community in turn."),
    ("estab", "The Cognitive Establishment", 1970, 1995,
     "Cognitive psychology becomes the default, its models are written as programs, and the heuristics literature shows that reasoning fails in specific and repeatable ways. Development, attachment and social cognition mature, and the discipline's most famous experiments about obedience and prisons are already being questioned."),
    ("brain", "The Brain Decade", 1995, 2010,
     "Functional imaging makes the living brain visible to psychology, evolutionary and neuroscientific explanation take over the popular literature, and the field grows faster than its methods can support."),
    ("nowpsy", "Replication and After", 2010, 2030,
     "Large replication projects fail to reproduce a substantial share of published findings, the statistical practices that produced them are named, and the discipline rebuilds around preregistration, larger samples and open data while arguing about what survives."),
]

W = []
def w(i, t, a, y, d, f, tr, inf, why):
    W.append(dict(i=i, t=t, a=a, y=y, d=d, f=f.split(), tr=tr,
                  inf=inf.split() if inf else [], why=why))


# ------------------------------------------------------------- before the laboratory ----
w("de-anima", "De Anima", "Aristotle", -350, "c. 350 BC", "cog snp", "phi", "",
  "The first systematic treatise on the soul as the organising principle of a living body rather than a separate substance, which sets the vocabulary of faculties that European psychology used for two thousand years.")
w("galen-temperaments", "On the Temperaments", "Galen", 170, "c. 170", "prs bra", "phi", "de-anima",
  "Character explained by the balance of four fluids, which is wrong and is the first claim that personality has a bodily cause and can therefore be treated by regimen.")
w("ibn-sina-nafs", "Kitab al-Nafs", "Ibn Sina", 1020, "c. 1020", "cog snp", "phi", "de-anima",
  "The Aristotelian soul reworked with the internal senses located in the ventricles of the brain, and the floating man thought experiment, which is the first argument that self-awareness is prior to any sensation.")
w("descartes-passions", "Les passions de l'ame", "Rene Descartes", 1649, "1649", "emo bra", "phi", "",
  "Locates the interaction of mind and body in the pineal gland and describes the reflex arc, which is the founding statement of the problem that every later psychology either solves or evades.")
w("locke-essay-psy", "An Essay Concerning Human Understanding", "John Locke", 1689, "1689", "cog dvl", "phi", "",
  "The mind at birth is white paper written on by experience, which makes character a product of upbringing and hands education a mandate it has never given back.")
w("hume-treatise-psy", "A Treatise of Human Nature", "David Hume", 1739, "1739", "cog emo", "phi", "locke-essay-psy",
  "Association by resemblance, contiguity and cause proposed as the mechanics of thought, and reason demoted to the slave of the passions, which is associationism stated before there was anyone to test it.")
w("mesmer-magnetism", "Memoire sur la decouverte du magnetisme animal", "Franz Anton Mesmer", 1779, "1779", "unc psy", "cli", "",
  "The magnetic fluid was a fiction and the trances were real, and the royal commission that debunked him identified imagination as the active ingredient, which is the first controlled test of a psychological treatment.")
w("pinel-alienation", "Traite medico-philosophique sur l'alienation mentale", "Philippe Pinel", 1801, "1801", "psy", "cli", "",
  "Written after the Revolution by a physician who removed chains at the Bicetre, arguing that the insane are sick rather than possessed and that a regular humane regime is itself the treatment.")
w("gall-phrenology", "Anatomie et physiologie du systeme nerveux", "Franz Joseph Gall", 1810, "1810", "bra prs", "phi", "galen-temperaments",
  "Faculties assigned to specific bumps on the skull, which is false in every detail and is the origin of the correct and consequential idea that mental functions are localised in the brain.")
w("bell-magendie", "Idea of a New Anatomy of the Brain", "Charles Bell", 1811, "1811", "bra snp", "neu", "descartes-passions",
  "Separated the sensory and motor roots of the spinal nerves, which made the reflex arc a demonstrated anatomical fact and gave psychology its first hard physiological result.")
w("weber-tastsinn", "Der Tastsinn und das Gemeingefuehl", "Ernst Heinrich Weber", 1846, "1846", "snp tst", "psx", "",
  "Found that the smallest detectable difference in weight is a constant proportion rather than a constant amount, which is the first quantitative law of a mental event and the reason psychophysics was possible.")

# ------------------------------------------------------------------- the laboratory ----
w("fechner-elemente", "Elemente der Psychophysik", "Gustav Fechner", 1860, "1860", "snp tst", "psx", "weber-tastsinn",
  "A physicist recovering from a breakdown set out to prove mind and matter are one thing, and produced instead a logarithmic law relating sensation to stimulus and a set of methods that made the mind measurable.")
w("darwin-expression", "The Expression of the Emotions in Man and Animals", "Charles Darwin", 1872, "1872", "emo", "evp", "",
  "Emotional expressions treated as inherited remnants of once-useful actions and documented with photographs and questionnaires from around the world, which is the founding text of both comparative and cross-cultural emotion research.")
w("wundt-grundzuege", "Grundzuege der physiologischen Psychologie", "Wilhelm Wundt", 1874, "1874", "snp tst cog", "psx", "fechner-elemente",
  "The book that declared psychology an independent experimental science, written by the man who then opened the Leipzig laboratory that trained most of the first generation everywhere else.")
w("galton-hereditary-genius", "Hereditary Genius", "Francis Galton", 1869, "1869", "prs tst", "dif", "",
  "Counted eminent relatives to argue ability is inherited, invented the correlation and the twin comparison to do it, and founded both psychometrics and eugenics in the same programme.")
w("ebbinghaus-gedaechtnis", "Ueber das Gedaechtnis", "Hermann Ebbinghaus", 1885, "1885", "cog tst", "psx", "fechner-elemente",
  "Memorised thousands of nonsense syllables on himself under strict conditions and produced the forgetting curve, which showed that a higher mental process could be studied experimentally after all.")
w("james-principles", "The Principles of Psychology", "William James", 1890, "1890", "cog emo prs", "fun", "darwin-expression wundt-grundzuege",
  "Twelve years of writing produced the stream of consciousness, habit as the flywheel of society, and the theory that we feel afraid because we run, and it is still the best written book in the discipline.")
w("charcot-lecons", "Lecons sur les maladies du systeme nerveux", "Jean-Martin Charcot", 1887, "1887", "psy unc", "cli", "mesmer-magnetism",
  "Hysteria demonstrated under hypnosis at the Salpetriere before an audience, which put a psychological cause for a physical symptom on the medical agenda and taught the young Freud what to look for.")
w("janet-automatisme", "L'automatisme psychologique", "Pierre Janet", 1889, "1889", "unc psy", "cli", "charcot-lecons",
  "Dissociation proposed as the mechanism of hysteria, with parts of the mind operating outside awareness, which is the rival account to repression and was buried by Freud's success and has since returned.")
w("pavlov-conditioned", "Conditioned Reflexes", "Ivan Pavlov", 1927, "work from 1897", "lrn bra", "bvr", "bell-magendie",
  "A digestive physiologist noticed his dogs salivated before the food arrived, and turned an annoyance into a method for studying the formation of associations without asking the animal anything.")
w("thorndike-animal", "Animal Intelligence", "Edward Thorndike", 1898, "1898", "lrn tst", "fun", "james-principles",
  "Cats in puzzle boxes learned by gradual selection of what worked rather than by insight, which gave the law of effect and set the terms behaviourism would run on for fifty years.")
w("freud-traumdeutung", "Die Traumdeutung", "Sigmund Freud", 1900, "1900", "unc psy", "psa", "charcot-lecons",
  "The dream as a disguised wish, written in the year the discipline of the laboratory was consolidating, and it takes the opposite bet, that the important part of a mind is the part it hides from itself.")
w("freud-drei-abhandlungen", "Drei Abhandlungen zur Sexualtheorie", "Sigmund Freud", 1905, "1905", "unc dvl", "psa", "freud-traumdeutung",
  "Sexuality traced back into infancy and split into component drives with a developmental sequence, which is the claim that cost him respectability and organised the movement.")
w("binet-simon", "Methodes nouvelles pour le diagnostic du niveau intellectuel", "Alfred Binet and Theodore Simon", 1905, "1905", "tst dvl", "dif", "galton-hereditary-genius",
  "A French ministry asked for a way to identify children needing special schooling, and the resulting age-graded scale was built as a practical triage that Binet insisted did not measure a fixed quantity.")
w("wertheimer-phi", "Experimentelle Studien ueber das Sehen von Bewegung", "Max Wertheimer", 1912, "1912", "snp", "gst", "wundt-grundzuege",
  "Two lights flashed in sequence are seen as one moving light, a perception with no corresponding element in the stimulus, which is the demonstration Gestalt psychology was built on.")

# ------------------------------------------------------------------ the warring schools ----
w("watson-behaviorist", "Psychology as the Behaviorist Views It", "John Watson", 1913, "1913", "lrn tst", "bvr", "thorndike-animal",
  "Declared that psychology should abandon consciousness and introspection entirely for the prediction and control of behaviour, which is a manifesto rather than a finding and reorganised American departments within a decade.")
w("yerkes-army-tests", "Psychological Examining in the United States Army", "Robert Yerkes", 1921, "1921", "tst app", "dif", "binet-simon",
  "Nearly two million recruits tested on group instruments built in weeks, which established mass testing as an industry and produced results on immigrant scores that were used in the 1924 restriction act.")
w("terman-stanford-binet", "The Measurement of Intelligence", "Lewis Terman", 1916, "1916", "tst dvl", "dif", "binet-simon",
  "Binet's triage scale rebuilt as a standardised American test with a fixed ratio quotient, which turned a screening tool into a permanent property of a person against its author's explicit warning.")
w("spearman-abilities", "The Abilities of Man", "Charles Spearman", 1927, "1927", "tst prs", "dif", "galton-hereditary-genius",
  "Test scores correlate positively across every domain, so Spearman posited one general factor underlying them, which is both the most replicated result in psychology and the most disputed interpretation.")
w("koehler-mentality-apes", "Intelligenzpruefungen an Menschenaffen", "Wolfgang Koehler", 1917, "1917", "cog lrn", "gst", "wertheimer-phi thorndike-animal",
  "Chimpanzees stranded on Tenerife during the war solved problems suddenly after a pause rather than by trial and error, which is the Gestalt counterexample to the law of effect.")
w("jung-typen", "Psychologische Typen", "Carl Gustav Jung", 1921, "1921", "prs unc", "psa", "freud-traumdeutung",
  "Written after his break with Freud, proposing introversion and extraversion and four functions, which is a weak theory and the direct ancestor of every commercial personality inventory.")
w("adler-individual", "Praxis und Theorie der Individualpsychologie", "Alfred Adler", 1920, "1920", "prs psy", "psa", "freud-drei-abhandlungen",
  "Relocated the engine of personality from sexuality to compensation for inferiority and to social interest, which is the first serious defection from Freud and the source of a large self-help literature.")
w("watson-little-albert", "Conditioned Emotional Reactions", "John Watson and Rosalie Rayner", 1920, "1920", "lrn emo", "bvr", "watson-behaviorist",
  "An eleven-month-old was conditioned to fear a white rat, which was reported as proof that emotions are built by association, and the study is methodologically threadbare and it set the agenda anyway.")
w("piaget-langage", "Le langage et la pensee chez l'enfant", "Jean Piaget", 1923, "1923", "dvl lgt", "dvp", "binet-simon",
  "A biologist scoring Binet tests noticed the wrong answers were systematic by age, and spent sixty years arguing that a child's mind passes through qualitatively different structures rather than accumulating facts.")
w("vygotsky-thought-language", "Myshlenie i rech", "Lev Vygotsky", 1934, "1934", "dvl lgt", "scl", "piaget-langage",
  "Argued against Piaget that thought is internalised social speech and that development is led by what a child can do with help, and it was suppressed in the Soviet Union for twenty years and arrived in the West in 1962.")
w("luria-mind-mnemonist", "The Mind of a Mnemonist", "Alexander Luria", 1968, "case from 1929", "cog bra", "neu", "vygotsky-thought-language",
  "Thirty years following one man who could not forget, showing that a limitless memory is a disability because he could not abstract, which is a case history used as an argument about the function of forgetting.")
w("bartlett-remembering", "Remembering", "Frederic Bartlett", 1932, "1932", "cog", "cgn", "ebbinghaus-gedaechtnis",
  "English students retelling a Native American folk tale reshaped it toward their own expectations, which introduced the schema and showed memory is reconstruction rather than storage.")
w("skinner-behavior-organisms", "The Behavior of Organisms", "Burrhus Frederic Skinner", 1938, "1938", "lrn tst", "bvr", "thorndike-animal watson-behaviorist",
  "Operant conditioning with cumulative records from single animals, arguing that schedules of reinforcement shape behaviour more powerfully than any pairing of stimuli, and that statistical groups hide the process.")
w("hull-principles-behavior", "Principles of Behavior", "Clark Hull", 1943, "1943", "lrn tst", "bvr", "skinner-behavior-organisms pavlov-conditioned",
  "Behaviour derived from numbered postulates in the manner of Newton, which was the most ambitious formal theory the field had produced and collapsed under the weight of its own free parameters.")
w("tolman-cognitive-maps", "Cognitive Maps in Rats and Men", "Edward Tolman", 1948, "1948", "lrn cog", "cgn", "hull-principles-behavior skinner-behavior-organisms",
  "Rats that had wandered a maze without reward ran it correctly once rewarded, so they had learned a map rather than a chain of responses, which is a mental representation demonstrated inside the behaviourist programme.")
w("allport-personality", "Personality, A Psychological Interpretation", "Gordon Allport", 1937, "1937", "prs", "dif", "james-principles",
  "Established personality as a field by working through the trait vocabulary of the dictionary, and insisted on the individual case against the actuarial approach that later won.")
w("murray-explorations", "Explorations in Personality", "Henry Murray", 1938, "1938", "prs unc tst", "psa", "jung-typen",
  "A taxonomy of needs plus the Thematic Apperception Test, in which a person's stories about ambiguous pictures are read as evidence about motives they will not report.")
w("cannon-bodily-changes", "Bodily Changes in Pain, Hunger, Fear and Rage", "Walter Cannon", 1915, "1915", "emo bra", "neu", "darwin-expression james-principles",
  "Showed that the same sympathetic arousal accompanies quite different emotions, which is the physiological refutation of the James theory and the origin of fight or flight.")
w("selye-stress", "A Syndrome Produced by Diverse Nocuous Agents", "Hans Selye", 1936, "1936", "bra emo", "neu", "cannon-bodily-changes",
  "Rats exposed to any severe insult showed the same three-stage adrenal response, which created stress as a general biological category and eventually as a public one.")

# --------------------------------------------------------------- cognition and the clinic ----
w("craik-nature-explanation", "The Nature of Explanation", "Kenneth Craik", 1943, "1943", "cog", "cgn", "bartlett-remembering",
  "Proposed that the nervous system builds a small-scale model of reality and runs it ahead of events, which is the mental model idea stated by a man who died at thirty-one and was picked up a decade later.")
w("mcculloch-pitts", "A Logical Calculus of the Ideas Immanent in Nervous Activity", "Warren McCulloch and Walter Pitts", 1943, "1943", "bra cog", "neu", "",
  "Neurons idealised as logic gates, which showed a network of them could compute any logical function and is the ancestor of both artificial neural networks and computational neuroscience.")
w("hebb-organization", "The Organization of Behavior", "Donald Hebb", 1949, "1949", "bra lrn", "neu", "mcculloch-pitts",
  "Cells that fire together wire together, offered as a mechanism by which experience changes a brain, which gave learning a physical substrate and is the most quoted sentence in neuroscience.")
w("shannon-communication", "A Mathematical Theory of Communication", "Claude Shannon", 1948, "1948", "cog tst", "cgn", "",
  "Information defined as reduction of uncertainty and measured in bits, which handed psychology a way to talk about capacity and channels without appealing to consciousness.")
w("miller-magical-seven", "The Magical Number Seven, Plus or Minus Two", "George Miller", 1956, "1956", "cog tst", "cgn", "shannon-communication",
  "Immediate memory holds about seven items regardless of how much each contains, so the limit is on chunks rather than on information, which is the finding that made a limited-capacity processor the standard picture.")
w("broadbent-perception-communication", "Perception and Communication", "Donald Broadbent", 1958, "1958", "cog snp app", "cgn", "shannon-communication",
  "Built from wartime work on why radar and radio operators miss messages, it proposes an early filter that selects one channel for further processing, which is the first flow diagram model of the mind.")
w("chomsky-review-skinner", "A Review of B. F. Skinner's Verbal Behavior", "Noam Chomsky", 1959, "1959", "lgt lrn", "cgn", "skinner-behavior-organisms",
  "Argued that reinforcement cannot explain how a child produces sentences never heard before, and the review did more damage to behaviourism than any experiment because it attacked the programme at its most ambitious claim.")
w("chomsky-syntactic", "Syntactic Structures", "Noam Chomsky", 1957, "1957", "lgt cog", "cgn", "",
  "Grammar presented as a finite rule system generating infinite sentences, which made language a formal object and set psychology the problem of how a child acquires such a system from what it hears.")
w("newell-simon-gps", "Report on a General Problem-Solving Program", "Allen Newell and Herbert Simon", 1959, "1959", "cog lgt", "cgn", "miller-magical-seven",
  "A program that solved problems by means-ends analysis and whose trace could be compared with a person thinking aloud, which is the moment a computer model becomes a psychological theory.")
w("miller-galanter-pribram", "Plans and the Structure of Behavior", "George Miller, Eugene Galanter and Karl Pribram", 1960, "1960", "cog", "cgn", "newell-simon-gps miller-magical-seven",
  "Replaced the reflex arc with a test-operate-test-exit loop as the unit of behaviour, which is the manifesto of the cognitive revolution written by people who had been trained as behaviourists.")
w("neisser-cognitive", "Cognitive Psychology", "Ulric Neisser", 1967, "1967", "cog snp", "cgn", "broadbent-perception-communication miller-galanter-pribram",
  "The textbook that named the field and organised it around the flow of information from sensory store to memory, written by a man who spent the rest of his career arguing it had become too artificial.")
w("harlow-affectional", "The Nature of Love", "Harry Harlow", 1958, "1958", "dvl emo", "dvp", "watson-little-albert",
  "Infant monkeys chose a cloth mother over a wire one that fed them, which destroyed the drive-reduction account of attachment and did so through experiments that are now themselves an ethical case study.")
w("bowlby-attachment", "Attachment", "John Bowlby", 1969, "1969", "dvl emo", "dvp", "harlow-affectional freud-drei-abhandlungen",
  "A psychoanalyst who had studied delinquent boys and wartime evacuees rebuilt the mother-child bond as an evolved behavioural system, which is the theory that moved child-rearing advice and hospital visiting rules.")
w("ainsworth-strange-situation", "Patterns of Attachment", "Mary Ainsworth", 1978, "1978", "dvl tst", "dvp", "bowlby-attachment",
  "Turned Bowlby's theory into a twenty-minute laboratory procedure with classifiable outcomes, which is what made attachment a research industry and also what narrowed it to what the procedure could see.")
w("piaget-construction-reel", "La construction du reel chez l'enfant", "Jean Piaget", 1937, "1937", "dvl cog", "dvp", "piaget-langage",
  "Object permanence, tracked in his own three children, showing that an infant has to build the idea that things continue to exist, which is a claim about knowledge established from a nursery.")
w("asch-conformity", "Opinions and Social Pressure", "Solomon Asch", 1955, "1955", "spy", "scl", "wertheimer-phi",
  "A third of judgements about obvious line lengths went along with a unanimous wrong majority, run by a man who was interested in how much independence survived rather than in how much conformity there was.")
w("festinger-dissonance", "A Theory of Cognitive Dissonance", "Leon Festinger", 1957, "1957", "spy cog", "scl", "asch-conformity",
  "Holding two incompatible cognitions is aversive and gets resolved by changing the easier one, which explains why paying someone less to lie makes them believe it more and why prophecy failing strengthens a cult.")
w("milgram-obedience", "Behavioral Study of Obedience", "Stanley Milgram", 1963, "1963", "spy", "scl", "asch-conformity",
  "Run in the shadow of the Eichmann trial, it found ordinary volunteers delivering what they believed were lethal shocks on instruction, and the archive later showed the experimenter improvised prods well beyond the script.")
w("adorno-authoritarian-psy", "The Authoritarian Personality", "Theodor Adorno and others", 1950, "1950", "prs spy tst", "crt", "freud-drei-abhandlungen",
  "Built a personality scale out of psychoanalysis and survey method to find who is susceptible to fascism, and its assumption that the syndrome only exists on the right is the criticism that has outlived the instrument.")
w("rogers-client-centered", "Client-Centered Therapy", "Carl Rogers", 1951, "1951", "psy prs", "hum", "",
  "Therapy without interpretation or direction, resting on unconditional regard, and Rogers also recorded and transcribed sessions, which made psychotherapy an empirical subject for the first time.")
w("maslow-motivation", "A Theory of Human Motivation", "Abraham Maslow", 1943, "1943", "emo prs", "hum", "",
  "The hierarchy of needs, proposed with almost no evidence, which has never been supported in the form drawn as a pyramid and is the single best-known diagram in the field.")
w("eysenck-effects-psychotherapy", "The Effects of Psychotherapy", "Hans Eysenck", 1952, "1952", "psy tst", "dif", "",
  "Claimed that neurotic patients improved at the same rate treated or not, which was statistically weak and forced psychotherapy to start producing outcome trials in order to answer it.")
w("beck-cognitive-depression", "Thinking and Depression", "Aaron Beck", 1963, "1963", "psy cog", "cli", "bartlett-remembering rogers-client-centered",
  "A psychoanalyst found that depressed patients reported automatic negative thoughts rather than repressed anger, and built a short structured therapy around changing them that could be manualised and tested.")
w("wolpe-reciprocal", "Psychotherapy by Reciprocal Inhibition", "Joseph Wolpe", 1958, "1958", "psy lrn", "bvr", "pavlov-conditioned watson-little-albert",
  "Phobias treated by graded exposure paired with relaxation, derived directly from conditioning experiments on cats, which is the first therapy built out of laboratory learning theory and it worked.")
w("dsm-ii", "Diagnostic and Statistical Manual, second edition", "American Psychiatric Association", 1968, "1968", "psy tst", "cli", "freud-traumdeutung",
  "Diagnoses defined in a paragraph of psychoanalytic prose each, which produced such poor agreement between clinicians that the next revision abandoned theory for checklists.")
w("laing-divided-self", "The Divided Self", "Ronald David Laing", 1960, "1960", "psy", "hum", "rogers-client-centered",
  "Schizophrenic speech read as an intelligible response to an untenable family position, which made the patient's account central and supplied the anti-psychiatry movement with its most serious book.")
w("goffman-asylums-psy", "Asylums", "Erving Goffman", 1961, "1961", "psy", "crt", "laing-divided-self",
  "A year undercover in a mental hospital arguing that much of what looks like illness is an adjustment to the institution, which contributed directly to the emptying of the asylums.")
w("sperry-split-brain", "Cerebral Organization and Behavior", "Roger Sperry", 1961, "1961", "bra cog", "neu", "hebb-organization",
  "Patients whose hemispheres had been surgically separated behaved as though two centres of awareness occupied one skull, which is the strongest evidence anywhere that the unity of a person is an achievement of connection.")
w("scoville-milner-hm", "Loss of Recent Memory after Bilateral Hippocampal Lesions", "William Scoville and Brenda Milner", 1957, "1957", "bra cog", "neu", "",
  "One patient who could not form new conscious memories but could learn a motor skill and improve at it while denying he had done it before, which split memory into systems and did so from a single surgical accident.")
w("hubel-wiesel", "Receptive Fields of Single Neurones in the Cat's Striate Cortex", "David Hubel and Torsten Wiesel", 1959, "1959", "bra snp", "neu", "wertheimer-phi",
  "Individual cortical cells respond to edges at particular orientations, which showed perception is built up by feature detectors and gave vision science its hierarchy.")

# ------------------------------------------------------------ the cognitive establishment ----
w("tversky-kahneman-heuristics", "Judgment under Uncertainty, Heuristics and Biases", "Amos Tversky and Daniel Kahneman", 1974, "1974", "cog spy", "cgn", "miller-magical-seven newell-simon-gps",
  "Showed that people judge probability by representativeness, availability and anchoring, which produces errors that are systematic and predictable, so irrationality became a research programme rather than noise.")
w("kahneman-tversky-prospect", "Prospect Theory", "Daniel Kahneman and Amos Tversky", 1979, "1979", "cog emo", "cgn", "tversky-kahneman-heuristics",
  "Losses hurt about twice as much as equivalent gains please, and everything is judged from a reference point, which is the result that carried psychology into economics and eventually to a Nobel prize.")
w("baddeley-working-memory", "Working Memory", "Alan Baddeley and Graham Hitch", 1974, "1974", "cog", "cgn", "miller-magical-seven",
  "Short-term memory split into a phonological loop, a visuospatial sketchpad and a controller, which replaced a single store with components that could be selectively knocked out by interfering tasks.")
w("tulving-episodic", "Episodic and Semantic Memory", "Endel Tulving", 1972, "1972", "cog", "cgn", "scoville-milner-hm",
  "Separated memory for events you can relive from knowledge you simply have, which explained the amnesic pattern and made mental time travel a testable capacity.")
w("loftus-eyewitness", "Reconstruction of Automobile Destruction", "Elizabeth Loftus and John Palmer", 1974, "1974", "cog app", "cgn", "bartlett-remembering",
  "Changing one verb in a question about a filmed crash changed the speed people reported and made them remember broken glass that was not there, which took memory research into courtrooms and into the recovered memory fight.")
w("marr-vision", "Vision", "David Marr", 1982, "posthumous", "snp cog", "cgn", "hubel-wiesel newell-simon-gps",
  "Insisted that any information-processing system must be understood at three levels, the problem, the algorithm and the hardware, which is the clearest statement of what a computational theory in psychology has to supply.")
w("rumelhart-mcclelland-pdp", "Parallel Distributed Processing", "David Rumelhart and James McClelland", 1986, "1986", "cog bra", "cgn", "hebb-organization mcculloch-pitts",
  "Cognition modelled as activation spreading over simple units with learned weights, which recovered the neural approach abandoned in the 1960s and is the direct ancestor of contemporary machine learning.")
w("gibson-ecological", "The Ecological Approach to Visual Perception", "James Gibson", 1979, "1979", "snp", "cgn", "",
  "Argued that the optic array of a moving animal already contains the information, so perception needs no internal reconstruction, which is the standing alternative to every computational account of seeing.")
w("bandura-social-learning", "Social Learning Theory", "Albert Bandura", 1977, "1977", "lrn spy dvl", "scl", "skinner-behavior-organisms",
  "Children who watched an adult hit a doll copied it without any reinforcement, which showed that observation alone changes behaviour and put a model of the self into learning theory.")
w("seligman-helplessness", "Helplessness", "Martin Seligman", 1975, "1975", "lrn psy emo", "cli", "skinner-behavior-organisms",
  "Dogs that could not escape shock stopped trying even when escape became possible, which was carried across to human depression as a theory about explanatory style and eventually to positive psychology.")
w("rosenhan-sane-places", "On Being Sane in Insane Places", "David Rosenhan", 1973, "1973", "psy tst", "crt", "goffman-asylums-psy",
  "Pseudopatients reporting one word were admitted and everything they subsequently did was read as illness, which humiliated psychiatry into rewriting its manual, and the study's own records were later found to be unreliable.")
w("dsm-iii", "Diagnostic and Statistical Manual, third edition", "American Psychiatric Association", 1980, "1980", "psy tst", "cli", "dsm-ii rosenhan-sane-places",
  "Replaced psychoanalytic description with lists of observable criteria in order to make diagnosis reproducible, which achieved reliability, said nothing about validity, and reorganised research funding around its categories.")
w("zimbardo-stanford-prison", "A Study of Prisoners and Guards in a Simulated Prison", "Philip Zimbardo", 1973, "1973", "spy", "scl", "milgram-obedience",
  "Students assigned as guards became abusive within days, which was taught for forty years as proof that situations overwhelm character, and the tapes show the experimenters instructing the guards to be tough.")
w("tajfel-social-identity", "An Integrative Theory of Intergroup Conflict", "Henri Tajfel and John Turner", 1979, "1979", "spy", "scl", "asch-conformity",
  "People assigned to groups on a meaningless criterion immediately favoured their own, which shows that a group boundary alone is enough to produce discrimination without any conflict of interest.")
w("nisbett-wilson-telling", "Telling More Than We Can Know", "Richard Nisbett and Timothy Wilson", 1977, "1977", "cog spy tst", "cgn", "festinger-dissonance",
  "People confidently report reasons for their choices that the experimental manipulation shows are wrong, which undermines introspective report as evidence across the whole discipline.")
w("gilligan-different-voice-psy", "In a Different Voice", "Carol Gilligan", 1982, "1982", "dvl prs", "crt", "kohlberg-moral",
  "Argued that a scale of moral development built from boys' answers scored girls as deficient, which is a specific complaint about one instrument and a general lesson about who a norm is built from.")
w("kohlberg-moral", "The Development of Modes of Moral Thinking", "Lawrence Kohlberg", 1958, "1958", "dvl", "dvp", "piaget-langage",
  "Moral reasoning staged by how children justify answers to dilemmas rather than by what they answer, which made ethics a developmental variable and set the target Gilligan later attacked.")
w("baron-cohen-mind", "Does the Autistic Child Have a Theory of Mind?", "Simon Baron-Cohen, Alan Leslie and Uta Frith", 1985, "1985", "dvl cog", "dvp", "piaget-construction-reel",
  "Autistic children failed a false-belief task that younger typical children passed, which proposed a specific cognitive deficit in place of the parenting explanations then current.")
w("bronfenbrenner-ecology", "The Ecology of Human Development", "Urie Bronfenbrenner", 1979, "1979", "dvl", "dvp", "vygotsky-thought-language",
  "Development placed inside nested systems from the family to the culture, written by a man who had helped design Head Start and thought laboratory developmental psychology studied strange behaviour in strange places.")
w("ekman-universals", "Universals and Cultural Differences in Facial Expressions of Emotion", "Paul Ekman", 1971, "1971", "emo", "evp", "darwin-expression",
  "Fore people in New Guinea with no exposure to Western media matched the same facial expressions to the same stories, which revived Darwin's claim and became the basis of a large and contested security industry.")
w("schachter-singer", "Cognitive, Social and Physiological Determinants of Emotional State", "Stanley Schachter and Jerome Singer", 1962, "1962", "emo spy", "scl", "cannon-bodily-changes festinger-dissonance",
  "Injected arousal was experienced as anger or euphoria depending on what the room supplied as an explanation, which makes an emotion an interpretation of a bodily state.")
w("olds-milner-reward", "Positive Reinforcement Produced by Electrical Stimulation of Septal Area", "James Olds and Peter Milner", 1954, "1954", "bra emo lrn", "neu", "hebb-organization",
  "Rats pressed a lever to stimulate one brain region until they collapsed, which located reward in tissue and is the origin of everything later said about dopamine and addiction.")
w("mischel-personality-assessment", "Personality and Assessment", "Walter Mischel", 1968, "1968", "prs tst", "scl", "allport-personality",
  "Showed that trait scores predict behaviour in a specific situation only weakly, which nearly destroyed personality psychology and forced the field to defend traits as aggregates rather than as predictors of single acts.")
w("costa-mccrae-five-factor", "Four Ways Five Factors Are Basic", "Paul Costa and Robert McCrae", 1992, "1992", "prs tst", "dif", "mischel-personality-assessment allport-personality",
  "The trait vocabulary reduced repeatedly to the same five dimensions across languages and instruments, which is the settlement that ended the person-situation war and is now the field's standard description.")
w("jensen-how-much", "How Much Can We Boost IQ and Scholastic Achievement?", "Arthur Jensen", 1969, "1969", "tst dvl", "dif", "spearman-abilities terman-stanford-binet",
  "Argued compensatory education had failed because the group gap was substantially genetic, which produced a decades-long fight in which the strong version of the claim has not been supported and the article shaped the terms anyway.")
w("gould-mismeasure", "The Mismeasure of Man", "Stephen Jay Gould", 1981, "1981", "tst psy", "crt", "jensen-how-much yerkes-army-tests",
  "A history of skull measuring and army testing arguing that reification and unconscious bias drove the results, and Gould's own reanalysis of Morton's skulls was itself later found to be mistaken.")
w("flynn-massive-gains", "Massive IQ Gains in 14 Nations", "James Flynn", 1987, "1987", "tst dvl", "dif", "jensen-how-much",
  "Test scores rose about three points a decade everywhere they were tracked, which is far too fast for genetics and means the tests are measuring something that changes with the century.")

# ---------------------------------------------------------------------- the brain decade ----
w("damasio-descartes-error", "Descartes' Error", "Antonio Damasio", 1994, "1994", "emo bra", "neu", "sperry-split-brain",
  "Patients with damage to ventromedial prefrontal cortex reason well and choose disastrously, which shows emotion is part of decision rather than an interference with it, argued from one nineteenth-century railway accident and several modern cases.")
w("ledoux-emotional-brain", "The Emotional Brain", "Joseph LeDoux", 1996, "1996", "emo bra", "neu", "olds-milner-reward",
  "Fear conditioning traced through the amygdala on a fast route that bypasses the cortex, which gives a mechanism for reactions that precede any judgement and became the standard model of anxiety.")
w("posner-raichle-images", "Images of Mind", "Michael Posner and Marcus Raichle", 1994, "1994", "bra cog tst", "neu", "marr-vision",
  "The book that introduced functional imaging to psychology as a routine tool, and the subtraction logic it popularised is also the source of the field's later trouble with underpowered scanning studies.")
w("cosmides-tooby-adapted", "The Adapted Mind", "Leda Cosmides and John Tooby", 1992, "1992", "cog emo lgt", "evp", "chomsky-syntactic ekman-universals",
  "Argued the mind is a set of special-purpose modules built for ancestral problems rather than a general learner, with the cheating detection result as its showpiece, which founded evolutionary psychology and its critics in one volume.")
w("pinker-language-instinct", "The Language Instinct", "Steven Pinker", 1994, "1994", "lgt dvl", "evp", "chomsky-syntactic cosmides-tooby-adapted",
  "Chomsky's argument written for the public with evidence from creoles, deaf children inventing sign and specific language impairment, which made nativism a popular position and drew the counterattack from usage-based learning.")
w("tomasello-cultural-origins", "The Cultural Origins of Human Cognition", "Michael Tomasello", 1999, "1999", "dvl lgt emo", "dvp", "vygotsky-thought-language cosmides-tooby-adapted",
  "Human children and not apes point to share attention, and Tomasello argues that this one capacity for joint attention is the ratchet that makes culture accumulate, which is a small mechanism carrying a very large claim.")
w("greenwald-iat", "Measuring Individual Differences in Implicit Cognition", "Anthony Greenwald and others", 1998, "1998", "spy tst", "scl", "nisbett-wilson-telling",
  "A reaction time task offered as a measure of attitudes people will not or cannot report, which was adopted enormously by institutions and whose test-retest reliability and predictive power are both weak.")
w("seligman-positive", "Positive Psychology, An Introduction", "Martin Seligman and Mihaly Csikszentmihalyi", 2000, "2000", "emo psy app", "hum", "seligman-helplessness maslow-motivation",
  "A presidential programme to study wellbeing rather than pathology, which generated an industry, several of the most prominent failed replications in the field, and a real body of work on what people actually report enjoying.")
w("gigerenzer-fast-frugal", "Simple Heuristics That Make Us Smart", "Gerd Gigerenzer and others", 1999, "1999", "cog tst", "cgn", "tversky-kahneman-heuristics",
  "Argues the heuristics that produce laboratory biases are efficient in the environments they evolved for, so the question is fit between mind and world rather than deviation from a logical norm.")
w("henrich-weird", "The Weirdest People in the World?", "Joseph Henrich, Steven Heine and Ara Norenzayan", 2010, "2010", "spy tst psy", "crt", "cosmides-tooby-adapted",
  "Showed that most published findings rest on Western, educated, industrialised, rich and democratic undergraduates who are outliers on many of the measures tested, which puts a question mark over the generalisation in every textbook.")

# ------------------------------------------------------------------ replication and after ----
w("simmons-false-positive", "False-Positive Psychology", "Joseph Simmons, Leif Nelson and Uri Simonsohn", 2011, "2011", "tst", "crt", "",
  "Demonstrated by experiment that ordinary analytic freedom, adding subjects until significance and choosing among measures, can make anything come out significant, and listed the disclosure rules that would stop it.")
w("bem-feeling-future", "Feeling the Future", "Daryl Bem", 2011, "2011", "tst spy", "crt", "",
  "A respected researcher used standard accepted methods to produce nine experiments supporting precognition in a top journal, which was the demonstration the field could not ignore that the methods themselves were broken.")
w("osc-reproducibility", "Estimating the Reproducibility of Psychological Science", "Open Science Collaboration", 2015, "2015", "tst", "crt", "simmons-false-positive bem-feeling-future",
  "Two hundred and seventy researchers replicated one hundred studies and about a third came out, with effect sizes half the originals, which turned a suspicion into a measured property of the literature.")
w("kahneman-thinking", "Thinking, Fast and Slow", "Daniel Kahneman", 2011, "2011", "cog emo", "cgn", "kahneman-tversky-prospect gigerenzer-fast-frugal",
  "The two-system summary of forty years of work, published just before several of the priming chapters failed to replicate, and its author's public acknowledgement of that is the most useful thing in the episode.")
w("barrett-how-emotions", "How Emotions Are Made", "Lisa Feldman Barrett", 2017, "2017", "emo bra", "neu", "ekman-universals schachter-singer",
  "Argues from meta-analysis that there are no consistent bodily or neural signatures for discrete emotions, which are constructed on the spot from affect plus concepts, and this is the sharpest current attack on the basic emotion programme.")
w("nosek-preregistration", "The Preregistration Revolution", "Brian Nosek and others", 2018, "2018", "tst", "crt", "osc-reproducibility",
  "States the case for committing to hypotheses and analyses before seeing the data, which separates prediction from postdiction and is the main structural fix the field has actually adopted.")
w("insel-rdoc", "Research Domain Criteria", "Thomas Insel and others", 2010, "2010", "psy bra tst", "cli", "dsm-iii",
  "The American funding agency declared it would stop organising research around manual categories and fund work on biological and behavioural dimensions instead, which is an official statement that thirty years of diagnosis had not produced a mechanism.")
w("cuijpers-therapy-meta", "The Efficacy of Psychotherapy for Depression", "Pim Cuijpers and others", 2010, "2010", "psy tst", "cli", "beck-cognitive-depression eysenck-effects-psychotherapy",
  "Meta-analyses correcting for publication bias found therapy effects for depression roughly half the size the literature reported, and comparable across quite different therapies, which revives the question of what the active ingredient is.")
w("hari-lost-connections", "Lost Connections", "Johann Hari", 2018, "2018", "psy", "crt", "cuijpers-therapy-meta insel-rdoc",
  "A journalist assembles the case that depression tracks social conditions more than serotonin, which overstates the research in places and reflects a real collapse of confidence in the chemical account.")
w("moncrieff-serotonin", "The Serotonin Theory of Depression", "Joanna Moncrieff and others", 2022, "2022", "psy bra", "crt", "insel-rdoc",
  "An umbrella review finding no consistent evidence that depression is caused by low serotonin, which was uncontroversial among specialists and shocking to a public that had been told otherwise for thirty years.")
w("twenge-igen", "iGen", "Jean Twenge", 2017, "2017", "dvl app spy", "dif", "flynn-massive-gains",
  "Cohort survey data showing sharp changes in adolescent mental health and sociability from about 2012, attributed to smartphones, and the size of the effect is the live argument rather than the existence of the trend.")
w("haidt-anxious-generation", "The Anxious Generation", "Jonathan Haidt", 2024, "2024", "dvl psy app", "scl", "twenge-igen",
  "Argues that a play-based childhood was replaced by a phone-based one and that the mental health decline follows from it, which is the most consequential current attempt to move a public health policy on psychological evidence.")
w("clark-surfing-uncertainty", "Surfing Uncertainty", "Andy Clark", 2016, "2016", "cog snp bra", "cgn", "marr-vision rumelhart-mcclelland-pdp",
  "Predictive processing presented as one principle for perception, action and learning, in which the brain is always guessing ahead and only propagating error, which is the closest thing to a unifying theory currently on offer.")
w("friston-free-energy", "The Free-Energy Principle", "Karl Friston", 2010, "2010", "bra cog", "neu", "rumelhart-mcclelland-pdp",
  "Proposes that any self-organising system that persists must minimise surprise about its own sensory states, which is either the deepest formal statement in neuroscience or unfalsifiable, and the field has not settled which.")

# ---------------------------------------------- depth psychology and psychology at work ----
w("breuer-freud-studien", "Studien ueber Hysterie", "Josef Breuer and Sigmund Freud", 1895, "1895", "unc psy", "psa", "charcot-lecons janet-automatisme",
  "The talking cure named from Anna O's own phrase, with symptoms disappearing when their occasion was recalled under hypnosis, which is the case material the whole movement was built on and which Breuer later distanced himself from.")
w("freud-psychopathology-everyday", "Zur Psychopathologie des Alltagslebens", "Sigmund Freud", 1901, "1901", "unc cog", "psa", "freud-traumdeutung",
  "Slips, forgettings and misreadings presented as motivated rather than accidental, which is what carried the unconscious out of the clinic and into ordinary conversation, where it has stayed.")
w("klein-psychoanalysis-children", "Die Psychoanalyse des Kindes", "Melanie Klein", 1932, "1932", "unc dvl", "psa", "freud-drei-abhandlungen",
  "Analysis conducted through a child's play rather than through speech, producing an account of infancy dominated by envy and phantasy, which split the London society into two schools that still divide it.")
w("winnicott-playing-reality", "Playing and Reality", "Donald Winnicott", 1971, "1971", "unc dvl", "psa", "klein-psychoanalysis-children bowlby-attachment",
  "A paediatrician who had seen sixty thousand consultations proposed the transitional object and the good-enough mother, which lowered the demand on parents at the moment expert advice was raising it everywhere else.")
w("lacan-ecrits", "Ecrits", "Jacques Lacan", 1966, "1966", "unc lgt", "psa", "freud-traumdeutung",
  "Freud reread through structural linguistics so that the unconscious is structured like a language, which is why psychoanalysis survived in French departments of literature long after it left the clinic.")
w("ellenberger-discovery", "The Discovery of the Unconscious", "Henri Ellenberger", 1970, "1970", "unc psy", "cli", "janet-automatisme freud-traumdeutung",
  "A historian showed that the dynamic unconscious had a long lineage before Freud and that several founding case histories were not what their authors reported, which is where the archival criticism of the movement begins.")
w("crews-freud-wars", "The Memory Wars", "Frederick Crews", 1995, "1995", "unc psy", "crt", "ellenberger-discovery loftus-eyewitness",
  "Assembles the archival case against Freud's own accounts alongside the recovered memory disasters of the early nineties, which is the point at which the argument moved from theory to what the records actually show.")
w("munsterberg-industrial", "Psychology and Industrial Efficiency", "Hugo Munsterberg", 1913, "1913", "app tst", "fun", "wundt-grundzuege",
  "A Wundt student in America offered employers selection tests and fatigue studies, which is the founding text of industrial psychology and the moment the laboratory started selling to management.")
w("hawthorne-management-worker", "Management and the Worker", "Fritz Roethlisberger and William Dickson", 1939, "1939", "app spy", "scl", "munsterberg-industrial",
  "Five years of observation at a Western Electric plant found the informal work group setting output regardless of incentive schemes, and gave the field the durable problem that being studied changes what is studied.")
w("herzberg-motivation-work", "The Motivation to Work", "Frederick Herzberg", 1959, "1959", "app emo", "hum", "maslow-motivation hawthorne-management-worker",
  "Separated the conditions whose absence makes people miserable from the factors that actually motivate, which is the argument behind every subsequent attempt to redesign a job rather than raise the pay.")
w("mcgregor-human-side", "The Human Side of Enterprise", "Douglas McGregor", 1960, "1960", "app spy", "hum", "herzberg-motivation-work rogers-client-centered",
  "Two opposed assumptions managers hold about whether people want to work, with the argument that each assumption produces the behaviour that confirms it, which is a self-fulfilling prophecy applied to an organisation chart.")
w("schmidt-hunter-validity", "The Validity and Utility of Selection Methods in Personnel Psychology", "Frank Schmidt and John Hunter", 1998, "1998", "app tst prs", "dif", "spearman-abilities munsterberg-industrial",
  "Eighty-five years of hiring studies pooled to rank predictors, with cognitive ability and structured interviews on top and unstructured interviews near the bottom, which is the most policy-relevant finding the field has and the most ignored.")

SCALE = [
    (-350, 1860, 0.11),
    (1860, 1913, 5.00),
    (1913, 1945, 14.0),
    (1945, 1970, 20.0),
    (1970, 1995, 24.0),
    (1995, 2010, 26.0),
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
            "title": "The Map of Psychology",
            "gutter": "kind of question",
            "lede": ("The attempt to make the inside of a person into an object of study. Time runs left "
                     "to right, one lane per kind of question, and an arrow means the later work read the "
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
