# algorithms-playground

Classic algorithms implemented from scratch with tests and complexity notes —
a learning repo. Each module explains the idea, the time/space complexity,
and when you would actually use it.

| Module | Algorithms | Complexity |
|---|---|---|
| `sorting.py` | quicksort, mergesort | O(n log n) avg |
| `searching.py` | binary search | O(log n) |
| `graphs.py` | BFS, DFS, Dijkstra | O(V+E), Dijkstra O(E log V) |
| `dp.py` | fibonacci (memo), knapsack 0/1 | O(n), O(nW) |

## Run tests
```bash
python3 -m unittest discover -s tests
```
MIT licensed.
