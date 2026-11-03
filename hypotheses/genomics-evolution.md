---
title: "Hypotheses: Genomics & Evolution"
title_zh: "基因组学与演化：可证伪假说"
type: hypothesis
topic: "genomics-evolution"
theme_basis: "tag"
total_evidence: 290
total_papers: 148
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Genomics & Evolution — 可证伪假说（6 条）

> 生成口径：主题内 290 条证据 / 148 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Genomics & Evolution |
| 证据条目 | 290 |
| 独立论文 | 148 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：evolution → 可重复性（组装稳健性）

**假说**："evolution" 相关结论主要来自有限物种与有限组装质量的数据。判别性检验：在新增独立基因组中复检，并检验信号是否随组装碎片化而消失。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种 >=2 份独立组装/重测序数据，含近缘外类群 |
| 操纵或比较变量 | 组装连续性、注释流程、或群体分组（唯一变量） |
| 对照 | 不同组装版本互为对照；群体结构作协变量 |
| 读出 | contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（至少两项独立读出交叉验证） |
| 若假说为真 | 新增独立基因组中检出方向一致的信号，且与组装质量指标无关 |
| 若假说为假 | 新增基因组中信号消失，或完全可由组装碎片化解释 |

**证据基础**：13 条证据 / 13 篇独立论文（置信度：高）
- `daily-42486906-f2`
- `daily-42222012-f1`
- `daily-42329462-f3`
- `daily-42654846-f1`
- `ms-10-1038_s42003-026-10625-x-f2`
- `ms-10-1007_s00438-026-02515-y-f4`

**领域特异性**：领域特异读出：contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（本条正文命中：组装质量）

**原始断言（摘自证据页，供核对）**
> This extensive genomic resource not only provides new insights into the evolutionary and genetic architecture of tetraploid wheat but also offers a powerful foundation for the genetic improvement of wheat and other Triticeae crops, with potentially broad implications for global food security and sustainable agricult…
> <sub>来源：`daily-42486906-f2`</sub>


### H2：qtl → 可重复性（组装稳健性）

**假说**："qtl" 相关结论主要来自有限物种与有限组装质量的数据。判别性检验：在新增独立基因组中复检，并检验信号是否随组装碎片化而消失。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种 >=2 份独立组装/重测序数据，含近缘外类群 |
| 操纵或比较变量 | 组装连续性、注释流程、或群体分组（唯一变量） |
| 对照 | 不同组装版本互为对照；群体结构作协变量 |
| 读出 | contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（至少两项独立读出交叉验证） |
| 若假说为真 | 新增独立基因组中检出方向一致的信号，且与组装质量指标无关 |
| 若假说为假 | 新增基因组中信号消失，或完全可由组装碎片化解释 |

**证据基础**：8 条证据 / 6 篇独立论文（置信度：高）
- `daily-42357205-f8`
- `daily-42174430-f1`
- `daily-42110912-f5`
- `ms-10-3389_fpls-2026-1938691-f2`
- `daily-42357205-f5`
- `daily-42357205-f1`

**领域特异性**：领域特异读出：contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（本条正文命中：组装质量）

**原始断言（摘自证据页，供核对）**
> Among these, five major-effect QTLs located on chromosomes 2H, 4H, 5H, and 7H showed the largest additive effects and explained phenotypic variance, highlighting them as the most promising targets for marker-assisted selection and genomic-assisted breeding.
> <sub>来源：`daily-42357205-f8`</sub>


### H3：TaCRY1b → lamina joint development（共同上游排除）

**假说**：TaCRY1b 与 lamina joint development 在本主题的多项研究中被同时报道，但二者目前只是表达层面的共变。判别性检验：阻断 TaCRY1b，看 lamina joint development 是否随之改变，而非二者共受上游驱动。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种 >=2 份独立组装/重测序数据，含近缘外类群 |
| 操纵或比较变量 | 组装连续性、注释流程、或群体分组（唯一变量） |
| 对照 | 不同组装版本互为对照；群体结构作协变量 |
| 读出 | contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（至少两项独立读出交叉验证） |
| 若假说为真 | 阻断 TaCRY1b 后 lamina joint development 发生可测变化，而共同上游因子的活性或丰度未同步改变 |
| 若假说为假 | 阻断 TaCRY1b 后 lamina joint development 不变，或共同上游因子改变时两者同步变化（提示平行而非上下游） |

**证据基础**：7 条证据 / 6 篇独立论文（置信度：高）
- `daily-42666449-f4`
- `daily-42239855-f1`
- `daily-42382403-f1`
- `daily-42666449-f1`
- `daily-42557532-f5`
- `daily-42282477-f2`

