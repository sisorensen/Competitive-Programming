from collections import deque

with open("2026/input10.txt") as f:
    l = [line.strip() for line in f]

def solve(cl):
    starts = []
    for i in range(len(cl)):
        for j in range(len(cl[0])):
            if cl[i][j] == "S":
                starts.append((i,j))
    res = 0
    for i,j in starts:
        q = deque()
        q.append((i, j, 0))
        vis = {(i, j)}
        moves = [(1,0), (0,1), (-1,0), (0,-1)]
        done = False
        while q:
            if done:
                break
            ci, cj, steps = q.popleft()
            for ni, nj in moves:
                nexti, nextj = ci + ni, cj + nj
                if cl[nexti][nextj] != "#" and (nexti, nextj) not in vis:
                    if cl[nexti][nextj] == "@":
                        steps += 1
                        res += steps
                        done = True
                        break
                    vis.add((nexti, nextj))
                    q.append((nexti, nextj, steps + 1))
    return res

def part1():
    regions = []
    curr = []
    for line in l:
        if not line:
            regions.append(curr)
            curr = []
        else:
            curr.append([c for c in line])
    regions.append(curr)
    res = 1
    for r in regions:
        regres = solve(r)
        res *= regres
    return res

def part2():
    return ""

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")