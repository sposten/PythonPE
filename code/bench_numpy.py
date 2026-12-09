"""Sum of squares of 5 million numbers, three ways.

  uv run --no-project -p 3.15 --with numpy python code/bench_numpy.py
"""

import timeit

import numpy as np

N = 5_000_000
values = list(range(N))
array = np.arange(N, dtype=np.float64)


def loop() -> float:
    total = 0.0
    for v in values:
        total += v * v
    return total


def builtin() -> float:
    return float(sum(v * v for v in values))


def vectorized() -> float:
    return float(np.dot(array, array))


for name, fn in [("for loop", loop), ("sum(generator)", builtin), ("numpy dot", vectorized)]:
    best = min(timeit.repeat(fn, number=1, repeat=3))  # best of 3 runs, in seconds
    print(f"{name:<15} {best * 1000:8.1f} ms   result {fn():.6e}")
