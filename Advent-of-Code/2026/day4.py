with open("2026/input4.txt") as f:
    l = [line.strip() for line in f]
pos  = "roygbv"

def val(cs, s):
    if not cs:
        return 0
    ci = 0
    for i in range(len(s)):
        if ci == len(cs):
            ci = 0
        if s[i] != cs[ci] and s[i] != "?":
            return 0
        ci += 1
    return 1

def rec(subs, ind, s):
    if val(subs, s):
        return 0
    if ind == len(s):
        return float("inf")
    res = float("inf")
    for c in pos:
        news = subs + c
        if len(news) - 1 == ind and (news[-1] != s[ind] and s[ind] != "?"):
            continue
        res = min(res, 1 + rec(news, ind + 1, s))             
    return res

def part1():
    ops = 0
    count = 0
    for s in l:
        print(count, ops)
        ops += rec("", 0, s)
        count += 1
    return ops

def part2():
    s = "".join(l)
    ops = rec("", 0, s)
    return ops

print(f"Part 1: {part1()}")
# print(f"Part 2: {part2()}")