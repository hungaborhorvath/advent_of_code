#!/usr/bin/env python3

import functools
import sys


def parse_input(input_data: str) -> list[str]:
    lines = input_data.strip().split('\n')
    return lines


@functools.cache
def colors_of_barcode(barcode: str) -> set:
    return set(barcode).difference({'?'})


def is_barcode_compatible_with_instruction_length(
    barcode: str, k: int
) -> bool:
    n = len(barcode)
    color_at_position_in_instruction = {}
    for i in range(k):
        for j in range(1 + (n - i - 1) // k):
            new_character = barcode[i + j * k]
            if new_character != '?':
                if i not in color_at_position_in_instruction:
                    color_at_position_in_instruction[i] = new_character
                elif color_at_position_in_instruction[i] != new_character:
                    return False
    return True


def minimal_instruction_count(barcode: str) -> int:
    colors = colors_of_barcode(barcode)
    if len(colors) <= 1:
        return 1
    for k in range(len(colors), len(barcode)):
        if is_barcode_compatible_with_instruction_length(barcode, k):
            return k
    return len(barcode)


def main(file_name: str) -> tuple[int, int]:
    with open(file_name, encoding="utf-8") as input_file:
        input_data = input_file.read()
    barcodes = parse_input(input_data)
    answer = (
        sum(minimal_instruction_count(barcode) for barcode in barcodes),
        minimal_instruction_count(''.join(barcodes)),
    )
    return answer


if __name__ == '__main__':
    print(main(sys.argv[-1]))
