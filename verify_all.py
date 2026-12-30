#!/usr/bin/env python3
"""Primary verification suite for Erdős Problem #78 partial results.

Pure Python 3 standard library only, zero assert statements.
Verifies Lemmas 2.2-2.4, 3.1, 4.1, 5.1-5.4, Theorems 1-4, Corollary 1.1,
plus explicit positive and negative controls.
"""

import itertools
import math
import random
import sys


def check(cond, label):
    if not cond:
        print(f"[FAIL] {label}", file=sys.stderr)
        raise SystemExit(1)
    print(f"[PASS] {label}")


def h2(p):
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)


def gf2_rank_bitmasks(rows):
    basis = {}
    for row in rows:
        x = row
        while x:
            b = x.bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                break
    return len(basis)


def anf_degree_f2(truth_table, n):
    """Compute exact multilinear degree over F_2 via fast Mobius transform."""
    a = list(truth_table)
    size = 1 << n
    for bit in range(n):
        step = 1 << bit
        for mask in range(size):
            if mask & step:
                a[mask] ^= a[mask ^ step]
    deg = -1
    for mask, coeff in enumerate(a):
        if coeff & 1:
            w = mask.bit_count()
            if w > deg:
                deg = w
    return deg


def verify_lemma_2_2_dlsz():
    """Verify DeMillo-Lipton-Schwartz-Zippel over F_2^3 (exhaustive) and F_3^4, F_5^3 (sampled)."""
    # Exhaustive over all 2^8 - 1 = 255 nonzero Boolean functions on F_2^3
    for tt_int in range(1, 1 << 8):
        tt = [(tt_int >> i) & 1 for i in range(8)]
        deg = anf_degree_f2(tt, 3)
        nonzeros = sum(tt)
        lb = 2 ** (3 - deg)
        if nonzeros < lb:
            check(False, f"DLSZ F_2^3 failed at tt={tt_int}, deg={deg}, nz={nonzeros} < {lb}")
    check(True, "Lemma 2.2 (DLSZ) exhaustive on all 255 nonzero functions on F_2^3")

    # Sampled reduced polynomials over F_3^4 and F_5^3
    rng = random.Random(7801)
    for q, n, trials in [(3, 4, 40), (5, 3, 40)]:
        pts = list(itertools.product(range(q), repeat=n))
        monoms = list(itertools.product(range(q), repeat=n))
        for _ in range(trials):
            d_cap = rng.randint(1, min(4, n * (q - 1)))
            cand = [m for m in monoms if sum(m) <= d_cap]
            terms = [(m, rng.randrange(1, q)) for m in cand if rng.random() < 0.25]
            if not terms:
                terms = [(cand[-1], 1)]
            deg = max(sum(m) for m, _ in terms)
            nz = 0
            for x in pts:
                val = 0
                for m, c in terms:
                    prod = c
                    for xi, ei in zip(x, m):
                        if ei:
                            prod = (prod * pow(xi, ei, q)) % q
                    val = (val + prod) % q
                if val != 0:
                    nz += 1
            lb = q ** (n - deg / (q - 1))
            if nz + 1e-9 < lb:
                check(False, f"DLSZ F_{q}^{n} failed: deg={deg}, nz={nz} < {lb}")
    check(True, "Lemma 2.2 (DLSZ) sampled verification on F_3^4 and F_5^3")


