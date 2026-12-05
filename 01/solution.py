from collections import defaultdict
from pathlib import Path

counts = defaultdict(int)

# Parse
for line in Path("01/input.txt").read_text().strip().split("\n"):
    digit = int(line)

    counts[digit] += 1

print(counts)

# Calc
max_three = []

min_three = []
for digit, count in counts.items():
    for i, (other_digit, other_count) in enumerate(max_three):
        if other_count < count:
            max_three.insert(i, (digit, count))
            max_three = max_three[:3]
            break
    else:
        if len(max_three) < 3:
            max_three.append((digit, count))

    for i, (other_digit, other_count) in enumerate(min_three):
        if other_count > count:
            min_three.insert(i, (digit, count))
            min_three = min_three[:3]
            break
    else:
        if len(min_three) < 3:
            min_three.append((digit, count))

print(max_three)
print(min_three)

print("max:", max_three[0][0] * max_three[1][0] * max_three[2][0])
print("min:", min_three[0][0] * min_three[1][0] * min_three[2][0])
