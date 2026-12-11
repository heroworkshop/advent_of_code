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
    count, pre, post = find_2026(left,right,step)

    while step >= 1:
        print(left, right, step)
        a,b = find_first_2026(left, right + step, step)
        step= step // 2
        left = a
        right = b

    print("block start=", right)
    result_left = right

    step = 100000
    right = 1760000100
    left = right - step
    while step >= 1:
        print(left, right, step)
        a,b = find_last_2026(left - step, right + step, step)
        step= step // 2
        left = a
        right = b

    print("block end", left)
    result_right = left


    result = result_right - result_left
    print(result)

def find_first_2026(start, end, step):
    last = start
    for i in range(start, end, step):
        if 2026 == process_acc(i):
            return last, i
        last = i
    return last, None


def find_last_2026(start, end, step):
    last = start
    for i in range(start, end, step):
        if 2026 != process_acc(i):
            return last, i
        last = i
    return last, None


def find_2026(start, end, step):
    count = 0
    pre = 0
    post = 0
    left = right = None

    for i in range(start, end, step):
        if 2026 == process_acc(i):
            count += 1
        else:
            if count:
                post += 1
                right = i
            else:
                pre += 1
                left = i
    print(f"{start} {end} {step} = {count}")
    return count, left, right

if __name__ == "__main__":
    part1()
    part2()
