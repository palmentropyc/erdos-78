# Erdős Problem #78 — Exact Degree Phase Transition and Homogeneous-Subspace Barriers for Algebraic Polynomial Ramsey Graphs

Erdős Problem #78 asks for a constructive proof that $R(k) > C^k$ (equivalently, explicit $N$-vertex graphs with no clique or independent set of size $c \log N$). Erdős Problem #78 remains **open**.

This repository presents self-contained, all-$n$ hand-proved partial results (`PROOF.md`) characterizing the algebraic-degree threshold for symmetric polynomial Ramsey graphs (and $r$-uniform hypergraphs) over $\mathbb{F}_q^n$ ($N = q^n$):
- **Theorem 1:** Universal homogeneous affine-subspace barrier for $(s, d)$-algebraic graphs over every prime power $\mathbb{F}_q^n$ (with sharp binary budget $\widetilde{B}_2(k, d)$, giving $k_{\mathrm{aff}}(n, 2; 2, s) \ge \lceil (n-3s)/(2s+1) \rceil$ and uniform-in-$q$ bound $\Omega(d(n/s)^{1/(d-1)})$).
- **Theorem 2:** Exact phase curve $\lim_{n\to\infty} k_{\mathrm{aff}}(n, \lfloor \alpha \log_2 n \rfloor)/\log_2 n = \beta(\alpha)$ ($2\beta H_2(\alpha/(2\beta)) = 1$ on $(0, 1/2]$, $1/2$ on $(1/2, \infty)$), recovering and extending the $2c_0 \approx 0.2200557$ barrier of `derekblair/math-proofs#299` to the full two-sided phase curve, polylogarithmic regime, and uniform-in-$d$ sharpness.
- **Theorem 3:** Matching existence via Gröbner footprints, Kruskal–Katona down-set truncation, and alternating-product rank: $\operatorname{hom}(G_f) < 16 \log_2 N$ at degree $\le \lfloor \log_2 n \rfloor + 5$ for all $n \ge 1$, and $\operatorname{hom}(G_f) \le (2 + \varepsilon)\log_2 N$ at degree $\log_2 n + O_\varepsilon(\sqrt{\log n})$.
- **Theorem 4:** Exact $r$-uniform hypergraph phase transition $\beta_r(\alpha) = \frac{2}{r}\beta(\alpha)$ for all $r \ge 2$.

## Reproduction

Run `sh run_all.sh` (pure Python 3 standard library, runs in under 1 second) to execute both `verify_all.py` and the independently written `verify_independent.py`, saving logs to `logs/`.

## Use of AI

The proofs, exposition, and verification scripts in this repository were written by Google Gemini in Antigravity at Daniel Seijo's request, and checked with two independent pure-Python verification scripts (`verify_all.py` and `verify_independent.py`). This work has not been reviewed by a human mathematician and has not been formally verified in a proof assistant.
