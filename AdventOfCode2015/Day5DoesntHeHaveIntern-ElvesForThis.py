lines = []
vowels = ["a", "e", "i", "o", "u"]
forbiddenStrings = ["ab", "cd", "pq", "xy"]
niceStrings = 0

with open("AdventOfCode2015\\day5Input.txt", "r") as file:
  lines = file.readlines()


for e in range(len(lines)):
  lines[e] = lines[e].strip("\n")


for a in range(len(lines)):
  vowelCount = 0
  twiceInRow = False
  safeStrings = True

  # Contains at least three vowels (aeiou only)
  for b in range(len(lines[a])):
    if lines[a][b] in vowels:
      vowelCount += 1

  # Contains at least one letter that appears twice in a row
  for c in range(1, len(lines[a])):
    if lines[a][c - 1] == lines[a][c]:
      twiceInRow = True

  # Does not contain the strings ab, cd, pq, or xy
  for d in range(1, len(lines[a])):
    check = lines[a][d - 1] + lines[a][d]
    if check in forbiddenStrings:
      safeStrings = False

  if vowelCount >= 3 and twiceInRow == True and safeStrings == True:
    niceStrings += 1


print(niceStrings)
