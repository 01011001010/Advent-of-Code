from utils import getInput, part1, part2


def checkLengthViable(barcode: str, length: int) -> bool:
    instructions: list[str | None] = [None] * length

    for position, section in enumerate(barcode):
        if section != '?':
            if instructions[position % length] is None:
                instructions[position % length] = section
            elif (instructions[position % length] is not None
                  and instructions[position % length] != section):
                return False
    return True


def shortestInstruction(barcode: str) -> int:
    barcode = barcode.rstrip('?')

    if len(barcode) < 2:
        return 1
    for length in range(1, len(barcode)):
        if checkLengthViable(barcode, length):
            return length
    return len(barcode)


def solveDay() -> None:
    barcodes = getInput(4, 2026).strip().split()

    part1(sum([shortestInstruction(barcode) for barcode in barcodes]))
    part2(shortestInstruction(getInput(4, 2026).strip().replace('\n', "")))


solveDay()
