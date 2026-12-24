from pathlib import Path
import sys
import os

current = os.path.dirname(os.path.realpath(__file__))
parent_dir = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(parent_dir))
from helper import *

# Part 1
file = read_input(current, Choice.REAL)
lines = file.readlines()
for i, line in enumerate(lines):
    lines[i] = line.strip()

def find_minimal_repeating_pattern(barcode: str) -> tuple[str, int]:
    if not barcode:
        return "", 0

    for pattern_length in range(1, len(barcode) + 1):
        pattern_chars: list[str | None] = [None] * pattern_length
        is_compatible = True

        for index, character in enumerate(barcode):
            if character == "?":
                continue

            pattern_index = index % pattern_length
            known_character = pattern_chars[pattern_index]
            if known_character is not None and known_character != character:
                is_compatible = False
                break
            pattern_chars[pattern_index] = character

        if is_compatible:
            pattern = "".join(
                character if character is not None else "?"
                for character in pattern_chars
            )
            repetitions = (len(barcode) + pattern_length - 1) // pattern_length
            return pattern, repetitions

    raise ValueError("No repeating pattern found")

instructions_cost = 0
for barcode in lines:
    pattern, repetitions = find_minimal_repeating_pattern(barcode)
    instructions_cost += len(pattern)
    # print(f"{barcode}: pattern={pattern!r}, répétitions={repetitions}")
print(f"Total instructions cost: {instructions_cost}")

# Part 2
barcode = "".join(lines)
pattern, repetitions = find_minimal_repeating_pattern(barcode)
total_instructions_cost = len(pattern)
print(f"Total instructions cost for the entire barcode: {total_instructions_cost}")