from utils import getInput, part1, part2


def solveDay() -> None:
    ids = map(int, getInput(1, 2026).strip().split())
    counts = {}
    for id in ids:
        counts[id] = counts.get(id, 0) + 1

    sortedIds = [idPair[0]
                 for idPair
                 in sorted(counts.items(), key=lambda pair: pair[1], reverse=True)]

    part1(sortedIds[0][0] * sortedIds[1][0] * sortedIds[2][0])
    part2(sortedIds[-1][0] * sortedIds[-2][0] * sortedIds[-3][0])


solveDay()
