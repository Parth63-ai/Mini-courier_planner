
# Mini-Courier Planner

A terminal-based Python capstone project demonstrating the integration of core **Design and Analysis of Algorithms (DAA)** techniques to prioritize parcels, select parcels within a vehicle's capacity, and plan an approximate delivery route.

The application reads a JSON dataset containing parcel information, vehicle capacity, delivery locations, and road connections. It then generates a parcel-selection and delivery plan and provides a separate performance benchmark.

---

## Features

1. **Merge Sort – Parcel Prioritization**
   - Sorts parcels by descending priority.
   - Uses the earliest deadline as the second sorting criterion.
   - Uses parcel ID as a deterministic tie-breaker.

2. **0/1 Knapsack – Optimal Parcel Selection**
   - Uses dynamic programming to select whole parcels.
   - Maximizes total parcel value without exceeding vehicle capacity.
   - Displays selected parcels, rejected parcels, total weight, total value, and remaining capacity.

3. **Dijkstra's Algorithm – Shortest Paths**
   - Computes shortest paths in an undirected weighted road network.
   - Uses a min-heap to process the nearest known location.
   - Supports non-negative road distances.

4. **Nearest Neighbor TSP – Delivery Route Approximation**
   - Starts at the depot and visits each distinct selected delivery location.
   - Chooses the nearest unvisited destination using shortest-path distances.
   - Returns to the depot after the deliveries.
   - Produces a heuristic approximation; it is not guaranteed to find the globally shortest possible tour.

5. **Performance Analyzer**
   - Measures execution time for the implemented algorithmic components.
   - Tests generated datasets of increasing sizes.
   - Saves benchmark results to CSV.
   - Generates a runtime chart when Matplotlib is installed.

Additional project features include JSON validation, a terminal menu, a sample dataset, automated tests, execution evidence, and a project report.

---

## Project Structure

```text
Mini-Courier-Planner/
│
├── courier/
│   ├── __init__.py
│   ├── algorithms.py
│   ├── planner.py
│   └── report.py
│
├── data/
│   └── sample_parcels.json
│
├── docs/
│   └── Mini-Courier-Planner-Project-Report.pdf
│
├── evidence/
│   ├── benchmark_results.csv
│   ├── benchmark_run.txt
│   ├── evidence-1.png
│   ├── evidence-2.png
│   ├── evidence-3.png
│   ├── evidence-4.png
│   ├── runtime_chart.png
│   ├── sample_run.txt
│   └── test_results.txt
│
├── tests/
│   └── test_project.py
│
├── .gitignore
├── benchmark.py
├── main.py
├── README.md
└── requirements.txt
```

### Main Files and Folders

| File / Folder | Description |
|---|---|
| `main.py` | Application entry point and terminal menu |
| `courier/algorithms.py` | Merge Sort, 0/1 Knapsack, Dijkstra, path reconstruction, and Nearest Neighbor TSP |
| `courier/planner.py` | Input validation and integration of the algorithms |
| `courier/report.py` | Formats and displays the planning report |
| `data/sample_parcels.json` | Sample parcels, locations, roads, and vehicle capacity |
| `docs/` | Final project report |
| `evidence/` | Screenshots, test output, sample output, benchmark CSV, and runtime chart |
| `tests/test_project.py` | Automated unit and integration tests |
| `benchmark.py` | Runs performance measurements and exports results |
| `requirements.txt` | Lists the optional charting dependency |

---

## Requirements

- Python 3.10 or later.
- Python standard library for the core application and tests.
- Matplotlib is optional and is only needed to generate the benchmark chart.

Install the optional chart dependency:

```bash
python -m pip install matplotlib
```

---

## How to Run

Open a terminal in the `Mini-Courier-Planner` project directory.

### 1. Start the Application

```bash
python main.py
```

The terminal menu provides these options:

1. Run the sample dataset.
2. Load a custom JSON dataset.
3. Run the performance benchmark.
4. Exit.

### 2. Run the Sample Dataset Directly

```bash
python main.py --data data/sample_parcels.json
```

### 3. Run the Performance Benchmark

```bash
python benchmark.py
```

The benchmark writes its results to:

```text
evidence/benchmark_results.csv
```

When Matplotlib is installed, the runtime chart is saved to:

```text
evidence/runtime_chart.png
```

### 4. Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

The recorded test output is stored in:

```text
evidence/test_results.txt
```

---

## Dataset Format

The sample input file is:

```text
data/sample_parcels.json
```

It contains the following fields:

| Field | Description |
|---|---|
| `depot` | Starting and ending location of the delivery route |
| `capacity` | Integer vehicle carrying capacity |
| `nodes` | List of locations, including the depot |
| `edges` | Undirected roads containing `from`, `to`, and `distance` |
| `parcels` | Parcel records containing ID, destination, weight, value, priority, and deadline |

