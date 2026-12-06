#!/usr/bin/env python3

import itertools
import sys
from typing import cast


def parse_input(
    input_data: str,
) -> tuple[tuple[int, int], set[tuple[int, int]]]:
    lines = input_data.strip().split('\n')
    dimensions = (len(lines), len(lines[0]))
    trees = [
        (n, k)
        for n, line in enumerate(lines)
        for k, character in enumerate(line)
        if character == '#'
    ]
    return (dimensions, set(trees))


def is_square(
    dimensions: tuple[int, int],
    trees: set[tuple[int, int]],
    corner: tuple[int, int],
    size: int,
) -> bool:
    if corner[0] + size >= dimensions[0] or corner[1] + size >= dimensions[1]:
        return False
    upper_left = corner
    upper_right = (corner[0], corner[1] + size)
    bottom_left = (corner[0] + size, corner[1])
    bottom_right = (corner[0] + size, corner[1] + size)
    return (
        upper_left in trees
        and upper_right in trees
        and bottom_left in trees
        and bottom_right in trees
    )


def all_squares(
    dimensions: tuple[int, int], trees: set[tuple[int, int]]
) -> list[tuple[tuple[int, int], int]]:
    upper = [
        (upper_left, upper_right)
        for upper_left, upper_right in itertools.combinations(trees, 2)
        if upper_left[0] == upper_right[0]
    ]
    squares = []
    for upper_left, upper_right in upper:
        size = upper_right[1] - upper_left[1]
        # making sure left is really left
        if size < 0:
            upper_left, upper_right = upper_right, upper_left
            size = -size
        if is_square(dimensions, trees, upper_left, size):
            squares.append((upper_left, size))
    return squares


def is_rotated_square(
    dimensions: tuple[int, int],
    trees: set[tuple[int, int]],
    upper_left: tuple[int, int],
    upper_right: tuple[int, int],
    assumes_valid_input: bool = True,
) -> bool:
    diff_vector = (
        upper_right[0] - upper_left[0],
        upper_right[1] - upper_left[1],
    )
    # making sure upper_left is really upper left
    if diff_vector[0] < 0 or diff_vector[1] < 0:
        diff_vector = cast('tuple[int, int]', tuple(-a for a in diff_vector))
    # 90 degrees clockwise rotation
    rotation_vector = (diff_vector[1], -diff_vector[0])
    bottom_left = (
        upper_left[0] + rotation_vector[0],
        upper_left[1] + rotation_vector[1],
    )
    bottom_right = (
        upper_right[0] + rotation_vector[0],
        upper_right[1] + rotation_vector[1],
    )
    if assumes_valid_input:
        return bottom_left in trees and bottom_right in trees
    return (
        upper_left in trees
        and upper_right in trees
        and bottom_left in trees
        and bottom_right in trees
    )


def all_rotated_squares(
    dimensions: tuple[int, int], trees: set[tuple[int, int]]
) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    squares = []
    # double counting all squares due to clockwise rotation check:
    # once for upper_left, upper_right and once for bottom_right, bottom_left
    for upper_left, upper_right in itertools.combinations(trees, 2):
        if upper_left[1] > upper_right[1]:
            upper_left, upper_right = upper_right, upper_left
        if is_rotated_square(dimensions, trees, upper_left, upper_right):
            squares.append((upper_left, upper_right))
    return squares


def main(file_name: str) -> tuple[int, int]:
    with open(file_name, encoding="utf-8") as input_file:
        input_data = input_file.read()
    dimensions, trees = parse_input(input_data)
    squares = all_squares(dimensions, trees)
    rotated_squares = all_rotated_squares(dimensions, trees)
    answer = (len(squares), len(rotated_squares) // 2)
    return answer


if __name__ == '__main__':
    print(main(sys.argv[-1]))
