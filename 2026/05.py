from utils import getInput, part1, part2
from re import fullmatch
from typing import Callable


def distinctWithOneButtonPress(startingSet: set[int],
                               buttonFunctions: list[Callable[[int], int]]) -> set[int]:
    return set(safetyFeature(fancyButton, cookTime)
               for cookTime in startingSet
               for fancyButton in buttonFunctions)


def distinctWithNButtonPresses(n: int, buttonFunctions: list[Callable[[int], int]],
                               startingSet: set[int] = {0}) -> set[int]:
    combinedSet = startingSet.copy()
    for _ in range(n):
        startingSet = distinctWithOneButtonPress(startingSet, buttonFunctions)
        combinedSet.update(startingSet)
    return combinedSet


def safetyFeature(buttonFunction: Callable[[int], int], number: int) -> int:
    return 0 if (newNumber := buttonFunction(number)) > 9999 else newNumber


def allNumbers(buttonFunctions: list[Callable[[int], int]],
               startingSet: set[int] = {0}) -> set[int]:
    combinedSet = startingSet.copy()
    while startingSet:
        combinedSet.update(new := (distinctWithOneButtonPress({startingSet.pop()},
                                                              buttonFunctions)
                                   .difference(combinedSet)))
        startingSet.update(new)
    return combinedSet


def parseButtons(buttons) -> list[Callable[[int], int]]:
    def makeMultiplier(factor) -> Callable[[int], int]:
        return lambda x: x * factor

    def makeReplace(old, new) -> Callable[[int], int]:
        return lambda x: int(str(x).replace(old, new))

    def makeDivider(divisor) -> Callable[[int], int]:
        return lambda x: x // divisor

    def makePlainAndSimpleNumber(number) -> Callable[[int], int]:
        return lambda x: x * 10 + number

    buttonFunctions = []
    for button in buttons:
        if match := fullmatch(r'\[\*(\d)\]', button.strip()):
            buttonFunctions.append(makeMultiplier(int(match.group(1))))
        elif match := fullmatch(r'\[(\d)->(\d)\]', button.strip()):
            buttonFunctions.append(makeReplace(match.group(1), match.group(2)))
        elif match := fullmatch(r'\[/(\d)\]', button.strip()):
            buttonFunctions.append(makeDivider(int(match.group(1))))
        elif match := fullmatch(r'\[(\d)\]', button.strip()):
            buttonFunctions.append(makePlainAndSimpleNumber(int(match.group(1))))
        elif fullmatch(r'\[bksp\]', button.strip()):
            buttonFunctions.append(lambda x: x // 10)
        elif fullmatch(r'\[oct\]', button.strip()):
            buttonFunctions.append(lambda x: int(oct(x)[2:]))

    return buttonFunctions


def solveDay() -> None:
    buttonFunctions = parseButtons(getInput(5, 2026).strip().split(' '))

    part1(sum(distinctWithNButtonPresses(3, buttonFunctions)))
    part2(sum(allNumbers(buttonFunctions)))


solveDay()
