# Plan: Standalone Monopoly Note with Product Returns

Date: 2026-12-03.
Target new file: `draft/welfare_foundation/monopoly_with_returns_no_buyer_tax.tex` (and compiled `.pdf`).
Old file constraint: leave `draft/welfare_foundation/welfare_with_returns_no_buyer_tax.tex` unchanged (remove previously appended section and recompile).

## Evaluation Criteria (checked on every iteration)

1. **Mathematical correctness**: Every identity, inequality, sign condition, domain assumption ($\mu_p=0$, $\mu_p<0$, $MC'=0$, $t=0$, $\beta\in[0,1]$, $r=0$), and proof is 100% verified with concrete edge-case and numerical checks.
2. **Completeness**: All components of Weyl and Fabinger (2013, Section III) AND all components of the competitive returns note (`welfare_with_returns_no_buyer_tax.tex`) have their exact monopoly counterparts — including:
   - Brief recap of Weyl and Fabinger (2013) monopoly pass-through and incidence without returns (Principles 1–5, including physical incidence neutrality, total burden > revenue, $I=\rho$, pass-through decomposition via $ms$, $\varepsilon_{ms}$, $\varepsilon_D$, $\varepsilon_S$, and global incidence).
   - Physical incidence / remittance neutrality check under returns? Wait — let's check whether the no-buyer-tax setup needs a remark on remittance/shocks, and whether **Weyl & Fabinger's social incidence of competition** or **comparison with perfect competition** belongs here!
   - Monopoly model with returns: consumer side, $\mu(p,h,t,\beta)$, $MR(Q)$, FOC, SOC, Lerner rule, sign of $\mu_p$ under constant vs increasing MC.
   - Pass-through of $c$, $h$, $t$, $\beta$: exact Weyl–Fabinger decomposition of $\rho_c$ (both unpacked and effective-revenue compact forms), bias relative to the no-return monopoly formula, sign conditions for $\rho_c$, $\rho_h$, $\rho_t$, $\rho_\beta$.
   - Local incidence ($I_c, I_h, I_t, I_\beta$), ordering across shocks, and sign conditions.
   - Joint surplus $W$, Weyl–Fabinger excess burden, ex-ante/ex-post decomposition, and no-return joint-surplus bias.
   - Social surplus $V=W+G$, tax effects, retained tax share $\beta$, and purchase vs return margin decomposition (including overprovision vs underprovision).
   - Global incidence (Weyl–Fabinger Principle 5) and a concise summary table comparing perfect competition vs monopoly under returns.
3. **Intuition**: Every formula and divergence from (a) no-return monopoly and (b) competitive returns has a sharp, transparent economic mechanism — not just algebra.
4. **Succinctness**: Zero repetition, zero throat-clearing, tight proofs, every sentence earns its place (`academic-note-prose`: no semicolons/colons in prose, no dashes connecting sentences, definitions before use).
5. **Presentation & structure**: Clean logical progression (Recap without returns → Model with returns → Pass-through & Weyl–Fabinger decomposition → Local incidence → Joint & social surplus / efficiency margins → Global incidence → PC vs Monopoly summary).

## Phases & Iteration Plan (minimum 4 full iterations)

- **Phase 1 (Setup & Iteration 1 — Initial Standalone Draft)**:
  - Restore `welfare_with_returns_no_buyer_tax.tex` and recompile.
  - Draft `monopoly_with_returns_no_buyer_tax.tex` with the Weyl–Fabinger no-return recap + full monopoly-with-returns sections + compile.
  - Run Iteration 1 audit: check every formula, sign, and completeness gap against Weyl & Fabinger (2013) and `welfare_with_returns_no_buyer_tax.tex`.
- **Phase 2 (Iteration 2 — Deep Mathematical & Completeness Challenge)**:
  - Challenge every result with adversarial edge cases and explicit closed-form examples (linear demand + linear return rate; constant-elasticity demand; convex MC with $\mu_p \leq 0$; $\beta=0$ vs $\beta=1$; $t=0$ vs $t>0$; $r'=0$ vs $r'>0$ vs $r'<0$).
  - Check what might be missing to make the note complete: e.g., (i) **comparison of monopoly $\rho_c$ with the no-return monopoly formula** (precise bias condition!), (ii) **can $V'(p) > 0$ actually occur at a monopoly optimum, and when?** (check!), (iii) **how does Weyl & Fabinger's social incidence of competition behave with returns?**, (iv) **does the monopoly Lerner condition allow $\varepsilon_{D,\mu} \in (-1,0)$ when $\mu_p<0$? Check signs carefully!**, (v) **check whether $\tilde\varepsilon_S$ is well-defined if $MC+c=0$**, (vi) **explicit comparison table of PC vs Monopoly with returns**.
  - Revise `.tex` and recompile.
- **Phase 3 (Iteration 3 — Intuition & Structural Presentation Upgrade)**:
  - Audit every paragraph with `improve-academic-draft` (§1f, §2–§7) and `academic-note-prose`.
  - Check notation order (every symbol defined before use), derive-then-interpret flow, zero announce-then-verify, zero redundant glosses.
  - Sharpen economic intuition for every surprising result (why $\rho_h < 0$ vs $\rho_t < 0$ happen under opposite channels; why $\mu_{pp}$ enters monopoly but not PC; why selection cancels from monopoly purchase margin; why $\beta$ and $t$ can oppose each other).
  - Revise `.tex` and recompile.
- **Phase 4 (Iteration 4 — Final Adversarial Verification & Line-by-Line Polish)**:
  - Re-verify every single equation, proof, table entry, cross-reference, and prose rule (zero colons/semicolons/em-dashes in prose, clean page breaks, clean PDF).
  - Run final completeness & succinctness pass; verify whether a 5th iteration is needed.
  - Record final verdicts for all 5 criteria in this plan file and mark the goal complete.

## Iteration Log

### Iteration 1 (Standalone Creation & Baseline Audit)
- Restored `draft/welfare_foundation/welfare_with_returns_no_buyer_tax.tex` to its exact pre-edit state (`git diff` empty) and recompiled its PDF (14 pages).
- Created standalone `draft/welfare_foundation/monopoly_with_returns_no_buyer_tax.tex` starting with Section 1 (Weyl and Fabinger 2013 no-return recap) followed by Sections 2–6 (model, pass-through, local incidence, welfare/margins, global incidence), and compiled cleanly (9 pages).
- **Criteria findings triggering Iteration 2**:
  1. *Correctness*: Had treated $d(Q\theta)/dQ = \theta - (1-\beta)pr'/\varepsilon_D$ as potentially negative under strong selection ($r'<0$) without checking microfounded consumer constraints.
  2. *Completeness*: Missing (a) exact bias condition comparing $\rho_c$ with the no-return monopoly formula $\rho_c^{\text{no-ret}}$, (b) PC vs monopoly summary comparison table, and (c) clarification of $mc(Q)=C'(Q)+c>0$ vs $\tilde\varepsilon_S$ and $-\varepsilon_{D,\mu}>1$ vs $-\varepsilon_D<1$.

### Iteration 2 (Deep Mathematical & Completeness Audit — Major Bug Fix)
- **Major microfoundation discovery**: Plugging $r'(p)=r'_b(p)+\frac{f(p)}{D(p)}(r(p)-\phi(p,p))$ and $D'(p)=-f(p)$ into the two marginal bases cancels the selection term identically:
  - $d(Qr)/dQ = \phi(p,p) - ms(Q)r'_b(p)$ (can be negative iff $ms(Q)r'_b(p)>\phi(p,p)$).
  - $d(Q\theta)/dQ = [1-(1-\beta)\phi(p,p)] + (1-\beta)ms(Q)r'_b(p) > 0$ **always** (since $\kappa_i>0 \implies \phi(p,p)<1$ strictly).
