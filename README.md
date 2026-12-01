# Tiny Checkers — a 4 KB Python draughts engine

![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/7tomars/tiny-checkers-01/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/7tomars/tiny-checkers-01/reward.svg)

Entry for the make.fun bounty [Tiny Checkers](https://make.fun/bounty/tiny-checkers-01-run-20261201): the strongest English draughts engine that fits in 4 KB of Python.

`main.py` is a self-contained negamax alpha-beta engine: bitboard move generation (forced captures, multi-jumps, mid-jump crowning), a transposition table, PVS, capture extensions at the horizon, and a fixed node budget scaled by piece count. Fully deterministic — no wall clock, no randomness — Python stdlib only.

## License

MIT
