from utils import getInput, part1, part2


waypoints = 'roygbv'


def computeDistance(instructions: str | list[str]):
    travelled = 0
    position = 0

    for instruction in instructions:
        newPosition = waypoints.index(instruction)
        dist = (newPosition - position) % len(waypoints)
        if dist == 0:
            dist = len(waypoints)
        travelled += dist
        position = newPosition

    return travelled


def solveDay() -> None:
    part1(computeDistance(getInput(2, 2026).strip()))
    part2(computeDistance(sorted(list(getInput(2, 2026).strip()),
                                 key=lambda i: (waypoints[0]
                                                + waypoints[-1:0:-1]).index(i))))


solveDay()
