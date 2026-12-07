from collections import defaultdict
from pathlib import Path

input = Path("06/input.txt").read_text().strip()

# Part 1
connections: dict[str, set[str]] = defaultdict(set)

for line in input.splitlines():
    index = line.find("-")

    base = line[:index]

    for other in line[index + 1 :].split(","):
        connections[base].add(other)
        connections[other].add(base)

total_poles = len(connections)
expected_depth = int(total_poles**0.5 // 2 + 1)
assert total_poles % 2 == 1, "there goes my assumption"
print(f"{total_poles=}, {expected_depth=}")

# Arbitrarily select one of the four corners as starting point
current_pole = next(
    pole for pole, other_poles in connections.items() if len(other_poles) == 2
)
current_depth = 1

previous_poles = {current_pole}

while current_depth < expected_depth:
    connected_poles = connections[current_pole]

    connected_poles = connected_poles.difference(previous_poles)
    previous_poles = previous_poles.union(connected_poles)

    assert len(connected_poles) == 2, f"{connected_poles=} was not length 2"

    left_connections, down_connections = [connections[i] for i in connected_poles]
    left_connections.remove(current_pole)
    down_connections.remove(current_pole)

    intersection = left_connections.intersection(down_connections)
    assert len(intersection) == 1, "ass"

    current_pole = next(i for i in intersection)
    current_depth += 1

print(f"Part 1: {current_pole=}")

# Part 2
