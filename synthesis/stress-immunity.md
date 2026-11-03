---

title: "胁迫与免疫 — Synthesis"
created: 2026-06-01
total_evidence: 869
total_papers: 229
library_papers: 1346  # 全库按themes归类该主题文献数
type: synthesis
body_status: rebuilt-2026-11-03
tags: [synthesis, stress, immunity, abiotic-stress, biotic-stress, hormone]


soybean_relevance: ⭐高
legacy_archive: _review/synthesis_legacy_20261103/stress-immunity.md
rebuild_rule: evidence-fields-only; no-cross-evidence-inference
rebuild_version: v3

---
# 逆境与免疫 知识综合（证据重建版 v3）

<!-- AUTO-EVIDENCE-STRENGTH:START -->

## 证据覆盖与强度（自动统计，可复算）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据条目 | 869 | 本主题归属的证据对象数 |
| 独立论文 | 229 | 去重后的 PMID/DOI 数 |
| 平均每篇证据数 | 3.79 | <1.0 说明多数论文只贡献 1 条结论 |
| 单条证据论文占比 | 34% | 越高说明"每篇论文一个结论"，系统性弱 |
| 主要物种 | Oryza sativa(412)、Zea mays(325)、Arabidopsis thaliana(315)、Solanum lycopersicum(197)、Triticum aestivum(138)、Nicotiana tabacum(126) | 物种过度集中则外推性受限 |
| 证据类型 | descriptive/observational 553；expression/regulation 126；protein interaction 99；genetic perturbation 35；omics/co-occurrence 26；DNA binding/regulation 21 | 表达/关联类居多时，因果结论需打折扣 |

> 归属依据：`themes.py` 标签别名表（高置信）+ 关键词兜底（低置信）。本段由脚本生成，不构成结论；结论性文字须回原文核对。

