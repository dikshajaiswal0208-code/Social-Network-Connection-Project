"""Undirected social graph using an adjacency list (dict of sets)."""


class Graph:
    def __init__(self):
        self.adj = {}  # user -> set(of friends)

    # ---------- construction ----------
    def add_user(self, u):
        self.adj.setdefault(u, set())

    def add_connection(self, u, v):
        if u == v:
            return
        self.add_user(u)
        self.add_user(v)
        self.adj[u].add(v)
        self.adj[v].add(u)

    def remove_connection(self, u, v):
        if u in self.adj and v in self.adj[u]:
            self.adj[u].discard(v)
            self.adj[v].discard(u)

    # ---------- queries ----------
    def users(self):
        return list(self.adj)

    def neighbors(self, u):
        return self.adj.get(u, set())

    def has_user(self, u):
        return u in self.adj

    def num_users(self):
        return len(self.adj)

    def num_connections(self):
        return sum(len(n) for n in self.adj.values()) // 2

    def degree(self, u):
        return len(self.adj[u])

    # ---------- file I/O ----------
    @classmethod
    def from_edge_list(cls, path):
        """Each line: 'userA userB'. Lines starting with # are ignored.
        A line with a single name adds an isolated user."""
        g = cls()
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                if len(parts) == 1:
                    g.add_user(parts[0])
                else:
                    g.add_connection(parts[0], parts[1])
        return g

    def save_edge_list(self, path):
        seen = set()
        with open(path, "w") as f:
            for u, nbrs in self.adj.items():
                if not nbrs:
                    f.write(f"{u}\n")
                for v in nbrs:
                    if (v, u) not in seen:
                        f.write(f"{u} {v}\n")
                        seen.add((u, v))

    def __repr__(self):
        return f"Graph(users={self.num_users()}, connections={self.num_connections()})"
