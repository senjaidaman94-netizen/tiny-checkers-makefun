# Tiny Checkers Engine

A checkers engine in 4 KB of Python for make.fun's
"The strongest checkers engine in 4 KB of Python, 1 December 2026"
bounty (`tiny-checkers-01-run-20261201`, $250).

## How it works

`main.py` (4,040 bytes, Python 3.13, standard library only) is a single
self-contained engine:

- **Board:** 3 ints (bitboards for black, white, kings); square
  numbering as the house engine's (`sq = rank*4 + file//2`, rank 0 =
  rank 1, Black moves to rising rank, crowns on sq >= 28).
- **Rules:** 8x8 English draughts — mandatory captures, multi-jumps,
  kings moving one square any diagonal, men capturing forward only, and
  a man crowned mid-jump stops (its turn ends).
- **Search:** negamax with alpha-beta pruning, iterative deepening
  (root moves re-ordered by score each iteration), a transposition
  table (per move), history heuristic, and capture quiescence. The
  search is capped by a fixed **12,000-node budget per move** — never
  by the clock and with no randomness — so replays are deterministic.
- **Evaluation:** mirrors the house ladder's: material (man 100, king
  130) plus piece-square tables (man advance / centre / back-rank,
  king centrality) and a trade bonus `mat * (24 - pieces) // 96`.
- **Driver:** talks to the trial env at `MAKEFUN_ENV_URL` exactly as
  the official kit specifies: `POST /game {}` serves the game in
  play, `POST /move {"game": n, "move": "c3d4"}` plays a move. The
  position is the env's 32-letter board plus side to move and the
  no-capture count; our colour comes from the answer's `colour`
  field, and the root moves are the env's own `legal_moves`, so every
  move sent is legal by construction.

## Local verification

- Move generation perft from the start position: **7 / 49 / 302**
  (depth 1/2/3), the known English draughts values.
- Official `grade-local --driver process` (Python 3.13.18, kit
  verified) on practice trial-0: **Elo 1188 (2W / 15D / 7L)**,
  replay **matched byte for byte** (deterministic), $0 model spend.
  Think time 335 s of the 360 s trial clock, max 0.65 s a move.
  Most games were draws against the top ladder levels (depth-8,
  32k- and 125k-node engines).
- Local matches (10 games, 5 ballots x both colours, same 12k
  budget): this engine beats the previous entry (v1, Elo ~805-837)
  **5-0** (5 draws).

## What did not help (measured, then reverted)

- A transposition table kept across moves (only non-mate scores):
  lost a 10-game local match 0-2 to the per-move table version.
- Larger node budgets were not tried at grade-local: the 12k
  budget already uses 335 s of the 360 s clock, so a bigger budget
  would time out.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

Without `MAKEFUN_ENV_URL` it exits 1: there is no env to talk to.
