lines = [
    l.strip().split("-") for l in open("input.txt", "r", encoding="utf-8").readlines()
]
ID = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

lights = dict()
for line in lines:
    left = int(line[0])
    if not left in lights:
        lights[left] = set()
    for right in [int(i) for i in line[1].split(",")]:
        if not right in lights:
            lights[right] = set()
        lights[left].add(right)
        lights[right].add(left)

corners = {l for l in lights if len(lights[l]) == 2}
edges = {l for l in lights if len(lights[l]) == 3}

others = {l for l in lights if l not in corners and l not in edges}

corner1 = list(corners)[0]
x = y = 0
grid = {(x, y): corner1}
previous = corner1
seen = {previous}
edge = 0
while not all(c in grid.values() for c in corners | edges):
    if edge == 0:
        x += 1
    elif edge == 1:
        y += 1
    elif edge == 2:
        x -= 1
    elif edge == 3:
        y -= 1
    connector = [l for l in lights[previous] if l not in seen and l in corners | edges][
        0
    ]
    seen.add(connector)
    if connector in corners:
        edge += 1
    grid[(x, y)] = connector
    previous = connector

seen = set()
x = y = 1
max_x = max([x[0] for x in grid])
max_y = max([x[1] for x in grid])

while len(others - seen) > 0:
    surrounding = {
        grid[s] for s in {(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)} if s in grid
    }

    connector = [
        l for l in lights if surrounding.issubset(lights[l]) and l in others - seen
    ][0]
    grid[(x, y)] = connector
    seen.add(connector)
    x += 1
    if x == max_x:
        x = 1
        y += 1

part1 = grid[(max_x // 2, max_y // 2)]

lights = {v: k for k, v in grid.items()}
if abs(lights[2][0] - lights[1][0]) != abs(ID[2][0] - ID[1][0]):
    lights = {k: (v[1], v[0]) for k, v in lights.items()}
if lights[2][0] - lights[1][0] == ID[1][0] - ID[2][0]:
    lights = {k: (max_x - v[0], v[1]) for k, v in lights.items()}
if lights[2][1] - lights[1][1] == ID[1][1] - ID[2][1]:
    lights = {k: (v[0], max_y - v[1]) for k, v in lights.items()}
lights = {
    k: (v[0] + ID[1][0] - lights[1][0], v[1] + ID[1][1] - lights[1][1])
    for k, v in lights.items()
}

part2 = f"{lights[2026][0]},{lights[2026][1]}"

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
