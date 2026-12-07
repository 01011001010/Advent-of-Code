from utils import getInput, part1, part2
from re import fullmatch
from z3 import Real, Solver, sat


def getCoordinates(location, coordinates, instructions) -> tuple[int, int]:
    if location in coordinates:
        return coordinates[location]

    if match := fullmatch(r"[A-Z]+ is at (\d+),(\d+)", instructions[location]):
        coordinates[location] = tuple(map(int, match.groups()))
        return coordinates[location]
    if match := fullmatch(r"[A-Z]+ is ([+-]\d+),([+-]\d+) from ([A-Z]+)",
                          instructions[location]):
        x, y = getCoordinates(match.group(3), coordinates, instructions)
        coordinates[location] = (x + int(match.group(1)), y + int(match.group(2)))
        return coordinates[location]
    if match := fullmatch(r"[A-Z]+ is between ([A-Z]+) and ([A-Z]+)",
                          instructions[location]):
        x1, y1 = getCoordinates(match.group(1), coordinates, instructions)
        x2, y2 = getCoordinates(match.group(2), coordinates, instructions)
        coordinates[location] = ((x1 + x2) // 2, (y1 + y2) // 2)
        return coordinates[location]
    raise ValueError(f"Instructions for {location} ({instructions}) are unclear")


def pointIs(solver, point, x, y) -> None:
    solver.add(Real(f"{point}_x") == x,
               Real(f"{point}_y") == y)


def relativeTo(solver, point, start, dx, dy) -> None:
    solver.add(Real(f"{point}_x") == Real(f"{start}_x") + dx,
               Real(f"{point}_y") == Real(f"{start}_y") + dy)


def midpoint(solver, mid, point1, point2) -> None:
    solver.add(Real(f"{mid}_x") * 2 == (Real(f"{point1}_x") + Real(f"{point2}_x")),
               Real(f"{mid}_y") * 2 == (Real(f"{point1}_y") + Real(f"{point2}_y")))


def solveWithEquations(instructions: list[str], solveFor: str = 'X') -> str:
    solver = Solver()
    for instruction in instructions:
        if match := fullmatch(r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)", instruction):
            pointIs(solver, match.group(1), int(match.group(2)), int(match.group(3)))
        elif match := fullmatch(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)",
                                instruction):
            relativeTo(solver,
                       match.group(1), match.group(4), match.group(2), match.group(3))
        elif match := fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)",
                                instruction):
            midpoint(solver, match.group(1), match.group(2), match.group(3))

    if solver.check() != sat:
        ValueError("I am stumped, sorry!")

    model = solver.model()
    return f"{model[Real(f'{solveFor}_x')]},{model[Real(f'{solveFor}_y')]}"


def solveDay() -> None:
    instructions = getInput(7, 2026).strip().split('\n')
    instructionMap = {row.split(' ', maxsplit=1)[0]: row for row in instructions}

    # part1(solveWithEquations(instructions, "SHOVEL"))
    # it was already coded...
    part1(','.join(map(str, getCoordinates('SHOVEL', {}, instructionMap))))
    part2(solveWithEquations(instructions))


solveDay()
