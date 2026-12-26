# Reproducing the verification · 复算指南

[English overview](README.md) · [中文主页](README.zh-CN.md) · [Proof guide](docs/review.md)

## Fresh copy · 干净副本

Use a fresh checkout or extract the distribution ZIP. Run these commands in its root with Python 3.10 or later, before building the PDF. They need no packages, network connection, random seed or private input.

解压整个版本包，在根目录执行。先验文件，再运行数学核对。两条命令只需 Python 3.10 或更高版本的标准库，无需联网。

```sh
python -I -B -S -X utf8 checks/integrity.py
python -I -B -S -X utf8 checks/verify.py
```

The first command checks every file except the manifest itself and Git metadata. An extra build product also causes a failure. If it fails, inspect the named files against a fresh copy. The manifest checks consistency. To check the source of an archive, compare the ZIP digest with a separately obtained release record.

第一条命令核对 [SHA256SUMS.txt](SHA256SUMS.txt)，会报告缺失、增加或变动的文件。编译产物也会被视为额外文件。出现差异时保留原清单，用另一份干净副本复核。清单只能检验一致性，来源仍需比对独立取得的版本记录。

## Results · 结果

Compare the second command's output with [checks/results.txt](checks/results.txt). A discrepancy raises an error. The checks use exact integers and fractions. For the conditional corollary, the program requires an observed first visit within a finite test budget. The proof imposes no such budget.

| Check / 核验对象 | Coverage / 范围 |
|---|---|
| Ordered lists of five binary triples / 五个三元组 | 32,768 lists, each evaluated at 1 through 6 |
| Binary strings of length seven / 七位标签串 | All 128, with four choices of the multiplier ratio |
| Direct iteration / 正向迭代 | 397,724 pairs with block lengths 1 through 40 |
| First visit criterion / 首次到达推论 | 397,646 eligible pairs, starting integer above 2 |
| Prescribed prefixes / 构造轨道前缀 | 512 cases with equal or unequal multipliers |

七位标签串的检查把两种块标作 0 和 1。实际轨道的构造在块长 24、40 下各用两组块，逐位指定输入的奇偶性。有限测试辅助查错，完整论证见[英文稿](paper/seven-blocks.pdf)和[中文证明](paper/zh-CN.md)。

## Typesetting · 编译论文

Copy the entire `paper/` folder elsewhere. In that copy run `tectonic --untrusted seven-blocks.tex`. Tectonic may fetch missing TeX packages on its first run. An alternative is pdfLaTeX, BibTeX, then two more runs of pdfLaTeX on `seven-blocks`.

请复制整个 `paper/` 文件夹再编译，避免覆盖发行版 PDF。论文书目在 [paper/references.bib](paper/references.bib)。仓库根目录的 [references.bib](references.bib) 供其他人引用本项目。不同字体、时间戳和编译器可能改变 PDF 的字节。
