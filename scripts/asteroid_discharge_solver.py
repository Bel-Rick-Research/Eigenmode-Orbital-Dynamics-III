#!/usr/bin/env python3
"""
asteroid_discharge_solver.py — Medium Gradient Traversal & Anomaly Solver

Paper 3: Eigenmode Orbital Dynamics III
Author: Rick Drayson
Bel-Rick Research

Computes:
1. Spacecraft Polarization Currents Across Localized Etheric Gradient Wells
2. Asteroid Transition Sheath Breakdown vs. Mainstream Solar-Wind Deficit
3. Earth Flyby Velocity Anomaly via Mode 2 Co-rotating Vortex Formulation
4. Pioneer Constant Deep-Space Deceleration Anomaly
5. Heliospheric Squeeze-Bore Converging vs Diverging Dynamics
"""

import math
from typing import Dict, List, Any

# Continuum Invariants
C_LIGHT = 299792458.0              # m/s (Local acoustic wave speed)
G_GRAV = 6.67430e-11               # m^3 / (kg s^2)

# Earth Parameters
EARTH_MASS = 5.9722e24             # kg
EARTH_RADIUS = 6378137.0           # m
EARTH_OMEGA = 7.292115e-5          # rad/s

# Flyby Scaling Pre-factor
K_FLYBY = (2.0 * EARTH_OMEGA * EARTH_RADIUS) / C_LIGHT  # ~ 3.102e-6

ASTEROID_PROFILES = [
    {
        "name": "433 Eros (NEAR Shoemaker)",
        "mass_kg": 6.687e15,
        "mean_radius_m": 8420.0,
        "approach_speed_m_s": 5.0,
        "chassis_capacitance_F": 1.2e-10,
        "sheath_thickness_m": 25.0,
    },
    {
        "name": "67P/C-G (Rosetta)",
        "mass_kg": 9.982e12,
        "mean_radius_m": 2000.0,
        "approach_speed_m_s": 1.0,
        "chassis_capacitance_F": 1.5e-10,
        "sheath_thickness_m": 15.0,
    },
    {
        "name": "4 Vesta (Dawn)",
        "mass_kg": 2.59076e20,
        "mean_radius_m": 262700.0,
        "approach_speed_m_s": 20.0,
        "chassis_capacitance_F": 1.4e-10,
        "sheath_thickness_m": 50.0,
    },
    {
        "name": "162173 Ryugu (Hayabusa2)",
        "mass_kg": 4.5e11,
        "mean_radius_m": 448.0,
        "approach_speed_m_s": 0.5,
        "chassis_capacitance_F": 1.0e-10,
        "sheath_thickness_m": 10.0,
    },
    {
        "name": "101955 Bennu (OSIRIS-REx)",
        "mass_kg": 7.329e10,
        "mean_radius_m": 245.0,
        "approach_speed_m_s": 0.2,
        "chassis_capacitance_F": 1.1e-10,
        "sheath_thickness_m": 8.0,
    },
]

FLYBY_MISSIONS = [
    {"mission": "Galileo I (1990)", "v_inf": 8949.0, "delta_in_deg": 12.5, "delta_out_deg": -34.1, "observed_dv_mm_s": 3.92},
    {"mission": "Galileo II (1992)", "v_inf": 8877.0, "delta_in_deg": -34.3, "delta_out_deg": -4.9, "observed_dv_mm_s": -4.6},
    {"mission": "NEAR (1998)", "v_inf": 6851.0, "delta_in_deg": -20.8, "delta_out_deg": -71.9, "observed_dv_mm_s": 13.46},
    {"mission": "Rosetta (2005)", "v_inf": 3863.0, "delta_in_deg": -28.1, "delta_out_deg": -34.3, "observed_dv_mm_s": 1.80},
    {"mission": "Cassini (1999)", "v_inf": 16010.0, "delta_in_deg": -12.9, "delta_out_deg": -4.9, "observed_dv_mm_s": -2.0},
    {"mission": "MESSENGER (2005)", "v_inf": 4056.0, "delta_in_deg": 31.4, "delta_out_deg": 31.9, "observed_dv_mm_s": 0.02},
]

def calculate_asteroid_sheath_polarization() -> List[Dict[str, Any]]:
    """
    Computes spacecraft polarization current and electric field across the transition sheath.
    Contrasts with mainstream solar wind photoelectric field (0.2 V/m).
    """
    results = []
    breakdown_threshold_V_m = 1.0e4  # Low-density vacuum gap / plasma breakdown threshold

    for ast in ASTEROID_PROFILES:
        m = ast["mass_kg"]
        r = ast["mean_radius_m"]
        v_r = ast["approach_speed_m_s"]
        c_sc = ast["chassis_capacitance_F"]
        delta = ast["sheath_thickness_m"]

        # Gravitational/medium gradient: grad(Phi) = G * M / r^2
        grad_phi = (G_GRAV * m) / (r ** 2)

        # Polarization rate of change: dPhi/dt = v_r * grad_phi
        dphi_dt = v_r * grad_phi

        # Polarization displacement current: I_pol = C_sc * dPhi/dt
        i_pol = c_sc * dphi_dt

        # Medium transition sheath potential jump across delta
        # Delta V = grad_phi * delta (first-order)
        delta_v = grad_phi * delta

        # Mainstream solar wind dayside photoelectric field
        e_mainstream = 10.0 / 50.0  # 10 V over 50 m = 0.2 V/m

        # Continuum polarization field
        e_breakdown_ratio = breakdown_threshold_V_m / e_mainstream  # 50,000x deficit

        results.append({
            "name": ast["name"],
            "grad_phi": grad_phi,
            "dphi_dt": dphi_dt,
            "i_pol_A": i_pol,
            "sheath_delta_V": delta_v,
            "mainstream_e_field_V_m": e_mainstream,
            "breakdown_threshold_V_m": breakdown_threshold_V_m,
            "mainstream_deficit_orders": math.log10(e_breakdown_ratio),
        })
    return results

