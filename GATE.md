# Independent Audit Summary: List Edge-Coloring Conjecture and G_p

Date: 2026-12-30
Targets:
- `PROOF_REDUCTION.md`
- `PROOF_OMEGA.md`
- `verify_gp.py`
Sources checked: V. G. Vizing (Diskret. Analiz 29 (1976), 3-10); B. Bollobas and A. J. Harris (Graphs Combin. 1 (1985), 115-127); N. Alon and M. Tarsi (Combinatorica 12 (1992), 125-134); R. Haggkvist and A. Chetwynd (J. Graph Theory 16 (1992), 503-516); F. Galvin (J. Combin. Theory Ser. B 63(1) (1995), 153-158); M. N. Ellingham and L. Goddyn (Combinatorica 16 (1996), 343-352); R. Haggkvist and J. C. M. Janssen (Combin. Probab. Comput. 6 (1997), 295-313); O. V. Borodin, A. V. Kostochka, and D. R. Woodall (J. Combin. Theory Ser. B 71(2) (1997), 184-204); D. Peterson and D. R. Woodall (Discrete Math. 202 (1999), 191-209); M. J. Plantholt (Discrete Math. 202 (1999), 211-213); S. Gutner and M. Tarsi (Discrete Math. 309 (2009), 2260-2268); U. Schauz (Electron. J. Combin. 16(1) (2009), R77; Combinatorica 30 (2010), 733-744; Electron. J. Combin. 21(3) (2014), P3.43; J. Discrete Algorithms 52-53 (2018), 182-191); D. G. Glynn (SIAM J. Discrete Math. 24 (2010), 394-399); L. Rabern (unpublished note on K_8 and K_10, 2014); Nandana K Vasudevan, K Somasundaram, and N Narayanan (arXiv:2606.31702v1, 30 Jun 2026); A. Jafari (arXiv:2608.22895v2, rev. 16 Sep 2026); X. Xu and X. Zhu (arXiv:2610.41820v1, Oct 2026); W. Sikora (arXiv:2611.37757v3, Nov 2026); C. Deng and X. Zhu (arXiv:2611.40501v1, Nov 2026); A. Aboud, H. Belbachir, and J.-G. Luque (arXiv:2612.21942v2, Dec 2026); live arXiv API, Zenodo API, Hexagon Math catalog, Palomar Registry, and web search through 30 December 2026.
Verdict: PASS

> Correction, 30 December 2026: this audit listed the journal version of Schauz's paper among its sources but missed what it covers. Prior work: U. Schauz, arXiv:1705.00484 (2017), ran the sign-sum test on all regular graphs with at most 10 vertices, so G_3 (6 vertices) and G_5 (10 vertices) were already covered by that computation (our gate's reading of the paper and its own sum; the program was not rerun). The first case not covered by it is p = 7. What is new here is the uniform statement for every odd prime; we found no earlier proof of it (arXiv, Zenodo, DataCite, GitHub and web searches, 30 December 2026; not exhaustive). A sentence saying that G_p is outside all previously known families was removed.

## 1. Executive Summary

Both proofs audited jointly establish a mathematically complete, unconditional infinite family for the List Edge-Coloring Conjecture and its stronger online paintability and Alon-Tarsi line-graph versions: for every odd prime p, the two-layer (p + 1)-regular simple graph on 2p vertices

    G_p = (C_p disjoint union C_p) union (K_{p,p} - M_0)

is Class 1 and satisfies

    AT(L(G_p)) = chi'_P(G_p) = chi'_l(G_p) = chi'(G_p) = p + 1.

Every prior-art claim, reduction step, Pfaffian and Burnside sign factor, Combinatorial Nullstellensatz bridge step, and step of the six-step proof of Theorem 1 passes independent line-by-line proof verification and exact integer / cyclotomic polynomial verification:

1. Literature and novelty audit through 30 December 2026:
   - Verbatim LaTeX source inspection of Amir Jafari (arXiv:2608.22895v2, 1,546 lines) and Nandana K Vasudevan, K Somasundaram, and N Narayanan (arXiv:2606.31702v1, 554 lines), together with live sweeps across the arXiv API, Zenodo API, Hexagon Math, Palomar Registry, and web search through 30 December 2026, confirm that the family {G_p : p odd prime} has not been proved edge-choosable, edge-paintable, or Alon-Tarsi equal in the checked sources.
   - The following structural observations rule out the specified direct applications of cited theorems for all odd primes p >= 5:
     (i) because G_p is already (p + 1)-regular, no supergraph H containing G_p can satisfy Delta(H) <= p + 1 unless G_p is a connected component of H, ruling out direct supergraph restriction from K_{2p} or Jafari's G_D and H_E;
     (ii) the elementary worst-case sequential bound via Galvin's theorem (1995) fails in both orders (coloring C_p disjoint union C_p first with arbitrary lists of size p + 1 can leave at most p - 2 < p - 1 colors on a cross edge since chi'(C_p) = 3; coloring K_{p,p} - M_0 first can forbid up to 2(p - 1) >= p + 1 colors on a cycle edge). With disjoint edge lists no color need be lost, so this only rules out a general guarantee from the elementary sequential bound;
     (iii) for every odd prime p >= 5, G_p has clique number omega(G_p) = 4 < p <= omega(G_D), proving non-isomorphism with Jafari's G_D and H_E families, and G_p is simultaneously non-bipartite, not near-bipartite (outside direct application of Plantholt 1999), non-planar (outside direct application of Ellingham-Goddyn 1996), and not line-perfect (outside direct application of Peterson-Woodall 1999).

