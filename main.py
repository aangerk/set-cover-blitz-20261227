# Exact minimum set cover, least CPU: bitmask branch-and-bound (see README).
# Standard library only, deterministic, no network.
import os
import sys


def solve_one(U, masks):
    full = (1 << U) - 1
    union = 0
    uniq = set()
    for s in masks:
        if s:
            uniq.add(s)
            union |= s
    if union != full:
        return -1
    # Largest first; drop any subset contained in a kept one (it is never
    # needed for a minimum-cardinality cover).
    subs = sorted(uniq, key=int.bit_count, reverse=True)
    kept = []
    for s in subs:
        for k in kept:
            if s | k == k:
                break
        else:
            kept.append(s)
    subs = tuple(kept)
    max_size = subs[0].bit_count()
    if max_size == U:
        return 1

    # Per-element subset lists and neighbourhoods: neigh[e] is every element
    # sharing a subset with e.  Uncovered elements no two of which share a
    # subset (a packing) each need a distinct subset, so a packing's size
    # is a lower bound on the subsets still needed.
    elem_subs = [[] for _ in range(U)]
    neigh = [0] * U
    for s in subs:
        m = s
        while m:
            b = m & -m
            e = b.bit_length() - 1
            elem_subs[e].append(s)
            neigh[e] |= s
            m ^= b
    elem_subs = [tuple(x) for x in elem_subs]
    neigh_by_bit = {1 << e: neigh[e] for e in range(U)}
    # Elements by ascending degree: the first uncovered one in this order
    # is a least-covered uncovered element, the branching choice.
    deg_bits = tuple((1 << e, e)
                     for e in sorted(range(U), key=lambda e: len(elem_subs[e])))

    # Greedy upper bound.
    unc = full
    ub = 0
    while unc:
        best = 0
        best_gain = -1
        for s in subs:
            g = (s & unc).bit_count()
            if g > best_gain:
                best_gain = g
                best = s
        unc &= ~best
        ub += 1

    # Root lower bounds: packings (lowest- and highest-element first) and
    # the fewest largest subsets whose sizes add up to U.
    lb = 0
    for from_top in (False, True):
        c = 0
        rem = full
        while rem:
            b = 1 << (rem.bit_length() - 1) if from_top else rem & -rem
            c += 1
            rem &= ~neigh_by_bit[b]
        if c > lb:
            lb = c
    total = 0
    need = 0
    for s in subs:
        total += s.bit_count()
        need += 1
        if total >= U:
            break
    if need > lb:
        lb = need
    if lb >= ub:
        return ub

    fail = {}  # uncovered mask -> largest budget proven impossible for it

    def dfs(unc, rem):
        # Can `rem` subsets cover `unc`?  Branch on a least-covered
        # uncovered element: some chosen subset must cover it.
        if rem == 1:
            for bit, e in deg_bits:
                if unc & bit:
                    for s in elem_subs[e]:
                        if unc | s == s:
                            return True
                    return False
            return True
        pc = unc.bit_count()
        if pc > rem * max_size:
            return False
        prev = fail.get(unc)
        if prev is not None and prev >= rem:
            return False
        # Packing bound.
        c = 0
        r = unc
        while r:
            b = r & -r
            c += 1
            if c > rem:
                if prev is None or rem > prev:
                    fail[unc] = rem
                return False
            r &= ~neigh_by_bit[b]
        # Largest-gains bound: even the `rem` subsets gaining the most
        # uncovered elements (counting overlaps twice) must reach pc.
        gains = [(s & unc).bit_count() for s in subs]
        gains.sort(reverse=True)
        if sum(gains[:rem]) < pc:
            if prev is None or rem > prev:
                fail[unc] = rem
            return False
        for bit, e in deg_bits:
            if unc & bit:
                break
        cand = [(-(s & unc).bit_count(), s) for s in elem_subs[e]]
        cand.sort()
        seen = []
        for _, s in cand:
            part = s & unc
            dominated = False
            for p in seen:
                if part | p == p:
                    dominated = True
                    break
            if dominated:
                continue
            seen.append(part)
            if dfs(unc & ~s, rem - 1):
                return True
        if prev is None or rem > prev:
            fail[unc] = rem
        return False

    # Iterative deepening from the lower bound: the first budget that
    # admits a cover is the optimum.  The fail memo persists across
    # budgets, so a mask proven impossible at k is not retried below k.
    for k in range(lb, ub):
        if dfs(full, k):
            return k
    return ub


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        U = nums[i]
        M = nums[i + 1]
        i += 2
        masks = []
        for _ in range(M):
            k = nums[i]
            i += 1
            s = 0
            for _ in range(k):
                s |= 1 << nums[i]
                i += 1
            masks.append(s)
        out.append(str(solve_one(U, masks)))
    return "\n".join(out) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        result = solve(data)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open(os.path.join("/output", out_name), "w") as f:
            f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
