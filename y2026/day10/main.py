import builtins
from functools import partial, reduce
from itertools import combinations, product
from pathlib import Path
from typing import Callable, NamedTuple, Dict, Tuple
from dijkstar import Graph, find_path

from aocd_tools import NEIGHBOURS

DEBUG = False
# DEBUG = True

EXAMPLE = """

""".strip()



class Grid(NamedTuple):
    cells: Dict[Tuple[int, int], str]
    width: int
    height: int
    robots: list[tuple[int, int]]
    exits: list[tuple[int, int]]


def load_grid(data: str) -> Grid:
    rows = data.split("\n")
    cells = {}
    robots = []
    destinations = []

    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            if cell == "@":
               robots.append((x, y))
            elif cell == "S":
                destinations.append((x,y))
            elif cell != ".":
                cells[(x, y)] = cell

    return Grid(cells=cells, width=x+1, height=y+1, robots=robots, exits=destinations)

def part1():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE
    regions = [
        load_grid(region)
        for region in data.split("\n\n")
    ]

    for i, region in enumerate(regions):
        print(f"{i}: {region.width} x {region.height}")

    results = [solve(region) for region in regions]

    result = reduce(mul, results)
    print(result)


def solve(region: Grid):
    graph = Graph()
    for x in range(region.width):
        for y in range(region.height):
            if (x,y) in region.cells:
                continue
            for dx, dy in NEIGHBOURS:
                if (x+dx, y+dy) in region.cells():
                    continue
                graph.add_edge((x,y),(x+dx, y+dy),1)



    for robot in region.robots:

    return 0


def part2():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE


    result = 0
    print(result)


def append(v, disp):
    if disp == "0":
        return v
    return disp + v


def mul(v, disp):
    return str(int(disp) * int(v))


def div(v, disp):
    return str(int(int(disp) / int(v)))


def sub(v1: str, v2:str, disp:str):
    r = disp.replace(v1,v2)
    return r

def to_oct(disp):
    return oct(int(disp))[2:]

def bksp(disp):
    if disp == "0":
        return disp
    return disp[:-1] or "0"


def make_func(but:str) -> Callable[[str], str]:
    if but == "bksp":
        return bksp
    if but == "oct":
        return to_oct
    if but.startswith("*"):
        return partial(mul, but[1:])
    if but.startswith("/"):
        return partial(div, but[1:])
    if "->" in but:
        return partial(sub, but[0], but[3])
    return partial(append, but)

def parse(data):
    return [ x[1:-1] for x in data.split() ]




if __name__ == "__main__":
    part1()
    part2()