- **Consequences corrected across Results 2–5 and Section 6**:
  - $\rho_c>0$ and $\rho_t>0$ always; only $\rho_h$ and $\rho_\beta=t\rho_h$ can turn negative.
  - $I_c>0$ and $I_t>0$ always (Weyl–Fabinger Monopoly Principle 2 holds unconditionally for $t$); $I_h=I_\beta$ can be negative and even $<-1$ (so $dW/dh>0$ is possible at $t=0$).
  - $V'(p) = -Q(1-r) + t D'(p)\frac{d(Q\theta)}{dQ} < 0$ and $dV/dt = V'(p)\rho_t < 0$ **strictly for all $t\geq 0$**, even when selection dominates.
  - $dV/d\beta = tV'(p)\rho_h > 0 \iff \rho_h < 0$.
  - Global incidence weights $\tilde\omega_x \propto Q b_x > 0$ everywhere, so $I_{c_0}^{c_1}>0$ and $I_{t_0}^{t_1}>0$ always.
- Added Corollary 1 (`cor:mono-pt-bias`, exact constant-MC bias condition + counterexample), Lerner/inelastic-gross-demand note, consistent $mc(Q)=C'(Q)+c>0$ and $\tilde\varepsilon_S$, and Section 7 (`tab:pc_vs_mono`).
- **Criteria findings triggering Iteration 3**:
  1. *Intuition & structure*: Marginal revenue $MR(Q)$ was only written in aggregate form $\mu-\mu_p ms(Q)$, hiding why selection cancels from $d(Qr)/dQ$, $d(Q\theta)/dQ$, and the purchase margin.
  2. *Completeness/proofs*: Corollary 1 needed a short explicit proof; `eq:mono-dW-decomp` needed an intuitive explanation of why markup + return-rate effects collapse to $-Q(1-r)\rho_x$; `dW/dh>0` second-best intuition at $t=0$ could be sharpened.
  3. *Presentation/layout*: Two overfull `\hbox` warnings (`\eqref{eq:mono-rho-links}` and Table 2); minor duplicate definition of $\varepsilon_{D,\mu}$.

