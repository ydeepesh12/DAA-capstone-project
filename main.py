"""
Main execution script for Mini-Courier Planner Capstone Project.
Demonstrates the full pipeline through Phases 1 to 5.
"""

import sys
import os
import argparse
import time
from typing import List

from src.models import Parcel, Vehicle, RoadGraph
from src.sorting import merge_sort_parcels, quick_sort_parcels
from src.packing import knapsack_01_dp, knapsack_greedy_heuristic, format_dp_table_ascii
from src.graph import dijkstra_shortest_path, compute_all_pairs_distance_matrix
from src.route_planner import solve_tsp_nearest_neighbor, two_opt_refinement, build_full_itinerary
from src.data_loader import load_dataset, generate_synthetic_dataset, save_dataset
from src.benchmark import plot_runtime_analysis, plot_knapsack_comparison, plot_route_network


def print_banner():
    banner = """
================================================================================
    K.R. MANGALAM UNIVERSITY - SCHOOL OF ENGINEERING & TECHNOLOGY
    Course: Design & Analysis of Algorithms (ETCCDA302)
    CAPSTONE PROJECT: MINI-COURIER PLANNER
    Faculty: Dr. Shweta Agarwal
================================================================================
"""
    print(banner)


def run_pipeline(dataset_path: str, verbose: bool = True):
    print(f"\n>>> Loading Scenario from: {dataset_path}")
    vehicle, graph, parcels = load_dataset(dataset_path)

    print(f"[*] Vehicle Capacity: {vehicle.capacity} kg | Central Depot: {vehicle.depot_id}")
    print(f"[*] Total Registered Delivery Points: {len(graph.get_nodes())}")
    print(f"[*] Total Candidate Parcels: {len(parcels)}\n")

    # -------------------------------------------------------------
    # PHASE 1: Courier Problem Design and Planning Summary
    # -------------------------------------------------------------
    print("=" * 80)
    print("PHASE 1: PROBLEM DESIGN & INPUT REGISTRATION")
    print("=" * 80)
    print(f"{'Parcel ID':<10} {'Destination':<14} {'Weight (kg)':<14} {'Value/Priority':<16} {'Deadline (min)':<15}")
    print("-" * 72)
    for p in parcels:
        print(f"{p.parcel_id:<10} {p.destination:<14} {p.weight:<14} {p.value:<16} {p.deadline:<15}")
    print("-" * 72)

    # -------------------------------------------------------------
    # PHASE 2: Package Prioritization & Box Filling (Knapsack)
    # -------------------------------------------------------------
    print("\n" + "=" * 80)
    print("PHASE 2: PACKAGE PRIORITIZATION & BOX FILLING (SORTING & DP KNAPSACK)")
    print("=" * 80)

    # Step 2A: Sorting
    t0 = time.perf_counter()
    sorted_parcels = merge_sort_parcels(parcels, key=lambda p: (p.deadline, -p.value))
    sort_time = (time.perf_counter() - t0) * 1000

    print(f"[+] Parcels Sorted via Merge Sort (Key: Deadline Ascending, Priority Descending):")
    print(f"    Execution time: {sort_time:.4f} ms")
    for idx, p in enumerate(sorted_parcels, 1):
        print(f"    {idx}. {p.parcel_id} -> Dest: {p.destination}, Deadline: {p.deadline}m, Val: {p.value}, Wt: {p.weight}kg")

    # Step 2B: DP 0/1 Knapsack
    t0 = time.perf_counter()
    max_val, selected_parcels, dp_table = knapsack_01_dp(sorted_parcels, vehicle.capacity)
    dp_time = (time.perf_counter() - t0) * 1000

    total_weight = sum(p.weight for p in selected_parcels)
    print(f"\n[+] 0/1 Knapsack Dynamic Programming Results:")
    print(f"    Max Value (Priority Score): {max_val}")
    print(f"    Loaded Weight: {total_weight} kg / {vehicle.capacity} kg Capacity")
    print(f"    DP Optimization Time: {dp_time:.4f} ms")
    print(f"    Selected Parcels: {[p.parcel_id for p in selected_parcels]}")

    if verbose and len(parcels) <= 10 and vehicle.capacity <= 20:
        print("\n--- 2D Dynamic Programming Table (Subproblem Matrix DP[i][w]) ---")
        print(format_dp_table_ascii(sorted_parcels, dp_table))

    # Compare with Greedy Heuristic
    gr_val, gr_parcels = knapsack_greedy_heuristic(sorted_parcels, vehicle.capacity)
    print(f"\n    [Comparative Note] Greedy Value/Weight Heuristic: Value = {gr_val} (DP achieved {max_val})")

    # -------------------------------------------------------------
    # PHASE 3: Route Maker & Graph Processing (Dijkstra + TSP)
    # -------------------------------------------------------------
    print("\n" + "=" * 80)
    print("PHASE 3: ROUTE MAKER & GRAPH PROCESSING (DIJKSTRA + TSP APPROXIMATION)")
    print("=" * 80)

    # Determine unique destinations
    delivery_stops = list(set([p.destination for p in selected_parcels]))
    all_stops = [vehicle.depot_id] + [s for s in delivery_stops if s != vehicle.depot_id]
    print(f"[*] Target Destinations to Visit: {delivery_stops}")

    # Dijkstra point-to-point shortest paths
    t0 = time.perf_counter()
    dist_matrix, path_matrix = compute_all_pairs_distance_matrix(graph, all_stops)
    dijkstra_time = (time.perf_counter() - t0) * 1000
    print(f"[+] All-Pairs Shortest Paths Computed via Dijkstra's Min-Heap Algorithm:")
    print(f"    Execution time: {dijkstra_time:.4f} ms")
    for dest in delivery_stops:
        shortest_p = path_matrix.get((vehicle.depot_id, dest), [])
        dist = dist_matrix.get((vehicle.depot_id, dest), float('inf'))
        print(f"    - From {vehicle.depot_id} to {dest}: Distance = {dist:.2f} km | Path = {' -> '.join(shortest_p)}")

    # Solve TSP with Nearest Neighbor Heuristic
    t0 = time.perf_counter()
    initial_tour, nn_distance = solve_tsp_nearest_neighbor(vehicle.depot_id, delivery_stops, dist_matrix)
    tsp_time = (time.perf_counter() - t0) * 1000

    # Refine with 2-Opt
    t0 = time.perf_counter()
    optimized_tour, final_distance = two_opt_refinement(initial_tour, dist_matrix)
    two_opt_time = (time.perf_counter() - t0) * 1000

    full_itinerary = build_full_itinerary(optimized_tour, path_matrix)

    print(f"\n[+] Route Planning Results:")
    print(f"    Initial Nearest-Neighbor Tour: {' -> '.join(initial_tour)} (Distance: {nn_distance:.2f} km)")
    print(f"    2-Opt Refined Tour:           {' -> '.join(optimized_tour)} (Distance: {final_distance:.2f} km)")
    print(f"    TSP Calculation Time:          {tsp_time + two_opt_time:.4f} ms")
    print(f"\n[+] Full Physical Turn-by-Turn Road Network Itinerary:")
    print(f"    {' -> '.join(full_itinerary)}")

    # -------------------------------------------------------------
    # PHASE 4: Performance Summary
    # -------------------------------------------------------------
    print("\n" + "=" * 80)
    print("PHASE 4: SUMMARY PERFORMANCE METRICS")
    print("=" * 80)
    print(f"  - Sorting (Merge Sort):            {sort_time:.4f} ms")
    print(f"  - Knapsack Box Filling (DP):       {dp_time:.4f} ms")
    print(f"  - Dijkstra Graph Processing:       {dijkstra_time:.4f} ms")
    print(f"  - Route Planning (TSP NN + 2-Opt): {tsp_time + two_opt_time:.4f} ms")
    total_pipeline_time = sort_time + dp_time + dijkstra_time + tsp_time + two_opt_time
    print(f"  - Total Pipeline Computation Time: {total_pipeline_time:.4f} ms")
    print("=" * 80)

    # Save visual map
    os.makedirs("charts", exist_ok=True)
    map_path = "charts/route_visualization.png"
    plot_route_network(graph, optimized_tour, full_itinerary, output_path=map_path)

    return {
        "vehicle": vehicle,
        "selected_parcels": selected_parcels,
        "max_value": max_val,
        "total_weight": total_weight,
        "tour": optimized_tour,
        "total_distance": final_distance,
        "full_itinerary": full_itinerary
    }


