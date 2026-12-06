dimensions = []
intDimensions = []
totalArea = 0

with open("AdventOfCode2015\\day2Input.txt", "r") as file:
  dimensions = file.readlines()


for c in range(len(dimensions)):
  intDimensions.append(dimensions[c].strip("\n").split("x"))


for a in range(len(intDimensions)):
  faceAreas = []

  l = int(intDimensions[a][0])
  w = int(intDimensions[a][1])
  h = int(intDimensions[a][2])

  faceAreas.append(l * w)
  faceAreas.append(w * h)
  faceAreas.append(l * h)

  faceAreas.sort()
  totalArea += faceAreas[0]

  for d in range(len(faceAreas)):
    totalArea += 2 * faceAreas[d]


print(totalArea)
