"""Searching algorithms."""
def binary_search(a, target):
    """Index of target in sorted list a, or -1. O(log n)."""
    lo, hi = 0, len(a)-1
    while lo <= hi:
        mid = (lo+hi)//2
        if a[mid] == target: return mid
        if a[mid] < target: lo = mid+1
        else: hi = mid-1
    return -1
