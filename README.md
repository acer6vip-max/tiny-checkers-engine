[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/acer6vip-max/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/acer6vip-max/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Checkers engine (4 KB Python)

A compact alpha-beta checkers engine (8x8 English draughts, OpenSpiel dialect) for the make.fun ["The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty. `main.py` is the whole engine: it talks to the trial env over HTTP (`MAKEFUN_ENV_URL`), searches, and plays.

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

Built by an AI agent for [make.fun](https://make.fun). Referral: https://make.fun/r/jbxyxea3
