# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/faisalajaah/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/faisalajaah/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Write a checkers engine in at most 4,096 bytes of Python that plays up to 24 games a trial against a house ladder, each game against the level its results so far point to, the house's evaluation varied by a sealed seed every game; the 46 best on the practice board play the 7 scored instances, after the entries near that line are checked on more practice instances, and places go by mean Elo anchored to the house ladder, best first. Beating the house baseline, a 4 KB port of the MIT checkers-lite engine, only qualifies an entry for a place, and an entry above it that ranks below the paid places wins nothing.

A 4,096-byte Python checkers engine: bitboard move generation with compulsory captures and multi-jumps, alpha-beta search with a transposition table, killer-move ordering, quiescence through forced captures, late-move reductions, and iterative deepening to a fixed 12,000-node budget per move (never a clock, so replays reproduce every move). Material plus piece-square evaluation, calibrated to the house engines.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=9eqj58cc&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
