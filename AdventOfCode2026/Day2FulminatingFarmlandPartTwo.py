program = []
totalDistance = 0
waypoints = ["r", "o", "y", "g", "b", "v"]
gatheredRs = []
rearrangedProgram = []

with open("AdventOfCode2026\\day2Input.txt", "r") as file:
  program = list(file.readline())


for r in range(len(program)):
  if program[r] == waypoints[0]:
    gatheredRs.append(program[r])


rearrangedProgram.append(gatheredRs)

for b in range(5, 0, -1):
  gatheredWaypoints = []

  for c in range(len(program)):
    if program[c] == waypoints[b]:
      gatheredWaypoints.append(program[c])

  rearrangedProgram.append(gatheredWaypoints)


program = []
for groupedWaypoints in rearrangedProgram:
  program.extend(groupedWaypoints)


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
