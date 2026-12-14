# flake8: noqa

from python import *
import sys
import numpy as np
from collections import defaultdict, deque
import re

aoc = AdventOfCode("2022", "test", "", new)


class Blueprint:
    def __init__(self, id, ore, clay, geode, obsidian) -> None:
        self.id = id
        self.ore = ore
        self.clay = clay
        self.geode = geode
        self.obsidian = obsidian

    def __str__(self) -> str:
        return f"{self.ore} {self.clay} {self.geode} {self.obsidian}"


def parse(items):
    blueprints = []
    for line in items:
        vs = list(map(int, re.findall(r"\d+", line)))
        blueprint = Blueprint(vs[0], vs[1], vs[2], vs[3:5], vs[5:7])
        blueprints.append(blueprint)
    return blueprints


def solve(state, blueprint, cache):
    max_ore = max(blueprint.ore, blueprint.clay, blueprint.obsidian[0], blueprint.geode[0])
    max_clay = blueprint.obsidian[1]
    max_obsidian = blueprint.geode[1]
    max_ores = [max_ore, max_clay, max_obsidian]

    q = deque([state])
    best = 0
    old_time = 0
    while q:
        s = q.popleft()
        if s in cache:
            continue
        cache.add(s)
        r1, r2, r3, r4, ore, clay, obsidian, geode, time = s
        # print(s)
        # input()
        if time == 0:
            continue
        ores = [ore + r1, clay + r2, obsidian + r3, geode + r4]
        # print(ores)
        time_left = time - 1
        for i in range(3):
            ores[i] = min(ores[i], time_left * max_ores[i])

        q.append((r1, r2, r3, r4, *ores, time_left))
        if ore >= blueprint.ore and r1 <= max_ore:
            lores = ores[:]
            lores[0] -= blueprint.ore
            q.append((r1 + 1, r2, r3, r4, *lores, time_left))
        if ore >= blueprint.clay and r2 <= max_clay:
            lores = ores[:]
            lores[0] -= blueprint.clay
            q.append((r1, r2 + 1, r3, r4, *lores, time_left))
        if ore >= blueprint.obsidian[0] and clay >= blueprint.obsidian[1] and r3 <= max_obsidian:
            lores = ores[:]
            lores[0] -= blueprint.obsidian[0]
            lores[1] -= blueprint.obsidian[1]
            q.append((r1, r2, r3 + 1, r4, *lores, time_left))
        if ore >= blueprint.geode[0] and obsidian >= blueprint.geode[1]:
            lores = ores[:]
            lores[0] -= blueprint.geode[0]
            lores[2] -= blueprint.geode[1]
            q.append((r1, r2, r3, r4 + 1, *lores, time_left))

        best = max(best, geode)
        if old_time != time:
            old_time = time
            print(time, best, len(q))

    # print(time, best)
    return best


@aoc.part(1)
def part1(items):
    blueprints = parse(items)
    s = 0

    for blueprint in blueprints:
        # r1, r2, r3, r4, o1, o2, o3, o4, time
        state = (1, 0, 0, 0, 0, 0, 0, 0, 24)
        cache = set()
        geodes = solve(state, blueprint, cache)
        s += blueprint.id * geodes
        input()
        # print(blueprint.id, geodes, s)

    # for t in range(24):
    #     for i in range(len(robots)):
    #         resources[i] += robots[i]

    return s


@aoc.part(2)
def part2(items):
    return 0


if __name__ == "__main__":
    aoc.solve()
