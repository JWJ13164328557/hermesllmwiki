---
title: "代谢与天然产物 — Synthesis"
created: 2026-06-01
total_evidence: 1048
total_papers: 264
library_papers: 858  # 全库按themes归类该主题文献数
type: synthesis
body_status: rebuilt-2026-11-03
tags: [synthesis, metabolism]


soybean_relevance: ⭐中
legacy_archive: _review/synthesis_legacy_20261103/metabolism-natural-products.md
rebuild_rule: evidence-fields-only; no-cross-evidence-inference
rebuild_version: v3

---
# 代谢与天然产物 知识综合（证据重建版 v3）

<!-- AUTO-EVIDENCE-STRENGTH:START -->

## 证据覆盖与强度（自动统计，可复算）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据条目 | 1048 | 本主题归属的证据对象数 |
| 独立论文 | 264 | 去重后的 PMID/DOI 数 |
| 平均每篇证据数 | 3.97 | <1.0 说明多数论文只贡献 1 条结论 |
| 单条证据论文占比 | 28% | 越高说明"每篇论文一个结论"，系统性弱 |
| 主要物种 | Arabidopsis thaliana(360)、Oryza sativa(357)、Solanum lycopersicum(261)、Zea mays(249)、Nicotiana tabacum(156)、Citrus spp.(114) | 物种过度集中则外推性受限 |
| 证据类型 | descriptive/observational 681；protein interaction 112；expression/regulation 109；genetic perturbation 48；omics/co-occurrence 47；DNA binding/regulation 41 | 表达/关联类居多时，因果结论需打折扣 |

> 归属依据：`themes.py` 标签别名表（高置信）+ 关键词兜底（低置信）。本段由脚本生成，不构成结论；结论性文字须回原文核对。

### 可复核证据索引（前 12 条，按断言长度）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `daily-42967137-f2` | 10.1093/hr/uhag234 | Overexpression of NtMYB1 and NtMYB1 / NtbZIP53 in transgenic narcissus upregulated the exp |
| `daily-42204672-f5` | 10.1186/s12870-026-09089-2 | 1C), the changes in the scopoletin content of the four overexpression-positive lines were  |
| `the-slgras9slzhd17-transcriptional-cascade-regulates-chlorop-f2` | 10.1111/nph.19530 | We show that SlGRAS9 is highly expressed in tomato fruit and knockout or downregulation of |
| `ms-10-3389_fpls-2026-1941259-f7` | 10.3389/fpls.2026.1941259 | We propose that SbIMP-4 represents a prime target for functional validation through CRISPR |
| `daily-42967137-f7` | 10.1093/hr/uhag234 | The tiny-plant phenotype of the oeNtMYB1 narcissus bulb and Arabidopsis partially recovere |
| `integrated-metabolomic-and-transcriptomic-analysis-reveals-f5` | 10.3390/ijms22168751 | In summary, EsMYB90 could strikingly increase the level of flavonoid metabolites via modul |
| `oslesv-and-osesv1-promote-transitory-and-f2` | 10.1016/j.xplc.2024.100893 | Taken together, our data suggest that OsLESV and OsESV1 play an important role in 181 tran |
| `daily-42803725-f4` | 10.3389/fmicb.2022.938784 | Subsequently, we found by quantitative analysis that the content of UDP-GlcNAc and chitin  |
| `a-transcriptional-cascade-mediated-by-two-f8` | 10.1111/jipb.13650 | Knockout of SlAP2c in two tomato cultivars resulted in greater accumulation of carotenoids |
| `daily-42803725-f3` | 10.3389/fmicb.2022.938784 | We found that the tolerance of gene-silenced transformants to inhibitors of cell wall synt |
| `sel-advs-75436-f7` | 10.1002/advs.75436 | Collectively, these findings indicate that the mutant’s SAinsensitive phenotype primarily  |
| `the-mir156spl12-module-orchestrates-fruit-colour-f10` | 10.1111/pbi.14193 | As illustrated in Figure 3d, the overexpression of VcSPL12 resulted in the transcriptional |

### 证据语义分层

| 证据类型 | 条目数 | 可支持的推断强度 |
|---|---:|---|
| genetic perturbation | 48 | 遗传因果（扰动后表型/表达改变） |
| protein interaction | 112 | 物理互作（Co-IP/Y2H/BiFC/pull-down） |
| DNA binding/regulation | 41 | 直接调控（ChIP/EMSA/启动子报告） |
| expression/regulation | 109 | 表达相关（转录组/qPCR，不能单独推因果） |
| phenotypic/association | 10 | 表型关联（GWAS/QTL/自然变异/田间） |
| omics/co-occurrence | 47 | 组学共现（单细胞簇/共表达网络，非调控） |
| descriptive/observational | 681 | 描述性/背景陈述（未报告可核验的实验设计） |

> 读法：`genetic perturbation` / `protein interaction` / `DNA binding/regulation` 可支持因果或直接调控；`expression/regulation` 与 `omics/co-occurrence` 只能提出假说，不能单独证明调控或因果。

