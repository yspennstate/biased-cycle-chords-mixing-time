# Code for "Edge lengths determine the mixing time of a biased cycle with a fixed perturbation"

Repository: https://github.com/yspennstate/biased-cycle-chords-mixing-time

The proofs in `main.tex` are analytic and do not depend on these computations. The script runs sanity tests of
finite cases of three steps in exact (integer / rational) arithmetic. The cycles are small (n <= 9), so the tests have
no asymptotic content. It needs Python 3 and its standard
library only. Run time is a few seconds.

```
python3 check_chords.py > out.txt
diff out.txt chord_checks.txt      # identical
```

## Files

| file | content |
|---|---|
| `check_chords.py` | the script |
| `chord_checks.txt` | its saved output (reproduced byte for byte) |

## What `check_chords.py` prints

The script runs three functions; each prints the line(s) below.

1. `check_blocks()` (Proposition 4.1, the comparison `Q >= c_M K`):

   ```
   directed triangle environments 320, block entries 19428, independent restricted itinerary counts 432
   smallest measured block / comparison entry 25107849142868261553721254421875/40564819207303340847894502572032 (~0.618956)
   ```

   For every cycle size 5 <= n <= 9, two parameter sets (p, q) = (4/8, 1/8) and (5/8, 0) with extra
   probability 3/8, and every one-way triangle 0 -> a -> b -> 0 on distinct sites (a balanced directed
   perturbation), it forms the transition matrix in integer arithmetic (probabilities times 8), computes the
   exact block `Q = P^m` with `m = floor(3n/(p-q))`, and compares every entry `Q(x, x+D)` with the
   convolution kernel `K'` (uniform offset in [-floor(sqrt n), floor(sqrt n)], plus with probability 1/2 one of
   the three arcs, each with probability 1/6). This kernel is not the `K` of Section 4, which uses only the two
   forest arcs, each with probability 1/4; since `K <= (3/2) K'`, a bound `Q >= c' K'` gives `Q >= (2c'/3) K`.
   It asserts that every ratio `Q/K'` on the support of `K'` is
   positive and prints the least ratio as an exact fraction. For n <= 7 and one triangle it also counts, with an
   independent automaton, the restricted itineraries of Section 4 (forced forward step at each mark, no return
   to the left end of a segment, the chosen extra action once) and asserts that their total weight is positive
   and at most the corresponding block entry.

2. `check_current()` (Proposition 3.1, the compensator identity):

   ```
   asymmetric compensator identities on marked paths 5373
   ```

   For the balanced, non-symmetric rates `b = [[0,3,0],[2,0,1],[1,0,0]]` on three marked sites of a 5-cycle,
   every potential `phi` in {-1,0,1}^3, the exact solution `psi` of `(B + B^T) psi = B phi`, every start and
   every labelled path of length 3, it checks the pathwise identity
   `sum_s G(X_{s-1}) = -F^->_psi - F^<-_psi + (B^T psi)(X_0) - (B^T psi)(X_t)` in rational arithmetic.

3. `check_arithmetic()` (Lemma 6.1 and the proof of Proposition 1.4):

   ```
   forest injection counts 271, mixed-radix frequency checks 232
   ```

   For 4 <= n <= 9 and the two-edge path on three labels, it checks that among injective placements each
   displacement pair (u, v) occurs exactly n times when u, v, u+v are nonzero modulo n, and never otherwise
   (the bijection of Lemma 6.1 together with the distinctness event). For r = 1, ..., 4, base 3 and
   n = 3^(2r+2) and 3^(2r+2)+113, with lengths floor(n/3^i), it checks that every 1 <= h < 3^r has
   max_i ||h L_i / n|| >= 1/(2*3), the frequency bound in the proof of Proposition 1.4.

Theorem and lemma numbers refer to `main.tex` (theorems are numbered within sections).
