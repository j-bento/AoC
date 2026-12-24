from pathlib import Path
import sys
import os
from itertools import combinations

current = os.path.dirname(os.path.realpath(__file__))
parent_dir = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(parent_dir))
from helper import *

# Part 1
file = read_input(current, Choice.REAL)
lines = file.readlines()
for i, line in enumerate(lines):
    lines[i] = line.strip()

def find_squares_p1(matrix: list[str], row: int, col: int) -> int:
    if matrix[row][col] == ".":
        return 0
    idx = 1
    foundSquares = 0
    while row + idx < len(matrix) and col + idx < len(matrix[0]):
        if matrix[row + idx][col] == "#" and matrix[row][col + idx] == "#" and matrix[row + idx][col + idx] == "#":
            foundSquares += 1
        idx += 1
    return foundSquares

total_squares = 0
for row in range(len(lines)):
    for col in range(len(lines[0])):
        total_squares += find_squares_p1(lines, row, col)

print(f"Total squares found (part 1): {total_squares}")

# Part 2

def build_trees_locations_list(matrix: list[str]) -> list[tuple[int, int]]:
    trees_locations = []
    for row in range(len(matrix)):
        for col in range(len(matrix[0])):
            if matrix[row][col] == "#":
                trees_locations.append((row, col))
    return trees_locations


def find_squares_p2(trees_locations: list[tuple[int, int]]) -> int:
    trees = set(trees_locations)
    diagonal_pairs = 0

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1
        sum_x = x1 + x2
        sum_y = y1 + y2

        # The other two corners must have integer coordinates.
        if (sum_x - dy) % 2 or (sum_y + dx) % 2:
            continue

        corner1 = ((sum_x - dy) // 2, (sum_y + dx) // 2)
        corner2 = ((sum_x + dy) // 2, (sum_y - dx) // 2)
        if corner1 in trees and corner2 in trees:
            diagonal_pairs += 1

    # Every square is found once for each of its two diagonals.
    return diagonal_pairs // 2


trees_locations = build_trees_locations_list(lines)
print(f"Total squares found (part 2): {find_squares_p2(trees_locations)}")
