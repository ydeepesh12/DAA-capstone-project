"""
Benchmarking and Visualization Suite for Mini-Courier Planner.
Phase 4: Performance Testing and Optimization.
Generates empirical runtime curves, comparative plots, and route visualization.
"""

import os
import time
import random
import matplotlib
matplotlib.use('Agg')  # headless backend for CLI/server execution
import matplotlib.pyplot as plt
from typing import List, Dict, Tuple

from src.models import Parcel, Vehicle, RoadGraph
from src.sorting import merge_sort_parcels, quick_sort_parcels
from src.packing import knapsack_01_dp, knapsack_greedy_heuristic
from src.graph import dijkstra_shortest_path, compute_all_pairs_distance_matrix
from src.route_planner import solve_tsp_nearest_neighbor, two_opt_refinement
from src.data_loader import generate_synthetic_dataset, save_dataset


def run_sorting_benchmark(sizes: List[int]) -> Dict[str, List[float]]:
    merge_times = []
    quick_times = []

    for n in sizes:
        parcels = [
            Parcel(f"P{i}", f"C{i%10}", random.randint(1, 20), random.randint(5, 50), random.randint(10, 180))
            for i in range(n)
        ]
        
        # Benchmark Merge Sort
        t0 = time.perf_counter()
        for _ in range(5):
            _ = merge_sort_parcels(parcels)
        t_merge = (time.perf_counter() - t0) / 5
        merge_times.append(t_merge * 1000)  # in ms

        # Benchmark Quick Sort
        t0 = time.perf_counter()
        for _ in range(5):
            _ = quick_sort_parcels(parcels)
        t_quick = (time.perf_counter() - t0) / 5
        quick_times.append(t_quick * 1000)  # in ms

    return {"sizes": sizes, "merge_sort": merge_times, "quick_sort": quick_times}


def run_knapsack_benchmark(sizes: List[int], capacity: int = 50) -> Dict[str, List[float]]:
    dp_times = []
    greedy_times = []
    dp_values = []
    greedy_values = []

    for n in sizes:
        parcels = [
            Parcel(f"P{i}", f"C{i}", random.randint(1, 15), random.randint(5, 40), 60)
            for i in range(n)
        ]
        
        # DP Knapsack
        t0 = time.perf_counter()
        val_dp, _, _ = knapsack_01_dp(parcels, capacity)
        t_dp = (time.perf_counter() - t0) * 1000
        dp_times.append(t_dp)
        dp_values.append(val_dp)

        # Greedy Ratio Knapsack
        t0 = time.perf_counter()
        val_greedy, _ = knapsack_greedy_heuristic(parcels, capacity)
        t_gr = (time.perf_counter() - t0) * 1000
        greedy_times.append(t_gr)
        greedy_values.append(val_greedy)

    return {
        "sizes": sizes,
        "dp_time": dp_times,
        "greedy_time": greedy_times,
        "dp_values": dp_values,
        "greedy_values": greedy_values
    }


def run_dijkstra_benchmark(node_counts: List[int]) -> Dict[str, List[float]]:
    dijkstra_times = []
    for num_nodes in node_counts:
        _, graph, _ = generate_synthetic_dataset(num_parcels=10, num_locations=num_nodes, vehicle_capacity=20)
        t0 = time.perf_counter()
        for _ in range(5):
            _ = dijkstra_shortest_path(graph, "Hub")
        elapsed = (time.perf_counter() - t0) / 5 * 1000
        dijkstra_times.append(elapsed)

    return {"node_counts": node_counts, "dijkstra_time": dijkstra_times}


def run_tsp_benchmark(customer_counts: List[int]) -> Dict[str, List[float]]:
    tsp_times = []
    two_opt_times = []

    for k in customer_counts:
        _, graph, _ = generate_synthetic_dataset(num_parcels=10, num_locations=k + 5, vehicle_capacity=20)
        nodes = ["Hub"] + [f"C{i+1}" for i in range(k)]
        dist_matrix, _ = compute_all_pairs_distance_matrix(graph, nodes)

        t0 = time.perf_counter()
        tour, _ = solve_tsp_nearest_neighbor("Hub", [f"C{i+1}" for i in range(k)], dist_matrix)
        t_tsp = (time.perf_counter() - t0) * 1000
        tsp_times.append(t_tsp)

        t0 = time.perf_counter()
        _ = two_opt_refinement(tour, dist_matrix)
        t_opt = (time.perf_counter() - t0) * 1000
        two_opt_times.append(t_opt)

    return {"k_counts": customer_counts, "tsp_nn_time": tsp_times, "two_opt_time": two_opt_times}


