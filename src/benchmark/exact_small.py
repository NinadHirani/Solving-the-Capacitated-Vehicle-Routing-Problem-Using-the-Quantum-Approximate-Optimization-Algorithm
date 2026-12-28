"""Independent exact classical check for tiny saved CVRP instances.

Not QAOA, OR-Tools, or evidence of quantum advantage. Bounded to seven customers.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from src.problem import compute_distance_matrix, load_instance


def exact_small(instance):
    customers = sorted(instance["customers"], key=lambda row: row["id"])
    count = len(customers)
    if not 1 <= count <= 7:
        raise ValueError("Exact educational check supports 1-7 customers")
    if [row["id"] for row in customers] != list(range(1, count + 1)):
        raise ValueError("Customer IDs must be unique consecutive integers")
    vehicles, capacity = instance["num_vehicles"], instance["vehicle_capacity"]
    if not isinstance(vehicles, int) or vehicles < 1 or not isinstance(capacity, int) or capacity < 1:
        raise ValueError("Invalid capacity or vehicle count")
    demands = {c["id"]: c["demand"] for c in customers}
    if any(not isinstance(d, int) or d < 1 for d in demands.values()):
        raise ValueError("Invalid demand")
    matrix = compute_distance_matrix(instance)
    if not all(math.isfinite(float(x)) for row in matrix for x in row):
        raise ValueError("Invalid coordinates")
    best, best_routes = math.inf, None
    for order in itertools.permutations(demands):
        for route_count in range(1, min(vehicles, count) + 1):
            for cuts in itertools.combinations(range(1, count), route_count - 1):
                stops = (0,) + cuts + (count,)
                routes = [order[a:b] for a, b in zip(stops, stops[1:])]
                if any(sum(demands[i] for i in route) > capacity for route in routes):
                    continue
                total = 0.0
                for route in routes:
                    path = (0,) + route + (0,)
                    total += sum(float(matrix[a, b]) for a, b in zip(path, path[1:]))
                if total < best:
                    best, best_routes = total, routes
    return {"method": "bounded exact enumeration (classical)", "feasible": best_routes is not None,
            "routes": [list(r) for r in best_routes] if best_routes is not None else [],
            "total_distance": best if best_routes is not None else None,
            "scope": "Tiny educational baseline only; no QAOA execution."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instance", default="data/instance_seed42.json")
    args = parser.parse_args()
    print(json.dumps(exact_small(load_instance(args.instance)), indent=2))
