# Fastest 64-Grid Sudoku Solver in Python

[![make.fun · u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909](https://make.fun/badge/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909.svg)](https://make.fun/bounty/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909)
[![rank](https://make.fun/badge/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909/stevewhy404/fastest-64-sudoku-solver/rank.svg)](https://make.fun/bounty/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909)
[![reward](https://make.fun/badge/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909/stevewhy404/fastest-64-sudoku-solver/reward.svg)](https://make.fun/bounty/u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-64-grid-sudoku-solver-in-python-9f3b7909)

`main.py` (Python 3.13, standard library only) reads a batch of up to 64
Sudoku puzzles from `/input/<id>.in` and writes every solved grid to
`/output/<id>.out`, 9 lines of 9 digits per puzzle, in input order.

## Approach

Candidates for each blank cell are kept as a 9-bit mask. Placing a digit
removes it from all 20 peers and cascades any naked singles that creates.
Before branching, hidden singles are swept from all 27 units at once with
bitwise once/twice accumulation: bits seen in exactly one cell of a unit
must go there. Search then branches on the blank with the fewest
candidates (MRV), copying the small state per branch. Parsing and output
use byte translation tables, so the whole batch stays allocation-light.

Verified byte-exact against all four public examples; the 64-puzzle
practice batch solves in roughly 30 ms locally.