**领域特异性**：领域特异读出：contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间

**原始断言（摘自证据页，供核对）**
> Conclusions This study provides a comprehensive framework for the evolution and functional diversification of the wheat CRY/PHL family and identifies TaCRY1b as a promising candidate regulator of lamina joint development, laying a solid foundation for further investigations into its moltcular function in leaf angle…
> <sub>来源：`daily-42666449-f4`</sub>


### H4：evolution → 可重复性（组装稳健性）

**假说**："evolution" 相关结论主要来自有限物种与有限组装质量的数据。判别性检验：在新增独立基因组中复检，并检验信号是否随组装碎片化而消失。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种 >=2 份独立组装/重测序数据，含近缘外类群 |
| 操纵或比较变量 | 组装连续性、注释流程、或群体分组（唯一变量） |
| 对照 | 不同组装版本互为对照；群体结构作协变量 |
| 读出 | contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（至少两项独立读出交叉验证） |
| 若假说为真 | 新增独立基因组中检出方向一致的信号，且与组装质量指标无关 |
| 若假说为假 | 新增基因组中信号消失，或完全可由组装碎片化解释 |

**证据基础**：5 条证据 / 5 篇独立论文（置信度：中）
- `daily-42654866-f2`
- `daily-42488439-f3`
- `daily-42700469-f4`
- `ref-pp-19-00943-f6`
- `ms-10-1007_s44372-026-00850-3-f7`

**领域特异性**：领域特异读出：contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（本条正文命中：组装质量）

**原始断言（摘自证据页，供核对）**
> Although this hypothesis requires further validation, our results suggest that Rhodiola species are divided into two clades based on sexual dimorphism, which may have significant implications for understanding the evolutionary processes driving diversification in this group.
> <sub>来源：`daily-42488439-f3`</sub>


### H5：qtl → 可重复性（组装稳健性）

**假说**："qtl" 相关结论主要来自有限物种与有限组装质量的数据。判别性检验：在新增独立基因组中复检，并检验信号是否随组装碎片化而消失。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种 >=2 份独立组装/重测序数据，含近缘外类群 |
| 操纵或比较变量 | 组装连续性、注释流程、或群体分组（唯一变量） |
| 对照 | 不同组装版本互为对照；群体结构作协变量 |
| 读出 | contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（至少两项独立读出交叉验证） |
| 若假说为真 | 新增独立基因组中检出方向一致的信号，且与组装质量指标无关 |
| 若假说为假 | 新增基因组中信号消失，或完全可由组装碎片化解释 |

**证据基础**：4 条证据 / 4 篇独立论文（置信度：中）
- `daily-42204246-f2`
- `sel-advs-202416794-f4`
- `dpdf-10-1002-advs-f10`
- `daily-42488439-f2`

**领域特异性**：领域特异读出：contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（本条正文命中：组装质量）

**原始断言（摘自证据页，供核对）**
> We found that the incorporation of distal eQTLs resulted in a 9% enhancement in predictive accuracy relative to the utilization of local eQTLs alone (Figure 5d,e).
> <sub>来源：`sel-advs-202416794-f4`</sub>


### H6：chromosome → 可重复性（组装稳健性）

**假说**："chromosome" 相关结论主要来自有限物种与有限组装质量的数据。判别性检验：在新增独立基因组中复检，并检验信号是否随组装碎片化而消失。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种 >=2 份独立组装/重测序数据，含近缘外类群 |
| 操纵或比较变量 | 组装连续性、注释流程、或群体分组（唯一变量） |
| 对照 | 不同组装版本互为对照；群体结构作协变量 |
| 读出 | contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（至少两项独立读出交叉验证） |
| 若假说为真 | 新增独立基因组中检出方向一致的信号，且与组装质量指标无关 |
| 若假说为假 | 新增基因组中信号消失，或完全可由组装碎片化解释 |

**证据基础**：4 条证据 / 4 篇独立论文（置信度：中）
- `ms-10-1038_s41467-026-76979-2-f1`
- `daily-42079772-f1`
- `pdf-pbi-70695-f1`
- `dpdf-10-1101-767764-f1`

**领域特异性**：领域特异读出：contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（本条正文命中：组装质量）

**原始断言（摘自证据页，供核对）**
> Here, we report a chromosome-level genome assembly of Streptochaeta spicata, which represents the lineage without typical spikelets and the sister to the rest of Poaceae, and perform comparative genomic analyses across major grass lineages.
> <sub>来源：`ms-10-1038_s41467-026-76979-2-f1`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
