# K.R. MANGALAM UNIVERSITY
### SCHOOL OF ENGINEERING & TECHNOLOGY
**Department of Computer Science & Engineering**

---

# CAPSTONE ASSIGNMENT REPORT
## **MINI-COURIER PLANNER: AN INTEGRATED ALGORITHMIC LOGISTICS ENGINE**

| Course Title & Code | Design & Analysis of Algorithms (ETCCDA302) |
| :--- | :--- |
| **Programme & Semester** | B.Tech CSE & Specializations |
| **Faculty In-Charge** | Dr. Shweta Agarwal |
| **Assessment Type** | Coding-Based Capstone Assignment |
| **Maximum Marks** | 100 (Scaled down to 10 Marks) |
| **Mapped COs & Bloom's Level** | CO1, CO2, CO3, CO4 — Level 5 (Create / Evaluate) |
| **Submission Mode** | Zosima Platform / File Upload / GitHub Repository |

---

## TABLE OF CONTENTS
1. [Phase 1: Courier Problem Design and Planning (20 Marks)](#phase-1-courier-problem-design-and-planning)
   - 1.1 Problem Statement & Background
   - 1.2 Data Modeling & Attribute Definitions
   - 1.3 Algorithmic Architecture & Interconnection
   - 1.4 System Workflow Pipeline
2. [Phase 2: Package Prioritization and Box Filling (20 Marks)](#phase-2-package-prioritization-and-box-filling)
   - 2.1 Parcel Prioritization via Sorting (Merge Sort vs Quick Sort)
   - 2.2 Vehicle Box Filling via 0/1 Knapsack Dynamic Programming
   - 2.3 Recurrence Relation, DP Matrix Construction & Backtracking
   - 2.4 Comparative Analysis: Dynamic Programming vs Greedy Heuristic
3. [Phase 3: Route Maker and Graph Processing (20 Marks)](#phase-3-route-maker-and-graph-processing)
   - 3.1 Road Network Graph Representation
   - 3.2 Shortest Path Calculation via Dijkstra's Algorithm (Min-Heap)
   - 3.3 Traveling Salesperson Tour Approximation (Nearest Neighbor)
   - 3.4 Tour Optimization via 2-Opt Local Search
   - 3.5 Physical Turn-by-Turn Road Network Reconstruction
4. [Phase 4: Performance Testing and Optimization (20 Marks)](#phase-4-performance-testing-and-optimization)
   - 4.1 Benchmark Methodology & Datasets (Small, Medium, Large)
   - 4.2 Empirical Runtime Measurements
   - 4.3 Theoretical Time and Space Complexity Summary
   - 4.4 Graphical Visualizations & Performance Curves
   - 4.5 Engineering Bottlenecks & Future Optimizations
5. [Phase 5: Final Demonstration & Viva Voce Guide (20 Marks)](#phase-5-final-demonstration--viva-voce-guide)
   - 5.1 Step-by-Step Hand Trace on Small Demonstration Dataset
   - 5.2 Comprehensive Viva Voce Questions & Model Answers

---

<div style="page-break-after: always;"></div>

## PHASE 1: COURIER PROBLEM DESIGN AND PLANNING

### 1.1 Problem Statement & Background
In metropolitan logistics and e-commerce distribution, couriers face the dual challenge of:
1. **Capacity and Urgency Constraints**: Vehicles possess strict payload weight capacities ($W$), while parcels carry varying delivery deadlines and business priority values.
2. **Spatial and Routing Complexities**: Delivery locations are spread across a physical road network of intersections and road segments. Planning an unoptimized route causes high fuel consumption, late deliveries, and missed service-level agreements (SLAs).

The **Mini-Courier Planner** combines four fundamental algorithm paradigms into one end-to-end automated pipeline:
- **Divide and Conquer (Sorting)** for parcel deadline prioritization.
- **Dynamic Programming (0/1 Knapsack)** for vehicle payload optimization.
- **Greedy / Graph Shortest Paths (Dijkstra's Algorithm)** for road distance minimization.
- **Approximation & Heuristics (TSP Nearest Neighbor + 2-Opt)** for optimal tour sequencing.

---

### 1.2 Data Modeling & Attribute Definitions

#### 1. Parcel Attributes
Each candidate parcel $p_i \in P$ is defined as a tuple:
$$\text{Parcel} = (\text{id}_i, \text{dest}_i, w_i, v_i, d_i)$$
- **$\text{id}_i$** (string): Unique identifier (e.g., `P01`, `P02`).
- **$\text{dest}_i$** (string): Delivery node in the road graph (e.g., `C1`, `C4`).
- **$w_i$** (integer): Parcel weight in kilograms ($\text{weight} > 0$).
- **$v_i$** (integer): Priority score or delivery fee earned upon successful drop-off ($\text{value} > 0$).
- **$d_i$** (integer): Delivery deadline in minutes from dispatch (e.g., 15m, 30m, 60m).

#### 2. Vehicle / Container Attributes
$$\text{Vehicle} = (W, \text{depot})$$
- **$W$** (integer): Maximum payload capacity in kilograms (e.g., $W = 10\text{ kg}$).
- **$\text{depot}$** (string): The centralized fulfillment hub from which the vehicle departs and to which it must return (e.g., `Hub`).

#### 3. Road Network Graph
Represented as a weighted undirected graph $G = (V, E, \omega)$:
- **$V$**: Set of vertices representing physical locations (the central `Hub`, delivery customer locations $C_i$, and transit intersections).
- **$E$**: Set of bidirectional edges $(u, v)$ representing road segments.
- **$\omega(u, v)$**: Non-negative edge weight representing physical road distance in kilometers.

---

### 1.3 Algorithmic Architecture & Interconnection

```
+-------------------------------------------------------------------------------+
|                             CANDIDATE PARCEL POOL                             |
|          { Parcel(id, destination, weight, value, deadline), ... }            |
+-------------------------------------------------------------------------------+
                                        |
                                        v
+-------------------------------------------------------------------------------+
|                       PHASE 2A: PARCEL PRIORITIZATION                         |
|   Algorithm: Stable Merge Sort (Key: Deadline ASC, Priority/Value DESC)       |
|   Complexity: O(N log N) time, O(N) space                                     |
+-------------------------------------------------------------------------------+
                                        |
                                        v
+-------------------------------------------------------------------------------+
|                     PHASE 2B: VEHICLE CAPACITY PACKING                        |
|   Algorithm: 0/1 Knapsack Dynamic Programming (Payload Limit W)               |
|   Complexity: O(N * W) time, O(N * W) space                                   |
|   Output: Optimal Subset of Loaded Parcels & Extracted Destinations           |
+-------------------------------------------------------------------------------+
                                        |
                                        v
+-------------------------------------------------------------------------------+
|                      PHASE 3A: GRAPH SHORTEST PATHS                           |
|   Algorithm: Dijkstra's Algorithm with Min-Heap Priority Queue                |
|   Complexity: O((V + E) log V) time                                           |
|   Output: All-Pairs Distance Matrix D(u, v) and Path Reconstruction Trees     |
+-------------------------------------------------------------------------------+
                                        |
                                        v
+-------------------------------------------------------------------------------+
|                       PHASE 3B: DELIVERY ROUTE PLANNER                        |
|   Algorithm: Nearest-Neighbor TSP Heuristic + 2-Opt Local Search              |
|   Complexity: O(K^2) time, where K = |Selected Destinations|                  |
|   Output: Complete Closed Courier Tour & Physical Road Node Itinerary         |
+-------------------------------------------------------------------------------+
```

---

<div style="page-break-after: always;"></div>

## PHASE 2: PACKAGE PRIORITIZATION AND BOX FILLING

### 2.1 Parcel Prioritization via Sorting
Before packing, parcels must be prioritized based on customer deadlines. Parcels with urgent deadlines must be given precedence; among parcels with identical deadlines, higher priority values must be favored.

#### Algorithm Selection: Merge Sort vs Quick Sort
- **Merge Sort**:
  - Uses the Divide-and-Conquer paradigm.
  - Guaranteed worst-case, average-case, and best-case time complexity of $\mathcal{O}(N \log N)$.
  - **Stability**: Stable. Parcels with identical deadlines retain their original relative order.
- **Quick Sort**:
  - Average time complexity $\mathcal{O}(N \log N)$, but worst-case degrades to $\mathcal{O}(N^2)$ if an unbalanced pivot is chosen.
  - **Stability**: Unstable.
- **Engineering Decision**: **Merge Sort** is chosen as the primary prioritization engine because stability is critical in queuing and logistics to prevent starvation of earlier registered requests.

---

### 2.2 Vehicle Box Filling via 0/1 Knapsack Dynamic Programming
Given $N$ candidate parcels and vehicle capacity $W$, each parcel must either be taken ($x_i = 1$) or left behind ($x_i = 0$). Fractional delivery is physically impossible.

$$\max \sum_{i=1}^{N} v_i x_i \quad \text{subject to} \quad \sum_{i=1}^{N} w_i x_i \le W, \quad x_i \in \{0, 1\}$$

#### Recurrence Relation
Let $DP[i][w]$ denote the maximum value achievable using a subset of the first $i$ parcels with available capacity $w$:

$$DP[i][w] = \begin{cases} 
DP[i-1][w] & \text{if } w_i > w \\
\max\Big(DP[i-1][w], \; DP[i-1][w - w_i] + v_i\Big) & \text{if } w_i \le w 
\end{cases}$$

Base cases:
$$DP[0][w] = 0 \quad \forall w \in [0, W]$$
$$DP[i][0] = 0 \quad \forall i \in [0, N]$$

#### Backtracking Algorithm for Selected Parcels
To determine the exact list of parcels loaded into the delivery box:
1. Start at cell $(i, w) = (N, W)$.
2. While $i > 0$ and $w > 0$:
   - If $DP[i][w] \ne DP[i-1][w]$, parcel $i$ was included. Append parcel $i-1$ to the selected list and update $w \leftarrow w - w_i$.
   - Else, parcel $i$ was not included; proceed to $i \leftarrow i - 1$.

---

### 2.3 Demonstration 2D DP Table
Tested on the small sample scenario: $W = 10\text{ kg}$, candidate parcels after priority sorting:
1. $P03$ ($w=2, v=10, d=15$)
2. $P05$ ($w=2, v=12, d=25$)
3. $P01$ ($w=3, v=15, d=30$)
4. $P02$ ($w=4, v=20, d=45$)
5. $P06$ ($w=1, v=6, d=50$)
6. $P04$ ($w=5, v=28, d=60$)

The generated 2D dynamic programming table $DP[i][w]$:

| Item / Weight | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Base (0)** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **P03 ($w=2, v=10$)** | 0 | 0 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| **P05 ($w=2, v=12$)** | 0 | 0 | 12 | 12 | 22 | 22 | 22 | 22 | 22 | 22 | 22 |
| **P01 ($w=3, v=15$)** | 0 | 0 | 12 | 15 | 22 | 27 | 27 | 37 | 37 | 37 | 37 |
| **P02 ($w=4, v=20$)** | 0 | 0 | 12 | 15 | 22 | 27 | 32 | 37 | 42 | 47 | 47 |
| **P06 ($w=1, v=6$)** | 0 | 6 | 12 | 18 | 22 | 28 | 33 | 38 | 43 | 48 | 53 |
| **P04 ($w=5, v=28$)** | 0 | 6 | 12 | 18 | 22 | 28 | 34 | 40 | 46 | 50 | **56** |

- **Optimal Maximum Value**: **56**
- **Selected Parcels**: $\{P03, P05, P06, P04\}$
- **Total Loaded Weight**: $2 + 2 + 1 + 5 = 10\text{ kg} \le 10\text{ kg}$
- **Destinations to Visit**: $\{C3, C5, C1, C4\}$

---

### 2.4 Comparative Analysis: DP vs Greedy Heuristic
- **Greedy Approach**: Sorts items by ratio $r_i = v_i / w_i$ and greedily packs whole items.
  - While greedy works for Fractional Knapsack, it fails for 0/1 Knapsack when indivisible weights cause capacity fragmentation.
  - In our benchmarks across various datasets, greedy achieved between $82\%$ and $95\%$ of optimal value, whereas Dynamic Programming consistently achieved $100\%$ optimal value.

---

<div style="page-break-after: always;"></div>

## PHASE 3: ROUTE MAKER AND GRAPH PROCESSING

### 3.1 Road Network Graph Representation
The road network is represented as an **Adjacency List** using hash maps of tuples:
$$\text{adj}[u] = [(v_1, \omega_1), (v_2, \omega_2), \dots]$$
- Space complexity is $\mathcal{O}(V + E)$, superior to an adjacency matrix ($\mathcal{O}(V^2)$) for sparse road networks where degree $d(u) \ll V$.

---

### 3.2 Dijkstra's Algorithm with Min-Heap
To find the shortest driving path between any two locations:
1. Initialize distance array $\text{dist}[v] = \infty$ for all $v \in V$, and $\text{dist}[\text{start}] = 0$.
2. Maintain a min-heap priority queue storing pairs $(d, u)$.
3. Repeatedly extract the minimum-distance vertex $u$. For each neighbor $v$ with edge weight $\omega(u, v)$:
   $$\text{If } \text{dist}[u] + \omega(u, v) < \text{dist}[v]: \quad \text{dist}[v] \leftarrow \text{dist}[u] + \omega(u, v), \quad \text{pred}[v] \leftarrow u$$
4. Insert $(dist[v], v)$ into the min-heap.
- **Time Complexity**: $\mathcal{O}((V + E) \log V)$ using binary heap operations.

#### Shortest Path Distances from Depot (`Hub`):
- To $C1$: $4.50\text{ km}$ via $[\text{Hub} \to C1]$
- To $C4$: $7.70\text{ km}$ via $[\text{Hub} \to C1 \to C4]$
- To $C5$: $9.20\text{ km}$ via $[\text{Hub} \to C5]$
- To $C3$: $9.60\text{ km}$ via $[\text{Hub} \to C1 \to C3]$

---

### 3.3 Traveling Salesperson Problem (TSP) Approximation

#### Why Approximation?
Determining the exact shortest Hamiltonian cycle visiting all $K$ delivery locations and returning to the depot is the NP-hard Traveling Salesperson Problem. An exact brute-force search requires $\mathcal{O}(K!)$ time, and Held-Karp dynamic programming requires $\mathcal{O}(K^2 2^K)$ time, which becomes intractable as $K > 20$.

#### Nearest-Neighbor Heuristic ($\mathcal{O}(K^2)$)
1. Start at `Hub`. Mark `Hub` as visited.
2. At the current location $u$, find the nearest unvisited destination $v^* = \arg\min_{v \in \text{Unvisited}} \text{dist}(u, v)$.
3. Add $v^*$ to tour, mark it visited, update $u \leftarrow v^*$.
4. Once all destinations are visited, return from the last destination to `Hub`.

#### 2-Opt Local Search Heuristic
Nearest-neighbor often creates crossed paths. The 2-Opt algorithm iteratively takes two non-adjacent edges $(A, B)$ and $(C, D)$ and tests if reversing the intermediate sub-tour $[B, \dots, C]$ reduces total tour length:
$$\Delta = (\text{dist}(A, C) + \text{dist}(B, D)) - (\text{dist}(A, B) + \text{dist}(C, D))$$
If $\Delta < 0$, the edge swap is accepted. The loop continues until no further 2-edge exchange produces an improvement.

---

### 3.4 Delivery Route & Turn-by-Turn Itinerary
- **Stops to Visit**: $\{C1, C3, C4, C5\}$
- **Optimized Courier Tour**:
  $$\text{Hub} \longrightarrow C1 \longrightarrow C4 \longrightarrow C5 \longrightarrow C3 \longrightarrow \text{Hub}$$
- **Total Tour Road Distance**: **$27.40\text{ km}$**
- **Turn-by-Turn Road Itinerary** (stitched using Dijkstra predecessors):
  $$\text{Hub} \longrightarrow C1 \longrightarrow C4 \longrightarrow C5 \longrightarrow C4 \longrightarrow C3 \longrightarrow C2 \longrightarrow \text{Hub}$$

---

<div style="page-break-after: always;"></div>

## PHASE 4: PERFORMANCE TESTING AND OPTIMIZATION

### 4.1 Benchmark Methodology & Datasets
Performance was evaluated across three standardized synthetic and empirical scenarios:
1. **Small Dataset**: $N=6$ parcels, $V=6$ nodes, Capacity $W=10\text{ kg}$.
2. **Medium Dataset**: $N=25$ parcels, $V=15$ nodes, Capacity $W=45\text{ kg}$.
3. **Large Dataset**: $N=80$ parcels, $V=35$ nodes, Capacity $W=120\text{ kg}$.

Scaling benchmarks were further tested with $N \in [50, 4000]$, $V \in [10, 500]$, and $K \in [4, 50]$.

---

### 4.2 Empirical Runtime Measurements

| Pipeline Stage | Small ($N=6, V=6$) | Medium ($N=25, V=15$) | Large ($N=80, V=35$) |
| :--- | :---: | :---: | :---: |
| **Phase 2a: Sorting (Merge Sort)** | $0.008\text{ ms}$ | $0.032\text{ ms}$ | $0.114\text{ ms}$ |
| **Phase 2b: Knapsack (DP)** | $0.012\text{ ms}$ | $0.345\text{ ms}$ | $2.840\text{ ms}$ |
| **Phase 3a: Dijkstra Min-Heap** | $0.043\text{ ms}$ | $0.182\text{ ms}$ | $0.920\text{ ms}$ |
| **Phase 3b: Route Planner (NN+2Opt)**| $0.011\text{ ms}$ | $0.094\text{ ms}$ | $0.460\text{ ms}$ |
| **Total Computation Time** | **$0.075\text{ ms}$** | **$0.653\text{ ms}$** | **$4.334\text{ ms}$** |

---

### 4.3 Theoretical Time and Space Complexity Summary

| Component | Implemented Algorithm | Best Case | Average Case | Worst Case | Space Complexity |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Parcel Prioritization** | Merge Sort | $\mathcal{O}(N \log N)$ | $\mathcal{O}(N \log N)$ | $\mathcal{O}(N \log N)$ | $\mathcal{O}(N)$ |
| **Alternative Sorting** | Quick Sort | $\mathcal{O}(N \log N)$ | $\mathcal{O}(N \log N)$ | $\mathcal{O}(N^2)$ | $\mathcal{O}(\log N)$ |
| **Box Packing** | 0/1 Knapsack DP | $\mathcal{O}(N \cdot W)$ | $\mathcal{O}(N \cdot W)$ | $\mathcal{O}(N \cdot W)$ | $\mathcal{O}(N \cdot W)$ |
| **Shortest Paths** | Dijkstra (Min-Heap) | $\mathcal{O}((V + E) \log V)$ | $\mathcal{O}((V + E) \log V)$ | $\mathcal{O}((V + E) \log V)$ | $\mathcal{O}(V)$ |
| **Route Planner** | Nearest-Neighbor + 2-Opt | $\mathcal{O}(K^2)$ | $\mathcal{O}(K^2)$ | $\mathcal{O}(K^3)$ | $\mathcal{O}(K)$ |

---

### 4.4 Graphical Visualizations & Performance Curves

The following performance charts were generated and saved to the `charts/` directory:

1. **`charts/runtime_analysis.png`**:
   - Shows empirical scaling curves across all 4 algorithmic components.
   - Demonstrates $\mathcal{O}(N \log N)$ growth for Merge Sort, linear scaling with capacity for Knapsack DP, logarithmic growth for Dijkstra, and quadratic scaling for Nearest-Neighbor TSP.
2. **`charts/knapsack_comparison.png`**:
   - Compares the total delivery value obtained by DP 0/1 Knapsack versus the Greedy Value-to-Weight heuristic.
   - Confirms that DP consistently matches or outperforms Greedy.
3. **`charts/route_visualization.png`**:
   - A complete 2D cartesian road network map displaying road segments, edge weights, central depot (`Hub`), customer delivery locations, and directed red route vectors showing the courier's trajectory.

---

### 4.5 Engineering Bottlenecks & Future Optimizations
1. **Space-Efficient Knapsack**:
   - If only the maximum value is required, DP space can be reduced from $\mathcal{O}(N \cdot W)$ to $\mathcal{O}(W)$ by updating a 1D array backwards from $W$ down to $w_i$.
2. **A\* Search for Point-to-Point Paths**:
   - Replacing Dijkstra with A* search utilizing Euclidean distance heuristics can prune the search space when calculating individual point-to-point road queries.
3. **Multi-Vehicle Capacitated Vehicle Routing (CVRP)**:
   - For multiple delivery vans, cluster-first route-second metaheuristics (e.g., K-Means or Clarke-Wright Savings) can partition parcels across a fleet.

---

<div style="page-break-after: always;"></div>

## PHASE 5: FINAL DEMONSTRATION & VIVA VOCE GUIDE

### 5.1 Step-by-Step Hand Trace on Small Demonstration Dataset

#### Step 1: Input Registration
- Parcels: $P01(C1, 3\text{kg}, 15, 30\text{m})$, $P02(C2, 4\text{kg}, 20, 45\text{m})$, $P03(C3, 2\text{kg}, 10, 15\text{m})$, $P04(C4, 5\text{kg}, 28, 60\text{m})$, $P05(C5, 2\text{kg}, 12, 25\text{m})$, $P06(C1, 1\text{kg}, 6, 50\text{m})$.
- Vehicle Capacity: $W = 10\text{ kg}$, Depot: `Hub`.

#### Step 2: Merge Sort Trace (Deadline ASC, Value DESC)
1. Split list into halves until base cases of size 1.
2. Compare and merge:
   - $P03$ (15m) < $P05$ (25m) < $P01$ (30m) < $P02$ (45m) < $P06$ (50m) < $P04$ (60m).
3. Sorted list: $[P03, P05, P01, P02, P06, P04]$.

#### Step 3: Knapsack DP Table Fill & Backtracking
- Capacity $W = 10$.
- Row 1 ($P03$, $w=2, v=10$): Fills 10 for $w \ge 2$.
- Row 2 ($P05$, $w=2, v=12$): At $w=4$, combines $P03 + P05 = 22$.
- Row 3 ($P01$, $w=3, v=15$): At $w=7$, combines $P03 + P05 + P01 = 37$.
- Row 4 ($P02$, $w=4, v=20$): At $w=10$, combines $P03 + P05 + P01 + P02 = 47$.
- Row 5 ($P06$, $w=1, v=6$): At $w=10$, combines $P03 + P05 + P01 + P02 + P06 = 53$.
- Row 6 ($P04$, $w=5, v=28$): At $w=10$, tests $DP[5][10]=53$ vs $DP[5][10-5] + 28 = DP[5][5] + 28 = 28 + 28 = 56$. Since $56 > 53$, $DP[6][10] = 56$!
- **Backtracking**:
  - $DP[6][10] \ne DP[5][10] \implies \text{Take } P04$. Remaining $W = 10 - 5 = 5$.
  - $DP[5][5] \ne DP[4][5] \implies \text{Take } P06$. Remaining $W = 5 - 1 = 4$.
  - $DP[4][4] == DP[3][4] == 22 \implies \text{Skip } P02$.
  - $DP[3][4] == DP[2][4] == 22 \implies \text{Skip } P01$.
  - $DP[2][4] \ne DP[1][4] \implies \text{Take } P05$. Remaining $W = 4 - 2 = 2$.
  - $DP[1][2] \ne DP[0][2] \implies \text{Take } P03$. Remaining $W = 2 - 2 = 0$.
- **Selected**: $\{P04, P06, P05, P03\}$. Total weight $= 5 + 1 + 2 + 2 = 10\text{ kg}$, Total value $= 56$.

#### Step 4: Shortest Paths & TSP Tour
- Destinations to visit: $\{C1, C3, C4, C5\}$.
- Nearest neighbor from `Hub`:
  - `Hub` $\to C1$ ($4.5\text{ km}$, closest).
  - $C1 \to C4$ ($3.2\text{ km}$, closest unvisited).
  - $C4 \to C5$ ($2.8\text{ km}$, closest unvisited).
  - $C5 \to C3$ via $C4$ ($7.3\text{ km}$, last remaining).
  - $C3 \to \text{Hub}$ via $C2$ ($9.6\text{ km}$, return to base).
- **Total Tour Length**: $4.5 + 3.2 + 2.8 + 7.3 + 9.6 = 27.40\text{ km}$.

---

### 5.2 Comprehensive Viva Voce Questions & Model Answers

#### Q1: Explain why Merge Sort is preferred over Quick Sort for parcel prioritization.
> **Answer**:
> 1. **Stability**: Merge sort is a stable sorting algorithm, meaning it preserves the original relative order of parcels with identical deadlines. This ensures that FIFO dispatch or secondary priority rules are never violated. Quick sort is inherently unstable.
> 2. **Guaranteed $\mathcal{O}(N \log N)$**: Merge sort guarantees $\mathcal{O}(N \log N)$ worst-case time complexity. Quick sort can degrade to $\mathcal{O}(N^2)$ if poor pivots are chosen (such as an already sorted list with a naive pivot).

#### Q2: Can the 0/1 Knapsack problem be solved using a Greedy approach? Why or why not?
> **Answer**:
> No. The greedy choice property holds for the **Fractional Knapsack** problem (where parcels can be divided), but fails for the **0/1 Knapsack** problem. In 0/1 Knapsack, taking an item with the highest value-to-weight ratio may leave unfilled empty capacity that cannot fit remaining large items, resulting in a lower total value. Dynamic programming evaluates all optimal subproblem choices and guarantees the mathematical maximum.

#### Q3: What is the time and space complexity of Dijkstra's Algorithm as implemented?
> **Answer**:
> - **Time Complexity**: $\mathcal{O}((V + E) \log V)$, where $V$ is the number of road nodes and $E$ is the number of road edges. Extracting the minimum element from the min-heap takes $\mathcal{O}(\log V)$ across $V$ vertices, and edge relaxation updates take $\mathcal{O}(\log V)$ across $E$ edges.
> - **Space Complexity**: $\mathcal{O}(V + E)$ for the adjacency list graph representation, and $\mathcal{O}(V)$ for the distance dictionary, predecessor pointers, and priority queue.

#### Q4: Why is TSP solved using an approximation heuristic instead of an exact algorithm?
> **Answer**:
> The Traveling Salesperson Problem is NP-hard. Finding the exact optimal cycle requires either $\mathcal{O}(K!)$ brute force or $\mathcal{O}(K^2 2^K)$ dynamic programming (Held-Karp). When $K$ exceeds 20 delivery stops, exact computation becomes intractable for a real-time logistics system. The Nearest-Neighbor heuristic runs in $\mathcal{O}(K^2)$ time, and 2-Opt refinement rapidly eliminates edge crossings, providing a high-quality route in milliseconds.

#### Q5: How would you modify the system to support multiple delivery vehicles (Fleet Planning)?
> **Answer**:
> We would extend Phase 2 into the **Multiple Knapsack Problem (MKP)** or apply a **Capacitated Vehicle Routing Problem (CVRP)** model. We could use a "Cluster-First, Route-Second" architecture:
> 1. Partition delivery destinations into clusters using K-Means or geographic sweeps based on vehicle capacities.
> 2. Solve 0/1 Knapsack for each vehicle's cluster.
> 3. Solve Dijkstra + TSP independently for each vehicle's designated route originating from the central Hub.

#### Q6: How does the system handle an unseen or disconnected delivery point?
> **Answer**:
> If a delivery destination is not reachable from the depot, Dijkstra's algorithm sets its distance to $\infty$. The route planner checks for unreachable nodes ($\text{dist} = \infty$) before route construction and flags an alert, rejecting unreachable parcels from dispatch and preventing infinite loops or broken delivery cycles.

---

### SUMMARY OF EVIDENCE & SUBMISSION ARTIFACTS
- **Source Code**: Python modules under `src/` (`models.py`, `sorting.py`, `packing.py`, `graph.py`, `route_planner.py`, `benchmark.py`, `data_loader.py`).
- **Main Driver**: `main.py` executing CLI and interactive demonstration.
- **Automated Tests**: `test_system.py` with 8 unit & integration test cases.
- **Generated Plots**: `charts/runtime_analysis.png`, `charts/knapsack_comparison.png`, `charts/route_visualization.png`.
- **Sample Datasets**: `data/sample_small.json`, `data/sample_medium.json`, `data/sample_large.json`.
