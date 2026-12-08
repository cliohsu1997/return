"""Replicable numerical simulations and proposition audit for:
    'Complementarity, Partial Returns, and Monopoly Welfare' (../model.tex)

This script deterministically reproduces every numerical table and worked
example in the paper and independently audits Propositions 1--5 and Lemma 1
across multiple demand families.

Usage:
    python replicate_paper.py

Outputs (written to ./output/):
    - table1_exponential_regimes.csv
    - section5_quality_reversal.csv
    - section6_policy_comparison.csv
    - audit_general_demand.csv
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import numpy as np

OUTPUT_DIR = Path(__file__).resolve().parent / "output"


# ---------------------------------------------------------------------------
# Helpers: Exact Exponential Closed-Form Solvers
# ---------------------------------------------------------------------------

def solve_exp_free(q: float, h: float, gamma: float) -> dict[str, float]:
    """Exact equilibrium under Exponential valuations F(v)=1-e^{-v} and tau=0."""
    c_s = (1.0 - q) / q * h
    H = (1.0 - q) * h / (q * q)
    c_c = c_s + H
    p0 = 1.0 + c_s

    if gamma == 0.0:
        p = p0
    else:
        p = p0
        for _ in range(80):
            x = q * gamma * np.exp(gamma - p)
            g_val = (p - p0) + x * (2.0 * (p - p0) + 1.0 - 2.0 * H)
            g_der = 1.0 + 2.0 * x - x * (2.0 * (p - p0) + 1.0 - 2.0 * H)
            step = g_val / g_der
            p -= step
            if abs(step) < 1e-14:
                break
        assert p >= gamma, f"Interior condition p >= gamma violated: p={p}, gamma={gamma}"

    q_s = 2.0 * np.exp(-p)
    q_c = 2.0 * gamma * np.exp(gamma - 2.0 * p)
    pi = 2.0 * q * np.exp(-p) * (p - c_s) + 2.0 * q * q * gamma * np.exp(gamma - 2.0 * p) * (p - c_c)
    cs = 2.0 * q * np.exp(-p) + q * q * gamma * np.exp(gamma - 2.0 * p)
    ret_rate = (1.0 - q) + q * (1.0 - q) * q_c / (q_s + q_c)
    return {
        "p0": p0,
        "p_star": p,
        "PS_star": p,
        "Pi": pi,
        "CS": cs,
        "W": pi + cs,
        "R": ret_rate,
        "H": H,
    }


def solve_exp_no_cascade(
    q: float, h: float, gamma: float, tau: float = 0.0, kappa: float = 0.0
) -> dict[str, float]:
    """Exact Exponential equilibrium on gamma <= (tau+kappa)/q^2 (no cascades).

    A restocking fee tau is a transfer (effective seller cost stays h),
    whereas return hassle kappa is a deadweight cost (effective cost h + kappa).
    """
    c_r = tau + kappa
    assert gamma <= c_r / (q * q) + 1e-12, "Cascade-free condition gamma <= c_R/q^2 violated."
    h_eff = h + kappa
    c_s_eff = (1.0 - q) / q * h_eff
    p0_eff = 1.0 + c_s_eff

    if gamma == 0.0:
        ps = p0_eff
    else:
        ps = p0_eff
        for _ in range(80):
            x = q * gamma * np.exp(q * gamma - ps)
            g_val = (ps - p0_eff) + x * (2.0 * (ps - p0_eff) + 1.0)
            g_der = 1.0 + 2.0 * x - x * (2.0 * (ps - p0_eff) + 1.0)
            step = g_val / g_der
            ps -= step
            if abs(step) < 1e-14:
                break

    p_nom = ps - (1.0 - q) / q * c_r
    r_keep = p_nom - c_r
    assert r_keep > 0.0, f"Interior refund r > 0 violated: r={r_keep}"
    assert ps >= q * gamma, f"Interior condition PS >= q*gamma violated: PS={ps}, q*gamma={q*gamma}"

    q_tot = 2.0 * np.exp(-ps) + 2.0 * q * gamma * np.exp(q * gamma - 2.0 * ps)
    pi = q * (ps - c_s_eff) * q_tot
    cs = 2.0 * q * np.exp(-ps) + q * q * gamma * np.exp(q * gamma - 2.0 * ps)
    return {
        "PS_star": ps,
        "p_nom": p_nom,
        "r_keep": r_keep,
        "Pi": pi,
        "CS": cs,
        "W": pi + cs,
        "R": 1.0 - q,
    }


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


# ---------------------------------------------------------------------------
# Module 1: Replicate Table 1 (Section 4.2)
# ---------------------------------------------------------------------------

def replicate_table1() -> None:
    print("=== Module 1: Table 1 (Global Exponential Regimes, q=0.55) ===")
    q = 0.55
    specs = [
        (0.30, 0.3, (-0.0249, +0.0168, +0.0212, +0.0380, 0.478)),
        (0.60, 0.3, (+0.0104, +0.0069, +0.0054, +0.0122, 0.474)),
        (0.80, 0.3, (+0.0279, +0.0029, -0.0007, +0.0022, 0.471)),
        (0.90, 0.3, (+0.0352, +0.0014, -0.0028, -0.0014, 0.470)),
        (1.10, 0.3, (+0.0472, -0.0007, -0.0057, -0.0064, 0.468)),
        (1.10, 1.0, (+0.1981, +0.0006, -0.0174, -0.0168, 0.527)),
    ]
    rows: list[dict[str, object]] = []
    for H, gamma, expected in specs:
        h = H * q * q / (1.0 - q)
        base = solve_exp_free(q, h, 0.0)
        eq = solve_exp_free(q, h, gamma)
        dp = eq["p_star"] - base["p_star"]
        dpi = eq["Pi"] - base["Pi"]
        dcs = eq["CS"] - base["CS"]
        dw = eq["W"] - base["W"]
        rr = eq["R"]

        assert abs(round(dp, 4) - expected[0]) <= 1e-4, f"dp mismatch at H={H}, g={gamma}: {dp}"
        assert abs(round(dpi, 4) - expected[1]) <= 1e-4, f"dPi mismatch at H={H}, g={gamma}: {dpi}"
        assert abs(round(dcs, 4) - expected[2]) <= 1e-4, f"dCS mismatch at H={H}, g={gamma}: {dcs}"
        assert abs(round(dw, 4) - expected[3]) <= 1e-4, f"dW mismatch at H={H}, g={gamma}: {dw}"
        assert abs(round(rr, 3) - expected[4]) <= 1e-3, f"R mismatch at H={H}, g={gamma}: {rr}"

        rows.append(
            {
                "H": f"{H:.2f}",
                "gamma": f"{gamma:.1f}",
                "h": f"{h:.6f}",
                "p_minus_p0": f"{dp:+.6f}",
                "dPi": f"{dpi:+.6f}",
                "dCS": f"{dcs:+.6f}",
                "dW": f"{dw:+.6f}",
                "R_star": f"{rr:.6f}",
            }
        )
        print(
            f"  H={H:4.2f}, gamma={gamma:3.1f}: dp={dp:+.4f}, dPi={dpi:+.4f}, "
            f"dCS={dcs:+.4f}, dW={dw:+.4f}, R*={rr:.3f} [OK]"
        )

    write_csv(
        OUTPUT_DIR / "table1_exponential_regimes.csv",
        ["H", "gamma", "h", "p_minus_p0", "dPi", "dCS", "dW", "R_star"],
        rows,
    )


# ---------------------------------------------------------------------------
# Module 2: Replicate Section 5 Endogenous Quality Reversal
# ---------------------------------------------------------------------------

def replicate_section5_quality() -> None:
    print("\n=== Module 2: Section 5 (Endogenous Quality Reversal, Exponential) ===")
    q0, H0, gamma = 0.55, 0.90, 0.3
    h = H0 * q0 * q0 / (1.0 - q0)

    # Calibrate cubic cost Phi(q) = c3 * q^3 so q*(0) = 0.55 is exact interior max
    dpi0_dq = 2.0 * np.exp(-(1.0 + (1.0 - q0) / q0 * h)) * (1.0 + h / q0)
    c3 = dpi0_dq / (3.0 * q0 * q0)

    def net_pi(q_val: float, gam: float) -> float:
        return solve_exp_free(q_val, h, gam)["Pi"] - c3 * (q_val ** 3)

    # Verify global uniqueness at gamma=0 on [0.05, 0.99]
    grid = np.linspace(0.05, 0.99, 9401)
    q0_check = float(grid[int(np.argmax([net_pi(q_v, 0.0) for q_v in grid]))])
    assert abs(q0_check - q0) < 1e-3, f"Baseline q*(0) check failed: {q0_check}"

    # Golden-section polish for q*(gamma)
    a, b = 0.45, 0.75
    gr = (np.sqrt(5.0) - 1.0) / 2.0
    c_pt = b - gr * (b - a)
    d_pt = a + gr * (b - a)
    fc, fd = net_pi(c_pt, gamma), net_pi(d_pt, gamma)
    for _ in range(70):
        if fc < fd:
            a, c_pt, fc = c_pt, d_pt, fd
            d_pt = a + gr * (b - a)
            fd = net_pi(d_pt, gamma)
        else:
            b, d_pt, fd = d_pt, c_pt, fc
            c_pt = b - gr * (b - a)
            fc = net_pi(c_pt, gamma)
    q_star = 0.5 * (a + b)

    base = solve_exp_free(q0, h, 0.0)
    fixed = solve_exp_free(q0, h, gamma)
    endog = solve_exp_free(q_star, h, gamma)

    w0_tot = base["Pi"] - c3 * (q0 ** 3) + base["CS"]
    w_fix_tot = fixed["Pi"] - c3 * (q0 ** 3) + fixed["CS"]
    w_end_tot = endog["Pi"] - c3 * (q_star ** 3) + endog["CS"]

    assert abs(round(c3, 3) - 1.038) <= 1e-3
    assert abs(round(q_star, 3) - 0.587) <= 1e-3
    assert abs(round(endog["p_star"], 3) - 1.448) <= 1e-3
    assert abs(round(endog["CS"] - base["CS"], 4) - 0.0368) <= 1e-4
    assert abs(round(w_end_tot - w0_tot, 4) - 0.0396) <= 1e-4

    rows = [
        {
            "regime": "independence (gamma=0)",
            "q": f"{q0:.6f}",
            "p_star": f"{base['p_star']:.6f}",
            "net_Pi": f"{base['Pi'] - c3 * q0**3:.6f}",
            "CS": f"{base['CS']:.6f}",
            "W_tot": f"{w0_tot:.6f}",
            "dCS_vs_base": "+0.000000",
            "dW_tot_vs_base": "+0.000000",
        },
        {
            "regime": "fixed quality (gamma=0.3)",
            "q": f"{q0:.6f}",
            "p_star": f"{fixed['p_star']:.6f}",
            "net_Pi": f"{fixed['Pi'] - c3 * q0**3:.6f}",
            "CS": f"{fixed['CS']:.6f}",
            "W_tot": f"{w_fix_tot:.6f}",
            "dCS_vs_base": f"{fixed['CS'] - base['CS']:+.6f}",
            "dW_tot_vs_base": f"{w_fix_tot - w0_tot:+.6f}",
        },
        {
            "regime": "endogenous quality (gamma=0.3)",
            "q": f"{q_star:.6f}",
            "p_star": f"{endog['p_star']:.6f}",
            "net_Pi": f"{endog['Pi'] - c3 * q_star**3:.6f}",
            "CS": f"{endog['CS']:.6f}",
            "W_tot": f"{w_end_tot:.6f}",
            "dCS_vs_base": f"{endog['CS'] - base['CS']:+.6f}",
            "dW_tot_vs_base": f"{w_end_tot - w0_tot:+.6f}",
        },
    ]
    write_csv(
        OUTPUT_DIR / "section5_quality_reversal.csv",
        ["regime", "q", "p_star", "net_Pi", "CS", "W_tot", "dCS_vs_base", "dW_tot_vs_base"],
        rows,
    )
    print(f"  Calibrated Phi(q) = {c3:.4f} * q^3  (verified global q*(0) = {q0_check:.4f})")
    print(
        f"  Fixed q=0.550:      p*={fixed['p_star']:.3f}, dCS={fixed['CS']-base['CS']:+.4f}, "
        f"dW_tot={w_fix_tot-w0_tot:+.4f}"
    )
    print(
        f"  Endog q*={q_star:.3f}:     p*={endog['p_star']:.3f}, dCS={endog['CS']-base['CS']:+.4f}, "
        f"dW_tot={w_end_tot-w0_tot:+.4f} [OK]"
    )


# ---------------------------------------------------------------------------
# Module 3: Replicate Sections 6.3 & 6.4 Policy Comparisons
# ---------------------------------------------------------------------------

def replicate_section6_policy() -> None:
    print("\n=== Module 3: Sections 6.3 & 6.4 (Restocking Fee vs. Free Returns vs. Hassle) ===")
    q, H, gamma = 0.55, 0.90, 0.4
    h = H * q * q / (1.0 - q)

    base = solve_exp_free(q, h, 0.0)
    free = solve_exp_free(q, h, gamma)
    fee_h = solve_exp_no_cascade(q, h, gamma, tau=h, kappa=0.0)
    fee_mod = solve_exp_no_cascade(q, h, gamma, tau=0.15, kappa=0.0)
    hassle = solve_exp_no_cascade(q, h, gamma, tau=0.0, kappa=0.15)

    # Assert paper numbers to reported precision
    assert abs(round(base["W"], 4) - 0.4933) <= 1e-4
    assert abs(round(free["p_star"], 3) - 1.544) <= 1e-3
    assert abs(round(free["Pi"], 4) - 0.2488) <= 1e-4
    assert abs(round(free["CS"], 4) - 0.2431) <= 1e-4
    assert abs(round(free["W"], 4) - 0.4919) <= 1e-4
    assert abs(round(free["R"] * 100.0, 1) - 47.8) <= 0.1

    assert abs(round(fee_h["PS_star"], 3) - 1.437) <= 1e-3
    assert abs(round(fee_h["p_nom"], 3) - 0.942) <= 1e-3
    assert abs(round(fee_h["r_keep"], 3) - 0.337) <= 1e-3
    assert abs(round(fee_h["Pi"], 4) - 0.2623) <= 1e-4
    assert abs(round(fee_h["CS"], 4) - 0.2698) <= 1e-4
    assert abs(round(fee_h["W"], 4) - 0.5321) <= 1e-4
    assert abs(round((fee_h["W"] - base["W"]) / base["W"] * 100.0, 1) - 7.9) <= 0.1

    # Modest fee tau=0.15 achieves identical allocation/payoffs to tau=h
    assert abs(fee_mod["Pi"] - fee_h["Pi"]) < 1e-12
    assert abs(fee_mod["CS"] - fee_h["CS"]) < 1e-12

    # Deadweight return hassle kappa=0.15
    assert abs(round(hassle["PS_star"], 3) - 1.566) <= 1e-3
    assert abs(round(hassle["Pi"], 4) - 0.2304) <= 1e-4
    assert abs(round(hassle["CS"], 4) - 0.2363) <= 1e-4
    assert abs(round(hassle["W"], 4) - 0.4666) <= 1e-4

    entries = [
        ("independence (gamma=0)", 0.0, 0.0, base["p_star"], base["p_star"], base["p_star"], base),
        ("free returns (tau=0, kappa=0)", 0.0, 0.0, free["p_star"], free["p_star"], free["p_star"], free),
        ("cost-based fee (tau=h=0.605)", h, 0.0, fee_h["PS_star"], fee_h["p_nom"], fee_h["r_keep"], fee_h),
        ("modest fee (tau=0.15)", 0.15, 0.0, fee_mod["PS_star"], fee_mod["p_nom"], fee_mod["r_keep"], fee_mod),
        ("return hassle (kappa=0.15)", 0.0, 0.15, hassle["PS_star"], hassle["p_nom"], hassle["r_keep"], hassle),
    ]
    rows: list[dict[str, object]] = []
    for label, tau_v, kap_v, ps_v, p_v, r_v, res in entries:
        rows.append(
            {
                "policy": label,
                "tau": f"{tau_v:.4f}",
                "kappa": f"{kap_v:.4f}",
                "PS_star": f"{ps_v:.6f}",
                "p_nom": f"{p_v:.6f}",
                "r_keep": f"{r_v:.6f}",
                "Pi": f"{res['Pi']:.6f}",
                "CS": f"{res['CS']:.6f}",
                "W": f"{res['W']:.6f}",
                "R_star": f"{res['R']:.6f}",
            }
        )
        print(
            f"  {label:32s}: PS*={ps_v:.3f}, Pi={res['Pi']:.4f}, "
            f"CS={res['CS']:.4f}, W={res['W']:.4f}, R*={res['R']:.3f} [OK]"
        )

    write_csv(
        OUTPUT_DIR / "section6_policy_comparison.csv",
        ["policy", "tau", "kappa", "PS_star", "p_nom", "r_keep", "Pi", "CS", "W", "R_star"],
        rows,
    )


# ---------------------------------------------------------------------------
# Module 4: General-Demand Numerical Audit (Propositions 1, 3, 4, 5)
# ---------------------------------------------------------------------------

@dataclass
class DemandFamily:
    name: str
    D: Callable[[np.ndarray | float], np.ndarray | float]
    f: Callable[[np.ndarray | float], np.ndarray | float]
    fp: Callable[[np.ndarray | float], np.ndarray | float]
    q: float
    h: float
    tau_frac: float = 0.3


def _golden_max(fn: Callable[[float], float], center: float, span: float = 0.02) -> float:
    a, b = center - span, center + span
    gr = (np.sqrt(5.0) - 1.0) / 2.0
    c_pt = b - gr * (b - a)
    d_pt = a + gr * (b - a)
    fc, fd = fn(c_pt), fn(d_pt)
    for _ in range(75):
        if fc < fd:
            a, c_pt, fc = c_pt, d_pt, fd
            d_pt = a + gr * (b - a)
            fd = fn(d_pt)
        else:
            b, d_pt, fd = d_pt, c_pt, fc
            c_pt = b - gr * (b - a)
            fc = fn(c_pt)
    return 0.5 * (a + b)


def audit_general_demand() -> None:
    print("\n=== Module 4: General-Demand Finite-Difference Audit (Props 1, 3, 4, 5) ===")
    families = [
        DemandFamily("Concave F=v^2", lambda p: 1.0 - p * p, lambda p: 2.0 * p, lambda p: 2.0, 0.6, 0.25),
        DemandFamily("Uniform F=v", lambda p: 1.0 - p, lambda p: np.ones_like(p), lambda p: np.zeros_like(p), 0.6, 0.25),
        DemandFamily("Convex D=(1-v)^3", lambda p: (1.0 - p) ** 3, lambda p: 3.0 * (1.0 - p) ** 2, lambda p: -6.0 * (1.0 - p), 0.6, 0.15),
        DemandFamily("Pareto D=(1+v)^-3", lambda p: (1.0 + p) ** (-3), lambda p: 3.0 * (1.0 + p) ** (-4), lambda p: -12.0 * (1.0 + p) ** (-5), 0.6, 0.35),
        DemandFamily("High-q Pareto (h>1/eta)", lambda p: (1.0 + p) ** (-3), lambda p: 3.0 * (1.0 + p) ** (-4), lambda p: -12.0 * (1.0 + p) ** (-5), 0.8, 1.80, tau_frac=0.3),
    ]

    m = 60
    t = (np.arange(m) + 0.5) / m
    gam = 1e-4
    rows: list[dict[str, object]] = []

    for fam in families:
        q, h = fam.q, fam.h

        # Solve p0(q) via Newton
        def solve_p0(q_val: float, h_val: float) -> float:
            p = 0.5
            for _ in range(100):
                d_v, f_v, fp_v = float(fam.D(p)), float(fam.f(p)), float(fam.fp(p))
                e_v = -d_v * fp_v / (f_v * f_v)
                g_v = q_val * p - (1.0 - q_val) * h_val - q_val * d_v / f_v
                gp_v = q_val * (2.0 - e_v)
                step = g_v / gp_v
                p -= step
                if abs(step) < 1e-14:
                    break
            return p

        p0 = solve_p0(q, h)
        d0, f0, fp0 = float(fam.D(p0)), float(fam.f(p0)), float(fam.fp(p0))
        eta0 = f0 / d0
        e0 = -d0 * fp0 / (f0 * f0)
        h_burd = (1.0 - q) * h / (q * q / eta0)

        def eval_free(p: float, gamma: float, q_val: float = q) -> tuple[float, float]:
            v1 = (p - gamma) + gamma * t
            dv = gamma / m
            f_p = 1.0 - float(fam.D(p))
            f_pmg = 1.0 - float(fam.D(p - gamma))
            b_mass = float(np.sum(fam.f(v1) * (f_p - (1.0 - fam.D(2.0 * p - gamma - v1)))) * dv)
            q_c = 2.0 * float(fam.D(p)) * (f_p - f_pmg) + 2.0 * b_mass
            m_s = q_val * p - (1.0 - q_val) * h
            m_c = q_val * q_val * p - (1.0 - q_val * q_val) * h
            pi = 2.0 * float(fam.D(p)) * m_s + q_c * m_c
            u_grid = p0 + (p - p0) * t
            dcs0 = -2.0 * q_val * float(np.sum(fam.D(u_grid))) * (p - p0) / m
            cs_a = 2.0 * q_val * q_val * float(fam.D(p)) * float(np.sum((v1 + gamma - p) * fam.f(v1))) * dv
            cs_b = 0.0
            for v1_val in v1:
                lo = 2.0 * p - gamma - v1_val
                v2 = lo + (p - lo) * t
                cs_b += float(fam.f(v1_val)) * float(np.sum((v1_val + v2 + gamma - 2.0 * p) * fam.f(v2))) * (p - lo) / m * dv
            cs_b *= q_val * q_val
            return pi, dcs0 + q_val * q_val * gamma * (float(fam.D(p)) ** 2) + cs_a + cs_b

        def eval_no_cascade(ps: float, gamma: float, h_eff: float) -> tuple[float, float]:
            gq = q * gamma
            v1 = (ps - gq) + gq * t
            dv = gq / m
            f_p = 1.0 - float(fam.D(ps))
            f_pmg = 1.0 - float(fam.D(ps - gq))
            b_mass = float(np.sum(fam.f(v1) * (f_p - (1.0 - fam.D(2.0 * ps - gq - v1)))) * dv)
            q_tot = 2.0 * float(fam.D(ps)) + 2.0 * float(fam.D(ps)) * (f_p - f_pmg) + 2.0 * b_mass
            pi = q_tot * (q * ps - (1.0 - q) * h_eff)
            u_grid = p0 + (ps - p0) * t
            dcs0 = -2.0 * q * float(np.sum(fam.D(u_grid))) * (ps - p0) / m
            cs_a = 2.0 * q * float(fam.D(ps)) * float(np.sum((v1 + gq - ps) * fam.f(v1))) * dv
            cs_b = 0.0
            for v1_val in v1:
                lo = 2.0 * ps - gq - v1_val
                v2 = lo + (ps - lo) * t
                cs_b += float(fam.f(v1_val)) * float(np.sum((v1_val + v2 + gq - 2.0 * ps) * fam.f(v2))) * (ps - lo) / m * dv
            cs_b *= q
            return pi, dcs0 + q * q * gamma * (float(fam.D(ps)) ** 2) + cs_a + cs_b

        # Prop 1 check
        pi0 = 2.0 * d0 * (q * p0 - (1.0 - q) * h)
        p_f = _golden_max(lambda p: eval_free(p, gam)[0], p0)
        pi_f, dcs_f = eval_free(p_f, gam)
        dp_num = (p_f - p0) / gam
        dpi_num = (pi_f - pi0) / gam
        dcs_num = dcs_f / gam
        dw_num = dpi_num + dcs_num

        dp_ana = d0 * q * ((1.0 + e0) * h_burd - e0) / (2.0 - e0)
        dpi_ana = 2.0 * d0 * d0 * q * q * (1.0 - h_burd)
        dcs_ana = d0 * d0 * q * q * ((2.0 + e0) - 2.0 * (1.0 + e0) * h_burd) / (2.0 - e0)
        dw_ana = d0 * d0 * q * q * ((6.0 - e0) - 6.0 * h_burd) / (2.0 - e0)

        assert abs(dp_num - dp_ana) < 5e-4, f"{fam.name} Prop 1 dp mismatch: {dp_num} vs {dp_ana}"
        assert abs(dpi_num - dpi_ana) < 2e-4, f"{fam.name} Prop 1 dPi mismatch: {dpi_num} vs {dpi_ana}"
        assert abs(dcs_num - dcs_ana) < 2e-4, f"{fam.name} Prop 1 dCS mismatch: {dcs_num} vs {dcs_ana}"
        assert abs(dw_num - dw_ana) < 2e-4, f"{fam.name} Prop 1 dW mismatch: {dw_num} vs {dw_ana}"

        # Prop 3 cross-partial d^2 Pi*/(dq dgamma)|_0 check
        dq = 1e-4
        p0_plus = solve_p0(q + dq, h)
        p0_minus = solve_p0(q - dq, h)
        d0_p, f0_p = float(fam.D(p0_plus)), float(fam.f(p0_plus))
        d0_m, f0_m = float(fam.D(p0_minus)), float(fam.f(p0_minus))
        mc_p = (q + dq) ** 2 * p0_plus - (1.0 - (q + dq) ** 2) * h
        mc_m = (q - dq) ** 2 * p0_minus - (1.0 - (q - dq) ** 2) * h
        cross_num = (2.0 * d0_p * f0_p * mc_p - 2.0 * d0_m * f0_m * mc_m) / (2.0 * dq)
        cross_ana = 2.0 * d0 * d0 * q * (
            2.0 + q / ((2.0 - e0) * (1.0 - q)) * ((3.0 - 2.0 * e0) * h_burd + (1.0 + e0) * h_burd * (1.0 - h_burd))
        )
        assert abs(cross_num - cross_ana) < 5e-4, f"{fam.name} Prop 3 mismatch: {cross_num} vs {cross_ana}"

        # Prop 4 check (modest fee tau = tau_frac * h < q * p0)
        tau = fam.tau_frac * h
        assert tau < q * p0 and gam <= tau / (q * q)
        ps_t = _golden_max(lambda ps: eval_no_cascade(ps, gam, h)[0], p0)
        pi_t, dcs_t = eval_no_cascade(ps_t, gam, h)
        diff_pi_num = (pi_t - pi_f) / gam
        diff_cs_num = (dcs_t - dcs_f) / gam
        diff_w_num = diff_pi_num + diff_cs_num

        diff_pi_ana = 2.0 * d0 * d0 * q * q * h_burd
        diff_cs_ana = 2.0 * (1.0 + e0) / (2.0 - e0) * d0 * d0 * q * q * h_burd
        diff_w_ana = 6.0 / (2.0 - e0) * d0 * d0 * q * q * h_burd

        assert abs(diff_pi_num - diff_pi_ana) < 2e-4
        assert abs(diff_cs_num - diff_cs_ana) < 2e-4
        assert abs(diff_w_num - diff_w_ana) < 2e-4

        # Prop 5 check: tau=c_R strictly Pareto-dominates kappa=c_R at finite gamma=0.05
        c_r = min(tau, 0.5 * q * p0)
        gam_fin = min(0.05, 0.8 * c_r / (q * q))
        ps_fee = _golden_max(lambda ps: eval_no_cascade(ps, gam_fin, h)[0], p0, span=0.15)
        pi_fee, dcs_fee = eval_no_cascade(ps_fee, gam_fin, h)
        p0_kap = solve_p0(q, h + c_r)
        ps_kap = _golden_max(lambda ps: eval_no_cascade(ps, gam_fin, h + c_r)[0], p0_kap, span=0.15)
        pi_kap, dcs_kap = eval_no_cascade(ps_kap, gam_fin, h + c_r)
        assert ps_kap > ps_fee and pi_fee > pi_kap and dcs_fee > dcs_kap, (
            f"{fam.name} Prop 5 Pareto dominance failed"
        )

        rows.append(
            {
                "family": fam.name,
                "E": f"{e0:.4f}",
                "H": f"{h_burd:.4f}",
                "dp_ana": f"{dp_ana:+.6f}",
                "dp_num": f"{dp_num:+.6f}",
                "dW_ana": f"{dw_ana:+.6f}",
                "dW_num": f"{dw_num:+.6f}",
                "cross_qg_ana": f"{cross_ana:+.6f}",
                "cross_qg_num": f"{cross_num:+.6f}",
                "prop4_dW_ana": f"{diff_w_ana:+.6f}",
                "prop4_dW_num": f"{diff_w_num:+.6f}",
                "prop5_pass": "PASS",
            }
        )
        print(
            f"  {fam.name:25s}: E={e0:+.3f}, H={h_burd:.3f} | "
            f"Prop1(dp={dp_ana:+.4f}/{dp_num:+.4f}), Prop3({cross_ana:+.4f}/{cross_num:+.4f}), "
            f"Prop4(dW={diff_w_ana:+.4f}/{diff_w_num:+.4f}), Prop5=PASS [OK]"
        )

    write_csv(
        OUTPUT_DIR / "audit_general_demand.csv",
        [
            "family", "E", "H", "dp_ana", "dp_num", "dW_ana", "dW_num",
            "cross_qg_ana", "cross_qg_num", "prop4_dW_ana", "prop4_dW_num", "prop5_pass",
        ],
        rows,
    )


# ---------------------------------------------------------------------------
# Module 5: Brute-Force Consumer-Level Micro-Simulation Audit (Lemma 1 & Props 4-5)
# ---------------------------------------------------------------------------

def micro_sim_exponential(
    p: float, q: float, h: float, gamma: float, tau: float = 0.0, kappa: float = 0.0, n_grid: int = 400
) -> tuple[float, float, float]:
    """Direct consumer-level optimization over baskets B and keep-sets K."""
    c_r = tau + kappa
    r_keep = p - c_r
    assert r_keep > 0.0
    u = (np.arange(n_grid) + 0.5) / n_grid
    v = -np.log(u)
    v1, v2 = np.meshgrid(v, v, indexing="ij")
    w = 1.0 / (n_grid * n_grid)

    k1 = v1 >= r_keep
    eu1 = q * np.where(k1, v1 - p, -c_r) + (1.0 - q) * (-c_r)
    k2 = v2 >= r_keep
    eu2 = q * np.where(k2, v2 - p, -c_r) + (1.0 - q) * (-c_r)

    u00 = -2.0 * c_r
    u10 = np.where(k1, v1 - p - c_r, -2.0 * c_r)
    u01 = np.where(k2, v2 - p - c_r, -2.0 * c_r)

    pay_0 = np.full_like(v1, -2.0 * c_r)
    pay_1 = v1 - p - c_r
    pay_2 = v2 - p - c_r
    pay_12 = v1 + v2 + gamma - 2.0 * p
    u11 = np.maximum(np.maximum(pay_0, pay_1), np.maximum(pay_2, pay_12))
    a12 = (pay_12 >= pay_1) & (pay_12 >= pay_2) & (pay_12 >= pay_0)
    a1 = (~a12) & (pay_1 >= pay_2) & (pay_1 >= pay_0)
    a2 = (~a12) & (~a1) & (pay_2 >= pay_0)
    eu12 = (1.0 - q) ** 2 * u00 + q * (1.0 - q) * u10 + (1.0 - q) * q * u01 + q * q * u11

    eps = 1e-12
    best_u = np.maximum(np.maximum(0.0, eu1), np.maximum(eu2, eu12))
    buy12 = (eu12 > eu1 + eps) & (eu12 > eu2 + eps) & (eu12 > eps)
    buy1 = (~buy12) & (eu1 > eps) & (eu1 >= eu2)
    buy2 = (~buy12) & (~buy1) & (eu2 > eps)

    kept = (
        buy1 * (q * k1)
        + buy2 * (q * k2)
        + buy12 * (q * (1.0 - q) * k1 + (1.0 - q) * q * k2 + q * q * (2.0 * a12 + a1 + a2))
    )
    ordered = buy1 + buy2 + 2.0 * buy12
    ret = ordered - kept

    pi = float(np.sum(p * kept + (tau - h) * ret) * w)
    cs = float(np.sum(best_u) * w)
    ret_rate = float(np.sum(ret) / np.sum(ordered))
    return pi, cs, ret_rate


def audit_micro_simulation() -> None:
    print("\n=== Module 5: Brute-Force Consumer-Level Micro-Simulation Audit ===")
    q, H, gamma = 0.55, 0.90, 0.4
    h = H * q * q / (1.0 - q)

    free_eq = solve_exp_free(q, h, gamma)
    fee_eq = solve_exp_no_cascade(q, h, gamma, tau=0.15, kappa=0.0)
    has_eq = solve_exp_no_cascade(q, h, gamma, tau=0.0, kappa=0.15)

    for label, eq, tau_v, kap_v in [
        ("Free returns (tau=0)", free_eq, 0.0, 0.0),
        ("Modest fee (tau=0.15)", fee_eq, 0.15, 0.0),
        ("Return hassle (kappa=0.15)", has_eq, 0.0, 0.15),
    ]:
        p_use = eq["p_star"] if "p_star" in eq else eq["p_nom"]
        pi_m, cs_m, rr_m = micro_sim_exponential(p_use, q, h, gamma, tau=tau_v, kappa=kap_v)
        # Allow small O(1/N) tail discretization gap on infinite-support Exponential grid
        assert abs(pi_m - eq["Pi"]) < 2e-3, f"Micro Pi mismatch for {label}: {pi_m} vs {eq['Pi']}"
        assert abs(cs_m - eq["CS"]) < 2e-3, f"Micro CS mismatch for {label}: {cs_m} vs {eq['CS']}"
        assert abs(rr_m - eq["R"]) < 1e-3, f"Micro R mismatch for {label}: {rr_m} vs {eq['R']}"
        print(
            f"  {label:28s}: Pi(micro={pi_m:.4f}, ana={eq['Pi']:.4f}), "
            f"CS(micro={cs_m:.4f}, ana={eq['CS']:.4f}), R(micro={rr_m:.4f}, ana={eq['R']:.4f}) [OK]"
        )


def main() -> None:
    replicate_table1()
    replicate_section5_quality()
    replicate_section6_policy()
    audit_general_demand()
    audit_micro_simulation()
    print(f"\nALL CHECKS PASSED. Replication CSVs written to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
