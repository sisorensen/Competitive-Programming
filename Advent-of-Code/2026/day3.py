with open("2026/input3.txt") as f:
    l = [line.strip() for line in f]

def part1():
    res = 0
    for i in range(len(l)):
        for j in range(len(l[0])):
            for k in range(1, len(l)):
                if i+k < len(l) and j+k < len(l):
                    if l[i][j] == l[i][j+k] == l[i+k][j] == l[i+k][j+k] == "#":
                        res += 1 
    return res

def check(a, b):
    x1, y1 = a
    x2, y2 = b
    cx, cy = x2 - x1, y2 - y1
    if cy > 0:
        if 0 <= y1 - cx < len(l[0]) and 0 <= x1 + cy < len(l) and l[x1 + cy][y1 - cx] == "#":
            if 0 <= x2 + cy < len(l) and 0 <= y2 - cx < len(l[0]) and l[x2 + cy][y2 - cx] == "#":
                return 1, tuple(sorted([a, b, (x1 + cy, y1 - cx), (x2 + cy, y2 - cx)]))
    else:
        if 0 <= y1 - cx < len(l[0]) and 0 <= x1 + cy < len(l) and l[x1 + cy][y1 - cx] == "#":
            if 0 <= y2 - cx < len(l[0]) and 0 <= x2 + cy < len(l) and l[x2 + cy][y2 - cx] == "#":
                return 1, tuple(sorted([a, b, (x1 + cy, y1 - cx), (x2 + cy, y2 - cx)]))
    return 0, ()

def part2():
    pos = []
    for i in range(len(l)):
        for j in range(len(l[0])):
            if l[i][j] == "#":
                pos.append((i, j))
    res = set()
    hl = len(pos)
    for i in range(hl):
        for j in range(i+1, hl):
            ok, t = check(pos[i], pos[j])
            if ok:
                res.add(t)
    return len(res)

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")