#!/usr/bin/env python3

import functools
import sys


def parse_input(input_data: str) -> list[str]:
    lines = input_data.strip().split('\n')
    return lines


@functools.cache
def colors_of_barcode(barcode: str) -> set:
    return set(barcode).difference({'?'})


def update_barcode_assuming_instruction_length(barcode: str, k: int) -> str:
    """Return '' if not possible to do"""
    n = len(barcode)
    colors = colors_of_barcode(barcode)
    positions: dict[str, list[int]] = {color: [] for color in colors}
    for pos, color in enumerate(barcode):
        if color != '?':
            positions[color].append(pos)
    positions_by_instruction_len = {}
    for color in colors:
        positions_by_instruction_len[color] = [
            pos % k for pos in positions[color]
        ]
    position_to_letter_mapping = {}
    for pos in range(k):
        position_to_letter_mapping[pos] = [
            k for k, v in positions_by_instruction_len.items() if pos in v
        ]
        if not position_to_letter_mapping[pos]:
            position_to_letter_mapping[pos] = ['?']
    if max(len(v) for v in position_to_letter_mapping.values()) >= 2:
        return ''
    result = ['?'] * n
    for pos in range(n):
        result[pos] = position_to_letter_mapping[pos % k][0]
    return ''.join(result)


def minimal_instriction_count(barcode: str) -> int:
    colors = colors_of_barcode(barcode)
    if len(colors) <= 1:
        return 1
    for k in range(len(colors), len(barcode)):
        if update_barcode_assuming_instruction_length(barcode, k):
            return k
    return len(barcode)


def main(file_name: str) -> tuple[int, int]:
    with open(file_name, encoding="utf-8") as input_file:
        input_data = input_file.read()
    barcodes = parse_input(input_data)
    answer = (
        sum(minimal_instriction_count(barcode) for barcode in barcodes),
        minimal_instriction_count(''.join(barcodes)),
    )
    return answer


if __name__ == '__main__':
    print(main(sys.argv[-1]))
