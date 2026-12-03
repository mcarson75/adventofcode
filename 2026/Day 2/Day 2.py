program = [l.strip() for l in open("input.txt", "r", encoding="utf-8").readlines()][0]

waypoints = list("roygbv")

program_pos = [0, *[waypoints.index(i) for i in program]]

part1 = sum(
    [
        j - i if j - i > 0 else j - i + 6
        for i, j in zip(program_pos[:-1], program_pos[1:])
    ]
)

steps = {k: program.count(k) for k in waypoints if k in program}
part2 = 0
farthest_waypoints = [waypoints[0]] + waypoints[1:][::-1]
prev_waypoint = waypoints[0]
for waypoint in farthest_waypoints:
    if waypoint in steps:
        if waypoint == prev_waypoint:
            initial_step = len(waypoints)
        else:
            initial_step = (
                waypoints.index(waypoint) - waypoints.index(prev_waypoint)
            ) % len(waypoints)
        if steps[waypoint] > 0:
            part2 += initial_step + len(farthest_waypoints) * (steps[waypoint] - 1)
        prev_waypoint = waypoint


print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
