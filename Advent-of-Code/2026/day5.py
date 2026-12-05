import sys
sys.setrecursionlimit(10**5)

with open("2026/input5.txt") as f:
    l = [line.strip() for line in f]

buttons = ["".join([c for c in x if c not in "[]"]) for x in l[0].split()]

def part1r(x, steps, pos, vis):
    pos.add(x)
    if (x, steps) in vis or steps == 0:
        return
    vis.add((x, steps))
    for s in buttons:
        if s[0] == "*":
            nx = x * int(s[1:])
        elif s[0] == "/":
            nx = x // int(s[1:])
        elif "->" in s:
            strx = [c for c in str(x)]
            for i in range(len(strx)):
                if strx[i] == s[0]:
                    strx[i] = s[-1]
            nx = int("".join(strx))
        elif s == "bksp":
            strx = str(x)[:-1]
            if not strx:
                strx = "0"
            nx = int(strx)
        elif s == "oct":
            nx = int(oct(x)[2:])
        else:
            nx = int(str(x) + s[0])
        part1r(nx, steps-1, pos, vis)

def part2r(x, vis):
    if x in vis:
        return
    if len(str(x)) > 4:
        return
    vis.add(x)
    for s in buttons:
        if s[0] == "*":
            nx = x * int(s[1:])
        elif s[0] == "/":
            nx = x // int(s[1:])
        elif "->" in s:
            strx = [c for c in str(x)]
            for i in range(len(strx)):
                if strx[i] == s[0]:
                    strx[i] = s[-1]
            nx = int("".join(strx))
        elif s == "bksp":
            strx = str(x)[:-1]
            if not strx:
                strx = "0"
            nx = int(strx)
        elif s == "oct":
            nx = int(oct(x)[2:])
        else:
            nx = int(str(x) + s[0])
        part2r(nx, vis)

def part1():
    pos = set()
    vis = set()
    part1r(0, 3, pos, vis)
    return sum([x for x in pos])

def part2():
    vis = set()
    part2r(0, vis)
    return sum([x for x in vis])

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")