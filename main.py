import random
import math

# ["", ""]

abbreviations = [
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
    ["icc", "internation cricket council"],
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
difficult_words = []

list_to_use = abbreviations


random.shuffle(list_to_use)

for item in list_to_use:
    question = item[0]
    answer = item[1]

    user_answer = input(f"{question}: ")
    progress = f"{list_to_use.index(item)+1}/{len(list_to_use)}"
    if user_answer == answer:
        print("✅,", progress)
    else:
        print("❌", answer, progress)
        difficult_words.append(item[1])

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
