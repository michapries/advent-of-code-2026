import numpy as np
import pandas as pd
import datetime
import math

def get_input(testinput=0):
    filename = 'input.txt' if testinput == 0 else f'testinput{testinput}.txt'
    current_day = datetime.datetime.today().day
    with open(f'./day3/{filename}', 'r') as input:
        return input.readlines()
            

def part1():
    grid = np.array([list(line.strip('\n')) for line in get_input()])

    tree_positions = np.dstack(np.where(grid == '#'))[0]

    num_squares = 0

    for pos in tree_positions:
        p1, p2 = pos

        # Get all trees in the respective row and col and take their intersection.
        # The intersection shows the upper left triangle of the potential square.
        trees_in_row = [elem-p2 for elem in np.where(grid[p1] == '#')[0]] 
        trees_in_col = [elem-p1 for elem in np.where(grid[:, p2] == '#')[0]]
        intersect = np.intersect1d(trees_in_row, trees_in_col)

        # Now check for the missing bottom right corner.
        for val in intersect[intersect > 0]:
            if (p1+val) < grid.shape[0] and (p2+val) < grid.shape[1] and grid[p1+val, p2+val] == '#':
                num_squares += 1
        
    return num_squares
        


def part2():
    return


def main(is_part1):
    if is_part1:
        return part1()
    else:
        return part2()


print("Part 1:", main(True))
print("Part 2:", main(False))