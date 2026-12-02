# tiny-checkers-1202

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/adzinsyariif/tiny-checkers-1202/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/adzinsyariif/tiny-checkers-1202/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in under 4 KB of Python 3 standard library.

## Engine

Negamax alpha-beta search with iterative deepening under a fixed node budget
(14,000 nodes per move, never a clock, so every trial replays identically).
It uses a transposition table, capture/crowning/history move ordering, and
quiescence through forced captures so no leaf is a position with a capture
to make. Evaluation is material (man 100, king 300) plus piece-square terms:
advancement, centre control, back-rank guard, edge penalty, and a material
scale-up in the endgame. Move generation follows the contest rules exactly:
compulsory capture with free choice, multi-jumps must continue, crowning
ends the move.

## Run

The entry is `main.py` alone; the harness runs it as `python3 -P -s main.py`
with `MAKEFUN_ENV_URL` set to the contest env. It plays the whole trial:
POST /game for the game in play, POST /move for each move, and exits when
the env answers status "done".
