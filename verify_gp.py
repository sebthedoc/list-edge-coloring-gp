#!/usr/bin/env python3
"""Exact pure-Python verification for the list edge-coloring family G_p.

Verifies (using exact integer arithmetic and the standard library only):
1. W(1, b) = 0 over Z for all 2 <= b <= p - 2 (p = 5, 7, 11).
2. W(1, p - 1) = W(1, 1) = Omega_p (p = 3, 5, 7, 11).
3. Omega_p = (p - 1)/2 (mod p) and -2 * Omega_p = 1 (mod p) (p = 3, 5, 7, 11).
4. Exact one-factorization enumeration of G_3 (S(G_3) = T(G_3) = -2) and
   exact Quantitative Combinatorial Nullstellensatz evaluation of
   [prod_{e in E(G_3)} x_e^3] P_{L(G_3)} = -48 = 4! * S(G_3).
"""

from __future__ import annotations

import itertools
import math
import sys


def compute_w(p: int, a: int, b: int) -> tuple[int, int]:
    """Return (W(a, b), |B(a, b)|) over Z by exact backtracking.

    A bijection phi : F_p \\ {0, a} -> F_p \\ {0, b} contributes sgn(phi)
    when all differences (phi(u) - u) mod p are pairwise distinct.
    """
    dom = [u for u in range(p) if u != 0 and u != a]
    cod = [v for v in range(p) if v != 0 and v != b]
    k = len(dom)
    # Map each domain element to available (cod_index, diff_mask) options.
    options: list[list[tuple[int, int]]] = []
    for u in dom:
        opts = []
        for idx, v in enumerate(cod):
            d = (v - u) % p
            opts.append((idx, 1 << d))
        options.append(opts)

    # Track parity of the permutation on codomain indices using Fenwick-free
    # bitmask popcount: placing idx at position pos adds popcount of already
    # used indices strictly greater than idx.
    full_shift = (1 << k) - 1
    total = 0
    count = 0

    def dfs(pos: int, used_cod: int, used_diff: int, inv_parity: int) -> None:
        nonlocal total, count
        if pos == k:
            total += -1 if inv_parity else 1
            count += 1
            return
        for idx, dbit in options[pos]:
            cbit = 1 << idx
            if (used_cod & cbit) or (used_diff & dbit):
                continue
            higher_used = used_cod & (full_shift ^ ((cbit << 1) - 1))
            dfs(
                pos + 1,
                used_cod | cbit,
                used_diff | dbit,
                inv_parity ^ (higher_used.bit_count() & 1),
            )

    dfs(0, 0, 0, 0)
    return total, count


def edge_crossing_sign(edges: list[tuple[int, int]]) -> int:
    """Return the Pfaffian sign of a perfect matching given as vertex pairs.

    Pairs are oriented (u, v) with u < v and sorted by u; sign is (-1)^inversions
    of the flattened vertex sequence.
    """
    norm = sorted((min(u, v), max(u, v)) for u, v in edges)
    seq = [x for pair in norm for x in pair]
    inv = 0
    n = len(seq)
    for i in range(n):
        si = seq[i]
        for j in range(i + 1, n):
            if si > seq[j]:
                inv += 1
    return -1 if (inv & 1) else 1


def matching_list_perm_sign(factorization: list[list[tuple[int, int]]]) -> int:
    """Return the Pfaffian sign eps(F) = prod_{i=1}^k eps(M_i) of a 1-factorization."""
    sign = 1
    for m in factorization:
        sign *= edge_crossing_sign(m)
    return sign


def build_g3() -> tuple[int, list[tuple[int, int]]]:
    """Return (num_vertices, sorted_edges) for G_3 with canonical vertex order."""
    p = 3
    n = 2 * p
    edges: set[tuple[int, int]] = set()
    # Two C_3 layers on 0..p-1 and p..2p-1.
    for layer in (0, 1):
        off = layer * p
        for x in range(p):
            u = off + x
            v = off + ((x + 1) % p)
            edges.add((min(u, v), max(u, v)))
    # Cross edges K_{p,p} - M_0.
    for x in range(p):
        for y in range(p):
            if x != y:
                edges.add((x, p + y))
    return n, sorted(edges)


