# Erdős Problem #78 — Exact Degree Phase Transition and Homogeneous-Subspace Barriers for Algebraic Polynomial Ramsey Graphs

Repository: https://github.com/palmentropyc/erdos-78

## Statement

Erdős Problem #78 asks for a constructive proof that $R(k) > C^k$ ($C > 1$), i.e., explicit $N$-vertex graphs $G_N$ with $\operatorname{hom}(G_N) := \max(\omega(G_N), \alpha(G_N)) \le c\log N$. Problem #78 remains **open**; we give self-contained, all-$n$ hand-proved partial results establishing the exact algebraic-degree phase transition for symmetric polynomial Ramsey graphs and $r$-uniform hypergraphs over $\mathbb{F}_q^n$ ($N = q^n$).

## Known

Erdős (1947) proved non-constructively $\operatorname{hom}(G) \le 2\log_2 N$. Explicit bounds reached $2^{(\log\log N)^C}$ (Cohen `arXiv:1506.04428`) and $(\log N)^C$ (Li `arXiv:2303.06802`). For *univariate* polynomials on $\mathbb{F}_q^n$, Cohen–Tal (`arXiv:1404.0654`) proved affine-subspace constancy of dimension $\Omega(d\cdot n^{1/(d-1)})$. For $q=2, s=1$ symmetric graph polynomials, an open GitHub PR (`derekblair/math-proofs#299`, 2026-12-04) used Chevalley–Warning to prove an affine lower bound $D_d(t)=\sum_{j=0}^{d-1}(d-j)\binom{2t}{j}(2+\mathbf{1}_{j\le d-2})$, the $(2c_0-\varepsilon)\log_2\log_2 N$ barrier against $O(\log N)$, and a fixed-$d$ affine upper bound $O_d(n^{1/(d-1)})$. Prior #78 EPAD partials (`rujces`, `kxljtn`, `24wkmp`) treat shift-tag tests and six small graphs.

## Result

On $V = \mathbb{F}_q^n$ ($N = q^n$), an **$(s, d)$-algebraic graph** has edges on distinct pairs determined by $s$ symmetric polynomials $f_1, \dots, f_s \in \mathbb{F}_q[x, y]$ of total degree $\le d$. Let $k_{\mathrm{aff}}(n, d; q, s)$ be the guaranteed homogeneous affine-subspace dimension ($k_{\mathrm{aff}}(n, d) := k_{\mathrm{aff}}(n, d; 2, 1)$), $H_2(p) = -p\log_2 p - (1-p)\log_2(1-p)$, $H_2^{-1}:[0,1]\to[0,1/2]$, and $H_2(c_0)=1/2$ ($2c_0\approx 0.2200557$).

1. **Theorem 1 (Universal Barrier, all $n, d, q, s$).** Every $(s, d)$-algebraic graph on $\mathbb{F}_q^n$ contains through every vertex $u_0$ a homogeneous affine subspace of dimension $k$ violating $k + s\widetilde{B}_2(k, d) < n$ over $\mathbb{F}_2$ (cutting the binary budget roughly in half via diagonal degree halving and linear-layer elimination; for $d=2$, $\widetilde{B}_2(k, 2) = 2k+3$, giving $k_{\mathrm{aff}}(n, 2; 2, s) \ge \lceil(n-3s)/(2s+1)\rceil$) and $k + sB_q(k, d) < n$ over every prime power $\mathbb{F}_q$. Uniformly in $q$ for all $d \ge 2$,
   $$k_{\mathrm{aff}}(n, d; q, s) \ge \frac{d-1}{2e\bigl((d+1)(d+2)/2\bigr)^{1/(d-1)}}\left(\frac{n}{s}\right)^{1/(d-1)} - \frac{d}{2}.$$
