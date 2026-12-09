"""Time a CPU-bound job four ways: one thread, 4 threads, 4 processes.

Run it on the normal build and the free-threaded build to compare:
  uv run --no-project -p 3.15  python code/bench_concurrency.py
  uv run --no-project -p 3.15t python code/bench_concurrency.py
"""

import sys
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

N = 4  # number of jobs and workers


def count_primes(limit: int) -> int:
    """Deliberately slow, pure-Python CPU work."""
    count = 0
    for n in range(2, limit):
        if all(n % d for d in range(2, int(n**0.5) + 1)):
            count += 1
    return count


def timed(label: str, run) -> float:
    start = time.perf_counter()
    results = run()
    elapsed = time.perf_counter() - start
    print(f"{label:<12} {elapsed:6.2f} s   {results}")
    return elapsed


def main() -> None:
    limits = [600_000] * N
    gil = sys._is_gil_enabled() if hasattr(sys, "_is_gil_enabled") else True
    print(f"Python {sys.version.split()[0]}, GIL {'on' if gil else 'off'}")
    timed("sequential", lambda: [count_primes(x) for x in limits])
    with ThreadPoolExecutor(N) as pool:
        timed("4 threads", lambda: list(pool.map(count_primes, limits)))
    with ProcessPoolExecutor(N) as pool:
        timed("4 processes", lambda: list(pool.map(count_primes, limits)))


if __name__ == "__main__":
    main()
