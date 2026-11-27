"""
Data models and graph definitions for the Mini-Courier Planner.
Phase 1: Courier Problem Design and Planning.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class Parcel:
    """
    Represents a parcel to be delivered.
    Attributes:
        parcel_id: Unique parcel identifier (e.g., 'P01')
        destination: Destination node ID in the graph (e.g., 'C1')
        weight: Weight of parcel in kg
        value: Priority score / monetary delivery reward (for Knapsack optimization)
        deadline: Delivery deadline in minutes or relative time slot (lower = more urgent)
    """
    parcel_id: str
    destination: str
    weight: int
    value: int
    deadline: int  # in minutes from trip start (e.g., 30, 60, 90)

    def __repr__(self) -> str:
        return (f"Parcel({self.parcel_id}, dest={self.destination}, "
                f"wt={self.weight}kg, val={self.value}, deadline={self.deadline}m)")


@dataclass
class Vehicle:
    """
    Represents the delivery courier vehicle / box.
    Attributes:
        capacity: Maximum weight capacity in kg
        depot_id: Origin and return hub ID (e.g., 'Hub')
    """
    capacity: int
    depot_id: str = "Hub"


class RoadGraph:
    """
    Adjacency list representation of a weighted undirected/directed road network.
    """
    def __init__(self, is_directed: bool = False):
        self.adj: Dict[str, List[Tuple[str, float]]] = {}
        self.coordinates: Dict[str, Tuple[float, float]] = {}
        self.is_directed: bool = is_directed

    def add_node(self, node_id: str, x: float = 0.0, y: float = 0.0) -> None:
        if node_id not in self.adj:
            self.adj[node_id] = []
            self.coordinates[node_id] = (x, y)

    def add_edge(self, u: str, v: str, weight: float) -> None:
        if u not in self.adj:
            self.add_node(u)
        if v not in self.adj:
            self.add_node(v)
        self.adj[u].append((v, weight))
        if not self.is_directed:
            self.adj[v].append((u, weight))

    def get_nodes(self) -> List[str]:
        return list(self.adj.keys())

    def get_neighbors(self, u: str) -> List[Tuple[str, float]]:
        return self.adj.get(u, [])
