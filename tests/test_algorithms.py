import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from social_network import Graph, algorithms as alg, generator

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "sample_network.txt")


class TestAlgorithms(unittest.TestCase):
    def setUp(self):
        self.g = Graph.from_edge_list(DATA)

    def test_graph_size(self):
        self.assertEqual(self.g.num_users(), 14)
        self.assertEqual(self.g.num_connections(), 16)

    def test_bfs(self):
        order, dist = alg.bfs(self.g, "Aman")
        self.assertEqual(order[0], "Aman")
        self.assertEqual(len(order), 10)
        self.assertEqual(dist["Riya"], 1)
        self.assertEqual(dist["Rohit"], 2)
        self.assertEqual(dist["Anjali"], 3)
        self.assertNotIn("Dev", order)

    def test_dfs_covers_same_users(self):
        b, _ = alg.bfs(self.g, "Aman")
        self.assertEqual(set(b), set(alg.dfs_iterative(self.g, "Aman")))
        self.assertEqual(set(b), set(alg.dfs_recursive(self.g, "Aman")))

    def test_mutual(self):
        self.assertEqual(alg.mutual_connections(self.g, "Aman", "Simran"), {"Riya"})
        self.assertEqual(alg.mutual_connections(self.g, "Aman", "Rohit"), {"Karan", "Neha"})

    def test_shortest_path(self):
        p = alg.shortest_path_bfs(self.g, "Aman", "Rohit")
        self.assertEqual(len(p), 3)
        self.assertEqual((p[0], p[-1]), ("Aman", "Rohit"))
        self.assertIsNone(alg.shortest_path_bfs(self.g, "Aman", "Dev"))
        self.assertEqual(alg.shortest_path_bfs(self.g, "Aman", "Aman"), ["Aman"])

    def test_bfs_path_never_longer_than_dfs_path(self):
        g = generator.random_graph(300, 5, seed=3)
        for a, b in [(0, 100), (5, 250), (7, 77)]:
            p, q = alg.shortest_path_bfs(g, a, b), alg.path_dfs(g, a, b)
            if p:
                self.assertLessEqual(len(p), len(q))

    def test_components(self):
        sizes = sorted(len(c) for c in alg.connected_components(self.g))
        self.assertEqual(sizes, [1, 3, 10])

    def test_recommend(self):
        recs = alg.recommend_friends(self.g, "Aman")
        names = [r[0] for r in recs]
        self.assertEqual(recs[0][0], "Rohit")
        self.assertEqual(recs[0][1], 2)
        self.assertIn("Simran", names)
        self.assertNotIn("Riya", names)  # already a friend

    def test_connections_within(self):
        lv = alg.connections_within(self.g, "Aman", 1)
        self.assertEqual(set(lv[1]), {"Riya", "Karan", "Neha"})
        self.assertNotIn(2, lv)

    def test_generators(self):
        g1 = generator.random_graph(100, 6, seed=1)
        self.assertEqual((g1.num_users(), g1.num_connections()), (100, 300))
        self.assertEqual(generator.scale_free_graph(200, 3, seed=1).num_users(), 200)


if __name__ == "__main__":
    unittest.main()
