"""Dynamic programming classics."""
from functools import lru_cache
@lru_cache(maxsize=None)
def fibonacci(n):
    """Memoized Fibonacci, O(n)."""
    return n if n < 2 else fibonacci(n-1) + fibonacci(n-2)
def knapsack(weights, values, capacity):
    """0/1 knapsack max value, O(n * capacity)."""
    dp = [0]*(capacity+1)
    for w, v in zip(weights, values):
        for c in range(capacity, w-1, -1):
            dp[c] = max(dp[c], dp[c-w]+v)
    return dp[capacity]
