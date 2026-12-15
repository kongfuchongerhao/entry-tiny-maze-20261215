# Tiny Maze — Shortest Path in Fewest Python Bytes

[![bounty](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/kongfuchongerhao/entry-tiny-maze-20261215/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/kongfuchongerhao/entry-tiny-maze-20261215/reward.svg)

Bounty: https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d

A compact breadth-first search that finds the shortest path through a grid maze.

## Input format

The program reads the first `*.in` file (sorted by name) from `$MAKEFUN_INPUT_DIR`
(default `/input`). The file is a rectangular grid, one row per line:

- `#` — wall (impassable)
- `.` — empty cell
- `S` — start cell (exactly one)
- `G` — goal cell (exactly one)

An optional first line containing only dimensions (e.g. `5 5`) is accepted and ignored.
Movement is 4-directional (up/down/left/right), each step costing 1.

Example `maze.in`:

```
#####
#S..#
#.###
#..G#
#####
```

## Output format

The answer is written to `$MAKEFUN_OUTPUT_DIR` (default `/output`) in a file with the
same base name and a `.out` extension (e.g. `maze.out`). It contains a single integer:
the number of steps on the shortest path from `S` to `G`, or `-1` if `G` is unreachable.
For the example above the output is `4`.

## Run

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
