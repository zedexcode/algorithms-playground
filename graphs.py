"""Graph traversal and shortest paths. Graphs are dicts: node -> [(neighbour, weight)]."""
import collections, heapq
def bfs(graph, start):
    seen, order, q = {start}, [], collections.deque([start])
    while q:
        node = q.popleft(); order.append(node)
        for nb, _ in graph.get(node, []):
            if nb not in seen: seen.add(nb); q.append(nb)
    return order
def dfs(graph, start):
    seen, order = set(), []
    def visit(node):
        seen.add(node); order.append(node)
        for nb, _ in graph.get(node, []):
            if nb not in seen: visit(nb)
    visit(start); return order
def dijkstra(graph, start):
    dist = {start: 0}; pq = [(0, start)]
    while pq:
        d, node = heapq.heappop(pq)
        if d > dist.get(node, float("inf")): continue
        for nb, w in graph.get(node, []):
            nd = d + w
            if nd < dist.get(nb, float("inf")):
                dist[nb] = nd; heapq.heappush(pq, (nd, nb))
    return dist
