from functools import partial
from itertools import combinations, product
from pathlib import Path
from typing import Callable

DEBUG = False
# DEBUG = True

EXAMPLE = """
[9] [*9] [/2] [1->9] [oct] [bksp]
""".strip()


def part1():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE
    buttons = parse(data)
    funcs = [make_func(b) for b in buttons]
    results = set()
    i = "0"
    for a,b,c in combinations(funcs, 3):
        for x,y,z in product([a,b,c], repeat=3):
            results.add(x(y(z("0"))))
        for x,y in product([a,b,c], repeat=2):
            results.add(x(y("0")))
        for x, in product([a,b,c], repeat=1):
            results.add(x("0"))

    print(sorted(int(i) for i in results))

    result = sum(int(x) for x in results)
    print(result)


def part2():
    data = Path("data.txt").read_text() if not DEBUG else EXAMPLE
    buttons = parse(data)
    funcs = [make_func(b) for b in buttons]
    results = set()
    queue = [[f] for f in funcs]
    term = 0
    while queue:
        f_list = queue.pop(-1)
        r = "0"
        for f in f_list:
            r = f(r)
        if len(r) < 5 and len(f_list) < 3:
            results.add(r)
            for f in funcs:
                queue.append([*f_list, f])
        else:
            term += 1
        print(f"\r{len(results)} found {len(queue)} to go, {term=}", end="")
    print()
    print(sorted(int(i) for i in results))
    result = sum(int(x) for x in results)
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
