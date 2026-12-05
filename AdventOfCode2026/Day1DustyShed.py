IDs = []
intIDs = []
frequencies = []
mostFrequent = [0, 0] # [frequency, index of the number in intIDs]
secondFrequent = [0, 0] # [frequency, index of the number in intIDs]
thirdFrequent = [0, 0] # [frequency, index of the number in intIDs]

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


# Most frequent
for d in range(len(frequencies)):
  if frequencies[d] > mostFrequent[0]:
    mostFrequent[0] = frequencies[d]
    mostFrequent[1] = d


# Second-most frequent
for e in range(len(frequencies)):
  if (
    frequencies[e] > secondFrequent[0] and
    frequencies[e] <= mostFrequent[0] and
    intIDs[e] != intIDs[mostFrequent[1]]
  ):
    secondFrequent[0] = frequencies[e]
    secondFrequent[1] = e


# Third-most frequent
for f in range(len(frequencies)):
  if (
    frequencies[f] > thirdFrequent[0] and
    frequencies[f] <= secondFrequent[0] and
    frequencies[f] <= mostFrequent[0] and
    intIDs[f] != intIDs[mostFrequent[1]] and
    intIDs[f] != intIDs[secondFrequent[1]]
  ):
    thirdFrequent[0] = frequencies[f]
    thirdFrequent[1] = f


print(intIDs[mostFrequent[1]] * intIDs[secondFrequent[1]] * intIDs[thirdFrequent[1]])
