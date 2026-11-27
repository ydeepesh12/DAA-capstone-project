"""
Graph Processing & Shortest Path Computation using Dijkstra's Algorithm.
Phase 3: Route Maker and Graph Processing.
Computes point-to-point shortest paths, distances, and road paths.
"""

import heapq
from typing import Dict, List, Tuple, Optional
from src.models import RoadGraph


def dijkstra_shortest_path(graph: RoadGraph, start_node: str) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """
    Dijkstra's Single-Source Shortest Path algorithm using a Min-Heap (Priority Queue).
    Time Complexity: O((V + E) log V)
    Space Complexity: O(V)
    
    Args:
        graph: The road network graph.
        start_node: Origin node identifier.
        
    Returns:
        distances: Dictionary mapping node_id -> minimum distance from start_node.
        predecessors: Dictionary mapping node_id -> previous node along the shortest path.
    """
    distances: Dict[str, float] = {node: float('inf') for node in graph.get_nodes()}
    predecessors: Dict[str, Optional[str]] = {node: None for node in graph.get_nodes()}

    if start_node not in distances:
        distances[start_node] = 0.0

    distances[start_node] = 0.0
    pq: List[Tuple[float, str]] = [(0.0, start_node)]

    while pq:
        curr_dist, curr_node = heapq.heappop(pq)

        if curr_dist > distances[curr_node]:
            continue

        for neighbor, weight in graph.get_neighbors(curr_node):
            distance = curr_dist + weight
            if distance < distances.get(neighbor, float('inf')):
                distances[neighbor] = distance
                predecessors[neighbor] = curr_node
                heapq.heappush(pq, (distance, neighbor))

    return distances, predecessors


def reconstruct_path(predecessors: Dict[str, Optional[str]], target_node: str) -> List[str]:
    """
    Reconstructs the shortest path from start_node to target_node using predecessor pointers.
    """
    path = []
    curr: Optional[str] = target_node
    while curr is not None:
        path.append(curr)
        curr = predecessors.get(curr)
    path.reverse()
    return path


def compute_all_pairs_distance_matrix(graph: RoadGraph, target_nodes: List[str]) -> Tuple[Dict[Tuple[str, str], float], Dict[Tuple[str, str], List[str]]]:
    """
    Computes all-pairs shortest distances and physical route paths between a subset of nodes.
    Runs Dijkstra from each target node.
    """
    dist_matrix: Dict[Tuple[str, str], float] = {}
    path_matrix: Dict[Tuple[str, str], List[str]] = {}

    for u in target_nodes:
        distances, predecessors = dijkstra_shortest_path(graph, u)
        for v in target_nodes:
            dist_matrix[(u, v)] = distances.get(v, float('inf'))
            path_matrix[(u, v)] = reconstruct_path(predecessors, v)

    return dist_matrix, path_matrix
