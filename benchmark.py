"""Performance analysis of BFS / DFS / shortest path for growing networks.
Run:  python benchmark.py
Outputs: results/benchmark.csv and (if matplotlib is installed) PNG graphs."""
import csv
import os
import random
import statistics
import sys
import time
from social_network import algorithms as alg, generator

sys.setrecursionlimit(1_000_000)
SIZES = [100, 500, 1000, 5000, 10000, 20000, 50000]
RUNS = 5
os.makedirs("results", exist_ok=True)


def timeit(fn, *a):
    ts = []
    for _ in range(RUNS):
        t = time.perf_counter()
        fn(*a)
        ts.append(time.perf_counter() - t)
    return statistics.median(ts) * 1000  # ms


def run(kind, make):
    rows = []
    for n in SIZES:
        g = make(n)
        rnd = random.Random(7)
        users = g.users()
        pairs = [(rnd.choice(users), rnd.choice(users)) for _ in range(20)]
        row = {
            "graph": kind, "V": g.num_users(), "E": g.num_connections(),
            "bfs_ms": round(timeit(alg.bfs, g, 0), 3),
            "dfs_iter_ms": round(timeit(alg.dfs_iterative, g, 0), 3),
            "shortest_path_ms": round(timeit(lambda: [alg.shortest_path_bfs(g, a, b) for a, b in pairs]) / len(pairs), 4),
            "mutual_ms": round(timeit(lambda: [alg.mutual_connections(g, a, b) for a, b in pairs]) / len(pairs), 5),
        }
        rows.append(row)
        print(f"{kind:10s} V={row['V']:6d} E={row['E']:7d} BFS={row['bfs_ms']:9.3f}ms "
              f"DFS={row['dfs_iter_ms']:9.3f}ms ShortestPath={row['shortest_path_ms']:8.4f}ms")
    return rows


def main():
    rows = run("random", lambda n: generator.random_graph(n, 6, seed=1))
    rows += run("scale-free", lambda n: generator.scale_free_graph(n, 3, seed=1))
    with open("results/benchmark.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    print("Saved results/benchmark.csv")
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed - skipping plots (pip install matplotlib)")
        return
    for kind in ("random", "scale-free"):
        sub = [r for r in rows if r["graph"] == kind]
        x = [r["V"] + r["E"] for r in sub]
        plt.figure(figsize=(7, 4.5))
        plt.plot(x, [r["bfs_ms"] for r in sub], "o-", label="BFS")
        plt.plot(x, [r["dfs_iter_ms"] for r in sub], "s--", label="DFS")
        plt.xlabel("V + E")
        plt.ylabel("Time (ms)")
        plt.title(f"BFS vs DFS traversal time ({kind} network)")
        plt.grid(alpha=.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"results/bfs_vs_dfs_{kind}.png", dpi=130)
        plt.close()
    plt.figure(figsize=(7, 4.5))
    for kind in ("random", "scale-free"):
        sub = [r for r in rows if r["graph"] == kind]
        plt.plot([r["V"] for r in sub], [r["shortest_path_ms"] for r in sub], "o-", label=kind)
    plt.xlabel("Users (V)")
    plt.ylabel("Avg time per query (ms)")
    plt.title("Shortest path (BFS) query time")
    plt.grid(alpha=.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/shortest_path.png", dpi=130)
    plt.close()
    print("Saved plots in results/")


if __name__ == "__main__":
    main()