### 遗传扰动类证据（仅高置信规则命中，前 5 条；仍须回原文核实）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `daily-42967137-f2` | 10.1093/hr/uhag234 | Overexpression of NtMYB1 and NtMYB1 / NtbZIP53 in transgenic narcissus upregulated the expression of |
| `daily-42204672-f5` | 10.1186/s12870-026-09089-2 | 1C), the changes in the scopoletin content of the four overexpression-positive lines were consistent |
| `ms-10-3389_fpls-2026-1941259-f7` | 10.3389/fpls.2026.1941259 | We propose that SbIMP-4 represents a prime target for functional validation through CRISPR/Cas9-medi |
| `daily-42967137-f7` | 10.1093/hr/uhag234 | The tiny-plant phenotype of the oeNtMYB1 narcissus bulb and Arabidopsis partially recovered after 4  |
| `sel-advs-75436-f7` | 10.1002/advs.75436 | Collectively, these findings indicate that the mutant’s SAinsensitive phenotype primarily reflects r |

### 正文状态

> frontmatter 标记 `body_status: rebuilt-*` 的页面，其子主题正文由 `rebuild_synthesis_body.py` 按本页证据确定性重建；本自动段是该快照的统计摘要。未标记的页面保留历史正文，机制性表述须逐条回原文核对，不得仅凭本页引用。

<!-- AUTO-EVIDENCE-STRENGTH:END -->

> 本页正文于 2026-11-03 由 `rebuild_synthesis_body.py` 从 **1048 条证据对象 / 264 篇文献**确定性重建：所有陈述均可回溯到下列证据页；英文为原文摘录，未经改写；不含跨证据的推测性归纳。历史人工正文已归档至 `_review/synthesis_legacy_20261103`，不再作为本页结论来源。
>
> 阅读约定：`遗传扰动` / `蛋白互作` / `DNA 结合` 三类证据才支持“因果”或“直接调控”的表述；`表达相关` 与 `组学共现` 只能提出关联性假说。

## 0. 综述提要（受控生成）

本主题当前纳入 **1048 条证据 / 264 篇文献**。规则判定为因果或直接调控的 **201 条（19.2%）**；剔除方法描述、相关性措辞与无基因实体标注的条目后，可用于提要的 **111 条**。可判定程度最高的结论集中在PpbZIP44、SlAP2c、AcbHLH144：Overexpression of PpbZIP44 decreased the TCA cycle intermediate contents (e.g.（[[a-pear-s1-bzip-transcription-factor-ppbzip44-f6]]）；Knockout of SlAP2c in two tomato cultivars resulted in greater accumulation of carotenoids, particularly lycopene, while overexpression of S…（[[a-transcriptional-cascade-mediated-by-two-f8]]）；Overexpression of AcbHLH144 decreased phenolic accumulation in pineapple To check whether AcbHLH144 TF functions in regulating phenolic bios…（[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f4]]）。研究重心位于“次生代谢物生物合成途径”（311 条证据，占 30%）。证据的物种分布以 Oryza sativa 为首（378 条，36%）。七类证据均有覆盖，主要瓶颈从“类型缺失”转为“同一结论的独立复现不足”。阅读时须区分两类陈述：因果级证据支撑的“已证机制”，以及表达/组学/描述性证据提示的“候选关联”；后者不得改写成调控或因果。

> 提要由脚本按证据类型与实体计数生成，不含跨证据的机制外推；逐条依据见第 2–3 节。

## 1. 主题概览（自动统计）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据对象 | 1048 | 本主题归属的证据条目数 |
| 独立文献（DOI/PMID 去重） | 264 | 去重后的论文数 |
| 平均每篇证据数 | 3.97 | 接近 1.0 说明每篇论文只贡献一条结论，系统性弱 |
| 单条证据论文占比 | 28%（75/264） | 越高说明证据碎片化越严重 |
| 证据类型构成 | descriptive/observational(681)、protein interaction(112)、expression/regulation(109)、genetic perturbation(48)、omics/co-occurrence(47)、DNA binding/regulation(41)、phenotypic/association(10) | 描述性占多数时机制结论需打折扣 |
| 类型标注置信度 | low(741)、medium(279)、high(28) | 低置信度标注须回原文核对 |
| 主要物种 | Oryza sativa(378)、Arabidopsis thaliana(377)、Solanum lycopersicum(269)、Zea mays(267)、Nicotiana tabacum(172)、Citrus spp.(114) | 物种过度集中则外推性受限 |
| 子主题覆盖 | 7/7（证据 <5 条的 0 个） | 覆盖缺口见第 7 节 |
| 未命中任何子主题的证据 | 510（49%） | 占比高说明子主题词表或证据文本需扩表 |

因果级证据共 **201 条**，占本主题证据的 **19.2%**。这一比例决定本主题哪些结论可以写成机制，哪些只能写成相关性。

物种主导度：**Oryza sativa** 出现在 378 条证据（36%）。分布较分散，单物种主导风险较低，但需注意各物种证据层级是否可比。

## 2. 子主题分解（按证据重建）

> 一条证据可同时命中多个子主题（共 167 条跨组），因此各子主题计数之和大于总证据数。物种×类型交叉表只统计已标注字段，空单元格表示该组合无证据，不等于不存在相应生物学过程。凡“因果层 0 条”的子主题，其代表断言只能读作相关性，不得改写为调控或因果。

### 2.1 次生代谢物生物合成途径

