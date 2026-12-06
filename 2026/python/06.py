from collections import defaultdict, deque

lines = open("../input/06").read().strip().split("\n")

L = defaultdict(set)

for line in lines:
    [l, others] = line.split("-")
    l = int(l)
    others = [int(x) for x in others.split(",")]
    for o in others:
        L[l].add(o)
        L[o].add(l)

s = sorted([(len(v), k) for k, v in L.items()])


def solve(values):
    queue = deque([(v, 0) for v in values])
    seen = set(values)
    depths = {}
    while queue:
        l, d = queue.popleft()
        depths[l] = d
        for n in L[l]:
            if n not in seen:
                seen.add(n)
                queue.append((n, d + 1))
    return depths


def manhattan(p1, p2):
    return abs(p2[0] - p1[0]) + abs(p2[1] - p1[1])


depths = solve([v for _, v in s[:4]])
m, ans1 = max((v, k) for k, v in depths.items())
m *= 2
print(ans1)

refs = {}
refs[1] = (47, 30)
refs[2] = (29, 59)
refs[3] = (56, 35)
ans2 = 0
# d = |x_1 - x_2| + |y_1 - y_2|
queue = deque([v for _, v in s])
queue.appendleft(2026)
while queue:
    id = queue.popleft()
    depths = solve([id])

    candidates = set()
    for r in refs:
        d = depths[r]
        cand = set()
        for x in range(m):
            for y in range(m):
                if manhattan(refs[r], (x, y)) == d:
                    cand.add((x, y))
        if not candidates:
            candidates = cand
        else:
            candidates &= cand
    if len(candidates) == 1:
        refs[id] = list(candidates)[0]
        if id == 2026:
            ans2 = refs[id]
            break
    else:
        queue.append(id)
    if id != 2026:
        queue.appendleft(2026)
print(ans2)
