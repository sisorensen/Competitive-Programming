with open("2026/input4.txt") as f:
    l = [line.strip() for line in f]

def solve(s):
    for k in range(1, len(s)):
        if check(s, k):
            return k
    return len(s)

def check(s, k):
    for i in range(k):
        vis = set()
        for j in range(i, len(s), k):
            if s[j] != "?":
                vis.add(s[j])
                if len(vis) > 1:
                    return False
    return True

def part1():
    return sum(solve(s) for s in l)

def part2():
    return solve("".join(l))

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")