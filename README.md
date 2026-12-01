# Tiny Checkers Engine

A checkers engine (8x8 English draughts) in one Python file under 4,096
bytes, standard library only. It plays the house ladder through the env at
`MAKEFUN_ENV_URL`.

How it plays: alpha-beta search with iterative deepening to a fixed node
budget (12,000 nodes a move, 30,000 with 10 or fewer pieces on the board),
a transposition table, capture-only quiescence past the search depth, and
move ordering (transposition move, captures by victim value, crowning).
Evaluation is material (man 100, king 165) plus piece-square terms: men
gain for advancing, kings for centralisation. Search is by fixed node
count, never by clock, so a replay plays the same moves.

Run: `python3 -P -s main.py` with `MAKEFUN_ENV_URL` set.
