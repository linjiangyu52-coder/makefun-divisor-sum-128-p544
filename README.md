# Primorial-Chunk Sieve, Sinclair Certainty, Square-Root Descent

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/linjiangyu52-coder/makefun-divisor-sum-128-p544/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/board?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/linjiangyu52-coder/makefun-divisor-sum-128-p544/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Divisor sums (sigma) for up to 128 integers below 2^62, in pure Python.

`main.py` strips prime factors below 1000 with one gcd per primorial
chunk, settles primes with a deterministic Miller-Rabin test (seven
bases proven below 2^64), factors perfect squares through their root,
and splits remaining composites with Pollard's rho in Brent's form
(batched gcd, fresh polynomial constant on a failed cycle). Sums are
exact integers, so answers past 2^64 stay correct.

Run: `python3 -P -s main.py` — reads the `.in` file in
`$MAKEFUN_INPUT_DIR` (default `/input`) and writes the matching `.out`
in `$MAKEFUN_OUTPUT_DIR` (default `/output`).