### 可复核证据索引（前 12 条，按断言长度）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `ms-10-3389_fpls-2026-1941259-f7` | 10.3389/fpls.2026.1941259 | We propose that SbIMP-4 represents a prime target for functional validation through CRISPR |
| `ref-journal-pgen-1010473-f7` | 10.1371/journal.pgen.1010473 | We then obtained HDT4 T-DNA insertion line (hdt4-1) and explored its drought phenotype (S5 |
| `ms-10-3389_fcell-2026-1814812-f6` | 10.3389/fcell.2026.1814812 | Genetic or pharmacologic interference with GSDME or HMGB1 reduced inflammatory recruitment |
| `daily-42803725-f4` | 10.3389/fmicb.2022.938784 | Subsequently, we found by quantitative analysis that the content of UDP-GlcNAc and chitin  |
| `ms-10-3389_fgeed-2026-1815812-f1` | 10.3389/fgeed.2026.1815812 | Collectively, this study demonstrates the feasibility of marker-free biolistic-mediated CR |
| `daily-42803725-f3` | 10.3389/fmicb.2022.938784 | We found that the tolerance of gene-silenced transformants to inhibitors of cell wall synt |
| `ms-10-20900_cbgg20260021-f7` | 10.20900/cbgg20260021 | Late Blight For late blight, CRISPR knockout of SlPMR4 reduced susceptibility [45], while  |
| `ref-s00468-017-1621-8-f2` | 10.1007/s00468-017-1621-8 | Knockout of OsCCC1 led to lower K+ and Cl− accumulation in roots and shoot of the gene-sil |
| `ref-pbi-14097-f3` | 10.1111/pbi.14097 | By measuring the rot symptoms and DSI of these plants, we found that the silencing of ZmPA |
| `mdasmt9mediated-melatonin-biosynthesis-enhances-basal-thermo-f1` | 10.1111/pce.14791 | Furthermore, we found that MdASMT9 overexpression was associated with decreased ABA conten |
| `daily-42960124-f5` | 10.1093/hr/uhag211 | In our grafting experiment, we found that when GL-3 scions grafted onto MsSCL28.5 -OE root |
| `ref-s00468-017-1621-8-f6` | 10.1007/s00468-017-1621-8 | Trees 1 3 In summary, we cloned a CCC gene (PtrCCC) from trifoliate orange and found that  |

### 证据语义分层

| 证据类型 | 条目数 | 可支持的推断强度 |
|---|---:|---|
| genetic perturbation | 35 | 遗传因果（扰动后表型/表达改变） |
| protein interaction | 99 | 物理互作（Co-IP/Y2H/BiFC/pull-down） |
| DNA binding/regulation | 21 | 直接调控（ChIP/EMSA/启动子报告） |
| expression/regulation | 126 | 表达相关（转录组/qPCR，不能单独推因果） |
| phenotypic/association | 9 | 表型关联（GWAS/QTL/自然变异/田间） |
| omics/co-occurrence | 26 | 组学共现（单细胞簇/共表达网络，非调控） |
| descriptive/observational | 553 | 描述性/背景陈述（未报告可核验的实验设计） |

> 读法：`genetic perturbation` / `protein interaction` / `DNA binding/regulation` 可支持因果或直接调控；`expression/regulation` 与 `omics/co-occurrence` 只能提出假说，不能单独证明调控或因果。

### 遗传扰动类证据（仅高置信规则命中，前 5 条；仍须回原文核实）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `ms-10-3389_fpls-2026-1941259-f7` | 10.3389/fpls.2026.1941259 | We propose that SbIMP-4 represents a prime target for functional validation through CRISPR/Cas9-medi |
| `ms-10-20900_cbgg20260021-f7` | 10.20900/cbgg20260021 | Late Blight For late blight, CRISPR knockout of SlPMR4 reduced susceptibility [45], while simultaneo |
| `ref-s00468-017-1621-8-f2` | 10.1007/s00468-017-1621-8 | Knockout of OsCCC1 led to lower K+ and Cl− accumulation in roots and shoot of the gene-silenced line |
| `daily-42960124-f5` | 10.1093/hr/uhag211 | In our grafting experiment, we found that when GL-3 scions grafted onto MsSCL28.5 -OE rootstocks (GL |
| `ref-s00468-017-1621-8-f6` | 10.1007/s00468-017-1621-8 | Trees 1 3 In summary, we cloned a CCC gene (PtrCCC) from trifoliate orange and found that its overex |

### 正文状态

> frontmatter 标记 `body_status: rebuilt-*` 的页面，其子主题正文由 `rebuild_synthesis_body.py` 按本页证据确定性重建；本自动段是该快照的统计摘要。未标记的页面保留历史正文，机制性表述须逐条回原文核对，不得仅凭本页引用。

<!-- AUTO-EVIDENCE-STRENGTH:END -->

> 本页正文于 2026-11-03 由 `rebuild_synthesis_body.py` 从 **869 条证据对象 / 229 篇文献**确定性重建：所有陈述均可回溯到下列证据页；英文为原文摘录，未经改写；不含跨证据的推测性归纳。历史人工正文已归档至 `_review/synthesis_legacy_20261103`，不再作为本页结论来源。
>
> 阅读约定：`遗传扰动` / `蛋白互作` / `DNA 结合` 三类证据才支持“因果”或“直接调控”的表述；`表达相关` 与 `组学共现` 只能提出关联性假说。

## 0. 综述提要（受控生成）

本主题当前纳入 **869 条证据 / 229 篇文献**。规则判定为因果或直接调控的 **155 条（17.8%）**；剔除方法描述、相关性措辞与无基因实体标注的条目后，可用于提要的 **76 条**。可判定程度最高的结论集中在GlcNAc、SlERF26、XBMD32：Subsequently, we found by quantitative analysis that the content of UDP-GlcNAc and chitin decreased significantly in SsAGM1 gene-silenced tr…（[[daily-42803725-f4]]）；Under drought stress, overexpression of SlERF26 reduced the accumulation of reactive oxygen species (ROS), including H₂O₂ and O₂ −, which is…（[[daily-42960074-f4]]）；Functional characterization demonstrated that overexpression of XBMD32 enhanced drought tolerance in transgenic tobacco plants increasing an…（[[ms-10-1007_s44281-026-00114-w-f1]]）。研究重心位于“非生物逆境响应”（210 条证据，占 24%）。证据的物种分布以 Oryza sativa 为首（419 条，48%）。七类证据均有覆盖，主要瓶颈从“类型缺失”转为“同一结论的独立复现不足”。阅读时须区分两类陈述：因果级证据支撑的“已证机制”，以及表达/组学/描述性证据提示的“候选关联”；后者不得改写成调控或因果。

> 提要由脚本按证据类型与实体计数生成，不含跨证据的机制外推；逐条依据见第 2–3 节。

## 1. 主题概览（自动统计）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据对象 | 869 | 本主题归属的证据条目数 |
| 独立文献（DOI/PMID 去重） | 229 | 去重后的论文数 |
| 平均每篇证据数 | 3.79 | 接近 1.0 说明每篇论文只贡献一条结论，系统性弱 |
| 单条证据论文占比 | 34%（79/229） | 越高说明证据碎片化越严重 |
| 证据类型构成 | descriptive/observational(553)、expression/regulation(126)、protein interaction(99)、genetic perturbation(35)、omics/co-occurrence(26)、DNA binding/regulation(21)、phenotypic/association(9) | 描述性占多数时机制结论需打折扣 |
| 类型标注置信度 | low(627)、medium(215)、high(27) | 低置信度标注须回原文核对 |
| 主要物种 | Oryza sativa(419)、Zea mays(329)、Arabidopsis thaliana(315)、Solanum lycopersicum(197)、Triticum aestivum(139)、Nicotiana tabacum(131) | 物种过度集中则外推性受限 |
| 子主题覆盖 | 7/7（证据 <5 条的 1 个） | 覆盖缺口见第 7 节 |
| 未命中任何子主题的证据 | 549（63%） | 占比高说明子主题词表或证据文本需扩表 |

因果级证据共 **155 条**，占本主题证据的 **17.8%**。这一比例决定本主题哪些结论可以写成机制，哪些只能写成相关性。

物种主导度：**Oryza sativa** 出现在 419 条证据（48%）。分布较分散，单物种主导风险较低，但需注意各物种证据层级是否可比。

## 2. 子主题分解（按证据重建）

> 一条证据可同时命中多个子主题（共 36 条跨组），因此各子主题计数之和大于总证据数。物种×类型交叉表只统计已标注字段，空单元格表示该组合无证据，不等于不存在相应生物学过程。凡“因果层 0 条”的子主题，其代表断言只能读作相关性，不得改写为调控或因果。

### 2.1 病原识别与免疫受体

**规模** 42 条证据 / 32 篇文献；**构成** descriptive/observational(17)、protein interaction(10)、expression/regulation(8)、omics/co-occurrence(4)、phenotypic/association(1)、genetic perturbation(1)；**因果层** 12 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Solanum lycopersicum、Arabidopsis thaliana，反复出现的实体为NLR8、NLRP3、abscisic acid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[daily-42824406-f6]]；[[daily-42829450-f1]]；[[daily-42958741-f1]]）。
- **证据层级的张力**：12 条属于遗传扰动/蛋白互作/DNA 结合，30 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[ms-10-1007_s12298-026-01798-0-f5]]；[[ms-10-1038_s41422-026-01287-9-f1]]；[[daily-42829450-f1]]）。
- **可检验缺口**：本组七类证据均有覆盖，主要缺口从“类型缺失”转为“同一结论的独立复现与条件分层不足”，应以跨实验室重复和统一条件比较来检验（[[ms-10-1007_s12298-026-01798-0-f5]]；[[ms-10-1038_s41422-026-01287-9-f1]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|---|
| Oryza sativa | 0 | 6 | 1 | 4 | 1 | 3 | 10 | 25 |
| Solanum lycopersicum | 1 | 2 | 0 | 4 | 1 | 2 | 9 | 19 |
| Arabidopsis thaliana | 0 | 5 | 1 | 2 | 0 | 2 | 4 | 14 |
| Nicotiana tabacum | 1 | 3 | 0 | 2 | 1 | 0 | 4 | 11 |
| Zea mays | 0 | 3 | 1 | 2 | 0 | 1 | 4 | 11 |

**基因实体（自动标注，前 5）**：NLR8(6)、NLRP3(3)、OsNRT1(1)、PstDC3000(1)、RD22(1)（标注覆盖 24/42）。

**化合物实体（自动标注，前 5）**：abscisic acid(1)（标注覆盖 1/42）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ref-s41576-019-0093-7-f1]]。

