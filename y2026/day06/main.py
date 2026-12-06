from functools import partial
from itertools import combinations, product
from pathlib import Path
from typing import Callable
import networkx as nx
import matplotlib.pyplot as plt

DEBUG = False
# DEBUG = True

EXAMPLE = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()


def part1():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE
    lines = data.split()
    g = nx.Graph()
    for line in lines:
        a, _, b = line.partition("-")
        for c in b.split(","):
            g.add_edge(a, c)

    centre = nx.center(g)
    print(centre)
    # nx.draw_networkx(g)
    # plt.show()

def part2():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE


if __name__ == "__main__":
    part1()
    part2()