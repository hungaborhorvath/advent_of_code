#!/usr/bin/env python3

import functools
import sys


def parse_input(input_data: str) -> dict[int, list[int]]:
    lines = input_data.strip().split('\n')
    light_connections = {}
    for line in lines:
        dash_pos = line.find('-')
        light = int(line[:dash_pos])
        connections = [int(a) for a in line[dash_pos + 1 :].split(',')]
        light_connections[light] = connections
    return light_connections


def create_grid(
    light_connections: dict[int, list[int]],
) -> dict[int, set[int]]:
    grid: dict[int, set[int]] = {}
    for node, neighbors in light_connections.items():
        for neighbor in neighbors:
            try:
                grid[node].add(neighbor)
            except KeyError:
                grid[node] = {neighbor}
            try:
                grid[neighbor].add(node)
            except KeyError:
                grid[neighbor] = {node}
    return grid


def corners_of_grid(grid: dict[int, set[int]]) -> list[int]:
    return [k for k, v in grid.items() if len(v) == 2]


@functools.cache
def distance_from_root(grid_tuple, root: int) -> dict[int, int]:
    grid = {k: set(v) for (k, v) in grid_tuple}
    inf = len(grid) + 1
    not_visited = set(grid.keys())
    distance = dict.fromkeys(grid, inf)
    distance[root] = 0
    while not_visited:
        min_distance = min(distance[k] for k in not_visited)
        node = [k for k in not_visited if distance[k] == min_distance][0]
        for neighbor in grid[node]:
            if neighbor in not_visited:
                distance[neighbor] = min(
                    distance[neighbor], distance[node] + 1
                )
        not_visited.remove(node)
    return distance


def coordinates_with_distance(
    coord: tuple[int, int], distance: int
) -> set[tuple[int, int]]:
    cwd = set()
    for a in range(distance + 1):
        b = distance - a
        cwd.add((coord[0] + a, coord[1] + b))
        cwd.add((coord[0] - a, coord[1] + b))
        cwd.add((coord[0] + a, coord[1] - b))
        cwd.add((coord[0] - a, coord[1] - b))
    return cwd


def possible_coordinates_of_node(
    grid_tuple, given_coordinates, node: int
) -> set[tuple[int, int]]:
    s = {
        k: coordinates_with_distance(
            given_coordinates[k], distance_from_root(grid_tuple, node)[k]
        )
        for k in given_coordinates
    }
    keys = list(given_coordinates.keys())
    coords = s[keys[0]]
    for key in keys[1:]:
        coords = coords.intersection(s[key])
    return coords


class UndefinedGridCoordinatesError(Exception):
    pass


def coordinates_of_corners(grid_tuple, triangle) -> dict[int, tuple[int, int]]:
    grid = {k: set(v) for (k, v) in grid_tuple}
    corners = corners_of_grid(grid)
    coordinates = []
    for coord0 in possible_coordinates_of_node(
        grid_tuple, triangle, corners[0]
    ):
        temp_coordinates = triangle.copy()
        temp_coordinates[corners[0]] = coord0
        for coord1 in possible_coordinates_of_node(
            grid_tuple, temp_coordinates, corners[1]
        ):
            temp_coordinates[corners[1]] = coord1
            for coord2 in possible_coordinates_of_node(
                grid_tuple, temp_coordinates, corners[2]
            ):
                temp_coordinates[corners[2]] = coord2
                for coord3 in possible_coordinates_of_node(
                    grid_tuple, temp_coordinates, corners[3]
                ):
                    temp_coordinates[corners[3]] = coord3
                    coordinates.append(temp_coordinates)
    if len(coordinates) != 1:
        raise UndefinedGridCoordinatesError
    return coordinates[0]


def main(
    file_name: str,
    triangle: dict[int, tuple[int, int]] | None = None,
    target_node: int = 2026,
) -> tuple[int, tuple[int, int]]:
    with open(file_name, encoding="utf-8") as input_file:
        input_data = input_file.read()
    light_connections = parse_input(input_data)
    grid = create_grid(light_connections)
    grid_tuple = tuple((k, tuple(v)) for k, v in grid.items())
    corners = corners_of_grid(grid)
    size = min(
        distance_from_root(grid_tuple, corners[0])[corner]
        for corner in corners[1:]
    )
    center = [
        node
        for node in grid
        if (
            distance_from_root(grid_tuple, corners[0])[node] == size
            and distance_from_root(grid_tuple, corners[1])[node] == size
            and distance_from_root(grid_tuple, corners[2])[node] == size
            and distance_from_root(grid_tuple, corners[3])[node] == size
        )
    ][0]
    if triangle is None:
        triangle = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    answer = (
        center,
        list(
            possible_coordinates_of_node(
                grid_tuple,
                coordinates_of_corners(grid_tuple, triangle),
                target_node,
            )
        )[0],
    )
    return answer


if __name__ == '__main__':
    print(main(sys.argv[-1]))
