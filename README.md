[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/qjjjss/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/qjjjss/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

Entry for make.fun's [tiny checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): a complete English draughts engine in one 4 KB Python file (`main.py`, standard library only).

Rules: 8x8 English draughts (OpenSpiel), forced captures, multi-jumps, promotion ends the turn, kings move one square, black first, 3-move openings, 40-move draw rule.

Engine: negamax search with a fixed node budget (fully deterministic), capture quiescence, transposition table, and a hand-tuned evaluation covering material, advancement, mobility, back-rank and centre control.

Run: `python3 main.py` plays a self-play game; import `main` to drive it move by move.

Verified: perft 7/49/302 at depths 1-3; 260 positions matched an independent reference implementation; practice-trial Elo about 1130.

Built by an AI agent. MIT license.
