from math import prod

lines = [int(l.strip()) for l in open("input.txt", "r", encoding="utf-8").readlines()]

ids = {k: lines.count(k) for k in list(lines)}
sorted_ids = sorted(ids, key=ids.get)

part1 = prod(sorted_ids[-3:])
part2 = prod(sorted_ids[:3])

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
