# Provenance and citation · 版本与引用

[README](../README.md) · [中文主页](../README.zh-CN.md) · [CFF](../CITATION.cff) · [BibTeX](../references.bib)

| Object | Version | Scope |
|---|---|---|
| [Seven aligned parity blocks in a Collatz orbit](../paper/seven-blocks.pdf) | 1.0.0 | Anonymous six-page mathematical preprint |
| [Chinese proof](../paper/zh-CN.md) | Companion to 1.0.0 | Exposition of the same theorem, lemma and corollaries |
| [Verification package](../REPRODUCE.md) | 1.0.1 | Code, expected output, bilingual documentation and integrity checks |

This is the [first public release](https://github.com/MoZiling8/collatz-seven-blocks/releases/tag/v1.0.1). The manuscript and its verification package have separate version numbers. Use the preprint entry for the mathematical claim and the companion entry when citing a reproduced computation. Neither entry claims a DOI.

## Human and AI contributions · 人机分工

The human researcher chose the direction of inquiry, posed follow-up questions over several rounds, and requested proof checks, a literature search and reproducible computations. The researcher reports working through some derivations on paper. Those derivations cannot currently be linked to a specific step of the final proof. The researcher has not independently verified the entire proof.

OpenAI Codex carried out most of the mathematical work. It formulated the precise bound, constructed the proof, searched the literature, wrote and ran the checks, and drafted the manuscript. In preparing the English revision, Codex (GPT-6) reduced the distinctness assumption from four entry values to three, developed the determinant argument and derived the corollaries. It also prepared the Chinese exposition and this package. See Sections 1.3 and 1.4 for the methods and the use of AI. The paper has not undergone independent peer review. This package contains no machine-checked formalization of the proof.

研究发起人选定方向、逐轮提出问题，并要求复核证明、查阅文献和提供可复算的代码。发起人也曾在纸上做推导，目前无法将这些推导可靠地对应到终稿中的某一步，尚未独立核验整篇证明。

OpenAI Codex 承担主要数学工作，提出具体下界并构造证明，检索相关工作，编写及运行程序，撰写稿件。英文修订时，Codex（GPT-6）把互异条件从前四个块首值放宽到前三个，给出行列式论证及推论。中文整理与复算包也使用了该工具。本稿未经独立同行评审，包内没有形式化证明。

## Files · 发行文件

本版沿用同一份英文 PDF、程序及预期输出，增加中文完整证明、独立引用条目、读稿指南和文件完整性检查。中文证明是同一项研究的另一种表述。有限运行结果可以支持复核，定理对所有块长的证明见正文。研究没有解决普遍收敛问题，也没有证明七段或底数 4/3 最优。

The exact PDF included here has SHA-256

```text
f3d70f7987b804dcc1d268753540de88763ceabbfc947a63e01b5546b200a149
```

[SHA256SUMS.txt](../SHA256SUMS.txt) covers the payload files. It omits itself. Run the [reproduction instructions](../REPRODUCE.md) before creating any local build products.
