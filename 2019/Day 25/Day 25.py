import intcode

code = [
    int(n)
    for l in open("input.txt", "r", encoding="utf-8").readlines()
    for n in l.strip().split(",")
]

code += [0] * 3000

vm = intcode.computer(code)
vm.run()


# space law space brochure
# astrolabe
# antenna
# weather machine