**规模** 311 条证据 / 172 篇文献；**构成** descriptive/observational(199)、expression/regulation(38)、protein interaction(28)、genetic perturbation(15)、omics/co-occurrence(15)、DNA binding/regulation(14)；**因果层** 57 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Solanum lycopersicum，反复出现的实体为PbrNSC、AcbHLH144、flavonoid、anthocyanin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f2]]；[[a-pear-s1-bzip-transcription-factor-ppbzip44-f1]]；[[a-transcriptional-cascade-mediated-by-two-f10]]）。
- **证据层级的张力**：57 条属于遗传扰动/蛋白互作/DNA 结合，254 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f4]]；[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f6]]；[[alfalfa-cadmium-sc-multiomics-f7]]）。
- **可检验缺口**：本组七类证据均有覆盖，主要缺口从“类型缺失”转为“同一结论的独立复现与条件分层不足”，应以跨实验室重复和统一条件比较来检验（[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f4]]；[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f6]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 6 | 13 | 5 | 18 | 1 | 3 | 71 | 117 |
| Oryza sativa | 6 | 12 | 4 | 10 | 0 | 4 | 74 | 110 |
| Solanum lycopersicum | 4 | 12 | 4 | 7 | 1 | 2 | 45 | 75 |
| Zea mays | 5 | 9 | 4 | 7 | 0 | 2 | 42 | 69 |
| Nicotiana tabacum | 6 | 4 | 3 | 6 | 0 | 4 | 41 | 64 |

**基因实体（自动标注，前 5）**：PbrNSC(6)、AcbHLH144(4)、PbrARF13(4)、IbWRKY24(4)、ERF109(4)（标注覆盖 120/311）。

**化合物实体（自动标注，前 5）**：flavonoid(55)、anthocyanin(26)、auxin(15)、lignin(15)、phenylpropanoid(15)（标注覆盖 172/311）。

**标注一致性提示**：本组 2 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[integrated-analysis-of-the-metabolome-and-f4]]。

**代表断言（原文摘录，未改写）**

- “It can interact with other secondary metabolic pathways and work together with them to provide resistance to factors such as diseases, pests, cold, drought, UV, and nutrient stress…” — [[integration-of-metabolomics-and-transcriptomics-reveals-f8]]（`10.1093/hr/uhad277`，protein interaction）
- “Overexpression of NtMYB1 and NtMYB1 / NtbZIP53 in transgenic narcissus upregulated the expression of upstream genes NtKS1 and NtGA20ox in the GA biosynthesis pathway; however, NtMY…” — [[daily-42967137-f2]]（`10.1093/hr/uhag234`，genetic perturbation）
- “PbRR9-like directly activates the expression of the auxin biosynthesis gene indole-3- pyruvate monooxygenase 4 (PbYUC4) to increase the content of IAA (auxin) while directly inhibi…” — [[gibberellin-biosynthesis-is-required-for-cppu-induced-f2]]（`10.1093/hr/uhad084`，DNA binding/regulation）

### 2.2 转录调控与代谢工程

**规模** 146 条证据 / 56 篇文献；**构成** descriptive/observational(55)、protein interaction(51)、genetic perturbation(13)、DNA binding/regulation(13)、expression/regulation(11)、omics/co-occurrence(3)；**因果层** 77 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Arabidopsis thaliana、Nicotiana tabacum，反复出现的实体为VvMYBA1、AcbHLH144、anthocyanin、flavonoid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f10]]；[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f2]]；[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f4]]）。
- **证据层级的张力**：77 条属于遗传扰动/蛋白互作/DNA 结合，69 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f4]]；[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f5]]；[[cmnac25-targets-cmmyb6-to-positively-regulate-f5]]）。
- **可检验缺口**：表型关联在本组缺证据；在补齐这些设计前，VvMYBA1、AcbHLH144、anthocyanin 与“转录调控与代谢工程”的方向性关系应作为待检验命题（[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f10]]；[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f2]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|
| Oryza sativa | 2 | 27 | 7 | 2 | 1 | 27 | 66 |
| Arabidopsis thaliana | 1 | 26 | 6 | 6 | 2 | 23 | 64 |
| Nicotiana tabacum | 6 | 10 | 3 | 3 | 1 | 21 | 44 |
| Zea mays | 3 | 20 | 6 | 0 | 0 | 15 | 44 |
| Solanum lycopersicum | 1 | 17 | 4 | 2 | 1 | 12 | 37 |

**基因实体（自动标注，前 5）**：VvMYBA1(8)、AcbHLH144(5)、PbrNSC(5)、WRKY33(5)、HSP81(5)（标注覆盖 126/146）。

**化合物实体（自动标注，前 5）**：anthocyanin(30)、flavonoid(15)、lignin(7)、phenolic(6)、ethylene(6)（标注覆盖 68/146）。

**标注一致性提示**：本组 2 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[integrated-analysis-of-the-metabolome-and-f4]]。

**代表断言（原文摘录，未改写）**

- “An MBW complex formed by the CmMYB6-CmbHLH2 protein complex is crucial for activating anthocyanin accumulation in chrysanthemum, we have known that CmNAC25 directly binds to the pr…” — [[cmnac25-targets-cmmyb6-to-positively-regulate-f1]]（`10.1186/s12915-023-01719-7`，DNA binding/regulation）
- “Mechanistically, the SnRK2 (SNF1-related kinase 2) family plays a pivotal role in transducing ABA signals and these kinases phosphorylate downstream substrates, including ABA-respo…” — [[ms-10-1186_s43897-026-00236-9-f1]]（`10.1186/s43897-026-00236-9`，protein interaction）
- “Activated ethylene signaling can also reduce levels of bioactive GAs by inhibiting GA biosynthesis enzymes such as GA20ox (Achard et al., 2007), and the ethylene-regulated transcri…” — [[ms-10-3389_fpls-2026-1905836-f3]]（`10.3389/fpls.2026.1905836`，protein interaction）

