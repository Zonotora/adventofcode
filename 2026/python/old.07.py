from collections import deque
import re

lines = open("../input/07").read().strip().split("\n")

lines1 = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".split("\n")

coordinates = {}
queue = deque()
seen = set()
bs = set()
ps = set()

for line in lines:
    [k, *others] = re.findall(r"[A-Z]+", line)
    seen.add(k)

    x, y = None, None
    if re.search(r"[0-9]+", line):
        [x, y] = re.findall(r"((\+|\-)?[0-9]+)", line)
    if "between" in line:
        [p, q] = others
        if p in coordinates and q in coordinates:
            x1, y1 = coordinates[p]
            x2, y2 = coordinates[q]
            coordinates[k] = ((x1 + x2) // 2, (y1 + y2) // 2)
        else:
            ps.add(p)
            ps.add(q)
            queue.append(("b", k, p, q))
    elif "at" in line:
        coordinates[k] = (int(x[0]), int(y[0]))
    else:
        kk = others[0]
        if k in coordinates:
            xx, yy = coordinates[k]
            coordinates[k] = (xx + int(x[0]), yy + int(y[0]))
        else:
            bs.add(kk)
            queue.append(("p", k, kk, int(x[0]), int(y[0])))
#
# print(len(queue))
# for q in queue:
#     print(q)
# print(len(bs))
# print(len(ps))
# print(len(bs & seen))
# print(len(ps & seen))
#
#
# k = list(ps & seen)[0]
# print(queue[0])
# print(k)

#
# for line in lines:
#     k = list(ps & seen)[0]
#     if k in line:
#         print(k, line)
#
# for line in lines:
#     k = "JRGCD"
#     if k in line:
#         print(k, line)


min_y = min(y for x, y in coordinates.values())
max_y = max(y for x, y in coordinates.values())
min_x = min(x for x, y in coordinates.values())
max_x = max(x for x, y in coordinates.values())
mapping = set(coordinates.values())
# print(min_y, max_y, min_x, max_x)
# exit()
# for i in range(min_y, max_y + 1):
#     for j in range(min_x, max_x + 1):
#         if (j, i) in mapping:
#             print("#", end=None)
#         else:
#             print(".", end=None)
#     print()
#
# exit()

x1, y1
pts = coordinates.values()

q = []

for x, y in pts:
    for k in [1, -1]:
        m = y - k * x
        # y = k * x + m
        c = 0
        for xx, yy in pts:
            if xx == x and yy == y:
                continue
            if yy == k * xx + m:
                print(x, y, c, m, k)
                c += 1
                q.append((k, m))


fs, fx = False, False
other = {}
i = 0
while queue and i < 100000:
    i += 1
    e = queue.popleft()
    if e[0] == "b":
        op, k, p, q = e
        if p in coordinates and q in coordinates:
            x1, y1 = coordinates[p]
            x2, y2 = coordinates[q]
            value = ((x1 + x2) // 2, (y1 + y2) // 2)
            coordinates[k] = value
            other[k] = value
        else:
            queue.append(e)
    else:
        op, k, kk, x, y = e
        if kk in coordinates:
            xx, yy = coordinates[kk]
            value = (xx + x, yy + y)
            coordinates[k] = value
            other[k] = value
        else:
            queue.append(e)
    # print(len(queue))


def find(k, indent):
    for line in lines:
        parts = line.split()
        if k == parts[0]:
            print(indent, line)
            if "between" in line:
                find(parts[-1], indent + "  ")
                find(parts[-3], indent + "  ")
            elif "from" in line:
                find(parts[-1], indent + "  ")


for q in queue:
    k = q[1]
    find(k, "")
    print()

exit()
import matplotlib.pyplot as plt

xs = [x for x, y in coordinates.values()]
ys = [y for x, y in coordinates.values()]
xxs = [x for x, y in other.values()]
yys = [y for x, y in other.values()]
#
# pos = [m for k, m in q if k == 1]
# neg = [m for k, m in q if k == -1]
# pm = sum(pos) // len(pos)
# nm = sum(neg) // len(neg)
#
# q.append((1, pm))
# q.append((-1, nm))

# -1 * x + nm = x + pm
# x = (nm - pm) // 2
# y = x + pm
# print(x, y)
# plt.scatter([x], [y], s=40)

plt.scatter(xs, ys, s=10)
plt.scatter(xxs, yys, s=10)
# for k, m in q:
#     xxs = list(range(min_x, max_x + 1))
#     yys = list(k * x + m for x in xxs)
#     plt.plot(xxs, yys)
plt.show()

exit()