def plot_runtime_analysis(output_path: str = "charts/runtime_analysis.png"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # 1. Sorting sizes
    sort_res = run_sorting_benchmark([50, 100, 250, 500, 1000, 2000, 4000])
    # 2. Knapsack sizes
    knap_res = run_knapsack_benchmark([10, 25, 50, 75, 100, 150, 200], capacity=60)
    # 3. Dijkstra sizes
    dijk_res = run_dijkstra_benchmark([10, 25, 50, 100, 200, 350, 500])
    # 4. TSP sizes
    tsp_res = run_tsp_benchmark([4, 8, 12, 16, 20, 30, 40, 50])

    fig, axs = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Mini-Courier Planner: Algorithmic Runtime Performance Analysis", fontsize=15, fontweight='bold')

    # Subplot 1: Sorting
    axs[0, 0].plot(sort_res["sizes"], sort_res["merge_sort"], marker='o', color='#1f77b4', label='Merge Sort (Stable, O(N log N))')
    axs[0, 0].plot(sort_res["sizes"], sort_res["quick_sort"], marker='s', color='#ff7f0e', linestyle='--', label='Quick Sort (O(N log N) avg)')
    axs[0, 0].set_title("Phase 2a: Sorting Runtime vs Dataset Size")
    axs[0, 0].set_xlabel("Number of Parcels (N)")
    axs[0, 0].set_ylabel("Execution Time (ms)")
    axs[0, 0].grid(True, alpha=0.3)
    axs[0, 0].legend()

    # Subplot 2: Knapsack
    axs[0, 1].plot(knap_res["sizes"], knap_res["dp_time"], marker='^', color='#2ca02c', label='0/1 Knapsack DP (O(N·W))')
    axs[0, 1].plot(knap_res["sizes"], knap_res["greedy_time"], marker='v', color='#d62728', linestyle=':', label='Greedy Heuristic (O(N log N))')
    axs[0, 1].set_title("Phase 2b: Knapsack Packing Runtime (Capacity W=60)")
    axs[0, 1].set_xlabel("Number of Candidate Parcels (N)")
    axs[0, 1].set_ylabel("Execution Time (ms)")
    axs[0, 1].grid(True, alpha=0.3)
    axs[0, 1].legend()

    # Subplot 3: Dijkstra
    axs[1, 0].plot(dijk_res["node_counts"], dijk_res["dijkstra_time"], marker='d', color='#9467bd', label="Dijkstra Min-Heap (O((V+E)log V))")
    axs[1, 0].set_title("Phase 3a: Dijkstra Shortest Path vs Graph Vertices")
    axs[1, 0].set_xlabel("Number of Graph Nodes (V)")
    axs[1, 0].set_ylabel("Execution Time (ms)")
    axs[1, 0].grid(True, alpha=0.3)
    axs[1, 0].legend()

    # Subplot 4: TSP Nearest-Neighbor & 2-Opt
    axs[1, 1].plot(tsp_res["k_counts"], tsp_res["tsp_nn_time"], marker='o', color='#8c564b', label='Nearest Neighbor TSP (O(K²))')
    axs[1, 1].plot(tsp_res["k_counts"], tsp_res["two_opt_time"], marker='x', color='#e377c2', linestyle='--', label='2-Opt Local Search')
    axs[1, 1].set_title("Phase 3b: TSP Delivery Route Optimization")
    axs[1, 1].set_xlabel("Number of Delivery Destinations (K)")
    axs[1, 1].set_ylabel("Execution Time (ms)")
    axs[1, 1].grid(True, alpha=0.3)
    axs[1, 1].legend()

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"[+] Performance analysis charts generated: {output_path}")


