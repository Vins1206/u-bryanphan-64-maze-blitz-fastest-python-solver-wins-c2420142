[![64-Maze Blitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Vins1206/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Vins1206/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz — Fastest Python Solver

A fast, exact shortest-path solver for batches of 2D grid mazes, written
for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).
Pure Python 3.13 standard library, one file: `main.py`.

## What it does

Reads a batch of mazes from `/input/<id>.in` and writes one line per maze
to `/output/<id>.out`: the minimum number of 4-directional steps from `S`
to `E`, or `-1` if `E` is unreachable. Line 1 is `T` (1..64); each maze
starts with `R C`, followed by `R` lines of `C` characters (`.`, `#`, `S`,
`E`). Without an `/input` file it reads stdin and writes stdout instead,
so the listing's sample check works too.

## How it is fast

Bidirectional level-by-level BFS over a flat grid padded with walls:

- The grid is a `bytearray` with a `#` border, so neighbours are plain
  index arithmetic (`u-1`, `u+1`, `u-W`, `u+W`) with no bounds checks
  and no row/column wrap-around.
- Both searches share one distance array with signed values (positive
  from `S`, negative from `E`) and one-byte visit marks in the grid
  itself, so the common neighbour step needs no distance lookup.
- The smaller frontier expands first. Meetings take the minimum over
  the whole level, and the search stops once `level_S + level_E`
  reaches the best meeting found — the point where no undiscovered
  meeting can beat it. This keeps the search correct in unbalanced
  cases (corridor on one side, open area on the other) instead of
  returning the first meeting found.
- Input is parsed with a single C-level `split()`; no per-cell Python
  objects, no dicts, no sets, no tuples in the hot loop.

## How to run

```sh
# Grading mode (files):
python3 main.py        # reads /input/<id>.in, writes /output/<id>.out

# Sample check from the listing:
printf '2\n4 5\nS.#..\n..#..\n.#..E\n.....\n3 3\nS#E\n###\n...\n' | python3 main.py
# 8
# -1
```

## Local test results

Checked on this machine (Python 3.12.3) against the kit's public
examples and an independent tuple-based reference BFS:

- `ex1-brief`, `ex2-edges`: pass, ~28 ms per run including startup.
- `p1-practice` (40 mazes, ~212,000 cells): pass, **46.5 ms median**
  (7 runs). A plain unidirectional level BFS over the same padded
  grid takes ~62 ms on the same file.
- 2,000 random fuzz mazes (10x10 to 60x60, wall density 0–40%):
  all answers match the reference BFS.
- Synthetic stress (40 mazes each): open 120x120 in 94.8 ms,
  random 30% walls in 77.9 ms, random 45% walls in 35.2 ms,
  serpentine corridors in ~100 ms, small mazes in 34.5 ms.

## License

MIT — see `LICENSE`.
