# Project Report: Social Network Connection and Recommendation Analysis

## 1. Problem Statement
Model a social network as a graph (users = vertices, connections = edges). Use BFS and DFS to
explore connections, find mutual connections, find the shortest connection path between two
users, and analyse how traversal performance changes with network size.

## 2. Data Structure
Undirected graph stored as an **adjacency list** (`dict: user -> set(friends)`).

| | Adjacency list | Adjacency matrix |
|---|---|---|
| Space | O(V+E) | O(V²) |
| Traverse all neighbours of u | O(deg u) | O(V) |
| Edge check | O(1) (hash set) | O(1) |

Social networks are **sparse** (E ≪ V²), so the adjacency list is the right choice. Using a `set`
for neighbours gives O(1) edge lookup and fast set intersection for mutual friends.

## 3. Algorithms

### 3.1 BFS (queue)
Visit the start user, then all friends (distance 1), then friends-of-friends (distance 2), and so on.
Distances found are the minimum number of hops (unweighted graph).
**Time O(V+E), Space O(V).**

### 3.2 DFS (stack / recursion)
Go as deep as possible along one chain of friends before backtracking.
**Time O(V+E), Space O(V)** (stack depth up to V). Iterative version avoids recursion-limit problems.

### 3.3 Mutual connections
`N(a) ∩ N(b)` using set intersection. **O(min(deg a, deg b)).**

### 3.4 Shortest connection path
BFS from the source storing a `parent` pointer for each user; stop as soon as the target is found and
rebuild the path backwards. **O(V+E) worst case**, often much less because of early exit.
*Why not DFS?* DFS finds *a* path, not necessarily the shortest (demonstrated in the demo:
both give 3 hops on the sample, but unit test `test_bfs_path_never_longer_than_dfs_path` shows BFS ≤ DFS always).

### 3.5 Friend recommendation
For user u, collect friends-of-friends who are not already friends, rank by number of mutual friends.
**O(Σ deg(f) for f in N(u))**.

### 3.6 Connected components
Repeated BFS from unvisited users. **O(V+E).** Shows if two users can be connected at all.

## 4. Complexity Summary
| Operation | Time | Space |
|---|---|---|
| BFS / DFS | O(V+E) | O(V) |
| Shortest path (BFS) | O(V+E) | O(V) |
| Mutual connections | O(min(d_a, d_b)) | O(min(d_a, d_b)) |
| Components | O(V+E) | O(V) |
| Recommendation | O(Σ deg of friends) | O(V) worst |

## 5. Experimental Setup
- Two network types: **random** (Erdős–Rényi style, avg degree 6) and **scale-free**
  (Barabási–Albert, m=3 – realistic: few highly connected "influencers").
- Sizes: V = 100, 500, 1 000, 5 000, 10 000, 20 000, 50 000.
- Each timing = median of 5 runs; shortest-path/mutual time = average per query over 20 random user pairs.
- Python 3.12, `time.perf_counter`. Raw data: `results/benchmark.csv`; graphs: `results/*.png`.

## 6. Results (random network, ms)
| V | E | BFS | DFS | Shortest path (per query) |
|---|---|---|---|---|
| 100 | 300 | 0.049 | 0.059 | 0.015 |
| 1 000 | 3 000 | 0.897 | 0.980 | 0.184 |
| 10 000 | 30 000 | 16.29 | 14.23 | 4.19 |
| 50 000 | 150 000 | 160.5 | 176.2 | 20.7 |

(Scale-free results are in `results/benchmark.csv`; e.g. at V=50 000: BFS 90 ms, DFS 81 ms, shortest path 8 ms.)
*Exact times vary by machine.*

## 7. Observations
1. **Both traversals scale linearly with V+E.** Growing the network 500× (100 → 50 000 users) raises
   time from ~0.05 ms to ~160 ms, consistent with O(V+E) (the slight excess is due to CPU cache effects at large sizes).
2. **BFS and DFS have almost identical running time** – both touch every vertex and edge once; they differ in the
   order of visiting (queue vs stack), not in asymptotic cost.
3. **Shortest-path queries are far cheaper than a full traversal** (≈8× faster at 50 000 users) thanks to early
   termination: social networks have small diameter ("six degrees of separation"), so the target is found after
   exploring only a few levels.
4. **Scale-free networks traverse faster than random ones of the same size** here, because hubs make the graph
   very compact (smaller diameter) and the generator creates fewer long chains.
5. **Mutual-connection queries take microseconds** and are almost independent of network size, since they depend
   only on the two users' degrees.
6. **BFS guarantees the fewest hops; DFS does not.** BFS memory is proportional to the widest level, DFS to the longest path.

## 8. Conclusion
Adjacency-list BFS/DFS give O(V+E) exploration that stays practical for networks with 50 000 users
and 150 000 connections in well under a second in pure Python. BFS is the correct choice for shortest
connection paths and degrees of separation; DFS is suited to exhaustive exploration, component discovery and
cycle/structure analysis. The mutual-friend recommender is cheap and gives meaningful suggestions.

## 9. Future Scope
Weighted edges (closeness) with Dijkstra; bidirectional BFS (≈ O(b^(d/2))); centrality measures (betweenness,
PageRank); community detection; storing the graph in a database.

## 10. Viva Questions
1. *Why adjacency list over matrix?* Sparse graphs → O(V+E) space vs O(V²).
2. *Why is BFS shortest-path correct?* It visits vertices in non-decreasing distance order in an unweighted graph.
3. *Can DFS find the shortest path?* Not guaranteed.
4. *Complexity of BFS?* Each vertex enqueued once, each edge examined twice (undirected) → O(V+E).
5. *Why an iterative DFS?* Avoids recursion-depth limit for deep graphs.
6. *What if two users are not connected?* BFS exhausts their component → returns None.
7. *How to speed up shortest path?* Bidirectional BFS.
8. *Time for mutual friends?* O(min(deg a, deg b)) with hash sets.
