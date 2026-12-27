# A one-dependent process with no Harris Markov representation

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](Harris_Representation.pdf) · [LaTeX source](Harris_Representation.tex) · [Finite checks](check_harris.py)

AI-assisted research preprint. It has not undergone independent peer review.

## The 1984 question

Can a strictly stationary process be one-dependent and still have no representation as a pointwise function of a stationary Harris recurrent Markov chain?

- [Berbee and Bradley (1984), Remark 4.3, page 41](https://doi.org/10.1016/0304-4149(84)90159-5) asked the question for ψ-mixing and explicitly for one-dependence.
- [Bradley (1993)](https://doi.org/10.1016/0304-4149(93)90102-A) treated the upper mixing coefficient ψ*.
- [Bradley (2005), Question 6, page 122](https://arxiv.org/pdf/math/0511078#page=16) restated the problem.

## Result

Theorem 1 gives an affirmative answer. A single real-valued process works for all stationary Harris recurrent chains, including periodic chains and observations through a fixed finite window. In any stationary Markov representation on a standard Borel space the two-state joint law at every positive lag must be singular with respect to the product of the marginals.

## How the example works

The input is the [Holroyd–Liggett one-dependent four-coloring, Theorem 1](https://doi.org/10.1017/fmp.2016.7). At each length m, split a color into m random summands modulo four. Losing any summand hides the color. Reading the entire block recovers it. Independent copies at all offsets make the resulting process stationary.

Adjacent blocks of **every** length have different decoded colors. At a Markov boundary, conditional independence would turn this property into a finite partition of hidden states with no returns inside a cell at the corresponding lag. Lemma 3 proves the contradiction for any chain with a nonsingular component at some positive lag.

The observed marginal is nonatomic. The construction uses countably many coordinates at each time. No finite-alphabet conclusion is asserted.

## Verification

With TeX Live and standard Python 3, run

~~~sh
pdflatex -halt-on-error Harris_Representation.tex
pdflatex -halt-on-error Harris_Representation.tex
python3 check_harris.py
~~~

The script checks the deletion property through length seven, the indexing for every length through 49 and all compatible pairs of local four-color supports. The Hilbert space argument and passage to the infinite product are mathematical proofs in the paper.

**MSC 2020** 60G10, 60J05, 60J10, 05C15

**Keywords** Berbee and Bradley, Question 6, one-dependence, 1-dependence, ψ-mixing, Harris recurrence, Markov representation, hidden Markov process, finitely dependent coloring, Holroyd and Liggett, singularity.
