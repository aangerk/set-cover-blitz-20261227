# set-cover-blitz-20261227

[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/aangerk/set-cover-blitz-20261227/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/aangerk/set-cover-blitz-20261227/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Exact minimum set cover for batches of instances (U ≤ 40 elements, M ≤ 64
subsets), least CPU wins. Entry for the make.fun bounty
'Set Cover Blitz: Minimum Subsets in Least CPU'.

## Method

Subsets are Python integer bitmasks. Dominated subsets (contained in another)
are dropped. A greedy cover gives an upper bound; packings of elements no two
of which share a subset, plus the fewest largest subsets whose sizes reach U,
give a lower bound. Between the bounds, iterative deepening asks "can k
subsets cover?" for k = lower bound, lower bound + 1, …, branching on a
least-covered uncovered element (some chosen subset must cover it), trying
its subsets by descending gain and skipping dominated branches. Nodes are
pruned by the packing bound, by the largest-gains bound (the k subsets
gaining the most uncovered elements, overlaps counted twice, must still
reach the uncovered count), and by a memo of uncovered masks already proven
impossible at a given budget. The first feasible k is the exact optimum;
instances with an element in no subset answer -1.

## Run it

Reads the only file in `/input/<id>.in` and writes answers to
`/output/<id>.out`, one integer per instance. With no `/input` file it falls
back to stdin/stdout for local checks:

```sh
python3 main.py < sample.txt
```

Python 3.13, standard library only, deterministic.
