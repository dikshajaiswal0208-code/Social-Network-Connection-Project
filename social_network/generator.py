"""Random social-network generators used for benchmarking."""
import random
from .graph import Graph


def random_graph(n, avg_degree=6, seed=None):
    """Erdos-Renyi style graph with about n*avg_degree/2 edges."""
    rnd = random.Random(seed)
    g = Graph()
    for i in range(n):
        g.add_user(i)
    target = n * avg_degree // 2
    edges = 0
    while edges < target:
        a, b = rnd.randrange(n), rnd.randrange(n)
        if a != b and b not in g.adj[a]:
            g.add_connection(a, b)
            edges += 1
    return g


def scale_free_graph(n, m=3, seed=None):
    """Barabasi-Albert preferential attachment: realistic social network
    with a few highly connected 'influencers'."""
    rnd = random.Random(seed)
    g = Graph()
    m = max(1, min(m, n - 1))
    for i in range(m + 1):          # small fully connected core
        for j in range(i):
            g.add_connection(i, j)
    pool = [u for u in g.users() for _ in range(g.degree(u))]
    for new in range(m + 1, n):
        targets = set()
        while len(targets) < m:
            targets.add(rnd.choice(pool))
        for t in targets:
            g.add_connection(new, t)
            pool.extend([new, t])
    return g
