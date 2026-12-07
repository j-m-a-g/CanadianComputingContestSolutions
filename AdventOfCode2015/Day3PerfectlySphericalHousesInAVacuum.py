moves = ""
locations = []
nonUniqueHouses = 0

with open("AdventOfCode2015\\day3Input.txt", "r") as file:
  moves = file.readline()


coordinates = [0, 0]
for move in moves:
  if move == "^":
    coordinates[0] += 1
  elif move == "v":
    coordinates[0] -= 1
  elif move == ">":
    coordinates[1] += 1
  elif move == "<":
    coordinates[1] -= 1

  for a in range(len(locations)):
    if locations[a] == coordinates:
      nonUniqueHouses += 1
      break

  locations.append(coordinates.copy())


print(len(locations) - nonUniqueHouses)
