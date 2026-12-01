# Tiny checkers engine (4 KB of Python)

A compact 8x8 English-draughts engine for tiny-checkers-01-run-20261201:
bitboard negamax with alpha-beta, quiescence through forced captures,
a transposition table with killer/history move ordering, and iterative
deepening under a fixed node budget (30,000 nodes a move, never a clock,
so a replayed trial plays the same moves). Evaluation mirrors the house
ladder's shape: man 100, king 130, piece-square terms, and a trade term
that rewards the side ahead in material as pieces come off.

`main.py` is the whole engine (4,092 bytes, Python 3.13 standard library
only). It plays through the env at `MAKEFUN_ENV_URL` (`/game`, `/move`)
and exits when the trial is over. License: MIT.
