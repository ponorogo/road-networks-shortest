"""32 Road Networks: fastest Python shortest paths (make.fun entry).

Reads /input/<id>.in, writes /output/<id>.out: one line per map with the
number of nodes reachable from any hub and the sum of their shortest
distances. Standard library only, deterministic.

Speed choices:
- large inputs are parsed by the C JSON scanner (whitespace translated to
  commas, brackets wrapped around): it builds the int list without
  allocating a bytes object per token, roughly halving parse time versus
  map(int, bytes.split()). The json import is lazy and only paid above
  ~600 KB, where the parse saving beats it; anything the scanner rejects
  (repeated whitespace, leading zeros, ...) falls back to the map parse,
  so results are identical either way;
- each road is packed into one int (v << 20) | w (w <= 1,000,000 < 2^20)
  and each heap entry into one int (d << 13) | u (N <= 5000 < 2^13), so
  the hot loops compare and unpack plain ints instead of tuples;
- _heapq (the C module) is imported directly, skipping heapq's compile
  time on the read-only grader filesystem;
- edges are sliced out of the flat int list with C-speed stride slices.
"""

import os
import sys
from _heapq import heappop, heappush, heapify


_WS2COMMA = bytes.maketrans(b" \t\r\n", b",,,,")


def solve(data):
    if len(data) > 600000:
        from json import loads as _loads

        try:
            nums = _loads(b"[" + data.strip().translate(_WS2COMMA) + b"]")
        except ValueError:
            nums = list(map(int, data.split()))
    else:
        nums = list(map(int, data.split()))
    i = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        e = nums[i:i + 3 * m]
        i += 3 * m
        adj = [[] for _ in range(n)]
        for u, v, w in zip(e[0::3], e[1::3], e[2::3]):
            adj[u].append((v << 20) | w)
        inf = 1 << 62
        dist = [inf] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        heapify(heap)
        pop = heappop
        push = heappush
        while heap:
            x = pop(heap)
            d = x >> 13
            u = x & 8191
            if d != dist[u]:
                continue
            for e2 in adj[u]:
                v = e2 >> 20
                nd = d + (e2 & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        reach = [d for d in dist if d < inf]
        out.append("%d %d" % (len(reach), sum(reach)))
    return "\n".join(out) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + out_name, "w", encoding="utf-8") as f:
            f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
