with open("2026/input4.txt") as f:
    l = [line.strip() for line in f]

def solve(l):
    ops = 0
    for s in l:
        best = len(s)
        for k in range(1, len(s)):
            if check(s, k):
                best = k
                break
        ops += best
    return ops

def check(s, n):
    for i in range(n):
        ci = i
        vis = set()
        while ci < len(s):
            if s[ci] != "?":
                vis.add(s[ci])
                if len(vis) > 1:
                    return False
            ci += n
    return True

def part1():
    ops = solve(l)
    return ops

def part2():
    newl = ["".join(l)]
    ops = solve(newl)
    return ops

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")