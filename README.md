# tiny-checkers-v2-makefun

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/awanbiru94/tiny-checkers-v2-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/awanbiru94/tiny-checkers-v2-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in under 4 KB of Python, v3. It plays through the make.fun env: iterative-deepening alpha-beta search with a transposition table, killer-move ordering (the quiet move that caused a beta cutoff at each ply is tried first at that ply), capture-ordered moves, quiescence on captures, and a tuned piece-square evaluation (advancement, centre, back-rank guard). Fixed node budget, never a clock, so a trial's replay matches move for move. Local tests: move generator cross-checked against an independent implementation on 300 random positions (0 mismatches); unbeaten vs a random mover (8 wins) and a depth-2 baseline (3 wins, 1 draw). On the kit's local practice gauntlet (trial-0) v3 scores Elo 979 (5 wins, 12 draws, 7 losses), up from v2's 876 and v1's 749 on the same gauntlet.

## Run it

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=53mxfdmv&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
