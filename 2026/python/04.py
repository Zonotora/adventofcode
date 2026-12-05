lines = open("../input/04").read().strip().split("\n")


def repeating(s, i):
    sub = list(s[:i])
    for j in range(len(s) - i):
        k = j % len(sub)
        left = sub[k]
        right = s[i + j]
        if left == "?":
            sub[k] = right
            left = right
        if not (left == right or right == "?"):
            return False
    return True


def solve(barcode):
    n = len(barcode)
    for k in range(1, n):
        if repeating(barcode, k):
            return k
    return n


ans1 = 0
for barcode in lines:
    ans1 += solve(barcode)
ans2 = solve("".join(lines))

print(ans1)
print(ans2)
