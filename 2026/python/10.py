from collections import defaultdict, deque
import math
import heapq

blocks = open("../input/10").read().strip().split("\n\n")

ans1 = ans2 = 1
for b in blocks:
    paths = defaultdict(set)
    lines = b.split("\n")
    robots = []
    shelters = []
    for j in range(len(lines[0])):
        for i in range(len(lines)):
            c = lines[i][j]
            if c == "@":
                robots.append((i, j))
            elif c == "S":
                shelters.append((i, j))

            for ni, nj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                ii, jj = i + ni, j + nj
                if not (0 <= ii < len(lines) and 0 <= jj < len(lines[0])):
                    continue
                cc = lines[ii][jj]
                if cc != "#":
                    paths[(i, j)].add((ii, jj))

    dists = []
    for i, j in robots:
        seen = set()
        queue = deque([(i, j, 0)])
        while queue:
            i, j, d = queue.popleft()
            seen.add((i, j))
            if lines[i][j] == "S":
                dists.append(d)
                break

            for ni, nj in paths[(i, j)]:
                if (ni, nj) in seen:
                    continue
                queue.append((ni, nj, d + 1))

    ans1 *= sum(dists)

    heatmap = defaultdict(dict)
    for k, (i, j) in enumerate(shelters):
        queue = deque([(i, j, 0)])
        while queue:
            i, j, d = queue.popleft()
            heatmap[k][(i, j)] = d

            for ni, nj in paths[(i, j)]:
                if (ni, nj) in heatmap[k]:
                    continue
                queue.append((ni, nj, d + 1))

    queue = [(0, 0, robots)]
    g_score = defaultdict(lambda: math.inf)
    g_score[tuple(robots)] = 0
    dists = []
    while queue:
        f, depth, rs = heapq.heappop(queue)
        curr = tuple(rs)

        rs_finished = all(lines[ii][jj] == "S" for ii, jj in rs)
        if rs_finished:
            dists.append(depth)
            break

        for ni, nj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nrs = []
            for i, j in rs:
                ii, jj = i + ni, j + nj
                if (ii, jj) in paths[(i, j)]:
                    nrs.append((ii, jj))
                else:
                    nrs.append((i, j))

            neighbour = tuple(nrs)

            h = max([heatmap[i][rs[i]] for i in range(len(rs))])

            next_g = g_score[curr] + 1
            if next_g < g_score[neighbour]:
                g_score[neighbour] = next_g
                f = next_g + h
                heapq.heappush(queue, (f, depth + 1, nrs))

    ans2 *= sum(dists)
print(ans1)
print(ans2)
