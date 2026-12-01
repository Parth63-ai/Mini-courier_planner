from .algorithms import merge_sort, zero_one_knapsack, build_graph, nearest_neighbor_tsp

def validate(data):
    required = {"depot", "capacity", "nodes", "edges", "parcels"}
    missing = required - set(data)
    if missing:
        raise ValueError("Missing dataset fields: " + ", ".join(sorted(missing)))
    if data["depot"] not in data["nodes"]:
        raise ValueError("Depot must be included in nodes.")
    ids = set()
    for p in data["parcels"]:
        for field in ("id", "destination", "weight", "value", "priority", "deadline"):
            if field not in p:
                raise ValueError(f"Parcel missing field: {field}")
        if p["id"] in ids:
            raise ValueError(f"Duplicate parcel ID: {p['id']}")
        ids.add(p["id"])
        if p["destination"] not in data["nodes"]:
            raise ValueError(f"Unknown destination for {p['id']}")
        if int(p["weight"]) <= 0 or int(p["value"]) < 0:
            raise ValueError(f"Invalid weight/value for {p['id']}")
    if int(data["capacity"]) < 0:
        raise ValueError("Capacity cannot be negative.")

def create_plan(data):
    validate(data)
    # Highest priority first, then earliest deadline, then parcel ID.
    ordered = merge_sort(data["parcels"],
        key=lambda p: (-int(p["priority"]), str(p["deadline"]), str(p["id"])))
    selected, value, weight = zero_one_knapsack(ordered, int(data["capacity"]))
    graph = build_graph(data["nodes"], data["edges"])
    destinations = [p["destination"] for p in selected]
    route, distance, legs = nearest_neighbor_tsp(graph, str(data["depot"]), destinations)
    return {
        "prioritized": ordered,
        "selected": selected,
        "rejected": [p for p in ordered if p not in selected],
        "total_value": value,
        "total_weight": weight,
        "remaining_capacity": int(data["capacity"]) - weight,
        "route": route,
        "route_distance": distance,
        "route_legs": legs
    }
