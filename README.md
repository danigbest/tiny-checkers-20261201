# Tiny Checkers Engine — 1 December 2026

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/danigbest/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/danigbest/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## What this is

A checkers (English draughts) engine in a single `main.py` of 4,087 bytes,
written for the make.fun bounty "The strongest checkers engine in 4 KB of
Python". It plays 8x8 checkers in the OpenSpiel dialect against the house
ladder through the competition environment: Black moves first, 3-move ballot
openings, mandatory captures with multi-jumps, kinging, 40 plies without a
capture or 400 plies draws the game.

## How it works

- Bitboard move generation (32 dark squares), mandatory captures, multi-jump
  paths, kinging — verified move-for-move against the environment's own
  legal moves on 60+ positions with zero mismatches.
- Negamax alpha-beta with principal variation search, a transposition table
  (Zobrist hashing), killer-move and history ordering, and a capture
  extension (quiescence): quiet positions stop at depth 0, captures are
  always followed to the end of the sequence.
- Fixed node budget of 12,000 nodes per move — fully deterministic, no clock,
  no randomness, no model calls. Iterative deepening to depth 24 or until
  the budget runs out.
- Evaluation: material (man 100, king 170) plus piece-square tables for men
  (advancement, centre, back rank, edge) and kings (centralisation), with a
  trade bonus that grows as pieces leave the board.
- Local speed is about 35,000 nodes/second (CPython 3.12); a depth-7 search
  of a midgame position takes under a second.

`main.py` is the whole engine: Python 3.13, standard library only. It reads,
imports and runs no other file in this repository.

## Files

- `main.py` — the engine (4,087 bytes)
- `README.md` — this file
- `LICENSE` — MIT
