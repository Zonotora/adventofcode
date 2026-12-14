import copy

lines = open("../input/09").read().strip().split("\n")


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
print(ans1)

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
                return True

    return False


running = True
while running:
    running = False
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            c = grid[i][j]
            if c == ".":
                if solve(grid, free, i, j):
                    running = True

ans2 = print_board(grid)
print(ans2)
