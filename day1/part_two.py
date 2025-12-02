"""Advent of Code 2025 - Day 1, Part 1 Solution"""

import sys
from part_one import parse_line
import math

def brute_force(puzzle_input):
    dial = 50
    password = 0
    for line in puzzle_input:
        movement = parse_line(line)
        if movement > 0:
            dial, zeroes = spin_right(dial, movement)
            password += zeroes
        elif movement < 0:
            dial, zeroes = spin_left(dial, movement)
            password += zeroes
        print(dial, password)
    return password

def spin_left(dial, movement):
    zeroes = 0
    movement = -movement
    while movement >= 100:
        movement -= 100
        zeroes += 1
    if dial > movement:
        dial = dial - movement
    elif dial == 0:
        dial = (dial - movement) % 100
    else:
        dial = (dial - movement) % 100
        zeroes += 1
    return dial, zeroes


def spin_right(dial, movement):
    zeroes = 0
    while movement >= 100:
        movement -= 100
        zeroes += 1
    dial += movement
    if dial > 99:
        dial -= 100
        zeroes += 1
    return dial, zeroes

def main():
    if len(sys.argv) > 1:
        if sys.argv[1].lower() == 'sample' or sys.argv[1].lower() == 'sample_input.txt':
            input_file = 'sample_input.txt'
        elif sys.argv[1].lower() == 'input' or sys.argv[1].lower() == 'input.txt':
            input_file = 'input.txt'
        else:
            raise FileNotFoundError('Unable to interpret input file')
    else:
        input_file = 'input.txt'
    
    with open(input_file) as f:
        puzzle_text = f.readlines()
    
    print(brute_force(puzzle_text))


if __name__ == '__main__':
    main()