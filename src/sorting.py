"""
Sorting algorithms for parcel prioritization.
Phase 2: Package Prioritization and Box Filling.
Includes Merge Sort (stable, O(N log N)) and Quick Sort for comparative evaluation.
"""

from typing import List, Callable, Any
from src.models import Parcel


def merge_sort_parcels(parcels: List[Parcel], key: Callable[[Parcel], Any] = lambda p: (p.deadline, -p.value)) -> List[Parcel]:
    """
    Sort parcels using stable Merge Sort algorithm.
    Time Complexity: O(N log N) in all cases (Worst, Average, Best).
    Space Complexity: O(N) auxiliary space.
    Stability: Stable (preserves relative order of equal keys).
    """
    if len(parcels) <= 1:
        return list(parcels)

    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid], key=key)
    right = merge_sort_parcels(parcels[mid:], key=key)

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort_parcels(parcels: List[Parcel], key: Callable[[Parcel], Any] = lambda p: (p.deadline, -p.value)) -> List[Parcel]:
    """
    Sort parcels using Quick Sort algorithm with middle pivot selection.
    Time Complexity: Average O(N log N), Worst-case O(N^2).
    Space Complexity: O(log N) stack recursion depth.
    Stability: Unstable.
    """
    arr = list(parcels)

    def _quick_sort(items, low, high):
        if low < high:
            pi = _partition(items, low, high)
            _quick_sort(items, low, pi - 1)
            _quick_sort(items, pi + 1, high)

    def _partition(items, low, high):
        pivot = key(items[high])
        i = low - 1
        for j in range(low, high):
            if key(items[j]) <= pivot:
                i += 1
                items[i], items[j] = items[j], items[i]
        items[i + 1], items[high] = items[high], items[i + 1]
        return i + 1

    _quick_sort(arr, 0, len(arr) - 1)
    return arr