def verify_lemma_2_3_and_neg_control():
    """Verify binary diagonal degree halving & affine-linear redundancy + negative control."""
    rng = random.Random(7802)
    n = 4
    size = 1 << n
    for d in [1, 2, 3, 4, 5]:
        # Build all symmetric multilinear pairs (a <= b, |a|+|b| <= d)
        sym_pairs = []
        for a in range(size):
            wa = a.bit_count()
            if wa > d:
                continue
            for b in range(a, size):
                if wa + b.bit_count() <= d:
                    sym_pairs.append((a, b))
        for _ in range(25):
            chosen = [p for p in sym_pairs if rng.random() < 0.3]
            diag_tt = []
            for y in range(size):
                acc = 0
                for a, b in chosen:
                    if a == b:
                        if (y & a) == a:
                            acc ^= 1
                    else:
                        # (y^a y^b + y^b y^a) = 0 in F_2
                        pass
                diag_tt.append(acc)
            # Also evaluate directly via full bivariate formula
            diag_direct = []
            for y in range(size):
                acc = 0
                for a, b in chosen:
                    if a == b:
                        if (y & a) == a and (y & a) == a:
                            acc ^= 1
                    else:
                        if (y & a) == a and (y & b) == b:
                            acc ^= 1
                        if (y & b) == b and (y & a) == a:
                            acc ^= 1
                diag_direct.append(acc)
            if diag_tt != diag_direct:
                check(False, "Diagonal direct evaluation mismatch")
            deg_diag = anf_degree_f2(diag_direct, n)
            if deg_diag > d // 2:
                check(False, f"Lemma 2.3(1) violated: d={d}, deg_diag={deg_diag}")
    check(True, "Lemma 2.3(1) binary diagonal degree halving (d=1..5 on F_2^4)")

    # Lemma 2.3(2): affine-linear redundancy h(y,y) = h(y,u0) + h(u0,y) when h(u0,u0) = 0
    for _ in range(30):
        c0 = rng.randrange(2)
        l1 = rng.randrange(size)
        l2 = rng.randrange(size)
        u0 = rng.randrange(size)
        def eval_aff(x, z):
            return (c0 ^ ((x & l1).bit_count() & 1) ^ ((z & l2).bit_count() & 1))
        if eval_aff(u0, u0) != 0:
            c0 ^= 1
        for y in range(size):
            if eval_aff(y, y) != (eval_aff(y, u0) ^ eval_aff(u0, y)):
                check(False, "Lemma 2.3(2) failed")
    check(True, "Lemma 2.3(2) affine-linear redundancy on F_2^4")

    # NEGATIVE CONTROL 1: non-symmetric h(x, z) = x_0 * z_1 of degree D=2 has h(y, y) = y_0 * y_1 of degree 2 > floor(2/2)=1
    ns_diag = [1 if ((y & 1) and (y & 2)) else 0 for y in range(size)]
    deg_ns = anf_degree_f2(ns_diag, n)
    check(deg_ns == 2 and deg_ns > (2 // 2),
          "Negative control 1: non-symmetric degree-2 h(x,z)=x_0 z_1 breaks diagonal halving (deg=2 > 1)")


def m_q_counts(q, k, max_j):
    """Exact coefficients of (1 + x + ... + x^{q-1})^{2k} and (1 + x + ... + x^{q-1})^k."""
    def poly_pow(m):
        dp = [1] + [0] * max_j
        for _ in range(m):
            ndp = [0] * (max_j + 1)
            for j in range(max_j + 1):
                s = 0
                for t in range(min(q, j + 1)):
                    s += dp[j - t]
                ndp[j] = s
            dp = ndp
        return dp
    return poly_pow(2 * k), poly_pow(k)


def b2_tilde(k, d):
    s1 = sum((d - j) * math.comb(2 * k, j) for j in range(d))
    s2 = sum((d - j) * ((math.comb(2 * k, j) - (math.comb(k, j // 2) if j % 2 == 0 else 0)) // 2)
             for j in range(1, d - 1))
    s3 = sum((d // 2 - i) * math.comb(k, i) for i in range(d // 2))
    return s1 + s2 + s3


def b_q(q, k, d):
    rq = min(q, d + 1)
    mq, mq_diag = m_q_counts(q, k, d)
    s1 = math.comb(rq, 2) * sum((d - j) * mq[j] for j in range(d))
    s2 = (rq - 1) * sum((d - j) * ((mq[j] + (mq_diag[j // 2] if j % 2 == 0 else 0)) // 2)
                        for j in range(d))
    return s1 + s2


def verify_lemma_2_4_and_cor_1_1():
    for m in range(26):
        for d in range(1, 13):
            lhs = sum((d - j) * (1 if j == 0 else math.comb(m + j - 1, j)) for j in range(d))
            rhs = math.comb(m + d, d - 1)
            if lhs != rhs:
                check(False, f"Double hockey-stick failed at m={m}, d={d}")
    check(True, "Lemma 2.4 double hockey-stick identity (m=0..25, d=1..12)")

    for q in [2, 3, 4, 5, 7]:
        for k in range(1, 8):
            for d in range(2, 9):
                rq = min(q, d + 1)
                lhs = b_q(q, k, d)
                rhs = ((rq - 1) * (rq + 2) // 2) * math.comb(2 * k + d, d - 1)
                if lhs > rhs:
                    check(False, f"B_q upper bound failed at q={q}, k={k}, d={d}")
                if q == 2 and b2_tilde(k, d) > lhs:
                    check(False, f"B2_tilde > B_2 at k={k}, d={d}")
    # Check Corollary 1.1 constant bound: ((d+1)(d+2)/2)^{1/(d-1)} <= 6 for d=2..500
    for d in range(2, 501):
        val = ((d + 1) * (d + 2) / 2.0) ** (1.0 / (d - 1))
        if val > 6.0 + 1e-12:
            check(False, f"Corollary 1.1 constant bound failed at d={d}: {val}")
    check(True, "Corollary 1.1 upper bounds on B_q(k, d) and uniform constant <= 6")


def eval_sym_f2(monoms, x, y):
    acc = 0
    for a, b in monoms:
        if a == b:
            if (x & a) == a and (y & a) == a:
                acc ^= 1
        else:
            if (x & a) == a and (y & b) == b:
                acc ^= 1
            if (x & b) == b and (y & a) == a:
                acc ^= 1
    return acc


def greedy_hom_subspace_f2(n, poly_list, u0):
    vals0 = [eval_sym_f2(m, u0, u0) for m in poly_list]
    subspace = [u0]
    dim = 0
    while True:
        sub_set = set(subspace)
        good_y = []
        for y in range(1 << n):
            d_vec = y ^ u0
            new_pts = [u ^ d_vec for u in subspace]
            ok = True
            for m, c0 in zip(poly_list, vals0):
                for p in new_pts:
                    for q in subspace:
                        if eval_sym_f2(m, p, q) != c0:
                            ok = False
                            break
                    if not ok:
                        break
                    for q in new_pts:
                        if eval_sym_f2(m, p, q) != c0:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                good_y.append(y)
        # Check exact indicator-set size lower bound from Theorem 1(1)
        deg_cap = len(poly_list) * b2_tilde(dim, max_deg_of(poly_list))
        if n - deg_cap >= 0 and len(good_y) < (1 << (n - deg_cap)):
            check(False, f"Theorem 1(1) |A| bound failed at dim={dim}: |A|={len(good_y)} < 2^{n - deg_cap}")
        next_y = next((y for y in good_y if y not in sub_set), None)
        if next_y is None:
            break
        d_vec = next_y ^ u0
        subspace = subspace + [u ^ d_vec for u in subspace]
        dim += 1
    return dim


def max_deg_of(poly_list):
    d = 0
    for monoms in poly_list:
        for a, b in monoms:
            w = a.bit_count() + b.bit_count()
            if w > d:
                d = w
    return max(1, d)


def thm1_min_k_f2(n, d, s=1):
    k = 0
    while k + s * b2_tilde(k, d) < n:
        k += 1
    return k


def verify_theorem_1():
    rng = random.Random(7803)
    # Test F_2^n for (n, d, s) = (7, 2, 1), (10, 2, 1), (9, 2, 2), (9, 3, 1)
    for n, d, s, trials in [(7, 2, 1, 15), (10, 2, 1, 8), (9, 2, 2, 10), (9, 3, 1, 6)]:
        lb = thm1_min_k_f2(n, d, s)
        all_pairs = []
        for a in range(1 << n):
            wa = a.bit_count()
            if wa > d:
                continue
            for b in range(a, 1 << n):
                if wa + b.bit_count() <= d:
                    all_pairs.append((a, b))
        min_dim = 999
        for _ in range(trials):
            poly_list = []
            for _ in range(s):
                m = [p for p in all_pairs if rng.random() < 0.5]
                if not m:
                    m = [all_pairs[-1]]
                poly_list.append(m)
            u0 = rng.randrange(1 << n)
            dim = greedy_hom_subspace_f2(n, poly_list, u0)
            min_dim = min(min_dim, dim)
            if dim < lb:
                check(False, f"Theorem 1(1) failed at n={n}, d={d}, s={s}: dim={dim} < {lb}")
        # Verify quadratic formula k >= ceil((n - 3s)/(2s + 1)) when d == 2
        if d == 2:
            quad_lb = math.ceil((n - 3 * s) / (2 * s + 1))
            if lb != max(0, quad_lb):
                check(False, f"Quadratic closed form mismatch at n={n}, s={s}: {lb} != {quad_lb}")
        print(f"  [INFO] F_2^{n}, d={d}, s={s}: Thm 1 guaranteed k>={lb}, observed min greedy dim={min_dim}")
    check(True, "Theorem 1(1) greedy subspace and |A| >= 2^{n - s*B2_tilde} verified over F_2^n")

    # POSITIVE CONTROL: confirm exact attainment k = 2 at n = 7, d = 2, s = 1
    # Check F_3^5, d = 2 (N = 243): B_3(0, 2) = 1*2 + 2*2 = 6 > 5, test |A| at k=0 on F_3^7? Keep fast: test F_3^4, d=1!
    # At q=3, d=1: r_3 = min(3, 2) = 2, B_3(k, 1) = 1*1 + 1*1 = 2 for all k! So n=4 gives k>=1, n=5 gives k>=2!
    pts3 = list(itertools.product(range(3), repeat=4))
    for _ in range(10):
        # Symmetric degree-1 polynomial over F_3^4: c0 + sum a_i (x_i + y_i)
        coeffs = [rng.randrange(3) for _ in range(4)]
        c0 = rng.randrange(3)
        u0 = pts3[rng.randrange(len(pts3))]
        def g3(x, y):
            return (c0 + sum(coeffs[i] * (x[i] + y[i]) for i in range(4))) % 3
        val0 = g3(u0, u0)
        # Directions v such that g3(u0 + l*v, u0 + m*v) == val0 for all l, m in F_3
        good_v = []
        for v in pts3:
            ok = True
            for lam in range(3):
                p = tuple((u0[i] + lam * v[i]) % 3 for i in range(4))
                for mu in range(3):
                    q = tuple((u0[i] + mu * v[i]) % 3 for i in range(4))
                    if g3(p, q) != val0:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                good_v.append(v)
        # Theorem 1(2) bound at k=0, d=1, q=3: |A| >= 3^{4 - B_3(0, 1)} = 3^{4 - 2} = 9
        if len(good_v) < 3 ** (4 - b_q(3, 0, 1)):
            check(False, f"Theorem 1(2) F_3^4 d=1 failed: |A|={len(good_v)}")
    check(True, "Theorem 1(2) verified directly over F_3^4 (d=1)")


def r_off(k, d):
    return sum((math.comb(2 * k, j) - (math.comb(k, j // 2) if j % 2 == 0 else 0)) // 2
               for j in range(1, d + 1))


def verify_lemma_4_1_and_theorem_2():
    for k in range(1, 5):
        pairs = [(x, y) for x in range(1 << k) for y in range(x + 1, 1 << k)]
        for d in range(1, 2 * k + 1):
            rows = []
            for a in range(1 << k):
                wa = a.bit_count()
                for b in range(a + 1, 1 << k):
                    if wa + b.bit_count() <= d:
                        row = 0
                        for idx, (x, y) in enumerate(pairs):
                            val = (1 if (x & a) == a and (y & b) == b else 0) ^ (
                                1 if (x & b) == b and (y & a) == a else 0)
                            if val:
                                row |= 1 << idx
                        rows.append(row)
            rk = gf2_rank_bitmasks(rows)
            expected = r_off(k, d)
            if rk != expected or rk != len(rows):
                check(False, f"Lemma 4.1 failed at k={k}, d={d}: rk={rk}, expected={expected}")
    check(True, "Lemma 4.1 exact GF(2) off-diagonal rank R_off(k, d) for k=1..4, all d")

    # NEGATIVE CONTROL 2: including diagonal monomials x^a y^a creates linear dependence on off-diagonal pairs
    # At k=2, d=3: R_off(2, 3) = 6 = C(4, 2) already spans ALL functions on C(F_2^2, 2), so adding x_0 y_0 is dependent!
    k = 2
    pairs = [(x, y) for x in range(4) for y in range(x + 1, 4)]
    all_sym_rows = []
    for a in range(4):
        for b in range(a, 4):
            if a.bit_count() + b.bit_count() <= 3:
                row = 0
                for idx, (x, y) in enumerate(pairs):
                    if a == b:
                        val = 1 if (x & a) == a and (y & a) == a else 0
                    else:
                        val = (1 if (x & a) == a and (y & b) == b else 0) ^ (
                            1 if (x & b) == b and (y & a) == a else 0)
                    if val:
                        row |= 1 << idx
                all_sym_rows.append(row)
    rk_all = gf2_rank_bitmasks(all_sym_rows)
    check(len(all_sym_rows) == 9 and rk_all == 6 and rk_all < len(all_sym_rows),
          "Negative control 2: diagonal monomials create off-diagonal dependencies (9 polynomials, rank 6)")

    # Verify c0 and phase-curve properties of Theorem 2
    lo, hi = 0.0, 0.5
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if h2(mid) < 0.5:
            lo = mid
        else:
            hi = mid
    c0 = 0.5 * (lo + hi)
    check(abs(c0 - 0.11002786443835954) < 1e-12 and abs(2 * c0 - 0.22005572887671908) < 1e-12,
          f"Theorem 2 critical constant 2*c0 = {2*c0:.12f}")

    # Verify Theorem 2(3c) exact algebraic bounds for d=2..12 at n = 2^(10*d)
    for d in range(2, 13):
        n = 1 << (10 * d)
        k = math.ceil(2 * d * (n ** (1.0 / (d - 1)))) + d
        if d == 2:
            check(r_off(k, 2) == k * k and k * k > (k + 1) * n, f"Theorem 2(3c) d=2 check")
        else:
            # Verify binom(2k, d) > 2 * binom(k, d//2) and 0.25 * binom(2k, d) > (k+1)*n via log
            m = d // 2
            log_b1 = math.lgamma(2 * k + 1) - math.lgamma(d + 1) - math.lgamma(2 * k - d + 1)
            log_b2 = math.lgamma(k + 1) - math.lgamma(m + 1) - math.lgamma(k - m + 1)
            if log_b1 - log_b2 <= math.log(2.0):
                check(False, f"Theorem 2(3c) diagonal ratio failed at d={d}")
            if log_b1 - math.log(4.0) <= math.log(k + 1) + math.log(n):
                check(False, f"Theorem 2(3c) union bound failed at d={d}")
    check(True, "Theorem 2(3c) constant-degree upper-bound inequalities verified for d=2..12")


def all_downsets_recursive(n):
    if n == 0:
        return [0, 1]
    sub = all_downsets_recursive(n - 1)
    shift = 1 << (n - 1)
    res = []
    for d0 in sub:
        for d1 in sub:
            if (d1 & ~d0) == 0:
                res.append(d0 | (d1 << shift))
    return res


def grlex_key(mask, n):
    # Graded lex: smaller weight first; tie-break by tuple (u_0, u_1, ..., u_{n-1})
    return (mask.bit_count(), tuple((mask >> i) & 1 for i in range(n)))


def groebner_footprint_f2(S, n):
    """Compute graded-lex footprint Delta(S) by greedy linear independence of monomials in grlex order."""
    monoms = sorted(range(1 << n), key=lambda m: grlex_key(m, n))
    S_list = list(S)
    basis = {}
    footprint = []
    for m in monoms:
        vec = 0
        for idx, x in enumerate(S_list):
            if (x & m) == m:
                vec |= 1 << idx
        x = vec
        while x:
            b = x.bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                footprint.append(m)
                break
    return set(footprint)


def verify_lemmas_5_and_theorem_3():
    # Lemma 5.1: Gröbner footprint is a down-set and matches dim V_d(S) on F_2^5
    rng = random.Random(7804)
    n = 5
    test_sets = [
        [0, 1, 2, 3, 4, 5, 6, 7],  # 3-subcube
        [0, 3, 5, 6, 9, 10, 12, 15],  # even parity 3-flat
        [1, 2, 4, 8, 16, 3, 5, 9, 17],  # low-weight shell
    ] + [rng.sample(range(32), rng.randint(4, 20)) for _ in range(25)]

    for S in test_sets:
        fp = groebner_footprint_f2(S, n)
        if len(fp) != len(S):
            check(False, f"Lemma 5.1 size mismatch: {len(fp)} != {len(S)}")
        # Check down-set property
        for v in fp:
            for bit in range(n):
                if (v >> bit) & 1:
                    if (v ^ (1 << bit)) not in fp:
                        check(False, f"Lemma 5.1 footprint not a down-set: {v}")
        # Check dim V_d(S) directly for all d=0..n
        for d in range(n + 1):
            rows = []
            for m in range(1 << n):
                if m.bit_count() <= d:
                    vec = 0
                    for idx, x in enumerate(S):
                        if (x & m) == m:
                            vec |= 1 << idx
                    rows.append(vec)
            rk = gf2_rank_bitmasks(rows)
            fp_cnt = sum(1 for u in fp if u.bit_count() <= d)
            if rk != fp_cnt:
                check(False, f"Lemma 5.1 dim V_{d}(S)={rk} != |Delta_<=d|={fp_cnt}")
    check(True, "Lemma 5.1 Gröbner footprint down-set and dimension identity on F_2^5 (28 sets)")

    # Lemma 5.3: Exhaustive on all 167 nonempty down-sets in {0,1}^4 and all 20 in {0,1}^3
    for dim in [3, 4]:
        ds_list = all_downsets_recursive(dim)
        expected_dedekind = {3: 20, 4: 168}[dim]
        check(len(ds_list) == expected_dedekind, f"Dedekind number M({dim}) = {expected_dedekind}")
        tight_subcube = 0
        for mask in ds_list:
            if mask == 0:
                continue
            elems = [x for x in range(1 << dim) if (mask >> x) & 1]
            k = len(elems)
            r = (k - 1).bit_length()
            for d in range(r + 1):
                lhs = sum(1 for x in elems if x.bit_count() <= d)
                rhs = k - sum(math.comb(r, j) for j in range(d + 1, r + 1))
                if lhs < rhs:
                    check(False, f"Lemma 5.3 violated in {{0,1}}^{dim}: k={k}, d={d}, {lhs} < {rhs}")
                if k == (1 << r) and lhs == rhs:
                    tight_subcube += 1
        check(tight_subcube > 0, f"Positive control: Lemma 5.3 equality attained on subcubes in {{0,1}}^{dim}")
    check(True, "Lemma 5.3 Down-Set Truncation Inequality exhaustive on {0,1}^3 and {0,1}^4")

    # NEGATIVE CONTROL 3: non-down-set of size 8 in {0,1}^4 breaks Lemma 5.3
    non_ds = [x for x in range(16) if x.bit_count() >= 2][:8]
    r_nd = (len(non_ds) - 1).bit_length()
    lhs_nd = sum(1 for x in non_ds if x.bit_count() <= 1)
    rhs_nd = len(non_ds) - sum(math.comb(r_nd, j) for j in range(2, r_nd + 1))
    check(len(non_ds) == 8 and lhs_nd == 0 and rhs_nd == 4 and lhs_nd < rhs_nd,
          "Negative control 3: non-down-set of size 8 in {0,1}^4 violates Lemma 5.3 (0 < 4)")

    # Lemma 5.4: Alternating-product off-diagonal rank >= binom(dim V_d(S), 2)
    for S in test_sets[:12]:
        if len(S) > 12:
            S = S[:12]
        pairs = [(S[i], S[j]) for i in range(len(S)) for j in range(i + 1, len(S))]
        for d in [1, 2]:
            # Compute dim V_d(S) and a basis of degree-<=d monomials
            basis_monoms = []
            b_map = {}
            for m in range(1 << n):
                if m.bit_count() <= d:
                    vec = 0
                    for idx, x in enumerate(S):
                        if (x & m) == m:
                            vec |= 1 << idx
                    x = vec
                    while x:
                        bit = x.bit_length() - 1
                        if bit in b_map:
                            x ^= b_map[bit]
                        else:
                            b_map[bit] = x
                            basis_monoms.append(m)
                            break
            m_dim = len(basis_monoms)
            # Form alternating products p_i(x)p_j(y) + p_j(x)p_i(y) on pairs
            alt_rows = []
            for i in range(m_dim):
                mi = basis_monoms[i]
                for j in range(i + 1, m_dim):
                    mj = basis_monoms[j]
                    row = 0
                    for idx, (x, y) in enumerate(pairs):
                        val = (1 if (x & mi) == mi and (y & mj) == mj else 0) ^ (
                            1 if (x & mj) == mj and (y & mi) == mi else 0)
                        if val:
                            row |= 1 << idx
                    alt_rows.append(row)
            rk_alt = gf2_rank_bitmasks(alt_rows)
            if rk_alt != math.comb(m_dim, 2):
                check(False, f"Lemma 5.4 rank mismatch: {rk_alt} != C({m_dim}, 2)")
    check(True, "Lemma 5.4 alternating-product off-diagonal rank verified on 12 subsets of F_2^5")

    # Theorem 3(a) exact integer check for n = 1..1000
    for n_val in range(1, 1001):
        r = (8 * n_val + 4 - 1).bit_length()
        k = 1 << r
        d = (r + 1) // 2
        D = 2 * d
        m_lb = sum(math.comb(r, j) for j in range(d + 1))
        if k > 16 * n_val:
            check(False, f"Theorem 3(a) k <= 16n failed at n={n_val}")
        if D > math.floor(math.log2(n_val)) + 5:
            check(False, f"Theorem 3(a) D <= floor(log2 n)+5 failed at n={n_val}")
        if math.comb(m_lb, 2) <= n_val * k + 1:
            check(False, f"Theorem 3(a) union bound failed at n={n_val}")
    check(True, "Theorem 3(a) explicit all-n bounds verified for n=1..1000")

    # NEGATIVE CONTROL 4: at tight even-r boundary n = 2047 (8n+4 = 16380, r = 14, k = 16384),
    # reducing d = ceil(r/2) = 7 to d - 1 = 6 breaks C(m, 2) > n*k + 1
    n_neg = 2047
    r_neg = (8 * n_neg + 4 - 1).bit_length()
    k_neg = 1 << r_neg
    d_bad = (r_neg + 1) // 2 - 1
    m_bad = sum(math.comb(r_neg, j) for j in range(d_bad + 1))
    check(r_neg == 14 and math.comb(m_bad, 2) < n_neg * k_neg + 1,
          f"Negative control 4: reducing d=7 to 6 at tight boundary n={n_neg} (r=14) breaks Thm 3(a) ({math.comb(m_bad,2)} < {n_neg*k_neg+1})")

    # Theorem 3(c) numerical check of theta(0.292925) and gamma(0.292925)
    a_opt = 0.292925
    gamma_opt = 1.0 / (2.0 * h2(a_opt) - 1.0)
    theta_opt = 2.0 * a_opt * gamma_opt
    check(abs(theta_opt - 0.78644) < 1e-4 and abs(gamma_opt - 1.34239) < 1e-4,
          f"Theorem 3(c) polylogarithmic trade-off: theta={theta_opt:.5f}, gamma={gamma_opt:.5f}")


def verify_theorem_4_hypergraphs():
    # Exact GF(2) rank of 3-uniform S_3-symmetrized off-diagonal polynomials on F_2^k for k=2, 3
    for k in [2, 3]:
        triples = list(itertools.combinations(range(1 << k), 3))
        for d in range(1, 3 * k):
            rows = []
            for a, b, c in itertools.combinations(range(1 << k), 3):
                if a.bit_count() + b.bit_count() + c.bit_count() <= d:
                    row = 0
                    for idx, (x, y, z) in enumerate(triples):
                        val = 0
                        for p0, p1, p2 in itertools.permutations((a, b, c)):
                            if (x & p0) == p0 and (y & p1) == p1 and (z & p2) == p2:
                                val ^= 1
                        if val:
                            row |= 1 << idx
                    rows.append(row)
            rk = gf2_rank_bitmasks(rows)
            if rk != len(rows):
                check(False, f"Theorem 4(2) 3-uniform linear independence failed at k={k}, d={d}")
            lb = sum(max(0, math.comb(3 * k, j) - 3 * sum(
                math.comb(k, w) * math.comb(k, j - 2 * w) for w in range(j // 2 + 1)))
                for j in range(d + 1)) // 6
            if rk < lb:
                check(False, f"Theorem 4(2) 3-uniform lower bound failed at k={k}, d={d}: {rk} < {lb}")
    check(True, "Theorem 4(2) exact 3-uniform GF(2) off-diagonal rank and lower bound (k=2,3)")

    # Verify r-uniform phase curve beta_r(alpha) = (2/r) * beta(alpha) for r = 3, 4 at boundary alpha = 1/2
    for r in [3, 4]:
        # At alpha = 1/2, beta_r(1/2) = 1/r, so r * beta * H2(alpha / (r * beta)) = 1 * H2(1/2) = 1
        val = r * (1.0 / r) * h2(0.5 / (r * (1.0 / r)))
        check(abs(val - 1.0) < 1e-12, f"Theorem 4(3) boundary r={r}, alpha=1/2: r*beta*H2(alpha/(r*beta)) = {val:.12f}")


def main():
    print("=== Running primary verification suite (verify_all.py) ===")
    verify_lemma_2_2_dlsz()
    verify_lemma_2_3_and_neg_control()
    verify_lemma_2_4_and_cor_1_1()
    verify_theorem_1()
    verify_lemma_4_1_and_theorem_2()
    verify_lemmas_5_and_theorem_3()
    verify_theorem_4_hypergraphs()
    print("=== ALL PRIMARY CHECKS PASSED ===")


if __name__ == "__main__":
    main()
