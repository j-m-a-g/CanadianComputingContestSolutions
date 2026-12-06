instructions = []
currentFloor = 0

with open("AdventOfCode2015\\day1Input.txt", "r") as file:
  instructions = file.readline()


for a in range(len(instructions)):
  if instructions[a] == "(":
    currentFloor += 1
  else:
    currentFloor -= 1


print(currentFloor)
