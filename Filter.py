# DICTIONARY FILTER
# ONLY USE IF CHANGING WORD LIST/PUZZLES (You will need to change the path of the dictionary file here and in the 'Spelling Bee' file before running this filter)
# Note: if changing dictionary files, please make sure to name the used dictionary file as 'Dictionary' or else the filter and program will not work. DO NOT CHANGE Puzzles.txt!
Words = []
Unique = []
Chars = ""
print("Starting Filter...")
# Reads and places each line of file into list
with open(r"Dictionary.txt", "r") as f:
    all = f.readlines()
    # FILTER
    for i in range(len(all)):
        # Short Letter Filter/Unique Letters
        if len(set(all[i])) < 8:
            i += 1
        else:
            TestFilter = set(all[i][:-1])
            TestFilter = sorted(list((set(all[i]))))
            TestFilter = [s.replace("\n", "") for s in TestFilter]
            TestFilter = TestFilter[:8]
            output = "".join(TestFilter)
            Words.append(output)

    i = 0
    for i in range(len(all)):
        sizeW = len(Words)
        if Words[i] == Words[(i + 1)]:
            del Words[(i + 1)]
        if i + 2 >= sizeW:
            break
        i = i + 1

with open("FilteredPuzzles.txt", "w") as f:
    for word in Words:
        f.write(f"{word}\n")

print("Filter Complete!")
