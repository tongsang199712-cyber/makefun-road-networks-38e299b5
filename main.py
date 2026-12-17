"""32 Road Networks: multi-source shortest paths, fastest exact answers.

Reads the single test file in /input (or $MAKEFUN_INPUT_DIR): T maps,
each 'N M S', S hub indices, then M one-way roads 'u v w'. Writes one
line per map to /output (or $MAKEFUN_OUTPUT_DIR): the number of nodes
reachable from any hub and the sum of their shortest distances.

Method: every integer is parsed in one C-accelerated pass, roads are
packed into single ints (v << 20) | w in per-node adjacency lists, and
Dijkstra runs from all hubs at once with packed heap entries
(dist << 13) | node, skipping outdated entries. Maps whose roads are
all short (max weight at most 32) and dense enough use Dial's bucket
queue instead of the heap; the reachable count and distance sum
accumulate as each node settles.
"""

import os
import sys

try:
    # The C heap directly: importing heapq would compile its Python
    # source on every run in the read-only sandbox.
    from _heapq import heappop, heappush
except ImportError:  # pragma: no cover - _heapq ships with CPython
    from heapq import heappop, heappush

INF = 1 << 62
WMASK = 1048575  # 2**20 - 1; road lengths are at most 1_000_000


def solve_map(nums, idx):
    n = nums[idx]
    m = nums[idx + 1]
    s = nums[idx + 2]
    idx += 3
    hubs = nums[idx:idx + s]
    idx += s
    end = idx + 3 * m
    if m == 0:
        return s, 0, end
    if s == n:
        return n, 0, end
    # Strided slices cut the road columns out in C; self-loops are
    # dropped while building (w >= 0, so one can never shorten a
    # distance).
    us = nums[idx:end:3]
    vs = nums[idx + 1:end:3]
    ws = nums[idx + 2:end:3]
    idx = end
    adj = [[] for _ in range(n)]
    for u, v, w in zip(us, vs, ws):
        if u != v:
            adj[u].append((v << 20) | w)
    # max() over the raw column also counts self-loop weights, so it
    # can only overestimate the adjacency maximum: the Dial choice
    # below stays safe (an overestimate just falls back to the heap).
    maxw = max(ws) if ws else 0
    dist = [INF] * n
    if maxw <= 32 and m >= 2 * n:
        # Dial's algorithm: tentative distances always lie within
        # [cur, cur + maxw], so maxw + 1 circular buckets suffice and
        # each relaxation is O(1) with no heap log factor. The m >= 2n
        # gate keeps chain-like maps (where cur would crawl through
        # empty buckets) on the heap.
        mod = maxw + 1
        buckets = [[] for _ in range(mod)]
        pending = 0
        b0 = buckets[0]
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                b0.append(h)
                pending += 1
        count = 0
        total = 0
        cur = 0
        bi = 0
        while pending:
            b = buckets[bi]
            if not b:
                cur += 1
                bi += 1
                if bi == mod:
                    bi = 0
                continue
            u = b.pop()
            pending -= 1
            if dist[u] != cur:
                continue
            count += 1
            total += cur
            if count == n:
                break
            for e in adj[u]:
                nd = cur + (e & WMASK)
                v = e >> 20
                if nd < dist[v]:
                    dist[v] = nd
                    buckets[nd % mod].append(v)
                    pending += 1
        return count, total, idx
    heap = []
    push = heappush
    pop = heappop
    for h in hubs:
        if dist[h] != 0:
            dist[h] = 0
            push(heap, h)
    count = 0
    total = 0
    while heap:
        e = pop(heap)
        d = e >> 13
        u = e & 8191
        if d != dist[u]:
            continue
        count += 1
        total += d
        if count == n:
            break
        for e2 in adj[u]:
            nd = d + (e2 & WMASK)
            v = e2 >> 20
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << 13) | v)
    return count, total, idx


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t = nums[0]
    idx = 1
    lines = []
    for _ in range(t):
        if idx + 2 >= len(nums):
            break
        count, total, idx = solve_map(nums, idx)
        lines.append(f"{count} {total}")
    return ("\n".join(lines) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    inputs = sorted(name for name in names if name.endswith(".in"))
    if inputs:
        os.makedirs(out_dir, exist_ok=True)
        for name in inputs:
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            out = solve(data)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
                f.write(out)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
