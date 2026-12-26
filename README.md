# Edge lengths determine the mixing time of a biased cycle with a fixed perturbation

Yitzchak Shmalo, December 2026.

DOI: https://doi.org/10.5281/zenodo.24848411

Feng and Gerencser studied a biased random walk on the cycle Z_n with k added random edges. They showed that its mixing
time is of order n^((k+2)/(k+1)): the upper bound holds off an exceptional event of small fixed probability, and the
lower bound holds asymptotically almost surely. The paper determines the total-variation and the relative pointwise
mixing times, up to constant factors, for every placement of the edges. Both are of order n/lambda, where lambda is the
minimum over nonzero frequencies h of h^2/n + sum_i ||h L_i / n||^2, the L_i are the edge lengths and ||.|| is the
distance to the nearest integer. This holds with or without backward steps and for any fixed doubly stochastic
perturbation by a small directed graph. For random placements the probability that the mixing time exceeds
M n^((k+2)/(k+1)) is of order M^(-(k+1)/2), up to a fixed fraction of the quadratic scale. This settles the two points
that Feng and Gerencser leave open: the lower bound holds for every placement, also with backward steps, and exceptional
events of non-vanishing probability are necessary. One random edge gives mean mixing time of order n^(3/2) log n. The
paper also gives explicit placements that mix in time of order n^((k+2)/(k+1)).

## Files

- `main.tex`, [`main.pdf`](main.pdf): the paper.
- `code/check_chords.py`: sanity tests of finite cases in exact rational arithmetic, with its output in
  `code/chord_checks.txt`; see `code/README.md`. Python 3 standard library only.

## License

Text: CC BY 4.0. Code: MIT.
