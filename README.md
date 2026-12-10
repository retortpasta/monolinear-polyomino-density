# Why monolinear polyominoes are exponentially rare

Prepared for Yusuke Saito with OpenAI Codex · December 10, 2026

A *monolinear* polyomino has just one unoriented mirror-curve loop. The [OEIS entry A397065](https://oeis.org/A397065) asks in its comments whether their proportion among free polyominoes might tend to zero. **It does, exponentially fast.** More strongly, for some constant `c > 0`, all but an exponentially small fraction of free `n`-cell polyominoes have more than `cn` loops.

Four occupied cells and four vacant neighbors suffice to trap an eight-segment orbit. Different translated traps give different loops. The conclusion then follows from Neal Madras's [lattice-cluster pattern theorem](https://arxiv.org/abs/math/9902161). The constants are existential, not usable numerical bounds. This does **not** prove step-by-step monotonicity, determine an exact exponential rate, or add terms to the OEIS sequence.

- [Proof](PROOF.md) · [PDF](paper/main.pdf) · [LaTeX source](paper/main.tex)
- Run `python3 verify.py` to trace every mirror-curve loop on fixed polyominoes up to eight cells, compare published monolinear counts, and check the local orbit. No dependencies. See [sample output](verification.txt). These finite checks illustrate the local lemma; the probability estimate is analytic.
- To reproduce the included PDF offline with ReportLab and DejaVu fonts: `python3 paper/build_pdf.py`. To typeset the alternate LaTeX version: `cd paper && pdflatex main.tex && pdflatex main.tex`.

**Status.** AI-assisted research note, not peer-reviewed. Established results are attributed in the proof. The application is presented as a deduction; priority and independent human verification are not claimed.

## Literature check and license

The public OEIS mirror still stated the limiting question as a possibility on December 10, 2026. A focused search found the related Young-diagram result discussed in the proof, but no matching published result for all free polyominoes. This search does not establish priority. Code: [MIT](LICENSE). Manuscript and original prose: [CC BY 4.0](LICENSE-docs).
