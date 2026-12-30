# Exact Degree Phase Transition and Homogeneous-Subspace Barriers for Algebraic Polynomial Ramsey Graphs over $\mathbb{F}_q^n$

**Partial Result on Erdős Problem #78**

> **Status notice.** Erdős Problem #78 remains **open**. This document proves self-contained, all-$n$ hand-proved partial results establishing the exact asymptotic phase transition and sharp $\Theta(\log \log N)$ algebraic-degree threshold for symmetric polynomial Ramsey graphs (and $r$-uniform hypergraphs) over $\mathbb{F}_q^n$ ($N = q^n$). No constructive proof of $R(k) > C^k$ is claimed.

---

## 1. Problem Statement and Background

### 1.1 Erdős Problem #78

Let $R(k)$ denote the diagonal Ramsey number for $K_k$, i.e., the least integer $N$ such that every $2$-colouring of the edges of $K_N$ contains a monochromatic $K_k$. Erdős (1947) proved non-constructively that $R(k) > 2^{k/2}$ for $k \ge 3$, equivalently that there exist graphs on $N$ vertices whose homogeneity number
$$
\operatorname{hom}(G) \;:=\; \max\bigl(\omega(G),\, \alpha(G)\bigr)
$$
satisfies $\operatorname{hom}(G) \le 2 \log_2 N$.

**Erdős Problem #78** (as recorded in Formal Conjectures `ErdosProblems/78.lean` and `erdosproblemaday.com/problem/78`) asks for a constructive proof that $R(k) > C^k$ for some constant $C > 1$, equivalently an explicit (polynomial-time in $N$, or strongly explicit: polynomial-time in $\log N$) family of graphs $G_N$ on $N$ vertices with $\operatorname{hom}(G_N) \le c \log N$.

### 1.2 What Was Previously Known

- **Classical and modern explicit constructions** (as cited in `FormalConjectures/ErdosProblems/78.lean`): Frankl–Wilson (1981) gave explicit algebraic intersection graphs achieving $\operatorname{hom}(G_N) \le \exp(O(\sqrt{\log N \log \log N}))$; Cohen (`arXiv:1506.04428`, 2015) achieved $2^{(\log \log N)^C}$; and Li (`arXiv:2303.06802`, 2023) achieved strongly explicit graphs with $\operatorname{hom}(G_N) \le (\log N)^C$ for a constant $C > 0$.
- **One-variable polynomials over $\mathbb{F}_q^n$:** Cohen and Tal (`arXiv:1404.0654`, 2014/2015) studied *single-variable* degree-$d$ polynomials $f : \mathbb{F}_q^n \to \mathbb{F}_q$ (affine dispersers), proving that every degree-$d$ polynomial on $\mathbb{F}_q^n$ is constant on an affine subspace of dimension $\Omega(d \cdot n^{1/(d-1)})$ (for $d \le \frac{1}{10}\log_2 n$), and showing in Appendix A (citing Razborov 1988 and Savický 1995 for related depth-$3$ $\{\land, \oplus\}$ Boolean formulas) that degree $\log_2 n + \log_2 \log_2 n + O(1)$ suffices for optimal affine extractors. They did not treat bivariate symmetric graph polynomials, graph homogeneity numbers, or the logarithmic-degree phase transition for graphs and $r$-uniform hypergraphs.
- **Binary joint-degree affine barrier (Dec 2026):** In an open GitHub PR (`derekblair/math-proofs#299`, 2026-12-04), a Chevalley–Warning argument for $q=2, s=1$ already proved a basepoint homogeneous-subspace bound with budget $D_d(t) = \sum_{s=0}^{d-1}(d-s)\binom{2t}{s}(2+\mathbf{1}_{s\le d-2})$, the $(2c_0-\varepsilon)\log_2\log_2 N$ barrier against $O(\log N)$ homogeneous sets, and a fixed-$d$ affine upper bound $O_d(n^{1/(d-1)})$. Our results strictly extend this by: (i) halving the binary budget via diagonal degree halving and linear-layer elimination and generalizing uniformly to all $(s,d)$ and prime powers $\mathbb{F}_q^n$ (Theorem 1); (ii) establishing the full two-sided phase curve $\beta(\alpha)$ for all $\alpha > 0$, the polylogarithmic threshold, and uniform-in-$d$ sharpness up to $d \le \frac{1}{10}\log_2 n$ (Theorem 2); (iii) proving matching existence for *general* (non-subspace) cliques and independent sets down to $(2+\varepsilon)\log_2 N$ (Theorem 3); and (iv) extending the exact phase curve to $r$-uniform hypergraphs (Theorem 4).
- **Prior community submissions on #78:** Three submissions on `erdosproblemaday.com` (`rujces`, `kxljtn`, `24wkmp`) treat finite shift-tag experiments, an obstruction to a specific shift-tag test, and exact $(\omega, \alpha)$ certificates for six small graphs ($N \le 197$), while `erdosproblemaday.com/report/78` certifies $\omega(P_{1669}) = \alpha(P_{1669}) = 13$. None addresses algebraic polynomial graphs over $\mathbb{F}_q^n$ or their degree phase transition.

### 1.3 Summary of Our Results

On vertex set $V = \mathbb{F}_q^n$ ($N = q^n$), call a graph $G$ **$(s, d)$-algebraic** if its adjacency on distinct pairs $\{x, y\}$ is an arbitrary function of $s$ symmetric polynomials $f_1, \dots, f_s \in \mathbb{F}_q[x, y]$ of total degree at most $d$ (when $s = 1$, a **degree-$d$ symmetric polynomial graph**). Let $\operatorname{hom}_{\mathrm{aff}}(G)$ be the maximum size $q^k$ of an affine subspace $u_0 + W \subseteq \mathbb{F}_q^n$ that is homogeneous (a clique or independent set) in $G$, and let $k_{\mathrm{aff}}(n, d; q, s)$ be the largest $k$ guaranteed in every $(s, d)$-algebraic graph on $\mathbb{F}_q^n$, with $k_{\mathrm{aff}}(n, d) := k_{\mathrm{aff}}(n, d; 2, 1)$.

1. **Theorem 1 (Universal Homogeneous-Subspace Barrier, All $n, d, q, s$).** Every $(s, d)$-algebraic graph on $\mathbb{F}_q^n$ ($N = q^n$) contains, through every basepoint $u_0 \in \mathbb{F}_q^n$, a homogeneous affine subspace of dimension $k$, where $k + s \widetilde{B}_2(k, d) \ge n$ over $\mathbb{F}_2$ (incorporating diagonal degree halving and linear-layer elimination; in particular $k_{\mathrm{aff}}(n, 2; 2, s) \ge \lceil (n - 3s)/(2s+1) \rceil$) and $k + s B_q(k, d) \ge n$ over every prime power $\mathbb{F}_q$. Uniformly in $q$, for all $d \ge 2$,
   $$
   k_{\mathrm{aff}}(n, d; q, s) \;\ge\; \frac{d - 1}{2 e \left(\frac{(d+1)(d+2)}{2}\right)^{1/(d-1)}} \left(\frac{n}{s}\right)^{1/(d-1)} - \frac{d}{2}.
   $$
