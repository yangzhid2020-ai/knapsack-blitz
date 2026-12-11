# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun · 0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/yangzhid2020-ai/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/yangzhid2020-ai/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An entry for make.fun's "0/1 Knapsack Blitz" bounty: an exact solver in
Python 3.13, standard library only. It reads the batch in `/input/<id>.in`
and writes one maximum value per case to `/output/<id>.out`.

Per case it picks the method the case's bound makes fast: take everything
when total usable weight fits; meet-in-the-middle with dominance pruning for
small n; DP over capacity when n x W is small; DP over value (minimum weight)
when n x total value is small. The DP inner loops run as list comprehensions
over slices, so the 2,000,000-cell cases finish in well under a second.

MIT licensed.