def plot_route_network(graph: RoadGraph, tour: List[str], full_path: List[str], output_path: str = "charts/route_visualization.png"):
    """
    Renders 2D topological graph layout with the planned courier tour highlighted.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_title("Mini-Courier Planner: Optimized Delivery Route Network", fontsize=14, fontweight='bold')

    # Draw all graph road edges
    seen_edges = set()
    for u in graph.get_nodes():
        x1, y1 = graph.coordinates[u]
        for v, w in graph.get_neighbors(u):
            pair = tuple(sorted([u, v]))
            if pair not in seen_edges:
                seen_edges.add(pair)
                x2, y2 = graph.coordinates[v]
                ax.plot([x1, x2], [y1, y2], color='#d3d3d3', linewidth=1.5, zorder=1)
                mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
                ax.text(mid_x, mid_y, f"{w:.1f}", fontsize=8, color='#888888', ha='center', va='center')

    # Draw the traveled route segments
    for i in range(len(full_path) - 1):
        u, v = full_path[i], full_path[i + 1]
        x1, y1 = graph.coordinates[u]
        x2, y2 = graph.coordinates[v]
        ax.annotate(
            "", xy=(x2, y2), xytext=(x1, y1),
            arrowprops=dict(arrowstyle="->", color="#d62728", lw=2.5, mutation_scale=15),
            zorder=3
        )

    # Plot customer nodes and depot
    for node in graph.get_nodes():
        x, y = graph.coordinates[node]
        if node == "Hub":
            ax.scatter(x, y, color='#1f77b4', s=250, zorder=4, edgecolors='black', label='Central Depot (Hub)')
            ax.text(x, y + 0.4, "Depot (Hub)", fontsize=11, fontweight='bold', ha='center', color='#1f77b4')
        elif node in tour:
            ax.scatter(x, y, color='#2ca02c', s=160, zorder=4, edgecolors='black')
            order_idx = [i for i, n in enumerate(tour) if n == node]
            ax.text(x, y + 0.35, f"{node} (Stop #{order_idx[0]})", fontsize=9, fontweight='bold', ha='center', color='#2ca02c')
        else:
            ax.scatter(x, y, color='#cccccc', s=80, zorder=2)
            ax.text(x, y + 0.3, node, fontsize=8, color='#777777', ha='center')

    ax.set_xlabel("X Coordinate (km)")
    ax.set_ylabel("Y Coordinate (km)")
    ax.grid(True, linestyle=':', alpha=0.6)
    ax.legend(loc='upper right')
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"[+] Route network visualization saved: {output_path}")


def plot_knapsack_comparison(output_path: str = "charts/knapsack_comparison.png"):
    """
    Compares DP 0/1 Knapsack optimal value vs Greedy heuristic across multiple random seeds.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    capacities = [10, 20, 30, 40, 50, 60, 70, 80]
    dp_vals = []
    greedy_vals = []

    random.seed(101)
    for cap in capacities:
        parcels = [Parcel(f"P{i}", f"C{i}", random.randint(2, 18), random.randint(10, 60), 60) for i in range(25)]
        dp_v, _, _ = knapsack_01_dp(parcels, cap)
        gr_v, _ = knapsack_greedy_heuristic(parcels, cap)
        dp_vals.append(dp_v)
        greedy_vals.append(gr_v)

    fig, ax = plt.subplots(figsize=(8, 5))
    bar_width = 0.35
    import numpy as np
    x = np.arange(len(capacities))

    ax.bar(x - bar_width/2, dp_vals, bar_width, label='Dynamic Programming (Optimal)', color='#2ca02c')
    ax.bar(x + bar_width/2, greedy_vals, bar_width, label='Greedy Ratio Heuristic (Sub-optimal)', color='#ff7f0e')

    ax.set_xlabel("Vehicle Capacity (kg)")
    ax.set_ylabel("Total Parcel Priority / Delivery Value")
    ax.set_title("DP 0/1 Knapsack vs Greedy Ratio Heuristic Performance")
    ax.set_xticks(x)
    ax.set_xticklabels(capacities)
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"[+] Knapsack comparison chart saved: {output_path}")


if __name__ == "__main__":
    plot_runtime_analysis()
    plot_knapsack_comparison()
