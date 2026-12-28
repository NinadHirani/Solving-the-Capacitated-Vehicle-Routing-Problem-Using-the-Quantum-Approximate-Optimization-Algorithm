import unittest
from pathlib import Path
from src.benchmark.exact_small import exact_small
from src.problem import generate_instance, load_instance, compute_distance_matrix

class ExactBaselineTest(unittest.TestCase):
    def test_saved_seed_exact_classical_route(self):
        source=Path(__file__).resolve().parents[1]/"data"/"instance_seed42.json"
        inst=load_instance(source)
        result=exact_small(inst)
        self.assertTrue(result["feasible"])
        self.assertEqual(sorted(i for route in result["routes"] for i in route),[1,2,3])
        self.assertAlmostEqual(result["total_distance"],137.7065,places=3)
        capacity=inst["vehicle_capacity"]
        demands={c["id"]:c["demand"] for c in inst["customers"]}
        self.assertTrue(all(sum(demands[i] for i in r)<=capacity for r in result["routes"]))
    def test_infeasible_and_bounds(self):
        instance=generate_instance(42,3,1,2)
        self.assertFalse(exact_small(instance)["feasible"])
        with self.assertRaises(ValueError):
            exact_small(generate_instance(42,8,2,5))
    def test_deterministic_instance_and_symmetric_matrix(self):
        a=generate_instance(42,3,2,15)
        self.assertEqual(a,generate_instance(42,3,2,15))
        dm=compute_distance_matrix(a)
        self.assertTrue((dm==dm.T).all())
        self.assertTrue((dm.diagonal()==0).all())
