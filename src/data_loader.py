"""
Utility to load, generate, and manage datasets for Mini-Courier Planner.
"""

import json
import random
from typing import Tuple, List
from src.models import Parcel, Vehicle, RoadGraph


def load_dataset(filepath: str) -> Tuple[Vehicle, RoadGraph, List[Parcel]]:
    """Loads vehicle, graph, and parcels from a JSON file."""
    with open(filepath, 'r') as f:
        data = json.load(f)

    veh_data = data.get("vehicle", {"capacity": 20, "depot_id": "Hub"})
    vehicle = Vehicle(capacity=veh_data["capacity"], depot_id=veh_data.get("depot_id", "Hub"))

    graph = RoadGraph(is_directed=False)
    for n in data.get("nodes", []):
        graph.add_node(n["id"], n.get("x", 0.0), n.get("y", 0.0))

    for e in data.get("edges", []):
        graph.add_edge(e["u"], e["v"], float(e["weight"]))

    parcels = []
    for p in data.get("parcels", []):
        parcels.append(Parcel(
            parcel_id=p["parcel_id"],
            destination=p["destination"],
            weight=int(p["weight"]),
            value=int(p["value"]),
            deadline=int(p["deadline"])
        ))

    return vehicle, graph, parcels


def generate_synthetic_dataset(num_parcels: int, num_locations: int, vehicle_capacity: int, seed: int = 42) -> Tuple[Vehicle, RoadGraph, List[Parcel]]:
    """
    Generates a deterministic synthetic road graph and parcel list for benchmarking.
    """
    random.seed(seed)
    depot = "Hub"
    vehicle = Vehicle(capacity=vehicle_capacity, depot_id=depot)

    graph = RoadGraph()
    graph.add_node(depot, 0.0, 0.0)

    customer_nodes = [f"C{i+1}" for i in range(num_locations)]
    for node in customer_nodes:
        x = round(random.uniform(-20, 20), 2)
        y = round(random.uniform(-20, 20), 2)
        graph.add_node(node, x, y)

    # Connect nodes into connected planar-like network
    all_nodes = [depot] + customer_nodes
    for i in range(len(all_nodes)):
        # Connect to 2-4 nearest or neighboring nodes to ensure connectivity
        targets = random.sample(all_nodes, min(3, len(all_nodes)))
        for t in targets:
            if t != all_nodes[i]:
                x1, y1 = graph.coordinates[all_nodes[i]]
                x2, y2 = graph.coordinates[t]
                dist = round(((x1 - x2)**2 + (y1 - y2)**2)**0.5 + random.uniform(1.0, 3.0), 2)
                graph.add_edge(all_nodes[i], t, dist)

    # Ensure depot is connected to at least 3 nodes
    for c in customer_nodes[:min(3, len(customer_nodes))]:
        x1, y1 = graph.coordinates[depot]
        x2, y2 = graph.coordinates[c]
        dist = round(((x1 - x2)**2 + (y1 - y2)**2)**0.5, 2)
        graph.add_edge(depot, c, dist)

    parcels = []
    for i in range(num_parcels):
        dest = random.choice(customer_nodes)
        weight = random.randint(1, 15)
        value = random.randint(5, 50)
        deadline = random.choice([15, 30, 45, 60, 90, 120])
        parcels.append(Parcel(f"P{i+1:03d}", dest, weight, value, deadline))

    return vehicle, graph, parcels


def save_dataset(filepath: str, vehicle: Vehicle, graph: RoadGraph, parcels: List[Parcel], description: str = ""):
    nodes = [{"id": n, "x": graph.coordinates.get(n, (0,0))[0], "y": graph.coordinates.get(n, (0,0))[1]} for n in graph.get_nodes()]
    seen_edges = set()
    edges = []
    for u in graph.get_nodes():
        for v, w in graph.get_neighbors(u):
            pair = tuple(sorted([u, v]))
            if pair not in seen_edges:
                seen_edges.add(pair)
                edges.append({"u": u, "v": v, "weight": w})

    parcel_dicts = [
        {"parcel_id": p.parcel_id, "destination": p.destination, "weight": p.weight, "value": p.value, "deadline": p.deadline}
        for p in parcels
    ]

    data = {
        "description": description,
        "vehicle": {"capacity": vehicle.capacity, "depot_id": vehicle.depot_id},
        "nodes": nodes,
        "edges": edges,
        "parcels": parcel_dicts
    }

    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
