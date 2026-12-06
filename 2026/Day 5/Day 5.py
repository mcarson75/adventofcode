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


def press_buttons(length=False):
    numbers = {0}
    q = {0}
    times = 0
    while q and (not length or (times := times + 1) <= length):
        q = (
            new_numbers := set(
                do_op(num, b)
                for b in buttons
                for num in numbers
                if do_op(num, b) < 10000
            )
        ) - numbers
        numbers |= new_numbers
    return sum(numbers)


print(f"Part 1: {press_buttons(3)}")
print(f"Part 2: {press_buttons()}")
