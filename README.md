# Seven aligned parity blocks in a Collatz orbit

[Read the six-page paper](paper/seven-blocks.pdf) · [LaTeX source](paper/seven-blocks.tex) · [Verification code](checks/verify.py) · [中文主页](README.zh-CN.md) · [中文全文](paper/zh-CN.md)

**Anonymous preprint 1.0.0 · Verification package 1.0.1 · No independent peer review**

[Download the PDF](https://github.com/MoZiling8/collatz-seven-blocks/releases/download/v1.0.1/seven-blocks.pdf) · [Versioned release and checksums](https://github.com/MoZiling8/collatz-seven-blocks/releases/tag/v1.0.1)

[Proof guide](docs/review.md) · [Reproduction guide](REPRODUCE.md) · [Provenance](docs/provenance.md) · [CITATION.cff](CITATION.cff) · [BibTeX](references.bib)

How much does a short list of parity words reveal about a starting integer? This note uses seven prescribed positions. A word that starts between those positions does not enter the count.

## Main result

Let $T$ take even $x$ to $x/2$ and odd $x$ to $(3x+1)/2$. For positive integers $x$ and $b$, record the parities of the inputs to the first $7b$ steps. Split this record into seven consecutive words of length $b$, retaining leading zeros.

**Theorem 1.** If at most two different words occur and the three integers $x$, $T^b(x)$ and $T^{2b}(x)$ are pairwise distinct, then

$$
x > (4/3)^b.
$$

Equivalently, when $x$ is at most $(4/3)^b$, at most two words among the first seven force the entire sampled orbit $T^{jb}(x)$, for $j$ starting at zero, to take at most two values. The result does not establish convergence of arbitrary Collatz orbits.

The proof allows the two words to have different numbers of odd inputs. Lemma 3 constructs an integer relation for five binary triples. Applying it to the five overlapping triples of block labels cancels three successive affine constants. No computer search is needed for the proof.

## Reproduce the checks

Run from the repository root with Python 3.10 or later. Only the standard library is used.

```sh
python -I -B -S -X utf8 checks/integrity.py
python -I -B -S -X utf8 checks/verify.py
```

[Expected output](checks/results.txt) includes all 32,768 ordered lists of five binary triples at six integer arguments, 128 binary strings of length seven, 397,724 pairs of starting values and block lengths, and 512 constructed orbit prefixes. These finite checks supplement the proof.

To build the paper, run `tectonic --untrusted seven-blocks.tex` inside `paper/`. Alternatively run pdfLaTeX, BibTeX, then pdfLaTeX twice on `seven-blocks`. Font versions and timestamps may change the bytes of a rebuild.

## Provenance and citation

This preprint grew out of a human–AI collaboration. The human researcher chose the problem, pursued questions about the binary expansion of a fixed integer and requested verification. OpenAI Codex carried out most of the mathematical work, including formulating the theorem and developing the proof. It also searched the literature, wrote and ran the checks, and drafted the paper. See [how the work was divided](docs/provenance.md) and Sections 1.3–1.4 of the paper.

To report a possible error, please identify the equation or give a reproducible counterexample. References to earlier results covering the theorem are welcome.

Cite *Seven aligned parity blocks in a Collatz orbit*, anonymous preprint 1.0.0 (2026), for the mathematical results. For a reproduced run, cite [verification package 1.0.1](https://github.com/MoZiling8/collatz-seven-blocks/releases/tag/v1.0.1) separately. [BibTeX](references.bib) contains both entries. [SHA256SUMS.txt](SHA256SUMS.txt) identifies the distributed files. The SHA-256 digest of the distributed PDF is

```text
f3d70f7987b804dcc1d268753540de88763ceabbfc947a63e01b5546b200a149
```