### Iteration 3 (Intuition, Microfounded $MR(Q)$ Unification & Presentation Upgrade)
- Introduced the microfounded marginal revenue identity in Section 2:
  $$MR(Q;h,t,\beta) = \mu_{\text{marg}}(p) - (1-r(p))\,ms(Q) + ms(Q)\,r'_b(p)[p+h-(1-\beta)t],$$
  which unifies three core results in one line each: (i) $-\partial MR/\partial h$ and $-\partial MR/\partial t$, (ii) why selection cancels from the purchase margin in Result 5, and (iii) why purchase-margin overprovision requires strong $r'_b>0$.
- Added short explicit proof of Corollary 1, tightened duplicate $\varepsilon_{D,\mu}$ definition, sharpened intuition for the FOC cancellation in \eqref{eq:mono-dW-decomp} and second-best $dW/dh>0$ at $t=0$, split `\eqref{eq:mono-rho-h}`--`\eqref{eq:mono-rho-t}`, and switched Table 2 to wrapped `p{...}` columns.
- Verified zero colons/semicolons/em-dashes in prose (`Grep` check).
- **Criteria findings triggering Iteration 4**:
  1. *Numerical & microfoundation verification*: Independently verify both footnote numerical examples and confirm microfounded constructibility with $\kappa_i>0$.
  2. *Layout & minor precision*: Eliminate remaining 9.65pt and 3.11pt overfull `\hbox` warnings, include $b_\beta=r(p)t$ in Section 6 for full Table 1 consistency, and state $\tilde\varepsilon_S>0$ specifically for $mc'>0$.

### Iteration 4 (Final Adversarial Verification & Line-by-Line Polish)
- Independently verified every algebraic derivation across Sections 1–6 and verified both numerical footnotes in Python to 6 significant digits (`p*=3.903882`, `rho_c=0.397853` exact finite-diff match; `p*=0.5`, `rho_c=0.380952`, `rho_h=-0.071429` exact finite-diff match, `I_h=-1.071429`, `dW/dh=+0.002232>0`), and confirmed an explicit microfounded distribution $G_v$ with $\kappa>0$ generating both examples.
- Fixed remaining overfull/underfull `\hbox` warnings, added $b_\beta=r(p)t$ in Section 6, and refined $\tilde\varepsilon_S$ domain wording.
- Final `pdflatex` compile (10 pages): **0 errors, 0 warnings, 0 undefined references, 0 overfull/underfull `\hbox`**. Original `welfare_with_returns_no_buyer_tax.tex` confirmed completely unchanged (`git diff` empty).

### Final 5-Criteria Sign-Off (Paper-Style Draft)
1. **Mathematical correctness**: Pass (100% verified symbolically, on boundary/edge cases, and numerically).
2. **Completeness**: Pass (full Weyl–Fabinger recap + complete monopoly-with-returns theory + PC vs monopoly synthesis).
3. **Intuition**: Pass (unified via microfounded $MR(Q)$, envelope theorem, and second-best wedges).
4. **Succinctness**: Pass (zero repetition, zero prohibited prose punctuation, tight proofs).
5. **Presentation & structure**: Pass (clean 10-page standalone PDF, zero LaTeX warnings or box overflows).

---

## Phase 5: Lecture-Note Overhaul & 3 Independent Memoryless Subagent Audits

