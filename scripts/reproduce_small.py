"""Bounded CPU comparison; does not overwrite published benchmark artifacts."""
import importlib.metadata as metadata
import json
import statistics
from contextlib import redirect_stdout
from pathlib import Path
import sys

from src.benchmark.exact_small import exact_small
from src.problem import compute_distance_matrix, generate_instance, load_instance
from src.quantum.qaoa_solver import solve_cvrp_qaoa
from src.quantum.qubo_builder import build_cvrp_qubo, decode_qubo_solution


def run():
    root = Path(__file__).resolve().parents[1]
    saved = exact_small(load_instance(str(root / "data/instance_seed42.json")))
    instance = generate_instance(seed=99, num_customers=2, num_vehicles=1, capacity=15)
    matrix = compute_distance_matrix(instance)
    qubo = build_cvrp_qubo(instance, matrix, {"coverage": 100, "capacity": 100})
    reference = exact_small(instance)
    runs = []
    for seed in (42, 43, 44):
        with redirect_stdout(sys.stderr):
            result = solve_cvrp_qaoa(qubo, p_layers=1, max_iter=8, shots=128, seed=seed)
        decoded = decode_qubo_solution(result["best_bitstring"], instance, matrix)
        feasible = bool(decoded["feasible"])
        runs.append({
            "seed": seed, "qubits": result["num_qubits"], "feasible": feasible,
            "distance": float(decoded["total_distance"]) if feasible else None,
            "seconds": result["runtime_seconds"],
        })
    distances = [r["distance"] for r in runs if r["feasible"]]
    return {
        "scope": "Small CPU simulation; failed runs excluded from distance statistics",
        "versions": {key: metadata.version(key) for key in (
            "qiskit", "qiskit-aer", "qiskit-algorithms", "qiskit-optimization",
            "numpy", "scipy", "ortools")},
        "saved_three_customer_exact": saved,
        "two_customer_exact": reference,
        "config": {"instance_seed": 99, "layers": 1, "max_iterations": 8, "shots": 128},
        "runs": runs, "feasible_count": len(distances),
        "feasible_distance_population_variance": statistics.pvariance(distances) if len(distances) > 1 else None,
        "runtime_population_variance": statistics.pvariance(r["seconds"] for r in runs),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
