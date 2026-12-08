import re

text = open("../input/08").read().strip()

seed = text.split()[1]
[start, length] = [int(x) for x in re.findall(r"\d+", text)]

extra = 0
extra = 100000000000000

start1 = start
start += extra

d = {}
i = 0
s = len(seed)
n = start + length
while s < n:
    d[s] = (s, s + length)
    s += i
    i += 1

l = i + i + 1
password = seed
i = 0
while len(password) < l:
    password += password[i : i + i + 1][::-1]
    i += 1

s = len(password)
while s < n:
    s += i + 1
    i += 1

p1 = password[i - 2 : i + i - 1][::-1]
p2 = password[i - 1 : i + i - 0][::-1]
p = p1 + p2
ind = -(s - start + 1)
print(password[start1 - 1 : start1 + length - 1])
print(p[ind : ind + length])
