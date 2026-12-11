from functools import partial
from itertools import combinations, product
from pathlib import Path
from typing import Callable

DEBUG = False
# DEBUG = True

EXAMPLE = """

""".strip()


def part1():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE


    result = 0
    print(result)


def part2():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE
    data = "".join(data.split("\n"))
    for step in range(len(data)):
        show_slices(step, data)
        result = valid_solution(step, data)
        if result:
            break

    result = 0
    print(result)

def show_slices(step, data):
    p = 0
    while p < len(data):
        print(data[p: p+step])
        p += step

def valid_solution(step: int, data: str) -> str | None:
    result = ""
    for p0 in range(step):
        options = set()
        for p in range(p0, len(data), step):
            options.add(data[p])
        options.remove("?")
        if len(options) > 1:
            print(" X")
            return None
        result += options.pop() if options else "?"

        print("\r{result}", end="")
    print()
    return result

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
