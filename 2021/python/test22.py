# flake8: noqa

from python import *

aoc = AdventOfCode("2021", "22", "", new)


# @aoc.part(1)
def part1(items):
    positions = set()
    for line in items:
        t = line.split("=")
        instr, *pos = line.split("=")
        on = "on" in instr
        xx, yy, zz = [t.split(",")[0] for t in pos]
        x1, x2 = [int(v) for v in xx.split("..")]
        y1, y2 = [int(v) for v in yy.split("..")]
        z1, z2 = [int(v) for v in zz.split("..")]
        for x in range(max(x1, -50), min(x2, 50) + 1):
            for y in range(max(y1, -50), min(y2, 50) + 1):
                for z in range(max(z1, -50), min(z2, 50) + 1):
                    key = (x, y, z)
                    if on:
                        positions.add(key)
                    elif key in positions:
                        positions.remove(key)
    return len(positions)


@aoc.part(2)
def part2(items):
    steps = []
    X = []
    Y = []
    Z = []
    for line in items:
        t = line.split("=")
        instr, *pos = line.split("=")
        on = "on" in instr
        xx, yy, zz = [t.split(",")[0] for t in pos]
        x1, x2 = [int(v) for v in xx.split("..")]
        y1, y2 = [int(v) for v in yy.split("..")]
        z1, z2 = [int(v) for v in zz.split("..")]

        steps.append((on, x1, x2, y1, y2, z1, z2))
        X.append(x1)
        X.append(x2)
        Y.append(y1)
        Y.append(y2)
        Z.append(z1)
        Z.append(z2)
    X.sort()
    Y.sort()
    Z.sort()
    grid = {}
    for step in steps:
        x1 = X.index(step[1])
        x2 = X.index(step[2])
        y1 = Y.index(step[3])
        y2 = Y.index(step[4])
        z1 = Z.index(step[5])
        z2 = Z.index(step[6])
        for x in range(x1, x2):
            for y in range(y1, y2):
                for z in range(z1, z2):
                    grid[(x, y, z)] = step[0]

    ans = 0
    for x in range(len(X) - 1):
        for y in range(len(Y) - 1):
            for z in range(len(Z) - 1):
                if (x, y, z) not in grid:
                    continue
                if grid[(x, y, z)]:
                    ans += (X[x + 1] - X[x]) * (Y[y + 1] - Y[y]) * (Z[z + 1] - Z[z])

    return ans


if __name__ == "__main__":
    aoc.solve()
