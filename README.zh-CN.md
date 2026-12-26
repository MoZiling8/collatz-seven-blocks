# Collatz 轨道中的七个对齐奇偶块

[阅读英文论文](paper/seven-blocks.pdf) · [阅读中文全文](paper/zh-CN.md) · [LaTeX 源码](paper/seven-blocks.tex) · [复算程序](checks/verify.py) · [English](README.md)

**匿名预印本 1.0.0 · 复算包 1.0.1 · 尚未经独立同行评审**

[下载英文 PDF](https://github.com/MoZiling8/collatz-seven-blocks/releases/download/v1.0.1/seven-blocks.pdf) · [下载完整版本包和校验清单](https://github.com/MoZiling8/collatz-seven-blocks/releases/tag/v1.0.1)

[复核要点](docs/review.md) · [复现指南](REPRODUCE.md) · [版本说明](docs/provenance.md) · [引用文件](CITATION.cff) · [BibTeX](references.bib)

## 七段观测能说明什么

把偶数变成 $x/2$，奇数变成 $(3x+1)/2$，记这个映射为 $T$。取正整数起点 $x$ 和块长 $b$，记录前 $7b$ 步每步输入的奇偶性，按顺序切成七段，每段保留全部 $b$ 位。只统计这七个固定位置的单词，跨越接缝的滑动子串不计入。

若七段中至多有两种不同的奇偶模式，且 $x$、 $T^b(x)$、 $T^{2b}(x)$ 两两不同，则

$$
x>(4/3)^b.
$$

反过来看，若 $x$ 不超过 $(4/3)^b$，前七段至多只有两种模式，就能推出以后每隔 $b$ 步取一次值，整个取样序列至多出现两个值。这里没有证明所有正整数最终都会到达 1。

## 一个例子

从 27 出发，第 69 步首次进入由 1 和 2 构成的循环。把块长依次取成 69、70、71，前七段的不同模式数依次为 3、2、3。推论 4 解释了这种差别。这个推论以轨道已知会进入该循环为前提。

## 核验与披露

正文给出不依赖计算机搜索的证明。第 4 节构造五个二进制三元组之间的整数关系，第 5 节用它连续消去三步仿射迭代的常数项。程序提供有限范围的补充检查。

在仓库根目录使用 Python 3.10 或更高版本执行下列命令，可与[预期输出](checks/results.txt)比对。

```sh
python -I -B -S -X utf8 checks/integrity.py
python -I -B -S -X utf8 checks/verify.py
```

本研究由人和 AI 协作完成。研究发起人选定问题与方向，围绕固定整数的二进制结构持续追问，并要求核验。OpenAI Codex 承担了主要数学工作，包括形成具体命题、构造证明，也负责文献检索、编写和运行核验程序及撰稿。详见[分工记录](docs/provenance.md)和论文第 1.3、1.4 节。

引用数学结论时请使用英文预印本 1.0.0。报告复算结果时另引[复算包 1.0.1](https://github.com/MoZiling8/collatz-seven-blocks/releases/tag/v1.0.1)。[文件校验清单](SHA256SUMS.txt)可用来核对文件内容。欢迎指出具体证明问题、可复现的反例或更早的相关文献。
