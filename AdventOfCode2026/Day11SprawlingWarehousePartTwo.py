instructions = []
targetID = 2026
limit = 1000000
validIDs = 0

with open("AdventOfCode2026\\day11Input.txt", "r") as file:
  instructions = file.readlines()


for a in range(len(instructions)):
  instructions[a] = instructions[a].strip("\n").split(" ")


for locationID in range(-limit, limit):
  for b in range(len(instructions)):
    conditionMet = False

    if len(instructions[b]) == 5:
      conditionMet = True
    elif len(instructions[b]) == 9:
      if instructions[b][7] == "<" and locationID < int(instructions[b][8]):
        conditionMet = True
      elif instructions[b][7] == ">" and locationID > int(instructions[b][8]):
        conditionMet = True

    if conditionMet:
      if instructions[b][2] == "acc":
        locationID += int(instructions[b][4])
      elif instructions[b][4] == "acc":
        locationID = int(instructions[b][2]) - locationID

  if locationID == targetID:
    validIDs += 1


print(validIDs)
