"""
Dynamic Programming 0/1 Knapsack for Box Filling & Vehicle Loading.
Phase 2: Package Prioritization and Box Filling.
Includes DP table construction, optimal item backtracking, and comparison with Greedy approach.
"""

from typing import List, Tuple, Dict, Any
from src.models import Parcel


def knapsack_01_dp(parcels: List[Parcel], capacity: int) -> Tuple[int, List[Parcel], List[List[int]]]:
    """
    Solves 0/1 Knapsack problem using Dynamic Programming.
    
    Recurrence Relation:
        DP[i][w] = DP[i-1][w]                                    if wt[i-1] > w
        DP[i][w] = max(DP[i-1][w], DP[i-1][w - wt[i-1]] + val[i-1])  if wt[i-1] <= w

    Args:
        parcels: List of available parcels.
        capacity: Maximum weight capacity of the delivery vehicle.

    Returns:
        max_value: Maximum total priority/value obtainable.
        selected_parcels: The list of Parcel objects chosen in optimal packing.
        dp_table: Full 2D dynamic programming table (for demonstration/viva).
    """
    n = len(parcels)
    # Initialize DP table of size (n + 1) x (capacity + 1)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wt = parcels[i - 1].weight
        val = parcels[i - 1].value
        for w in range(capacity + 1):
            if wt <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - wt] + val)
            else:
                dp[i][w] = dp[i - 1][w]

    max_value = dp[n][capacity]

    # Backtracking to identify selected parcels
    selected_parcels: List[Parcel] = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            # Item i-1 was included
            selected_parcels.append(parcels[i - 1])
            w -= parcels[i - 1].weight

    selected_parcels.reverse()
    return max_value, selected_parcels, dp


def knapsack_greedy_heuristic(parcels: List[Parcel], capacity: int) -> Tuple[int, List[Parcel]]:
    """
    Greedy 0/1 Knapsack heuristic based on value-to-weight ratio.
    Used in Phase 4 for comparative correctness and performance analysis against DP.
    """
    sorted_parcels = sorted(parcels, key=lambda p: p.value / p.weight if p.weight > 0 else float('inf'), reverse=True)
    total_val = 0
    current_wt = 0
    chosen = []
    for p in sorted_parcels:
        if current_wt + p.weight <= capacity:
            chosen.append(p)
            current_wt += p.weight
            total_val += p.value
    return total_val, chosen


def format_dp_table_ascii(parcels: List[Parcel], dp: List[List[int]], max_cols: int = 15) -> str:
    """
    Formats the DP table into a human-readable string for console output and viva inspection.
    Truncates columns if capacity is very large.
    """
    n = len(parcels)
    cap = len(dp[0]) - 1
    display_cap = min(cap, max_cols)

    header = f"{'Item / W':<12}" + "".join([f"{w:>5}" for w in range(display_cap + 1)])
    if cap > display_cap:
        header += " ... (truncated)"
    lines = ["-" * len(header), header, "-" * len(header)]

    # Row 0
    row_0 = f"{'Base (0)':<12}" + "".join([f"{dp[0][w]:>5}" for w in range(display_cap + 1)])
    lines.append(row_0)

    for i in range(1, n + 1):
        p = parcels[i - 1]
        label = f"{p.parcel_id}(w={p.weight},v={p.value})"
        row_str = f"{label:<12}" + "".join([f"{dp[i][w]:>5}" for w in range(display_cap + 1)])
        lines.append(row_str)

    lines.append("-" * len(header))
    return "\n".join(lines)
