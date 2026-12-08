with open("2026/input8.txt") as f:
    l = [line.strip() for line in f]

def part1():
    cl = [c for c in l[0].split()[-1]]
    starti = int(l[1].split()[-1]) - 1
    length = int(l[2].split()[-1])
    for i in range(1000):
        if len(cl) >= starti + length:
            break
        cl += [c for c in cl[i:i+i+1][::-1]]
    return "".join(cl[starti:starti+length])

def part2():
    return ""

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")