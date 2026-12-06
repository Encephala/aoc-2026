from pathlib import Path


def distance_for(current_position: str, next_waypoint: str) -> int:
    waypoints = list("roygbv")

    start_distance = waypoints.index(current_position)
    end_distance = (waypoints * 2).index(next_waypoint, start_distance + 1)

    return end_distance - start_distance

def calculate_distance(program: str) -> int:
    total_distance = 0
    current_position = "r"
    for next_waypoint in program:
        total_distance += distance_for(current_position, next_waypoint)
        current_position = next_waypoint

    return total_distance

# Part 1
program = Path("02/input.txt").read_text().strip()
print(f"Part 1: {calculate_distance(program)}")

# Part 2
program = Path("02/input.txt").read_text().strip()

optimal_program = ""
current_position = "r"
while len(program) > 0:
    distances = [(i, distance_for(current_position, i)) for i in program]

    best_next_waypoint = max(distances, key=lambda pair: pair[1])[0]

    optimal_program += best_next_waypoint

    index_waypoint = program.find(best_next_waypoint)
    program = program[:index_waypoint] + program[index_waypoint + 1:]

print(f"Part 2: {optimal_program=}")
print(f"Part 2: {calculate_distance(optimal_program)=}")
