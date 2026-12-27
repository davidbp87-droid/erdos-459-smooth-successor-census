# Erdős #459 — exact census of the smooth successor f(u), u <= 200000

Repository: https://github.com/davidbp87-droid/erdos-459-smooth-successor-census

## Definition and finite result (partial advance only)

Following the equivalent formulation recorded on erdosproblems.com
#459 and in Formal Conjectures, let

    f(u) = least v > u whose prime factors all divide u.

Cambie's observations (2026) settle the obvious estimates
u + 2 <= f(u) <= u^2, with f(p) = p^2 for prime p, f(u) = u + 2
infinitely often and f(u) = u^2 infinitely often; erdosproblems.com
marks #459 solved on that basis and the erdosproblemaday board
(2026-12-26) lists it SOLVED LEAN. This package claims no estimate
and no solution: it is an exact finite census.

We compute f(u) exactly for every 2 <= u <= 200000
(data/f_values.csv), with gap records for u that is not a prime power
(data/summary.json). Headline finite data: the largest non-prime-power
gap in range is at u = 149407 = 53 * 2819, f(u) = 7890481 = 53^4,
gap 7741074; f(u) = u + 2 occurs 16 times in range (all u = 2^m - 2
type examples are included in the data). Prime powers are exact by
the elementary formula f(p^e) = p^(e+1).

## Method

code/compute.py factors u by a smallest-prime-factor sieve and finds
the least S-smooth integer > u (S = prime factors of u) by pruned
depth-first enumeration of exponent vectors, bounded above by the
next power of the smallest prime factor of u.

## Prior work declared (checked 2026-12-26)

- Cambie (2026) observations and the erdosproblems.com history of
  #459, including f(n) = (1+o(1))n for almost all n and the even-u
  power-of-two bound; Formal Conjectures 459.lean (research solved);
  Aristotle Lean formalization (11 Mar 2026, per qed.bot).
- December 2026: OpenAgentSwarm Lean export (7 Dec 2026) of the two
  research-solved statements, whose reviewer enumerated exact minima
  for 2 <= u <= 256 and fixture values f(2)=4, f(3)=9, f(7)=49,
  f(101)=10201, f(6)=8, f(14)=16, f(4)=8. Our census extends the
  exact table to 200000; we do not claim the values up to 256.
- OEIS searches on 2026-12-26 found no matching sequence for f(u);
  that was wrong. Correction (reviewer note, 2026-12-27): f(u) is
  OEIS A289280, cited in the Formal Conjectures file, and its 9999
  b-file terms agree with ours. This census is therefore presented
  as a confirmation/extension of A289280, not as a new sequence.
- Zenodo/DataCite searches on 2026-12-26 found no specific #459
  deposit. A search miss is not proof of absence or of novelty.

## Verification

./run.sh regenerates data (about a minute), runs code/verify.py
(independent second implementation: admissibility of every tabulated
f(u) by gcd-stripping, prime-power formula, upward-search minimality
for all u <= 3000, exponent-product minimality for every gap record
and every 997th u, negative controls that must be rejected), and
checks SHA256SUMS. Expected final line: PASS.

## Disclosure

Prepared with Muse (Meta) Spark 1.3. David Balsa authorized submission
but did not personally verify the mathematics. No peer review.
