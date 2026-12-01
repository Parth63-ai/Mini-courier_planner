import csv
import random
import time
from pathlib import Path
from courier.algorithms import merge_sort, zero_one_knapsack, build_graph, dijkstra, nearest_neighbor_tsp

def generated_case(n):
    rng = random.Random(8100 + n)
    nodes = ["DEPOT"] + [f"L{i}" for i in range(1, n + 1)]
    edges = []
    for i in range(n):
        edges.append({"from": nodes[i], "to": nodes[i+1], "distance": rng.randint(1, 20)})
    for _ in range(2*n):
        a, b = rng.sample(range(n+1), 2)
        edges.append({"from": nodes[a], "to": nodes[b], "distance": rng.randint(1, 25)})
    parcels = [{"id": f"P{i}", "destination": nodes[i+1], "weight": rng.randint(1, 8),
                "value": rng.randint(10, 100), "priority": rng.randint(1, 5),
                "deadline": f"{8+i%10:02d}:{(i*7)%60:02d}"} for i in range(n)]
    return nodes, edges, parcels

def measure(fn):
    start = time.perf_counter()
    fn()
    return time.perf_counter() - start

def run_benchmarks():
    rows = []
    for n in (10, 20, 40, 80):
        nodes, edges, parcels = generated_case(n)
        graph = build_graph(nodes, edges)
        cap = n * 4
        selected_destinations = [p["destination"] for p in parcels[:min(8, n)]]
        rows.append({
            "parcels": n, "locations": n+1, "roads": len(edges),
            "merge_sort_seconds": measure(lambda: merge_sort(parcels, key=lambda p: (-p["priority"], p["deadline"]))),
            "knapsack_seconds": measure(lambda: zero_one_knapsack(parcels, cap)),
            "dijkstra_seconds": measure(lambda: dijkstra(graph, "DEPOT")),
            "nearest_neighbor_seconds": measure(lambda: nearest_neighbor_tsp(graph, "DEPOT", selected_destinations))
        })
    out = Path(__file__).parent / "evidence"
    out.mkdir(exist_ok=True)
    csv_path = out / "benchmark_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("\\nBENCHMARK RESULTS (seconds; machine-dependent)")
    print(f"{'Parcels':>8} {'Merge sort':>14} {'Knapsack':>14} {'Dijkstra':>14} {'NN TSP':>14}")
    for r in rows:
        print(f"{r['parcels']:>8} {r['merge_sort_seconds']:>14.8f} {r['knapsack_seconds']:>14.8f} {r['dijkstra_seconds']:>14.8f} {r['nearest_neighbor_seconds']:>14.8f}")
    print("CSV saved:", csv_path)
    try:
        import matplotlib.pyplot as plt
        labels = [str(r["parcels"]) for r in rows]
        plt.figure(figsize=(9, 5))
        for field, label in [
            ("merge_sort_seconds", "Merge Sort"),
            ("knapsack_seconds", "0/1 Knapsack"),
            ("dijkstra_seconds", "Dijkstra"),
            ("nearest_neighbor_seconds", "Nearest Neighbor TSP")
        ]:
            plt.plot(labels, [r[field] for r in rows], marker="o", label=label)
        plt.xlabel("Number of parcels / delivery locations")
        plt.ylabel("Execution time (seconds)")
        plt.title("Mini-Courier Planner Runtime Comparison")
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        chart = out / "runtime_chart.png"
        plt.savefig(chart, dpi=160)
        plt.close()
        print("Chart saved:", chart)
    except ImportError:
        print("Optional chart package missing. Run: python -m pip install matplotlib")

if __name__ == "__main__":
    run_benchmarks()
