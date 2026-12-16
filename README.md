[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/ponorogo/road-networks-shortest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/ponorogo/road-networks-shortest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

# 32 Road Networks

Fastest-Python entry for the make.fun bounty: for each of up to 32 maps,
print how many nodes are reachable from the dispatch hubs and the sum of
their shortest distances.

`main.py` (standard library only, deterministic) reads `/input/<id>.in`
and writes `/output/<id>.out`. The speed comes from doing as little
Python-level work as possible:

- the whole input is parsed in one C-coded `map(int, bytes.split())`;
- each road is packed into a single int `(v << 20) | w` and each heap
  entry into `(d << 13) | u`, so Dijkstra's hot loop compares and
  unpacks plain ints instead of tuples;
- `_heapq`, the C module, is imported directly, skipping `heapq`'s
  compile time on the read-only grader filesystem;
- a map's roads are sliced out of the flat int list with C-speed stride
  slices before the adjacency lists are built.
