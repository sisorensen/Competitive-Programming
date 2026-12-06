from collections import deque

with open("2026/input6.txt") as f:
    l = [line.strip() for line in f]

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

def check(i, j, dists):
    known = {1: (47,30), 2:(29,59), 3:(56,35)}
    for k, value in known.items():
        if abs(i - value[0]) + abs(j - value[1]) != dists[k]:
            return False
    return True

def part2():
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
    q.append((2026, 0))
    dists = {2026: 0}
    while q:
        u, steps = q.popleft()
        for v in g[u]:
            if v not in dists:
                dists[v] = steps + 1
                q.append((v, steps + 1))

    for i in range(100):
        for j in range(100):
            if check(i, j, dists):
                return f"{i},{j}"
    return 0
print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")