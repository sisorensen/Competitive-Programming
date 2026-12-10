from z3 import Int, Solver, sat, Abs, Real

with open("2026/input7.txt") as f:
    l = [line.strip() for line in f]
    
def part1():
    word = "SHOVEL"
    d = {}
    while True:
        for line in l:
            cl = line.split()
            if cl[0] in d:
                continue
            curr = cl[0]
            if len(cl) == 6:
                if cl[3] in d and cl[5] in d:
                    x, y = (d[cl[3]][0] + d[cl[5]][0]) // 2, (d[cl[3]][1] + d[cl[5]][1]) // 2
                    d[curr] = (x, y)
            elif len(cl) == 5:
                x, y =  [int(num) for num in cl[2].split(",")]
                if cl[-1] in d:
                    d[curr] = (d[cl[-1]][0] + x, d[cl[-1]][1] + y)
            else:
                x, y =  [int(num) for num in cl[3].split(",")]
                d[curr] = (x, y)
        if word in d:
            return f"{d[word][0]},{d[word][1]}"

def part2():
    goal = "X"
    x = {}
    y = {}

    s_x = Solver()
    s_y = Solver()

    for line in l:
        cl = line.split()
        if len(cl) == 5:
            currx, curry = [int(num) for num in cl[2].split(",")]
            if cl[0] not in x:
                x[cl[0]] = Real(cl[0])
            if cl[4] not in x:
                x[cl[4]] = Real(cl[4])
            if cl[0] not in y:
                y[cl[0]] = Real(cl[0])
            if cl[4] not in y:
                y[cl[4]] = Real(cl[4])
            s_x.add(x[cl[0]] == x[cl[4]] + currx)
            s_y.add(y[cl[0]] == y[cl[4]] + curry)

        elif len(cl) == 6:
            if cl[0] not in x:
                x[cl[0]] = Real(cl[0])
            if cl[3] not in x:
                x[cl[3]] = Real(cl[3])
            if cl[5] not in x:
                x[cl[5]] = Real(cl[5])
            if cl[0] not in y:
                y[cl[0]] = Real(cl[0])
            if cl[3] not in y:
                y[cl[3]] = Real(cl[3])
            if cl[5] not in y:
                y[cl[5]] = Real(cl[5])
            s_x.add(2 * x[cl[0]] == x[cl[3]] + x[cl[5]])
            s_y.add(2 * y[cl[0]] == y[cl[3]] + y[cl[5]])
            
        else:
            currx, curry = [int(num) for num in cl[3].split(",")]
            if cl[0] not in x:
                x[cl[0]] = Real(cl[0])
            if cl[0] not in y:
                y[cl[0]] = Real(cl[0])
            s_x.add(x[cl[0]] == currx)
            s_y.add(y[cl[0]] == curry)

    resx = 0
    resy = 0 
    if s_x.check() == sat:
        m = s_x.model()
        resx = m.eval(x[goal], model_completion=True)
    if s_y.check() == sat:
        m = s_y.model()
        resy = m.eval(y[goal], model_completion=True)
    return f"{resx},{resy}"

print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")