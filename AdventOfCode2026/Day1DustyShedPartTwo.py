IDs = []
intIDs = []
frequencies = []
leastFrequent = [1000, 0] # [frequency, index of the number in intIDs]
secondLeastFrequent = [1000, 0] # [frequency, index of the number in intIDs]
thirdLeastFrequent = [1000, 0] # [frequency, index of the number in intIDs]

with open("AdventOfCode2026\\day1Input.txt", "r") as file:
  IDs = file.readlines()


for a in range(len(IDs)):
  intIDs.append(int(IDs[a].strip("\n")))


for b in range(len(intIDs)):
  frequencyCount = 0
  for c in range(len(intIDs)):
    if intIDs[b] == intIDs[c]:
      frequencyCount += 1

  frequencies.append(frequencyCount)


# Least common
for d in range(len(frequencies)):
  if frequencies[d] < leastFrequent[0]:
    leastFrequent[0] = frequencies[d]
    leastFrequent[1] = d


# Second-least common
for e in range(len(frequencies)):
  if (
    frequencies[e] < secondLeastFrequent[0] and
    frequencies[e] >= leastFrequent[0] and
    intIDs[e] != intIDs[leastFrequent[1]]
  ):
    secondLeastFrequent[0] = frequencies[e]
    secondLeastFrequent[1] = e


# Third-least common
for f in range(len(frequencies)):
  if (
    frequencies[f] < thirdLeastFrequent[0] and
    frequencies[f] >= secondLeastFrequent[0] and
    frequencies[f] >= leastFrequent[0] and
    intIDs[f] != intIDs[leastFrequent[1]] and
    intIDs[f] != intIDs[secondLeastFrequent[1]]
  ):
    thirdLeastFrequent[0] = frequencies[f]
    thirdLeastFrequent[1] = f


print(intIDs[leastFrequent[1]] * intIDs[secondLeastFrequent[1]] * intIDs[thirdLeastFrequent[1]])