2. **Theorem 2 (Exact Phase Transition and Sharp Degree Barrier for Erdős #78).** Let $H_2(p) = -p \log_2 p - (1-p)\log_2(1-p)$ be the binary entropy function, and let $c_0 \in (0, 1/2)$ be the unique root of $H_2(c_0) = 1/2$ ($c_0 \approx 0.1100278644$, $2 c_0 \approx 0.2200557288$). For every $\alpha > 0$,
   $$
   \lim_{n \to \infty} \frac{k_{\mathrm{aff}}\bigl(n,\, \lfloor \alpha \log_2 n \rfloor\bigr)}{\log_2 n} \;=\; \beta(\alpha),
   $$
   where $\beta(\alpha) \in [1/2, \infty)$ is the unique solution to $2 \beta H_2(\alpha / (2\beta)) = 1$ for $\alpha \in (0, 1/2]$, and $\beta(\alpha) = 1/2$ for $\alpha > 1/2$. Consequently:
   - Every degree-$d$ symmetric polynomial graph on $N = 2^n$ vertices with $d \le \alpha \log_2 \log_2 N$ ($\alpha < 2 c_0$) satisfies $\operatorname{hom}(G) \ge (\log_2 N)^{\beta(\alpha) - o(1)}$ with $\beta(\alpha) > 1$, ruling out Erdős #78's $O(\log N)$ bound.
   - For every fixed $C \ge 1$, achieving even polylogarithmic $\operatorname{hom}(G) \le (\log_2 N)^C$ (Li's regime) requires $d \ge (2 C H_2^{-1}(1/(2C)) - o(1)) \log_2 \log_2 N$ (where $H_2^{-1} : [0, 1] \to [0, 1/2]$ denotes the inverse of $H_2$ on $[0, 1/2]$); no sub-logarithmic degree $d = o(\log \log N)$ suffices.
   - For $2 \le d \le \frac{1}{10}\log_2 n$, $k_{\mathrm{aff}}(n, d) = \Theta(d \cdot n^{1/(d-1)})$ with explicit constants on both sides.
3. **Theorem 3 (Matching Logarithmic-Degree Existence for General Cliques and Independent Sets).** Via a completely self-contained Gröbner footprint, Kruskal–Katona down-set truncation, and alternating-product rank argument:
   - **(All $n \ge 1$):** With $r = \lceil \log_2(8n + 4) \rceil$, $k = 2^r \le 16 n$, and $D = 2\lceil r/2 \rceil \le \lfloor \log_2 n \rfloor + 5$, there exists a symmetric degree-$D$ polynomial $f$ on $\mathbb{F}_2^n \times \mathbb{F}_2^n$ with $\operatorname{hom}(G_f) < k \le 16 \log_2 N$.
   - **(Exact Erdős 1947 constant $2 \log_2 N$):** For every $\varepsilon \in (0, 1)$ and all sufficiently large $n$, at degree $D = \log_2 n + O_\varepsilon(\sqrt{\log n})$ a uniformly random symmetric degree-$D$ polynomial achieves $\operatorname{hom}(G_f) \le (2 + \varepsilon)\log_2 N$ with probability $1 - 2^{-\Omega_\varepsilon(n^2)}$.
   - **(Sub-$\log_2 n$ polylogarithmic trade-off):** For every $\alpha \in (c_0, 1/2)$, degree $D = (\theta(\alpha) + o(1)) \log_2 n$ with $\theta(\alpha) = 2\alpha / (2 H_2(\alpha) - 1)$ achieves $\operatorname{hom}(G_f) \le (\log_2 N)^{1/(2 H_2(\alpha) - 1) + o(1)}$ (in particular $\theta < 0.787$ at $\alpha \approx 0.2929$).
4. **Theorem 4 (Exact Extension to $r$-Uniform Hypergraphs).** For every fixed uniformity $r \ge 2$ and every $\alpha > 0$, the guaranteed homogeneous affine subspace dimension $k_{\mathrm{aff}}^{(r)}(n, d)$ for $r$-uniform degree-$d$ symmetric polynomial hypergraphs on $\mathbb{F}_2^n$ satisfies
   $$
   \lim_{n \to \infty} \frac{k_{\mathrm{aff}}^{(r)}\bigl(n,\, \lfloor \alpha \log_2 n \rfloor\bigr)}{\log_2 n} \;=\; \beta_r(\alpha) \;=\; \frac{2}{r}\,\beta(\alpha),
   $$
   where $r \beta_r(\alpha) H_2(\alpha / (r \beta_r(\alpha))) = 1$ on $(0, 1/2]$ and $\beta_r(\alpha) = 1/r$ on $(1/2, \infty)$.

---

## 2. Preliminaries and Elementary Algebraic Lemmas

Throughout, $q$ is a prime power, $\mathbb{F}_q$ is the field of $q$ elements, and $\log_2$ denotes the base-$2$ logarithm. Every function $\mathbb{F}_q^m \to \mathbb{F}_q$ is uniquely represented by a **reduced polynomial** in $\mathbb{F}_q[z_1, \dots, z_m]$ whose degree in each variable $z_i$ is at most $q - 1$ (obtained by reducing $z_i^q \equiv z_i$). When $q = 2$, reduced polynomials are **multilinear**. The **degree** $\deg(f)$ of a function $f : \mathbb{F}_q^m \to \mathbb{F}_q$ is the total degree of its unique reduced polynomial.

**Definition 2.1 ($(s, d)$-Algebraic Graphs and Hypergraphs).**
Let $q$ be a prime power and let $n, d, s \ge 1$, $r \ge 2$.
1. An **$r$-uniform $(s, d)$-algebraic hypergraph** on vertex set $V = \mathbb{F}_q^n$ ($N = q^n$ vertices) is a hypergraph $H = (\mathbb{F}_q^n, E)$ for which there exist $s$ reduced polynomials $f_1, \dots, f_s : (\mathbb{F}_q^n)^r \to \mathbb{F}_q$, each symmetric under all $r!$ permutations of its $r$ vector arguments and of total degree at most $d$, together with a subset $\Omega \subseteq \mathbb{F}_q^s$, such that for every $r$-element subset $\{x^{(1)}, \dots, x^{(r)}\} \subseteq \mathbb{F}_q^n$,
   $$
   \{x^{(1)}, \dots, x^{(r)}\} \in E(H) \;\Longleftrightarrow\; \bigl(f_1(x^{(1)}, \dots, x^{(r)}), \dots, f_s(x^{(1)}, \dots, x^{(r)})\bigr) \in \Omega.
   $$
2. When $r = 2$, we call $G$ an **$(s, d)$-algebraic graph** on $\mathbb{F}_q^n$. When $r = 2$, $s = 1$, $q = 2$, and $\Omega = \{1\}$, we write $G_f$ for the graph with $\{x, y\} \in E(G_f) \iff f(x, y) = 1$ ($x \ne y$), and denote by $\mathcal{P}_{n, d}^{\mathrm{sym}}$ the $\mathbb{F}_2$-vector space of all symmetric multilinear polynomials $f : \mathbb{F}_2^n \times \mathbb{F}_2^n \to \mathbb{F}_2$ of total degree at most $d$.
3. A subset $S \subseteq \mathbb{F}_q^n$ is **homogeneous** in $H$ if either all $\binom{|S|}{r}$ $r$-subsets of $S$ lie in $E(H)$ or none do. Define
   $$
   \operatorname{hom}(H) := \max\{|S| : S \subseteq \mathbb{F}_q^n \text{ homogeneous}\}, \qquad
   \operatorname{hom}_{\mathrm{aff}}(H) := \max\{|U| : U \subseteq \mathbb{F}_q^n \text{ homogeneous affine subspace}\}.
   $$
   Define $k_{\mathrm{aff}}(n, d; q, s)$ to be the largest integer $k \ge 0$ such that every $(s, d)$-algebraic graph on $\mathbb{F}_q^n$ has $\operatorname{hom}_{\mathrm{aff}}(G) \ge q^k$, and set $k_{\mathrm{aff}}(n, d) := k_{\mathrm{aff}}(n, d; 2, 1)$. Similarly, let $k_{\mathrm{aff}}^{(r)}(n, d)$ be the largest $k \ge 0$ such that every $r$-uniform $(1, d)$-algebraic hypergraph on $\mathbb{F}_2^n$ has $\operatorname{hom}_{\mathrm{aff}}(H) \ge 2^k$.

Notice that if $f_1, \dots, f_s$ are all constant on $U^r$ (or even on all $r$-tuples of distinct points in $U$), then $(f_1, \dots, f_s)$ takes a single value on $\binom{U}{r}$, so $U$ is automatically homogeneous in $H$ regardless of $\Omega$.

**Lemma 2.2 (DeMillo–Lipton–Schwartz–Zippel over $\mathbb{F}_q$).**
*Let $q$ be a prime power and let $P \in \mathbb{F}_q[v_1, \dots, v_n]$ be any polynomial of formal total degree at most $D \ge 0$ that is not identically zero as a function on $\mathbb{F}_q^n$. Then*
$$
\bigl|\{v \in \mathbb{F}_q^n : P(v) \ne 0\}\bigr| \;\ge\; q^{\,n - D / (q - 1)}.
$$

*Proof.* First reduce $P$ modulo the ideal $(v_1^q - v_1, \dots, v_n^q - v_n)$ to its unique reduced polynomial $\overline{P}$. Each replacement of $v_i^q$ by $v_i$ decreases total degree by $q - 1 > 0$, so $\deg(\overline{P}) \le D$, while $\overline{P}(v) = P(v)$ for all $v \in \mathbb{F}_q^n$. Thus it suffices to prove the bound for a nonzero reduced polynomial $P$ of total degree $d_0 := \deg(P) \le D$.

We induct on $n \ge 1$. For $n = 1$, $P(v_1)$ is a nonzero univariate polynomial of degree $d_0 \le q - 1$, so it has at most $d_0$ roots in $\mathbb{F}_q$ and hence at least $q - d_0$ non-zeros. Since $t \mapsto q^{1 - t/(q-1)}$ is convex on $[0, q - 1]$ and agrees with the affine function $q - t$ at the endpoints $t = 0$ (value $q$) and $t = q - 1$ (value $1$), we have $q - d_0 \ge q^{1 - d_0/(q-1)}$ for all $d_0 \in \{0, 1, \dots, q - 1\}$.

For $n \ge 2$, write $P(v_1, \dots, v_n) = \sum_{j = 0}^{t} Q_j(v_1, \dots, v_{n-1})\, v_n^j$, where $0 \le t \le \min(q - 1, d_0)$ and $Q_t$ is a nonzero reduced polynomial of total degree at most $d_0 - t$. By the induction hypothesis, $Q_t$ is nonzero on at least $q^{(n-1) - (d_0 - t)/(q-1)}$ points $v' \in \mathbb{F}_q^{n-1}$. For every such $v'$, the univariate polynomial $v_n \mapsto P(v', v_n)$ has exact degree $t \le q - 1$ and therefore has at least $q - t \ge q^{1 - t/(q-1)}$ non-zeros $v_n \in \mathbb{F}_q$. Multiplying gives at least
$$
q^{(n-1) - (d_0 - t)/(q-1)} \cdot q^{1 - t/(q-1)} \;=\; q^{\,n - d_0/(q-1)} \;\ge\; q^{\,n - D/(q-1)}
$$
non-zeros of $P$ in $\mathbb{F}_q^n$. $\square$

*(Remark: This is the standard finite-field Schwartz–Zippel variant of DeMillo–Lipton 1978, Schwartz 1980, Zippel 1979, and Cohen–Tal `arXiv:1404.0654`, Lemma 2.2.)*

**Lemma 2.3 (Binary Diagonal Degree Halving and Affine-Linear Redundancy).**
*Let $h \in \mathbb{F}_2[x_1, \dots, x_n, z_1, \dots, z_n]$ be a multilinear polynomial of total degree at most $D$.*
1. *If $h$ is symmetric ($h(x, z) = h(z, x)$), then the univariate-vector function $y \mapsto h(y, y)$ on $\mathbb{F}_2^n$ has reduced degree at most $\lfloor D / 2 \rfloor$.*
2. *If $D \le 1$ (without requiring symmetry) and $h(u_0, u_0) = 0$ for some $u_0 \in \mathbb{F}_2^n$, then for every $y \in \mathbb{F}_2^n$,*
   $$
   h(y, y) \;=\; h(y, u_0) + h(u_0, y).
   $$

*Proof.*
1. Write $h$ in the multilinear basis $\{x^I z^J : I, J \subseteq [n]\}$, ordering subsets of $[n]$ lexicographically. Since $h(x, z) = h(z, x)$ has total degree at most $D$,
   $$
   h(x, z) \;=\; \sum_{|I| \le \lfloor D/2 \rfloor} c_I\, x^I z^I \;+\; \sum_{\substack{I < J \\ |I| + |J| \le D}} c_{I, J}\,\bigl(x^I z^J + x^J z^I\bigr).
   $$
   Setting $z = x$ in $\mathbb{F}_2[y_1, \dots, y_n]/(y_i^2 - y_i)$, every off-diagonal pair cancels because $y^I y^J + y^J y^I = 2 y^{I \cup J} = 0$ in $\mathbb{F}_2$, while every diagonal term satisfies $y^I y^I = y^I$ of degree $|I| \le \lfloor D / 2 \rfloor$. Hence $\deg_y(h(y, y)) \le \lfloor D / 2 \rfloor$.
2. Since $\deg(h) \le 1$, we can write $h(x, z) = c_0 + \ell_1(x) + \ell_2(z)$ with $\ell_1, \ell_2 : \mathbb{F}_2^n \to \mathbb{F}_2$ linear. In $\mathbb{F}_2$,
   $$
   h(y, y) + h(y, u_0) + h(u_0, y) + h(u_0, u_0) \;=\; 4 c_0 + 2\ell_1(y) + 2\ell_1(u_0) + 2\ell_2(y) + 2\ell_2(u_0) \;=\; 0.
   $$
   Since $h(u_0, u_0) = 0$ and subtraction equals addition in $\mathbb{F}_2$, $h(y, y) = h(y, u_0) + h(u_0, y)$. $\square$

**Lemma 2.4 (Double Hockey-Stick Identity).**
*Using the convention $\binom{m - 1}{0} = 1$ for every integer $m \ge 0$ (and $\binom{m + j - 1}{j} = 0$ for $m = 0, j \ge 1$), for all integers $m \ge 0$ and $d \ge 1$,*
$$
\sum_{j = 0}^{d - 1} (d - j) \binom{m + j - 1}{j} \;=\; \binom{m + d}{d - 1}.
$$

*Proof.* For $m = 0$, only $j = 0$ survives on the left, giving $d \cdot 1 = d = \binom{d}{d-1}$. For $m \ge 1$, the standard hockey-stick identity gives $\sum_{j=0}^{t} \binom{m + j - 1}{j} = \binom{m + t}{t}$ for every $t \ge 0$ (by induction on $t$: base $t = 0$ is $1 = 1$, step $\binom{m+t-1}{t-1} + \binom{m+t-1}{t} = \binom{m+t}{t}$). Writing $d - j = \sum_{t = j}^{d - 1} 1$ and exchanging summations,
$$
\sum_{j = 0}^{d - 1} (d - j) \binom{m + j - 1}{j}
\;=\; \sum_{t = 0}^{d - 1} \sum_{j = 0}^{t} \binom{m + j - 1}{j}
\;=\; \sum_{t = 0}^{d - 1} \binom{m + t}{t}
\;=\; \binom{m + d}{d - 1},
$$
applying the hockey-stick identity once more with $m + 1$ in place of $m$. $\square$

---

## 3. Theorem 1: Universal Homogeneous-Subspace Barrier for $(s, d)$-Algebraic Graphs over $\mathbb{F}_q^n$

Define the exact binary symmetric-bivariate degree budget (with empty sums taken as $0$):
$$
\widetilde{B}_2(k, d) \;:=\;
\sum_{j = 0}^{d - 1} (d - j)\binom{2k}{j}
\;+\; \sum_{j = 1}^{d - 2} (d - j)\,\frac{\binom{2k}{j} - \mathbf{1}_{2 \mid j}\binom{k}{j/2}}{2}
\;+\; \sum_{i = 0}^{\lfloor d/2 \rfloor - 1} \bigl(\lfloor d/2 \rfloor - i\bigr)\binom{k}{i}.
$$
For a general prime power $q$, let $r_q := \min(q, d + 1)$, let $M_q(k, j) := \bigl|\{(\alpha, \beta) \in \{0, \dots, q-1\}^{2k} : |\alpha| + |\beta| = j\}\bigr|$, and let $M_q^{\mathrm{diag}}(k, i) := \bigl|\{\alpha \in \{0, \dots, q-1\}^k : |\alpha| = i\}\bigr|$ (where $|\alpha| = \sum_{\ell=1}^k \alpha_\ell$). Define
$$
B_q(k, d) \;:=\;
\binom{r_q}{2} \sum_{j = 0}^{d - 1} (d - j) M_q(k, j)
\;+\; (r_q - 1) \sum_{j = 0}^{d - 1} (d - j)\,\frac{M_q(k, j) + \mathbf{1}_{2 \mid j} M_q^{\mathrm{diag}}(k, j/2)}{2}.
$$

**Theorem 1 (Universal Homogeneous-Subspace Barrier).**
*Let $q$ be a prime power and let $n, d, s \ge 1$. Let $G$ be any $(s, d)$-algebraic graph on $\mathbb{F}_q^n$ ($N = q^n$ vertices), defined by symmetric polynomials $f_1, \dots, f_s$ of total degree at most $d$, and let $u_0 \in \mathbb{F}_q^n$ be any vertex.*
1. *(Sharp binary bound, $q = 2$.)* *There exists a linear subspace $W \subseteq \mathbb{F}_2^n$ of dimension $k$ such that $f_1, \dots, f_s$ are all constant on $(u_0 + W) \times (u_0 + W)$ — hence $u_0 + W$ is homogeneous in $G$ and $\operatorname{hom}(G) \ge \operatorname{hom}_{\mathrm{aff}}(G) \ge 2^k$ — where $k$ is at least the smallest integer $k \ge 0$ satisfying*
   $$
   k + s \cdot \widetilde{B}_2(k, d) \;\ge\; n.
   $$
   *In particular, for quadratic algebraic graphs ($d = 2$), $\widetilde{B}_2(k, 2) = 2k + 3$, giving $k_{\mathrm{aff}}(n, 2; 2, s) \ge \bigl\lceil (n - 3s)/(2s + 1) \bigr\rceil$ (and for $s = 1$, $\operatorname{hom}(G) \ge 2^{\lceil (n - 3)/3 \rceil} \ge \frac{1}{2} N^{1/3}$).*
2. *(General prime power $q$.)* *There exists a linear subspace $W \subseteq \mathbb{F}_q^n$ of dimension $k$ such that $f_1, \dots, f_s$ are all constant on $(u_0 + W) \times (u_0 + W)$ — hence $\operatorname{hom}(G) \ge \operatorname{hom}_{\mathrm{aff}}(G) \ge q^k$ — where $k$ is at least the smallest integer $k \ge 0$ satisfying*
   $$
   k + s \cdot B_q(k, d) \;\ge\; n.
   $$

### Proof of Theorem 1, Part 1 ($q = 2$)

Replace each $f_\ell(x, z)$ by $g_\ell(x, z) := f_\ell(x, z) - f_\ell(u_0, u_0)$, which is still symmetric, multilinear, of total degree at most $d$, and satisfies $g_\ell(u_0, u_0) = 0$. We construct linearly independent vectors $\Delta_1, \dots, \Delta_k \in \mathbb{F}_2^n$ by induction on $k$ so that, setting $W_k := \mathrm{span}(\Delta_1, \dots, \Delta_k)$ and $U_k := u_0 + W_k$, every $g_\ell$ vanishes identically on $U_k \times U_k$.

**Base case ($k = 0$).** $U_0 = \{u_0\}$, and $g_\ell(u_0, u_0) = 0$ for all $\ell \in [s]$.

**Inductive step.** Suppose $U_k = u_0 + W_k$ has been constructed with $g_\ell|_{U_k \times U_k} \equiv 0$ for all $\ell \in [s]$, and suppose
$$
k + s \cdot \widetilde{B}_2(k, d) \;<\; n.
$$
We seek a point $y \in \mathbb{F}_2^n \setminus U_k$ such that setting $\Delta_{k+1} := y - u_0 \notin W_k$ and $U_{k+1} := u_0 + \mathrm{span}(\Delta_1, \dots, \Delta_{k+1}) = U_k \cup (y + W_k)$ satisfies $g_\ell|_{U_{k+1} \times U_{k+1}} \equiv 0$ for all $\ell \in [s]$. Since $g_\ell$ is symmetric and already vanishes on $U_k \times U_k$, this holds if and only if for every $\ell \in [s]$:
- **(Block 1):** $g_\ell(y + u,\, u_0 + w) = 0$ for all $u, w \in W_k$;
- **(Block 2):** $g_\ell(y + u,\, y + w) = 0$ for all $u, w \in W_k$.

Fix $\ell \in [s]$ and write $g := g_\ell$. For any $S, T \subseteq [k]$, define the bivariate directional derivative
$$
(D_{S, T} g)(x, z) \;:=\; \sum_{A \subseteq S} \sum_{B \subseteq T} g\!\left(x + \Delta_A,\; z + \Delta_B\right), \qquad \Delta_A := \sum_{i \in A} \Delta_i.
$$
Each single directional difference $h(x + \Delta, z) - h(x, z)$ drops total degree by at least $1$, so by induction on $|S| + |T|$,
$$
\deg\bigl(D_{S, T} g\bigr) \;\le\; d - |S| - |T|.
$$
In particular, $D_{S, T} g \equiv 0$ whenever $|S| + |T| > d$, and $D_{S, T} g$ is constant whenever $|S| + |T| = d$. Furthermore, by symmetry of $g$,
$$
(D_{S, T} g)(z, x) \;=\; (D_{T, S} g)(x, z) \qquad \forall S, T \subseteq [k].
$$
Define the polynomials in $y \in \mathbb{F}_2^n$:
$$
g_{S, T}^{(1)}(y) \;:=\; (D_{S, T} g)(y, u_0), \qquad g_{S, T}^{(2)}(y) \;:=\; (D_{S, T} g)(y, y).
$$
Notice that by the induction hypothesis $g|_{U_k \times U_k} \equiv 0$, we have $g_{S, T}^{(1)}(u_0) = g_{S, T}^{(2)}(u_0) = 0$ for all $S, T \subseteq [k]$.

**Step 1 (Möbius inversion on $\{0, 1\}^k \times \{0, 1\}^k$).** For any fixed $y \in \mathbb{F}_2^n$, set $\varphi_1(A, B) := g(y + \Delta_A, u_0 + \Delta_B)$. Since $g_{S, T}^{(1)}(y) = \sum_{A \subseteq S, B \subseteq T} \varphi_1(A, B)$, Möbius inversion on the Boolean lattice gives in $\mathbb{F}_2$:
$$
\sum_{S \subseteq A} \sum_{T \subseteq B} g_{S, T}^{(1)}(y)
\;=\; \sum_{A' \subseteq A} \sum_{B' \subseteq B} 2^{|A \setminus A'| + |B \setminus B'|}\, \varphi_1(A', B')
\;=\; \varphi_1(A, B).
$$
Thus Block 1 holds at $y$ if and only if $g_{S, T}^{(1)}(y) = 0$ for all $S, T \subseteq [k]$. When $|S| + |T| > d$, $g_{S, T}^{(1)} \equiv 0$; when $|S| + |T| = d$, $g_{S, T}^{(1)}$ is a constant equal to $g_{S, T}^{(1)}(u_0) = 0$. Therefore Block 1 is equivalent to:
$$
g_{S, T}^{(1)}(y) \;=\; 0 \qquad \forall S, T \subseteq [k] \text{ with } |S| + |T| \le d - 1.
\tag{3.1}
$$
Each such polynomial has degree at most $d - |S| - |T|$, and for each $j \in \{0, \dots, d - 1\}$ there are $\binom{2k}{j}$ pairs $(S, T)$ with $|S| + |T| = j$.

**Step 2 (Block 2 reductions).** By identical Möbius inversion on $\varphi_2(A, B) := g(y + \Delta_A, y + \Delta_B)$, Block 2 holds at $y$ if and only if $g_{S, T}^{(2)}(y) = 0$ for all $S, T \subseteq [k]$ with $|S| + |T| \le d - 1$. We now apply three exact reductions:
1. *(Symmetry.)* $g_{S, T}^{(2)}(y) = (D_{S, T} g)(y, y) = (D_{T, S} g)(y, y) = g_{T, S}^{(2)}(y)$, so we need only keep one representative per unordered pair $\{S, T\}$.
2. *(Diagonal degree halving for $S = T$.)* When $S = T$, $h(x, z) := (D_{S, S} g)(x, z)$ is symmetric of total degree at most $d - 2|S|$. By Lemma 2.3(1), $\deg_y(g_{S, S}^{(2)}) \le \lfloor (d - 2|S|)/2 \rfloor = \lfloor d/2 \rfloor - |S|$. In particular, if $|S| = \lfloor d/2 \rfloor$, then $g_{S, S}^{(2)}$ is constant and equals $g_{S, S}^{(2)}(u_0) = 0$, so we only need $|S| \le \lfloor d/2 \rfloor - 1$, contributing $\sum_{i=0}^{\lfloor d/2 \rfloor - 1} (\lfloor d/2 \rfloor - i)\binom{k}{i}$ to the degree sum.
3. *(Linear-layer elimination for $S \ne T$, $|S| + |T| = d - 1$.)* Whenever $|S| + |T| = d - 1$, the polynomial $h(x, z) := (D_{S, T} g)(x, z)$ has total degree at most $1$ and satisfies $h(u_0, u_0) = 0$. By Lemma 2.3(2),
   $$
   g_{S, T}^{(2)}(y) \;=\; h(y, y) \;=\; h(y, u_0) + h(u_0, y) \;=\; g_{S, T}^{(1)}(y) + g_{T, S}^{(1)}(y).
   $$
   Hence once (3.1) holds, EVERY equation $g_{S, T}^{(2)}(y) = 0$ with $|S| + |T| = d - 1$ is automatically satisfied! We therefore only need unordered pairs $\{S, T\}$ with $S \ne T$ and $1 \le |S| + |T| \le d - 2$. For each such $j = |S| + |T|$, the number of unordered pairs $\{S, T\}$ with $S \ne T$ is $\frac{1}{2}\bigl(\binom{2k}{j} - \mathbf{1}_{2 \mid j}\binom{k}{j/2}\bigr)$, each of degree at most $d - j$.

**Step 3 (Indicator polynomial and DLSZ).** For each $\ell \in [s]$, form the product
$$
P_\ell(y) \;:=\;
\prod_{|S| + |T| \le d - 1} \bigl(1 - g_{\ell; S, T}^{(1)}(y)\bigr)
\;\cdot\; \prod_{\substack{\{S, T\} : S \ne T \\ 1 \le |S| + |T| \le d - 2}} \bigl(1 - g_{\ell; S, T}^{(2)}(y)\bigr)
\;\cdot\; \prod_{|S| \le \lfloor d/2 \rfloor - 1} \bigl(1 - g_{\ell; S, S}^{(2)}(y)\bigr),
$$
and set $P(y) := \prod_{\ell = 1}^{s} P_\ell(y)$. By construction, $P(y) \in \{0, 1\}$, $P(y) = 1$ if and only if Blocks 1 and 2 hold for all $\ell \in [s]$, $P(u_0) = 1$ (so $P \not\equiv 0$), and the formal total degree of $P$ satisfies $\deg(P) \le s \cdot \widetilde{B}_2(k, d)$. By Lemma 2.2 (with $q = 2$),
$$
\bigl|\{y \in \mathbb{F}_2^n : P(y) = 1\}\bigr| \;\ge\; 2^{\,n - s \cdot \widetilde{B}_2(k, d)} \;>\; 2^k \;=\; |U_k|.
$$
Hence there exists $y \in \mathbb{F}_2^n \setminus U_k$ with $P(y) = 1$, completing the induction step.

Finally, for $d = 2$, the middle sum in $\widetilde{B}_2(k, 2)$ is empty ($1 \le j \le 0$), the first sum is $2\binom{2k}{0} + 1\binom{2k}{1} = 2 + 2k$, and the third sum is $1\binom{k}{0} = 1$, so $\widetilde{B}_2(k, 2) = 2k + 3$. Thus $k + s(2k + 3) \ge n \iff k \ge (n - 3s)/(2s + 1)$. $\square$

### Proof of Theorem 1, Part 2 (General Prime Power $q$)

We first record the bivariate coordinate-projection lemma (the bivariate symmetric analogue of Cohen–Tal `arXiv:1404.0654`, Lemma 3.1).

**Lemma 3.1 (Bivariate Coset-Vanishing Polynomials).**
*Let $g : \mathbb{F}_q^n \times \mathbb{F}_q^n \to \mathbb{F}_q$ be symmetric of total degree at most $d$, and let $W_k \subseteq \mathbb{F}_q^n$ be a $k$-dimensional linear subspace. Then there exist polynomials $g_{\alpha, \beta} : \mathbb{F}_q^n \times \mathbb{F}_q^n \to \mathbb{F}_q$ indexed by $\alpha, \beta \in \{0, \dots, q-1\}^k$ such that:*
1. *$\deg_{(y, z)}(g_{\alpha, \beta}) \le d - |\alpha| - |\beta|$ (in particular $g_{\alpha, \beta} \equiv 0$ for $|\alpha| + |\beta| > d$);*
2. *$g_{\alpha, \beta}(y, z) = g_{\beta, \alpha}(z, y)$ for all $y, z \in \mathbb{F}_q^n$;*
3. *for all $y, z \in \mathbb{F}_q^n$, $g|_{(y + W_k) \times (z + W_k)} \equiv 0$ if and only if $g_{\alpha, \beta}(y, z) = 0$ for all $\alpha, \beta \in \{0, \dots, q-1\}^k$.*

*Proof of Lemma 3.1.* Choose a basis $\Delta_1, \dots, \Delta_k$ of $W_k$, extend it to a basis $\Delta_1, \dots, \Delta_n$ of $\mathbb{F}_q^n$, and let $A : \mathbb{F}_q^n \to \mathbb{F}_q^n$ be the invertible linear map $A e_i = \Delta_i$. Set $\tilde{g}(u, v) := g(Au, Av)$. Because linear changes of variables do not increase total degree (and reduction modulo $u_i^q - u_i, v_i^q - v_i$ never increases total degree), the reduced polynomial $\tilde{g}$ is symmetric of total degree at most $d$. Split $u = (u', u'') \in \mathbb{F}_q^k \times \mathbb{F}_q^{n-k}$ and $v = (v', v'') \in \mathbb{F}_q^k \times \mathbb{F}_q^{n-k}$, and collect monomials in $(u', v')$:
$$
\tilde{g}(u' \circ u'',\, v' \circ v'') \;=\; \sum_{\alpha, \beta \in \{0, \dots, q-1\}^k} \tilde{g}_{\alpha, \beta}(u'', v'')\, (u')^\alpha (v')^\beta.
$$
Each $\tilde{g}_{\alpha, \beta}$ has total degree at most $d - |\alpha| - |\beta|$ and satisfies $\tilde{g}_{\alpha, \beta}(u'', v'') = \tilde{g}_{\beta, \alpha}(v'', u'')$. Let $P'' : \mathbb{F}_q^n \to \mathbb{F}_q^{n-k}$ project onto the last $n - k$ coordinates, and set $g_{\alpha, \beta}(y, z) := \tilde{g}_{\alpha, \beta}(P''(A^{-1} y), P''(A^{-1} z))$. Properties (1) and (2) hold immediately because $P'' \circ A^{-1}$ is linear. For (3), writing $A^{-1} y = (y', y'')$ and $A^{-1} z = (z', z'')$, as $w_1, w_2$ range over $W_k$, the first $k$ coordinates of $A^{-1}(y + w_1)$ and $A^{-1}(z + w_2)$ range independently over all of $\mathbb{F}_q^k \times \mathbb{F}_q^k$ while $(y'', z'')$ stay fixed; a reduced polynomial on $\mathbb{F}_q^{2k}$ vanishes everywhere if and only if every coefficient vanishes. $\square$

*Proof of Theorem 1, Part 2.* Replace each $f_\ell$ by $g_\ell := f_\ell - f_\ell(u_0, u_0)$. Again induct on $k \ge 0$, maintaining $g_\ell|_{U_k \times U_k} \equiv 0$ on $U_k = u_0 + W_k$. Suppose $k + s \cdot B_q(k, d) < n$. Fix a subset $R \subseteq \mathbb{F}_q$ containing $0$ of cardinality $r_q := \min(q, d + 1)$, and order $R$ arbitrarily. For each $\ell \in [s]$, let $g_{\ell; \alpha, \beta}$ be given by Lemma 3.1. Since $g_\ell|_{U_k \times U_k} \equiv 0$, we have $g_{\ell; \alpha, \beta}(u_0, u_0) = 0$ for all $\alpha, \beta$, and hence $g_{\ell; \alpha, \beta} \equiv 0$ whenever $|\alpha| + |\beta| \ge d$.

Consider the set $A \subseteq \mathbb{F}_q^n$ of all directions $v \in \mathbb{F}_q^n$ such that for every $\ell \in [s]$:
- $g_{\ell; \alpha, \beta}(u_0 + \lambda v,\, u_0 + \mu v) = 0$ for all $\lambda < \mu$ in $R$ and all $|\alpha| + |\beta| \le d - 1$;
- $g_{\ell; \alpha, \beta}(u_0 + \lambda v,\, u_0 + \lambda v) = 0$ for all $\lambda \in R \setminus \{0\}$ and all unordered pairs $\{\alpha, \beta\}$ with $|\alpha| + |\beta| \le d - 1$.

We claim that for every $v \in A$, $g_\ell$ vanishes on $(U_k + \mathbb{F}_q v) \times (U_k + \mathbb{F}_q v)$ for all $\ell \in [s]$. Indeed, by symmetry (Lemma 3.1(2)) and $g_{\ell; \alpha, \beta}(u_0, u_0) = 0$, the conditions $v \in A$ imply that for every $\ell \in [s]$ and every $\alpha, \beta$, the polynomial
$$
h(\lambda, \mu) \;:=\; g_{\ell; \alpha, \beta}(u_0 + \lambda v,\, u_0 + \mu v) \;\in\; \mathbb{F}_q[\lambda, \mu],
$$
which has formal total degree at most $d - |\alpha| - |\beta| \le d$, vanishes on all of $R \times R$. Fixing any $\lambda \in R$, the univariate polynomial $\mu \mapsto h(\lambda, \mu)$ has degree at most $d$ and vanishes on all $|R| = \min(q, d + 1)$ points of $R$, so it vanishes for all $\mu \in \mathbb{F}_q$ (trivially if $R = \mathbb{F}_q$, and by the root bound if $|R| = d + 1$). Next, fixing any $\mu \in \mathbb{F}_q$, the univariate polynomial $\lambda \mapsto h(\lambda, \mu)$ has degree at most $d$ and vanishes on all $\lambda \in R$, so $h(\lambda, \mu) = 0$ for all $\lambda, \mu \in \mathbb{F}_q$. By Lemma 3.1(3), $g_\ell$ vanishes on $(u_0 + \lambda v + W_k) \times (u_0 + \mu v + W_k)$ for all $\lambda, \mu \in \mathbb{F}_q$, i.e., on $(U_k + \mathbb{F}_q v)^2$.

Now define the indicator polynomial $S(v) := \prod_{\ell = 1}^s S_\ell(v)$ on $\mathbb{F}_q^n$, where
$$
S_\ell(v) \;:=\;
\prod_{\substack{\lambda, \mu \in R \\ \lambda < \mu}} \prod_{|\alpha| + |\beta| \le d - 1} \bigl(1 - g_{\ell; \alpha, \beta}(u_0 + \lambda v,\, u_0 + \mu v)^{q - 1}\bigr)
\;\cdot\; \prod_{\lambda \in R \setminus \{0\}} \prod_{\substack{\{\alpha, \beta\} \\ |\alpha| + |\beta| \le d - 1}} \bigl(1 - g_{\ell; \alpha, \beta}(u_0 + \lambda v,\, u_0 + \lambda v)^{q - 1}\bigr).
$$
Then $S(v) \in \{0, 1\}$, $S(v) = 1 \iff v \in A$, and $S(0) = 1$ (so $S$ is not identically zero). Each factor $(1 - g_{\ell; \alpha, \beta}^{q-1})$ has formal total degree at most $(q - 1)(d - |\alpha| - |\beta|)$ in $v$. Counting pairs with $|\alpha| + |\beta| = j$ (and noting that unordered pairs $\{\alpha, \beta\}$ with $|\alpha| + |\beta| = j$ number $\frac{1}{2}(M_q(k, j) + \mathbf{1}_{2\mid j} M_q^{\mathrm{diag}}(k, j/2))$), we obtain
$$
\deg_{\mathrm{formal}}(S) \;\le\; s (q - 1) B_q(k, d).
$$
By Lemma 2.2, $|A| \ge q^{\,n - s \cdot B_q(k, d)} > q^k = |W_k|$. Thus there exists $v \in A \setminus W_k$, and setting $\Delta_{k+1} := v$ advances the induction. $\square$

**Corollary 1.1 (Uniform-in-$q$ Closed-Form Constant-Degree Barrier).**
*For every prime power $q$, every $d \ge 2$, and all integers $n, s \ge 1$,*
$$
k_{\mathrm{aff}}(n, d; q, s) \;\ge\; \frac{d - 1}{2 e \left(\frac{(d+1)(d+2)}{2}\right)^{1/(d-1)}} \left(\frac{n}{s}\right)^{1/(d-1)} - \frac{d}{2}
\;\ge\; \frac{d - 1}{12 e} \left(\frac{n}{s}\right)^{1/(d-1)} - \frac{d}{2}.
$$
*In the binary case $q = 2$, the factor $\left(\frac{(d+1)(d+2)}{2}\right)^{1/(d-1)}$ improves to $3^{1/(d-1)} \le 3$.*

*Proof.* Since $M_q^{\mathrm{diag}}(k, j/2) \le M_q(k, j) \le \binom{2k + j - 1}{j}$ (with $\binom{2k - 1}{0} := 1$) and $r_q \le d + 1$, Lemma 2.4 gives
$$
B_q(k, d) \;\le\; \left(\binom{r_q}{2} + (r_q - 1)\right) \sum_{j = 0}^{d - 1} (d - j) \binom{2k + j - 1}{j}
\;=\; \frac{(r_q - 1)(r_q + 2)}{2} \binom{2k + d}{d - 1}.
$$
For $d \ge 2$ and $k \ge 0$, $k \le 2k + 2 = \binom{2k + 2}{1} \le \binom{2k + d}{d - 1}$. Let $k = k_{\mathrm{aff}}(n, d; q, s)$, so $k + s B_q(k, d) \ge n$ by Theorem 1. Using $1 + \frac{d(d+3)}{2} = \frac{(d+1)(d+2)}{2}$ and $\binom{m}{t} \le (em/t)^t$ (since $t! \ge (t/e)^t$ for all $t \ge 1$),
$$
n \;\le\; s \cdot \frac{(d + 1)(d + 2)}{2} \binom{2k + d}{d - 1}
\;\le\; s \cdot \frac{(d + 1)(d + 2)}{2} \left(\frac{e(2k + d)}{d - 1}\right)^{d - 1}.
$$
Taking $(d - 1)$-th roots and isolating $k$ yields the first inequality; the second follows from $((d+1)(d+2)/2)^{1/(d-1)} \le 6$ for all $d \ge 2$ (attained at $d = 2$ since $\ln\frac{(d+1)(d+2)}{2} \le (d-1)\ln 6$ for all $d \ge 2$). For $q = 2$, $r_2 = 2$ gives $\frac{(r_2 - 1)(r_2 + 2)}{2} = 2$, hence $1 + 2 = 3$ in place of $\frac{(d+1)(d+2)}{2}$. $\square$

*Remark 3.2 (Cayley polynomial graphs).* If $G = \mathrm{Cay}(\mathbb{F}_2^n, \{w \ne 0 : P(w) = 1\})$ is a Cayley graph defined by a single-variable polynomial $P : \mathbb{F}_2^n \to \mathbb{F}_2$ of degree $d$, applying Cohen–Tal (`arXiv:1404.0654`, Theorem B.1) at basepoint $u_0 = 0$ immediately produces a linear subspace $W$ with $P|_W \equiv P(0)$ of dimension $k$ violating $k + \sum_{j=0}^{d-1}(d-j)\binom{k}{j} < n$. That univariate bound already forces $d \ge \frac{1}{2}\log_2 n - O(\sqrt{\log n \log \log n})$ for Cayley polynomial graphs with $\operatorname{hom}(G) = O(n)$. Theorem 1 and Theorem 2 below extend this barrier to arbitrary (non-Cayley) symmetric bivariate polynomials $f(x, y)$, where the critical constant shifts from $1/2$ to $2 c_0 \approx 0.2200557$.

---

## 4. Theorem 2: Exact Phase Transition for $k_{\mathrm{aff}}(n, d)$ and Sharp Degree Barrier for Erdős #78

Define the off-diagonal symmetric rank function
$$
R_{\mathrm{off}}(k, d) \;:=\; \frac{1}{2} \sum_{j = 1}^{d} \left(\binom{2k}{j} - \mathbf{1}_{2 \mid j}\binom{k}{j/2}\right).
$$

**Lemma 4.1 (Exact Off-Diagonal Evaluation Rank on $\mathbb{F}_2^k$).**
*For every $k, d \ge 1$, the linear evaluation map $\mathrm{ev}_k : \mathcal{P}_{k, d}^{\mathrm{sym}} \to \mathbb{F}_2^{\binom{\mathbb{F}_2^k}{2}}$ restricting $f(x, y)$ to unordered pairs $\{x, y\}$ of distinct points in $\mathbb{F}_2^k$ has rank at least $R_{\mathrm{off}}(k, d)$.*

*Proof.* Order the subsets of $[k]$ lexicographically, and consider the family $\mathcal{B}_{k, d}$ of symmetric multilinear polynomials
$$
p_{\alpha, \beta}(x, y) \;:=\; x^\alpha y^\beta + x^\beta y^\alpha \qquad (\alpha, \beta \subseteq [k],\; \alpha < \beta,\; |\alpha| + |\beta| \le d).
$$
Clearly $\mathcal{B}_{k, d} \subseteq \mathcal{P}_{k, d}^{\mathrm{sym}}$ and $|\mathcal{B}_{k, d}| = R_{\mathrm{off}}(k, d)$ (for each $j \in \{1, \dots, d\}$, there are $\binom{2k}{j}$ ordered pairs $(\alpha, \beta)$ with $|\alpha| + |\beta| = j$, of which $\mathbf{1}_{2 \mid j}\binom{k}{j/2}$ have $\alpha = \beta$, leaving $\frac{1}{2}(\binom{2k}{j} - \mathbf{1}_{2 \mid j}\binom{k}{j/2})$ pairs with $\alpha < \beta$).

To verify linear independence of $\mathrm{ev}_k(\mathcal{B}_{k, d})$, suppose $\sum_{\alpha < \beta} c_{\alpha, \beta}\, p_{\alpha, \beta}(x, y) = 0$ for all distinct $x, y \in \mathbb{F}_2^k$. Because $p_{\alpha, \beta}(x, x) = x^\alpha x^\beta + x^\beta x^\alpha = 2 x^{\alpha \cup \beta} = 0$ in $\mathbb{F}_2$ automatically on the diagonal, the identity $\sum_{\alpha < \beta} c_{\alpha, \beta}(x^\alpha y^\beta + x^\beta y^\alpha) = 0$ holds for *all* $(x, y) \in \mathbb{F}_2^k \times \mathbb{F}_2^k$. Since distinct multilinear monomials $\{x^\alpha y^\beta : \alpha, \beta \subseteq [k]\}$ are linearly independent as functions on $\mathbb{F}_2^k \times \mathbb{F}_2^k$, and the pairs $\{(\alpha, \beta), (\beta, \alpha)\}$ are disjoint across distinct $\alpha < \beta$, every $c_{\alpha, \beta} = 0$. $\square$

**Theorem 2 (Exact Phase Transition and Erdős #78 Degree Barrier).**
1. *(Matching probabilistic upper bound — all $n, d, k \ge 1$.)* *If $R_{\mathrm{off}}(k, d) > (k + 1) n$, then there exists $f \in \mathcal{P}_{n, d}^{\mathrm{sym}}$ whose graph $G_f$ on $\mathbb{F}_2^n$ contains no homogeneous affine subspace of dimension $k$; that is, $k_{\mathrm{aff}}(n, d) \le k - 1$.*
2. *(Exact asymptotic phase curve.)* *For every $\alpha > 0$, define $\beta(\alpha) \in [1/2, \infty)$ as the unique solution to $2 \beta H_2(\alpha / (2\beta)) = 1$ for $\alpha \in (0, 1/2]$, and $\beta(\alpha) := 1/2$ for $\alpha > 1/2$. Then*
   $$
   \lim_{n \to \infty} \frac{k_{\mathrm{aff}}\bigl(n,\, \lfloor \alpha \log_2 n \rfloor\bigr)}{\log_2 n} \;=\; \beta(\alpha).
   $$
3. *(Consequences for Erdős #78 and polylogarithmic Ramsey graphs.)* *Let $c_0 \in (0, 1/2)$ be the unique root of $H_2(c_0) = 1/2$ ($c_0 \approx 0.1100278644$, $2 c_0 \approx 0.2200557288$).*
   - *(a) Erdős #78 barrier:* *For every $\alpha \in (0, 2 c_0)$, $\beta(\alpha) > 1$, and every degree-$d$ symmetric polynomial graph on $N = 2^n$ vertices with $d \le \alpha \log_2 \log_2 N$ satisfies $\operatorname{hom}(G) \ge \operatorname{hom}_{\mathrm{aff}}(G) \ge (\log_2 N)^{\beta(\alpha) - o(1)}$, ruling out $\operatorname{hom}(G) = O(\log N)$.*
   - *(b) Polylogarithmic barrier:* *For every fixed $C \ge 1$, any degree-$d$ symmetric polynomial graph on $N = 2^n$ vertices with $\operatorname{hom}(G) \le (\log_2 N)^C$ must satisfy $d \ge \bigl(2 C\, H_2^{-1}(1/(2C)) - o(1)\bigr)\log_2 \log_2 N$, where $H_2^{-1} : [0, 1] \to [0, 1/2]$ denotes the inverse of $H_2$ on $[0, 1/2]$. No sub-logarithmic degree $d = o(\log \log N)$ can achieve $\operatorname{hom}(G) = (\log N)^{O(1)}$.*
   - *(c) Constant-degree sharpness:* *For all $2 \le d \le \frac{1}{10}\log_2 n$, $k_{\mathrm{aff}}(n, d) = \Theta(d \cdot n^{1/(d-1)})$, specifically*
     $$
     \frac{d - 1}{6 e} n^{1/(d-1)} - \frac{d}{2} \;\le\; k_{\mathrm{aff}}(n, d) \;\le\; 2 d\, n^{1/(d-1)} + d.
     $$

### Proof of Theorem 2

**Proof of Part 1.** If $k > n$, then $\mathbb{F}_2^n$ contains no $k$-dimensional affine subspace, so $k_{\mathrm{aff}}(n, d) \le n \le k - 1$ trivially. Assume $1 \le k \le n$, and sample $f$ uniformly at random from the finite $\mathbb{F}_2$-vector space $\mathcal{P}_{n, d}^{\mathrm{sym}}$. Fix any $k$-dimensional affine subspace $U = u_0 + W \subseteq \mathbb{F}_2^n$ ($k \ge 1$). Choose an invertible affine map $\phi : \mathbb{F}_2^n \to \mathbb{F}_2^n$ sending $\mathbb{F}_2^k \times \{0\}^{n-k}$ bijectively onto $U$. Precomposition $f \mapsto f \circ (\phi \times \phi)$ is a linear automorphism of $\mathcal{P}_{n, d}^{\mathrm{sym}}$, and restriction to the first $k$ coordinates maps $\mathcal{P}_{n, d}^{\mathrm{sym}}$ linearly and *surjectively* onto $\mathcal{P}_{k, d}^{\mathrm{sym}}$ (since every $h \in \mathcal{P}_{k, d}^{\mathrm{sym}}$ extends trivially to $\mathbb{F}_2^n \times \mathbb{F}_2^n$ by ignoring the last $n - k$ coordinates). Therefore the composed linear map
$$
\Phi_U : \mathcal{P}_{n, d}^{\mathrm{sym}} \longrightarrow \mathbb{F}_2^{\binom{U}{2}}, \qquad f \longmapsto f|_{\binom{U}{2}}
$$
has image $I_U$ of dimension at least $R_{\mathrm{off}}(k, d)$ by Lemma 4.1. Because $\Phi_U$ is linear, the pushforward of the uniform distribution on $\mathcal{P}_{n, d}^{\mathrm{sym}}$ is uniform on $I_U$. Since at most $2$ elements of $I_U$ are constant (namely $\mathbf{0}$ and $\mathbf{1}$),
$$
\Pr\bigl[U \text{ is homogeneous in } G_f\bigr] \;=\; \frac{|\{\mathbf{0}, \mathbf{1}\} \cap I_U|}{|I_U|} \;\le\; 2^{\,1 - R_{\mathrm{off}}(k, d)}.
$$
Every $k$-dimensional affine subspace of $\mathbb{F}_2^n$ is specified by an ordered $(k + 1)$-tuple $(u_0, v_1, \dots, v_k) \in (\mathbb{F}_2^n)^{k+1}$ with $v_1, \dots, v_k$ linearly independent, and each $k$-flat has $2^k \prod_{i=0}^{k-1}(2^k - 2^i) \ge 2$ such representations (since $k \ge 1$). Hence the number of $k$-dimensional affine subspaces of $\mathbb{F}_2^n$ is strictly less than $2^{(k+1)n} / 2 = 2^{(k+1)n - 1}$. By the union bound,
$$
\Pr\bigl[\exists\, \text{homogeneous } k\text{-flat in } G_f\bigr] \;<\; 2^{(k+1)n - 1} \cdot 2^{1 - R_{\mathrm{off}}(k, d)} \;=\; 2^{(k+1)n - R_{\mathrm{off}}(k, d)} \;\le\; 1
$$
whenever $R_{\mathrm{off}}(k, d) > (k + 1)n$ (in fact already when $R_{\mathrm{off}}(k, d) \ge (k + 1)n$). Thus a polynomial $f \in \mathcal{P}_{n, d}^{\mathrm{sym}}$ with no homogeneous $k$-flat exists. $\square$

**Proof of Part 2.** First verify existence and uniqueness of $\beta(\alpha)$ for $\alpha \in (0, 1/2]$. Put $F_\alpha(\beta) := 2\beta H_2(\alpha / (2\beta))$ on $[\alpha, \infty)$. Writing $x = \alpha / (2\beta) \in (0, 1/2]$, we have $F_\alpha(\beta) = \alpha \cdot \frac{H_2(x)}{x}$. Since $H_2(x)/x = -\log_2 x - \frac{1-x}{x}\log_2(1-x)$ has derivative $\frac{1}{x^2}\log_2(1-x) < 0$ on $(0, 1/2]$, $F_\alpha(\beta)$ is strictly increasing in $\beta$ from $F_\alpha(\alpha) = 2\alpha \le 1$ to $+\infty$ as $\beta \to \infty$. Hence $F_\alpha(\beta) = 1$ has a unique solution $\beta(\alpha) \in [\alpha, \infty)$; moreover $F_\alpha(1/2) = H_2(\alpha) \le 1$ with equality iff $\alpha = 1/2$, so $\beta(\alpha) \ge 1/2$ with $\beta(1/2) = 1/2$, and $F_{2 c_0}(1) = 2 H_2(c_0) = 1$, so $\beta(2 c_0) = 1$ and $\beta(\alpha) > 1$ for all $\alpha \in (0, 2 c_0)$.

Recall the standard elementary binomial-entropy inequalities valid for all integers $M \ge 1$ and $0 \le t \le M / 2$:
$$
\frac{1}{M + 1}\, 2^{M H_2(t / M)} \;\le\; \binom{M}{t} \;\le\; \sum_{j = 0}^{t} \binom{M}{j} \;\le\; 2^{M H_2(t / M)}.
\tag{4.1}
$$
*(Self-contained verification of (4.1): for $p = t/M \in (0, 1/2]$, $1 = (p + (1-p))^M \ge \sum_{j=0}^t \binom{M}{j} p^j (1-p)^{M-j} \ge p^t (1-p)^{M-t} \sum_{j=0}^t \binom{M}{j} = 2^{-M H_2(p)} \sum_{j=0}^t \binom{M}{j}$, giving the upper bound; and the $j = t$ term is the largest of the $M + 1$ terms of $(p + (1-p))^M = 1$, so $\binom{M}{t} 2^{-M H_2(p)} \ge \frac{1}{M+1}$, giving the lower bound.)*

Now fix $\alpha > 0$ and put $d = d_n := \lfloor \alpha \log_2 n \rfloor$.

- **Lower bound ($\liminf \ge \beta(\alpha)$).** Observe from the definition of $\widetilde{B}_2(k, d)$ that $\widetilde{B}_2(k, d) \le \left(1 + \frac{1}{2} + \frac{1}{2}\right) d \sum_{j=0}^{d-1} \binom{2k}{j} = 2 d \sum_{j=0}^{d-1} \binom{2k}{j}$.
  - *Case $\alpha \in (0, 1/2)$.* Since $F_\alpha(\alpha) = 2\alpha < 1$ and $F_\alpha(1/2) = H_2(\alpha) < 1$ while $F_\alpha$ is strictly increasing, we have $\beta(\alpha) > \max(\alpha, 1/2)$. Fix any $\varepsilon \in (0, \beta(\alpha) - \alpha)$ and set $k = k_n := \lfloor (\beta(\alpha) - \varepsilon) \log_2 n \rfloor$. Then $d / (2k) \to \frac{\alpha}{2(\beta(\alpha) - \varepsilon)} < \frac{1}{2}$, so $d \le k$ for all large $n$. By (4.1),
    $$
    \widetilde{B}_2(k, d) \;\le\; 2 d \sum_{j = 0}^{d} \binom{2k}{j} \;\le\; 2 d \cdot 2^{\,2k H_2(d / (2k))}.
    $$
    Since $2k H_2(d/(2k)) / \log_2 n \to F_\alpha(\beta(\alpha) - \varepsilon) < 1$, we have $k + \widetilde{B}_2(k, d) = o(n) < n$ for all sufficiently large $n$.
  - *Case $\alpha \ge 1/2$.* Here $\beta(\alpha) = 1/2$. Fix any $\varepsilon \in (0, 1/2)$ and set $k = k_n := \lfloor (\frac{1}{2} - \varepsilon) \log_2 n \rfloor$. Using $\sum_{j=0}^{d-1}\binom{2k}{j} \le 2^{2k}$, we have $\widetilde{B}_2(k, d) \le 2 d \cdot 2^{2k} \le 2 \alpha (\log_2 n) \cdot n^{1 - 2\varepsilon} = o(n)$, so again $k + \widetilde{B}_2(k, d) < n$ for all sufficiently large $n$.
  In both cases Theorem 1(1) gives $k_{\mathrm{aff}}(n, d) \ge k_n$, so $\liminf k_{\mathrm{aff}}(n, d) / \log_2 n \ge \beta(\alpha) - \varepsilon$. Sending $\varepsilon \to 0$ gives $\liminf \ge \beta(\alpha)$.

- **Upper bound ($\limsup \le \beta(\alpha)$).** Fix any $\varepsilon > 0$ and set $k = k_n := \lceil (\beta(\alpha) + \varepsilon) \log_2 n \rceil$.
  - *Case $\alpha \in (0, 1/2]$.* Since $\beta(\alpha) + \varepsilon > \beta(\alpha) \ge \max(\alpha, 1/2)$, we have $d \le k$ for all large $n$, so $d / (2k) \le 1/2$. By (4.1),
    $$
    R_{\mathrm{off}}(k, d) \;\ge\; \frac{1}{2}\binom{2k}{d} - \frac{1}{2}\binom{k}{\lfloor d/2 \rfloor}.
    $$
    By (4.1), $\binom{2k}{d} \ge \frac{1}{2k + 1}\, 2^{2k H_2(d/(2k))}$, while $\binom{k}{\lfloor d/2 \rfloor} \le \sum_{j=0}^{\lfloor d/2 \rfloor} \binom{k}{j} \le 2^{k H_2(d/(2k))}$ (since $\lfloor d/2 \rfloor / k \le d/(2k) \le 1/2$ and $H_2$ is increasing on $[0, 1/2]$). Thus the subtracted diagonal term is at most $(2k + 1) 2^{-k H_2(d/(2k))} \binom{2k}{d} = o(\binom{2k}{d})$. Because $2k H_2(d/(2k)) / \log_2 n \to F_\alpha(\beta(\alpha) + \varepsilon) > 1$ (including at $\alpha = 1/2$, since $F_{1/2}$ is strictly increasing on $[1/2, \infty)$), we obtain $R_{\mathrm{off}}(k, d) \ge n^{F_\alpha(\beta(\alpha) + \varepsilon) - o(1)} > (k + 1) n$ for all sufficiently large $n$.
  - *Case $\alpha > 1/2$.* Choose $\varepsilon \in (0, \alpha - 1/2)$ so $d \ge k$ for all large $n$. Then
    $$
    R_{\mathrm{off}}(k, d) \;\ge\; R_{\mathrm{off}}(k, k) \;=\; \frac{1}{2}\sum_{j=1}^k \binom{2k}{j} - \frac{1}{2}\sum_{i=1}^{\lfloor k/2 \rfloor} \binom{k}{i}
    \;\ge\; \frac{1}{4}\, 2^{2k} - 2^{k-1}
    \;=\; \frac{1}{4}\, n^{1 + 2\varepsilon} - O(n^{1/2 + \varepsilon})
    \;>\; (k + 1) n
    $$
    for all large $n$.
  In both cases, Part 1 gives $k_{\mathrm{aff}}(n, d) \le k_n - 1$, so $\limsup k_{\mathrm{aff}}(n, d) / \log_2 n \le \beta(\alpha) + \varepsilon$. Sending $\varepsilon \to 0$ finishes Part 2. $\square$

**Proof of Part 3.**
- *(a)* Immediate from Part 2 and $\operatorname{hom}(G) \ge \operatorname{hom}_{\mathrm{aff}}(G) \ge 2^{k_{\mathrm{aff}}(n, d)}$, since $\beta(\alpha) > 1$ for $\alpha \in (0, 2 c_0)$.
- *(b)* Fix $C \ge 1$. Put $\alpha_C := 2 C\, H_2^{-1}(1 / (2C)) \in (0, 1/2]$. Then $2 C \, H_2(\alpha_C / (2C)) = 2 C \cdot \frac{1}{2C} = 1$, so $\beta(\alpha_C) = C$. For any $\alpha < \alpha_C$, monotonicity of $\beta$ gives $\beta(\alpha) > C$, so every degree-$d$ symmetric polynomial graph with $d \le \alpha \log_2 n$ has $\operatorname{hom}(G) \ge 2^{(\beta(\alpha) - o(1)) \log_2 n} = (\log_2 N)^{\beta(\alpha) - o(1)} > (\log_2 N)^C$ for all large $n$. Taking $C \to \infty$ rules out $d = o(\log_2 n)$.
- *(c)* The lower bound is Corollary 1.1 for $q = 2, s = 1$ (since $3^{1/(d-1)} \le 3$ and $2e \cdot 3 = 6e$). For the upper bound, set $k := \lceil 2 d\, n^{1/(d-1)} \rceil + d$.
  - If $d = 2$, then $R_{\mathrm{off}}(k, 2) = k + \frac{k(2k - 1) - k}{2} = k^2$, and $k = 4n + 2$ satisfies $k^2 = 16 n^2 + 16 n + 4 > (4n + 3) n = (k + 1) n$ for all $n \ge 1$.
  - If $d \ge 3$, then $d \le \frac{1}{10}\log_2 n$ gives $n^{1/(d-1)} \ge 2^{10} = 1024$, so $k \ge 2048 d$, $2k - d \ge 4 d\, n^{1/(d-1)} + d > 4 d\, n^{1/(d-1)}$, and $k + 1 \le 3 d\, n^{1/(d-1)}$. Using $d! \le d^d$,
    $$
    \binom{2k}{d} \;\ge\; \frac{(2k - d)^d}{d!} \;>\; 4^d\, n^{d/(d-1)} \;=\; 4^d\, n \cdot n^{1/(d-1)}.
    $$
    Setting $m := \lfloor d / 2 \rfloor$, we pair the first $m$ factors using $\frac{2k - i}{k - i} \ge 2$ ($0 \le i < m$) and bound each remaining factor by $\frac{2k - j}{j + 1} \ge \frac{2k - d}{d}$ ($m \le j < d$):
    $$
    \frac{\binom{2k}{d}}{\binom{k}{m}}
    \;=\; \left(\prod_{i = 0}^{m - 1} \frac{2k - i}{k - i}\right)\left(\prod_{j = m}^{d - 1} \frac{2k - j}{j + 1}\right)
    \;\ge\; 2^{m} \left(\frac{2k - d}{d}\right)^{d - m}
    \;\ge\; \left(\frac{2k - d}{d}\right)^{d/2}
    \;>\; 4096^{3/2} \;>\; 2.
    $$
    Hence $R_{\mathrm{off}}(k, d) \ge \frac{1}{2}\binom{2k}{d} - \frac{1}{2}\binom{k}{m} \ge \frac{1}{4}\binom{2k}{d} > 4^{d-1} n \cdot n^{1/(d-1)} > 3 d\, n^{1/(d-1)} \cdot n \ge (k + 1) n$ (since $4^{d-1} > 3d$ for every integer $d \ge 3$).
  In both cases Part 1 gives $k_{\mathrm{aff}}(n, d) \le k - 1 \le 2 d\, n^{1/(d-1)} + d$. $\square$

---

## 5. Theorem 3: Matching Logarithmic-Degree Existence for General Cliques and Independent Sets

We now show that the $\Theta(\log \log N)$ degree barrier of Theorem 2 is tight up to a constant factor even against *arbitrary* (non-subspace) cliques and independent sets, and that degree $\log_2 \log_2 N + O_\varepsilon(\sqrt{\log \log N})$ already matches Erdős's (1947) constant $2 \log_2 N$.

### 5.1 Three Self-Contained Lemmas

For $S \subseteq \mathbb{F}_2^n$ and $d \ge 0$, let $V_d(S) := \{p|_S : p \in \mathbb{F}_2[x_1, \dots, x_n]/(x_i^2 - x_i),\; \deg(p) \le d\}$ be the space of degree-$\le d$ functions on $S$.

**Lemma 5.1 (Gröbner Footprint Down-Set Lemma).**
*For every nonempty subset $S \subseteq \mathbb{F}_2^n$, there exists a down-set (order ideal) $\Delta(S) \subseteq \{0, 1\}^n$ such that $|\Delta(S)| = |S|$ and, for every integer $d \ge 0$,*
$$
\dim_{\mathbb{F}_2} V_d(S) \;=\; \bigl|\{u \in \Delta(S) : |u| \le d\}\bigr|.
$$

*Proof.* Order $\{0, 1\}^n$ by the graded lexicographic order $\prec$: $u \prec v$ iff $|u| < |v|$, or $|u| = |v|$ and $u_i < v_i$ at the first index $i$ where $u_i \ne v_i$. Let $I(S) := \{p \in R_n : p|_S = 0\}$, where $R_n := \mathbb{F}_2[x_1, \dots, x_n]/(x_i^2 - x_i)$. For each nonzero $p \in R_n$, let $\mathrm{LM}(p) \in \{0, 1\}^n$ denote the $\prec$-largest exponent vector appearing in $p$. Define the **footprint**
$$
\Delta(S) \;:=\; \{u \in \{0, 1\}^n : u \ne \mathrm{LM}(p) \text{ for all } p \in I(S) \setminus \{0\}\}.
$$
1. *Dimension identity:* Every $p \in R_n$ of degree at most $d$ reduces modulo $I(S)$ (by repeatedly subtracting elements of $I(S)$ whose leading monomial matches a term of $p$, strictly decreasing the largest reducible monomial in $\prec$ and never increasing degree because $\prec$ is degree-compatible) to a linear combination of $\{x^u : u \in \Delta(S),\, |u| \le d\}$. Conversely, no nonzero linear combination of $\{x^u : u \in \Delta(S)\}$ lies in $I(S)$, for its leading monomial would belong to $\Delta(S)$, contradiction. Hence $\{x^u|_S : u \in \Delta(S),\, |u| \le d\}$ is an $\mathbb{F}_2$-basis of $V_d(S)$ for every $d \ge 0$. Taking $d = n$ gives $|\Delta(S)| = \dim_{\mathbb{F}_2}(\mathbb{F}_2^S) = |S|$.
2. *Down-set property:* Suppose $v \in \Delta(S)$ and $u \le v$ (meaning $\mathrm{supp}(u) \subseteq \mathrm{supp}(v)$). If $u \notin \Delta(S)$, there exists $p \in I(S) \setminus \{0\}$ with $\mathrm{LM}(p) = u$. Let $t := v - u \in \{0, 1\}^n$ (disjoint support from $u$), and consider $q := x^t \cdot p \in I(S)$ reduced in $R_n$. The leading term $x^u$ of $p$ multiplies to $x^t x^u = x^v$ (no $x_i^2 \to x_i$ collapse since $t \cap u = \emptyset$). Every other term $x^w$ of $p$ satisfies $w \prec u$, so $|w| \le |u|$. Reducing $x^t x^w$ in $R_n$ gives $x^{t \cup w}$ of weight $|t \cup w| \le |t| + |w| \le |t| + |u| = |v|$, with equality only if $|w| = |u|$ and $t \cap w = \emptyset$. In that equality case, at the first index $i$ with $w_i \ne u_i$ we have $w_i = 0, u_i = 1$, hence $t_i = 0$ (since $t \cap u = \emptyset$), so $(t \cup w)_i = 0 < 1 = (t \cup u)_i = v_i$ while all earlier coordinates agree; thus $t \cup w \prec v$. Therefore $\mathrm{LM}(q) = v$, contradicting $v \in \Delta(S)$. Hence $u \in \Delta(S)$. $\square$

**Lemma 5.2 (Lovász's Kruskal–Katona Shadow Theorem — Self-Contained Proof).**
*For real $x$ and integer $t \ge 0$, write $\binom{x}{t} := \frac{x(x-1)\cdots(x-t+1)}{t!}$ (with $\binom{x}{0} := 1$). For any integers $1 \le t \le m$, any real $x \ge t$, and any family $\mathcal{F} \subseteq \binom{[m]}{t}$ with $|\mathcal{F}| \ge \binom{x}{t}$, its lower shadow $\partial \mathcal{F} := \{F \setminus \{a\} : F \in \mathcal{F},\, a \in F\} \subseteq \binom{[m]}{t - 1}$ satisfies*
$$
|\partial \mathcal{F}| \;\ge\; \binom{x}{t - 1}.
$$

*Proof (following Frankl 1984).* For $1 \le i < j \le m$, define the left-shift operator $S_{i, j}$ on $\mathcal{F}$ by $S_{i, j}(F) := (F \setminus \{j\}) \cup \{i\}$ if $j \in F$, $i \notin F$, and $(F \setminus \{j\}) \cup \{i\} \notin \mathcal{F}$, and $S_{i, j}(F) := F$ otherwise. Clearly $|S_{i, j}(\mathcal{F})| = |\mathcal{F}|$. We verify $|\partial(S_{i, j}(\mathcal{F}))| \le |\partial \mathcal{F}|$: if $E \in \partial(S_{i, j}(\mathcal{F})) \setminus \partial \mathcal{F}$, then $E$ arose from shifting some $F \in \mathcal{F}$ with $j \in F, i \notin F$ and deleting some $a \ne i$, so $i \in E, j \notin E$ and $E^* := (E \setminus \{i\}) \cup \{j\} = F \setminus \{a\} \in \partial \mathcal{F}$. Moreover $E^* \notin \partial(S_{i, j}(\mathcal{F}))$: if $E^* = G' \setminus \{b\}$ for some $G' \in S_{i, j}(\mathcal{F})$, then $j \in G'$, so $G' \in \mathcal{F}$ (shifting never produces a set containing $j$ without $i$, and a set containing both $i, j$ is untouched); if $i \in G'$ then $b = i$, so $G' = E \cup \{j\} \in \mathcal{F}$ and $E = G' \setminus \{j\} \in \partial \mathcal{F}$, contradiction; if $i \notin G'$ then $G'$ did not shift, so $G'' := (G' \setminus \{j\}) \cup \{i\} \in \mathcal{F}$, and $b \notin \{i, j\}$ gives $E = G'' \setminus \{b\} \in \partial \mathcal{F}$, contradiction. Since $E \mapsto E^*$ injects $\partial(S_{i, j}(\mathcal{F})) \setminus \partial \mathcal{F}$ into $\partial \mathcal{F} \setminus \partial(S_{i, j}(\mathcal{F}))$, $|\partial(S_{i, j}(\mathcal{F}))| \le |\partial \mathcal{F}|$. Iterating strictly decreases $\sum_{F \in \mathcal{F}} \sum_{v \in F} v$, so we may assume $\mathcal{F}$ is left-shifted ($S_{i, j}(\mathcal{F}) = \mathcal{F}$ for all $i < j$).

We now induct on $t + m$. For $t = 1$, $|\mathcal{F}| \ge x \ge 1$, so $\partial \mathcal{F} = \{\emptyset\}$ has size $1 = \binom{x}{0}$. For $t \ge 2$, partition $\mathcal{F}$ at element $1$:
$$
\mathcal{F}_1 := \{F \setminus \{1\} : 1 \in F \in \mathcal{F}\} \subseteq \binom{[2, m]}{t - 1}, \qquad
\mathcal{F}_0 := \{F \in \mathcal{F} : 1 \notin F\} \subseteq \binom{[2, m]}{t}.
$$
Two properties follow immediately from left-shiftedness:
1. $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$ (for $F \in \mathcal{F}_0$ and $j \in F$, $S_{1, j}(\mathcal{F}) = \mathcal{F}$ forces $(F \setminus \{j\}) \cup \{1\} \in \mathcal{F}$).
2. $|\partial \mathcal{F}| \ge |\mathcal{F}_1| + |\partial \mathcal{F}_1|$ (since $\mathcal{F}_1$ and $\{D \cup \{1\} : D \in \partial \mathcal{F}_1\}$ are disjoint subsets of $\partial \mathcal{F}$).

By Pascal's polynomial identity, $\binom{x}{t} = \binom{x - 1}{t - 1} + \binom{x - 1}{t}$.
- *Case 1: $|\mathcal{F}_1| \ge \binom{x - 1}{t - 1}$.* Since $x - 1 \ge t - 1 \ge 1$, induction on $(t - 1, m - 1)$ gives $|\partial \mathcal{F}_1| \ge \binom{x - 1}{t - 2}$, so $|\partial \mathcal{F}| \ge \binom{x - 1}{t - 1} + \binom{x - 1}{t - 2} = \binom{x}{t - 1}$.
- *Case 2: $|\mathcal{F}_1| < \binom{x - 1}{t - 1}$.* Since $x \ge t$, $\binom{x - 1}{t} = \frac{x - t}{t}\binom{x - 1}{t - 1} \ge 0$, so $|\mathcal{F}_0| = |\mathcal{F}| - |\mathcal{F}_1| > \binom{x - 1}{t} \ge 0$, in particular $\mathcal{F}_0 \ne \emptyset$. If $x - 1 \ge t$, induction on $(t, m - 1)$ applied to $\mathcal{F}_0$ yields $|\mathcal{F}_1| \ge |\partial \mathcal{F}_0| \ge \binom{x - 1}{t - 1}$, contradiction. If $t - 1 \le x - 1 < t$, pick any $F \in \mathcal{F}_0$; all $t$ of its $(t - 1)$-subsets lie in $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$, so $|\mathcal{F}_1| \ge t = \binom{t}{t - 1} > \binom{x - 1}{t - 1}$, again a contradiction. Thus Case 2 cannot occur. $\square$

**Lemma 5.3 (Exact Down-Set Truncation Inequality).**
*Let $\Delta \subseteq \{0, 1\}^n$ be any down-set of size $k := |\Delta| \ge 1$, and put $r := \lceil \log_2 k \rceil$ (so $2^{r - 1} < k \le 2^r$, with $r = 0$ if $k = 1$). Then for every integer $0 \le d \le r$,*
$$
\bigl|\{u \in \Delta : |u| \le d\}\bigr| \;\ge\; k - \sum_{j = d + 1}^{r} \binom{r}{j}.
$$
*In particular, when $k = 2^r$, $|\{u \in \Delta : |u| \le d\}| \ge \sum_{j = 0}^{d} \binom{r}{j}$, attained by every $r$-dimensional subcube.*

*Proof.* Let $\Delta_j := \{u \in \Delta : |u| = j\}$. Since $\Delta$ is a down-set, $\partial \Delta_j \subseteq \Delta_{j - 1}$ for every $j \ge 1$.
- *Case 1: $|\Delta_d| \ge \binom{r}{d}$.* Applying Lemma 5.2 repeatedly downward from $j = d$ to $j = 0$ (starting at $x = r \ge d$) gives $|\Delta_j| \ge \binom{r}{j}$ for every $0 \le j \le d$. Hence
  $$
  |\Delta_{\le d}| \;=\; \sum_{j = 0}^{d} |\Delta_j| \;\ge\; \sum_{j = 0}^{d} \binom{r}{j} \;=\; 2^r - \sum_{j = d + 1}^{r} \binom{r}{j} \;\ge\; k - \sum_{j = d + 1}^{r} \binom{r}{j}.
  $$
- *Case 2: $|\Delta_d| < \binom{r}{d}$.* Since $x \mapsto \binom{x}{d}$ is continuous and strictly increasing on $[d - 1, \infty)$ from $0$ to $+\infty$ (note $d = 0$ cannot occur in Case 2 since $k \ge 1 \implies \emptyset \in \Delta \implies |\Delta_0| = 1 = \binom{r}{0}$), there is a unique real $x \in [d - 1, r)$ with $|\Delta_d| = \binom{x}{d}$. For every integer $j > d$:
  - If $j > x$, then $\Delta_j = \emptyset$: any $u \in \Delta_j$ would have all $\binom{j}{d} > \binom{x}{d} = |\Delta_d|$ of its $d$-subsets in $\Delta_d$, impossible.
  - If $d < j \le x$, then $|\Delta_j| \le \binom{x}{j}$: otherwise $|\Delta_j| > \binom{x}{j}$ with $x \ge j$, so repeated application of Lemma 5.2 downward from $j$ to $d$ would give $|\Delta_d| \ge \binom{x}{d}$, and in fact taking $x' > x$ with $|\Delta_j| = \binom{x'}{j}$ gives $|\Delta_d| \ge \binom{x'}{d} > \binom{x}{d}$, contradiction.
  Since $x < r$ and $\binom{x}{j} < \binom{r}{j}$ for $1 \le j \le x$,
  $$
  |\Delta_{> d}| \;=\; \sum_{d < j \le x} |\Delta_j| \;\le\; \sum_{d < j \le x} \binom{x}{j} \;\le\; \sum_{j = d + 1}^{r} \binom{r}{j}.
  $$
  Therefore $|\Delta_{\le d}| = k - |\Delta_{> d}| \ge k - \sum_{j = d + 1}^{r} \binom{r}{j}$. $\square$

**Lemma 5.4 (Alternating-Product Off-Diagonal Rank).**
*For every subset $S \subseteq \mathbb{F}_2^n$ and every $d \ge 0$, setting $m := \dim_{\mathbb{F}_2} V_d(S)$, the linear evaluation map $\Phi_S : \mathcal{P}_{n, 2d}^{\mathrm{sym}} \to \mathbb{F}_2^{\binom{S}{2}}$, $f \mapsto f|_{\binom{S}{2}}$, has rank at least $\binom{m}{2}$.*

*Proof.* Choose polynomials $p_1, \dots, p_m \in \mathbb{F}_2[x_1, \dots, x_n]$ of degree at most $d$ whose restrictions to $S$ form a basis of $V_d(S)$. For each $1 \le i < j \le m$, define
$$
q_{i, j}(x, y) \;:=\; p_i(x) p_j(y) + p_j(x) p_i(y) \;\in\; \mathcal{P}_{n, 2d}^{\mathrm{sym}}.
$$
Suppose $\sum_{1 \le i < j \le m} c_{i, j}\, q_{i, j}(x, y) = 0$ for all distinct $x, y \in S$. Since $q_{i, j}(x, x) = 2 p_i(x) p_j(x) = 0$ in $\mathbb{F}_2$, the identity holds for *all* $(x, y) \in S \times S$. Because $\{p_i|_S\}_{i=1}^m$ is linearly independent in $\mathbb{F}_2^S$, the tensor products $\{(x, y) \mapsto p_i(x) p_j(y) : 1 \le i, j \le m\}$ are linearly independent in $\mathbb{F}_2^{S \times S}$. Hence every $c_{i, j} = 0$, proving that $\{\Phi_S(q_{i, j}) : 1 \le i < j \le m\}$ is linearly independent of cardinality $\binom{m}{2}$. $\square$

### 5.2 Proof of Theorem 3

**Theorem 3 (Existence of Optimal $\mathbb{F}_2$-Polynomial Ramsey Graphs).**
1. *(Explicit all-$n$ linear Ramsey bound.)* *For every integer $n \ge 1$, set $r := \lceil \log_2(8n + 4) \rceil$, $k := 2^r \le 16 n$, and $D := 2 \lceil r / 2 \rceil \le \lfloor \log_2 n \rfloor + 5$. Then there exists $f \in \mathcal{P}_{n, D}^{\mathrm{sym}}$ whose graph $G_f$ on $N = 2^n$ vertices satisfies*
   $$
   \operatorname{hom}(G_f) \;<\; k \;\le\; 16 \log_2 N.
   $$
2. *(Asymptotically sharp Erdős 1947 constant $2 \log_2 N$.)* *For every $\varepsilon \in (0, 1)$, put $\delta := \varepsilon / 6$, $k_n := \lceil (2 + \varepsilon) n \rceil$, $r_n := \lceil \log_2 k_n \rceil$, and*
   $$
   D_n \;:=\; 2 \left\lceil \frac{r_n}{2} + \sqrt{\frac{r_n}{2} \ln\!\left(\frac{2}{\delta}\right)} \right\rceil \;=\; \log_2 n + O_\varepsilon(\sqrt{\log n}).
   $$
   *Then for all sufficiently large $n$, a uniformly random $f \in \mathcal{P}_{n, D_n}^{\mathrm{sym}}$ satisfies $\operatorname{hom}(G_f) < k_n = (2 + \varepsilon)\log_2 N + O(1)$ with probability at least $1 - 2^{-\Omega_\varepsilon(n^2)}$.*
3. *(Sub-$\log_2 n$ degree trade-off for polylogarithmic Ramsey graphs.)* *For every $\alpha \in (c_0, 1/2)$, set $\gamma(\alpha) := \frac{1}{2 H_2(\alpha) - 1} > 1$ and $\theta(\alpha) := \frac{2 \alpha}{2 H_2(\alpha) - 1}$. For every $\eta > 0$ and all sufficiently large $n$, there exists $f \in \mathcal{P}_{n, D}^{\mathrm{sym}}$ of degree $D \le (\theta(\alpha) + \eta) \log_2 n$ with $\operatorname{hom}(G_f) \le (\log_2 N)^{\gamma(\alpha) + \eta}$. In particular, at $\alpha = 0.292925$, $\theta(\alpha) \approx 0.78644 < 0.79$ and $\gamma(\alpha) \approx 1.34239$.*

*Proof.* Sample $f$ uniformly from $\mathcal{P}_{n, 2d}^{\mathrm{sym}}$. For any subset $S \subseteq \mathbb{F}_2^n$ of size $k$, Lemmas 5.1, 5.3, and 5.4 show that $\operatorname{rank}(\Phi_S) \ge \binom{m}{2}$ for any $m \le k - \sum_{j = d + 1}^{r} \binom{r}{j}$ (where $r = \lceil \log_2 k \rceil$). Because $\Phi_S$ is linear, $\Pr[S \text{ is homogeneous in } G_f] \le 2^{1 - \binom{m}{2}}$. If $k > 2^n$, then trivially $\operatorname{hom}(G_f) \le 2^n < k$. Otherwise $k \le 2^n$ (and $k \ge 2$), so $\binom{2^n}{k} < 2^{nk} / k! < 2^{nk}$, and the union bound gives
$$
\Pr\bigl[\operatorname{hom}(G_f) \ge k\bigr] \;<\; 2^{\,n k + 1 - \binom{m}{2}}.
\tag{5.1}
$$

- **Proof of (1).** Since $8n + 4 \ge 12 > 8$, we have $r = \lceil \log_2(8n + 4) \rceil \ge 4$, so $2^{r-1}$ is a multiple of $8$ strictly less than $8n + 4$, hence $2^{r-1} \le 8n$, which implies $k = 2^r \le 16 n$ and $r \le \lfloor \log_2 n \rfloor + 4$, giving $D = 2\lceil r/2 \rceil \le r + 1 \le \lfloor \log_2 n \rfloor + 5$. Take $d := \lceil r / 2 \rceil$. By symmetry of binomial coefficients, $\sum_{j = 0}^{\lceil r/2 \rceil} \binom{r}{j} > \frac{1}{2} 2^r = k / 2$, so we may set $m := k / 2 + 1$. Since $k \ge 8n + 4$,
  $$
  \binom{m}{2} \;=\; \frac{(k/2 + 1)(k/2)}{2} \;=\; \frac{k^2}{8} + \frac{k}{4} \;\ge\; \frac{(8n + 4) k}{8} + \frac{k}{4} \;=\; n k + \frac{3k}{4} \;>\; n k + 1.
  $$
  By (5.1), $\Pr[\operatorname{hom}(G_f) \ge k] < 1$, proving (1).

- **Proof of (2).** Recall Hoeffding's elementary binomial tail bound: for $X \sim \mathrm{Bin}(r, 1/2)$ and any $t > 0$, setting $\lambda = 4t / r$ gives $\mathbb{E}[e^{\lambda(X - r/2)}] = (\cosh(\lambda/2))^r \le e^{r \lambda^2 / 8}$ (as $\cosh u \le e^{u^2/2}$ term-by-term from $(2j)! \ge 2^j j!$), so Markov's inequality yields
  $$
  \sum_{j > r/2 + t} \binom{r}{j} \;=\; 2^r \Pr[X - r/2 > t] \;\le\; 2^r e^{-2 t^2 / r}.
  $$
  With $d = D_n / 2 = \lceil r_n/2 + \sqrt{\frac{r_n}{2} \ln(2/\delta)} \rceil$, we have $t = d - r_n/2 \ge \sqrt{\frac{r_n}{2} \ln(2/\delta)}$, hence $\sum_{j = d + 1}^{r_n} \binom{r_n}{j} \le 2^{r_n} \cdot \frac{\delta}{2} < \delta k_n$ (since $2^{r_n} < 2 k_n$). By Lemma 5.3, every $k_n$-set $S$ has $\dim V_d(S) \ge m := \lceil (1 - \delta) k_n \rceil$. Since $\delta = \varepsilon / 6 < 1/6$, we have $(1 - \delta)^2 (2 + \varepsilon) = (1 - \frac{\varepsilon}{3} + \frac{\varepsilon^2}{36})(2 + \varepsilon) = 2 + \frac{\varepsilon}{3} - \frac{5\varepsilon^2}{18} + \frac{\varepsilon^3}{36} > 2 + \frac{\varepsilon}{18}$ for all $\varepsilon \in (0, 1)$. Therefore
  $$
  \binom{m}{2} - n k_n - 1 \;=\; k_n \left(\frac{(1 - \delta)^2 k_n}{2} - n - O(1)\right) \;\ge\; \frac{\varepsilon}{36} n k_n - O(n) \;=\; \Omega_\varepsilon(n^2),
  $$
  so (5.1) gives $\Pr[\operatorname{hom}(G_f) \ge k_n] \le 2^{-\Omega_\varepsilon(n^2)}$.

- **Proof of (3).** Fix $\alpha \in (c_0, 1/2)$ and $\eta > 0$. Choose $\delta_1 > 0$ small enough that $\gamma' := \gamma(\alpha) + \delta_1 < \gamma(\alpha) + \eta$ and $2 \alpha \gamma' < \theta(\alpha) + \eta$. Set $r_n := \lfloor \gamma' \log_2 n \rfloor$, $k_n := 2^{r_n} \le n^{\gamma'}$, and $d_n := \lfloor \alpha r_n \rfloor$, so $D_n := 2 d_n \le 2 \alpha \gamma' \log_2 n < (\theta(\alpha) + \eta)\log_2 n$. By Lemma 5.3 and (4.1),
  $$
  m \;:=\; \sum_{j = 0}^{d_n} \binom{r_n}{j} \;\ge\; \binom{r_n}{d_n} \;\ge\; \frac{1}{r_n + 1}\, 2^{r_n H_2(d_n / r_n)} \;=\; n^{\gamma' H_2(\alpha) - o(1)}.
  $$
  Since $\gamma' (2 H_2(\alpha) - 1) = 1 + \delta_1 (2 H_2(\alpha) - 1) > 1$, we have $2 \gamma' H_2(\alpha) > 1 + \gamma'$, so $\binom{m}{2} = n^{2\gamma' H_2(\alpha) - o(1)} \gg n \cdot n^{\gamma'} \ge n k_n + 1$ for all sufficiently large $n$. By (5.1), $\Pr[\operatorname{hom}(G_f) \ge k_n] < 1$, giving $\operatorname{hom}(G_f) < k_n \le (\log_2 N)^{\gamma(\alpha) + \eta}$. $\square$

---

## 6. Theorem 4: Exact Extension to $r$-Uniform Symmetric Polynomial Hypergraphs over $\mathbb{F}_2^n$

**Theorem 4 ($r$-Uniform Phase Transition).**
*Fix an integer uniformity $r \ge 2$.*
1. *(Universal lower bound — all $n, d, s \ge 1$.)* *Every $r$-uniform $(s, d)$-algebraic hypergraph on $\mathbb{F}_2^n$ contains, through every basepoint $u_0 \in \mathbb{F}_2^n$, a homogeneous affine subspace of dimension $k$, where $k$ is at least the smallest integer $k \ge 0$ satisfying*
   $$
   k + s \cdot r \sum_{j = 0}^{d - 1} (d - j) \binom{r k}{j} \;\ge\; n.
   $$
2. *(Matching probabilistic upper bound — all $n, d, k \ge 1$.)* *Set*
   $$
   R_{\mathrm{off}}^{(r)}(k, d) \;:=\; \bigl|\bigl\{\{\alpha_1, \dots, \alpha_r\} \subseteq 2^{[k]} : \alpha_1, \dots, \alpha_r \text{ pairwise distinct},\; \sum_{a = 1}^{r} |\alpha_a| \le d\bigr\}\bigr|.
   $$
   *Then $R_{\mathrm{off}}^{(r)}(k, d) \ge \frac{1}{r!} \sum_{j = 0}^{d} \max\!\left(0,\, \binom{r k}{j} - \binom{r}{2} \sum_{w = 0}^{\lfloor j/2 \rfloor} \binom{k}{w} \binom{(r - 2)k}{j - 2w}\right)$, and whenever $R_{\mathrm{off}}^{(r)}(k, d) > (k + 1) n$, there exists an $r$-uniform degree-$d$ symmetric polynomial hypergraph on $\mathbb{F}_2^n$ with no homogeneous $k$-dimensional affine subspace (i.e., $k_{\mathrm{aff}}^{(r)}(n, d) \le k - 1$).*
3. *(Exact phase curve and universal $1/r$ scaling.)* *For every $\alpha > 0$,*
   $$
   \lim_{n \to \infty} \frac{k_{\mathrm{aff}}^{(r)}\bigl(n,\, \lfloor \alpha \log_2 n \rfloor\bigr)}{\log_2 n} \;=\; \beta_r(\alpha) \;=\; \frac{2}{r}\,\beta(\alpha),
   $$
   *where $\beta_r(\alpha) \in [1/r, \infty)$ is the unique solution to $r \beta H_2(\alpha / (r\beta)) = 1$ for $\alpha \in (0, 1/2]$, and $\beta_r(\alpha) = 1/r$ for $\alpha > 1/2$.*

*Proof.*
1. Replace each defining polynomial $f_\ell$ by $g_\ell := f_\ell - f_\ell(u_0, \dots, u_0)$ and induct on $k$ maintaining $g_\ell|_{U_k^r} \equiv 0$ on $U_k = u_0 + W_k$. To extend to $U_{k+1} = U_k \cup (y + W_k)$, every $r$-tuple in $U_{k+1}^r$ has some number $m \in \{0, 1, \dots, r\}$ of arguments in $y + W_k$ and $r - m$ arguments in $U_k$. The $m = 0$ block already vanishes; by full $S_r$-symmetry of $g_\ell$, for each $m \in \{1, \dots, r\}$ all $\binom{r}{m}$ placements of the $m$ arguments in $y + W_k$ impose the exact same condition:
   $$
   g_\ell\bigl(y + u_1, \dots, y + u_m,\, u_0 + u_{m+1}, \dots, u_0 + u_r\bigr) \;=\; 0 \qquad \forall u_1, \dots, u_r \in W_k.
   $$
   By Möbius inversion on $(2^{[k]})^r$, this holds iff $(D_{S_1, \dots, S_r} g_\ell)(y, \dots, y, u_0, \dots, u_0) = 0$ for all $S_1, \dots, S_r \subseteq [k]$. Since $\deg(D_{S_1, \dots, S_r} g_\ell) \le d - \sum_{a=1}^r |S_a|$, terms with $\sum |S_a| > d$ vanish identically and terms with $\sum |S_a| = d$ are constants equal to their value $0$ at $y = u_0$. For each $m \in \{1, \dots, r\}$ and each $j \in \{0, \dots, d - 1\}$, there are $\binom{rk}{j}$ tuples $(S_1, \dots, S_r)$ with $\sum |S_a| = j$, each contributing degree at most $d - j$. Multiplying the indicators $(1 - D_{S_1, \dots, S_r} g_\ell)$ across all $m \in [r]$ and $\ell \in [s]$ gives a polynomial $P(y)$ with $P(u_0) = 1$ and $\deg(P) \le s r \sum_{j=0}^{d-1}(d - j)\binom{rk}{j}$. By Lemma 2.2, $k + \deg(P) < n$ guarantees $y \in \mathbb{F}_2^n \setminus U_k$ with $P(y) = 1$.

2. For each unordered $r$-tuple $\{\alpha_1, \dots, \alpha_r\}$ of pairwise distinct subsets of $[k]$ with $\sum |\alpha_a| \le d$, define
   $$
   p_{\{\alpha_1, \dots, \alpha_r\}}(x^{(1)}, \dots, x^{(r)}) \;:=\; \sum_{\pi \in S_r} \prod_{a = 1}^{r} (x^{(a)})^{\alpha_{\pi(a)}} \;\in\; \mathcal{P}_{k, d}^{\mathrm{sym}, (r)}.
   $$
   Whenever $x^{(b)} = x^{(c)}$ for some $b \ne c$, pairing each $\pi \in S_r$ with $\pi \circ (b\ c)$ cancels every pair in $\mathbb{F}_2$, so $p_{\{\alpha_1, \dots, \alpha_r\}}$ vanishes identically on every degenerate $r$-tuple. Hence any linear dependence on $\binom{\mathbb{F}_2^k}{r}$ holds on all of $(\mathbb{F}_2^k)^r$, forcing all coefficients to vanish because distinct $S_r$-orbits of ordered $r$-tuples $(\alpha_1, \dots, \alpha_r)$ with pairwise distinct entries use disjoint multilinear monomials. The explicit lower bound on $R_{\mathrm{off}}^{(r)}(k, d)$ follows by counting all ordered $r$-tuples of total weight $j$ ($\binom{rk}{j}$), subtracting the union bound over the $\binom{r}{2}$ pairs $a < b$ with $\alpha_a = \alpha_b$ of weight $w$ ($\sum_{w=0}^{\lfloor j/2 \rfloor} \binom{k}{w}\binom{(r-2)k}{j-2w}$), and dividing by $r!$. The union bound over all $< 2^{(k+1)n - 1}$ affine $k$-flats then proceeds verbatim as in Theorem 2(1).

3. The asymptotic analysis mirrors Theorem 2(2) with $rk$ in place of $2k$. For the collision subtraction at $d = \lfloor \alpha \log_2 n \rfloor$ and $k = \lceil (\beta_r(\alpha) + \varepsilon) \log_2 n \rceil$ with $d \le rk / 2$: for every $0 \le w \le \lfloor d / 2 \rfloor$, setting $p = d / (rk) \le 1/2$, we bound
   $$
   \binom{k}{w}\binom{(r-2)k}{d - 2w} p^d (1-p)^{rk - d}
   \;=\; \binom{k}{w} p^{2w} (1-p)^{2k - 2w} \cdot \binom{(r-2)k}{d - 2w} p^{d - 2w} (1-p)^{(r-2)k - (d - 2w)}.
   $$
   Summing over $w$: the second factor is at most $1$ (a term of $(p + (1-p))^{(r-2)k} = 1$), while summing the first factor over $w = 0, \dots, k$ gives $(p^2 + (1 - p)^2)^k = (1 - 2p(1-p))^k$. Hence
   $$
   \sum_{w = 0}^{\lfloor d/2 \rfloor} \binom{k}{w} \binom{(r-2)k}{d - 2w} \;\le\; \bigl(1 - 2p(1 - p)\bigr)^k \cdot 2^{\,rk H_2(p)}.
   $$
   Because $p = d / (rk) \to \alpha / (r(\beta_r(\alpha) + \varepsilon)) > 0$, we have $(1 - 2p(1-p))^k = 2^{-\Omega(k)} \ll 1/(rk + 1)$, so the collision term is exponentially smaller than $\binom{rk}{d} \ge \frac{1}{rk + 1} 2^{rk H_2(p)}$. For $\alpha > 1/2$, choosing $\varepsilon \in (0, (2\alpha - 1)/r)$ gives $rk / 2 \approx (\frac{1}{2} + \frac{r\varepsilon}{2})\log_2 n < \alpha \log_2 n$, so $d \ge rk/2$ for all large $n$; thus the $j \le \lfloor rk/2 \rfloor$ sum gives $R_{\mathrm{off}}^{(r)}(k, d) \ge \frac{1}{2 \cdot r!} 2^{rk} - O_r(2^{(r-1)k}) = \Omega_r(n^{1 + r\varepsilon}) > (k + 1) n$. For the lower bound when $\alpha \ge 1/2$, taking $k = \lfloor (1/r - \varepsilon)\log_2 n \rfloor$ gives $r \sum_{j=0}^{d-1}(d-j)\binom{rk}{j} \le r d \cdot 2^{rk} = O_r((\log n) n^{1 - r\varepsilon}) = o(n)$. Together with Part 1, this yields $\lim_{n \to \infty} k_{\mathrm{aff}}^{(r)}(n, \lfloor \alpha \log_2 n \rfloor)/\log_2 n = \beta_r(\alpha) = \frac{2}{r}\beta(\alpha)$. $\square$

---

## 7. Verification, Scope, and Honest Limits

### 7.1 What Is Proved by Hand vs. Checked Computationally

- **Proved entirely by hand (zero computational dependencies):** Lemmas 2.2, 2.3, 2.4, 3.1, 4.1, 5.1, 5.2, 5.3, 5.4, Theorems 1–4, and Corollary 1.1.
- **Independent computational verification (`verify_all.py` and `verify_independent.py`):** Two independently implemented pure Python 3 (standard library only, zero `assert`) scripts verify:
  1. Exhaustive verification of the Down-Set Truncation Inequality (Lemma 5.3) across all $167$ nonempty down-sets in $\{0, 1\}^4$ (and all $20$ in $\{0, 1\}^3$) plus explicit Gröbner footprint equality $\dim_{\mathbb{F}_2} V_d(S) = |\Delta(S)_{\le d}|$ on structured and random subsets of $\mathbb{F}_2^n$;
  2. Exact $\mathbb{F}_2$-rank checks of $R_{\mathrm{off}}(k, d)$ ($k = 1, \dots, 4$, all $d$), $R_{\mathrm{off}}^{(3)}(k, d)$ ($k = 2, 3$, all $d$), and Lemma 5.4 ($\operatorname{rank}(\Phi_S) \ge \binom{\dim V_d(S)}{2}$);
  3. Direct finite-field tests of Theorem 1 (greedy homogeneous affine subspaces and indicator-polynomial degree bounds over both $\mathbb{F}_2^n$ and $\mathbb{F}_3^n$), Lemma 2.3 (diagonal halving & linear redundancy), Lemma 2.4 (double hockey-stick), Theorem 3(1) all-$n$ inequality ($n = 1, \dots, 1000$), and high-precision computation of $c_0$, $\beta(\alpha)$, and $\theta(\alpha)$;
  4. Explicit **negative controls** that must fail for the exact predicted mathematical reasons (non-symmetric polynomials violating Lemma 2.3(1), non-down-sets violating Lemma 5.3, diagonal-included sets creating off-diagonal dependencies, and degree $d - 1$ failing the Theorem 3(1) union-bound inequality).

### 7.2 Honest Limits and Open Questions

1. **Erdős Problem #78 remains open.** Theorem 3 proves *existence* (probabilistically) of optimal symmetric polynomial Ramsey graphs of degree $\log_2 \log_2 N + O_\varepsilon(\sqrt{\log \log N})$, not an explicit deterministic construction. Derandomizing Theorem 3 at degree $O(\log n)$ (for example, explicitly specifying a degree-$(\log_2 n + O(1))$ symmetric polynomial on $\mathbb{F}_2^n$ with $\operatorname{hom}(G_f) = O(n)$) would solve Erdős Problem #78.
2. **Constant gap for general subsets vs. affine subspaces.** Theorem 2 pins down the *exact* critical constant $2 c_0 \approx 0.2200557$ for homogeneous *affine subspaces* of size $\Theta(\log N)$, whereas Theorem 3 proves $\operatorname{hom}(G_f) \le (2 + \varepsilon)\log_2 N$ for *all* subsets at degree $\alpha = 1$. Determining the exact infimum $\alpha^* \in [2 c_0, 1]$ of degree coefficients $\alpha$ for which there exist symmetric polynomials of degree $\alpha \log_2 n$ on $\mathbb{F}_2^n$ with $\operatorname{hom}(G_f) = O(n)$ remains open.
3. **General-subset constant-degree tightness.** For constant $d \ge 2$, Theorem 2(3c) shows $k_{\mathrm{aff}}(n, d) = \Theta(d \cdot n^{1/(d-1)})$ is sharp for homogeneous affine subspaces; whether a random symmetric degree-$d$ polynomial graph on $\mathbb{F}_2^n$ also satisfies $\operatorname{hom}(G_f) \le 2^{O_d(n^{1/(d-1)})}$ (for arbitrary non-subspace cliques/independent sets) is not resolved here.

---

## References

- **[CT14]** G. Cohen and A. Tal, *Two Structural Results for Low Degree Polynomials and Applications*, `arXiv:1404.0654v1` (2014). (Opened and audited directly; also references DeMillo–Lipton 1978, Schwartz 1980, Zippel 1979, Razborov 1988, and Savický 1995.)
- **[FC78]** Formal Conjectures, `FormalConjectures/ErdosProblems/78.lean` (Google DeepMind, Apache-2.0). (Opened directly; cites Erdős 1947, Cohen `arXiv:1506.04428`, and Li `arXiv:2303.06802`.)
- **[EPAD78]** Erdős Problem a Day, `erdosproblemaday.com/problem/78`, `erdosproblemaday.com/report/78`, and reviewed community submissions `rujces`, `kxljtn`, and `24wkmp`. (Opened directly.)
