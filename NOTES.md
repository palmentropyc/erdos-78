# Research Notes — Erdős Problem #78 (Wave 3C Lane 4)

## 1. Candidate Triage (#713, #593, #77, #78)

Live triage performed on 2026-12-30 across all four prize candidates:
- **#713 ($500):** `ops/mm.py 713` shows `open for partials | counted partials: 2 | set aside: 1`, `ops/status.py 713` shows `claims 2: 2026_12_10_gpt_6_2_astra, 2026_12_15_kang_wang_zhao`. Reading submission `33v6sg` (`ops/rev.py 33v6sg`) revealed that BOTH parts (i) and (ii) of #713 are already completely refuted in Lean (GPT-6.2 Astra / Epoch AI for (i); Kang–Wang–Zhao `arXiv:2612.24129v1` and Hexagon `2612.04865v1` for (ii)) and `33v6sg` was marked VERIFIED on 2026-12-27. Two partials (`9bm5rd`, `p9cj6r`) also exist. High risk of being closed or set aside as tweaking an answered problem.
- **#593 ($500):** `ops/status.py 593` shows `status: solved | claim: answered` (Eric Li `arXiv:2606.24882`, Samuil Petkov Lean formalization), and `88u3mx` was marked VERIFIED on 2026-12-24 as settling it; `7clsi5` counted obligatory triple systems for $n \le 11$. Same answered-problem risk.
- **#77 ($250):** Genuinely open (`status: open`, `counted partials: 2`). Has significant recent activity: `1337isnot1337/solved-conjectures` (`results/erdos-77-ramsey-limit`, cochromatic / Erdős #627 comparison), Toru Tanaka (Hexagon `2612.02856`, $3.115^k$ bound), Sonny (Zenodo `25733886`, $3.77^k$ bootstrap), and submissions `2t1bpz`, `a3l8bb` (restricted random models) and `zwqesd` (Lean formalization of classical bounds).
- **#78 ($100):** Genuinely open (`status: open`, `open for partials | counted partials: 3 | set aside: 0`, prize problem -> 3 pts for first partial). Existing submissions are all very narrow: `rujces` (finite shift-tag table), `24wkmp` (obstruction to a specific shift-tag test in Rosales's notes), and `kxljtn` (exact $(\omega, \alpha)$ of six small graphs up to order 197), plus `erdosproblemaday.com/report/78` ($\omega(P_{1669}) = \alpha(P_{1669}) = 13$). Selected **#78** as the cleanest, highest-impact genuinely open target.

## 2. Prior-Art Audit Log

### Pre-thinking searches (all logged verbatim)
1. `python3 ops/mm.py 78`: `78 | open for partials | counted partials: 3 | set aside: 0`.
2. `python3 ops/status.py 78`: `78 | status: open | claim: none | updated 2026-10-08 | claims 0`.
3. `python3 -I ops/rev.py` on `24wkmp`, `kxljtn`, `rujces`: read all three reviews in full; none touches algebraic polynomial graphs on $\mathbb{F}_q^n$ or logarithmic degree phase transitions.
4. `curl https://erdosproblemaday.com/problem/78` and `/report/78` and `FormalConjectures/ErdosProblems/78.lean`: verified exact formal statement and known variants (Cohen 2015, Li 2023).
5. `python3 ops/ghtree.py 78`: matched `MATH-PROGRAMME`, `plasma-ai/erdos`, `Mandrilsquad1441/erdos-resultados` (unrelated data files), `lefttosolve2/open-math-agents` (reductions/proofs of subgoals), `rjwalters/lean-genius`. No polynomial degree phase-transition theorem.
6. `sh ops/ghprior.sh 78`: matched `davidbp87-droid/erdos-78-cyclotomic-census-q241` (exact census $q \le 241$), `Iro007/erdos-problem-78` (shift-tag study `rujces`), `vibemathing/problem-um-ep-78-...`. Checked branches of `Iro007/erdos-problem-78` and `davidbp87-droid/erdos-78-cyclotomic-census-q241` via `gh api`: both have only `main`.
7. `python3 -I ops/prior.py "Erdos Problem 78" "explicit Ramsey"`: DataCite returned 49 + 715 hits (none on polynomial degree phase transition over $\mathbb{F}_q^n$; OpenAlex returned HTTP 429).
8. `python3 -I ops/hexagrep.py "Ramsey" "explicit"` and `ops/hexagrep.py "polynomial.*Ramsey|Ramsey.*polynomial" "affine subspace"`: 0 matches for the combined query; Ramsey hits in Hexagon were on book Ramsey, Sidon-Ramsey, spectral bounds for rational Ramsey exponents (`2612.07457`), and Ramsey multiplicity.
9. `grep -i -E "polynomial.*ramsey|ramsey.*polynomial|explicit.*ramsey|affine subspace" ops/nistal.txt`: 0 matches.
10. Direct literature audit of Cohen–Tal (`arXiv:1404.0654`, downloaded via `ops/axget.py` and read pages 1–17 and 26–31): verified that Cohen–Tal prove ONLY the univariate affine-disperser theorem ($k_q(n, d) = \Theta(d \cdot n^{1/(d-1)})$) and depth-3 XOR-AND-XOR optimal affine extractors (Appendix A, citing Razborov 1988 and Savický 1995). They do NOT consider bivariate symmetric polynomials, graph homogeneity numbers, off-diagonal symmetric ranks, or the $2\beta H_2(\alpha/(2\beta)) = 1$ phase transition.

