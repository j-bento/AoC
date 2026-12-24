from pathlib import Path
import sys
import os
from collections import Counter

current = os.path.dirname(os.path.realpath(__file__))
parent_dir = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(parent_dir))
from helper import *

# Part 1
file = read_input(current, Choice.REAL)
count = 0
lines = file.readlines()
for i, line in enumerate(lines):
    lines[i] = line.strip()
    val = int(lines[i])
    count += 1
counter = Counter(lines)

print(f"Three most common things products: {eval('*'.join([product for product, _ in counter.most_common(3)]))}")

# Part 2
print(f"Three least common things products: {eval('*'.join([product for product, _ in counter.most_common()[:-4:-1]]))}")
