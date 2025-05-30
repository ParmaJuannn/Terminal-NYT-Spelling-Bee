# PERFECT GAME SIMULATOR
# Imports
import numpy as np
import random

# Counters
WordCounter = 1
Score = 0
# Variables
alphabet = ("abcdefghijklmnopqrstuvwxyz").upper()
PanagramList = []
Unique = []
UsedL = []
UsedW = []
Words = []
Chars = ""
# Bold Comands
sbf = "\033[1m"
tbf = "\033[0;0m"

# Start
print(
    "- Spelling Bee Simulator -\nInput 'r' to simulate a random game\nInput 's' to simulate a specific game"
)
Input = input("--> Input: ").upper()
match Input:
    # Random Game
    case "R":
        a = open(r"FilteredPuzzles.txt", "r")
        b = a.readlines()
        L = b[np.random.randint(len(b))]
        L = [s.replace("\n", "") for s in L]
        L.remove("")
        pinNum = np.random.randint(len(L))
        pin = L[pinNum]
        subL = L[0:pinNum] + L[pinNum + 1 : len(L)]
        random.shuffle(subL)
    # Specific Game
    case "S":
        subL = []
        subLtest = []
        # pin Input
        pinloop = True
        while pinloop == True:
            print("\nInput pin letter (1 letter)")
            pin = input("--> Input " + sbf + "pin: " + tbf).upper()
            if pin not in alphabet:
                print("Invalid pin")
            elif pin == "":
                print("Please input a pin letter")
            else:
                pin = pin[:1]
                pinloop = False
        # sunL Input
        subLloop = True
        while subLloop == True:
            print("\nInput other letters within the puzzle (6 letters, no duplicates)")
            preL = input("--> Input " + sbf + "subL: " + tbf).upper()
            # subL letters in alphabet
            if preL == "":
                print("Please input 6 different letters")
            else:
                for n in range(len(preL)):
                    if preL[n] in alphabet:
                        subLtest.append("!")
                    else:
                        subLtest.append("X")
                if len(set(preL)) < 6:
                    print("Input Invalid, Duplicate Letter(s) or input was too short")
                else:
                    if set(subLtest) == set("!"):
                        # pin duplicate
                        if pin not in set(preL):
                            subL = preL[0:6]
                            subLloop = False
                        else:
                            print("Invalid Input, pin letter is in input")
                    else:
                        print("Invalid Input, Letter not in alphabet")

L = list(pin) + list(subL)
PanagramL = list(L) + list("\n")

# Begin Simulation
print("\nStarting Simulation...")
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
                w = all[i]
                for m in range(len(w) - 1):
                    if (w[m]) in L:
                        testL.append("!")
                    else:
                        testL.append("X")
                if set(testL) == set("!"):
                    Words.append(w[0 : (len(w) - 1)])
                    WordCounter = WordCounter + 1
                    if (len(w) - 1) == 4:
                        Score = Score + 1
                    # >min words
                    if (len(w) - 1) > 4:
                        # Panagram
                        if set(w) == set(PanagramL):
                            Score = Score + 7 + (len(w) - 1)
                            PanagramList.append(w)
                            PanagramList = [s.replace("\n", "") for s in PanagramList]
                        # Longer Words
                        else:
                            Score = Score + (len(w) - 1)
                else:
                    i += 1
# SubL print Formatting
subLFormat = []
for m in range(len(subL)):
    subLFormat.append(subL[m])
# Create Textfile
with open("PerfectGame.txt", "w") as f:
    for word in Words:
        f.write(f"{word}\n")

# Simulation Stats
if PanagramList == []:
    PanagramCheck = "N"
else:
    PanagramCheck = "Y"

print("Simulation Complete!")
print("Check out all valid puzzle solutions in the 'PerfectGame.txt' file\n")
print(sbf + pin + tbf)
print(subLFormat)
print("Panagram? " + sbf + PanagramCheck + tbf)
print(PanagramList)
print("Maximum Score: %d" % Score)
print("Total Words: %d\n" % (WordCounter - 1))

# Note: Spelling Bee Scoring... (% of Maximum Score)
# 0% = Beginner
# 2% = Good Start
# 5% = Moving Up
# 8% = Good
# 15% = Solid
# 25% = Nice
# 40% = Great
# 50% = Amazing
# 70% = Genius
# 100% = QUEEN BEE!
