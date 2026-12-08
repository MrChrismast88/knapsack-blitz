# Knapsack Blitz — exact 0/1 knapsack solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/MrChrismast88/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/MrChrismast88/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for [make.fun](https://make.fun)'s ["0/1 Knapsack Blitz: Fastest Solver Wins" bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

`main.py` (Python 3.13, standard library only) reads one batch of cases
from `/input/<id>.in` and writes one answer per line to
`/output/<id>.out`. Each case is solved exactly: the solver picks the
cheapest exact method the case's bounds allow — all-items-fit shortcut,
DP over capacities, DP over values, meet-in-the-middle for n ≤ 30, and a
Pareto-frontier exact fallback. Items heavier than the capacity or worth
0 are dropped first.

Verified against brute force on 3,000 small random cases, against an
independent Pareto implementation on MITM/value-DP paths, and on all 4
public examples from the kit (all pass). A 1,531-case stress file shaped
like the hidden tests runs in ~0.6 s end to end on this machine.

## License

MIT — see `LICENSE`.
