# 0/1 Knapsack Blitz — exact solver, Python 3.13 standard library only.
# Reads the single /input/<id>.in batch, writes /output/<id>.out.
# Per case it picks the method the case's bound makes fast:
#   total usable weight <= W  -> take everything
#   n <= 34                   -> meet in the middle with dominance pruning
#   n * W small               -> DP over capacity
#   n * total value small     -> DP over value (min weight)
# otherwise the cheaper of the two DPs / meet-in-the-middle by estimate.
import os
import sys
from bisect import bisect_right

sys.setrecursionlimit(1000000)


def solve_case(items, W):
    # items: list of (weight, value), weight <= W, value > 0
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    cost_cap = n * (W + 1) if W < 10**7 else 10**18
    cost_val = n * (total_v + 1) if total_v < 10**7 else 10**18
    if n <= 34:
        return meet_in_middle(items, W)
    if cost_cap <= cost_val and cost_cap <= 4_000_000:
        return dp_capacity(items, W)
    if cost_val <= 4_000_000:
        return dp_value(items, W, total_v)
    if n <= 44:
        return meet_in_middle(items, W)
    # Fallback (outside the stated bounds): branch and bound by density.
    return branch_bound(items, W)


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        # dp[w:] = max(dp[w:], dp[:-w] + v) elementwise, C-speed loops
        prev = dp[: W + 1 - w]
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], prev)]
    return dp[W]


def dp_value(items, W, total_v):
    INF = W + 1
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    cur_max = 0
    for w, v in items:
        hi = cur_max
        # iterate values descending
        src = dp[: hi + 1]
        dst = dp[v : v + hi + 1]
        dp[v : v + hi + 1] = [a if a <= b + w else b + w for a, b in zip(dst, src)]
        cur_max += v
    best = 0
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            best = val
            break
    return best


def subsets(items):
    pairs = [(0, 0)]
    for w, v in items:
        pairs += [(pw + w, pv + v) for pw, pv in pairs]
    return pairs


def meet_in_middle(items, W):
    mid = len(items) // 2
    left = subsets(items[:mid])
    right = [(w, v) for w, v in subsets(items[mid:]) if w <= W]
    right.sort()
    # prune dominated: keep strictly increasing value with weight
    pruned_w = []
    pruned_v = []
    best_v = -1
    for w, v in right:
        if v > best_v:
            pruned_w.append(w)
            pruned_v.append(v)
            best_v = v
    best = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect_right(pruned_w, W - w) - 1
        cand = v + (pruned_v[i] if i >= 0 else 0)
        if cand > best:
            best = cand
    return best


def branch_bound(items, W):
    order = sorted(items, key=lambda x: x[1] / x[0], reverse=True)
    n = len(order)
    suffix_v = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix_v[i] = suffix_v[i + 1] + order[i][1]
    best = 0
    stack = [(0, W, 0)]
    while stack:
        i, cap, val = stack.pop()
        if val > best:
            best = val
        if i == n or val + suffix_v[i] <= best:
            continue
        w, v = order[i]
        stack.append((i + 1, cap, val))
        if w <= cap:
            stack.append((i + 1, cap - w, val + v))
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    name = sorted(names)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = list(map(int, fh.read().split()))
    it = iter(data)
    t = next(it, 0)
    answers = []
    for _ in range(t):
        n = next(it, 0)
        W = next(it, 0)
        items = []
        for _ in range(n):
            w = next(it, 0)
            v = next(it, 0)
            if w <= W and v > 0:
                items.append((w, v))
        answers.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + ("\n" if answers else ""))


if __name__ == "__main__":
    main()
