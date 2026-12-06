#!/usr/bin/env python3

import functools
import itertools
import sys

START = '0'


def parse_input(input_data: str) -> tuple[str, ...]:
    lines = input_data.strip().split('\n')
    buttons = [but.strip('[]') for but in lines[0].split(' ')]
    return tuple(buttons)


def append(number: str, button: str) -> str:
    return str(int(number + button))


def multiply(number: str, button: str) -> str:
    return str(int(number) * int(button[1:]))


def divide(number: str, button: str) -> str:
    return str(int(number) // int(button[1:]))


def arrow(number: str, button: str) -> str:
    a = button[0]
    b = button[3:]

    def replace(x: str, a: str, b: str):
        return b if x == a else x

    new_list = [replace(x, a, b) for x in list(number)]
    return str(''.join(new_list))


def octal(number: str) -> str:
    return oct(int(number))[2:]


def bksp(number: str) -> str:
    if len(number) > 1:
        return number[:-1]
    return START


def push_button(number: str, button: str) -> str:
    if button == 'bksp':
        result = bksp(number)
    elif button == 'oct':
        result = octal(number)
    elif len(button) == 4 and button[1:-1] == '->':
        result = arrow(number, button)
    elif button.startswith('/'):
        result = divide(number, button)
    elif button.startswith('*'):
        result = multiply(number, button)
    else:
        result = append(number, button)
    if len(result) > 4:
        return number
    return result


@functools.cache
def push_k_times(buttons: tuple[str], k: int) -> tuple[str, ...]:
    if k == 0:
        return (START,)
    numbers = set()
    for number, button in itertools.product(
        push_k_times(buttons, k - 1), buttons
    ):
        numbers.add(push_button(number, button))
    return tuple(numbers)


def push_at_most_n_times(buttons: tuple[str, ...], n: int = 3) -> set[str]:
    numbers: set[str] = set()
    for k in range(n + 1):
        numbers = numbers.union(set(push_k_times(buttons, k)))
    return numbers


def push_any_times(buttons: tuple[str, ...]) -> set[str]:
    numbers = set(START)
    new_numbers = set(START)
    while new_numbers:
        numbers = numbers.union(new_numbers)
        new_numbers = set()
        for number, button in itertools.product(numbers, buttons):
            new_number = push_button(number, button)
            if new_number not in numbers:
                new_numbers.add(new_number)
    return numbers


def main(file_name: str) -> tuple[int, int]:
    with open(file_name, encoding="utf-8") as input_file:
        input_data = input_file.read()
    buttons = parse_input(input_data)
    answer = (
        sum(int(s) for s in push_at_most_n_times(buttons)),
        sum(int(s) for s in push_any_times(buttons)),
    )
    return answer


if __name__ == '__main__':
    print(main(sys.argv[-1]))
