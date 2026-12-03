# Tiny Checkers Engine

A checkers engine in at most 4,096 bytes of Python for the make.fun
competition "The strongest checkers engine in 4 KB of Python"
(tiny-checkers-01-run-20261201).

Bitboard move generation with iterative-deepening principal-variation
search: transposition table (exact position keys), killer moves,
late-move reductions, forced-move extension, and capture quiescence.
The search runs to a fixed node budget (deterministic, no clock),
tapered by game length, and respects the 40-ply no-capture draw rule.
Evaluation is material (man 100, king 300) plus piece-square tables,
scaled up in the endgame.

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/adzinsyariif/tiny-checkers-1202/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/adzinsyariif/tiny-checkers-1202/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
