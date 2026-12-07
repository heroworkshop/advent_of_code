from functools import partial
from itertools import combinations, product
from pathlib import Path
from typing import Callable
import networkx as nx
import matplotlib.pyplot as plt

DEBUG = False
# DEBUG = True

EXAMPLE = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".strip()


def part1():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE
    doc = make_doc(data)

    x, y = doc["SHOVEL"](doc)
    print(f"{x},{y}\n\n")


def make_doc(data):
    lines = data.split("\n")
    doc = {}
    for line in lines:
        name, _, instr = line.partition(" ")
        words = instr.split()
        if "between" in words:
            f = partial(between, words[-3], words[-1])
        elif "from" in words:
            s = words[-3]
            dx, dy = [int(ss) for ss in s.split(",")]
            name2 = words[-1]
            f = partial(offset, dx, dy, name2)
            # if name2 not in doc:
            #     f_rev = partial(offset, dx, dy, name)
            #     doc[name2] = f_rev
        else:
            s = words[-1]
            dx, dy = [int(ss) for ss in s.split(",")]
            f = partial(is_at, dx, dy)
        doc[name] = f
    return doc


def between(a, b, d):
    print(f"is between {a} and {b}")
    x1, y1 = d[a](d)
    x2, y2 = d[b](d)
    return int((x1+x2)/2), int((y1 + y2)/2)

def offset(dx, dy, a, d):
    print(f"is {dx,dy} from {a}")
    x, y = d[a](d)
    return x+dx, y+dy

def is_at(x, y, d):
    print(f"is at {x,y}")
    return x, y





def part2():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE
    doc = make_doc(data)

    x, y = doc["CGCSW"](doc)
    print(f"{x},{y}")

if __name__ == "__main__":
    # part1()
    part2()