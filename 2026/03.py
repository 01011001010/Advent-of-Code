from utils import getInput, part1, part2

Tree = tuple[int, int]


def fromPairToSquare(r1: int, c1: int, r2: int, c2: int) -> tuple[Tree, Tree]:
    dr = r2 - r1
    dc = c2 - c1
    return (r2 - dc, c2 + dr), (r1 - dc, c1 + dr)


def checkIfPairIsSquare(tree1, tree2, trees) -> bool:
    tree3, tree4 = fromPairToSquare(*tree1, *tree2)
    return (tree3 in trees) and (tree4 in trees)


def pairs(trees, condition) -> set[tuple[Tree, Tree]]:
    treeList = list(trees)
    return {tuple(sorted((tree1, tree2)))
            for i, tree1 in enumerate(treeList)
            for tree2 in treeList[i+1:]
            if condition(tree1, tree2)}


def countSquares(pairs, trees) -> int:
    squares = 0
    for tree1, tree2 in pairs:
        if checkIfPairIsSquare(tree1, tree2, trees):
            squares += 1
    return squares


def solveDay() -> None:
    rows = getInput(3, 2026).strip().split()
    trees = {(r, c)
             for r, row in enumerate(rows)
             for c, cell in enumerate(row) if cell == '#'}

    part1(countSquares(pairs(trees, lambda tree1, tree2: tree1[0] == tree2[0]), trees))
    part2(countSquares(pairs(trees, lambda tree1, tree2: True), trees) // 2)


solveDay()
