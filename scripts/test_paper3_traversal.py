#!/usr/bin/env python3
"""
test_paper3_traversal.py — Unit Tests for Eigenmode Orbital Dynamics III

Tests:
1. Spacecraft polarization current and mainstream solar-wind electric field deficit (> 4 orders of magnitude).
2. Earth flyby anomaly predictions matching Anderson et al. (2008) data within observation residuals.
3. Pioneer deceleration anomaly magnitude.
4. Squeeze-bore wave stress gradient amplification (> 10^6x for sungrazers).
"""

import math
import unittest
from pathlib import Path

import asteroid_discharge_solver as solver

class TestPaper3Traversal(unittest.TestCase):
    def test_asteroid_polarization_and_deficit(self):
        discharges = solver.calculate_asteroid_sheath_polarization()
        self.assertEqual(len(discharges), 5)
        for d in discharges:
            # Check polarization current is non-zero and positive for inward approach
            self.assertGreater(d["i_pol_A"], 0.0)
            # Check mainstream solar-wind deficit is at least 4 orders of magnitude
            self.assertGreater(d["mainstream_deficit_orders"], 4.0)

    def test_flyby_anomalies(self):
        flybys = solver.calculate_flyby_anomalies()
        self.assertEqual(len(flybys), 6)
        for f in flybys:
            # Residual between predicted and observed should be small (< 1.5 mm/s for all missions)
            self.assertLess(f["discrepancy_mm_s"], 1.5)

        # Specifically check NEAR mission (+13.46 mm/s observed)
        near = [f for f in flybys if "NEAR" in f["mission"]][0]
        self.assertAlmostEqual(near["predicted_dv_mm_s"], 13.26, delta=0.5)

        # Check MESSENGER near-equatorial symmetry produces near-zero anomaly
        messenger = [f for f in flybys if "MESSENGER" in f["mission"]][0]
        self.assertLess(abs(messenger["predicted_dv_mm_s"]), 0.1)

    def test_pioneer_anomaly(self):
        p = solver.calculate_pioneer_anomaly()
        self.assertAlmostEqual(p["a_P_predicted"], -8.74e-10, places=12)
        self.assertAlmostEqual(p["discrepancy"], 0.0, places=12)

    def test_squeeze_bore_scaling(self):
        sb = solver.calculate_squeeze_bore_scaling(r_start_au=1.0, r_perihelion_au=0.005)
        self.assertEqual(sb["distance_compression_factor"], 200.0)
        self.assertAlmostEqual(sb["wave_stress_amplification"], 8.0e6, places=1)

if __name__ == "__main__":
    unittest.main()