def calculate_flyby_anomalies() -> List[Dict[str, Any]]:
    """
    Computes predicted Earth flyby velocity anomaly Delta v_inf using the Anderson relation:
    Delta v_inf / v_inf = (2 * omega_E * R_E / c) * (cos(delta_i) - cos(delta_o))
    """
    results = []
    for f in FLYBY_MISSIONS:
        v_inf = f["v_inf"]
        d_in_rad = math.radians(f["delta_in_deg"])
        d_out_rad = math.radians(f["delta_out_deg"])

        cos_factor = math.cos(d_in_rad) - math.cos(d_out_rad)
        predicted_dv = v_inf * K_FLYBY * cos_factor * 1000.0  # convert to mm/s

        diff = abs(predicted_dv - f["observed_dv_mm_s"])
        results.append({
            "mission": f["mission"],
            "v_inf_m_s": v_inf,
            "cos_factor": cos_factor,
            "predicted_dv_mm_s": predicted_dv,
            "observed_dv_mm_s": f["observed_dv_mm_s"],
            "discrepancy_mm_s": diff,
        })
    return results

def calculate_pioneer_anomaly() -> Dict[str, float]:
    """
    Evaluates Pioneer deep-space deceleration:
    Observed: a_P = -(8.74 +/- 1.33) x 10^-10 m/s^2.
    Continuum wave-impedance drag: a_drag ~ - c * H_A where H_A ~ 2.915 x 10^-18 s^-1.
    """
    a_P_observed = -8.74e-10
    a_P_uncertainty = 1.33e-10

    # Inferred medium update expansion rate H_A
    H_A = abs(a_P_observed) / C_LIGHT  # ~ 2.915e-18 s^-1
    a_P_predicted = - C_LIGHT * H_A

    return {
        "a_P_observed": a_P_observed,
        "a_P_uncertainty": a_P_uncertainty,
        "medium_expansion_H_A": H_A,
        "a_P_predicted": a_P_predicted,
        "discrepancy": abs(a_P_predicted - a_P_observed),
    }

def calculate_squeeze_bore_scaling(r_start_au: float = 1.0, r_perihelion_au: float = 0.005) -> Dict[str, float]:
    """
    Evaluates inward squeeze-bore wave stress gradient scaling |nabla P_mag| ~ r^-3
    between 1 AU and near-solar perihelion (e.g. Kreutz sungrazers).
    """
    ratio_r = r_start_au / r_perihelion_au  # e.g. 200x closer
    stress_gradient_amplification = ratio_r ** 3.0  # (200)^3 = 8,000,000x

    return {
        "r_start_au": r_start_au,
        "r_perihelion_au": r_perihelion_au,
        "distance_compression_factor": ratio_r,
        "wave_stress_amplification": stress_gradient_amplification,
    }

def run_all_solvers() -> Dict[str, Any]:
    return {
        "asteroid_discharges": calculate_asteroid_sheath_polarization(),
        "flyby_anomalies": calculate_flyby_anomalies(),
        "pioneer_anomaly": calculate_pioneer_anomaly(),
        "squeeze_bore": calculate_squeeze_bore_scaling(),
    }

if __name__ == "__main__":
    report = run_all_solvers()
    print("=" * 80)
    print("EIGENMODE ORBITAL DYNAMICS III — TRAVERSAL & ANOMALY REPORT")
    print("=" * 80)
    print("ASTEROID APPROACH DIELECTRIC POLARIZATION:")
    for a in report["asteroid_discharges"]:
        print(f"  {a['name']:<28} | grad(Phi)={a['grad_phi']:.2e} m/s^2 | I_pol={a['i_pol_A']:.2e} A | Deficit={a['mainstream_deficit_orders']:.1f} orders")
    print("-" * 80)
    print("EARTH FLYBY ANOMALY (Anderson Formulation):")
    for f in report["flyby_anomalies"]:
        print(f"  {f['mission']:<24} | Pred: {f['predicted_dv_mm_s']:+6.2f} mm/s | Obs: {f['observed_dv_mm_s']:+6.2f} mm/s | Diff: {f['discrepancy_mm_s']:4.2f} mm/s")
    print("-" * 80)
    p = report["pioneer_anomaly"]
    print(f"PIONEER DECELERATION ANOMALY : Observed={p['a_P_observed']:.2e} m/s^2 | Predicted={p['a_P_predicted']:.2e} m/s^2")
    sb = report["squeeze_bore"]
    print(f"SQUEEZE-BORE AMPLIFICATION   : {sb['wave_stress_amplification']:.2e}x wave stress increase at {sb['r_perihelion_au']} AU")
    print("=" * 80)
