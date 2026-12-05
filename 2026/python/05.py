from itertools import product
import re

instrs = open("../input/05").read().strip().split()

seen = set()


def compute(display, instr):
    if m := re.search(r"\[([\/\*]?)(\d+)\]", instr):
        op = m.group(1)
        value = m.group(2)
        if op == "/":
            display //= int(value)
        elif op == "*":
            display *= int(value)
        else:
            display = display * 10 + int(value)
    elif "->" in instr:
        [left, right] = re.findall(r"\d+", instr)
        s = list(str(display))
        for i in range(len(s)):
            if s[i] == left:
                s[i] = right
        display = int("".join(s))
    elif "bksp" in instr:
        display = int(display / 10)
    elif "oct" in instr:
        display = int(oct(display)[2:])
    return display


for perm in product(instrs, repeat=3):
    display = 0
    for instr in perm:
        display = compute(display, instr)
    seen.add(display)

print(sum(seen))


import sys

sys.setrecursionlimit(10**6)

seen = set()


def solve(display):
    if display in seen:
        return
    seen.add(display)
    for instr in instrs:
        res = compute(display, instr)
        if res >= 10**4:
            continue
        solve(res)


solve(0)
print(sum(seen))