**代表断言（原文摘录，未改写）**

- “In the cytosol, calcium-dependent effectors such as calcium-dependent protein kinases (CPKs), CBL-CIPK complexes, and MAPK cascades are activated and propagate signals to the nucle…” — [[ms-10-3389_fpls-2026-1810324-f6]]（`10.3389/fpls.2026.1810324`，protein interaction）
- “Late Blight For late blight, CRISPR knockout of SlPMR4 reduced susceptibility [45], while simultaneous CRISPR/Cas9 editing of miR482b and miR482c enhanced resistance to Phytophthor…” — [[ms-10-20900_cbgg20260021-f7]]（`10.20900/cbgg20260021`，genetic perturbation）
- “(2024) show that alternative splicing of the potato resistance 33 gene RB balances plant growth and immunity, and the pathogen effector IPI-O1 34 interacts with the spliceosome to …” — [[pdf-koag153-f4]]（`10.1093/plcell/koag153`，protein interaction）

### 2.2 免疫信号传导与活性氧

**规模** 68 条证据 / 51 篇文献；**构成** descriptive/observational(42)、protein interaction(11)、expression/regulation(9)、genetic perturbation(5)、DNA binding/regulation(1)；**因果层** 17 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Zea mays、Arabidopsis thaliana，反复出现的实体为SlERF26、MPK3、jasmonic acid、salicylic acid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（Bae et al., 2026 [[daily-42169378-f2]]；Bae et al., 2026 [[daily-42169378-f4]]；Wei et al., 2026 [[daily-42764577-f7]]）。
- **证据层级的张力**：17 条属于遗传扰动/蛋白互作/DNA 结合，51 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（Bae et al., 2026 [[daily-42169378-f2]]；[[daily-42960074-f4]]；[[daily-42829450-f2]]）。
- **可检验缺口**：表型关联、组学共现在本组缺证据；在补齐这些设计前，SlERF26、MPK3、jasmonic acid 与“免疫信号传导与活性氧”的方向性关系应作为待检验命题（Bae et al., 2026 [[daily-42169378-f2]]；Bae et al., 2026 [[daily-42169378-f4]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|---|---|
| Oryza sativa | 2 | 9 | 1 | 4 | 22 | 38 |
| Zea mays | 2 | 5 | 1 | 4 | 16 | 28 |
| Arabidopsis thaliana | 2 | 7 | 1 | 3 | 9 | 22 |
| Solanum lycopersicum | 3 | 7 | 0 | 3 | 9 | 22 |
| Nicotiana tabacum | 2 | 0 | 0 | 2 | 5 | 9 |

**基因实体（自动标注，前 5）**：SlERF26(3)、MPK3(3)、NYF1(2)、MPK6(2)、GH1(1)（标注覆盖 25/68）。

**化合物实体（自动标注，前 5）**：jasmonic acid(4)、salicylic acid(4)、ethylene(3)、sucrose(3)、phenylpropanoid(1)（标注覆盖 13/68）。

**代表断言（原文摘录，未改写）**

- “ABA promotes leaf senescence through a pathway distinct from ethylene signaling: activated SnRK2s phosphorylate not only ABFs (ABA RESPONSIVE ELEMENT-BINDING FACTORs) but also RAV1…” — [[ms-10-1186_s43897-026-00236-9-f6]]（`10.1186/s43897-026-00236-9`，protein interaction）
- “We propose that SbIMP-4 represents a prime target for functional validation through CRISPR/Cas9-mediated knockout, transgenic overexpression, or base editing approaches (Peng et al…” — [[ms-10-3389_fpls-2026-1941259-f7]]（`10.3389/fpls.2026.1941259`，genetic perturbation）
- “Such a specific structure enables H1 to bind to nucleosomes at their entry and exit sites, interact with linker DNA, and facilitate chromatin compaction.,,, Among species, the GH1 …” — [[daily-42169378-f2]]（`10.1080/15592324.2026.2677313`，protein interaction）

### 2.3 抗病基因与数量抗性

**规模** 1 条证据 / 1 篇文献；**构成** expression/regulation(1)；**因果层** 0 条（仅关联/描述，不得写因果）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Ficus carica，反复出现的实体为PRPS1；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[ms-10-1038_s41598-026-67627-2-f5]]）。
- **证据层级的张力**：本组 0 条因果级证据，全部 1 条为表达、组学或描述性；任何“调控/导致”表述都必须降级为待检验命题（[[ms-10-1038_s41598-026-67627-2-f5]]）。
- **可检验缺口**：遗传扰动、DNA 结合、蛋白互作、表型关联、组学共现在本组缺证据；在补齐这些设计前，PRPS1 与“抗病基因与数量抗性”的方向性关系应作为待检验命题（[[ms-10-1038_s41598-026-67627-2-f5]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 表达相关 | 合计 |
|---|---|---|
| Ficus carica | 1 | 1 |

**基因实体（自动标注，前 5）**：PRPS1(1)（标注覆盖 1/1）。

**代表断言（原文摘录，未改写）**

- “Previous studies have shown that purine biosynthesis is required for immune effector programs, including T-cell functional states, supporting an association between PRPS1-related p…” — [[ms-10-1038_s41598-026-67627-2-f5]]（`10.1038/s41598-026-67627-2`，expression/regulation）

### 2.4 非生物逆境响应

**规模** 210 条证据 / 109 篇文献；**构成** descriptive/observational(123)、expression/regulation(35)、protein interaction(20)、genetic perturbation(19)、omics/co-occurrence(6)、DNA binding/regulation(4)；**因果层** 43 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Zea mays、Arabidopsis thaliana，反复出现的实体为MsSCL28、HDA6、abscisic acid、lignin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[accumulation-of-tocopherols-and-transcriptional-regulation-f1]]；[[banana-manac1-activates-secondary-cell-wall-f6]]；Bae et al., 2026 [[daily-42169378-f3]]）。
- **证据层级的张力**：43 条属于遗传扰动/蛋白互作/DNA 结合，167 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[banana-manac1-activates-secondary-cell-wall-f6]]；[[daily-42958741-f6]]；[[daily-42755833-f4]]）。
- **可检验缺口**：本组七类证据均有覆盖，主要缺口从“类型缺失”转为“同一结论的独立复现与条件分层不足”，应以跨实验室重复和统一条件比较来检验（[[banana-manac1-activates-secondary-cell-wall-f6]]；[[daily-42958741-f6]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|---|
| Oryza sativa | 13 | 18 | 4 | 18 | 3 | 4 | 66 | 126 |
| Zea mays | 9 | 17 | 4 | 12 | 2 | 2 | 53 | 99 |
| Arabidopsis thaliana | 5 | 13 | 2 | 14 | 0 | 2 | 41 | 77 |
| Solanum lycopersicum | 6 | 4 | 2 | 12 | 1 | 0 | 29 | 54 |
| Triticum aestivum | 0 | 1 | 0 | 7 | 0 | 2 | 32 | 42 |

**基因实体（自动标注，前 5）**：MsSCL28(4)、HDA6(4)、PeCHYR1(4)、TaNRT1(3)、PtoCPK3(3)（标注覆盖 78/210）。

**化合物实体（自动标注，前 5）**：abscisic acid(6)、lignin(4)、ethylene(2)、melatonin(1)、serotonin(1)（标注覆盖 17/210）。

**标注一致性提示**：本组 2 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ref-15592324-2015-1011949-f5]]。