### Post-result searches (with exact object names and authors)
1. `python3 -I ops/dcs.py 'descriptions.description:"polynomial Ramsey"' 'descriptions.description:"homogeneous affine"' 'creators.name:Cohen AND titles.title:Ramsey'`: 1 + 66 + 2 hits; only relevant hit is Gil Cohen `arXiv:1506.04428` (two-source dispersers). Zero collisions.
2. `sh ops/ghname.sh "polynomial Ramsey" "affine Ramsey" "Cohen Tal" "symmetric polynomial"`: returned proof-complexity, vertex-minor, three-color Ramsey, and unrelated algebraic repos. Zero collisions.
3. `sh ops/ghname.sh "Sudakov Tomon" "algebraic Ramsey" "Savicky Ramsey" "Razborov Ramsey"`: returned Euclidean Ramsey, flag-algebra, and Hindman repos; zero hits for `Sudakov Tomon`, `Savicky Ramsey`, `Razborov Ramsey`. Zero collisions.
4. `gh api -X GET search/issues -f q='polynomial Ramsey'` and `q='repo:1337isnot1337/solved-conjectures 78'`: zero collisions.
5. Independent referee search additionally surfaced open GitHub PR `derekblair/math-proofs#299` (2026-12-04, `research/erdos78-diagonal-degree-barrier/PROOF.md`), which proved for $q=2, s=1$ a Chevalley–Warning affine bound with budget $D_d(t)=\sum_{j=0}^{d-1}(d-j)\binom{2t}{j}(2+\mathbf{1}_{j\le d-2})$, the $(2c_0-\varepsilon)\log_2\log_2 N$ barrier against $O(\log N)$, and a fixed-$d$ affine upper bound $O_d(n^{1/(d-1)})$. Explicitly credited in `PROOF.md`, `body.md`, and `README.md`; our novel contributions beyond PR #299 are the binary budget halving & uniform $(s,d,\mathbb{F}_q)$ Theorem 1, the full two-sided $\beta(\alpha)$ curve / polylog threshold / uniform-in-$d$ sharpness (Theorem 2), general-subset existence down to $(2+\varepsilon)\log_2 N$ (Theorem 3), and $r$-uniform hypergraphs (Theorem 4).

## 3. Mathematical Development, Dead Ends, and Caught Bugs

