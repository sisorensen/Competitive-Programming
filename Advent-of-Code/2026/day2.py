with open("2026/input2.txt") as f:
    l = [line.strip() for line in f]
s = l[0]

def part1():
    d = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
    res = 0
    curr = "r"
    for c in s:
        if d[c] > d[curr]:
            res += d[c] - d[curr]
        else:
            res += 6 - d[curr] + d[c]
        curr = c
    return res

def part2():
    res = len(s) * 6 - 5
    return res

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")