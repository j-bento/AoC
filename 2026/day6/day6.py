from pathlib import Path
import sys
import os
from collections import deque

current = os.path.dirname(os.path.realpath(__file__))
parent_dir = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(parent_dir))
from helper import *

def build_connection_graph(lines: list[str]) -> dict[int, set[int]]:
    graph: dict[int, set[int]] = {}

    for line in lines:
        line = line.strip()
        if not line:
            continue

        pole_text, separator, other_poles_text = line.partition("-")
        if not separator:
            raise ValueError(f"Invalid connection line: {line!r}")

        pole = int(pole_text)
        graph.setdefault(pole, set())
        for other_pole_text in other_poles_text.split(","):
            other_pole = int(other_pole_text)
            graph.setdefault(other_pole, set())
            graph[pole].add(other_pole)
            graph[other_pole].add(pole)

    return graph


def find_graph_centers(graph: dict[int, set[int]]) -> list[int]:
    if not graph:
        return []

    eccentricities: dict[int, int] = {}
    for start_pole in graph:
        distances = {start_pole: 0}
        queue = deque([start_pole])

        while queue:
            pole = queue.popleft()
            for neighbor in graph[pole]:
                if neighbor not in distances:
                    distances[neighbor] = distances[pole] + 1
                    queue.append(neighbor)

        if len(distances) != len(graph):
            raise ValueError("Cannot find a graph center for a disconnected graph")
        eccentricities[start_pole] = max(distances.values())

    min_eccentricity = min(eccentricities.values())
    return sorted(
        pole for pole, eccentricity in eccentricities.items()
        if eccentricity == min_eccentricity
    )


def find_pole_coordinates(
    graph: dict[int, set[int]],
    fixed_coordinates: dict[int, tuple[int, int]],
) -> dict[int, tuple[int, int]]:
    if not graph:
        return {}
    if not fixed_coordinates:
        raise ValueError("At least one pole coordinate must be fixed")
    if not fixed_coordinates.keys() <= graph.keys():
        raise ValueError("Fixed coordinates refer to poles absent from the graph")

    coordinates_in_use = list(fixed_coordinates.values())
    if len(set(coordinates_in_use)) != len(coordinates_in_use):
        raise ValueError("Two fixed poles cannot share the same coordinates")

    for pole, neighbors in graph.items():
        if pole not in fixed_coordinates:
            continue
        x, y = fixed_coordinates[pole]
        for neighbor in neighbors:
            if neighbor in fixed_coordinates:
                neighbor_x, neighbor_y = fixed_coordinates[neighbor]
                if abs(x - neighbor_x) + abs(y - neighbor_y) != 1:
                    raise ValueError("Fixed coordinates conflict with a connection")

    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
    pending_layouts = [dict(fixed_coordinates)]

    while pending_layouts:
        coordinates = pending_layouts.pop()
        if len(coordinates) == len(graph):
            return coordinates

        occupied = set(coordinates.values())
        next_pole = None
        next_positions = None

        for pole, neighbors in graph.items():
            if pole in coordinates:
                continue

            assigned_neighbors = [
                neighbor for neighbor in neighbors if neighbor in coordinates
            ]
            if not assigned_neighbors:
                continue

            possible_positions = None
            for neighbor in assigned_neighbors:
                x, y = coordinates[neighbor]
                neighbor_positions = {
                    (x + dx, y + dy) for dx, dy in directions
                }
                if possible_positions is None:
                    possible_positions = neighbor_positions
                else:
                    possible_positions &= neighbor_positions

            available_positions = possible_positions - occupied
            if not available_positions:
                next_pole = None
                break
            if next_positions is None or len(available_positions) < len(next_positions):
                next_pole = pole
                next_positions = available_positions

        if next_pole is not None and next_positions is not None:
            for position in sorted(next_positions, reverse=True):
                next_coordinates = coordinates.copy()
                next_coordinates[next_pole] = position
                pending_layouts.append(next_coordinates)

    raise ValueError("No valid pole layout matches the fixed coordinates")


def main() -> None:
    # Part 1
    file = read_input(current, Choice.REAL)
    graph = build_connection_graph(file.readlines())
    centers = find_graph_centers(graph)
    if centers:
        print(f"Center pole : {', '.join(map(str, centers))}")
    else:
        print("No center pole found.")

    # Part 2
    choice = Choice.REAL
    file = read_input(current, choice)
    graph = build_connection_graph(file.readlines())
    fixed_coordinates_test = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20),
    }
    fixed_coordinates_real = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }
    if choice == Choice.TEST:
        coordinates = find_pole_coordinates(graph, fixed_coordinates_test)
        print(f"Pole coordinates: {coordinates}")
    else:
        coordinates = find_pole_coordinates(graph, fixed_coordinates_real)
        print(f"Pole coordinates of pole 2026: {coordinates[2026]}")

if __name__ == "__main__":
    main()