### 2.3 代谢物运输与储存

**规模** 103 条证据 / 70 篇文献；**构成** descriptive/observational(54)、genetic perturbation(18)、expression/regulation(11)、protein interaction(10)、omics/co-occurrence(6)、DNA binding/regulation(3)；**因果层** 31 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Arabidopsis thaliana、Solanum lycopersicum，反复出现的实体为IbWRKY24、PgHMGR2、anthocyanin、flavonoid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[a-pear-s1-bzip-transcription-factor-ppbzip44-f3]]；[[a-pear-s1-bzip-transcription-factor-ppbzip44-f5]]；[[a-transcriptional-cascade-mediated-by-two-f10]]）。
- **证据层级的张力**：31 条属于遗传扰动/蛋白互作/DNA 结合，72 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[a-transcriptional-cascade-mediated-by-two-f8]]；[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f4]]；[[daily-42204669-f1]]）。
- **可检验缺口**：本组七类证据均有覆盖，主要缺口从“类型缺失”转为“同一结论的独立复现与条件分层不足”，应以跨实验室重复和统一条件比较来检验（[[a-transcriptional-cascade-mediated-by-two-f8]]；[[acbhlh144-transcription-factor-negatively-regulates-phenolic-f4]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|---|
| Oryza sativa | 3 | 5 | 1 | 7 | 0 | 0 | 23 | 39 |
| Arabidopsis thaliana | 2 | 5 | 1 | 4 | 0 | 1 | 18 | 31 |
| Solanum lycopersicum | 7 | 3 | 1 | 2 | 1 | 0 | 11 | 25 |
| Nicotiana tabacum | 4 | 4 | 1 | 2 | 0 | 2 | 10 | 23 |
| Zea mays | 2 | 3 | 1 | 1 | 0 | 0 | 13 | 20 |

**基因实体（自动标注，前 5）**：IbWRKY24(4)、PgHMGR2(3)、PgDXS2(3)、SlAP2c(2)、AcbHLH144(2)（标注覆盖 56/103）。

**化合物实体（自动标注，前 5）**：anthocyanin(13)、flavonoid(10)、phenolic(5)、carotenoid(4)、auxin(4)（标注覆盖 55/103）。

**代表断言（原文摘录，未改写）**

- “We show that SlGRAS9 is highly expressed in tomato fruit and knockout or downregulation of this gene via CRISPR/Cas9 genome editing and RNA interfer- ence approaches, respectively,…” — [[the-slgras9slzhd17-transcriptional-cascade-regulates-chlorop-f2]]（`10.1111/nph.19530`，genetic perturbation）
- “Activated SnRK2s phosphorylate downstream transcription factors, including ABF/AREB (ABA-responsive element binding factors) thereby promoting the transcription of ABA-responsive g…” — [[ms-10-3389_fpls-2026-1903199-f3]]（`10.3389/fpls.2026.1903199`，protein interaction）
- “Knockout of SlAP2c in two tomato cultivars resulted in greater accumulation of carotenoids, particularly lycopene, while overexpression of SlAP2c driven by the ripening‐ speciﬁc pr…” — [[a-transcriptional-cascade-mediated-by-two-f8]]（`10.1111/jipb.13650`，genetic perturbation）

### 2.4 品质形成与营养成分

**规模** 119 条证据 / 61 篇文献；**构成** descriptive/observational(63)、protein interaction(17)、expression/regulation(12)、genetic perturbation(10)、omics/co-occurrence(8)、DNA binding/regulation(7)；**因果层** 34 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Malus domestica、Solanum lycopersicum，反复出现的实体为VvMYBA1、MdbZIP44、anthocyanin、starch；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[a-pear-s1-bzip-transcription-factor-ppbzip44-f3]]；[[a-pear-s1-bzip-transcription-factor-ppbzip44-f5]]；[[cmnac25-targets-cmmyb6-to-positively-regulate-f1]]）。
- **证据层级的张力**：34 条属于遗传扰动/蛋白互作/DNA 结合，85 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[cmnac25-targets-cmmyb6-to-positively-regulate-f1]]；[[cmnac25-targets-cmmyb6-to-positively-regulate-f2]]；Zhenghai et al., 2026 [[daily-42926806-f1]]）。
- **可检验缺口**：本组七类证据均有覆盖，主要缺口从“类型缺失”转为“同一结论的独立复现与条件分层不足”，应以跨实验室重复和统一条件比较来检验（[[cmnac25-targets-cmmyb6-to-positively-regulate-f1]]；[[cmnac25-targets-cmmyb6-to-positively-regulate-f2]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|---|
| Oryza sativa | 1 | 8 | 3 | 4 | 0 | 1 | 17 | 34 |
| Malus domestica | 3 | 6 | 4 | 4 | 0 | 1 | 15 | 33 |
| Solanum lycopersicum | 4 | 6 | 0 | 3 | 1 | 1 | 17 | 32 |
| Zea mays | 2 | 7 | 5 | 1 | 0 | 2 | 12 | 29 |
| Arabidopsis thaliana | 1 | 6 | 5 | 1 | 1 | 2 | 13 | 29 |

**基因实体（自动标注，前 5）**：VvMYBA1(5)、MdbZIP44(4)、VvSBP8(4)、VvWRKY5(4)、CmbHLH2(3)（标注覆盖 52/119）。

**化合物实体（自动标注，前 5）**：anthocyanin(50)、starch(13)、flavonoid(9)、sucrose(3)、carotenoid(2)（标注覆盖 71/119）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[integrated-metabolomic-and-transcriptomic-analysis-reveals-f1]]。

