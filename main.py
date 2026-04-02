import random
import math

# ["", ""]

abbreviations = [["NADRA", "national database and registration authority"], ["DNA", "deoxyribonucleic acid"], ["ATM", "automated teller machine"], ["ECG", "electrocardiogram"], ["saarc", "south asian association of regional cooperation"], ["uno", "united nations organizations"], ["aids", "acquired immunodeficiency syndrome"], ["pin", "personal identification module"], ["lan", "local area network"], ["wan", "wide area network"], ["g.t road", "grand trunk road"], ["cd", "compact disk"], ["dvd", "digital versatile disk"], ["ibm", "international business machine"], ["icu", "intensive care unit"], ["gst", "goods and service tax"], ["gnp", "gross national product"], ["gdp", "gross domestic product"], ["ngo", "non-government organizations"], ["laser", "light amplication by the stimulated emission of radiation"], ["nic", "national identification card"], ["suparco", "pakistan space and upper atmosphere research commission"], ["nato", "north atlantic treaty organization"], ["nasa", "national aeronautics and space administration"], ["icc", "internation cricket council"], ["plo", "palestine liberation organization"], ["radar", "radio detection and ranging"], ["sonar", "sound navigation and ranging"], ["sdo", "sub divisional officer"], ["sngpl", "sui northern gas pipelines limited"], ["cia", "central intelligence agency"], ["pia", "pakistan international airline"], ["cng", "compressed natural gas"], ["cnn", "cable news network"], ["btu", "british thermal unit"], ["acr", "annual confidential report"], ["app", "associated press of pakistan"], ["pemra", "pakistan electronic media regulatory authority"], ["led", "light emitting diode"], ["tv", "television"], ["usb", "universal serial bus"]]

random.shuffle(abbreviations)

for item in abbreviations:
    question = item[0]
    answer = item[1]

    user_answer = input(f'{question}: ')
    progress = f'{(math.floor(abbreviations.index(item)+1 / len(abbreviations) * 100))}%'
    if user_answer == answer:
        print("✅,", progress)
    else:
        print("❌", answer, progress)


# while True:
#     select = random.choice(abbreviations)
#     question = select[0]
#     answer = select[1]

#     user_answer = input(f'{question}: ')
#     if user_answer == answer:
#         print("✅")
#     else:
#         print("❌", answer)