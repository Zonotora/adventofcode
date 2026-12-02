from collections import Counter
from math import prod

lines = open("../input/01").read().strip().split("\n")
c = Counter(lines)

most = c.most_common()
m = most[:3]
l = most[-3:]

ans1 = prod([int(k) for k, _ in m])
ans2 = prod([int(k) for k, _ in l])

print(ans1)
print(ans2)