**代表断言（原文摘录，未改写）**

- “Combined genome-wide transcriptomic proﬁling and promoter-binding experiments unveiled a complex mechanism in which the SlGRAS9/SlZHD17 regulatory module modulates the expression o…” — [[the-slgras9slzhd17-transcriptional-cascade-regulates-chlorop-f8]]（`10.1111/nph.19530`，protein interaction）
- “Found that the reason for white appearance of ‘Jinba’ at the blooming stage was that the R3 MYB transcription factor CmMYB#7, which can interact with CmbHLH2, disrupted the MBW pro…” — [[cmnac25-targets-cmmyb6-to-positively-regulate-f2]]（`10.1186/s12915-023-01719-7`，protein interaction）
- “Taken together, our data suggest that OsLESV and OsESV1 play an important role in 181 transitory starch biosynthesis in rice leaves, and that OsLESV and OsESV1 may have partially 1…” — [[oslesv-and-osesv1-promote-transitory-and-f2]]（`10.1016/j.xplc.2024.100893`，genetic perturbation）

### 2.5 酶学与催化机制

**规模** 41 条证据 / 37 篇文献；**构成** descriptive/observational(27)、protein interaction(5)、DNA binding/regulation(3)、omics/co-occurrence(2)、genetic perturbation(2)、expression/regulation(2)；**因果层** 10 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Solanum lycopersicum，反复出现的实体为MdbZIP44、SlAP2c、carotenoid、sucrose；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[a-transcriptional-cascade-mediated-by-two-f10]]；[[analysis-of-lncrna43234-associated-cerna-network-reveals-f1]]；[[cmnac25-targets-cmmyb6-to-positively-regulate-f6]]）。
- **证据层级的张力**：10 条属于遗传扰动/蛋白互作/DNA 结合，31 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[cmnac25-targets-cmmyb6-to-positively-regulate-f6]]；[[mdbzip44mdcprf2-likemdα-gp2-regulate-starch-and-sugar-metabo-f3]]；Luo et al., 2026 [[daily-42959494-f8]]）。
- **可检验缺口**：表型关联在本组缺证据；在补齐这些设计前，MdbZIP44、SlAP2c、carotenoid 与“酶学与催化机制”的方向性关系应作为待检验命题（[[a-transcriptional-cascade-mediated-by-two-f10]]；[[analysis-of-lncrna43234-associated-cerna-network-reveals-f1]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 0 | 2 | 2 | 1 | 1 | 11 | 17 |
| Oryza sativa | 0 | 2 | 2 | 1 | 1 | 7 | 13 |
| Solanum lycopersicum | 2 | 0 | 1 | 1 | 0 | 6 | 10 |
| Zea mays | 0 | 2 | 2 | 0 | 0 | 4 | 8 |
| Glycine max | 0 | 0 | 0 | 0 | 0 | 6 | 6 |

**基因实体（自动标注，前 5）**：MdbZIP44(2)、SlAP2c(1)、CmDFR(1)、CmNAC25(1)、WZM6(1)（标注覆盖 17/41）。

**化合物实体（自动标注，前 5）**：carotenoid(3)、sucrose(3)、anthocyanin(2)、flavonoid(2)、phenolic(2)（标注覆盖 16/41）。

**代表断言（原文摘录，未改写）**

- “In this 412 study, we found that OsLESV and OsESV1 directly interact with GBSSI, GBSSII, and PPDKB, and 413 the transcript levels, protein abundance, and enzymatic activities of GB…” — [[oslesv-and-osesv1-promote-transitory-and-f4]]（`10.1016/j.xplc.2024.100893`，protein interaction）
- “Specifically, AtNAP, a well-characterized NAC transcription factor, can directly bind to the promoter of AAO3 (ALDEHYDE OXIDASE 3), a key enzyme in ABA biosynthesis, thereby enhanc…” — [[ms-10-1186_s43897-026-00236-9-f5]]（`10.1186/s43897-026-00236-9`，DNA binding/regulation）
- “These compounds mainly belong to the classes of flavonols, phenolic acids, and isoflavonoids, all known for their high antioxidant activity and ability to interact with biological …” — [[ms-10-1007_s11101-026-10261-7-f1]]（`10.1007/s11101-026-10261-7`，protein interaction）

### 2.6 多组学解析代谢网络

**规模** 28 条证据 / 25 篇文献；**构成** omics/co-occurrence(20)、descriptive/observational(7)、DNA binding/regulation(1)；**因果层** 1 条（可支撑有限机制表述）。

> 本组仅 1 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 27 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Nicotiana tabacum、Oryza sativa，反复出现的实体为SlNOR、IbWRKY24、flavonoid、anthocyanin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[daily-42135064-f5]]；[[daily-42204672-f2]]；[[daily-42298774-f5]]）。
- **证据层级的张力**：1 条属于遗传扰动/蛋白互作/DNA 结合，27 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[ethylene-responsive-vvierf003-modulates-glycosylated-monoter-f4]]；[[daily-42135064-f5]]）。
- **可检验缺口**：遗传扰动、蛋白互作、表达相关、表型关联在本组缺证据；在补齐这些设计前，SlNOR、IbWRKY24、flavonoid 与“多组学解析代谢网络”的方向性关系应作为待检验命题（[[daily-42135064-f5]]；[[daily-42204672-f2]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | DNA 结合 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|
| Arabidopsis thaliana | 1 | 4 | 3 | 8 |
| Nicotiana tabacum | 0 | 4 | 3 | 7 |
| Oryza sativa | 0 | 6 | 0 | 6 |
| Zea mays | 1 | 2 | 1 | 4 |
| Glycine max | 0 | 2 | 2 | 4 |

**基因实体（自动标注，前 5）**：SlNOR(1)、IbWRKY24(1)、VviERF003(1)、VviGT14(1)（标注覆盖 3/28）。

**化合物实体（自动标注，前 5）**：flavonoid(3)、anthocyanin(2)、carotenoid(1)、auxin(1)、lignin(1)（标注覆盖 8/28）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ms-10-3389_fpls-2026-1827862-f5]]。

