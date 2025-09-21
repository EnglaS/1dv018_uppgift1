# --- make src importable ---
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
# ---------------------------

import csv  # noqa: E402
import random  # noqa: E402
import statistics as stats  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

from algods.unionfind_quickfind import QuickFindUF  # noqa: E402
from algods.unionfind_quickunion import UnionFind  # noqa: E402

RND_SEED = 42
OUT = Path("notebooks") / "unionfind_results.csv"

# Balans: samma grid för båda algoritmerna (få, men informativa punkter)
N_VALUES = [1_000, 5_000, 10_000, 20_000]
UNION_RATIOS = [0.3, 0.6]     # två lägen: läs-tungt vs write/union-tungt
REPEATS = 3

# Antal operationer växer försiktigt med n (Quick-Find vänligt men jämförbart)
def ops_for(n: int) -> int:
    return max(2_000, n // 5)  # t.ex. 1_000→2_000 ops, 20_000→4_000 ops

# (valfritt) extra grid för den snabba varianten – för att visa skalning
UF_EXTRA_N = [50_000, 100_000]  # körs bara för UnionFind, tagga separat


def run_once(UF, n: int, ops: int, ratio_union: float) -> float:
    random.seed(RND_SEED)
    uf = UF(n)
    start = time.perf_counter()
    for _ in range(ops):
        p, q = random.randrange(n), random.randrange(n)
        if random.random() < ratio_union:
            uf.union(p, q)
        else:
            uf.connected(p, q)
    return time.perf_counter() - start


def measure_grid(UF, n_values, tag: str, repeats=REPEATS):
    rows = []
    for n in n_values:
        for r in UNION_RATIOS:
            ops = ops_for(n)
            times = [run_once(UF, n, ops, r) for _ in range(repeats)]
            row = {
                "algo": UF.__name__,
                "grid": tag,
                "n": n,
                "ops": ops,
                "ratio_union": r,
                "repeats": repeats,
                "time_s_mean": stats.mean(times),
                "time_s_std": stats.pstdev(times),
                "time_per_op_ns": stats.mean(times) * 1e9 / ops,
                "ops_per_sec": ops / stats.mean(times),
            }
            rows.append(row)
            print(f"{row['algo']:<22} grid={tag:<6} n={n:>6} ops={ops:>6} "
                  f"union={int(r*100):>2}%  →  {row['time_s_mean']:.3f}s")
    return rows


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    all_rows = []

    # Gemensam, rättvis grid för båda
    all_rows += measure_grid(QuickFindUF, N_VALUES, tag="common")
    all_rows += measure_grid(UnionFind,   N_VALUES, tag="common")

    # (Valfritt) extra skalnings-grid för den snabba
    all_rows += measure_grid(UnionFind, UF_EXTRA_N, tag="uf-extra")

    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(all_rows[0].keys()))
        w.writeheader()
        w.writerows(all_rows)

    print(f"\nSaved → {OUT}")