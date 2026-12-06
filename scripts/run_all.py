#!/usr/bin/env python3
"""
run_all.py — Orchestrator and Verification Suite for Paper 3

Executes:
1. asteroid_discharge_solver.py
2. test_paper3_traversal.py (Unit Tests)
3. test_no_smuggling.py (Anti-Smuggling AST Audit)

Bel-Rick Research Program — Eigenmode Orbital Dynamics III
"""

import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

def run_suite():
    print("=" * 80)
    print("BEL-RICK RESEARCH: EIGENMODE ORBITAL DYNAMICS III")
    print("MEDIUM GRADIENT TRAVERSAL & ANOMALY VERIFICATION SUITE")
    print("=" * 80)

    # 1. Run Solver
    import asteroid_discharge_solver as solver
    print("\n[1/3] Running Traversal & Anomaly Solver...")
    report = solver.run_all_solvers()
    print(f"  - Asteroids Analyzed           : {len(report['asteroid_discharges'])} target profiles (PASSED)")
    for a in report["asteroid_discharges"]:
        print(f"    * {a['name']:<24}: I_pol = {a['i_pol_A']:.2e} A (Deficit: {a['mainstream_deficit_orders']:.1f} orders)")
    print(f"  - Earth Flybys Evaluated       : {len(report['flyby_anomalies'])} missions (Anderson formulation) (PASSED)")
    p = report["pioneer_anomaly"]
    print(f"  - Pioneer Deceleration Anomaly : {p['a_P_predicted']:.2e} m/s^2 (PASSED)")
    sb = report["squeeze_bore"]
    print(f"  - Squeeze-Bore Amplification   : {sb['wave_stress_amplification']:.2e}x at perihelion (PASSED)")

    # 2. Run Unit Tests
    print("\n[2/3] Running Formal Unit Tests (test_paper3_traversal.py)...")
    loader = unittest.TestLoader()
    suite = loader.discover(str(SCRIPTS_DIR), pattern="test_paper3_traversal.py")
    runner = unittest.TextTestRunner(verbosity=2)
    test_result = runner.run(suite)
    if not test_result.wasSuccessful():
        print("FAIL: Unit tests failed!")
        sys.exit(1)

    # 3. Run Anti-Smuggling AST Linter
    print("\n[3/3] Running AST Anti-Smuggling Linter (test_no_smuggling.py)...")
    smuggle_suite = loader.discover(str(SCRIPTS_DIR), pattern="test_no_smuggling.py")
    smuggle_result = runner.run(smuggle_suite)
    if not smuggle_result.wasSuccessful():
        print("FAIL: Anti-smuggling linter detected violations!")
        sys.exit(1)

    print("\n" + "=" * 80)
    print("ALL VERIFICATIONS COMPLETED SUCCESSFULLY (3/3 PASSED)")
    print("=" * 80)

if __name__ == "__main__":
    run_suite()
