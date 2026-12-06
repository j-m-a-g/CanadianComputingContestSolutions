program = []
totalDistance = 0
waypoints = ["r", "o", "y", "g", "b", "v"]

with open("AdventOfCode2026\\day2Input.txt", "r") as file:
  program = list(file.readline())


# Starting at a red waypoint
program.insert(0, "r")

for a in range(1, len(program)):
  currentPosition = waypoints.index(program[a - 1]) + 1
  nextPosition = waypoints.index(program[a]) + 1
  distance = nextPosition - currentPosition

  if distance == 0:
    totalDistance += 6
  elif distance < 0:
    totalDistance += (6 - currentPosition) + nextPosition
  else:
    totalDistance += abs(distance)


print(totalDistance)