def all_perfect_matchings(n: int, edges: list[tuple[int, int]]) -> list[list[tuple[int, int]]]:
    adj: dict[int, list[int]] = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    result: list[list[tuple[int, int]]] = []
    full = (1 << n) - 1

    def dfs(used: int, cur: list[tuple[int, int]]) -> None:
        if used == full:
            result.append(list(cur))
            return
        # Pick lowest unused vertex.
        rem = full ^ used
        u = (rem & -rem).bit_length() - 1
        for v in adj[u]:
            if v > u and not (used & (1 << v)):
                cur.append((u, v))
                dfs(used | (1 << u) | (1 << v), cur)
                cur.pop()

    dfs(0, [])
    return result


def all_one_factorizations(
    n: int, edges: list[tuple[int, int]]
) -> list[list[list[tuple[int, int]]]]:
    """Enumerate all unordered one-factorizations of a regular graph."""
    edge_idx = {e: i for i, e in enumerate(edges)}
    matchings = all_perfect_matchings(n, edges)
    m_masks = []
    for m in matchings:
        mask = 0
        for e in m:
            mask |= 1 << edge_idx[e]
        m_masks.append(mask)
    full_edges = (1 << len(edges)) - 1
    k = len(edges) // (n // 2)
    res: list[list[list[tuple[int, int]]]] = []

    def dfs(used_edges: int, start_idx: int, cur: list[int]) -> None:
        if used_edges == full_edges:
            res.append([matchings[i] for i in cur])
            return
        if len(cur) == k:
            return
        for i in range(start_idx, len(matchings)):
            mask = m_masks[i]
            if not (used_edges & mask):
                cur.append(i)
                dfs(used_edges | mask, i + 1, cur)
                cur.pop()

    dfs(0, 0, [])
    return res


def factor_is_tau_fixed(
    fact: list[list[tuple[int, int]]], p: int
) -> bool:
    def shift_edge(e: tuple[int, int]) -> tuple[int, int]:
        u, v = e
        lu, xu = divmod(u, p)
        lv, xv = divmod(v, p)
        u2 = lu * p + ((xu + 1) % p)
        v2 = lv * p + ((xv + 1) % p)
        return (min(u2, v2), max(u2, v2))

    fset = {frozenset(m) for m in fact}
    shifted = {frozenset(shift_edge(e) for e in m) for m in fact}
    return fset == shifted


