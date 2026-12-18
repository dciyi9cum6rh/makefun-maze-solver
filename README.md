# makefun-maze-solver

Entry for the make.fun bounty "Fastest Python 3.13 Maze Shortest-Path Solver".

![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/dciyi9cum6rh/makefun-maze-solver/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/dciyi9cum6rh/makefun-maze-solver/reward.svg)

Bounty page: https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447

## Approach

`main.py` reads the single input file in `/input`, solves each maze, and
writes one shortest-path length per line to `/output`.

- Small mazes: level-by-level BFS directly on the raw bytes (newline bytes
  act as walls).
- Large mazes: bit-parallel BFS, where the frontier is a Python int bitmask
  and each expansion step is a handful of big-int shifts and masks.

Standard library only.
