with open("2026/input1.txt") as f:
    l = [line.strip() for line in f]

def solve(rev):
    d = {}
    for x in l:
        d[int(x)] = d.get(int(x), 0) + 1
    cl = sorted(((val, key) for key, val in d.items()), reverse=rev)
    return cl[0][1] * cl[1][1] * cl[2][1]

print(f"Part 1: {solve(True)}")
print(f"Part 2: {solve(False)}")