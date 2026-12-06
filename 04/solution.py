from pathlib import Path

# Part 1
lines = Path("04/input.txt").read_text().strip().splitlines()


def minimum_instructions(line: str) -> int:
    for length_instructions in range(1, len(line) + 1):
        instructions_per_index: dict[int, set[str]] = {}

        for offset in range(length_instructions):
            instructions_per_index[offset] = set(line[offset::length_instructions])

            instructions_per_index[offset].discard("?")

        if all(len(items) <= 1 for items in instructions_per_index.values()):
            return length_instructions

    raise ValueError("my algorithm is broken")


total_instructions = sum([minimum_instructions(line) for line in lines])
print(f"Part 1: {total_instructions=}")

# Part 2

lines = Path("04/input.txt").read_text().strip().splitlines()
barcode = "".join(lines)

print(f"Part 2: {minimum_instructions(barcode)}")