**代表断言（原文摘录，未改写）**

- “Result VviERF003 and VviGT14 exhibit co-expression patterns Our prior research indicated that VviERF003 binds to the promoter of VviGT14 under DNA pull-down [27].” — [[ethylene-responsive-vvierf003-modulates-glycosylated-monoter-f4]]（`10.1093/hr/uhae065`，DNA binding/regulation）
- “It mainly targets flavonoids (e.g., apigenin) and, by catalyzing the 6-hydroxylation reaction, not only directly participates in the structural modification of flavonoids but also …” — [[daily-42204672-f2]]（`10.1186/s12870-026-09089-2`，descriptive/observational）
- “Understanding the metabolic shifts during the transition from healthy wood to highly resinous tissue is crucial for identifying the molecular markers of high-quality “Dragon’s Bloo…” — [[ms-10-3389_fmolb-2026-1795393-f5]]（`10.3389/fmolb.2026.1795393`，omics/co-occurrence）

### 2.7 逆境代谢重编程

**规模** 13 条证据 / 7 篇文献；**构成** descriptive/observational(11)、protein interaction(1)、expression/regulation(1)；**因果层** 1 条（可支撑有限机制表述）。

> 本组仅 1 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 12 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Nicotiana tabacum、Solanum lycopersicum、Arabidopsis thaliana，反复出现的实体为VvWRKY5、ASA1、auxin、anthocyanin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[ms-10-1007_s11084-026-09761-5-f3]]；[[ms-10-1007_s11084-026-09761-5-f8]]；[[ms-10-25081_jp-2026-v18-9950-f4]]）。
- **证据层级的张力**：1 条属于遗传扰动/蛋白互作/DNA 结合，12 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（；[[ms-10-1007_s11084-026-09761-5-f8]]）。
- **可检验缺口**：遗传扰动、DNA 结合、表型关联、组学共现在本组缺证据；在补齐这些设计前，VvWRKY5、ASA1、auxin 与“逆境代谢重编程”的方向性关系应作为待检验命题（[[ms-10-1007_s11084-026-09761-5-f3]]；[[ms-10-1007_s11084-026-09761-5-f8]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|
| Nicotiana tabacum | 0 | 0 | 8 | 8 |
| Solanum lycopersicum | 1 | 1 | 5 | 7 |
| Arabidopsis thaliana | 0 | 0 | 7 | 7 |
| Oryza sativa | 1 | 1 | 2 | 4 |
| Glycine max | 1 | 1 | 1 | 3 |

**基因实体（自动标注，前 5）**：VvWRKY5(2)、ASA1(1)、ERF109(1)、VvMYBA1(1)（标注覆盖 3/13）。

**化合物实体（自动标注，前 5）**：auxin(2)、anthocyanin(2)、phenylpropanoid(1)（标注覆盖 5/13）。

**代表断言（原文摘录，未改写）**

- “Microbial elicitors molecules secreted by bacteria and fungi bind to plant cell receptors and trigger signaling pathways that induce synthesis of terpenoids, pheno lic acids, and f…” — [[ms-10-1007_s11084-026-09761-5-f3]]（`10.1007/s11084-026-09761-5`，protein interaction）
- “Here we found that reactive oxygen species (ROS) are rapidly generated at the excision site as a woundinduced signal and propagated throughout the hypocotyl cutting after excision …” — [[ref-jipb-12870-f4]]（`10.1111/jipb.12870`，descriptive/observational）
- “Collectively, our findings show that VvWRKY5 plays crucial roles in wounding-induced anthocyanin synthesis in grape and elucidates the transcriptional regulatory mechanism of wound…” — [[vvwrky5-positively-regulates-wounding-induced-anthocyanin-ac-f1]]（`10.1093/hr/uhae083`，descriptive/observational）

## 3. 跨子主题实体枢纽（自动统计）

下列实体在 **≥2 个子主题**中被独立证据提及。它们本身**不构成机制结论**，但说明该实体是本主题多条研究线的交叉点，值得优先核对证据层级。

| 基因 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| VvMYBA1 | 5 | 17 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程、逆境代谢重编程 |
| CmNAC25 | 5 | 7 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程、酶学与催化机制 |
| IbWRKY24 | 4 | 13 | 代谢物运输与储存、多组学解析代谢网络、次生代谢物生物合成途径、转录调控与代谢工程 |
| VvWRKY5 | 4 | 12 | 代谢物运输与储存、品质形成与营养成分、转录调控与代谢工程、逆境代谢重编程 |
| LhWRKY44 | 4 | 11 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程 |
| VvSBP8 | 4 | 10 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程 |
| EsMYB90 | 4 | 9 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程 |
| CmbHLH2 | 4 | 8 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程 |
| ERF109 | 4 | 8 | 代谢物运输与储存、次生代谢物生物合成途径、转录调控与代谢工程、逆境代谢重编程 |
| CmMYB6 | 4 | 7 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程 |

| 化合物 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| anthocyanin | 7 | 125 | 代谢物运输与储存、品质形成与营养成分、多组学解析代谢网络、次生代谢物生物合成途径、转录调控与代谢工程、逆境代谢重编程、酶学与催化机制 |
| flavonoid | 6 | 94 | 代谢物运输与储存、品质形成与营养成分、多组学解析代谢网络、次生代谢物生物合成途径、转录调控与代谢工程、酶学与催化机制 |
| auxin | 6 | 25 | 代谢物运输与储存、多组学解析代谢网络、次生代谢物生物合成途径、转录调控与代谢工程、逆境代谢重编程、酶学与催化机制 |
| phenolic | 5 | 25 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程、酶学与催化机制 |
| ethylene | 5 | 20 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程、酶学与催化机制 |
| phenylpropanoid | 5 | 20 | 代谢物运输与储存、品质形成与营养成分、次生代谢物生物合成途径、转录调控与代谢工程、逆境代谢重编程 |

### 3.1 跨子主题受控叙述

- **交叉实体**：VvMYBA1、CmNAC25、IbWRKY24、VvWRKY5、LhWRKY44 等实体在 ≥2 个子主题中重复出现；这只能说明多条研究线指向同一候选，不能说明同一机制（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f2]]；[[a-comprehensive-analysis-of-transcriptome-and-f1]]）。
- **层级不均**：因果层证据在子主题间分布不均，最高为“转录调控与代谢工程”（77 条），最低为“多组学解析代谢网络”（1 条）；跨子主题比较结论强度前须先对齐这一差异。
- **共同缺口**：七类证据齐全，瓶颈是同一结论的独立复现与条件分层，而非证据类型。

