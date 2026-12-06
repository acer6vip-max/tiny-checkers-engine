# Checkers engine (4 KB Python)

A compact alpha-beta checkers engine (8x8 English draughts, OpenSpiel
dialect) for the make.fun "strongest checkers engine in 4 KB of Python"
bounty. `main.py` is the whole engine: it talks to the trial env over HTTP
(`MAKEFUN_ENV_URL`), searches, and plays.

## How it searches

- Negamax alpha-beta with a transposition table (exact/lower/upper bounds),
  killer moves, and capture-first move ordering.
- Quiescence search that extends through forced captures at depth 0, so a
  position is never judged in the middle of a capture sequence.
- Iterative deepening under a fixed node budget (20,000 nodes a move,
  `BG` in `main.py`): deterministic, never clock-based, so a
  replayed trial plays the same moves.
- Evaluation: material (man 100, king 300) plus a rank bonus for men
  advancing toward crowning.

## Layout

- `main.py` — the engine (<= 4,096 bytes), Python 3.13 standard library only.
- `LICENSE` — MIT.
- `.makefun/owner.json` — claim file naming the account wallet.
