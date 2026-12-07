import itertools
import sys
from dataclasses import dataclass
from pathlib import Path

input = Path("05/input.txt").read_text().strip().splitlines()[0]


# Part 1
print("Part 1")


@dataclass(frozen=True)
class Instruction:
    instruction: str

    def apply(self, display: str) -> str:
        match self.instruction[1:-1]:
            case "oct":
                # [2:] to cut off "0o"
                return str(oct(int(display))[2:])

            case "bksp":
                if len(display) == 1:
                    return "0"
                return display[:-1]

            case instruction if len(instruction) == 4 and instruction[1:3] == "->":
                first = instruction[0]
                last = instruction[3]

                return display.replace(first, last)

            case instruction if len(instruction) == 2 and instruction[0] == "/":
                return str(int(display) // int(instruction[1]))

            case instruction if len(instruction) == 2 and instruction[0] == "*":
                return str(int(display) * int(instruction[1]))

            case instruction if len(instruction) == 1:
                if display == "0":
                    return instruction

                return display + instruction

            case other:
                raise ValueError(f"Invalid instruction: {other}")


instructions = [Instruction(i) for i in input.split(" ")]

possible_outcomes: set[str] = set()

# 1 instruction
for instruction in instructions:
    display = "0"

    possible_outcomes.add(instruction.apply(display))

# 2 instructions
for combination in itertools.product(instructions, repeat=2):
    display = "0"

    for i in combination:
        display = i.apply(display)

    possible_outcomes.add(display)

# 3 instructions
for combination in itertools.product(instructions, repeat=3):
    display = "0"

    for i in combination:
        display = i.apply(display)

    possible_outcomes.add(display)

print(sum(int(i) for i in possible_outcomes))

# Part 2
print("\nPart 2")
all_outcomes: set[str] = set()

sys.setrecursionlimit(10_000)


def search(
    instructions: list[Instruction],
    instruction_history: list[Instruction],
    display_history: set[str],
    display: str,
):
    for instruction in instructions:
        new_display = instruction.apply(display)

        # Then we've reached the end
        if len(new_display) > 4:
            continue

        # We're going in circles, no need to search further
        if new_display in display_history:
            continue

        display_history.add(new_display)

        search(
            instructions,
            instruction_history + [instruction],
            display_history,
            new_display,
        )


search(instructions, [], all_outcomes, "0")
print(sorted(int(i) for i in all_outcomes))
print(sum(int(i) for i in all_outcomes))
