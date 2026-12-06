dimensions = []
intDimensions = []
totalPerimeter = 0

with open("AdventOfCode2015\\day2Input.txt", "r") as file:
  dimensions = file.readlines()


for c in range(len(dimensions)):
  intDimensions.append(dimensions[c].strip("\n").split("x"))


for a in range(len(intDimensions)):
  l = int(intDimensions[a][0])
  w = int(intDimensions[a][1])
  h = int(intDimensions[a][2])

  faceDimensions = [l, w, h]
  faceDimensions.sort()

  boxRibbon = l * w * h
  presentRibbon = 2 * faceDimensions[0] + 2 * faceDimensions[1]

  totalPerimeter += boxRibbon + presentRibbon


print(totalPerimeter)
