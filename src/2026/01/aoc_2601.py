#!/usr/bin/env python3

import sys
from collections import Counter
from math import prod


class WrongInputError(Exception):
    pass


def parse_input(input_data: str) -> list[int]:
    numbers = [int(a) for a in input_data.split()]
    return numbers


def ordered_counts(numbers: list[int], count: int = 3, reverse=False):
    d_count = Counter(numbers)
    return sorted(
        d_count.keys(), key=lambda item: d_count[item], reverse=reverse
    )[:count]


def main(file_name: str) -> tuple[int, int]:
    with open(file_name, encoding="utf-8") as input_file:
        input_data = input_file.read()
    numbers = parse_input(input_data)
    answer = (
        prod(ordered_counts(numbers, reverse=True)),
        prod(ordered_counts(numbers)),
    )
    return answer


if __name__ == '__main__':
    print(main(sys.argv[-1]))
