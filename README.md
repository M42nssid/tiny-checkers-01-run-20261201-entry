# Tiny checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/M42nssid/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/M42nssid/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for the [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty: alpha-beta search with a transposition table, capture quiescence, move ordering and a material + piece-square evaluation, under a fixed node budget so every trial replays deterministically. `main.py` is the whole engine; it talks to the env alone and makes no model calls.

Run locally with the kit: `node cli/makefun.mjs grade-local --kit . --bot <repo> --driver process`
