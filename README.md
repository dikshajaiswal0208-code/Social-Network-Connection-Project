# Social Network Connection & Recommendation Analysis (DAA Project 4)

Users are **vertices**, connections are **edges** of an undirected graph (adjacency list).
Implements BFS, DFS, mutual connections, shortest connection path, friend recommendation,
and a performance analysis of traversal algorithms on networks of different sizes.

## Folder structure
```
social_network_project/
├── main.py                  # interactive menu (demo)
├── benchmark.py             # performance analysis -> results/
├── social_network/
│   ├── graph.py             # Graph class (adjacency list, file I/O)
│   ├── algorithms.py        # BFS, DFS, mutual, shortest path, recommend, components
│   └── generator.py         # random & scale-free network generators
├── data/sample_network.txt  # small sample network (14 users)
├── tests/test_algorithms.py # 10 unit tests
├── results/                 # benchmark.csv + graphs (generated)
├── REPORT.md                # full project report (theory, complexity, results, viva Q&A)
└── requirements.txt
```

## How to run (Python 3.8+)
```bash
python main.py                      # interactive demo with sample data
python main.py my_network.txt       # your own file (one "userA userB" per line)
python -m unittest discover -s tests -v   # run tests
pip install matplotlib              # optional, for graphs
python benchmark.py                 # regenerate results/ (takes ~1 minute)
```

## Features
| Requirement | Function |
|---|---|
| BFS traversal | `algorithms.bfs` |
| DFS traversal | `dfs_iterative`, `dfs_recursive` |
| Explore connections (degrees of separation) | `connections_within` |
| Mutual connections | `mutual_connections` |
| Shortest connection path | `shortest_path_bfs` (vs `path_dfs` for comparison) |
| Recommendation | `recommend_friends` (friends-of-friends ranked by mutual count) |
| Performance analysis | `benchmark.py` |

## Input format
```
# comment
Aman Riya      <- connection
Lonely         <- isolated user
```