1. **Initial approach considered:** Low $\mathbb{F}_2$-rank graphs. Discarded because alternating matrices over $\mathbb{F}_2$ have canonical symplectic form (Kotlov–Lovász 1996), making $\operatorname{rank}_{\mathbb{F}_2}(A)$ too well-known.
2. **Shift to symmetric degree-$d$ polynomial graphs over $\mathbb{F}_q^n$:**
   - First attempted Chevalley–Warning on homogeneous components; switched to the cleaner indicator-polynomial + DeMillo–Lipton–Schwartz–Zippel framework (generalizing Cohen–Tal's univariate method to bivariate symmetric polynomials and $r$-uniform hypergraphs).
   - Discovered TWO binary-specific sharpenings (Lemma 2.3): (i) diagonal degree halving $\deg_y(h(y, y)) \le \lfloor D/2 \rfloor$ for symmetric $h$ over $\mathbb{F}_2$, and (ii) affine-linear redundancy $g_{S,T}^{(2)} = g_{S,T}^{(1)} + g_{T,S}^{(1)}$ at $|S|+|T| = d - 1$, which eliminates the entire leading Block-2 layer and tightens $d = 2$ from $4k + 3$ to $3k + 3$ (verified tight on random quadratic forms on $\mathbb{F}_2^7$ and $\mathbb{F}_2^{10}$!).
3. **Matching upper bound for general cliques/independent sets (Theorem 3):**
   - Initially tried bounding subsets $S$ with small $\dim V_d(S)$ via degree-$d$ closure $\mathrm{cl}_d(B)$, which gave an unwanted $2^{nm}$ factor when $m \ll n$.
   - Pivoted to exact graded-lex Gröbner footprint + Lovász's Kruskal–Katona shadow theorem + our 6-line Down-Set Truncation Inequality $|\Delta_{\le d}| \ge k - \sum_{j=d+1}^{\lceil \log_2 k \rceil} \binom{\lceil \log_2 k \rceil}{j}$ + alternating-product off-diagonal rank $\ge \binom{m}{2}$. This directly achieves $\operatorname{hom}(G_f) < 16 \log_2 N$ for all $n \ge 1$ at degree $\le \lfloor \log_2 n \rfloor + 5$, and matches Erdős's 1947 constant $(2 + \varepsilon)\log_2 N$ at degree $\log_2 n + O_\varepsilon(\sqrt{\log n})$, without needing linear injectors or any $\log\log n$ overhead.
4. **Bugs caught and fixed during self-audit and verification:**
   - **Caught in Theorem 2(3c):** A naive bound $\binom{k}{m}/\binom{2k}{d} \le (d^2/k)^{d/2}$ fails when $d > 2048$ (even with $k \ge 2048 d$). Fixed by pairing the first $m = \lfloor d/2 \rfloor$ factors directly ($\frac{2k-i}{k-i} \ge 2$) and bounding the remaining $d - m$ factors by $\frac{2k-d}{d}$, giving $\binom{2k}{d}/\binom{k}{m} \ge 2^m ((2k-d)/d)^{d-m} \ge 4096^{3/2} > 2$ unconditionally for all $d \ge 3$.
   - **Caught in Theorem 2(1):** Added explicit handling of the trivial boundary $k > n$ (where $\mathbb{F}_2^n$ has no $k$-flats).
   - **Caught by `verify_all.py` in Theorem 4(3):** Initially wrote the freezing boundary for $r$-uniform hypergraphs as $\alpha = r/2$ instead of $\alpha = 1/2$. `verify_all.py` immediately flagged `r*beta*H2(alpha/(r*beta)) = 0` at $r = 3, \alpha = 3/2$. Re-solving $r\beta H_2(\alpha/(r\beta)) = 1$ with $\alpha/(r\beta) = 1/2$ gave $r\beta = 1 \implies \beta = 1/r$ and $\alpha = 1/2$ (independent of $r$!), revealing the clean universal scaling law $\beta_r(\alpha) = \frac{2}{r}\beta(\alpha)$.
   - **Caught by `verify_all.py` in Negative Control 4:** At $n = 1000$, $r = 13$ is odd so $d - 1 = 6$ still keeps $m = 2^{12} = k/2$; switched Negative Control 4 to the tight even-$r$ boundary $n = 2047$ ($r = 14, k = 16384$), where $d = 7$ passes and $d - 1 = 6$ cleanly fails ($20{,}966{,}050 < 33{,}538{,}049$).

## 4. Verification Summary

- `verify_all.py`: primary pure-stdlib verifier (bitmask GF(2) basis, Mobius ANF degree, recursive down-set generator, greedy subspace search, 4 negative controls + positive controls).
- `verify_independent.py`: independently coded pure-stdlib verifier (explicit 0–1 matrix Gaussian elimination, antichain down-set enumeration, Lovász Kruskal–Katona + Frankl left-shifting test, truth-table verification on $\mathbb{F}_2^7$, exact `Fraction` Hoeffding/margin checks, 2 negative controls + positive controls).
- `sh run_all.sh`: passes completely in ~0.5 s under bare `python3`, zero `assert` statements, exit code 0.
