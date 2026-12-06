buttons = set(
    b[1:-1]
    for l in open("input.txt", "r", encoding="utf-8").readlines()
    for b in l.strip().split()
)


def do_op(num, button):
    if button[0] == "*":
        return num * int(button[1:])
    elif button[0] == "/":
        return num // int(button[1:])
    elif button[1:3] == "->":
        return int(str(num).replace(button[0], button[3]))
    elif button == "oct":
        return int(str(oct(num))[2:])
    elif button == "bksp":
        return num // 10
    else:
        return num * 10 + int(button)


numbers = {0}
for _ in range(3):
    new_numbers = set(do_op(num, b) for b in buttons for num in numbers)
    numbers |= new_numbers

part1 = sum(numbers)

numbers = set()
q = {0}

while len(q) > 0:
    new_numbers = set(
        do_op(num, b) for b in buttons for num in q if do_op(num, b) < 10000
    )
    q = new_numbers - numbers
    numbers |= new_numbers

part2 = sum(numbers)

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
