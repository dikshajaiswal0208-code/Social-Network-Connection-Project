"""Interactive menu for the Social Network Analysis project.
Usage: python main.py [edge_list_file]"""
import sys
import time
from social_network import Graph, algorithms as alg, generator

sys.setrecursionlimit(100000)

MENU = """
=== Social Network Analysis ===
1. Show network statistics
2. BFS traversal from a user
3. DFS traversal from a user (iterative + recursive)
4. Connections within k hops (degrees of separation)
5. Mutual connections of two users
6. Shortest connection path (BFS) vs DFS path
7. Friend recommendations
8. Connected components
9. Most connected users
10. Add a new connection
11. Generate random network & quick timing
0. Exit"""


def ask_user(g, prompt):
    while True:
        u = input(prompt).strip()
        if g.has_user(u):
            return u
        print("  User not found. Known users:", ", ".join(sorted(map(str, g.users()))))


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_network.txt"
    g = Graph.from_edge_list(path)
    print(f"Loaded {g}")
    while True:
        print(MENU)
        c = input("Choice: ").strip()
        if c == "0":
            break
        elif c == "1":
            for k, v in alg.network_stats(g).items():
                print(f"  {k}: {v}")
        elif c == "2":
            u = ask_user(g, "Start user: ")
            order, dist = alg.bfs(g, u)
            print("  BFS order:", " -> ".join(map(str, order)))
            print("  Distances:", dist)
        elif c == "3":
            u = ask_user(g, "Start user: ")
            print("  DFS (iterative):", " -> ".join(map(str, alg.dfs_iterative(g, u))))
            print("  DFS (recursive):", " -> ".join(map(str, alg.dfs_recursive(g, u))))
        elif c == "4":
            u = ask_user(g, "User: ")
            k = int(input("Max hops k: "))
            for d, vs in sorted(alg.connections_within(g, u, k).items()):
                print(f"  Degree {d}: {sorted(map(str, vs))}")
        elif c == "5":
            a = ask_user(g, "User 1: ")
            b = ask_user(g, "User 2: ")
            m = alg.mutual_connections(g, a, b)
            print(f"  Mutual connections ({len(m)}):", sorted(map(str, m)))
        elif c == "6":
            a = ask_user(g, "From: ")
            b = ask_user(g, "To: ")
            p = alg.shortest_path_bfs(g, a, b)
            if p is None:
                print("  No path: users are in different components.")
            else:
                print(f"  BFS shortest path ({len(p)-1} hops):", " -> ".join(map(str, p)))
                q = alg.path_dfs(g, a, b)
                print(f"  DFS path          ({len(q)-1} hops):", " -> ".join(map(str, q)))
        elif c == "7":
            u = ask_user(g, "User: ")
            recs = alg.recommend_friends(g, u)
            if not recs:
                print("  No recommendations.")
            for cand, n, via in recs:
                print(f"  {cand}: {n} mutual friend(s) {via}")
        elif c == "8":
            for i, comp in enumerate(alg.connected_components(g), 1):
                print(f"  Component {i} ({len(comp)}): {sorted(map(str, comp))}")
        elif c == "9":
            for u, d in alg.most_connected(g):
                print(f"  {u}: {d} connections")
        elif c == "10":
            a, b = input("User 1: ").strip(), input("User 2: ").strip()
            g.add_connection(a, b)
            print("  Added.", g)
        elif c == "11":
            n = int(input("Number of users: "))
            rg = generator.random_graph(n, 6, seed=1)
            t = time.perf_counter(); alg.bfs(rg, 0); tb = time.perf_counter() - t
            t = time.perf_counter(); alg.dfs_iterative(rg, 0); td = time.perf_counter() - t
            print(f"  {rg}: BFS {tb*1000:.2f} ms, DFS {td*1000:.2f} ms")
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
