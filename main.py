"""Minimum Spanning Tree solver (Kruskal) for make.fun program/v1.

Reads one graph from /input/<id>.in (falls back to stdin when /input
holds no .in file, e.g. local runs) and writes the MST total weight,
or -1 when the graph is not connected, to /output/<id>.out.

Design (optimised for the 1.05-1.28 s per-case wall cap, Python
startup included):
  * the whole file is read as bytes and split once in C
    (``bytes.split`` + ``map(int, ...)``), no per-line I/O;
  * every edge is packed into ONE int, ``w << 34 | u << 17 | v``
    (vertices < 2**17), so the sort is a plain int sort -- no tuple
    allocation, no key function, no per-edge objects;
  * union-find is iterative with path halving and union by size,
    inlined in the Kruskal loop with locals bound;
  * the loop stops as soon as n-1 tree edges are taken, and a graph
    with fewer than n-1 edges is answered -1 without sorting.
Weights are exact Python ints (up to 2**62 - 1 each, totals past
2**63), never floats.
"""

import os
import sys


def solve(data):
    """Return the MST total weight, or -1, for one graph in `data`."""
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return -1
    n = nums[0]
    m = nums[1]
    if n <= 1:
        return 0
    # Fewer than n-1 edges can never connect n vertices.
    if m < n - 1:
        return -1
    # Do not trust a short file: only the edges actually present.
    avail = (len(nums) - 2) // 3
    if avail < m:
        m = avail
        if m < n - 1:
            return -1
    # Pack each edge into a single int so sorting is a fast int sort.
    # Slicing the flat number list is C-speed; zip then packs triples.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = [(w << 34) | (u << 17) | v for w, u, v in zip(ws, us, vs)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        w = e >> 34
        a = (e >> 17) & 0x1FFFF
        b = e & 0x1FFFF
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        while par[b] != b:
            par[b] = par[par[b]]
            b = par[b]
        if a != b:
            if sz[a] < sz[b]:
                a, b = b, a
            par[b] = a
            sz[a] += sz[b]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    data = None
    case_id = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            case_id = name[:-3]
            with open("/input/" + name, "rb") as f:
                data = f.read()
            break
    if data is None:
        data = sys.stdin.buffer.read()
    if not data:
        return 0
    try:
        ans = solve(data)
    except ValueError:
        # Outside the graded contract (the rules guarantee plain
        # decimal input): never crash or claim an answer on garbage.
        return 0
    out = str(ans).encode() + b"\n"
    if case_id is not None:
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/" + case_id + ".out", "wb") as f:
                f.write(out)
            return 0
        except OSError:
            pass
    sys.stdout.buffer.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
