from z3 import Int, Solver, sat

with open("2026/input7.txt") as f:
    l = [line.strip() for line in f]

def part1():
    word = "SHOVEL"
    d = {}
    while True:
        for line in l:
            cl = line.split()
            if cl[0] in d:
                continue
            curr = cl[0]
            if len(cl) == 6:
                if cl[3] in d and cl[5] in d:
                    x, y = (d[cl[3]][0] + d[cl[5]][0]) // 2, (d[cl[3]][1] + d[cl[5]][1]) // 2
                    d[curr] = (x, y)
            elif len(cl) == 5:
                x, y =  [int(num) for num in cl[2].split(",")]
                if cl[-1] in d:
                    d[curr] = (d[cl[-1]][0] + x, d[cl[-1]][1] + y)
            else:
                x, y =  [int(num) for num in cl[3].split(",")]
                d[curr] = (x, y)
        if word in d:
            return d[word]

def part2():
    word = "X"
    return ""

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")