**代表断言（原文摘录，未改写）**

- “It can interact with other secondary metabolic pathways and work together with them to provide resistance to factors such as diseases, pests, cold, drought, UV, and nutrient stress…” — [[integration-of-metabolomics-and-transcriptomics-reveals-f8]]（`10.1093/hr/uhad277`，protein interaction）
- “We then obtained HDT4 T-DNA insertion line (hdt4-1) and explored its drought phenotype (S5B–S5D Fig) Fig We found that hdt4-1 was more drought tolerant than Col-0 (Fig 5D), and HDT…” — [[ref-journal-pgen-1010473-f7]]（`10.1371/journal.pgen.1010473`，genetic perturbation）
- “The interaction between a NAC domain TF Vascular-Related NAC-Domain7 (VND7) and a VND Interacting 2 (VNI2) TF contributes to the regulation of Coldregulated (Marquez-Garcıa et al.,…” — [[banana-manac1-activates-secondary-cell-wall-f6]]（`10.1111/pbi.14195`，protein interaction）

### 2.5 激素与免疫的权衡

**规模** 6 条证据 / 6 篇文献；**构成** descriptive/observational(5)、expression/regulation(1)；**因果层** 0 条（仅关联/描述，不得写因果）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Solanum lycopersicum、Zea mays、Oryza sativa，反复出现的实体为HMGB1、ethylene、jasmonic acid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（Triantafyllou et al., 2026 [[daily-42928643-f3]]；[[ms-10-1007_s44372-026-00770-2-f7]]；[[ms-10-1007_s44372-026-00844-1-f7]]）。
- **证据层级的张力**：本组 0 条因果级证据，全部 6 条为表达、组学或描述性；任何“调控/导致”表述都必须降级为待检验命题（Triantafyllou et al., 2026 [[daily-42928643-f3]]；[[ms-10-1007_s44372-026-00770-2-f7]]）。
- **可检验缺口**：遗传扰动、DNA 结合、蛋白互作、表型关联、组学共现在本组缺证据；在补齐这些设计前，HMGB1、ethylene、jasmonic acid 与“激素与免疫的权衡”的方向性关系应作为待检验命题（Triantafyllou et al., 2026 [[daily-42928643-f3]]；[[ms-10-1007_s44372-026-00770-2-f7]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|
| Solanum lycopersicum | 0 | 3 | 3 |
| Zea mays | 0 | 2 | 2 |
| Oryza sativa | 0 | 2 | 2 |
| Triticum aestivum | 0 | 1 | 1 |
| Capsicum annuum | 0 | 1 | 1 |

**基因实体（自动标注，前 5）**：HMGB1(1)（标注覆盖 1/6）。

**化合物实体（自动标注，前 5）**：ethylene(1)、jasmonic acid(1)（标注覆盖 1/6）。

**代表断言（原文摘录，未改写）**

- “Ethylene, jasmonic acid, and brassinosteroids further fine-tune stress responses including root growth under compacted or drying soils, growth-defence trade-offs, and stomatal and …” — [[ms-10-1007_s44372-026-00844-1-f7]]（`10.1007/s44372-026-00844-1`，descriptive/observational）
- “Such metabolic reprogramming of receiver plants plays a central role in plant–microbe interactions by priming plant defense responses against subsequent pathogen or herbivore attac…” — [[daily-42928643-f3]]（`10.1111/ppl.71160`，descriptive/observational）
- “Pyroptosis itself is sufficient to drive rapid HMGB1 release, even in the absence of priming, underscoring lytic death as the dominant determinant of HMGB1 liberation (Volchuk et a…” — [[ms-10-3389_fcell-2026-1814812-f1]]（`10.3389/fcell.2026.1814812`，expression/regulation）

### 2.6 微生物组与根际互作

**规模** 11 条证据 / 8 篇文献；**构成** descriptive/observational(8)、expression/regulation(2)、protein interaction(1)；**因果层** 1 条（可支撑有限机制表述）。

> 本组仅 1 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 10 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Oryza sativa，反复出现的实体为SgNIN、salicylic acid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[ms-10-1007_s00425-026-05140-6-f4]]；[[ms-10-1007_s10343-026-01353-7-f4]]；[[ms-10-1007_s10343-026-01353-7-f5]]）。
- **证据层级的张力**：1 条属于遗传扰动/蛋白互作/DNA 结合，10 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（；[[ms-10-1007_s10343-026-01353-7-f4]]）。
- **可检验缺口**：遗传扰动、DNA 结合、表型关联、组学共现在本组缺证据；在补齐这些设计前，SgNIN、salicylic acid 与“微生物组与根际互作”的方向性关系应作为待检验命题（[[ms-10-1007_s00425-026-05140-6-f4]]；[[ms-10-1007_s10343-026-01353-7-f4]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|
| Arabidopsis thaliana | 0 | 2 | 4 | 6 |
| Zea mays | 1 | 2 | 2 | 5 |
| Oryza sativa | 1 | 2 | 2 | 5 |
| Solanum lycopersicum | 1 | 0 | 2 | 3 |
| Glycine max | 0 | 0 | 3 | 3 |

**基因实体（自动标注，前 5）**：SgNIN(1)（标注覆盖 1/11）。

**化合物实体（自动标注，前 5）**：salicylic acid(1)（标注覆盖 1/11）。

**代表断言（原文摘录，未改写）**

- “In contrast, pathogen infection causes SAR, which is marked by the buildup of salicylic acid and long-range mobile signals that frequently interact with the microbiome structure in…” — [[ms-10-14719_pst-14917-f1]]（`10.14719/pst.14917`，protein interaction）
- “Conclusions: This study reveals that root nodule symbiosis in Stylosanthes guianensis underpins a multifaceted adaptation to low-phosphate stress, integrating enhanced symbiotic si…” — [[ms-10-1186_s13059-026-04130-x-f2]]（`10.1186/s13059-026-04130-x`，descriptive/observational）
- “Role of Endophytic Fungi in Plant Stress Tolerance Endophytes are essential for the stress tolerance and survival of some plants, if not all, in their natural habitat, owing to the…” — [[ms-10-1007_s10343-026-01353-7-f4]]（`10.1007/s10343-026-01353-7`，expression/regulation）

### 2.7 逆境记忆与表观调控

**规模** 20 条证据 / 15 篇文献；**构成** descriptive/observational(13)、protein interaction(3)、expression/regulation(2)、omics/co-occurrence(1)、DNA binding/regulation(1)；**因果层** 4 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Arabidopsis thaliana、Zea mays，反复出现的实体为LSD1、HD2B；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（Bae et al., 2026 [[daily-42169378-f1]]；Bae et al., 2026 [[daily-42169378-f2]]；Bae et al., 2026 [[daily-42169378-f5]]）。
- **证据层级的张力**：4 条属于遗传扰动/蛋白互作/DNA 结合，16 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（Bae et al., 2026 [[daily-42169378-f2]]；[[ref-s13059-017-1261-8-f1]]；[[ms-10-1007_s00418-026-02500-x-f7]]）。
- **可检验缺口**：遗传扰动、表型关联在本组缺证据；在补齐这些设计前，LSD1、HD2B 与“逆境记忆与表观调控”的方向性关系应作为待检验命题（Bae et al., 2026 [[daily-42169378-f1]]；Bae et al., 2026 [[daily-42169378-f2]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|
| Oryza sativa | 3 | 1 | 0 | 1 | 6 | 11 |
| Arabidopsis thaliana | 3 | 1 | 0 | 0 | 5 | 9 |
| Zea mays | 1 | 1 | 0 | 0 | 4 | 6 |
| Triticum aestivum | 2 | 0 | 0 | 0 | 3 | 5 |
| Ficus carica | 0 | 0 | 0 | 0 | 4 | 4 |

**基因实体（自动标注，前 5）**：LSD1(2)、HD2B(2)、GH1(1)、NLRP3(1)、HMGB1(1)（标注覆盖 6/20）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ref-s41576-019-0093-7-f1]]。

**代表断言（原文摘录，未改写）**

- “We show that MPK3 interacts directly with and phosphorylates the histone deacetylase HD2B, which has been shown to deacetylate the lysine 9 residue of histone 3 (H3K9), a modificat…” — [[ref-s13059-017-1261-8-f1]]（`10.1186/s13059-017-1261-8`，protein interaction）
- “It interacts with chromatin modifiers to influence nucleosome accessibility, thereby regulating transcriptional events.” — [[daily-42169378-f1]]（`10.1080/15592324.2026.2677313`，protein interaction）
- “(2012) shows that the lack of H3K56 acetylation causes a significant delay in the completion of replication after exposing cells to genotoxic agents such as methyl methanesulfonate…” — [[ms-10-1007_s00418-026-02500-x-f7]]（`10.1007/s00418-026-02500-x`，expression/regulation）

## 3. 跨子主题实体枢纽（自动统计）

下列实体在 **≥2 个子主题**中被独立证据提及。它们本身**不构成机制结论**，但说明该实体是本主题多条研究线的交叉点，值得优先核对证据层级。

| 基因 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| COOL1 | 3 | 4 | 免疫信号传导与活性氧、病原识别与免疫受体、非生物逆境响应 |
| HD2B | 3 | 4 | 免疫信号传导与活性氧、病原识别与免疫受体、逆境记忆与表观调控 |
| OsPRO1 | 3 | 3 | 免疫信号传导与活性氧、病原识别与免疫受体、非生物逆境响应 |
| SnRK2s | 3 | 3 | 免疫信号传导与活性氧、病原识别与免疫受体、非生物逆境响应 |
| NLR8 | 2 | 8 | 病原识别与免疫受体、非生物逆境响应 |
| HDA6 | 2 | 5 | 免疫信号传导与活性氧、非生物逆境响应 |
| MsSCL28 | 2 | 5 | 免疫信号传导与活性氧、非生物逆境响应 |
| SlERF26 | 2 | 5 | 免疫信号传导与活性氧、非生物逆境响应 |
| MPK3 | 2 | 4 | 免疫信号传导与活性氧、逆境记忆与表观调控 |
| NLRP3 | 2 | 4 | 病原识别与免疫受体、逆境记忆与表观调控 |

| 化合物 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| ethylene | 3 | 6 | 免疫信号传导与活性氧、激素与免疫的权衡、非生物逆境响应 |
| jasmonic acid | 3 | 6 | 免疫信号传导与活性氧、激素与免疫的权衡、非生物逆境响应 |
| abscisic acid | 2 | 7 | 病原识别与免疫受体、非生物逆境响应 |
| salicylic acid | 2 | 5 | 免疫信号传导与活性氧、微生物组与根际互作 |
| phenylpropanoid | 2 | 2 | 免疫信号传导与活性氧、非生物逆境响应 |
| terpenoid | 2 | 2 | 免疫信号传导与活性氧、非生物逆境响应 |

### 3.1 跨子主题受控叙述

- **交叉实体**：COOL1、HD2B、OsPRO1、SnRK2s、NLR8 等实体在 ≥2 个子主题中重复出现；这只能说明多条研究线指向同一候选，不能说明同一机制（[[accumulation-of-tocopherols-and-transcriptional-regulation-f1]]；[[accumulation-of-tocopherols-and-transcriptional-regulation-f3]]）。
- **层级不均**：因果层证据在子主题间分布不均，最高为“非生物逆境响应”（43 条），最低为“抗病基因与数量抗性”（0 条）；跨子主题比较结论强度前须先对齐这一差异。
- **共同缺口**：七类证据齐全，瓶颈是同一结论的独立复现与条件分层，而非证据类型。

## 4. 研究设计缺口矩阵（子主题 × 证据类型）

> 单元格为证据条数，`—` 表示该组合在本主题无证据。最后一列之后按行读：一行里若前三列全为 `—`，该子主题**没有任何因果层证据**。

| 子主题 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 |
|---|---|---|---|---|---|---|---|
| 病原识别与免疫受体 | 1 | 10 | 1 | 8 | 1 | 4 | 17 |
| 免疫信号传导与活性氧 | 5 | 11 | 1 | 9 | — | — | 42 |
| 抗病基因与数量抗性 | — | — | — | 1 | — | — | — |
| 非生物逆境响应 | 19 | 20 | 4 | 35 | 3 | 6 | 123 |
| 激素与免疫的权衡 | — | — | — | 1 | — | — | 5 |
| 微生物组与根际互作 | — | 1 | — | 2 | — | — | 8 |
| 逆境记忆与表观调控 | — | 3 | 1 | 2 | — | 1 | 13 |

**零因果层子主题（2/7）**：抗病基因与数量抗性、激素与免疫的权衡。

这些子主题目前只能产出相关性假说；若研究方案把它们写成“X 调控 Y”，属于超越证据的表达，须在方案中降级为待验证命题。

## 5. 可直接引用的因果级证据（自动筛选）

以下 155 条证据的实验设计属于扰动或直接互作，可作为机制论断的一手依据；引用时须核对原文的物种、组织与处理条件。

| 证据页 | DOI | 类型 | 断言（摘录） |
|---|---|---|---|
| [[banana-manac1-activates-secondary-cell-wall-f6]] | `10.1111/pbi.14195` | protein interaction | The interaction between a NAC domain TF Vascular-Related NAC-Domain7 (VND7) and a VND Interacting 2 (VNI2) TF contribute… |
| [[banana-manac1-activates-secondary-cell-wall-f7]] | `10.1111/pbi.14195` | protein interaction | The expression of Ma06_g28730 in postharvest banana peel was obviously upregulated under chilling stress (Figure 2d), an… |
| [[daily-42169378-f1]] | `10.1080/15592324.2026.2677313` | protein interaction | It interacts with chromatin modifiers to influence nucleosome accessibility, thereby regulating transcriptional events. |
| [[daily-42169378-f2]] | `10.1080/15592324.2026.2677313` | protein interaction | Such a specific structure enables H1 to bind to nucleosomes at their entry and exit sites, interact with linker DNA, and… |
| [[daily-42764577-f3]] | `10.1080/15592324.2026.2735211` | protein interaction | Under normal conditions, MYB3R-like proteins interact with rId2 methyltransferase to maintain the stability of WUS mRNA … |
| [[daily-42803725-f1]] | `10.3389/fmicb.2022.938784` | genetic perturbation | In this study, we found that the silencing of SsAGM1 significantly inhibited the hyphal growth of S. |
| [[daily-42803725-f3]] | `10.3389/fmicb.2022.938784` | genetic perturbation | We found that the tolerance of gene-silenced transformants to inhibitors of cell wall synthesis decreased significantly … |
| [[daily-42803725-f4]] | `10.3389/fmicb.2022.938784` | genetic perturbation | Subsequently, we found by quantitative analysis that the content of UDP-GlcNAc and chitin decreased significantly in SsA… |
| [[daily-42824406-f5]] | `10.1016/j.abiote.2026.100090` | protein interaction | However, less is known about how nitrogen metabolism interacts with salt-stress responses in wheat. |
| [[daily-42958741-f5]] | `10.1111/tpj.71197` | protein interaction | These kinase cascades phosphorylate and activate key upstream regulators, including ICE1 (Inducer of CBF Expression 1), … |
| [[daily-42958741-f6]] | `10.1111/tpj.71197` | DNA binding/regulation | EMSA and dualluciferase assays supported selected TFtarget interactions, while transgenic analyses identified ZmWRKY71 a… |
| [[daily-42959972-f2]] | `10.1016/j.fochx.2026.104670` | protein interaction | The antibacterial mechanism was attributed to the phenolic hydroxyl groups of TA, which can disrupt bacterial membrane i… |
| [[daily-42960074-f4]] | `10.1093/hr/uhag215` | genetic perturbation | Under drought stress, overexpression of SlERF26 reduced the accumulation of reactive oxygen species (ROS), including H₂O… |
| [[daily-42960074-f6]] | `10.1093/hr/uhag215` | protein interaction | CBF/DREB proteins bind to the dehydration-responsive element/C-repeat (DRE/CRT), featuring a core A/GCCGAC sequence, the… |
| [[daily-42960074-f7]] | `10.1093/hr/uhag215` | protein interaction | In contrast, ERF proteins specifically bind to the AGCCGCC motif, also referred to as the GCC-box or ethylene-responsive… |
| [[daily-42960124-f1]] | `10.1093/hr/uhag211` | DNA binding/regulation | Y1H and EMSA assay showed that MdMYB87 can also directly bind to the promoters of MdLBD16a and MdLBD21b ( D–F). |
| [[daily-42960124-f5]] | `10.1093/hr/uhag211` | genetic perturbation | In our grafting experiment, we found that when GL-3 scions grafted onto MsSCL28.5 -OE rootstocks (GL-3/OE-20) exhibited … |
| [[daily-42960124-f7]] | `10.1093/hr/uhag211` | DNA binding/regulation | MsSCL28.5 directly binds to the promoters of MdLBD16a and MdLBD21b, key genes regulating AR growth. |
| [[integration-of-metabolomics-and-transcriptomics-reveals-f8]] | `10.1093/hr/uhad277` | protein interaction | It can interact with other secondary metabolic pathways and work together with them to provide resistance to factors suc… |
| [[integrative-analysis-of-metabolome-and-transcriptome-f1]] | `10.1016/j.indcrop.2021.113823` | DNA binding/regulation | Paliurus, it is necessary to use biological techniques such as yeast two-hybrid and yeast one-hybrid methods to verify t… |

（另有 135 条未列出，可在 `evidence/` 按 evidence_type 过滤。）

## 6. 证据间的张力与矛盾（自动筛查）

未筛查到方向相反的表述。注意：这**不等于**结论一致——多数证据只报告单一方向的观察，缺少反证不等于已被重复验证。

## 7. 覆盖与代表性缺口

- **2 个子主题完全没有因果层证据**（抗病基因与数量抗性、激素与免疫的权衡）：这些方向目前只能写相关性。
- **单篇证据物种 12 个**（Coptis spp.、Panax spp.、Actinidia spp.、Cicer arietinum、Lactuca sativa…）：跨物种外推缺乏支撑。
- **549 条证据（63%）未命中任何子主题**：说明子主题词表覆盖不足，这部分证据目前无法进入结构性讨论。
- **证据类型以摘要级断言为主**：本知识库对多数文献仅收录摘要/图表级断言，无法支撑实验条件比较与因果推断；全文覆盖率是当前深度的上限约束。
- **文献元数据不全**：论文页 `year` / `journal` 字段覆盖率极低，因此本页不给出发表年份分布，也无法用年份评估时效性；frontmatter 的 `library_papers` 为历史手写值，与 tags 归一化统计相差数倍，**不可引用**。

## 8. 历史正文说明

本页 2026-11-03 之前的正文为人工/LLM 撰写，未与证据逐条对齐，含不可核的行内断言缺引用、格式残留与跨主题内容混入。该正文已原样归档至 `_review/synthesis_legacy_20261103`，保留供追溯，**不得再作为结论来源**。原“与大豆项目关联”的定性判断保留在 frontmatter 的 `soybean_relevance` 字段，其论证过程同样需重新取证。

## 9. 行内引用密度自检

本页正文 4285 个中文字符，行内证据链接 95 处，密度 **11.1 处/500 字**（目标 ≥1）。链接指向证据页，不直接指向出版社；引用前须沿证据页回到原文核对。
