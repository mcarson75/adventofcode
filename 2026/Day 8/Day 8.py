from math import isqrt

pwd = {
    k: v
    for line in open("input.txt", encoding="utf-8")
    if line.strip()
    for k, v in [line.strip().split(": ")]
}

OFFSET = 100000000000000

seed = pwd["Seed"]
start = int(pwd["Password start"])
length = int(pwd["Password length"])


def f(y):
    x = y - len(seed)
    k = (isqrt(8 * x + 1) - 1) // 2
    return k * (k + 5) // 2 - x


g = lambda y: y if y < len(seed) else g(f(y))
get_string = lambda s, l: "".join(seed[g(y)] for y in range(s - 1, s + l - 1))

part1 = get_string(start, length)
part2 = get_string(start + OFFSET, length)

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