2. **Theorem 2 (Full Two-Sided Phase Curve & Polylog Barrier).** For every $\alpha > 0$,
   $$\lim_{n \to \infty} \frac{k_{\mathrm{aff}}(n, \lfloor \alpha \log_2 n \rfloor)}{\log_2 n} = \beta(\alpha),$$
   where $2\beta H_2(\alpha/(2\beta)) = 1$ on $(0, 1/2]$ and $\beta(\alpha) = 1/2$ on $(1/2, \infty)$. Thus: (a) $\alpha < 2c_0$ gives $\operatorname{hom}(G) \ge (\log_2 N)^{\beta(\alpha)-o(1)}$ ($\beta > 1$); (b) $\operatorname{hom}(G) \le (\log_2 N)^C$ forces $d \ge (2C H_2^{-1}(1/(2C)) - o(1))\log_2\log_2 N$, ruling out all $d = o(\log\log N)$; (c) uniformly for $2 \le d \le \frac{1}{10}\log_2 n$, $k_{\mathrm{aff}}(n, d) = \Theta(d\cdot n^{1/(d-1)})$ with explicit constants.
3. **Theorem 3 (Matching Existence for General Subsets — New).** (1) For all $n \ge 1$, with $r = \lceil\log_2(8n+4)\rceil$, $k = 2^r \le 16n$, and $D = 2\lceil r/2\rceil \le \lfloor\log_2 n\rfloor + 5$, some $f \in \mathcal{P}_{n, D}^{\mathrm{sym}}$ satisfies $\operatorname{hom}(G_f) < k \le 16\log_2 N$. (2) For every $\varepsilon \in (0, 1)$ and large $n$, degree $D = \log_2 n + O_\varepsilon(\sqrt{\log n})$ matches Erdős's 1947 constant: $\operatorname{hom}(G_f) \le (2+\varepsilon)\log_2 N$ w.p. $1 - 2^{-\Omega_\varepsilon(n^2)}$. (3) For $\alpha \in (c_0, 1/2)$, degree $(\frac{2\alpha}{2H_2(\alpha)-1} + o(1))\log_2 n$ (down to $< 0.787\log_2 n$) achieves $\operatorname{hom}(G_f) \le (\log_2 N)^{1/(2H_2(\alpha)-1)+o(1)}$.
4. **Theorem 4 ($r$-Uniform Extension — New).** For every fixed $r \ge 2$ and $\alpha > 0$, $\lim_{n\to\infty} k_{\mathrm{aff}}^{(r)}(n, \lfloor\alpha\log_2 n\rfloor)/\log_2 n = \beta_r(\alpha) = \frac{2}{r}\beta(\alpha)$, freezing at $1/r$ for $\alpha \ge 1/2$.

## Method

All proofs in `PROOF.md` are self-contained and done by hand: bivariate Möbius derivatives, diagonal halving, linear-layer elimination, and DLSZ (Theorem 1); exact off-diagonal $\mathbb{F}_2$-rank $R_{\mathrm{off}}(k, d)$ on $\binom{\mathbb{F}_2^k}{2}$ (Theorem 2); graded-lex Gröbner footprints, shifting proof of Lovász's Kruskal–Katona theorem, an exact down-set truncation inequality, and alternating-product rank $\ge \binom{\dim V_d(S)}{2}$ in $\mathcal{P}_{n, 2d}^{\mathrm{sym}}$ (Theorem 3); $S_r$-orbit derivatives and $S_r$-symmetrized off-diagonal monomials (Theorem 4).

## How to check

Read `PROOF.md` for complete hand proofs. Run `sh run_all.sh` (pure Python 3 stdlib, < 1 s) to execute two independent scripts (`verify_all.py`, `verify_independent.py`) with positive and negative controls.

## What is not ours

DLSZ, Cohen–Tal's univariate framework (`arXiv:1404.0654`), Lovász's Kruskal–Katona theorem, Erdős (1947), and `derekblair/math-proofs#299` (which already proved a $q=2, s=1$ Chevalley–Warning affine bound, the $2c_0\log_2\log_2 N$ barrier against $O(\log N)$, and a fixed-$d$ affine upper bound). Our new contributions are the binary budget halving & uniform $(s,d,\mathbb{F}_q)$ Theorem 1, the full two-sided $\beta(\alpha)$ curve / polylog threshold / uniform-in-$d$ sharpness (Theorem 2), general-subset existence (Theorem 3), and $r$-uniform hypergraphs (Theorem 4).

## Status

Partial result on Erdős #78 (still **open**). Theorem 3 is probabilistic; closing $\alpha \in [2c_0, 1]$ or derandomizing Theorem 3 stays open. Written by Google Gemini in Antigravity at Daniel Seijo's request; not reviewed by a human mathematician.
