import random
import math

# ["", ""]

abbreviations_1 = [
    ["nadra", "national database and registration authority"],
    ["dna", "deoxyribonucleic acid"],
    ["atm", "automated teller machine"],
    ["ecg", "electrocardiogram"],
    ["saarc", "south asian association of regional cooperation"],
    ["uno", "united nations organization"],
    ["aids", "acquired immunodeficiency syndrome"],
    ["pin", "personal identification module"],
    ["lan", "local area network"],
    ["wan", "wide area network"],
    ["g.t road", "grand trunk road"],
    ["cd", "compact disk"],
    ["dvd", "digital versatile disk"],
    ["ibm", "international business machine"],
    ["icu", "intensive care unit"],
    ["gst", "goods and service tax"],
    ["gnp", "gross national product"],
    ["gdp", "gross domestic product"],
    ["ngo", "non-government organizations"],
    ["laser", "light amplification by the stimulated emission of radiation"],
    ["nic", "national identification card"],
    ["suparco", "pakistan space and upper atmosphere research commission"],
    ["nato", "north atlantic treaty organization"],
    ["nasa", "national aeronautics and space administration"],
    ["icc", "international cricket council"],
    ["plo", "palestine liberation organization"],
    ["radar", "radio detection and ranging"],
    ["sonar", "sound navigation and ranging"],
    ["sdo", "sub divisional officer"],
    ["sngpl", "sui northern gas pipelines limited"],
    ["cia", "central intelligence agency"],
    ["pia", "pakistan international airline"],
    ["cng", "compressed natural gas"],
    ["cnn", "cable news network"],
    ["btu", "british thermal unit"],
    ["acr", "annual confidential report"],
    ["app", "associated press of pakistan"],
    ["pemra", "pakistan electronic media regulatory authority"],
    ["led", "light emitting diode"],
    ["tv", "television"],
    ["usb", "universal serial bus"],
]

word_mean_50 = [
    ["a school for training in a special art", "academy"],
    ["a person taking part in a movement", "activist"],
    ["a substance that can stick or cause sticking", "adhesive"],
    ["made for a particular purpose", "ad hoc"],
    ["that can be heard", "audible"],
    ["the science of the operation and flight of the aircraft", "aeronautics"],
    ["one who is unable to stop the habit of drinking", "alcoholic"],
    ["one who is habitually kind to others", "altruist"],
    ["a former student of a school or college", "alumnus"],
    ["an animal living both on land and in water", "amphibian"],
    ["one who cultivates a thing for pleasure and not as a profession", "amateur"],
    ["a person who works under someone to learn that person's skills", "apprentice"],
    ["one who abandons his principles or party", "apostate"],
    ["a glass container for fish and other water animals", "aquarium"],
    ["the scientific study of heavenly bodies", "astronomy"],
    ["a person who does not belive in god", "atheist"],
    ["government by one person", "autocracy"],
    ["government by the nobles", "aristocracy"],
    ["a place in which public records are kept", "archives"],
    ["a place where weapons are stored or manufactured", "aresnal"],
    ["a place where birds are kept", "aviary"],
    ["an instrument for measuring the air pressure", "barometer"],
    ["any liquid for drinking", "beverage"],
    ["a nation that is fond of fighting", "bellicose"],
    ["a list of writings on a subject", "bibliography"],
    ["a short-written account of one's education and past employment", "biodata"],
    ["a person who knows two languages", "bilingual"],
    ["one who is fond of reading and study", "bookworm"],
    ["the scientific study of plants", "botany"],
    ["a small booklet giving instruction of details", "brochure"],
    ["government that is carried on through officers", "bureaucracy"],
    ["the art of beautifully writing by hand", "calligraphy"],
    ["an occasion of public enjoyment", "carnival"],
    ["connected/related with heart", "cardiac"],
    ["a company of merchants crossing deserts", "caravan"],
    ["pertaining to dogs", "canine"],
    ["of the sky of heaven", "celestial"],
    ["connected/related with the brain", "cerebral"],
    ["the art of arranging dances", "choreography"],
    ["a group of people who sing together", "chorus"],
    ["a drink made from the juice of apples", "cider"],
    ["a work of art having lasting importance", "classic"],
    ["suitable for ordinary, informal conversation", "colloquial"],
    ["a state of long unnatural deep unconsciousness", "coma"],
    ["that can catch fire and burn easily", "combustible"],
    ["one who plays funny parts in plays and films", "comedian"],
    ["an article of trade and commerce", "commodity"],
    ["the natural colour of skin", "complexion"],
    ["that which acts as a path for electricity", "conductor"],
    ["that can be cured", "corrigible"],
    [
        "free from national prejudices because of wide experience of the world",
        "cosmopolitan",
    ],
]

