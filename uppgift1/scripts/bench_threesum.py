import csv
import pathlib
import random
import statistics as stats
import sys
import time
from pathlib import Path
from typing import Callable, List  # noqa: UP035

# --- make src importable ---
ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
# ---------------------------

from algods.threesum import threesum_bruteforce, threesum_two_pointers  # noqa: E402, I001


RND_SEED = 1234
OUT = Path("notebooks") / "threesum_results.csv"

# Begränsa N så att det går snabbt i Python
BRUTE_N = [60, 90, 120, 150]                 # O(N^3)
FAST_N  = [500, 1000, 2000, 3000, 4000]      # O(N^2)
REPEATS = 3

def make_data(n: int):
    # större spann => färre dubbletter när N ökar
    random.seed(RND_SEED + n)
    span = 10 * n              # t.ex. ±(10*n)
    return [random.randint(-span, span) for _ in range(n)]

def time_fn(fn: Callable[[List[int]], List[List[int]]], data: List[int]) -> tuple[float, int]:  # noqa: UP006
    t0 = time.perf_counter()
    sol = fn(data)
    t1 = time.perf_counter()
    return (t1 - t0), len(sol)

def measure(label: str, fn: Callable[[List[int]], List[List[int]]], n_values: List[int], repeats: int):  # noqa: E501, UP006
    rows = []
    for n in n_values:
        data = make_data(n)
        times, counts = [], []
        for _ in range(repeats):
            t, c = time_fn(fn, data)
            times.append(t); counts.append(c)  # noqa: E702
        row = {
            "algo": label,
            "n": n,
            "repeats": repeats,
            "solutions_mean": stats.mean(counts),
            "solutions_std": stats.pstdev(counts),
            "time_s_mean": stats.mean(times),
            "time_s_std": stats.pstdev(times),
        }
        rows.append(row)
        print(f"{label:<20} n={n:>5}  →  {row['time_s_mean']:.3f}s, solutions≈{row['solutions_mean']:.1f}")  # noqa: E501
    return rows

if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    all_rows = []
    all_rows += measure("ThreeSumBruteForce", threesum_bruteforce, BRUTE_N, REPEATS)
    all_rows += measure("ThreeSumTwoPointers", threesum_two_pointers, FAST_N, REPEATS)

    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(all_rows[0].keys()))
        w.writeheader(); w.writerows(all_rows)
    print(f"\nSaved → {OUT}")