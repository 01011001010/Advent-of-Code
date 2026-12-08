from utils import getInput, part1, part2
import math


def firstPositionNWritesTo(n: int, seed: str) -> int:
    n -= 1
    return len(seed) + n * (n + 1) // 2


def positionWrittenByN(i: int, seed: str) -> int:
    return (1 + math.isqrt(1 + 8 * (i - len(seed)))) // 2 - 1


def letterFoundAt(i: int, seed: str) -> int:
    if i < len(seed):
        return i
    N = positionWrittenByN(i, seed)
    return letterFoundAt(N * 2 - i + firstPositionNWritesTo(N + 1, seed), seed)


def solveDay() -> None:
    seed, _, _, start, _, _, length = getInput(8, 2026).strip().split()[1:]
    start, length = int(start) - 1, int(length)

    part1("".join(seed[letterFoundAt(position, seed)]
                  for position in range(start, start + length)))
    part2("".join(seed[letterFoundAt(position, seed)]
                  for position
                  in range(100000000000000 + start, 100000000000000 + start + length)))


solveDay()
