from functools import partial
from itertools import combinations, product
from pathlib import Path
from typing import Callable

from y2026.day11.acc import process_acc

DEBUG = False
# DEBUG = True

EXAMPLE = """

""".strip()


def part1():
    print(process_acc(2026))

def proc_line(line):
    if " if " in line:
        return line + " else acc"
    return line

def part2():
    results = []
    left = 7600001 - 100000
    right = 1760000100
    step = 100000
    result = 0

    p = 0
    for _ in range(100):
        pre, post = scan(p, step)

        a, b = find_edge(pre, pre + step)
        c, d = find_edge(post - step, post)

        ra = process_acc(a)
        rb = process_acc(b)
        rc = process_acc(c)
        rd = process_acc(d)

        print (f"{a} -> {ra} ... {b} -> {rb}")
        print (f"{c} -> {rc} ... {d} -> {rd}")

        result += (d - b)
        print (f"{result=}")
        p = d


def scan(start: int, step: int) -> tuple[int, int]:
    left = right = None
    p = start
    found = False
    assert process_acc(p) != 2026
    while True:
        result = process_acc(p)
        if not found:
            if result != 2026:
                left = p
            else:
                found = True
        else:
            if result != 2026:
                right = p
                break
        p += step

    return left, right

def find_edge(left: int, right: int) -> tuple[int, int]:
    mid = (left + right) // 2
    r1 = process_acc(left)
    rm = process_acc(mid)
    r2 = process_acc(right)
    if rm == 2026:
        if r1 == 2026:
            right = mid
        else:
            left = mid
    else:
        if r1 == 2026:
            left = mid
        else:
            right = mid

    return left, right


if __name__ == "__main__":
    part1()
    part2()