## 4. 研究设计缺口矩阵（子主题 × 证据类型）

> 单元格为证据条数，`—` 表示该组合在本主题无证据。最后一列之后按行读：一行里若前三列全为 `—`，该子主题**没有任何因果层证据**。

| 子主题 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 |
|---|---|---|---|---|---|---|---|
| 次生代谢物生物合成途径 | 15 | 28 | 14 | 38 | 2 | 15 | 199 |
| 转录调控与代谢工程 | 13 | 51 | 13 | 11 | — | 3 | 55 |
| 代谢物运输与储存 | 18 | 10 | 3 | 11 | 1 | 6 | 54 |
| 品质形成与营养成分 | 10 | 17 | 7 | 12 | 2 | 8 | 63 |
| 酶学与催化机制 | 2 | 5 | 3 | 2 | — | 2 | 27 |
| 多组学解析代谢网络 | — | — | 1 | — | — | 20 | 7 |
| 逆境代谢重编程 | — | 1 | — | 1 | — | — | 11 |

所有已有证据的子主题都至少含 1 条因果/直接互作级证据，机制表述具备最低限度的实验托底。

## 5. 可直接引用的因果级证据（自动筛选）

以下 201 条证据的实验设计属于扰动或直接互作，可作为机制论断的一手依据；引用时须核对原文的物种、组织与处理条件。

