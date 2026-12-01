with open("2026/input1.txt") as f:
    l = [line.strip() for line in f]

def part1():
    d = {}
    for x in l:
        if x in d:
            d[x] += 1
        else:
            d[x] = 1
    cl = sorted((val, key) for key, val in d.items())
    return int(cl[-1][1]) * int(cl[-2][1]) * int(cl[-3][1])

def part2():
    d = {}
    for x in l:
        if x in d:
            d[x] += 1
        else:
            d[x] = 1
    cl = sorted((val, key) for key, val in d.items())
    return int(cl[0][1]) * int(cl[1][1]) * int(cl[2][1])

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")