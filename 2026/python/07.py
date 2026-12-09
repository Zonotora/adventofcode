import re
import sys
import numpy as np

sys.setrecursionlimit(10**6)

lines = open("../input/07").read().strip().split("\n")

keys = set()
for line in lines:
    if m := re.findall(r"[A-Z]+", line):
        keys |= set(m)

keys = list(keys)
m = len(keys)
n = len(lines)
a = np.zeros((n, m))
b = np.zeros((n, 2))

for i, line in enumerate(lines):
    [k, *others] = re.findall(r"[A-Z]+", line)
    if re.search(r"[0-9]+", line):
        [x, y] = re.findall(r"((\+|\-)?[0-9]+)", line)
    if "between" in line:
        [left, right] = others
        a[i, keys.index(k)] = 2
        a[i, keys.index(left)] = -1
        a[i, keys.index(right)] = -1
    elif "at" in line:
        [x, y] = (int(x[0]), int(y[0]))
        a[i, keys.index(k)] = 1
        b[i, 0] = x
        b[i, 1] = y
    else:
        [x, y] = (int(x[0]), int(y[0]))
        a[i, keys.index(k)] = 1
        a[i, keys.index(others[0])] = -1
        b[i, 0] = x
        b[i, 1] = y

r = np.linalg.lstsq(a, b)[0].astype(int)

ans1 = r[keys.index("SHOVEL")]
ans2 = r[keys.index("X")]
print(",".join(list([str(x) for x in ans1])))
print(",".join(list([str(x) for x in ans2])))