def prepare_sample_datasets():
    os.makedirs("data", exist_ok=True)
    # Generate Medium Dataset
    veh_m, graph_m, parcels_m = generate_synthetic_dataset(num_parcels=25, num_locations=15, vehicle_capacity=45, seed=123)
    save_dataset("data/sample_medium.json", veh_m, graph_m, parcels_m, description="Medium dataset (25 parcels, 15 locations)")

    # Generate Large Dataset
    veh_l, graph_l, parcels_l = generate_synthetic_dataset(num_parcels=80, num_locations=35, vehicle_capacity=120, seed=456)
    save_dataset("data/sample_large.json", veh_l, graph_l, parcels_l, description="Large dataset (80 parcels, 35 locations)")
    print("[+] Sample medium and large datasets generated in data/")


def main():
    parser = argparse.ArgumentParser(description="Mini-Courier Planner - DAA Capstone Project")
    parser.add_argument("--dataset", type=str, default="data/sample_small.json", help="Path to JSON dataset")
    parser.add_argument("--benchmark", action="store_true", help="Run full runtime performance benchmark and generate charts")
    args = parser.parse_args()

    print_banner()
    prepare_sample_datasets()

    if args.benchmark:
        print("\n>>> Running Full Algorithmic Benchmark Suite...")
        plot_runtime_analysis("charts/runtime_analysis.png")
        plot_knapsack_comparison("charts/knapsack_comparison.png")
        print("[+] Benchmarking complete. Generated PNG figures in charts/")

    run_pipeline(args.dataset)


if __name__ == "__main__":
    main()
