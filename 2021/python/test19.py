# flake8: noqa

from python import *
import itertools

aoc = AdventOfCode("2021", "19", "Beacon Scanner", newnew)

def parse_scanners(items):
    scanners = []
    for item in items:
        beacons = []
        lines = [line for line in item.split("\n") if "---" not in line]
        for line in lines:
            x,y,z = [int(c) for c in line.split(",")]
            beacons.append((x,y,z))
        scanners.append(beacons) 
    return scanners


@aoc.part(1)
def part1(items):
    scanners = parse_scanners(items)

    mps = [
        (0, 1),
        (1, 1),
        (2, 1),
        (0, -1),
        (1, -1),
        (2, -1)
    ]

    directions = []
    for f1 in mps:
        for f2 in mps:
            for f3 in mps:
                if len(set([f1[0], f2[0], f3[0]])) == 3:
                    directions.append((f1, f2, f3))
    print(directions)
    print(len(directions))
    ##print(scanners)
    return 0


@aoc.part(2)
def part2(items):
    return 0


if __name__ == "__main__":
    aoc.solve()
