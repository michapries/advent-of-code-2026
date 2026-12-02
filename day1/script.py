import numpy as np
import pandas as pd
import datetime
import math
from collections import Counter

def get_input(testinput=0):
    filename = 'input.txt' if testinput == 0 else f'testinput{testinput}.txt'
    with open(f'./day1/{filename}', 'r') as input:
        return input.readlines()
            

def main(is_part1):
    input = [int(line.strip('\n')) for line in get_input()]
    count_dict = dict(Counter(input))
    sorted_count_dict = {val: count_dict[val] for val in sorted(count_dict, key=count_dict.get, reverse=True)}
    if is_part1:
        return np.prod(list(sorted_count_dict)[:3])
    else:
        return np.prod(list(sorted_count_dict)[-3:])


print("Part 1:", main(True))
print("Part 2:", main(False))