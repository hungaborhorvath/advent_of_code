#!/usr/bin/env python3

import sys
from collections import Counter

PATTERN = 'roygbv'
ORDERED_PATTERN = 'rvbgyo'


def parse_input(input_data: str) -> str:
    program = input_data.strip()
    return program


def create_field(length: int) -> str:
    return PATTERN * (length + 1)


def find_next(field: str, pos: int, color: str) -> int:
    new_pos = field[pos:].find(color)
    if new_pos == 0:
        return pos + 6
    return pos + new_pos


def run_program(field: str, program: str, start_pos: int = 0) -> int:
    new_pos = start_pos
    for color in program:
        new_pos = find_next(field, new_pos, color)
    return new_pos


def rearrange_program(program: str) -> str:
    counts = Counter(program)
    new_program = ''
    for color in ORDERED_PATTERN:
        new_program += color * counts[color]
    return new_program


def main(file_name: str) -> tuple[int, int]:
    with open(file_name, encoding="utf-8") as input_file:
        input_data = input_file.read()
    program = parse_input(input_data)
    field = create_field(len(program))
    ## part 2 could also have been done by doing something like
    ## counts = Counter(program)
    ## sum([a-1 for a in counts.values()])*6
    ## and adding the number representing the switches from one color to next
    ## like adding 6-difference
    new_program = rearrange_program(program)
    answer = (run_program(field, program), run_program(field, new_program))
    return answer


if __name__ == '__main__':
    print(main(sys.argv[-1]))