def nullstellensatz_g3_coeff(
    edges: list[tuple[int, int]],
    factorizations: list[list[list[tuple[int, int]]]],
) -> int:
    """Compute [prod_{e in E(G_3)} x_e^3] P_{L(G_3)} via the Quantitative
    Combinatorial Nullstellensatz over A = {1, 2, 3, 4}.

    Because each vertex of L(G_3) has target degree t_e = 3 = |A| - 1 and
    sum_e t_e = 12 * 3 = 36 = |E(L(G_3))| = deg(P_{L(G_3)}), the coefficient is

        [prod_e x_e^3] P_{L(G_3)} = sum_{c} P_{L(G_3)}(c) / prod_e phi'_e(c_e),

    where c ranges over all proper 4-edge-colorings of G_3 (each unordered
    one-factorization contributes 4! = 24 colorings), and for A = {1, 2, 3, 4}
    we have phi'(a) = prod_{b in A \\ {a}} (a - b) in {-6, +2, -2, +6}.
    """
    edge_idx = {e: i for i, e in enumerate(edges)}
    # Ordered edges of L(G_3): pairs (i, j) with i < j sharing a vertex in G_3.
    lg_edges: list[tuple[int, int]] = []
    for i, (u1, v1) in enumerate(edges):
        for j in range(i + 1, len(edges)):
            u2, v2 = edges[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                lg_edges.append((i, j))
    assert len(lg_edges) == 36

    # phi'(a) for a in {1, 2, 3, 4}
    phi_prime = {1: -6, 2: 2, 3: -2, 4: 6}
    # For any bijection assigning each of 4 factors a distinct color in {1,2,3,4},
    # each factor has 3 edges, so prod_e phi'(c_e) = prod_{a=1}^4 phi'(a)^3 = 144^3.
    denom = 1
    for a in (1, 2, 3, 4):
        denom *= phi_prime[a] ** 3

    total_num = 0
    for fact in factorizations:
        for perm in itertools.permutations((1, 2, 3, 4)):
            color = [0] * len(edges)
            for c_val, m in zip(perm, fact):
                for e in m:
                    color[edge_idx[e]] = c_val
            val = 1
            for i, j in lg_edges:
                val *= color[i] - color[j]
            total_num += val

    assert total_num % denom == 0, f"Non-integer coefficient: {total_num} / {denom}"
    return total_num // denom


def main() -> int:
    print("Verification 1: W(1, b) and Omega_p for p in {3, 5, 7, 11}")
    expected_omega = {3: 1, 5: -3, 7: 3, 11: -171}
    for p in (3, 5, 7, 11):
        w_vals = {}
        for b in range(1, p):
            w, cnt = compute_w(p, 1, b)
            w_vals[b] = (w, cnt)
        omega, omega_cnt = w_vals[1]
        assert omega == expected_omega[p], (p, omega, expected_omega[p])
        # Check W(1, b) = 0 for all 2 <= b <= p - 2
        for b in range(2, p - 1):
            assert w_vals[b][0] == 0, (p, b, w_vals[b][0])
        # Check W(1, p - 1) = W(1, 1) = Omega_p
        assert w_vals[p - 1][0] == omega, (p, w_vals[p - 1][0], omega)
        # Check Omega_p = (p - 1)/2 (mod p) and -2 * Omega_p = 1 (mod p)
        assert omega % p == (p - 1) // 2, (p, omega % p, (p - 1) // 2)
        assert (-2 * omega) % p == 1, (p, (-2 * omega) % p)
        mid_ok = all(w_vals[b][0] == 0 for b in range(2, p - 1))
        print(
            f"  p={p:2d}: Omega_p={omega:5d} (|B(1,1)|={omega_cnt:4d}), "
            f"Omega_p mod p={omega % p} (expected {(p - 1) // 2}), "
            f"W(1,p-1)={w_vals[p - 1][0]:5d}, "
            f"W(1,2..p-2)==0: {mid_ok}"
        )

    print("\nVerification 2: Exact G_3 enumeration and Combinatorial Nullstellensatz")
    n, edges = build_g3()
    facts = all_one_factorizations(n, edges)
    assert len(facts) == 2, len(facts)
    s_g3 = sum(matching_list_perm_sign(f) for f in facts)
    t_g3 = sum(matching_list_perm_sign(f) for f in facts if factor_is_tau_fixed(f, 3))
    fixed_count = sum(1 for f in facts if factor_is_tau_fixed(f, 3))
    assert fixed_count == 2
    assert s_g3 == -2, s_g3
    assert t_g3 == -2, t_g3
    assert s_g3 == -2 * expected_omega[3]
    coeff = nullstellensatz_g3_coeff(edges, facts)
    expected_coeff = math.factorial(4) * s_g3
    assert coeff == expected_coeff, (coeff, expected_coeff)
    print(f"  G_3: |V|={n}, |E|={len(edges)}, unordered 1-factorizations={len(facts)}, tau-fixed={fixed_count}")
    print(f"  S(G_3)={s_g3}, T(G_3)={t_g3}, -2*Omega_3={-2 * expected_omega[3]}")
    print(f"  [prod x_e^3] P_{{L(G_3)}} = {coeff} = 4! * S(G_3) = {expected_coeff}")
    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
