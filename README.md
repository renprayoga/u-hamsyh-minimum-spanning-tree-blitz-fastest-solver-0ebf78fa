# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/renprayoga/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/renprayoga/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact MST solver in a single Python 3.13 file, written from scratch for
the [Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on make.fun. It reads one graph from `/input/<id>.in` and writes the
total weight of its minimum spanning tree — or `-1` when the graph is not
connected — to `/output/<id>.out`. The whole contest is algorithm plus
constant factors, so the solver is Kruskal's algorithm with every hot path
squeezed:

- **One-shot fast I/O**: the file is read as bytes and split once in C
  (`bytes.split` + `map(int, ...)`); no per-line reading, no `input()`.
- **Packed-edge sort**: each edge becomes one int, `w << 34 | u << 17 | v`,
  so sorting is a plain integer sort — no tuple allocation, no key
  function. On the kit's practice test this sorts ~10x faster than
  sorting `(w, u, v)` tuples.
- **Iterative union-find** with path halving and union by size, inlined
  in the Kruskal loop with locals bound; the loop stops as soon as
  `n - 1` tree edges are taken, and a graph with fewer than `n - 1`
  edges answers `-1` without sorting at all.
- **Exact integers throughout**: weights up to `2**62 - 1` and totals
  past `2**63` are plain Python ints, never floats, so no precision is
  ever lost. Loops and repeated edges are handled naturally (a loop
  never joins two different sets).

## Run

```sh
python3 main.py < graph.in   # local check: reads stdin, prints the answer
```

Under the grader it reads `/input/<id>.in` and writes
`/output/<id>.out`.

## Benchmarks (local, best of runs)

| case | shape | this solver | plain tuple Kruskal |
| --- | --- | --- | --- |
| dense | 390 vertices, 77,865 edges | 0.17 s | 0.29 s |
| long chain | 49,800 vertices, 59,000 edges | 0.30 s | 0.53 s |
| star | 39,600 vertices, 58,079 edges | 0.30 s | 0.97 s |
| many equal weights | 27,720 vertices, 87,120 edges | 0.61 s | 0.98 s |
| disconnected | 21,120 vertices, 60,720 edges | 0.93 s | 1.12 s |
| loops + repeated edges | 17,160 vertices, 55,551 edges | 0.80 s | 1.42 s |
| zeros + giants | 21,120 vertices, 60,720 edges | 0.68 s | 1.50 s |
| practice test (kit) | 17,600 vertices, 50,600 edges | 0.09–0.13 s solve | — |

All 7 public examples pass with the expected outputs, and all 7
generated hidden-style cases agree with the independent baseline.
Edge cases covered: empty input, `n = 1`, `m = 0`, loops, repeated
edges, zero weights, weights at `2**62 - 1`, and answers past `2**63`.

## License

MIT. See [LICENSE](LICENSE).
