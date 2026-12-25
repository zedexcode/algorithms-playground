import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sorting import quicksort, mergesort
from searching import binary_search
from graphs import bfs, dfs, dijkstra
from dp import fibonacci, knapsack
G = {"A":[("B",1),("C",4)], "B":[("C",2),("D",5)], "C":[("D",1)], "D":[]}
class T(unittest.TestCase):
    def test_sort(self):
        data=[5,2,9,1,7,2]
        self.assertEqual(quicksort(data), sorted(data))
        self.assertEqual(mergesort(data), sorted(data))
    def test_search(self):
        self.assertEqual(binary_search([1,3,5,7],5),2)
        self.assertEqual(binary_search([1,3,5,7],4),-1)
    def test_graphs(self):
        self.assertEqual(bfs(G,"A")[0],"A"); self.assertEqual(set(dfs(G,"A")),{"A","B","C","D"})
        self.assertEqual(dijkstra(G,"A")["D"],4)
    def test_dp(self):
        self.assertEqual(fibonacci(20),6765)
        self.assertEqual(knapsack([2,3,4],[3,4,5],5),7)
if __name__ == "__main__": unittest.main()