islamiat_50 = [
    ["The word quran means", "one that is read"],
    ["___ total number of surah", "114"],
    ["___ total makki surah", "86"],
    ["___ total rukus", "558"],
    ["longest surah", "al baqarah"],
    ["shortest surah", "al kausar"],
    ["is the last surah", "an naas"],
    ["___ sujood in quran", "14"],
    ["___ verses were revealed in the firsy wahy", "5"],
    ["Namaz commended in quran for ___ times", "700"],
    ["2nd revealed surah of quran is surah", "al mudassir"],
    ["3rd revealed surah of quran is surah ", "al muzammil"],
    ["which surah contains 2 bismillah", "an naml"],
    ["how many surahs starts with curse", "3"],
    ["who was the the first hafiz of quran", "hazrat usman"],
    ["how many ghazwas described in quran", "12"],
    ["which ghaar is mentioned in surah at-tauba?", "sor"],
    ["which surah is known as surah widah", "an nasr"],
    ["who applied diacritical points in quran?", "hajjaj bin yousuf"],
    ["quran complete reveletion in ___ years?", "23"],
    ["how many surah start with the name of prophets?", "6"],
    ["which surah revealed wholly for woman?", "surah maryam"],
    ["which was the first revealed book?", "taurat"],
    ["how many stages in quran?", "7"],
    ["first muslim interpreter of quran in english is", "khalifa abdul hakeem"],
    ["who translated holy quran in punjabi?", "hafiz lakhvi"],
    ["second longest surah is", "al imran"],
    ["fatiha means", "opening"],
    ["first surah revealed in madina was surah", "al fatiha"],
    ["first complete madni surah is", "al baqarah"],
    ["how many angels mentioned in quran?", "7"],
    ["surah anaam means?", "camel"],
    ["surah ankabut means?", "spider"],
    ["the major part of quran is revealed in which time of day?", "night"],
    ["generally ayah of sajdah occur in ___ surahs?", "makki"],
    ["Torait means", "light"],
    ["Ikhlas means?", "purity"],
    ["surah ar rahman is in ___th para", "27"],
    ["al-alaq means?", "clot of blood"],
    ["bride of quran is surah ___?", "ar rahman"],
    ["___ is the greatest miracle of propher muhammad?", "quran"],
    ["first sindhi translation of quran by", "aakhund azizullah halai"],
    ["Injeel means", "good news"],
    ["abulation made obligatory in ___th A.H", "5"],
    ["procedure of abulation is present in surah", "al maidah"],
    ["interest was prohibited in ___th A.H", "8"],
    ["Kashf means", "vision"],
    ["Number of angels of hell is", "19"],
    ["Gate keeper of hell is", "malik"],
]

abbreviations_2 = [
    ["ssp", "senior superintendent police"],
    ["psp", "police services of pakistan"],
    ["dig", "deputy inspector general"],
    ["ig", "inspector general"],
    ["sho", "station house officer"],
    ["dsp", "deputy superintendent police"],
    ["asi", "assistant sub inspector"],
    ["si", "sub inspector"],
    ["rpo", "regional police officer"],
    ["dc", "deputy commissioner"],
    ["ac", "assistant commissioner"],
    ["asp", "assistant superintendent police"],
    ["bp", "boiling point"],
    ["mp", "melting point"],
    ["mpa", "member of provincial assembly"],
    ["mna", "member of national assembly"],
    ["mri", "magnetic resonance imaging"],
    ["mcqs", "multiple choice questions"],
    ["bcqs", "best choice questions"],
    ["stevta", "sindh technical education and vocational training authority"],
    ["navttc", "national vocational and technical training commission"],
    ["fifa", "international federation of association football"],
    ["nab", "national accountability bureau"],
    ["nicvd", "national institute of cardiovascular diseases"],
    ["siut", "sindh institute of urology and transplantation"],
    ["llb", "bachelor of laws"],
    ["bise", "board of intermediate and secondary education"],
    ["salu", "shah abdul latif university"],
    ["eu", "european union"],
    ["ogdcl", "oil and gas development company limited"],
    ["seato", "southeast asia treaty organization"],
    ["cento", "central treaty organization"],
    ["fm", "frequency modulation"],
    ["am", "ante meridiem"],
    ["pm", "post meridiem"],
    ["wapda", "water and power development authority"],
    ["unesco", "united nations educational, scientific and cultural organization"],
    ["unicef", "united nations childrens fund"],
    ["wto", "world trade organization"],
    ["who", "world health organization"],
    ["ict", "information and communication technology"],
    ["ptcl", "pakistan telecommunication company limited"],
    ["isi", "inter services intelligence"],
    ["raw", "research and analysis wing"],
    ["ispr", "inter services public relations"],
    ["mbbs", "bachelor of medicine and bachelor of surgery"],
    ["bds", "bachelor of dental surgery"],
    ["gre", "graduate record examination"],
    ["gat", "government acceptance test"],
    ["nts", "national testing service"],
]

difficult_words = []

# * OPTIONS
list_to_use = abbreviations_2  # <List name>
shuffle = True  # True/False
cursor = 0  # 0 for beginning of the list


if shuffle == True:
    random.shuffle(list_to_use)

for item in list_to_use:
    if list_to_use.index(item) < cursor:
        continue
    question = item[0]
    answer = item[1]

    user_answer = input(f"{question}: ")
    progress = f"{list_to_use.index(item)+1}/{len(list_to_use)}"
    if user_answer == answer:
        print("✅,", progress)
    else:
        print("❌", answer, progress)
        difficult_words.append(item[0])

print("Difficult words ❌: ")
print(difficult_words)


# while True:
#     select = random.choice(abbreviations)
#     question = select[0]
#     answer = select[1]

#     user_answer = input(f'{question}: ')
#     if user_answer == answer:
#         print("✅")
#     else:
#         print("❌", answer)
