treeMap = []
separatedMap = []
totalSquares = 0

with open("AdventOfCode2026\\day3Input.txt", "r") as file:
  treeMap = file.readlines()


for a in range(len(treeMap)):
  separatedMap.append(list(treeMap[a].strip("\n")))


maxDimension = len(separatedMap) - 1

for b in range(len(separatedMap)):
  for c in range(len(separatedMap[b])):
    topLeft = [c, b]

    for d in range(c + 1, len(separatedMap[b])):
      topRight = [d, b]
      distance = topRight[0] - topLeft[0]

      bottomLeft = [c, b + distance]
      bottomRight = [d, b + distance]

      try:
        if (
          separatedMap[topLeft[1]][topLeft[0]] == "#" and
          separatedMap[topRight[1]][topRight[0]] == "#" and
          separatedMap[bottomLeft[1]][bottomLeft[0]] == "#" and
          separatedMap[bottomRight[1]][bottomRight[0]] == "#"
        ):
          totalSquares += 1
      except:
        break


print(totalSquares)