Example parcel record:

```json
{
  "id": "P01",
  "destination": "A",
  "weight": 4,
  "value": 90,
  "priority": 5,
  "deadline": "10:30"
}
```

### Input Validation

The planner checks that:

- Required dataset fields are present.
- The depot is included in the location list.
- Parcel IDs are unique.
- Every parcel destination exists in the graph.
- Parcel weights are positive.
- Parcel values and vehicle capacity are non-negative.
- Road endpoints exist in the graph.
- Road distances are non-negative, as required by Dijkstra's algorithm.

---

## Algorithm Complexity

Let:

- `P` = number of parcels
- `C` = integer vehicle capacity
- `V` = number of graph vertices (locations)
- `E` = number of graph edges (roads)

| Algorithm | Time Complexity | Space Complexity / Notes |
|---|---|---|
| Merge Sort | `O(P log P)` | `O(P)` auxiliary space |
| 0/1 Knapsack | `O(P × C)` | `O(P × C)` dynamic-programming table |
| Dijkstra with binary heap | `O((V + E) log V)` per run | Adjacency list, heap, distance and parent maps |
| Nearest Neighbor TSP | Repeated Dijkstra runs | Heuristic route approximation |

The total planning cost combines sorting, dynamic programming, graph construction, and repeated shortest-path calculations. The route-planning stage depends on the number of distinct selected destinations.

---

## Sample Dataset

The included sample dataset contains:

- **Depot:** `DEPOT`
- **Delivery locations:** `A`, `B`, `C`, `D`, `E`, and `F`
- **Vehicle capacity:** 15 kg
- **Number of parcels:** 8
- **Road network:** Undirected weighted graph

The application prints the prioritized parcel list, selected and rejected parcels, capacity usage, delivery route, shortest-path legs, and route distance.

The saved sample execution output is available at:

```text
evidence/sample_run.txt
```

---

## Testing

The automated test suite covers:

- Merge Sort ordering.
- 0/1 Knapsack selection and maximum value.
- Dijkstra shortest distance and path reconstruction.
- Sample planner integration, including capacity feasibility and depot-to-depot routing.

Run the tests with:

```bash
python -m unittest discover -s tests -v
```

The recorded test output is available in:

```text
evidence/test_results.txt
```

---

## Performance Analysis

The benchmark module measures execution time for:

- Merge Sort.
- 0/1 Knapsack.
- Dijkstra.
- Nearest Neighbor route planning.

It runs generated datasets of increasing sizes and records measured execution times. The results are saved in `evidence/benchmark_results.csv`. If Matplotlib is installed, a chart is generated at `evidence/runtime_chart.png`.

Benchmark measurements may vary depending on hardware, operating system, and Python runtime. They are observed execution times, not universal performance guarantees.

---

## Assumptions and Limitations

- The road network is undirected.
- Road distances are non-negative because Dijkstra's algorithm is used.
- Parcels are indivisible: each parcel is either selected or rejected.
- The Knapsack objective maximizes parcel `value`.
- Priority and deadline determine the sorting order; they are not additional constraints in the Knapsack objective.
- Multiple selected parcels at the same destination require only one delivery stop.
- The delivery route returns to the depot.
- Nearest Neighbor is a heuristic and may not find the globally shortest tour.
- Road distances are static dataset values; live traffic and road closures are not modelled.
- Benchmark execution times depend on the machine and runtime environment.

---

## Future Enhancements

- Add a graphical dashboard and interactive route visualization.
- Integrate real map data and live traffic information.
- Include delivery time windows and service durations.
- Support multiple vehicles and depots.
- Compare Nearest Neighbor with 2-opt and other route optimization techniques.
- Expand tests for disconnected graphs, malformed datasets, and boundary cases.
- Run repeated benchmark trials and report average execution times.

---

## Project Report and Evidence

The final project report is stored at:

```text
docs/Mini-Courier-Planner-Project-Report.pdf
```

The `evidence/` directory contains:

- `evidence-1.png` to `evidence-4.png` – project execution screenshots.
- `sample_run.txt` – saved sample application output.
- `test_results.txt` – saved automated test output.
- `benchmark_run.txt` – saved benchmark execution output.
- `benchmark_results.csv` – measured benchmark data.
- `runtime_chart.png` – benchmark runtime chart.

---

## Author

**Kumar Partha**  
B.Tech – Computer Science and Engineering (Cybersecurity)  
K.R. Mangalam University

---

## Conclusion

Mini-Courier Planner demonstrates how sorting, dynamic programming, shortest-path algorithms, and heuristic route planning can be integrated into a terminal-based Python application. It provides a workflow for prioritizing parcels, selecting parcels within vehicle capacity, finding shortest paths, and generating an approximate delivery route. The project also includes input validation, a sample dataset, automated tests, performance benchmarking, and project documentation.
