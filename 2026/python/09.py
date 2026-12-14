from collections import defaultdict
import heapq
import math
import copy

lines = open("../input/09").read().strip().split("\n")

lines1 = """...#..
......
F...F.
L..7..
......
...#..""".split("\n")

lines1 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""".split("\n")

lines1 = """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ""".split("\n")

DIRS = [(0, -1), (-1, 0), (0, 1), (1, 0)]
LEFT = 0
TOP = 1
RIGHT = 2
BOTTOM = 3
COST = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}
ASD = ["left", "top", "right", "bottom"]


def neighbours(grid, i, j):
    valid = {
        RIGHT: {"-", "7", "J"},
        LEFT: {"-", "L", "F"},
        BOTTOM: {"|", "L", "J"},
        TOP: {"|", "7", "F"},
    }
    ret = {}
    for k, (y, x) in enumerate(DIRS):
        ii, jj = i + y, j + x
        if not (0 <= ii < len(grid) and 0 <= jj < len(grid[0])):
            continue
        elif grid[ii][jj] == "#":
            continue
        elif grid[ii][jj] in valid[k] or grid[ii][jj] == ".":
            ret[k] = grid[ii][jj]
    l = [x for x in ret.values() if x != "."]
    if len(l) == 2:
        ret = {k: v for k, v in ret.items() if v != "."}

    return ret


def mapping(keys):
    if len(keys & set([RIGHT, BOTTOM])) == 2:
        return "F"
    elif len(keys & set([LEFT, BOTTOM])) == 2:
        return "7"
    elif len(keys & set([LEFT, TOP])) == 2:
        return "J"
    elif len(keys & set([RIGHT, TOP])) == 2:
        return "L"
    elif len(keys & set([RIGHT, LEFT])) == 2:
        return "-"
    elif len(keys & set([BOTTOM, TOP])) == 2:
        return "|"
    return None


def update_neighbours(grid, free, i, j):
    for y, x in DIRS:
        ii, jj = i + y, j + x
        if not (0 <= ii < len(grid) and 0 <= jj < len(grid[0])):
            continue
        free[(ii, jj)] = neighbours(grid, ii, jj)


def fill(grid, free, i, j):
    ns = free[(i, j)]
    if len(ns) != 2:
        return False
    keys = set(ns.keys())
    prev = grid[i][j]

    if c := mapping(keys):
        grid[i][j] = c

    update_neighbours(grid, free, i, j)

    # input()
    return grid[i][j] != prev


def fill_all(grid, free):
    changed = False
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            c = grid[i][j]
            if c == ".":
                changed = changed or fill(grid, free, i, j)
    return changed


def print_board(grid):
    ret = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            c = grid[i][j]
            if c in COST:
                c = COST[c]
                time = (j * 1000 + i + 1) * c
                ret += time
    return ret


grid = [list(x) for x in lines]
free = {}
for i in range(len(grid)):
    for j in range(len(grid[i])):
        free[(i, j)] = neighbours(grid, i, j)

changed = True
while changed:
    changed = fill_all(grid, free)


ans1 = print_board(grid)
#
# print(dot_count)
#


def pp(grid):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            print(grid[i][j], end="")
        print()


n_obs = sum(
    [1 for j in range(len(grid[0])) for i in range(len(grid)) if grid[i][j] == "#"]
)


def has_loop(free):
    i, j = 0, 0
    seen = set()
    stack = [(i, j)]
    while stack:
        i, j = stack.pop()

        seen.add((i, j))

        for k in free[(i, j)]:
            y, x = DIRS[k]
            ii, jj = i + y, j + x
            if (ii, jj) not in seen:
                stack.append((ii, jj))
    if len(seen) != len(free) - n_obs:
        print("seen", len(seen), "free", len(free) - n_obs)
        return True

    return False


def solve(grid, free, i, j):
    ns = free[(i, j)]
    n = len(ns)
    if n == 3:
        c = [k for k in ns if ns[k] != "."]
        if not c:
            return False
        assert len(c) == 1, c
        c = c[0]
        empty = [k for k in ns if ns[k] == "."]

        for k in empty:
            pair = set([c, k])
            p = mapping(pair)

            g = copy.deepcopy(grid)
            f = copy.deepcopy(free)

            g[i][j] = p

            update_neighbours(g, f, i, j)
            while fill_all(g, f):
                ...
            if has_loop(f):
                # add other
                other = list(set(empty) - {k})[0]
                grid[i][j] = mapping(set([other, c]))
                update_neighbours(grid, free, i, j)
                while fill_all(grid, free):
                    ...
                # print()
                # pp(g)
                # print(free[(0, 4)])
                # print(i, j)
                # print("cause_loop", p, "chosen", grid[i][j])
                # print()
                # pp(grid)
                # input()
                return True

        # input()
    return False


running = True
while running:
    pp(grid)
    dots = sum(
        [1 for j in range(len(grid[0])) for i in range(len(grid)) if grid[i][j] == "."]
    )
    print("dots", dots)
    running = False
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            c = grid[i][j]
            if c == ".":
                if solve(grid, free, i, j):
                    running = True
                    # print(i, j, grid[i][j])
                    # input()

    # input()

print(ans1)
ans2 = print_board(grid)
print(ans2)
# input()


exit()
# seen = set()
si, sj = 0, 1
pi, pj = 0, 0
d = free[(si, sj)]
del d[LEFT]
# stack = [(si, sj, pi, pj, dict())]
stack = [(0, si, sj, pi, pj, dict())]
n_obs = sum(
    [1 for j in range(len(grid[0])) for i in range(len(grid)) if grid[i][j] == "#"]
)
m = 0
# cache = set()
# g_score = defaultdict(lambda: math.inf)
# g_score[(si, sj, pi, pj)] = len(free)
while stack:
    # i, j, pi, pj, seen = stack.pop()
    f, i, j, pi, pj, seen = heapq.heappop(stack)

    seen[(i, j)] = (pi, pj)

    pm = m
    m = max(m, len(seen))
    if pm != m:
        print(len(seen), m, len(free), len(stack), n_obs)
    if len(seen) == len(free) - n_obs and (i, j) == (0, 0):
        break

    # order = []
    # for k in free[(i, j)]:
    #     y, x = DIRS[k]
    #     ii, jj = i + y, j + x
    #
    #     order.append((len(free[(ii, jj)]), k))
    #
    # indices = [v for _, v in sorted(order)]

    # for k in indices:
    for k in free[(i, j)]:
        y, x = DIRS[k]
        ii, jj = i + y, j + x
        # print(i, j, ii, jj, k, free[(i, j)], DIRS[k], seen)
        # input()

        # h = (40 - ii) ** 2 + (40 - jj) ** 2 - len(seen) ** 2
        # h = (len(free) - len(seen)) ** 2
        # h = len(free) - len(seen)

        # next_g = g_score[(i, j, pi, pj)] - 1
        # if next_g < g_score[(ii, jj, i, j)]:
        if (ii, jj) not in seen:
            # g_score[(ii, jj, i, j)] = next_g
            # f = next_g + h
            # f = h
            f = sum(
                1
                for k in free[(ii, jj)]
                if (ii + DIRS[k][0], jj + DIRS[k][1]) not in seen
                and (ii + DIRS[k][0], jj + DIRS[k][1]) != (0, 0)
            )
            f += 40 + 40 - ii - jj

            heapq.heappush(stack, (f, ii, jj, i, j, dict(seen)))

            # if (ii, jj) not in seen:
            # stack.append((ii, jj, i, j, dict(seen)))


# for i in range(len(grid)):
#     for j in range(len(grid[i])):
#         print(grid[i][j], end="")
#     print()

# for k, v in free.items():
#     print(k, v)

# for k, v in sorted(seen.items()):
#     print(k, ":", v)
#
# pi, pj = 0, 0
# ii, jj = seen[(pi, pj)]
# while (ii, jj) != (0, 0):
#     ii, jj = seen[(pi, pj)]
#     for i in range(len(grid)):
#         for j in range(len(grid[i])):
#             if (ii, jj) == (i, j):
#                 print("X", end="")
#             else:
#                 print(grid[i][j], end="")
#         print()
#     pi, pj = ii, jj
#     input()
#
#
# exit()

pi, pj = 0, 0
i, j = seen[(pi, pj)]
n = sum([1 for j in range(len(grid[0])) for i in range(len(grid)) if grid[i][j] == "."])
while (i, j) != (0, 0):
    i, j = seen[(pi, pj)]
    ni, nj = seen[(i, j)]

    print(pi, pj, "->", i, j, "->", ni, nj)
    if grid[i][j] != ".":
        pi, pj = i, j
        continue
    a = (pi - i, pj - j)
    b = (ni - i, nj - j)
    prv = DIRS.index(a)
    nxt = DIRS.index(b)
    print(a, b, ASD[prv], ASD[nxt])

    if m := mapping(set([prv, nxt])):
        if grid[i][j] == ".":
            grid[i][j] = m
    print(i, j, "n", ni, nj, "p", pi, pj, "prv", prv, "nxt", nxt, m)
    pi, pj = i, j
    # input()

for i in range(len(grid)):
    for j in range(len(grid[i])):
        print(grid[i][j], end="")
    print()

ans2 = print_board(grid)
print(ans2)

exit()
for i, j, ii, jj in seen:
    if grid[i][j]:
        pass

for i in range(len(grid)):
    for j in range(len(grid[i])):
        print(grid[i][j], end="")
    print()

exit()

dot_count = 0
paths = defaultdict(list)
# grid = [list(x) for x in lines]
for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == ".":
            dot_count += 1
        if grid[i][j] == "#":
            continue
        c = grid[i][j]

        if c == "7":
            paths[(i, j)].extend([(i, j - 1), (i + 1, j)])
        elif c == "J":
            paths[(i, j)].extend([(i, j - 1), (i - 1, j)])
        elif c == "L":
            paths[(i, j)].extend([(i, j + 1), (i - 1, j)])
        elif c == "F":
            paths[(i, j)].extend([(i, j + 1), (i + 1, j)])
        else:
            for x, y in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                ii, jj = i + y, j + x
                if not (0 <= ii < len(grid) and 0 <= jj < len(grid[0])):
                    continue
                cc = grid[ii][jj]
                if cc == ".":
                    paths[(i, j)].append((ii, jj))
                elif cc == "L" and (x == -1 or y == 1):
                    paths[(i, j)].append((ii, jj))
                elif cc == "F" and (x == -1 or y == -1):
                    paths[(i, j)].append((ii, jj))
                elif cc == "J" and (x == 1 or y == 1):
                    paths[(i, j)].append((ii, jj))
                elif cc == "7" and (x == 1 or y == -1):
                    paths[(i, j)].append((ii, jj))

print(dot_count)

exit()
n_seen = len(paths)
si, sj = list(paths.keys())[0]
stack = [(si, sj, set())]
m = 0

while stack:
    i, j, seen = stack.pop()
    seen.add((i, j))
    m = max(len(seen), m)
    print(m, n_seen)
    if len(seen) == n_seen and (si, sj) in paths[seen[-1]]:
        # print(seen)
        print(len(seen), m, n_seen)
        break
    for ni, nj in paths[(i, j)]:
        if (ni, nj) in seen:
            continue
        stack.append((ni, nj, set(seen)))

# print(paths)
print(len(seen))
for ii, jj in seen:
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if ii == i and jj == j:
                print("o", end="")
            else:
                print(grid[i][j], end="")
        print()
    input()
