# NYTIMES Spelling Bee - Remade by Alex Prencis
# Needed modules: numpy, random

# IMPORTS
import numpy as np
import random

# WELCOME
print("Welcome to Buggy Spelling Bee!")
Rules = "\nFind words using the 'pin letter' (Denoted in bold) and the 6 other given letters!\nAll valid words must...\n - Be 4 or more letters long\n - Includes the pin letter\n - Only use the 7 given letters\n\nScoring:\n - 4 letters = +(1) point\n - n > 4 letters = +(n) points\n - Panagram (Use all 7 letters in a word) = +(n+7) points"
# MENU
Menu = True
while Menu == True:
    print("1) Start\n2) Rules\nq) Quit")
    w = input("--> Input: ").upper()
    match w:
        # Rules
        case "2":
            print(Rules + "\n")
        case "2)":
            print(Rules + "\n")
        case "RULES":
            print(Rules + "\n")
        case "?":
            print(Rules + "\n")
        # Start
        case "1":
            print("Start!\n")
            Menu = False
        case "1)":
            print("Start!\n")
            Menu = False
        case "START":
            print("Start!\n")
            Menu = False
        # Quit
        case "Q":
            print("Bye!")
            quit()
        case "Q)":
            print("Bye!")
            quit()

        case _:
            print("Invalid Command, Type '1', '2', or 'q' for actions\n")
# GAME LOOP
WordCounterTot = 1
Score = 0
ScoreTot = 0
UsedW = []
# Bold Comands
sbf = "\033[1m"
tbf = "\033[0;0m"
# Variables
alphabet = ("abcdefghijklmnopqrstuvwxyz").upper()
PanagramList = []
Unique = []
UsedL = []
UsedW = []
Words = []
Chars = ""
WordCounter = 1
Attempt = 0
PanagramCheck = []


# Randomizer
a = open(r"FilteredPuzzles.txt", "r")
b = a.readlines()
L = b[np.random.randint(len(b))]
L = [s.replace("\n", "") for s in L]
L.remove("")
pinNum = np.random.randint(len(L))
pin = L[pinNum]
subL = L[0:pinNum] + L[pinNum + 1 : len(L)]
random.shuffle(subL)

L = list(pin) + list(subL)
PanagramL = list(L) + list("\n")

# Begin Simulation
# Reads and places each line of file into list
with open(r"Dictionary.txt", "r") as f:
    all = f.readlines()
    # FILTER
    for i in range(len(all)):
        # Short Letter Filter/Unique Letters
        if len(all[i]) < 5:
            i += 1
        else:
            if pin not in (all[i]):
                i += 1
            else:
                testL = []
                wTot = all[i]
                for m in range(len(wTot) - 1):
                    if (wTot[m]) in L:
                        testL.append("!")
                    else:
                        testL.append("X")
                if set(testL) == set("!"):
                    Words.append(wTot[0 : (len(wTot) - 1)])
                    WordCounterTot = WordCounterTot + 1
                    if (len(wTot) - 1) == 4:
                        ScoreTot = ScoreTot + 1
                    # >min words
                    if (len(wTot) - 1) > 4:
                        # Panagram
                        if set(w) == set(PanagramL):
                            ScoreTot = ScoreTot + 7 + (len(wTot) - 1)
                        # Longer Words
                        else:
                            ScoreTot = ScoreTot + (len(wTot) - 1)
                else:
                    i += 1
print(ScoreTot)
# SubL print Formatting
subLFormat = []
for m in range(len(subL)):
    subLFormat.append(subL[m])
# Create Textfile
with open("PerfectGame.txt", "w") as f:
    for word in Words:
        f.write(f"{word}\n")

GameScore = ScoreTot
# Ranks
Beginner = int((0.00) * GameScore)
GoodStart = int((0.02) * GameScore)
MovingUp = int((0.05) * GameScore)
Good = int((0.08) * GameScore)
Solid = int((0.15) * GameScore)
Nice = int((0.25) * GameScore)
Great = int((0.40) * GameScore)
Amazing = int((0.50) * GameScore)
Genius = int((0.70) * GameScore)
QueenBee = int((1.00) * GameScore)

