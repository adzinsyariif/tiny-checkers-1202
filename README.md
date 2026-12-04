# Tiny checkers engine (<=4096B Python)

[![makefun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/adzinsyariif/tiny-checkers-1202/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/adzinsyariif/tiny-checkers-1202/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Bitboard English draughts engine: PVS alpha-beta, Zobrist transposition
table, killers + history ordering, late-move reductions, capture
quiescence, and a piece-square evaluation tuned by Texel fitting on
self-play outcomes. Searches to a fixed node budget (never a clock),
so trials replay exactly.
