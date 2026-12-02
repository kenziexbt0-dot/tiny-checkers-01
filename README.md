# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kenziexbt0-dot/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kenziexbt0-dot/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in a single 4,096-byte Python
file, built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python".

## How it plays

`main.py` is the whole engine: Python 3.13, standard library only, no
model calls, no other files read. It talks to the env at
`$MAKEFUN_ENV_URL` (`POST /game`, `/move`, `/resign`) and plays up to 24
games a trial against the house ladder.

- Bitboards (32 dark squares) with precomputed step/jump tables.
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (never a clock), so a replay plays the same moves.
- Quiescence through every forced capture; transposition table, killer
  moves, principal-variation search.
- Evaluation: material (man 100, king ~300) plus piece-square terms for
  men and kings and a term that rewards trading when ahead.
- Knows the house rules: mandatory captures, multi-jumps, crowning ends
  the move, 40 quiet plies draw, 400-ply cap.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py
```

## License

MIT, see `LICENSE`.
