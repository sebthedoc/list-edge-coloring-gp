# List Edge-Coloring Conjecture: An Unconditional Infinite Family via Circulant Minors

This standalone package contains a self-contained algebraic reduction, a complete unconditional proof of the resulting partial-orthomorphism congruence, a pure-Python exact verification script, and an independent audit summary establishing an unconditional infinite family for the List Edge-Coloring Conjecture and its stronger online paintability and Alon-Tarsi line-graph versions.

## Main Result

For every odd prime p, consider the two-layer (p + 1)-regular simple graph on 2p vertices

    G_p = (C_p disjoint union C_p) union (K_{p,p} - M_0),

where each C_p is a cycle of step 1 on a copy of F_p and M_0 = {{(x, 0), (x, 1)} : x in F_p}.

1. Reduction (`PROOF_REDUCTION.md`): Weighted Burnside under the diagonal translation tau(x, i) = ((x + 1) mod p, i) reduces the signed count S(G_p) of one-factorizations of G_p to

   S(G_p) = T(G_p) = -2 * Omega_p (mod p),

   where Omega_p = W(1, 1) is the signed count of bijections phi : F_p \ {0, 1} -> F_p \ {0, 1} whose differences phi(u) - u (mod p) are pairwise distinct.

2. Unconditional congruence (`PROOF_OMEGA.md`, Theorem 1): For every odd prime p, letting W(1, b) denote the signed count of bijections phi : F_p \ {0, 1} -> F_p \ {0, b} with pairwise distinct differences modulo p,
   - W(1, b) = 0 over Z for every b in {2, ..., p - 2},
   - W(1, p - 1) = W(1, 1) = Omega_p,
   - Omega_p = (p - 1)/2 (mod p), and consequently -2 * Omega_p = 1 (mod p).

3. Corollary (`PROOF_OMEGA.md`, Corollary 2): For every odd prime p, G_p is Class 1 and satisfies

   AT(L(G_p)) = chi'_P(G_p) = chi'_l(G_p) = chi'(G_p) = p + 1.

At the base prime p = 3, C_3 = K_3, so G_3 is isomorphic to the regular octahedron K_{2,2,2} (covered by Ellingham and Goddyn 1996 and by Jafari's G_D family with D = {1, 2}). For every odd prime p >= 5, G_p has clique number omega(G_p) = 4 < p <= omega(G_D), so it is outside Jafari's G_D family.

Prior work: U. Schauz, arXiv:1705.00484 (2017), ran the sign-sum test on all regular graphs with at most 10 vertices, so G_3 (6 vertices) and G_5 (10 vertices) were already covered by that computation (our gate's reading of the paper and its own sum; the program was not rerun). The first case not covered by it is p = 7. What is new here is the uniform statement for every odd prime; we found no earlier proof of it (arXiv, Zenodo, DataCite, GitHub and web searches, 30 December 2026; not exhaustive).

## Lean 4

Lean 4 with Mathlib v4.36.0 checks that for every odd prime p the graph G_p = (C_p ⊔ C_p) ∪ (K_{p,p} − M_0) is (p+1)-regular on 2p vertices and satisfies AT(L(G_p)) = χ'_P(G_p) = χ'_l(G_p) = χ'(G_p) = p+1, and that W(1,b) = 0 for 2 ≤ b ≤ p−2, W(1,p−1) = W(1,1) = Ω_p and Ω_p ≡ (p−1)/2 (mod p); the proof uses only the axioms propext, Classical.choice and Quot.sound. For the colouring result Lean uses its own vertex-sign argument and does not check the paper's Pfaffian-sign identity S(G_p) ≡ −2Ω_p (mod p). The cases p = 3 and p = 5 were already covered by Schauz's computation on graphs with at most 10 vertices; the general List Edge-Coloring Conjecture is not settled. File: `ListEdge.lean`; what it states: `STATEMENT.md`.

## Exact Verification Scope

The self-contained pure-Python script `verify_gp.py` uses only the Python standard library and exact integer arithmetic to verify:
- W(1, b) = 0 over Z for all 2 <= b <= p - 2 and p in {5, 7, 11},
- W(1, p - 1) = W(1, 1) = Omega_p for p in {3, 5, 7, 11},
- Omega_p = (p - 1)/2 (mod p) and -2 * Omega_p = 1 (mod p) for p in {3, 5, 7, 11},
- full enumeration of both unordered one-factorizations of G_3 giving S(G_3) = T(G_3) = -2,
- exact Quantitative Combinatorial Nullstellensatz evaluation over {1, 2, 3, 4} on the 12-vertex, 36-edge line graph L(G_3) giving [prod x_e^3] P_{L(G_3)} = -48 = 4! * S(G_3).

Additional exact integer checks for p = 13 and p = 17, permutation counts N(0) and N(1), and the full enumeration of G_5 (3,856 unordered one-factorizations, S(G_5) = +416 = 1 mod 5, [prod x_e^5] P_{L(G_5)} = +299,520 = 6! * 416) are documented in `PROOF_OMEGA.md` and `GATE.md`.

## Files

- `PROOF_REDUCTION.md`: literature context through 30 December 2026, proof of the signed orthomorphism lemma Phi_p^{(0)} = -1 (mod p), weighted Burnside reduction S(G_p) = -2 * Omega_p (mod p), and exact hyperplane codimension-2 circulant minor identity.
- `PROOF_OMEGA.md`: complete six-step unconditional proof of Theorem 1 and Corollary 2, plus exact integer verification tables for p = 3, 5, 7, 11, 13, 17 and remarks on composite odd n.
- `GATE.md`: standalone summary of the independent audit covering prior-art novelty through 30 December 2026, line-by-line proof verification, and exact computational cross-checks (verdict: PASS).
- `ListEdge.lean`, `STATEMENT.md`: Lean 4 formalisation.
- `verify_gp.py`: self-contained pure-Python verification script (standard library only, exact integer arithmetic).
- `CITATION.cff`: citation metadata.
- `.zenodo.json`: Zenodo deposit metadata (`Apache-2.0`, `v1.0.0`, `upload_type: software`).
- `LICENSE`: Apache License 2.0.
- `SHA256SUMS.txt`: SHA-256 checksums for all files except `SHA256SUMS.txt`.

## Verification

Run the exact verification script (requires Python 3, no third-party packages):

```sh
python3 verify_gp.py
```

Verify file checksums:

```sh
shasum -a 256 -c SHA256SUMS.txt
```

## License

Licensed under the Apache License, Version 2.0. See `LICENSE`.
