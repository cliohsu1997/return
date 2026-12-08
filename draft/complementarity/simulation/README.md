# Replication Package: Complementarity, Partial Returns, and Monopoly Welfare

This directory contains the self-contained, deterministic replication script and
generated outputs for the working paper `../model.tex` (`../model.pdf`).

## Requirements

- Python 3.10+
- `numpy`

No random seeds or external datasets are used; all solvers rely on deterministic
Newton / golden-section optimization and quadrature.

## How to Replicate

From this directory, run:

```bash
python replicate_paper.py
```

The script verifies all assertions against the exact numbers reported in
`../model.tex` and writes four CSV files into `output/`:

| Output file | Paper reference | What it replicates / verifies |
| --- | --- | --- |
| `output/table1_exponential_regimes.csv` | Section 4.2, Table 1 | Global Exponential equilibrium changes (`q = 0.55`, `H = 0.30..1.10`, `\gamma = 0.3, 1.0`). |
| `output/section5_quality_reversal.csv` | Section 5, numerical example | Endogenous quality reversal under cubic cost `\Phi(q) = 1.038 q^3` at `q_0 = 0.55, H = 0.90, \gamma = 0.3`. |
| `output/section6_policy_comparison.csv` | Sections 6.3–6.4, numerical examples | Comparison of independence, free returns (`\tau = 0`), cost-based fee (`\tau = h`), modest fee (`\tau = 0.15`), and deadweight return hassle (`\kappa = 0.15`) at `q = 0.55, H = 0.90, \gamma = 0.4`. |
| `output/audit_general_demand.csv` | Propositions 1, 3, 4, and 5 | Finite-difference verification across Concave (`F=v^2`), Uniform (`F=v`), Convex (`D=(1-v)^3`), and Pareto (`D=(1+v)^{-3}`, including high-`q` where `h > 1/\eta`) demand. |

In addition, Module 5 of `replicate_paper.py` runs a brute-force consumer-level
micro-simulation (directly optimizing basket `B \subseteq \{1,2\}` and ex-post
keep set `K \subseteq B` over a 2D grid) to verify Lemma 1 and Propositions 4–5.
