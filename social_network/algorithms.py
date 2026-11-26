"""Graph algorithms for social network analysis.

V = number of users (vertices), E = number of connections (edges).
"""
from collections import deque


# ---------------------------------------------------------------- BFS
def bfs(g, start):
    """Breadth-first traversal. Returns (visit_order, distance dict).
    Time O(V+E), Space O(V)."""
    visited = {start}
    dist = {start: 0}
    order = []
    q = deque([start])
    while q:
        u = q.popleft()
        order.append(u)
        for v in g.neighbors(u):
            if v not in visited:
                visited.add(v)
                dist[v] = dist[u] + 1
                q.append(v)
    return order, dist


# ---------------------------------------------------------------- DFS
def dfs_iterative(g, start):
    """Depth-first traversal using an explicit stack (safe for large graphs).
    Time O(V+E), Space O(V)."""
    visited = set()
    order = []
    stack = [start]
    while stack:
        u = stack.pop()
        if u in visited:
            continue
        visited.add(u)
        order.append(u)
        for v in g.neighbors(u):
            if v not in visited:
                stack.append(v)
    return order


def dfs_recursive(g, start):
    """Classic recursive DFS. Depth can reach V, so Python's recursion
    limit applies for very large graphs."""
    visited = set()
    order = []

    def visit(u):
        visited.add(u)
        order.append(u)
        for v in g.neighbors(u):
            if v not in visited:
                visit(v)

    visit(start)
    return order


# ------------------------------------------------- connection exploration
def connections_within(g, user, k):
    """Users reachable within k hops, grouped by degree of connection (BFS)."""
    _, dist = bfs(g, user)
    levels = {}
    for v, d in dist.items():
        if 0 < d <= k:
            levels.setdefault(d, []).append(v)
    return levels


def mutual_connections(g, a, b):
    """Common friends of a and b. O(min(deg a, deg b)) with set intersection."""
    return g.neighbors(a) & g.neighbors(b)


def shortest_path_bfs(g, src, dst):
    """Shortest path (fewest hops) between two users using BFS with parents.
    Returns list of users or None if not connected. O(V+E)."""
    if src == dst:
        return [src]
    parent = {src: None}
    q = deque([src])
    while q:
        u = q.popleft()
        for v in g.neighbors(u):
            if v not in parent:
                parent[v] = u
                if v == dst:  # early exit
                    path = [v]
                    while parent[path[-1]] is not None:
                        path.append(parent[path[-1]])
                    return path[::-1]
                q.append(v)
    return None


def path_dfs(g, src, dst):
    """Any path found by DFS (NOT necessarily shortest) - used for comparison."""
    parent = {src: None}
    stack = [src]
    while stack:
        u = stack.pop()
        if u == dst:
            path = [u]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            return path[::-1]
        for v in g.neighbors(u):
            if v not in parent:
                parent[v] = u
                stack.append(v)
    return None


def connected_components(g):
    """List of components (each a list of users). O(V+E)."""
    seen = set()
    comps = []
    for u in g.users():
        if u not in seen:
            order, _ = bfs(g, u)
            seen.update(order)
            comps.append(order)
    return comps


# ------------------------------------------------------- recommendation
def recommend_friends(g, user, top_k=5):
    """Suggest friends-of-friends ranked by number of mutual connections.
    Returns list of (candidate, mutual_count, mutual_list)."""
    friends = g.neighbors(user)
    counts = {}
    for f in friends:
        for fof in g.neighbors(f):
            if fof != user and fof not in friends:
                counts.setdefault(fof, []).append(f)
    ranked = sorted(counts.items(), key=lambda kv: (-len(kv[1]), str(kv[0])))
    return [(c, len(m), sorted(m, key=str)) for c, m in ranked[:top_k]]


# ------------------------------------------------------------ statistics
def network_stats(g):
    comps = connected_components(g)
    n = g.num_users()
    degs = [g.degree(u) for u in g.users()]
    return {
        "users": n,
        "connections": g.num_connections(),
        "avg_degree": round(sum(degs) / n, 2) if n else 0,
        "max_degree": max(degs) if degs else 0,
        "components": len(comps),
        "largest_component": max(len(c) for c in comps) if comps else 0,
    }


def most_connected(g, top_k=5):
    return sorted(((u, g.degree(u)) for u in g.users()), key=lambda x: -x[1])[:top_k]
