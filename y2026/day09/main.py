from functools import partial
from itertools import combinations, product
from pathlib import Path
from typing import Callable, Tuple, Dict, NamedTuple
import networkx as nx
import matplotlib.pyplot as plt

# DEBUG = False
DEBUG = True

EXAMPLE = """
...#..
......
F...F.
L..7..
......
...#..
""".strip()


class Grid(NamedTuple):
    cells: Dict[Tuple[int, int], str]
    width: int
    height: int

def part1():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE
    grid = load_grid(data)

    while True:
        update_count = update(grid)
        if not update_count:
            break

    result = cost(grid)
    print(result)


def part2():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE

def load_grid(data: str) -> Grid:
    rows = data.split("\n")
    cells = {}

    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            if cell != ".":
                cells[(x, y)] = cell

    return Grid(cells=cells, width=x+1, height=y+1)


def cost(grid: Grid) -> int:
    costs = [cell_cost(p, v) for p, v in grid.cells.items()]
    return sum(costs)


def cell_cost(p:Tuple[int, int], v: str) -> int:
    d = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        "#": 0,
    }
    x, y = p
    return d[v] * (1 + y + x * 1000)


BLOCKS_LEFT = ["|", "J", "7", "#"]
BLOCKS_RIGHT = ["|", "F", "L", "#"]
BLOCKS_UP = ["-", "J", "L", "#"]
BLOCKS_DOWN = ["-", "F", "7", "#"]

def update(grid: Grid) -> int:
    count = 0
    show_grid(grid)
    for y in range(grid.height):
        for x in range(grid.width):
            if (x, y) in grid.cells:
                continue
            neighbours = get_neighbours(grid, (x, y))
            new_v = ""
            up, right, down, left = neighbours
            new_v = deduce_block(neighbours)
            # if up in BLOCKS_UP and down in BLOCKS_DOWN and left not in BLOCKS_LEFT and right not in BLOCKS_RIGHT:
            #     new_v = "-"
            # if right in BLOCKS_RIGHT and left in BLOCKS_LEFT and up not in BLOCKS_UP and down not in BLOCKS_DOWN:
            #     new_v = "|"
            # if up in BLOCKS_UP and left in BLOCKS_LEFT and right not in BLOCKS_RIGHT and down not in BLOCKS_DOWN:
            #     new_v = "F"
            # if up in BLOCKS_UP and right in BLOCKS_RIGHT and left not in BLOCKS_LEFT and down not in BLOCKS_DOWN:
            #     new_v = "7"
            # if down in BLOCKS_DOWN and left in BLOCKS_LEFT and up not in BLOCKS_UP and right not in BLOCKS_RIGHT:
            #     new_v = "L"
            # if down in BLOCKS_DOWN and right in BLOCKS_RIGHT and up not in BLOCKS_UP and left not in BLOCKS_LEFT:
            #     new_v = "J"
            # if not new_v and len([n for n in neighbours if n != "#" ]) == 2:
            #     if left not in BLOCKS_LEFT and right not in BLOCKS_RIGHT:
            #         new_v = "-"
            #     if up not in BLOCKS_UP and down not in BLOCKS_DOWN:
            #         new_v = "|"
            #     if right not in BLOCKS_RIGHT and down not in BLOCKS_DOWN:
            #         new_v = "F"
            #     if left not in BLOCKS_LEFT and down not in BLOCKS_DOWN:
            #         new_v = "7"
            #     if up not in BLOCKS_UP and right not in BLOCKS_RIGHT:
            #         new_v = "L"
            #     if up not in BLOCKS_UP and left not in BLOCKS_LEFT:
            #         new_v = "J"
            if not new_v:
                continue
            grid.cells[(x, y)] = new_v
            count += 1
            show_grid(grid)
    return count

block_edges = {
    "#": (0,0,0,0),
    "J": (1,0,0,1),
    "L": (1,0,1,0),
    "F": (0,1,1,0),
    "7": (0,0,1,1),
    "-": (0,1,0,1),
    "|": (1,0,1,0),
    "?": (1,1,1,1),
}

rev_block_edges = {
    v: k for k, v in block_edges.items()
}

def deduce_block(neighbours):
    up, right, down, left = neighbours
    match_block = (
        block_edges[up][2],
        block_edges[right][3],
        block_edges[down][0],
        block_edges[left][1]
    )
    block_type = rev_block_edges.get(match_block, "?")
    return block_type if block_type not in ["#", "?"] else ""


def get_neighbours(grid:Grid, pos: Tuple[int, int]) -> Tuple[str, ...]:
    vect = (
        (0, -1),
        (1, 0),
        (0, 1),
        (-1, 0)
    )
    def at(p):
        if p[0] < 0 or p[0] >= grid.width or p[1] < 0 or p[1] >= grid.height:
            return "#"
        return grid.cells.get((p[0], p[1]), "?")

    return tuple(
        at((v[0] + pos[0], v[1] + pos[1]))
        for v in vect
    )

def show_grid(grid: Grid):
    if not DEBUG:
        return
    for y in range(grid.width):
        for x in range(grid.height):
            print(grid.cells.get((x, y), "."), end="")
        print()

    print()

if __name__ == "__main__":
    part1()
    part2()