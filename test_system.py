"""
Automated Unit and Integration Test Suite for Mini-Courier Planner.
Verifies correctness, boundary constraints, and integration across all phases.
"""

import unittest
from src.models import Parcel, Vehicle, RoadGraph
from src.sorting import merge_sort_parcels, quick_sort_parcels
from src.packing import knapsack_01_dp, knapsack_greedy_heuristic
from src.graph import dijkstra_shortest_path, reconstruct_path, compute_all_pairs_distance_matrix
from src.route_planner import solve_tsp_nearest_neighbor, two_opt_refinement, build_full_itinerary
from src.data_loader import load_dataset, generate_synthetic_dataset


class TestMiniCourierPlanner(unittest.TestCase):

    def setUp(self):
        # Sample parcels
        self.p1 = Parcel("P01", "C1", weight=3, value=15, deadline=30)
        self.p2 = Parcel("P02", "C2", weight=4, value=20, deadline=45)
        self.p3 = Parcel("P03", "C3", weight=2, value=10, deadline=15)
        self.p4 = Parcel("P04", "C4", weight=5, value=28, deadline=60)
        self.parcels = [self.p1, self.p2, self.p3, self.p4]

        # Simple graph
        self.graph = RoadGraph()
        self.graph.add_edge("Hub", "C1", 4.0)
        self.graph.add_edge("Hub", "C2", 6.0)
        self.graph.add_edge("C1", "C2", 1.0)
        self.graph.add_edge("C2", "C3", 3.0)

    # ---------------- Phase 2: Sorting Tests ----------------
    def test_merge_sort_deadline_priority(self):
        sorted_p = merge_sort_parcels(self.parcels, key=lambda p: (p.deadline, -p.value))
        expected_ids = ["P03", "P01", "P02", "P04"]
        self.assertEqual([p.parcel_id for p in sorted_p], expected_ids)

    def test_quick_sort_matches_merge_sort_keys(self):
        sorted_merge = merge_sort_parcels(self.parcels, key=lambda p: p.deadline)
        sorted_quick = quick_sort_parcels(self.parcels, key=lambda p: p.deadline)
        self.assertEqual([p.deadline for p in sorted_merge], [p.deadline for p in sorted_quick])

    # ---------------- Phase 2: Knapsack DP Tests ----------------
    def test_knapsack_optimal_selection(self):
        # Capacity 6: best combination is P01 (wt 3, val 15) + P03 (wt 2, val 10) = wt 5, val 25
        # or P02 (wt 4, val 20) + P03 (wt 2, val 10) = wt 6, val 30!
        max_val, selected, dp = knapsack_01_dp(self.parcels, capacity=6)
        self.assertEqual(max_val, 30)
        self.assertEqual(set(p.parcel_id for p in selected), {"P02", "P03"})
        self.assertLessEqual(sum(p.weight for p in selected), 6)

    def test_knapsack_zero_capacity(self):
        max_val, selected, _ = knapsack_01_dp(self.parcels, capacity=0)
        self.assertEqual(max_val, 0)
        self.assertEqual(len(selected), 0)

    def test_knapsack_all_fit(self):
        max_val, selected, _ = knapsack_01_dp(self.parcels, capacity=100)
        total_val = sum(p.value for p in self.parcels)
        self.assertEqual(max_val, total_val)
        self.assertEqual(len(selected), len(self.parcels))

    # ---------------- Phase 3: Graph & Dijkstra Tests ----------------
    def test_dijkstra_shortest_path(self):
        distances, predecessors = dijkstra_shortest_path(self.graph, "Hub")
        # Direct Hub->C2 is 6.0, but Hub->C1->C2 is 4.0 + 1.0 = 5.0
        self.assertEqual(distances["Hub"], 0.0)
        self.assertEqual(distances["C1"], 4.0)
        self.assertEqual(distances["C2"], 5.0)
        self.assertEqual(distances["C3"], 8.0)

        path_to_c2 = reconstruct_path(predecessors, "C2")
        self.assertEqual(path_to_c2, ["Hub", "C1", "C2"])

    # ---------------- Phase 3: TSP Route Planner Tests ----------------
    def test_tsp_nearest_neighbor_and_two_opt(self):
        nodes = ["Hub", "C1", "C2", "C3"]
        dist_matrix, path_matrix = compute_all_pairs_distance_matrix(self.graph, nodes)
        tour, dist = solve_tsp_nearest_neighbor("Hub", ["C1", "C2", "C3"], dist_matrix)

        self.assertEqual(tour[0], "Hub")
        self.assertEqual(tour[-1], "Hub")
        self.assertTrue(set(["C1", "C2", "C3"]).issubset(set(tour)))

        opt_tour, opt_dist = two_opt_refinement(tour, dist_matrix)
        self.assertLessEqual(opt_dist, dist + 1e-6)

        itinerary = build_full_itinerary(opt_tour, path_matrix)
        self.assertEqual(itinerary[0], "Hub")
        self.assertEqual(itinerary[-1], "Hub")

    # ---------------- End-to-End Integration Test ----------------
    def test_small_sample_pipeline(self):
        veh, gr, par = load_dataset("data/sample_small.json")
        self.assertEqual(veh.capacity, 10)
        self.assertEqual(veh.depot_id, "Hub")
        self.assertEqual(len(par), 6)

        sorted_p = merge_sort_parcels(par)
        max_val, sel, _ = knapsack_01_dp(sorted_p, veh.capacity)
        self.assertGreater(max_val, 0)
        self.assertLessEqual(sum(p.weight for p in sel), veh.capacity)


if __name__ == "__main__":
    unittest.main()
