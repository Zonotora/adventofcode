# flake8: noqa

from python import *

aoc = AdventOfCode("2021", "25", "", newchar)


@aoc.part(1)
def part1(items):
    N = len(items)
    n = len(items[0])
    cnt = 0
    pretty_print(items, pad=1)
    print()

    while True:
        moved = set()
        marked = set() 
        for i in range(N):
            for j in range(n):
                if items[i][j] == ">" and (i,j) not in moved and items[i][(j+1)%n] == "." and (i, (j+1)%n) not in marked:
                    items[i][j] = "."
                    items[i][(j+1)%n] = ">"
                    marked.add((i,j))
                    moved.add((i,(j+1)%n))

        marked = set()
        for i in range(N):
            for j in range(n):
                if items[i][j] == "v" and (i,j) not in moved and items[(i+1)%N][j] == "." and ((i+1)%N, j) not in marked: 
                    items[i][j] = "."
                    items[(i+1)%N][j] = "v"
                    marked.add((i,j))
                    moved.add(((i+1)%N,j))
        cnt += 1
        if not moved:
            break

    return cnt


@aoc.part(2)
def part2(items):
    return 0


if __name__ == "__main__":
    aoc.solve()
