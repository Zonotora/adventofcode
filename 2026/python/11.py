lines = open("../input/11").read().strip().split("\n")

target = 2026

acc = target
for line in lines:
    s = " ".join(line.split()[2:])
    if "if" in s:
        s += " else acc"
    acc = eval(s)

print(acc)

possible = [(target, target)]
for line in lines[::-1]:
    [l, op, r, *cond] = line.split()[2:]
    prev_acc = acc

    lacc = l == "acc"
    value = int(r if lacc else l)
    value = -value if lacc and op == "-" else value
    addition = op == "+" or lacc

    new = []
    for left, right in possible:
        # reverse
        vl = left - value if addition else value - left
        vr = right - value if addition else value - right
        vl, vr = min(vl, vr), max(vl, vr)

        if cond:
            # compare = comparisons[cond[2]]
            op = cond[2]
            v = int(cond[3])
            # add those not affected by cond
            if op == "<":
                # unaffected
                if v <= right:
                    new.append((max(left, v), right))
                # affected
                if vl < v:
                    new.append((vl, min(v - 1, vr)))

            elif op == ">":
                # unaffected
                if v >= left:
                    new.append((left, min(v, right)))

                # affected
                if vr > v:
                    new.append((max(vl, v + 1), vr))
        else:
            new.append((vl, vr))

    # simplity
    possible = sorted(new)
    new = []
    cand_l, cand_r = possible[0]
    for i in range(1, len(possible)):
        curr_l, curr_r = possible[i]
        if cand_r >= curr_l - 1:
            cand_r = max(cand_r, curr_r)
        else:
            new.append((cand_l, cand_r))
            cand_l = curr_l
            cand_r = curr_r
    new.append((cand_l, cand_r))
    possible = new

ans2 = 0
for left, right in possible:
    ans2 += right - left + 1
print(ans2)
