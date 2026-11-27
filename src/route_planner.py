"""
TSP Route Planner & Approximation Heuristics.
Phase 3: Route Maker and Graph Processing.
Implements Nearest-Neighbor TSP approximation and 2-Opt local search refinement.
"""

from typing import List, Dict, Tuple, Set


def solve_tsp_nearest_neighbor(
    start_node: str,
    delivery_nodes: List[str],
    dist_matrix: Dict[Tuple[str, str], float]
) -> Tuple[List[str], float]:
    """
    Nearest-Neighbor TSP Approximation Heuristic.
    Starts at start_node (Depot), greedily visits the closest unvisited delivery node,
    and returns to start_node at the end.

    Time Complexity: O(K^2), where K = len(delivery_nodes).
    Space Complexity: O(K).

    Returns:
        tour: Ordered list of nodes visited, e.g., ['Hub', 'C2', 'C1', 'C3', 'Hub'].
        total_distance: Total tour length.
    """
    # Remove duplicates and ensure start_node is not in unvisited
    unique_destinations = [n for n in set(delivery_nodes) if n != start_node]
    unvisited: Set[str] = set(unique_destinations)

    tour = [start_node]
    current = start_node
    total_distance = 0.0

    while unvisited:
        nearest = min(unvisited, key=lambda node: dist_matrix.get((current, node), float('inf')))
        edge_cost = dist_matrix.get((current, nearest), float('inf'))
        total_distance += edge_cost
        tour.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    # Return to depot
    return_cost = dist_matrix.get((current, start_node), float('inf'))
    total_distance += return_cost
    tour.append(start_node)

    return tour, total_distance


def two_opt_refinement(tour: List[str], dist_matrix: Dict[Tuple[str, str], float]) -> Tuple[List[str], float]:
    """
    Applies the 2-Opt local search heuristic to untangle route crossings and minimize tour distance.
    Repeatedly reverses 2-opt sub-tours if an improvement is found.
    """
    best_tour = list(tour)
    n = len(best_tour)
    if n <= 3:
        # Trivial tour
        cost = sum(dist_matrix.get((best_tour[i], best_tour[i+1]), 0.0) for i in range(n - 1))
        return best_tour, cost

    improved = True
    while improved:
        improved = False
        for i in range(1, n - 2):
            for j in range(i + 1, n - 1):
                A, B = best_tour[i - 1], best_tour[i]
                C, D = best_tour[j], best_tour[j + 1]

                current_cost = dist_matrix.get((A, B), float('inf')) + dist_matrix.get((C, D), float('inf'))
                new_cost = dist_matrix.get((A, C), float('inf')) + dist_matrix.get((B, D), float('inf'))

                if new_cost < current_cost - 1e-6:
                    # Reverse sub-segment from i to j
                    best_tour[i:j + 1] = reversed(best_tour[i:j + 1])
                    improved = True
                    break
            if improved:
                break

    # Recalculate total cost
    total_cost = sum(dist_matrix.get((best_tour[k], best_tour[k+1]), float('inf')) for k in range(len(best_tour) - 1))
    return best_tour, total_cost


def build_full_itinerary(tour: List[str], path_matrix: Dict[Tuple[str, str], List[str]]) -> List[str]:
    """
    Expands the high-level customer tour into the full turn-by-turn road node trajectory.
    """
    if not tour:
        return []
    full_path = []
    for i in range(len(tour) - 1):
        segment = path_matrix.get((tour[i], tour[i + 1]), [tour[i], tour[i + 1]])
        if i == 0:
            full_path.extend(segment)
        else:
            full_path.extend(segment[1:])  # avoid repeating the junction node
    return full_path
