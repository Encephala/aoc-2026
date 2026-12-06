import itertools
from pathlib import Path

forest = []

for line in Path("03/input.txt").read_text().strip().splitlines():
    forest.append(list(line))

# assumes square
size = len(forest)

# Part 1
total_squares = 0
for i, j in itertools.product(range(size), range(size)):
    if forest[i][j] != "#":
        continue

    max_distance = min(size - i, size - j)

    for distance in range(1, max_distance):
        if forest[i + distance][j] != "#":
            continue

        if forest[i][j + distance] != "#":
            continue

        if forest[i + distance][j + distance] != "#":
            continue

        total_squares += 1

print(f"Part 1: {total_squares=}")


# Part 2
def positions_to_check(
    i: int, j: int, direction: tuple[int, int]
) -> list[tuple[int, int]]:
    result = []

    result.append((i, j))
    result.append((i + direction[0], j + direction[1]))
    result.append((i + direction[0] + direction[1], j - direction[0] + direction[1]))
    result.append((i + direction[1], j - direction[0]))

    return result


def is_within_bounds(size: int, i: int, j: int, direction: tuple[int, int]) -> bool:
    for y_check, x_check in positions_to_check(i, j, direction):
        if y_check < 0 or y_check >= size:
            return False
        if x_check < 0 or x_check >= size:
            return False

    return True


def all_directions(size: int, i: int, j: int) -> list[tuple[int, int]]:
    result = []

    # every variation up to there
    for x_offset in range(size - j):
        for y_offset in range(size - i):
            if y_offset == 0 and x_offset == 0:
                continue

            if is_within_bounds(size, i, j, (y_offset, x_offset)):
                result.append((y_offset, x_offset))

            if y_offset == x_offset:
                continue

            if is_within_bounds(size, i, j, (x_offset, y_offset)):
                result.append((x_offset, y_offset))

    return result


def makes_square(
    forest: list[list[int]], i: int, j: int, direction: tuple[int, int]
) -> bool:
    for y_pos, x_pos in positions_to_check(i, j, direction):
        if forest[y_pos][x_pos] != "#":
            return False

    return True


def contains_square(
    found: list[list[tuple[int, int]]], new_square: list[tuple[int, int]]
) -> bool:
    for other_square in found:
        if all(pos in other_square for pos in new_square):
            return True

    return False


found_squares = []
for i, j in itertools.product(range(size), range(size)):
    for direction in all_directions(size, i, j):
        if makes_square(forest, i, j, direction) and not contains_square(
            found_squares, positions_to_check(i, j, direction)
        ):
            found_squares.append(positions_to_check(i, j, direction))

print(f"Part 2: {len(found_squares)=}")
