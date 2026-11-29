redNosedReports = []
redNosedReportsSplit = []
unsafeLevels = 0

with open("Other Problems\\AdventOfCode2024\\day2Input.txt", "r") as file:
  redNosedReports = file.readlines()


for a in range(len(redNosedReports)):
  redNosedReportsSplit.append(redNosedReports[a].split())


# Levels must be either all increasing or all decreasing
for b in range(len(redNosedReportsSplit)):
  increasingCount = 0
  decreasingCount = 0
  for c in range(1, len(redNosedReportsSplit[b])):
    difference = int(redNosedReportsSplit[b][c]) - int(redNosedReportsSplit[b][c - 1])
    if difference > 0:
      increasingCount += 1
    else:
      decreasingCount += 1

  if increasingCount != (len(redNosedReportsSplit[b]) - 1) and decreasingCount != (len(redNosedReportsSplit[b]) - 1):
    unsafeLevels += 1
    redNosedReportsSplit[b] = []


# Any two adjacent levels must differ by at least one
# and at most three.
for d in range(len(redNosedReportsSplit)):
  for e in range(1, len(redNosedReportsSplit[d])):
    difference = abs(int(redNosedReportsSplit[d][e]) - int(redNosedReportsSplit[d][e - 1]))
    if difference < 1 or difference > 3:
      unsafeLevels += 1
      break


print(len(redNosedReportsSplit) - unsafeLevels)
