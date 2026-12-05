import numpy as np

grid = np.array(
    [list(l.rstrip()) for l in open("input.txt", "r", encoding="utf-8").readlines()]
)

trees = set(complex(x + y * 1j) for (y, x) in np.argwhere(grid == "#"))

manh = lambda a, b: abs(a.real - b.real) + abs(a.imag - b.imag)

max_x = int(max([i.real for i in trees]))
part1 = part2 = 0
for ul_tree in trees:
    ll_trees = {
        t
        for t in trees
        if t.real >= ul_tree.real
        and t.imag > ul_tree.imag
        and manh(ul_tree, t) <= max_x - ul_tree.real
    }
    for ll_tree in ll_trees:
        a = ll_tree.real - ul_tree.real
        b = ll_tree.imag - ul_tree.imag
        if all(t + b - a * 1j in trees for t in {ul_tree, ll_tree}):
            if a == 0:
                part1 += 1
            part2 += 1

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
