instructions = []
currentFloor = 0
basementPosition = 0

with open("AdventOfCode2015\\day1Input.txt", "r") as file:
  instructions = file.readline()


for a in range(len(instructions)):
  if instructions[a] == "(":
    currentFloor += 1
  else:
    currentFloor -= 1

  if currentFloor == -1:
    basementPosition = a + 1
    break


print(basementPosition)
