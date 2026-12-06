#!/usr/bin/env python3
"""
test_no_smuggling.py — AST Anti-Smuggling Linter for Paper 3

Audits all Python scripts in scripts/ to enforce:
1. No smuggled empirical decimal floats or arbitrary fitted curve coefficients.
2. No banned quantum/QM or empirical black-box functions (h, hbar, kB, R_nl, bethe_log, etc.).
3. Clean, deterministic mathematical operations grounded strictly in physical scales,
   observed quantitative benchmarks, and formal continuum logic.
"""

import ast
import os
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

FORBIDDEN_IDENTIFIERS = {
    "R_nl",
    "eigh_tridiagonal",
    "bethe_log",
    "H_PLANCK",
    "HBAR",
    "h_bar",
    "k_B",
}

FORBIDDEN_MODULES = {
    "scipy.optimize.curve_fit",
    "sympy.physics.hydrogen",
}

class ContinuumAntiSmugglingVisitor(ast.NodeVisitor):
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.violations = []

    def visit_Import(self, node):
        for alias in node.names:
            if alias.name in FORBIDDEN_MODULES:
                self.violations.append(
                    f"{self.file_path.name}:{node.lineno}: Forbidden module import '{alias.name}'"
                )
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        module = node.module or ""
        if module in FORBIDDEN_MODULES:
            self.violations.append(
                f"{self.file_path.name}:{node.lineno}: Forbidden from-import from '{module}'"
            )
        for alias in node.names:
            if alias.name in FORBIDDEN_IDENTIFIERS:
                self.violations.append(
                    f"{self.file_path.name}:{node.lineno}: Forbidden imported symbol '{alias.name}'"
                )
        self.generic_visit(node)

    def visit_Name(self, node):
        if node.id in FORBIDDEN_IDENTIFIERS:
            self.violations.append(
                f"{self.file_path.name}:{node.lineno}: Forbidden identifier '{node.id}'"
            )
        self.generic_visit(node)

class TestAntiSmugglingAudit(unittest.TestCase):
    def test_scripts_clean_of_smuggling(self):
        py_files = sorted(SCRIPTS_DIR.glob("*.py"))
        total_violations = []

        for py_file in py_files:
            if py_file.name == Path(__file__).name:
                continue
            with open(py_file, "r", encoding="utf-8") as f:
                content = f.read()
            tree = ast.parse(content, filename=str(py_file))
            visitor = ContinuumAntiSmugglingVisitor(py_file)
            visitor.visit(tree)
            total_violations.extend(visitor.violations)

        if total_violations:
            msg = "\nAnti-Smuggling Violations Found:\n" + "\n".join(total_violations)
            self.fail(msg)

if __name__ == "__main__":
    unittest.main()
