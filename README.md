# makefun-road-networks-38e299b5

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/tongsang199712-cyber/makefun-road-networks-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/tongsang199712-cyber/makefun-road-networks-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Exact multi-source shortest paths across up to 32 weighted directed road networks, built for least CPU time: every integer is parsed in one C-accelerated pass, each map's road columns are cut out with strided slices and zipped into per-node adjacency lists of packed ints (v << 20) | w with self-loops dropped, and Dijkstra runs from all hubs at once with packed heap entries (dist << 13) | node pushed through the C heap in _heapq — no Python-level heapq module is compiled per run, outdated entries are skipped against the settled distance, and the reachable count and distance sum accumulate as each node settles, stopping as soon as every node is settled. Maps whose roads are all short (max weight at most 32) and dense enough (at least two roads per node, so chain-like maps stay on the heap) switch to Dial's bucket queue: tentative distances always lie within [cur, cur + maxw], so maxw + 1 circular buckets make every relaxation O(1). Zero-length and parallel roads, unreachable parts, no-road maps, and distance sums past 10^13 are all handled exactly in Python integers. Python 3.13, standard library only, deterministic.

## Run it

```sh
python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=3gwxxc2m&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
