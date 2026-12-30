# Quantum Vehicle Routing Project

Comparative study of classical (OR-Tools) and quantum (QAOA/Qiskit) optimization for a Capacitated Vehicle Routing Problem (CVRP).

## Overview

This project implements a complete pipeline for solving CVRP using both classical and quantum approaches:

- **Classical:** Google OR-Tools with Guided Local Search (GLS) metaheuristic
- **Quantum:** Quantum Approximate Optimization Algorithm (QAOA) via Qiskit, running on a statevector simulator

The goal is to provide a clear, reproducible comparison that demonstrates the full quantum optimization workflow — from mathematical formulation through QUBO construction, Ising mapping, and QAOA execution — and honestly benchmarks quantum performance against classical baselines.

## Problem Instance

| Parameter | Value |
|-----------|-------|
| Customers | 3 (nodes 1–3) |
| Depot | Node 0 |
| Vehicles | 2 |
| Vehicle Capacity (Q) | 15 |
| Random Seed | 42 |

The instance is generated deterministically from `seed=42` and saved to `data/instance_seed42.json`.

> **Note:** The default out-of-the-box configuration uses 3 customers (17 qubits) to ensure fast simulation. Running with 4 customers (24 qubits) is available as an opt-in but takes significantly longer (>1 hour) due to exponential simulation scaling.

## Project Structure

```
quantum-vehicle-routing/
├── data/                           # Generated CVRP instances (JSON)
├── docs/
│   ├── math_derivation.md          # Full theory + QUBO derivation
│   ├── literature_review.md        # Survey of 5 key papers
│   ├── report.md                   # Complete project report
│   └── repo_structure.md           # Repository structure docs
├── notebooks/
│   └── exploration.py              # Interactive walkthrough (Jupyter-compatible)
├── presentation/
│   └── slides.html                 # Self-contained HTML presentation
├── results/
│   ├── benchmark_table.csv         # Solver comparison metrics
│   └── figures/                    # All generated plots
├── src/
│   ├── problem.py                  # Instance generation & distance matrix
│   ├── classical/
│   │   ├── ortools_solver.py       # OR-Tools GLS solver
│   │   └── milp_solver.py          # MILP solver (stub — stretch goal)
│   ├── quantum/
│   │   ├── qubo_builder.py         # CVRP → QUBO (position encoding)
│   │   ├── ising_converter.py      # QUBO → Ising Hamiltonian
│   │   └── qaoa_solver.py          # QAOA via Qiskit
│   ├── benchmark/
│   │   └── compare.py              # Solver comparison & CSV output
│   └── visualize/
│       └── plots.py                # Publication-quality matplotlib figures
├── tests/                          # research regression tests (pytest)
├── run_all.py                      # One-command full pipeline execution
├── requirements.txt                # Python dependencies
└── README.md
```

## Installation

```bash
git clone https://github.com/NinadHirani/Solving-the-Capacitated-Vehicle-Routing-Problem-Using-the-Quantum-Approximate-Optimization-Algorithm.git
cd Solving-the-Capacitated-Vehicle-Routing-Problem-Using-the-Quantum-Approximate-Optimization-Algorithm
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

**Requirements:** Python 3.11+ | Qiskit 2.x | OR-Tools 9.x

## Usage

### Run the full pipeline (recommended)

```bash
python run_all.py
```

This generates the instance, runs both solvers, saves the benchmark CSV, and produces all figures. Results appear in `results/`.

**Options:**
```bash
python run_all.py --customers 3       # number of customers (default: 3)
python run_all.py --qaoa-layers 2     # QAOA circuit depth (default: 2)
python run_all.py --max-iter 100      # QAOA max classical iterations (default: 100)
python run_all.py --seed 42           # random seed (default: 42)
```

**Expected Runtime:**
- The default 3-customer run (17 qubits) takes ~50 seconds to complete on a standard laptop CPU.
- A 4-customer run (24 qubits) takes over an hour to simulate in pure Python without acceleration.

### Run individual solvers

```python
from src.problem import generate_instance, compute_distance_matrix
from src.classical.ortools_solver import solve_cvrp_ortools
from src.quantum.qubo_builder import build_cvrp_qubo
from src.quantum.qaoa_solver import solve_cvrp_qaoa

# Generate instance
instance = generate_instance(seed=42, num_customers=4, num_vehicles=2, capacity=15)
dist_matrix = compute_distance_matrix(instance)

# Classical solve
ortools_result = solve_cvrp_ortools(instance, dist_matrix)

