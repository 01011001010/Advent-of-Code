from utils import getInput, part1, part2
import networkx as nx
from networkx import shortest_path_length as distance
import re
from numpy import sqrt
from collections import deque


def gridCentre(G: nx.Graph) -> int:
    distances = [nx.single_source_shortest_path_length(G, corner)
                 for corner, _degree
                 in sorted(G.degree(), key=lambda x: x[1])[:3]]
    return [node
            for node
            in G.nodes()
            if len(set(map(lambda d: d[node], distances))) == 1].pop()


def processNode(n: int, G: nx.Graph, coordinates: dict[int, tuple[int, int]],
                topRight: int) -> list[int]:
    if n in coordinates:
        return []
    if len(parents := tuple(filter(lambda node: node in coordinates,
                                   G.neighbors(n)))) == 2:
        coordinates[n] = (max(coordinates[parents[0]][0], coordinates[parents[1]][0]),
                          max(coordinates[parents[0]][1], coordinates[parents[1]][1]))
    elif G.degree(n) == 3:
        if coordinates[parents[0]] == (0, 0):
            coordinates[n] = ((0, 1)
                              if distance(G, n, topRight) >= sqrt(G.number_of_nodes())
                              else (1, 0))
        else:
            px, py = coordinates[parents[0]]
            coordinates[n] = (px + min(px, 1), py + min(py, 1))
    return list(G.neighbors(n))


def find2026(G: nx.Graph) -> str:
    corners = {node for node, _ in sorted(G.degree(), key=lambda x: x[1])[:4]}
    bottomLeft = list(filter(lambda corner: (distance(G, corner, 2) <= 27
                                             and (distance(G, corner, 2)
                                                  < distance(G, corner, 3))),
                             corners)).pop()
    corners.remove(bottomLeft)
    topRight, *corners = sorted(corners,
                                key=lambda corner: distance(G, bottomLeft, corner),
                                reverse=True)
    topLeft = {corner
               for corner in corners
               if distance(G, corner, 1) < distance(G, corner, 3)}.pop()

    coordinates = {topLeft: (0, 0)}
    nodesToProcess = deque(G.neighbors(topLeft))
    while nodesToProcess:
        nodesToProcess.extend(processNode(nodesToProcess.popleft(),
                                          G,
                                          coordinates,
                                          topRight))

    dx, dy = 47 - coordinates[1][0], 30 - coordinates[1][1]
    for node in coordinates:
        coordinates[node] = (coordinates[node][0] + dx, coordinates[node][1] + dy)

    return ','.join(map(str, coordinates[2026]))


def solveDay() -> None:
    G = nx.Graph()
    for row in getInput(6, 2026).strip().split():
        x, *ys = map(int, re.findall(r'\d+', row))
        for y in ys:
            G.add_edge(x, y)

    part1(gridCentre(G))
    part2(find2026(G))


solveDay()
