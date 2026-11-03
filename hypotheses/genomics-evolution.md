---
title: "Hypotheses: Genomics & Evolution"
title_zh: "基因组学与演化：可证伪假说"
type: hypothesis
topic: "genomics-evolution"
theme_basis: "tag"
total_evidence: 104
total_papers: 65
total_hypotheses: 4
specificity_domain: 4
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Genomics & Evolution — 可证伪假说（4 条）

> 生成口径：主题内 104 条证据 / 65 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Genomics & Evolution |
| 证据条目 | 104 |
| 独立论文 | 65 |
| 生成假说 | 4 |
| 其中主题专用方案 | 4 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：evolution → 可重复性（组装稳健性）

**假说**："evolution" 相关结论主要来自有限物种与有限组装质量的数据。判别性检验：在新增独立基因组中复检，并检验信号是否随组装碎片化而消失。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞
- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种 >=2 份独立组装/重测序数据，含近缘外类群 |
| 操纵或比较变量 | 组装连续性、注释流程、或群体分组（唯一变量） |
| 对照 | 不同组装版本互为对照；群体结构作协变量 |
| 读出 | contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（至少两项独立读出交叉验证） |
| 若假说为真 | 新增独立基因组中检出方向一致的信号，且与组装质量指标无关 |
| 若假说为假 | 新增基因组中信号消失，或完全可由组装碎片化解释 |

**证据基础**：6 条证据 / 5 篇独立论文（置信度：中）
- `ms-10-1038_s42003-026-10625-x-f6`
- `ms-10-1038_s42003-026-10625-x-f2`
- `ms-10-1007_s00438-026-02515-y-f4`
- `ms-10-3389_fpls-2026-1925055-f1`
- `ms-10-1038_s41467-026-74508-9-f4`
- `ms-10-1038_s41467-026-76836-2-f5`

**领域特异性**：领域特异读出：contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（本条正文命中：组装质量）

**原始断言（摘自证据页，供核对）**
> This study provides valuable insights into the evolutionary mechanisms underlying metabolic adaptation to hibernation and offers a potential resource for future research on energy strategies in hibernating ARTICLE IN PRESS ARTICLE IN PRESS animals.
> <sub>来源：`ms-10-1038_s42003-026-10625-x-f2`</sub>


### H2：STAR1（必要性检验）

**假说**：STAR1 在 5 项研究中被提名参与本主题，但本簇证据中未见在统一背景下检验其必要性的操纵实验（受检索覆盖限制，需回溯原文复核）。判别性检验：获得功能缺失等位基因，做表型、回补与组织特异性验证。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞
- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种 >=2 份独立组装/重测序数据，含近缘外类群 |
| 操纵或比较变量 | 组装连续性、注释流程、或群体分组（唯一变量） |
| 对照 | 不同组装版本互为对照；群体结构作协变量 |
| 读出 | contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（至少两项独立读出交叉验证） |
| 若假说为真 | 功能缺失等位基因产生稳定、可回补的表型缺陷 |
| 若假说为假 | 功能缺失无表型，或表型不可回补（提示脱靶或冗余基因补偿） |

**证据基础**：5 条证据 / 5 篇独立论文（置信度：中）
- `ms-10-1007_s42995-026-00409-x-f4`
- `ref-s12864-017-4082-y-f2`
- `ms-10-1007_s44372-026-00825-4-f1`
- `dpdf-10-1101-767764-f1`
- `ms-10-1186_s13059-026-04130-x-f1`

**领域特异性**：领域特异读出：contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间

**原始断言（摘自证据页，供核对）**
> In this study, we found that these QTL were co-localised with previously cloned genes, including well-konwn STAR1 with qALT6.2 [66] qALT3.2, qALT3.3, qALT3.4, qALT3.5 were also significantly associated with Al3+tolerance.
> <sub>来源：`ms-10-1007_s44372-026-00825-4-f1`</sub>


### H3：collectively these findings provide valuable → 可重复性（组装稳健性）

**假说**："collectively these findings provide valuable" 相关结论主要来自有限物种与有限组装质量的数据。判别性检验：在新增独立基因组中复检，并检验信号是否随组装碎片化而消失。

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

**证据基础**：3 条证据 / 3 篇独立论文（置信度：中）
- `daily-42174430-f1`
- `ms-10-3389_fpls-2026-1938691-f2`
- `daily-42953015-f1`

**领域特异性**：领域特异读出：contig NG50/BUSCO/LAI、共线性区块、Fst/pi/Tajima D、分化时间（本条正文命中：组装质量）

**原始断言（摘自证据页，供核对）**
> In summary, this study p rovides the first systematic genomic characterization of the StCOMT gene fa mily in potato, offering valuable candidate gene targets for molecular breedin g aimed at enhancing stress tolerance and agronomic traits in potato.
> <sub>来源：`daily-42174430-f1`</sub>


### H4：组装连续性

**假说**：本主题 12 篇论文的组装相关结论依赖各自的组装版本；14 条相关证据中仅 0 条对组装连续性本身做过敏感性分析。把同一份染色体级组装人工打断到 contig 级后，基因家族拷贝数、共线性区块与旁系同源分组是否稳定，现有文献无法判定（受检索覆盖限制，需系统检索复核）。判别性检验：对同一组装做梯度碎片化，重跑注释与家族推断，比较结论。

**为什么值得做（证据缺口）**

- 组装类结论分散在 12 篇论文中，但无统一的碎片化敏感性测试
- 缺少"同一数据、不同连续性"的对照，无法区分生物学信号与组装伪影

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同一份染色体级组装 + 梯度碎片化版本（contig/scaffold 级） |
| 操纵或比较变量 | 组装连续性（唯一变量），注释与家族推断流程保持不变 |
| 读出 | 基因家族拷贝数、共线性区块数、旁系同源分组的一致性 |
| 若假说为真 | 梯度碎片化后基因家族拷贝数与共线性区块保持稳定，仅边界精度下降 |
| 若假说为假 | 碎片化后拷贝数或共线性结论发生系统性改变，说明原结论依赖组装质量 |

**证据基础**：14 条证据 / 12 篇独立论文（置信度：高）
- `ms-10-1007_s42995-026-00409-x-f2`
- `full-length-sequencing-of-ginkgo-biloba-l-f1`
- `elucidation-of-the-biochemical-pathways-involved-f3`
- `ms-10-1371_journal-pbio-3003563-f8`
- `ms-10-1038_s41467-026-76979-2-f1`
- `ms-10-3389_fmicb-2026-1843102-f7`

**领域特异性**：领域特异读出：基因家族拷贝数、共线性区块数、旁系同源分组的一致性（本条正文命中：组装连续性、共线性、拷贝数）

**原始断言（摘自证据页，供核对）**
> Upon close inspection of the assembled genome of DL238, we found an open reading frame for sup-35, and the predicted SUP-35(DL238) proteins showed significant sequence divergence from the SUP-35(N2) protein (42.9% identity and 57% similarity;
> <sub>来源：`ms-10-1371_journal-pbio-3003563-f8`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