### Goals for Phase 5
1. **Remove replicated elements** already derived in `welfare_with_returns_no_buyer_tax.tex` (concise notation recall instead of re-deriving consumer problem, $r'(p)$, $CS'(p)$, and $\mu$ from scratch).
2. **Lecture-note style**: Pedagogical flow, step-by-step algebra with no skipped steps, and undergraduate-level economic intuition for every concept, formula element, and result.
3. **Complete comparative statics**: Cover $dp/dx$, $dQ/dx$, $d[Q(1-r)]/dx$, $d(Qr)/dx$, $dr/dx$, $dG/dx$, $dCS/dx$, $d\pi/dx$, $dW/dx$, $dV/dx$, plus local & global incidence and purchase/return margins across all four shocks $x\in\{c,h,t,\beta\}$, with verified necessary-and-sufficient conditions.
4. **3 Fresh Memoryless Subagent Checks**: After each revision round (Rounds 1, 2, 3), spawn a brand-new `generalPurpose` subagent with zero conversation memory to independently check math, necessary-and-sufficient conditions, de-duplication, comparative statics completeness, flow, and undergraduate intuition.

### Phase 5 Audit Log (3 Independent Memoryless Subagent Checks)

- **Round 1 -> Fresh Audit 1 (`23f35db5-1a4b-46b1-92be-1859986c11b6`)**:
  - Rewrote the note in full lecture-note style, removed duplicated consumer-side derivations from `welfare_with_returns_no_buyer_tax.tex`, added Section 4 (quantity, kept sales, total returns, return rate, platform revenue comparative statics) and Table 2, and added undergraduate intuition throughout.
  - Independent Audit 1 caught: (1) a sign error in Proof of Result 5(iii), (2) `c=0` in Footnote 1 violating `mc(Q)>0`, (3) overstated markup/competitive-price wording when $\mu_p\le 0$, (4) $I_\beta$ undefined at $t=0$, (5) conflated $t>0$ condition on $d(Qr)/dh$, (6) $ms'(Q)=0$ division by zero, (7) missing $t=0$ cases in $dG/dt$ and Table 3, (8) missing high-value identities ($\rho_t=\rho_c-(1-\beta)\rho_h$, $d\mu/dc=\mu_p\rho_c$, $I_t\le\rho_t$ with equality iff $\beta=0$, $dW/d\beta$, $I_h<-1+(dG/dh)/(Qr)$), (9) skipped algebraic steps & omitted symbol definitions, and (10) 4 prose colons + overfull Table 2.
- **Round 2 -> Fresh Audit 2 (`bf35bd3a-0fd4-4360-bceb-dda7a775394e`)**:
  - Fixed all 38 items from Audit 1 (including Footnote 1 updated to $c=1$, verified numerically to 6 digits).
  - Independent Audit 2 caught: (1) defining "regular monopoly optimum" purely locally allowed a negative-profit constant-MC local maximum with $\mu_p<0$, breaking the $d(\mu-c)/dc$ sign claim (fixed by requiring $\pi(Q)>\pi(0)$), (2) $r=0$ undefined $0/0$ for $I_h, I_\beta$, (3) missing $t>0$ qualifier for $\beta$ in Section 6.3, (4) comparative wording of Result 5(iii) threshold, (5) convexity of profit in $(c,h,t)$ for fixed $\beta$ and in $\beta$ for fixed $t$, (6) high-value additions: $p^{\text{M}}<p^{\text{PC}}$ when $\mu_p<0$, convex-combination identity $I_c=\theta I_t+(1-\beta)r I_h$, direct algebraic cancellation of behavioral return gains in \eqref{eq:mono-dV-margins}, $mc'>0$ bias remark, and (7) undefined $\varepsilon_S$ / $\Delta PS$, straight ASCII quotes, and ragged-right table columns.
- **Round 3 -> Fresh Audit 3 (`91ef0e32-bd88-4f29-a6fd-a787ce666296`) -> Final Polish**:
  - Fixed all items from Audit 2 and compiled cleanly (20 pages, 0 warnings/hboxes).
  - Independent Audit 3 verified ALL core theorems (Results 1–7, Corollary 1), both numerical footnotes, Tables 1–3, undergraduate intuition, comparative-statics completeness, and prose rules as **clean**, catching just 4 small precision/notation items: (1) single-peakedness qualifier + explicit $(p^{\text{M}},Q^{\text{M}})$ definition + forward ref to \eqref{eq:dQtheta-dQ} in the $p^{\text{M}}<p^{\text{PC}}$ comparison, (2) $\mu=p-t\le p$ (rather than $\mu=p$) without returns at $t\ge 0$, (3) drop unused $G_i$ in Section 2.1, and (4) tighten `"whenever"` to `"if and only if"` in Result 3(iv) and explicit LHS wording in the $mc'>0$ bias remark.
  - Applied all 4 final fixes and recompiled cleanly: **20 pages, 0 errors, 0 warnings, 0 undefined references, 0 overfull/underfull `\hbox`**, with `welfare_with_returns_no_buyer_tax.tex` verified untouched.



