from collections import deque

with open("2026/input6.txt") as f:
    l = [line.strip() for line in f]
# l = ["7-8",
# "6-9,8",
# "1-4,6",
# "5-7,6,2",
# "9-2,4",
# "3-1",
# "8-3"]
def part1():
    g = {}
    for line in l:
        u,vl = line.split("-")
        vl = [int(x) for x in vl.split(",")]
        u = int(u)
        if u not in g:
            g[u] = set()
        for v in vl:
            if v not in g:
                g[v] = set()
            g[u].add(v)
            g[v].add(u)
    q = deque()
    vis = set()
    for key, val in g.items():
        if len(val) <= 2:
            vis.add(key)
            q.append(key)
    while q:
        u = q.popleft()
        if not q:
            return u
        for v in g[u]:
            g[v].remove(u)
            if len(g[v]) <= 2 and v not in vis:
                vis.add(v)
                q.append(v)
            g[u] = set()
    return 0

def part2():
    
    return ""

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")