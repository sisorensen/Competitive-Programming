with open("2026/input3.txt") as f:
    l = [line.strip() for line in f]
# l = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
# l = ["######", "######", "######", "######","######", "######"]
def sdist(x1, y1, x2, y2):
    return (x2 - x1)**2 + (y2 - y1)**2 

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

def part2():
    hashes = []
    for i in range(len(l)):
        for j in range(len(l[0])):
            if l[i][j] == "#":
                hashes.append((i, j))
    res = 0
    hl = len(hashes)
    for i in range(hl):
        for j in range(i+1, hl):
            res += check(hashes[i], hashes[j])
    return res

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")