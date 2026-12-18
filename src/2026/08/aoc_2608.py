#!/usr/bin/env python3

import sys


def parse_input(input_data: str) -> tuple[str, int, int]:
    lines = input_data.strip().split('\n')
    for line in lines:
        if line.startswith('Seed:'):
            seed = line[6:]
        elif line.startswith('Password start:'):
            password_start = int(line[16:])
        elif line.startswith('Password length:'):
            password_length = int(line[17:])
    return seed, password_start, password_length


def generate_password_step(
    current_password: str, max_length: int, step: int
) -> str:
    if len(current_password) > max_length:
        return current_password
    addition = current_password[step : 2 * step + 1]
    new_password = ''.join([current_password] + list(reversed(addition)))
    return new_password


def generate_string_containing_password(
    seed: str, password_start: int, password_length: int
) -> str:
    current_password = seed
    step = 0
    max_length = password_start + password_length + 3
    new_password = generate_password_step(current_password, max_length, step)
    while new_password != current_password:
        current_password = new_password
        step += 1
        new_password = generate_password_step(
            current_password, max_length, step
        )
    return current_password


def length_after_step(n: int, starting_length: int) -> int:
    return starting_length + n * (n + 1) // 2


def step_number_needed_for_position_with_bounds(
    pos: int, starting_length: int, lower_bound: int, upper_bound: int
) -> int:
    """Calculates number of steps with given bounds.

    It is assumed that
    length_after_step(lower_bound, starting_length) < pos, and
    length_after_step(upper_bound, starting_length) >= pos.
    """
    assert (
        length_after_step(lower_bound, starting_length)
        < pos
        <= length_after_step(upper_bound, starting_length)
    )
    if upper_bound == lower_bound + 1:
        return upper_bound
    n = (upper_bound + lower_bound) // 2
    if length_after_step(n, starting_length) < pos:
        return step_number_needed_for_position_with_bounds(
            pos, starting_length, n, upper_bound
        )
    return step_number_needed_for_position_with_bounds(
        pos, starting_length, lower_bound, n
    )


def step_number_needed_for_position(pos: int, starting_length: int) -> int:
    if pos <= starting_length:
        return 0
    n = 1
    while length_after_step(n, starting_length) < pos:
        n *= 2
    return step_number_needed_for_position_with_bounds(
        pos, starting_length, n // 2, n
    )


class NoPreviousStepError(Exception):
    pass


def position_in_previous_step(
    pos: int, starting_length: int, stepcount: int
) -> int:
    if stepcount == 0:
        raise NoPreviousStepError
    length_after_previous_step = length_after_step(
        stepcount - 1, starting_length
    )
    assert (
        length_after_previous_step
        < pos
        <= length_after_previous_step + stepcount
    )
    k = pos - length_after_previous_step
    return 2 * stepcount - k


def position_in_seed(pos: int, seed: str):
    new_pos = pos
    starting_length = len(seed)
    stepcount = step_number_needed_for_position(pos, starting_length)
    while stepcount > 0:
        new_pos = position_in_previous_step(
            new_pos, starting_length, stepcount
        )
        stepcount = step_number_needed_for_position(new_pos, starting_length)
    return new_pos


def generate_password(
    seed: str, password_start: int, password_length: int
) -> str:
    password = ''
    for pos in range(password_start, password_start + password_length):
        pos_in_seed = position_in_seed(pos, seed)
        password += seed[pos_in_seed - 1]
    return password


def main(file_name: str) -> tuple[str, str]:
    with open(file_name, encoding="utf-8") as input_file:
        input_data = input_file.read()
    seed, password_start, password_length = parse_input(input_data)
    new_password_start = password_start + 100000000000000
    answer = (
        generate_string_containing_password(
            seed, password_start, password_length
        )[password_start - 1 : password_start + password_length - 1],
        generate_password(seed, new_password_start, password_length),
    )
    return answer


if __name__ == '__main__':
    print(main(sys.argv[-1]))
