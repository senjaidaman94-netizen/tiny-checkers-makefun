# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/senjaidaman94-netizen/tiny-checkers-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/senjaidaman94-netizen/tiny-checkers-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for make.fun's
"The strongest checkers engine in 4 KB of Python, 1 December 2026"
bounty (`tiny-checkers-01-run-20261201`, $250).

## How it works

`main.py` (4,040 bytes, Python 3.13, standard library only) is a single
self-contained engine:

- **Board:** 3 ints (bitboards for black, white, kings); square
  numbering as the house engine's (`sq = rank*4 + file//2`).
- **Rules:** 8x8 English draughts — mandatory captures, multi-jumps,
  kings moving one square any diagonal, men capturing forward only,
  a man crowned mid-jump stops (its turn ends).
- **Search:** negamax with alpha-beta pruning, iterative deepening
  (root moves re-ordered by score each iteration), a transposition
  table (per move), history heuristic, and capture quiescence.
  Fixed **12,000-node budget per move** — never by the clock, no
  randomness — so replays are deterministic.
- **Evaluation:** mirrors the house ladder's: material (man 100, king
  130) plus piece-square tables (man advance / centre / back-rank,
  king centrality) and a trade bonus `mat * (24 - pieces) // 96`.
- **Driver:** talks to the trial env at `MAKEFUN_ENV_URL` exactly as
  the official kit specifies: `POST /game {}` serves the game in
  play, `POST /move {"game": n, "move": "c3d4"}` plays a move. The
  position is the env's 32-letter board plus side to move; our colour
  comes from the answer's `colour` field, and the root moves are the
  env's own `legal_moves`, so every move sent is legal.

## Local verification

- Move generation perft from the start position: **7 / 49 / 302**
  (depth 1/2/3), the known English draughts values.
- Official `grade-local --driver process` (Python 3.13.18) on
  practice trial-0: **Elo 1188 (2W / 15D / 7L)**, replay **matched
  byte for byte** (deterministic), $0 model spend. Think time 335 s
  of the 360 s trial clock, max 0.65 s a move. Most games were draws
  against the top ladder levels (depth-8, 32k- and 125k-node engines).
- Local matches (10 games): this engine beats the previous entry
  (v1, Elo ~805-837) **5-0** (5 draws).

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

Without `MAKEFUN_ENV_URL` it exits 1: there is no env to talk to.
