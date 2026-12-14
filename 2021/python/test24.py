# flake8: noqa

from python import *
import re

aoc = AdventOfCode("2021", "24", "Arithmetic Logic Unit", new)


@aoc.part(1)
def part1(items):
    X = [int(v.split()[2]) for i,v in enumerate(items) if (i+13)%18==0]
    Y = [int(v.split()[2]) for i,v in enumerate(items) if (i+3)%18==0]
    Z = [int(v.split()[2]) for i,v in enumerate(items) if (i+14)%18==0]
    W = [9,9,9,9,1,1,9,5,9,9,9,9,9,9]
    assert len(X) == len(Y) == len(Z) == len(W)
    n = len(X)
    x = 0
    y = 0
    z = 0
    for i in range(n):
        g = (z%26) + X[i]
        z //= Z[i]
        if 1<=g<=9:
            W[i] = g
        x = (0 if W[i]==g else 1)
        z *= (25 if x==1 else 0) + 1
        z += (W[i]+Y[i] if x==1 else 0)
    return ("".join([str(v) for v in W]))

@aoc.part(2)
def part2(items):
    X = [int(v.split()[2]) for i,v in enumerate(items) if (i+13)%18==0]
    Y = [int(v.split()[2]) for i,v in enumerate(items) if (i+3)%18==0]
    Z = [int(v.split()[2]) for i,v in enumerate(items) if (i+14)%18==0]
    assert len(X) == len(Y) == len(Z)
    n = len(X)
    for i1 in range(1,10):
        for i2 in range(1,10):
            for i3 in range(1,10):
                for i4 in range(1,10):
                    for i7 in range(1,10):
                        for i8 in range(1,10):
                            for i11 in range(1,10):
                                x = 0
                                y = 0
                                z = 0
                                W = [1] * 14
                                for i in range(n):
                                    if i == 1-1:
                                        W[i] = i1
                                    if i == 2-1:
                                        W[i] = i2
                                    if i == 3-1:
                                        W[i] = i3
                                    if i == 4-1:
                                        W[i] = i4
                                    if i == 7-1:
                                        W[i] = i7
                                    if i == 8-1:
                                        W[i] = i8
                                    if i == 11-1:
                                        W[i] = i11
                                    g = (z%26) + X[i]
                                    z //= Z[i]
                                    if 1<=g<=9:
                                        W[i] = g
                                    x = (0 if W[i]==g else 1)
                                    z *= (25 if x==1 else 0) + 1
                                    z += (W[i]+Y[i] if x==1 else 0)
                                if z == 0:
                                    return ("".join([str(v) for v in W]))


if __name__ == "__main__":
    aoc.solve()