RankList = [
    Beginner,
    GoodStart,
    MovingUp,
    Good,
    Solid,
    Nice,
    Great,
    Amazing,
    Genius,
    QueenBee,
]
RankNames = [
    "Beginner",
    "GoodStart",
    "MovingUp",
    "Good",
    "Solid",
    "Nice",
    "Great",
    "Amazing",
    "Genius",
    "QueenBee",
]
print(RankList)


# Validity Tests
j = 0
run = True
# Initial Loop and Exit
while run == True:

    for j in range(len(RankList)):
        if Score >= RankList[j]:
            Rank = RankNames[j]
            ToRank = RankList[j + 1] - Score
            break
        else:
            j = +1

    print("\n'?' - Rules, '@' - Shuffle Letter Order, '#' - Scores, 'q' - Quit")
    print("\n#" + str(WordCounter) + "." + str(Attempt))
    print("Rank: " + Rank + " (+ %d till Rankup!)" % (ToRank))
    print("Score: " + str(Score))
    print(sbf + pin + tbf)
    print(subL)
    w = input("--> Input: ").upper()
    match w:
        case "?":
            print(Rules)
        case "Q":
            print("Bye!")
            run = False
        case "@":
            random.shuffle(subL)
            print("Shuffling...")
        case "#":
            print(
                "\nBeginner (0) -> Good Start (%d) -> " % GoodStart
                + "Moving Up (%d) -> " % MovingUp
                + "Good (%d) -> " % Good
                + "Solid (%d) -> " % Solid
                + "\n-> Nice (%d) -> " % Nice
                + "Great (%d) -> " % Great
                + "Amazing (%d) -> " % Amazing
                + "Genius (%d) -> " % Genius
                + "Queen Bee (%d)" % QueenBee
            )
        case _:
            # Length Test
            Attempt = Attempt + 1
            if len(w) < 4:
                print(sbf + "X - Invalid Input, Too Short: %d < 4" % (len(w)) + tbf)
            else:
                # print('Long!')
                # pin Test
                if pin not in w:
                    print(sbf + "XX - Invalid Input, Missing pin: " + pin + tbf)
                else:
                    # print('pin!')
                    # subL Test
                    testL = []
                    for m in range(len(w)):
                        if w[m] in L:
                            testL.append("!")
                        else:
                            testL.append("X")
                    if set(testL) == set("!"):
                        # print('subL!')
                        # Duplicate Submission
                        if w in UsedW:
                            print(
                                sbf
                                + "XXXX - Invalid Input, Word Was Already Used"
                                + tbf
                            )
                        else:
                            # print('Unique!')
                            # Exists in words.txt
                            Exists = False
                            with open(r"Dictionary.txt", "r") as fileMain:
                                x = fileMain.readlines()
                                for line in x:
                                    if line == (w + "\n"):
                                        UsedW.append(w)
                            if w not in UsedW:
                                print(
                                    sbf
                                    + "XXXXX - Invalid Input, Word not in Dictionary"
                                    + tbf
                                )
                            else:
                                # print('Exists!')
                                # SCORING
                                # min letter words
                                WordCounter = WordCounter + 1
                                Attempt = 0
                                if len(w) == 4:
                                    print(sbf + "Nice (+ 1)" + tbf)
                                    Score = Score + 1
                                # >min words
                                if len(w) > 4:
                                    # Panagram
                                    if set(w) == set(L):
                                        print(
                                            sbf
                                            + "PANAGRAM!!! (+ %d)" % (len(w) + 7)
                                            + tbf
                                        )
                                        Score = Score + 7 + len(w)
                                    # Longer Words
                                    else:
                                        print(sbf + "Great! (+ %d)" % len(w) + tbf)
                                        Score = Score + len(w)
                    # subL Error Statement
                    else:
                        print(
                            sbf
                            + "XXX - Invalid Input, Only use: "
                            + str(subL)
                            + " and "
                            + str(sbf + pin + tbf)
                            + tbf
                        )
    # FINAL
    #:)
