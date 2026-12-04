# A negative answer to Larotonda and Rey's norming-commutation question

The note answers Problem 3.13 (arXiv:2302.05957v1, §3.3, p. 26) by an explicit norm and pair of skew-Hermitian matrices. Build with `tectonic note.tex` (Tectonic 0.17.0) or run `pdflatex note.tex` twice. The bibliography is in `note.tex`.

The pinned [Lean declaration `result`](https://github.com/the-omega-institute/trureturing/blob/39a0505470ea889dd9d4301ad60cd9506a5e8b58/D5/S3/HilbertOperators/LarotondaReyNormingFlatnessRefutation.lean#L473) proves the negation of the unnormalized ambient-matrix implication with a witness in dimension two. The written proofs establish rank-one normalization, the construction for each dimension at least two, the negative double-commutator flat interval, and the Frobenius-norm family. `python3 verify.py` checks the line identities in dimensions 2 through 8 at the 33 rational steps stated in its output, using real symmetric matrices for the Hermitian entries. These finite checks supplement the proofs.

The note is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