| 证据页 | DOI | 类型 | 断言（摘录） |
|---|---|---|---|
| [[a-pear-s1-bzip-transcription-factor-ppbzip44-f6]] | `10.1093/hr/uhad140` | genetic perturbation | Overexpression of PpbZIP44 decreased the TCA cycle intermediate contents (e.g. |
| [[a-pear-s1-bzip-transcription-factor-ppbzip44-f7]] | `10.1093/hr/uhad140` | DNA binding/regulation | PpbZIP44 directly binds to the promoters of PpSDH9, PpADT, PpProDH1, and PpF3H To understand how bZIP44 regulates the ex… |
| [[a-transcriptional-cascade-mediated-by-two-f2]] | `10.1111/jipb.13650` | protein interaction | Taken together, these results suggest that SlAP2c represses lycopene bi- osynthesis by interacting with the TPL2/4‐HDA1/… |
| [[a-transcriptional-cascade-mediated-by-two-f7]] | `10.1111/jipb.13650` | DNA binding/regulation | In this study, we demonstrated that SlAP2c, a homolog of SlAP2a, is a direct target of SlAP2a and that SlAP2a and SlAP2c… |
| [[a-transcriptional-cascade-mediated-by-two-f8]] | `10.1111/jipb.13650` | genetic perturbation | Knockout of SlAP2c in two tomato cultivars resulted in greater accumulation of carotenoids, particularly lycopene, while… |
| [[acbhlh144-transcription-factor-negatively-regulates-phenolic-f4]] | `10.1093/hr/uhad185` | genetic perturbation | Overexpression of AcbHLH144 decreased phenolic accumulation in pineapple To check whether AcbHLH144 TF functions in regu… |
| [[acbhlh144-transcription-factor-negatively-regulates-phenolic-f5]] | `10.1093/hr/uhad185` | genetic perturbation | Overexpression of AcbHLH144 decreased phenolic accumulation in Arabidopsis Arabidopsis lines that overexpress AcbHLH144 … |
| [[acbhlh144-transcription-factor-negatively-regulates-phenolic-f6]] | `10.1093/hr/uhad185` | DNA binding/regulation | AcbHLH144 directly regulates expression of Ac4CL5 To further characterize the role of AcbHLH144 in regulating biosynthes… |
| [[analysis-of-lncrna43234-associated-cerna-network-reveals-f3]] | `10.1021/acs.jafc.3c00993` | protein interaction | The miRNAs predicted to interact with these targeted protein-coding genes showed upregulated expression levels. |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f4]] | `10.1111/pbi.14046` | protein interaction | PbrNSC was shown to bind to an auxin response factor, PbrARF13. |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f5]] | `10.1111/pbi.14046` | genetic perturbation | Overexpression of PbrARF13 decreased stone cell content in pear fruit and secondary cell wall (SCW) thickness in transge… |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f6]] | `10.1111/pbi.14046` | genetic perturbation | As expected, overexpression or knockdown of PbrMYB132 increased or decreased stone cell content in pear fruit and SCW th… |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f8]] | `10.1111/pbi.14046` | DNA binding/regulation | We showed that PbrARF13 directly binds to the promoter of PbrNSC, a key gene for lignin and cellulose biosynthesis in st… |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f9]] | `10.1111/pbi.14046` | protein interaction | We also provide evidence that PbrNSC positively regulates the expression of PbrMYB132, which encodes a protein that can … |
| [[cmnac25-targets-cmmyb6-to-positively-regulate-f1]] | `10.1186/s12915-023-01719-7` | DNA binding/regulation | An MBW complex formed by the CmMYB6-CmbHLH2 protein complex is crucial for activating anthocyanin accumulation in chrysa… |
| [[cmnac25-targets-cmmyb6-to-positively-regulate-f2]] | `10.1186/s12915-023-01719-7` | protein interaction | Found that the reason for white appearance of ‘Jinba’ at the blooming stage was that the R3 MYB transcription factor CmM… |
| [[cmnac25-targets-cmmyb6-to-positively-regulate-f6]] | `10.1186/s12915-023-01719-7` | DNA binding/regulation | CmNAC25 also directly activates the promoter of CmDFR, which encodes the key enzyme in anthocyanin biosynthesis. |
| [[combined-analysis-of-the-metabolome-and-f1]] | `10.3390/ijms21041337` | DNA binding/regulation | Transcription factor bind to the promoter of structural genes. |
| [[combined-analysis-of-the-metabolome-and-f3]] | `10.3390/ijms21041337` | protein interaction | AtbHLH113 in Arabidopsis interacts with PAP1/MYB75 modulating anthocyanin biosynthesis [74]. |
| [[combined-analysis-of-the-metabolome-and-f5]] | `10.3390/ijms21041337` | DNA binding/regulation | Further research is required to identify whether these MYB and bHLH TFs play a regulatory role in the phenolic acid bios… |

（另有 181 条未列出，可在 `evidence/` 按 evidence_type 过滤。）

## 6. 证据间的张力与矛盾（自动筛查）

未筛查到方向相反的表述。注意：这**不等于**结论一致——多数证据只报告单一方向的观察，缺少反证不等于已被重复验证。

## 7. 覆盖与代表性缺口

- **单篇证据物种 10 个**（Catharanthus roseus、Daucus carota、Hordeum vulgare、Helianthus annuus、tea…）：跨物种外推缺乏支撑。
- **510 条证据（49%）未命中任何子主题**：说明子主题词表覆盖不足，这部分证据目前无法进入结构性讨论。
- **证据类型以摘要级断言为主**：本知识库对多数文献仅收录摘要/图表级断言，无法支撑实验条件比较与因果推断；全文覆盖率是当前深度的上限约束。
- **文献元数据不全**：论文页 `year` / `journal` 字段覆盖率极低，因此本页不给出发表年份分布，也无法用年份评估时效性；frontmatter 的 `library_papers` 为历史手写值，与 tags 归一化统计相差数倍，**不可引用**。

## 8. 历史正文说明

本页 2026-11-03 之前的正文为人工/LLM 撰写，未与证据逐条对齐，含不可核的行内断言缺引用、格式残留与跨主题内容混入。该正文已原样归档至 `_review/synthesis_legacy_20261103`，保留供追溯，**不得再作为结论来源**。原“与大豆项目关联”的定性判断保留在 frontmatter 的 `soybean_relevance` 字段，其论证过程同样需重新取证。

## 9. 行内引用密度自检

本页正文 4753 个中文字符，行内证据链接 103 处，密度 **10.8 处/500 字**（目标 ≥1）。链接指向证据页，不直接指向出版社；引用前须沿证据页回到原文核对。
