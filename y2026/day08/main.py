from functools import partial
from itertools import combinations, product
from pathlib import Path
from typing import Callable
import networkx as nx
import matplotlib.pyplot as plt

DEBUG = False
# DEBUG = True

EXAMPLE = """

""".strip()


def part1():
    seed = "nbwqgjfk"
    password_start = 1309
    password_length = 16

    # seed = "abcde"
    # password_start = 60
    # password_length = 8


    result = get_password(seed, password_start, password_length)
    print(result)




def get_password(seed, start, length):
    block = seed + seed[0]
    step = 2
    while len(block) < start + length:
        a = step - 1
        b = a + step
        part = block[a:b]
        block += part[::-1]
        print(f"{step}: {block}")
        step += 1

    for ch in seed:
        print(ch, find_letter(block, ch))
    return block[start-1:start -1 + length]


def find_letter(s, ch):
    p = 0
    result = []
    while True:
        try:
            p = s.index(ch, p)
            result.append(p)
        except ValueError:
            break
        p += 1

    return result


def part2():
    seed = "nbwqgjfk"
    password_start = 1309 + 100000000000000
    password_length = 16


if __name__ == "__main__":
    part1()
    part2()