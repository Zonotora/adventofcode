lines = open("../input/03").read().strip().split("\n")

n = len(lines)

trees = {}

for i in range(n):
    for j in range(n):
        if lines[i][j] == "#":
            trees[(j, i)] = True


def rotate(tx, ty, ox, oy):
    x = ox - tx
    y = oy - ty

    nx, ny = -y, x

    cx = tx + nx
    cy = ty + ny

    c = (cx, cy)
    if c in trees:
        return c
    return None


ans1 = ans2 = 0
keys = list(trees.keys())
for k in keys:
    trees.pop(k)

    for other in trees:
        if t := rotate(*k, *other):
            if m := rotate(*t, *k):
                ans2 += 1
                if (k[0] == other[0] and k[1] == t[1]) or (
                    k[1] == other[1] and k[0] == t[0]
                ):
                    ans1 += 1
print(ans1)
print(ans2)
