from pathlib import Path
import sys
import os
from collections import Counter

current = os.path.dirname(os.path.realpath(__file__))
parent_dir = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(parent_dir))
from helper import *

# Part 1
base_pattern = "roygbv"
waypoints_map = { "r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5}
starting_waypoint = "r"
file = read_input(current, Choice.REAL)
travel_distance = 0
input = file.read().strip()

for i, char in enumerate(input):
    step_distance = waypoints_map[char] - waypoints_map[starting_waypoint]
    if step_distance <= 0:
        step_distance += len(base_pattern)
    travel_distance += step_distance
    starting_waypoint = char

print(f"Total travel distance: {travel_distance}")

# Part 2
starting_waypoint = "r"
best_candidate = "r"
best_distance = 0
travel_distance = 0
file = read_input(current, Choice.REAL)
input = file.read().strip()
counter = Counter(input)

while len(counter) > 0:
    best_distance = 0
    for candidate in counter.keys():
        if candidate == starting_waypoint:
            best_candidate = candidate
            best_distance = 6
        else :
            if waypoints_map[candidate] - waypoints_map[starting_waypoint] < 0:
                step_distance = len(base_pattern) - (waypoints_map[starting_waypoint] - waypoints_map[candidate])
            else:
                step_distance = waypoints_map[candidate] - waypoints_map[starting_waypoint]
            if step_distance > best_distance:
                best_candidate = candidate
                best_distance = step_distance

    starting_waypoint = best_candidate
    travel_distance += best_distance
    
    counter[best_candidate] -= 1
    if counter[best_candidate] == 0:
        del counter[best_candidate]

print(f"Total travel distance: {travel_distance}")