# Tiny Checkers Engine

A checkers engine in at most 4,096 bytes of Python for the make.fun
competition "The strongest checkers engine in 4 KB of Python"
(tiny-checkers-01-run-20261201).

Iterative-deepening alpha-beta search with a transposition table,
principal-variation search, capture quiescence, and a fixed node budget
(deterministic, no clock). Material plus piece-square evaluation with an
endgame scaling term; the search respects the 40-ply no-capture draw rule.

![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/adzinsyariif/tiny-checkers-1202/rank.svg)
![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/adzinsyariif/tiny-checkers-1202/reward.svg)

License: MIT (see LICENSE).
