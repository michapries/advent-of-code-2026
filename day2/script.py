import numpy as np
import pandas as pd
import datetime
import math
from collections import Counter, defaultdict

def get_input(testinput=0):
    filename = 'input.txt' if testinput == 0 else f'testinput{testinput}.txt'
    current_day = datetime.datetime.today().day
    with open(f'./day2/{filename}', 'r') as input:
        return input.readlines()
            

def part1(prog):
    pattern = 'roygbv'
    dist = 0
    for char in prog:
        char_idx = pattern.index(char)
        dist += char_idx or len(pattern)

        # Shift pattern to start at index of processed char.
        pattern = pattern[char_idx:] + pattern[:char_idx]
    return dist


def part2(prog):   
    pattern = 'roygbv'

    # Do the rearranging in this function and then pass the rearranged string to part1()

    # Shift by one to sort the pattern by distance.
    pattern = pattern[1:] + pattern[:1]

    prog_char_count = defaultdict(int, Counter(prog))
    rearranged_prog = ''

    for char in reversed(pattern):
        rearranged_prog += prog_char_count[char] * char

    dist = part1(rearranged_prog)

    return dist


def main(is_part1):
    prog = get_input()[0]
    if is_part1:
        return part1(prog)
    else:
        return part2(prog)


print("Part 1:", main(True))
print("Part 2:", main(False))