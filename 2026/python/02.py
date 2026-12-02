waypoints = "roygbv"
n = len(waypoints)


def solve(part=1):
    program = open("../input/02").read().strip()
    if part == 2:
        program = sorted(program, key=lambda x: "rvbgyo".index(x))
    ans = 0
    curr = "r"
    for p in program:
        i = 0
        while curr != p or i == 0:
            ans += 1
            i += 1
            curr = waypoints[ans % n]
    print(ans)


solve(1)
solve(2)