# Quantum solve
qubo = build_cvrp_qubo(instance, dist_matrix, {"coverage": 300.0, "capacity": 300.0})
qaoa_result = solve_cvrp_qaoa(qubo, p_layers=2)
```

### Run tests

```bash
python -m pytest tests/ -v
```

### Interactive exploration

Open `notebooks/exploration.py` in VS Code or Jupyter (supports `# %%` cell markers):

```bash
# In VS Code: just open the file — it supports interactive Python cells
# In Jupyter: jupyter notebook, then open the .py file
```

### View presentation

Open `presentation/slides.html` in any browser. Navigate with arrow keys.

## Results

See `results/benchmark_table.csv` for the full comparison. Key findings:

- **OR-Tools** finds near-optimal solutions instantly
- **QAOA** provides a valid but currently inferior approach — limited by qubit overhead, penalty sensitivity, and simulation cost
- This is consistent with published literature — quantum advantage for VRP is not expected at this problem scale

## Documentation

- [Mathematical Derivation](docs/math_derivation.md) — Full theory from graph basics through QUBO and Ising mapping
- [Literature Review](docs/literature_review.md) — Survey of 5 key papers on quantum VRP
- [Project Report](docs/report.md) — Complete 12-section report with results and discussion

## Tech Stack

| Component | Tool |
|-----------|------|
| Language | Python 3.13 |
| Quantum SDK | Qiskit 2.5, qiskit-optimization 0.7, qiskit-aer 0.17 |
| Classical Optimizer | Google OR-Tools 9.15 |
| Visualization | Matplotlib 3.11 |
| Testing | pytest 9.1 |

## License

MIT License — see [LICENSE](LICENSE).

## Cite this work

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23394482.svg)](https://doi.org/10.5281/zenodo.23394482)

If you use this code or the study, please cite the accompanying preprint:

> Hirani, Ninad (2026). *Solving the Capacitated Vehicle Routing Problem Using the Quantum Approximate Optimization Algorithm: A Benchmark Against Classical Guided Local Search*. Zenodo. DOI [10.5281/zenodo.23394482](https://doi.org/10.5281/zenodo.23394482). Licensed under CC BY 4.0.

```bibtex
@misc{hirani2026cvrpqaoa,
  author       = {Hirani, Ninad},
  title        = {{Solving the Capacitated Vehicle Routing Problem Using the Quantum Approximate Optimization Algorithm: A Benchmark Against Classical Guided Local Search}},
  month        = oct,
  year         = 2026,
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.23394482},
  url          = {https://doi.org/10.5281/zenodo.23394482}
}
```

### Reproducible tiny classical reference

Run `python -m src.benchmark.exact_small --instance data/instance_seed42.json` to verify the saved three-customer example independently by exhaustive classical enumeration (at most seven customers). It returns feasible route `[1, 2, 3]` and distance approximately 137.7065 for the saved seed. Run `python -m unittest tests.test_exact_small -v` for deterministic, capacity and boundary checks. This is a small classical baseline, not a QAOA result or evidence of a quantum advantage. The original benchmarks and research remain intact.

## Portfolio verification

The CI workflow runs the repository’s full Python test suite using CPU simulators and records the resolved dependency versions. It does not run the long default full benchmark, publish results, or claim quantum hardware execution. For a quick independent check of the saved three-customer fixture, run `python -m unittest tests.test_exact_small -v`. The exact classical reference is an intentionally tiny-scale check, not a scalable solver. The published comparison and its limitations remain unchanged.

### Bounded CPU reproduction (development check)

The small reproduction uses a frozen Python 3.12 dependency set recorded in
`requirements-reproduction.txt`. Existing published benchmark files are unchanged.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-reproduction.txt
OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 python -m scripts.reproduce_small
```

The check reproduces the saved three-customer exact classical distance
137.70652494158617 and runs a separate two-customer, eight-qubit CPU simulation
with seeds 42–44, one layer, eight optimizer iterations and 128 shots.
On the recorded environment, one of three simulated runs was feasible; its
distance was 138.0032 (exact classical reference 138.00318019730673).
The other two runs were infeasible and excluded from distance statistics.
This is a diagnostic check of solver behavior, not a reproduction of the
full published benchmark. It does not demonstrate quantum advantage.
Timings vary by machine. The script prints JSON to stdout and optimizer
progress to stderr; it never rewrites the original benchmark files.

The development solver now honors the caller's requested shot count through
the sampler's default shots. Prior published results remain historical.
