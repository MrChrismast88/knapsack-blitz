#!/usr/bin/env python3
"""0/1 knapsack blitz: exact solver, fastest-method-per-case.

Reads one batch from /input/<id>.in, writes answers to /output/<id>.out.
Python 3.13, standard library only, no network.

Per case the solver picks the cheapest exact method the case's bounds
allow (the rules guarantee at least one of the four bounds holds):
  * every usable item fits            -> sum of values (O(n))
  * n * W small                        -> DP over capacities
  * n * total value small              -> DP over values
  * n <= 30                            -> meet in the middle
  * otherwise                          -> Pareto frontier (exact fallback)
Items with weight > W or value 0 can never help and are dropped first.
Meet in the middle prunes both halves to their Pareto frontiers.
"""

import bisect
import os
import sys


def solve_capacity(items, W):
    """DP over capacities. items: list of (weight, value)."""
    dp = [0] * (W + 1)
    for wi, vi in items:
        # descending so each item is used at most once
        for c in range(W, wi - 1, -1):
            nv = dp[c - wi] + vi
            if nv > dp[c]:
                dp[c] = nv
    return dp[W]


def solve_value(items, W, total_value):
    """DP over values: dp[v] = min weight achieving value v."""
    INF = 1 << 62
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for wi, vi in items:
        for v in range(total_value, vi - 1, -1):
            nw = dp[v - vi] + wi
            if nw < dp[v]:
                dp[v] = nw
    ans = 0
    for v in range(total_value, -1, -1):
        if dp[v] <= W:
            ans = v
            break
    return ans


def solve_mitm(items, W):
    """Meet in the middle for n <= 30."""
    n = len(items)
    half = n // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        out = [(0, 0)]
        for wi, vi in part:
            out += [(w + wi, v + vi) for (w, v) in out if w + wi <= W]
        return out

    # left: sort by weight, keep only Pareto-optimal (weight asc, value strictly max)
    lp = subsets(left)
    lp.sort()
    lw, lv = [], []
    best = -1
    for w, v in lp:
        if v > best:
            best = v
            lw.append(w)
            lv.append(v)
    ans = 0
    # Prune the right subsets to their Pareto frontier too (same dominance
    # argument as for the left half): a right subset beaten on both weight
    # and value by another right subset can never be part of an optimum.
    rp = subsets(right)
    rp.sort()
    rw, rv = [], []
    best = -1
    for w, v in rp:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    for w, v in zip(rw, rv):
        i = bisect.bisect_right(lw, W - w) - 1
        if i >= 0:
            tot = v + lv[i]
            if tot > ans:
                ans = tot
    return ans


def solve_pareto(items, W):
    """Exact fallback: keep the nondominated (weight, value) frontier."""
    frontier = [(0, 0)]  # weight asc, value strictly increasing
    for wi, vi in items:
        cand = []
        for w, v in frontier:
            nw = w + wi
            if nw <= W:
                cand.append((nw, v + vi))
        # merge frontier + cand, both weight-sorted, prune dominated
        merged = []
        i = j = 0
        f = frontier
        c = cand
        while i < len(f) or j < len(c):
            if j >= len(c) or (i < len(f) and f[i][0] <= c[j][0]):
                p = f[i]
                i += 1
            else:
                p = c[j]
                j += 1
            if merged and merged[-1][0] == p[0]:
                if p[1] > merged[-1][1]:
                    merged[-1] = p
            else:
                merged.append(p)
        frontier = []
        best = -1
        for w, v in merged:
            if v > best:
                best = v
                frontier.append((w, v))
    return frontier[-1][1] if frontier else 0


def solve_case(items, W):
    """items: raw (weight, value) list. Returns max total value."""
    if W <= 0 or not items:
        return 0
    usable = [(w, v) for (w, v) in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    cap_cost = n * W
    val_cost = n * total_v
    if cap_cost <= 2_000_000 and cap_cost <= val_cost:
        return solve_capacity(usable, W)
    if val_cost <= 2_000_000:
        return solve_value(usable, W, total_v)
    if cap_cost <= 2_000_000:
        return solve_capacity(usable, W)
    if n <= 30:
        return solve_mitm(usable, W)
    return solve_pareto(usable, W)


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    if not names:
        return 0
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    if not nums:
        return 0
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        if pos + 1 >= len(nums):
            break
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        out_lines.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(names[0])[0]
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write("\n".join(out_lines) + ("\n" if out_lines else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
