"""Advent of Code 2025 - Day 1, Part 1 Solution"""

import sys

def brute_force(puzzle_input):
    dial = 50
    password = 0
    for line in puzzle_input:
        movement = parse_line(line)
        dial = (dial + movement) % 100
        if dial == 0:
            password += 1
    return password


def parse_line(line):
    rotation_direction = {'R': 1, 'L': -1}
    direction, magnitude = line[0], line[1:]
    magnitude = int(magnitude)
    vector = rotation_direction[direction]
    return vector * magnitude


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