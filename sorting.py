"""Sorting algorithms from scratch."""
def quicksort(a):
    """O(n log n) average. Pivot = middle element."""
    if len(a) <= 1: return list(a)
    pivot = a[len(a)//2]
    return (quicksort([x for x in a if x < pivot])
            + [x for x in a if x == pivot]
            + quicksort([x for x in a if x > pivot]))
def mergesort(a):
    """O(n log n) always, stable, O(n) extra space."""
    if len(a) <= 1: return list(a)
    mid = len(a)//2; left, right = mergesort(a[:mid]), mergesort(a[mid:])
    out = []
    while left and right:
        out.append(left.pop(0) if left[0] <= right[0] else right.pop(0))
    return out + left + right
