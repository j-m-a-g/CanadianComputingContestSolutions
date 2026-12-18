lines = []
vowels = ["a", "e", "i", "o", "u"]
forbiddenStrings = ["ab", "cd", "pq", "xy"]
niceStrings = 0

with open("AdventOfCode2015\\day5Input.txt", "r") as file:
  lines = file.readlines()


for e in range(len(lines)):
  lines[e] = lines[e].strip("\n")


for a in range(len(lines)):
  pairs = []
  twoInRow = 0
  oneInBetween = False

  # Contains a pair of any two letters that appears at
  # least twice in the string without overlapping
  for b in range(1, len(lines[a])):
    pairs.append([lines[a][b - 1], lines[a][b]])

  for e in range(len(pairs)):
    if pairs[e] in pairs[e + 2:]:
      twoInRow += 1

  # Contains at least one letter which repeats with exactly one
  # letter between them
  for c in range(2, len(lines[a])):
    if lines[a][c] == lines[a][c - 2]:
      oneInBetween = True
      break

  if twoInRow >= 1 and oneInBetween:
    niceStrings += 1


print(niceStrings)
