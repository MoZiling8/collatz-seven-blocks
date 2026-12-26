# Reading the proof · 证明复核要点

[English preprint](../paper/seven-blocks.pdf) · [中文全文](../paper/zh-CN.md) · [Reproduction](../REPRODUCE.md)

The core question is whether two recurring words can supply all seven aligned blocks of a small integer before its sampled orbit repeats. Read Sections 2 and 3 together, then check Lemma 3 independently of Collatz dynamics.

| Where | What to check | 复核重点 |
|---|---|---|
| Corollary 2, page 1 | A repetition among the first three entries gives equality of entries 1 and 3, counting from 0. | 分别检查三种重复方式。取样周期不直接确定原轨道进入哪个循环。 |
| Section 2, pages 2–3 | The first two block words are distinct and each contains a zero. A contracting block forces three distinct residues. | 在证明乘数都大于 1 以前，不能预设块首递增。 |
| Section 3, pages 3–4 | If adjacent ordered pairs never repeat, the five labels are ABBAA. The common divisor of the numerators is odd. | 检查两个同块入口差的整除性及式 (4) 的严格上界。 |
| Lemma 3, page 4 | The exponent controlling a coefficient counts first bits of the other four triples. | 复算三加二分组的行列式符号，尤其是第三个系数。 |
| Section 5, pages 5–6 | Check divisibility, nonvanishing and the upper bound separately. The equal-multiplier case is included. | 不能除以乘数比减一。末项的系数上界与累积乘数中的幂相消。 |
| Corollary 4, page 6 | The first visit must exist for this application. | 以 27 为例。第 69 步进入循环，块长为 69、70、71 时模式数依次为 3、2、3。 |

A counterexample to the main bound would need the starting integer, the block length, the seven words and the first three entry values. A proof objection can instead identify the first unjustified implication. The roles of the computations and the proof are described in [provenance](provenance.md).

欢迎指出具体公式、假设、反例或能够涵盖这一结论的既有文献。全文尚未经过独立同行评审。
