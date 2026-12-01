def fmt_num(x):
    return str(int(x)) if float(x).is_integer() else f"{x:.2f}"

def show_report(data, plan):
    print("\n" + "=" * 68)
    print("                    MINI-COURIER PLANNER")
    print("=" * 68)
    print("\n[1] PARCEL PRIORITIZATION - MERGE SORT")
    print(f"{'ID':<8}{'Destination':<14}{'Weight':>8}{'Value':>8}{'Priority':>10}{'Deadline':>12}")
    print("-" * 60)
    for p in plan["prioritized"]:
        print(f"{p['id']:<8}{p['destination']:<14}{p['weight']:>8}{p['value']:>8}{p['priority']:>10}{p['deadline']:>12}")

    print("\n[2] OPTIMAL PACKING - 0/1 KNAPSACK (DYNAMIC PROGRAMMING)")
    print(f"Vehicle capacity : {data['capacity']} kg")
    print(f"Selected weight  : {plan['total_weight']} kg")
    print(f"Remaining capacity: {plan['remaining_capacity']} kg")
    print(f"Total parcel value: {plan['total_value']}")
    print("Selected parcels :", ", ".join(p["id"] for p in plan["selected"]) or "None")
    print("Rejected parcels :", ", ".join(p["id"] for p in plan["rejected"]) or "None")

    print("\n[3] DELIVERY ROUTE - DIJKSTRA + NEAREST-NEIGHBOR TSP")
    print("Depot             :", data["depot"])
    print("Route             :", " -> ".join(plan["route"]))
    print("Total route length:", fmt_num(plan["route_distance"]), "distance units")
    if plan["route_legs"]:
        print("Shortest-path legs:")
        for leg in plan["route_legs"]:
            print("  " + " -> ".join(leg))
    else:
        print("No delivery stops selected; vehicle remains at depot.")

    print("\n[4] THEORETICAL COMPLEXITY")
    print("Merge Sort        : O(P log P)")
    print("0/1 Knapsack      : O(P x C) time and space")
    print("Dijkstra          : O((V + E) log V) per run")
    print("Nearest Neighbor  : Repeated Dijkstra; heuristic TSP approximation")
    print("P=parcels, C=capacity, V=locations, E=roads.")
    print("=" * 68)

def show_menu():
    print("\nMINI-COURIER PLANNER")
    print("1. Run sample dataset")
    print("2. Load custom JSON dataset")
    print("3. Run performance benchmark")
    print("4. Exit")
