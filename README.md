# Mini-Courier Planner: Intelligent Route & Packing Optimization System
## Design & Analysis of Algorithms (ETCCDA302) — Capstone Assignment
**K.R. Mangalam University, Gurugram, Haryana**  
**Programme:** B.Tech CSE & Specializations  
**Faculty Evaluator:** Dr. Shweta Agarwal  
**Course Outcomes (COs):** CO1, CO2, CO3, CO4 (Bloom's Level L5: Create/Evaluate)  
**Total Marks:** 100 (Scaled to 10 Marks)

---

## 📌 Executive Summary
**Mini-Courier Planner** is an integrated algorithm-driven logistics prototype that optimizes courier operations. Given candidate parcels and customer delivery coordinates across a road network, the planner:
1. **Prioritizes Parcels** by urgency and reward using stable **Merge Sort** ($O(N \log N)$).
2. **Optimizes Vehicle Packing** under strict payload constraints using **0/1 Knapsack Dynamic Programming** ($O(N \cdot W)$).
3. **Computes Shortest Road Paths** across the road network using **Dijkstra's Min-Heap Algorithm** ($O((V+E)\log V)$).
4. **Plans Delivery Route Sequences** visiting all selected destinations using **Nearest-Neighbor TSP Heuristic + 2-Opt Local Search** ($O(K^2)$).
5. **Generates Turn-by-Turn Road Itineraries** and visualizes routes, DP subproblems, and runtime scaling benchmarks.

---

## 📂 Repository Structure

```text
Daa capstone project/
├── README.md                          # Quickstart guide & project overview
├── Mini_Courier_Planner_Report.md     # Complete academic report (Phases 1-5 + Viva Q&A)
├── main.py                            # CLI and pipeline execution entry point
├── test_system.py                     # Automated unit and integration test suite
├── charts/                            # Generated high-resolution performance plots
│   ├── runtime_analysis.png           # 4-panel runtime scaling analysis
│   ├── knapsack_comparison.png        # DP vs Greedy heuristic comparison
│   └── route_visualization.png        # 2D network map & route trajectory
├── data/                              # Test datasets
│   ├── sample_small.json              # 6 parcels, 6 nodes (hand-traceable for viva)
│   ├── sample_medium.json             # 25 parcels, 15 nodes
│   └── sample_large.json              # 80 parcels, 35 nodes
└── src/                               # Algorithmic core modules
    ├── __init__.py
    ├── models.py                      # Data models (Parcel, Vehicle, RoadGraph)
    ├── sorting.py                     # Merge Sort & Quick Sort implementations
    ├── packing.py                     # 0/1 Knapsack DP & Greedy Ratio heuristic
    ├── graph.py                       # Dijkstra's Shortest Path & path reconstruction
    ├── route_planner.py               # TSP Nearest-Neighbor & 2-Opt local search
    ├── benchmark.py                   # Benchmarking suite & Matplotlib visualization
    └── data_loader.py                 # JSON parser & synthetic graph/parcel generator
```

---

## 🚀 Quickstart & Execution Steps

### 1. Prerequisites
- Python 3.8+ (Tested on Python 3.13)
- `matplotlib` (for visual charts)

```bash
pip install matplotlib
```

### 2. Run the Full End-to-End Pipeline
Run on default small sample dataset:
```bash
python3 main.py
```

Run on medium or large datasets:
```bash
python3 main.py --dataset data/sample_medium.json
python3 main.py --dataset data/sample_large.json
```

### 3. Run Performance Benchmark Suite & Generate Charts
```bash
python3 main.py --benchmark
```
*Generated charts are automatically saved in the `charts/` folder.*

### 4. Run Automated Unit & Integration Tests
```bash
python3 -m unittest test_system.py
```
*(All 8 test cases verify sorting stability, DP optimality, Dijkstra shortest paths, and TSP validity).*

---

## 📊 Algorithmic Architecture & Complexity Summary

| Phase | Component | Algorithm Used | Time Complexity | Space Complexity | Optimality Guarantee |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Phase 2a** | Parcel Prioritization | **Merge Sort** | $\mathcal{O}(N \log N)$ | $\mathcal{O}(N)$ | Optimal & Stable |
| **Phase 2b** | Vehicle Box Packing | **0/1 Knapsack (DP)** | $\mathcal{O}(N \cdot W)$ | $\mathcal{O}(N \cdot W)$ | Global Optimal |
| **Phase 3a** | Shortest Road Network Paths | **Dijkstra (Min-Heap)** | $\mathcal{O}((V + E) \log V)$ | $\mathcal{O}(V)$ | Optimal Shortest Paths |
| **Phase 3b** | TSP Route Sequence | **Nearest Neighbor + 2-Opt** | $\mathcal{O}(K^2)$ | $\mathcal{O}(K)$ | High-Quality Heuristic |

---

## 🎓 Viva Voce Quick Reference & Demonstration Guide

1. **Why Merge Sort over Quick Sort for parcel prioritization?**  
   *Answer:* Merge Sort is **stable**, preserving relative order between parcels with equal deadlines (so original registration order or secondary priority remains intact). Furthermore, Merge Sort strictly guarantees $\mathcal{O}(N \log N)$ worst-case time, avoiding the $\mathcal{O}(N^2)$ worst-case regression of Quick Sort.

2. **Why can't we use Greedy (Value/Weight ratio) for 0/1 Knapsack?**  
   *Answer:* The Greedy approach cannot divide indivisible discrete parcels. Leaving empty payload capacity can produce sub-optimal solutions. DP exhaustively considers optimal subproblems via memoization and guarantees the mathematical optimum.

3. **How does Dijkstra handle junction nodes vs customer delivery locations?**  
   *Answer:* Road graphs contain both customer locations and intermediate intersection/junction nodes. Dijkstra determines the exact shortest road paths between customer nodes over the network, which the route planner stitches into a continuous turn-by-turn road itinerary.

4. **What does the 2-Opt heuristic do?**  
   *Answer:* It eliminates route self-intersections (crossings) by swapping pairs of edges if doing so reduces the total travel distance, improving the initial Nearest-Neighbor tour.

---
*Developed for K.R. Mangalam University Capstone Assignment.*
