from collections import deque

with open("2026/input10.txt") as f:
    l = [line.strip() for line in f]
# l = ["#########################",
# "#@..#...#@....#.#@......#",
# "#.#.#.#.#.#####.#.#.#####",
# "#.#...#.#.#.....#.#.....#",
# "#.#######.#.###.#.#####.#",
# "#...#...#.#...#.#.#...#.#",
# "#.#.#.###.###.#.#.###.#.#",
# "#.#....S#.....#S#...#..S#", "#########################"]

def solve(cl):
    starts = []
    for i in range(len(cl)):
        for j in range(len(cl[0])):
            if cl[i][j] == "@":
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
                    if cl[nexti][nextj] == "S":
                        steps += 1
                        res += steps
                        done = True
                        break
                    vis.add((nexti, nextj))
                    q.append((nexti, nextj, steps + 1))
    return res

def checkdone(posl, cl):
    for i,j in posl:
        if cl[i][j] != "S":
            return False
    return True

def solve2(cl):
    # This is good so far, but I probably need to also look at distance - much faster search. I could consider that the dist step before must be higher (or equal to) to consider? PQ?
    starts = []
    for i in range(len(cl)):
        for j in range(len(cl[0])):
            if cl[i][j] == "@":
                starts.append((i,j))
    start = tuple([(i, j) for i,j in starts])
    vis = {start}
    q = deque()
    q.append((start, 0))
    moves = [(1,0), (0,1), (-1,0), (0,-1)]
    while q:
        posl, steps = q.popleft()
        if checkdone(posl, cl):
            return steps
        for ni, nj in moves:
            newl = list(posl)
            for i in range(len(newl)):
                if cl[newl[i][0] + ni][newl[i][1] + nj] != "#":
                    newl[i] = (newl[i][0] + ni, newl[i][1] + nj) 
            tup = tuple(newl)
            if tup not in vis:
                vis.add((tup))
                q.append((tup, steps + 1))
    return 0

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
        regres = solve2(r)
        # First: 29
        print(regres)
        res *= regres
    return res

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")