2. Line-by-line mathematical audit:
   - Reduction to L(G_p) and weighted Burnside trace S(G_p) = T(G_p) = -2 * Omega_p (mod p): verified from scratch, including the constructive Class 1 witness psi(u) = (1 - u) mod p (t = 1, e = 2), the degree matching deg(P_{L(G_p)}) = p^2 (p + 1) = sum_e p, the 2-to-1 lift from B(1, 1) to tau-fixed one-factorizations, and the telescoping Pfaffian-relabeling sign calculation for both 1 <= t <= p - 2 and the wrap-around boundary t = p - 1.
   - Six-step proof of Theorem 1: verified line-by-line with zero gaps across Step 1 (Leibniz expansion and squarefree extraction eq. (1)), Step 2 (unitary DFT diagonalization, Schur-complement Jacobi sign (-1)^{1 + b}, factor 1/p^2, diagonal cancellation, pair factorization, and Zariski-density extension to eq. (2)), Step 3 (cyclic-shift vanishing A_{k, l} = 0 for k + l != p), Step 4 (Galois and variable-permutation invariance A_{k, p-k} = A in Z), Step 5 (character sum evaluation of f_b(k) yielding W(1, b) = 0 for 2 <= b <= p - 2, A = 2 p Omega_p, and W(1, p - 1) = Omega_p), and Step 6 (permanent expansion A = N(0) - N(1), exact elimination N(0) = (p - 1)! + 2(p - 1) Omega_p, free additive action proving p | N(0), and Wilson's theorem proving Omega_p = (p - 1)/2 mod p).

3. Independent exact computational verification:
   - Complete graphs K_2 (S_2 = 1), K_4 (S_4 = -1), K_6 (S_6 = 6), K_8 (S_8 = 4,320 = 15 * 288).
   - Full enumeration of G_3 (2 unordered one-factorizations, S(G_3) = T(G_3) = -2 = 1 mod 3, [prod x_e^3] P_{L(G_3)} = -48 = 4! * (-2) verified both by Quantitative Combinatorial Nullstellensatz and by direct 12-variable degree-36 expansion).
   - Full enumeration of G_5 (144 perfect matchings, 3,856 unordered one-factorizations, tau preserves eps(F) on all 3,856, S(G_5) = +416 = 1 mod 5, T(G_5) = +6 = 1 mod 5, and direct Quantitative Combinatorial Nullstellensatz over all 3,856 * 6! = 2,776,320 proper 6-edge-colorings on the 30-vertex, 150-edge line graph L(G_5) yielding [prod x_e^5] P_{L(G_5)} = +299,520 = 6! * 416 != 0).
   - Exact Phi_p^{(0)}, W(1, b), Omega_p, and A = 2 p Omega_p verified for p = 3, 5, 7, 11, 13, 17 (including all eight W(1, b) and no0/has0 splits at p = 17, and exact S(F_p) permutation counts N(0) and N(1) for p = 3, 5, 7, 11, 13).
   - Exact symbolic multivariate cyclotomic polynomial verification over Z[omega_p][x_0, ..., x_{p-1}] (zero floating point) of eq. (1), eq. (2), A_{k, l} = 0 (k + l != p), A_{k, p-k} = 2 p Omega_p, and the hyperplane minor identity for p in {3, 5, 7} and all b in {1, ..., p - 1}.
   - Composite odd checks n = 9 (W(1, 1..8) = -45, -36, 0, 36, 36, 0, -36, -45; A_1 = -162, A_3 = -2,106) and n = 15 (W(1, 1..7) = 675, 0, 0, 2700, 0, -2700, 0).

## 2. Publication Hygiene Notes Addressed in This Package

1. Reversed internal edge count under tau in `PROOF_REDUCTION.md` (Section 3.2, Step 1): in the vertex order (0, 0) < ... < (p - 1, 0) < (0, 1) < ... < (p - 1, 1), tau(x, i) = ((x + 1) mod p, i) reverses both cycle edges incident to vertex (p - 1, i) in each layer (namely {(0, i), (p - 1, i)} and {(p - 2, i), (p - 1, i)}) and 0 cross edges, giving iota_{G_p}(tau) = 4 (even), so (-1)^{iota_{G_p}(tau)} = +1 holds unchanged.
2. Base-prime p = 3 coincidence with Jafari's G_D: Corollary 2 holds for every odd prime p >= 3. At p = 3, C_3 = K_3, so G_3 = G_{{1, 2}} is isomorphic to the regular octahedron K_{2,2,2} (covered by Ellingham-Goddyn 1996 and Jafari's G_D with D = {1, 2}), while for every odd prime p >= 5, G_p lies outside G_D.

## 3. Verdict

Verdict: PASS.
