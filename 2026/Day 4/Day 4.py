codes = [l.strip() for l in open("input.txt", "r", encoding="utf-8").readlines()]
f = open("output.txt", "w", encoding="utf-8")


def min_code(string):
    for length in range(max(len(set(string) - {"?"}), 1), len(string) + 1):
        if all(len(set(string[l::length]) - {"?"}) <= 1 for l in range(length)):
            return length


part1 = sum([min_code(code) for code in codes])
part2 = min_code("".join(codes))

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
