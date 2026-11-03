---

title: "单细胞与空间组学 — Synthesis"
created: 2026-06-01
total_evidence: 222
total_papers: 120
library_papers: 405  # 全库按themes归类该主题文献数
type: synthesis
body_status: rebuilt-2026-11-03
tags: [synthesis, single-cell, spatial-omics, transcriptomics, plant-atlas]


soybean_relevance: ⭐中
legacy_archive: _review/synthesis_legacy_20261103/single-cell-spatial-omics.md
rebuild_rule: evidence-fields-only; no-cross-evidence-inference
rebuild_version: v3

---
# 单细胞与空间组学 知识综合（证据重建版 v3）

<!-- AUTO-EVIDENCE-STRENGTH:START -->

## 证据覆盖与强度（自动统计，可复算）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据条目 | 222 | 本主题归属的证据对象数 |
| 独立论文 | 120 | 去重后的 PMID/DOI 数 |
| 平均每篇证据数 | 1.85 | <1.0 说明多数论文只贡献 1 条结论 |
| 单条证据论文占比 | 52% | 越高说明"每篇论文一个结论"，系统性弱 |
| 主要物种 | Arabidopsis thaliana(85)、Oryza sativa(83)、Zea mays(77)、Ficus carica(32)、Plant (unspecified)(20)、Citrus spp.(17) | 物种过度集中则外推性受限 |
| 证据类型 | omics/co-occurrence 124；descriptive/observational 70；expression/regulation 21；DNA binding/regulation 3；protein interaction 2；phenotypic/association 1 | 表达/关联类居多时，因果结论需打折扣 |

> 归属依据：`themes.py` 标签别名表（高置信）+ 关键词兜底（低置信）。本段由脚本生成，不构成结论；结论性文字须回原文核对。

### 可复核证据索引（前 12 条，按断言长度）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `ref-tpc-107-056069-f1` | 10.1105/tpc.107.056069 | We show that in the altered phloem development mutant, a hybrid cell type with phloem and  |
| `ref-j-tplants-2019-10-008-f1` | 10.1016/j.tplants.2019.10.008 | Once encapsulated in a droplet, cells are immediately lysed, releasing RNA that binds to p |
| `cr-annurev-arplant-0817-f4` | 10.1146/annurev-arplant-081720-010120 | Multiplexing Using Lipid-Tagged Indices for single-cell and single-nucleus RNA-seq (MULTI- |
| `ref-pp-18-00463-f1` | 10.1104/pp.18.00463 | Here, we report on the generation of a comprehensive set of Arabidopsis (Arabidopsis thali |
| `root-cell-type-specific-chromatin-accessibility` | 10.1016/j.molp.2021.01.001 | Single-cell ATAC-seq of Arabidopsis roots reveals that each major cell type exhibits a dis |
| `snATAC-seq-resolves-root-cell-types` | 10.1016/j.molp.2021.01.001 | Single-nucleus ATAC-seq (snATAC-seq) of Arabidopsis roots resolves major cell types based  |
| `ref-jcs-228551-f1` | 10.1242/jcs.228551 | Datasets generated using these techniques include profiles of plants enriched or depleted  |
| `ref-j-tplants-2019-10-008-f6` | 10.1016/j.tplants.2019.10.008 | However, current methods do allow the capture and identification of QC cells [9,10], highl |
| `ref-s13059-015-0580-x-f2` | 10.1186/s13059-015-0580-x | We found several examples of low level marker expression in ‘unexpected’ cell types, inclu |
| `ms-10-1371_journal-pgen-1012300-f1` | 10.1371/journal.pgen.1012300 | Together, this study provides the first highresolution single-cell atlas of cellular organ |
| `ref-erae107-f4` | 10.1093/jxb/erae107 | Another scRNA-seq study reported that a significant portion of Toll/interleukin-1 receptor |
| `ref-pnas-1507691112-f3` | 10.1073/pnas.1507691112 | Strikingly, ectopic expression of MYB36 is sufficient to reprogram cells to both express t |

### 证据语义分层

| 证据类型 | 条目数 | 可支持的推断强度 |
|---|---:|---|
| genetic perturbation | 1 | 遗传因果（扰动后表型/表达改变） |
| protein interaction | 2 | 物理互作（Co-IP/Y2H/BiFC/pull-down） |
| DNA binding/regulation | 3 | 直接调控（ChIP/EMSA/启动子报告） |
| expression/regulation | 21 | 表达相关（转录组/qPCR，不能单独推因果） |
| phenotypic/association | 1 | 表型关联（GWAS/QTL/自然变异/田间） |
| omics/co-occurrence | 124 | 组学共现（单细胞簇/共表达网络，非调控） |
| descriptive/observational | 70 | 描述性/背景陈述（未报告可核验的实验设计） |

> 读法：`genetic perturbation` / `protein interaction` / `DNA binding/regulation` 可支持因果或直接调控；`expression/regulation` 与 `omics/co-occurrence` 只能提出假说，不能单独证明调控或因果。

### 遗传扰动类证据（仅高置信规则命中，前 5 条；仍须回原文核实）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `ref-tpc-107-056069-f1` | 10.1105/tpc.107.056069 | We show that in the altered phloem development mutant, a hybrid cell type with phloem and xylem char |

### 正文状态

> frontmatter 标记 `body_status: rebuilt-*` 的页面，其子主题正文由 `rebuild_synthesis_body.py` 按本页证据确定性重建；本自动段是该快照的统计摘要。未标记的页面保留历史正文，机制性表述须逐条回原文核对，不得仅凭本页引用。

<!-- AUTO-EVIDENCE-STRENGTH:END -->

> 本页正文于 2026-11-03 由 `rebuild_synthesis_body.py` 从 **222 条证据对象 / 120 篇文献**确定性重建：所有陈述均可回溯到下列证据页；英文为原文摘录，未经改写；不含跨证据的推测性归纳。历史人工正文已归档至 `_review/synthesis_legacy_20261103`，不再作为本页结论来源。
>
> 阅读约定：`遗传扰动` / `蛋白互作` / `DNA 结合` 三类证据才支持“因果”或“直接调控”的表述；`表达相关` 与 `组学共现` 只能提出关联性假说。

## 0. 综述提要（受控生成）

本主题当前纳入 **222 条证据 / 120 篇文献**。规则判定为因果或直接调控的 **6 条（2.7%）**；剔除方法描述、相关性措辞与无基因实体标注的条目后，可用于提要的 **0 条**。本主题的因果级证据不足以支撑稳定的机制概括，以下只呈现证据结构，不给机制结论。研究重心位于“图集构建与细胞类型注释”（145 条证据，占 65%）。证据的物种分布以 Arabidopsis thaliana 为首（85 条，38%）。七类证据均有覆盖，但遗传扰动、蛋白互作、表型关联各仅 1–2 条；主要瓶颈从“类型缺失”转为“同一结论的独立复现不足”。阅读时须区分两类陈述：因果级证据支撑的“已证机制”，以及表达/组学/描述性证据提示的“候选关联”；后者不得改写成调控或因果。

> 提要由脚本按证据类型与实体计数生成，不含跨证据的机制外推；逐条依据见第 2–3 节。

## 1. 主题概览（自动统计）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据对象 | 222 | 本主题归属的证据条目数 |
| 独立文献（DOI/PMID 去重） | 120 | 去重后的论文数 |
| 平均每篇证据数 | 1.85 | 接近 1.0 说明每篇论文只贡献一条结论，系统性弱 |
| 单条证据论文占比 | 52%（63/120） | 越高说明证据碎片化越严重 |
| 证据类型构成 | omics/co-occurrence(124)、descriptive/observational(70)、expression/regulation(21)、DNA binding/regulation(3)、protein interaction(2)、phenotypic/association(1)、genetic perturbation(1) | 描述性占多数时机制结论需打折扣 |
| 类型标注置信度 | medium(138)、low(80)、high(4) | 低置信度标注须回原文核对 |
| 主要物种 | Arabidopsis thaliana(85)、Oryza sativa(83)、Zea mays(77)、Ficus carica(32)、Plant (unspecified)(20)、Citrus spp.(17) | 物种过度集中则外推性受限 |
| 子主题覆盖 | 6/7（证据 <5 条的 1 个） | 覆盖缺口见第 7 节 |
| 未命中任何子主题的证据 | 56（25%） | 占比高说明子主题词表或证据文本需扩表 |

因果级证据共 **6 条**，占本主题证据的 **2.7%**。这一比例决定本主题哪些结论可以写成机制，哪些只能写成相关性。

物种主导度：**Arabidopsis thaliana** 出现在 85 条证据（38%）。分布较分散，单物种主导风险较低，但需注意各物种证据层级是否可比。

## 2. 子主题分解（按证据重建）

> 一条证据可同时命中多个子主题（共 25 条跨组），因此各子主题计数之和大于总证据数。物种×类型交叉表只统计已标注字段，空单元格表示该组合无证据，不等于不存在相应生物学过程。凡“因果层 0 条”的子主题，其代表断言只能读作相关性，不得改写为调控或因果。

### 2.1 图集构建与细胞类型注释

**规模** 145 条证据 / 96 篇文献；**构成** descriptive/observational(65)、omics/co-occurrence(58)、expression/regulation(18)、DNA binding/regulation(3)、genetic perturbation(1)；**因果层** 4 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Zea mays，反复出现的实体为GL2、MYB36、lignin、brassinosteroid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[alfalfa-cadmium-sc-multiomics-f2]]；[[arabidopsis-root-organ-scale-atlas]]；[[b3-G2N-JJNNVwoyPpAiZEWa8w-f6]]）。
- **证据层级的张力**：4 条属于遗传扰动/蛋白互作/DNA 结合，141 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（；[[alfalfa-cadmium-sc-multiomics-f2]]）。
- **可检验缺口**：蛋白互作、表型关联在本组缺证据；在补齐这些设计前，GL2、MYB36、lignin 与“图集构建与细胞类型注释”的方向性关系应作为待检验命题（[[alfalfa-cadmium-sc-multiomics-f2]]；[[arabidopsis-root-organ-scale-atlas]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 1 | 1 | 12 | 25 | 21 | 60 |
| Oryza sativa | 0 | 0 | 6 | 32 | 16 | 54 |
| Zea mays | 0 | 0 | 7 | 28 | 16 | 51 |
| Ficus carica | 0 | 0 | 2 | 1 | 13 | 16 |
| Citrus spp. | 0 | 0 | 4 | 2 | 7 | 13 |

**基因实体（自动标注，前 5）**：GL2(2)、MYB36(2)、TMO5(2)、TGW6(1)、CCR20(1)（标注覆盖 21/145）。

**化合物实体（自动标注，前 5）**：lignin(1)、brassinosteroid(1)、auxin(1)（标注覆盖 3/145）。

**代表断言（原文摘录，未改写）**

- “Here, we report on the generation of a comprehensive set of Arabidopsis (Arabidopsis thaliana) driver lines suited for tissue-specific transactivation of an effector cassette in a …” — [[ref-pp-18-00463-f1]]（`10.1104/pp.18.00463`，DNA binding/regulation）
- “Single-cell ATAC-seq of Arabidopsis roots reveals that each major cell type exhibits a distinct genome-wide chromatin accessibility landscape, with differential accessibility at ge…” — [[root-cell-type-specific-chromatin-accessibility]]（`10.1016/j.molp.2021.01.001`，DNA binding/regulation）
- “We show that in the altered phloem development mutant, a hybrid cell type with phloem and xylem characteristics develops from initially normally differentiated protophloem cells.” — [[ref-tpc-107-056069-f1]]（`10.1105/tpc.107.056069`，genetic perturbation）

### 2.2 空间转录组与位置映射

**规模** 10 条证据 / 8 篇文献；**构成** omics/co-occurrence(9)、expression/regulation(1)；**因果层** 0 条（仅关联/描述，不得写因果）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Ficus carica、Zea mays，反复出现的实体为GL2；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（2026 [[dpdf-10-1038-s41477025-02181-9-f3]]；[[harmony-cross-modality-spatial]]；[[ref-fpls-2023-1185377-f7]]）。
- **证据层级的张力**：本组 0 条因果级证据，全部 10 条为表达、组学或描述性；任何“调控/导致”表述都必须降级为待检验命题（2026 [[dpdf-10-1038-s41477025-02181-9-f3]]；[[harmony-cross-modality-spatial]]）。
- **可检验缺口**：遗传扰动、DNA 结合、蛋白互作、表型关联在本组缺证据；在补齐这些设计前，GL2 与“空间转录组与位置映射”的方向性关系应作为待检验命题（2026 [[dpdf-10-1038-s41477025-02181-9-f3]]；[[harmony-cross-modality-spatial]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 表达相关 | 组学共现 | 合计 |
|---|---|---|---|
| Arabidopsis thaliana | 1 | 2 | 3 |
| Ficus carica | 0 | 3 | 3 |
| Zea mays | 0 | 2 | 2 |
| Solanum tuberosum | 0 | 1 | 1 |
| Oryza sativa | 0 | 1 | 1 |

**基因实体（自动标注，前 5）**：GL2(1)（标注覆盖 1/10）。

**代表断言（原文摘录，未改写）**

- “Here, we report multiplexed error-robust FISH (MERFISH), a highly multiplexed smFISH imaging method that substantially increases the number of RNA species that can be simultaneousl…” — [[ref-science-aaa6090-f3]]（`10.1126/science.aaa6090`，omics/co-occurrence）
- “Surprisingly, two types of meristematiclike cell pools within secondary vascular tissues were inferred based on high-resolution microscopy combined with ST, and the results were co…” — [[ref-j-molp-2023-03-005-f4]]（`10.1016/j.molp.2023.03.005`，omics/co-occurrence）
- “Seurat v3 integrates scRNA-seq data with in situ hybridization patterns to impute transcriptome-wide spatial expression maps, predicting the spatial location of every gene profiled…” — [[seurat-v3-spatial-imputation]]（`10.1016/j.cell.2019.05.031`，omics/co-occurrence）

### 2.3 发育轨迹与拟时序推断

**规模** 13 条证据 / 11 篇文献；**构成** omics/co-occurrence(7)、descriptive/observational(3)、expression/regulation(2)、phenotypic/association(1)；**因果层** 0 条（仅关联/描述，不得写因果）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Oryza sativa，反复出现的实体为ARR16、ARR17；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[alfalfa-cadmium-sc-multiomics-f4]]；[[endodermis-800-dynamic-genes]]；[[ms-10-3389_fcell-2026-1764812-f4]]）。
- **证据层级的张力**：本组 0 条因果级证据，全部 13 条为表达、组学或描述性；任何“调控/导致”表述都必须降级为待检验命题（[[alfalfa-cadmium-sc-multiomics-f4]]；[[endodermis-800-dynamic-genes]]）。
- **可检验缺口**：遗传扰动、DNA 结合、蛋白互作在本组缺证据；在补齐这些设计前，ARR16、ARR17 与“发育轨迹与拟时序推断”的方向性关系应作为待检验命题（[[alfalfa-cadmium-sc-multiomics-f4]]；[[endodermis-800-dynamic-genes]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|
| Arabidopsis thaliana | 1 | 0 | 3 | 0 | 4 |
| Zea mays | 1 | 1 | 1 | 0 | 3 |
| Oryza sativa | 1 | 0 | 2 | 0 | 3 |
| Plant (unspecified) | 0 | 0 | 1 | 1 | 2 |
| Populus spp. | 0 | 0 | 1 | 1 | 2 |

**基因实体（自动标注，前 5）**：ARR16(1)、ARR17(1)（标注覆盖 1/13）。

**代表断言（原文摘录，未改写）**

- “Datasets generated using these techniques include profiles of plants enriched or depleted in the stomatal lineage (Bergmann et al., 2004; Pillitteri et al., 2011), genome-wide maps…” — [[ref-jcs-228551-f1]]（`10.1242/jcs.228551`，omics/co-occurrence）
- “Through reconstructing the differentiation process of the HF epidermal cell lineage, we found that HS and IRS are predominantly located in the later stages of the differentiation t…” — [[ms-10-3389_fcell-2026-1764812-f4]]（`10.3389/fcell.2026.1764812`，descriptive/observational）
- “Pseudotime analysis of endodermis scRNA-seq data identifies approximately 800 genes with dynamically changing expression levels as cells progress from meristematic to fully differe…” — [[endodermis-800-dynamic-genes]]（`10.1016/j.devcel.2019.02.022`，omics/co-occurrence）

### 2.4 技术平台与建库方法

**规模** 13 条证据 / 11 篇文献；**构成** omics/co-occurrence(9)、descriptive/observational(2)、expression/regulation(1)、DNA binding/regulation(1)；**因果层** 1 条（可支撑有限机制表述）。

> 本组仅 1 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 12 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Zea mays、Arabidopsis thaliana，反复出现的实体为cellulose；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[b5-QQGRDlevUx_vfZRV-iYuwA-f3]]；[[cr-annurev-arplant-0817-f12]]；[[cr-annurev-arplant-0817-f5]]）。
- **证据层级的张力**：1 条属于遗传扰动/蛋白互作/DNA 结合，12 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（；[[b5-QQGRDlevUx_vfZRV-iYuwA-f3]]）。
- **可检验缺口**：遗传扰动、蛋白互作、表型关联在本组缺证据；在补齐这些设计前，cellulose 与“技术平台与建库方法”的方向性关系应作为待检验命题（[[b5-QQGRDlevUx_vfZRV-iYuwA-f3]]；[[cr-annurev-arplant-0817-f12]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|
| Oryza sativa | 0 | 1 | 4 | 1 | 6 |
| Zea mays | 0 | 1 | 3 | 1 | 5 |
| Arabidopsis thaliana | 0 | 1 | 3 | 1 | 5 |
| Glycine max | 0 | 0 | 3 | 0 | 3 |
| Ficus carica | 0 | 0 | 1 | 0 | 1 |

**化合物实体（自动标注，前 5）**：cellulose(1)（标注覆盖 1/13）。

**代表断言（原文摘录，未改写）**

- “Single-nucleus ATAC-seq (snATAC-seq) of Arabidopsis roots resolves major cell types based on differential chromatin accessibility profiles, demonstrating that the regulatory landsc…” — [[snATAC-seq-resolves-root-cell-types]]（`10.1016/j.molp.2021.01.001`，DNA binding/regulation）
- “The snRNA-seq data from intact leaves exhibited slight upregulation of wound-response genes, part of the protoplasting-induced gene set, suggesting that nuclear isolation during sn…” — [[ref-s41592-025-02900-2-f2]]（`10.1038/s41592-025-02900-2`，omics/co-occurrence）
- “By taking a multi-omics approach, integrating snRNA-seq and snATAC (assay for transposase accessible chromatin)-seq upon Pseudomonas infection, Nobori and colleagues found that the…” — [[ref-erae107-f3]]（`10.1093/jxb/erae107`，omics/co-occurrence）

### 2.5 细胞类型特异性胁迫与免疫响应

**规模** 6 条证据 / 5 篇文献；**构成** descriptive/observational(3)、omics/co-occurrence(3)；**因果层** 0 条（仅关联/描述，不得写因果）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Solanum tuberosum、Zea mays、Oryza sativa；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（2026 [[dpdf-10-1038-s41477025-02181-9-f1]]；2026 [[dpdf-10-1038-s41477025-02181-9-f4]]；[[ev-41133438-01]]）。
- **证据层级的张力**：本组 0 条因果级证据，全部 6 条为表达、组学或描述性；任何“调控/导致”表述都必须降级为待检验命题（2026 [[dpdf-10-1038-s41477025-02181-9-f1]]；2026 [[dpdf-10-1038-s41477025-02181-9-f4]]）。
- **可检验缺口**：遗传扰动、DNA 结合、蛋白互作、表达相关、表型关联在本组缺证据；在补齐这些设计前，目标实体 与“细胞类型特异性胁迫与免疫响应”的方向性关系应作为待检验命题（2026 [[dpdf-10-1038-s41477025-02181-9-f1]]；2026 [[dpdf-10-1038-s41477025-02181-9-f4]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|
| Solanum tuberosum | 1 | 1 | 2 |
| Zea mays | 1 | 1 | 2 |
| Oryza sativa | 1 | 1 | 2 |
| Plant (unspecified) | 0 | 1 | 1 |
| Triticum aestivum | 1 | 0 | 1 |

**代表断言（原文摘录，未改写）**

- “This study provides not only a global view of maize cell fate determination during root development but also insights into the immune regulatory networks in major cell types of mai…” — [[ref-pbi-14097-f1]]（`10.1111/pbi.14097`，omics/co-occurrence）
- “Pyroptotic susceptibility and execution are highly cell type–dependent; for example, neutrophils display distinct regulatory features and relative resistance to canonical inflammas…” — [[ms-10-3389_fcell-2026-1814812-f7]]（`10.3389/fcell.2026.1814812`，descriptive/observational）
- “Infestans interface proposed on the basis of the single-cell atlas: PTCs initiate defence via cell wall reinforcement while SPCs amplify immune signals, probably through intercellu…” — [[dpdf-10-1038-s41477025-02181-9-f4]]（`10.1038/s41477-025-02181-9`，omics/co-occurrence）

### 2.6 细胞间通讯与信号推断

**本知识库当前无归属证据**（子主题已定义但未被任何证据命中）。这是覆盖缺口，不是“该方向不重要”。

### 2.7 多组学整合与调控网络

**规模** 7 条证据 / 5 篇文献；**构成** omics/co-occurrence(5)、DNA binding/regulation(2)；**因果层** 2 条（可支撑有限机制表述）。

> 本组仅 2 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 5 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Zea mays、Triticum aestivum；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[differential-accessibility-regulates-cell-type-expression]]；[[ref-erae107-f3]]；[[ref-pbi-14097-f1]]）。
- **证据层级的张力**：2 条属于遗传扰动/蛋白互作/DNA 结合，5 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（；[[differential-accessibility-regulates-cell-type-expression]]）。
- **可检验缺口**：遗传扰动、蛋白互作、表达相关、表型关联在本组缺证据；在补齐这些设计前，目标实体 与“多组学整合与调控网络”的方向性关系应作为待检验命题（[[differential-accessibility-regulates-cell-type-expression]]；[[ref-erae107-f3]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | DNA 结合 | 组学共现 | 合计 |
|---|---|---|---|
| Oryza sativa | 0 | 4 | 4 |
| Zea mays | 0 | 3 | 3 |
| Triticum aestivum | 0 | 2 | 2 |
| Glycine max | 0 | 1 | 1 |
| Medicago spp. | 0 | 1 | 1 |

**代表断言（原文摘录，未改写）**

- “Integrative analysis of snATAC-seq and scRNA-seq data demonstrates that cell-type-specific gene expression is significantly associated with differential chromatin accessibility at …” — [[differential-accessibility-regulates-cell-type-expression]]（`10.1016/j.molp.2021.01.001`，omics/co-occurrence）
- “Large-scale profiling of TF-binding sites using ampDAP-seq The transcriptomic identities of cell clusters are largely defined by their underlying gene regulatory networks (GRNs), i…” — [[ref-s41467-023-44369-7-f4]]（`10.1038/s41467-023-44369-7`，omics/co-occurrence）
- “However, we found that some cell type marker genes of scRNA-seq, including LOC_Os08g03450 of endodermis, did not show cell type-specific chromatin accessibility.” — [[ref-s12915-022-01473-2-f4]]（`10.1186/s12915-022-01473-2`，omics/co-occurrence）

## 3. 跨子主题实体枢纽（自动统计）

下列实体在 **≥2 个子主题**中被独立证据提及。它们本身**不构成机制结论**，但说明该实体是本主题多条研究线的交叉点，值得优先核对证据层级。

| 基因 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| GL2 | 2 | 3 | 图集构建与细胞类型注释、空间转录组与位置映射 |
| ARR16 | 2 | 2 | 发育轨迹与拟时序推断、图集构建与细胞类型注释 |
| ARR17 | 2 | 2 | 发育轨迹与拟时序推断、图集构建与细胞类型注释 |

### 3.1 跨子主题受控叙述

- **交叉实体**：GL2、ARR16、ARR17 等实体在 ≥2 个子主题中重复出现；这只能说明多条研究线指向同一候选，不能说明同一机制（摘要 et al., 2021 [[10-1146-annurev-arplant-081720-f1]]；[[alfalfa-cadmium-sc-multiomics-f2]]）。
- **层级不均**：因果层证据在子主题间分布不均，最高为“图集构建与细胞类型注释”（4 条），最低为“空间转录组与位置映射”（0 条）；跨子主题比较结论强度前须先对齐这一差异。
- **共同缺口**：七类证据齐全，瓶颈是同一结论的独立复现与条件分层，而非证据类型。

## 4. 研究设计缺口矩阵（子主题 × 证据类型）

> 单元格为证据条数，`—` 表示该组合在本主题无证据。最后一列之后按行读：一行里若前三列全为 `—`，该子主题**没有任何因果层证据**。

| 子主题 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 |
|---|---|---|---|---|---|---|---|
| 图集构建与细胞类型注释 | 1 | — | 3 | 18 | — | 58 | 65 |
| 空间转录组与位置映射 | — | — | — | 1 | — | 9 | — |
| 发育轨迹与拟时序推断 | — | — | — | 2 | 1 | 7 | 3 |
| 技术平台与建库方法 | — | — | 1 | 1 | — | 9 | 2 |
| 细胞类型特异性胁迫与免疫响应 | — | — | — | — | — | 3 | 3 |
| 细胞间通讯与信号推断 | — | — | — | — | — | — | — |
| 多组学整合与调控网络 | — | — | 2 | — | — | 5 | — |

**零因果层子主题（3/7）**：空间转录组与位置映射、发育轨迹与拟时序推断、细胞类型特异性胁迫与免疫响应。

这些子主题目前只能产出相关性假说；若研究方案把它们写成“X 调控 Y”，属于超越证据的表达，须在方案中降级为待验证命题。

## 5. 可直接引用的因果级证据（自动筛选）

以下 6 条证据的实验设计属于扰动或直接互作，可作为机制论断的一手依据；引用时须核对原文的物种、组织与处理条件。

| 证据页 | DOI | 类型 | 断言（摘录） |
|---|---|---|---|
| [[cr-annurev-arplant-0817-f4]] | `10.1146/annurev-arplant-081720-010120` | protein interaction | Multiplexing Using Lipid-Tagged Indices for single-cell and single-nucleus RNA-seq (MULTI-Seq) uses lipid-or cholesterol… |
| [[ref-j-tplants-2019-10-008-f1]] | `10.1016/j.tplants.2019.10.008` | protein interaction | Once encapsulated in a droplet, cells are immediately lysed, releasing RNA that binds to primers on the bead surface whe… |
| [[ref-pp-18-00463-f1]] | `10.1104/pp.18.00463` | DNA binding/regulation | Here, we report on the generation of a comprehensive set of Arabidopsis (Arabidopsis thaliana) driver lines suited for t… |
| [[ref-tpc-107-056069-f1]] | `10.1105/tpc.107.056069` | genetic perturbation | We show that in the altered phloem development mutant, a hybrid cell type with phloem and xylem characteristics develops… |
| [[root-cell-type-specific-chromatin-accessibility]] | `10.1016/j.molp.2021.01.001` | DNA binding/regulation | Single-cell ATAC-seq of Arabidopsis roots reveals that each major cell type exhibits a distinct genome-wide chromatin ac… |
| [[snATAC-seq-resolves-root-cell-types]] | `10.1016/j.molp.2021.01.001` | DNA binding/regulation | Single-nucleus ATAC-seq (snATAC-seq) of Arabidopsis roots resolves major cell types based on differential chromatin acce… |

## 6. 证据间的张力与矛盾（自动筛查）

未筛查到方向相反的表述。注意：这**不等于**结论一致——多数证据只报告单一方向的观察，缺少反证不等于已被重复验证。

## 7. 覆盖与代表性缺口

- **因果级证据占比仅 2.7%**：机制结论的可信度受限于此，建议对排名靠前的子主题定向补做扰动实验或查找已有突变体表型数据。
- **3 个子主题完全没有因果层证据**（空间转录组与位置映射、发育轨迹与拟时序推断、细胞类型特异性胁迫与免疫响应）：这些方向目前只能写相关性。
- **单篇证据物种 10 个**（Daucus carota、Coffea spp.、Sorghum bicolor、Gossypium hirsutum、Camellia sinensis…）：跨物种外推缺乏支撑。
- **1 个子主题零证据**（细胞间通讯与信号推断）：需按子主题关键词补检索，否则主题综述会出现结构性空洞。
- **56 条证据（25%）未命中任何子主题**：说明子主题词表覆盖不足，这部分证据目前无法进入结构性讨论。
- **证据类型以摘要级断言为主**：本知识库对多数文献仅收录摘要/图表级断言，无法支撑实验条件比较与因果推断；全文覆盖率是当前深度的上限约束。
- **文献元数据不全**：论文页 `year` / `journal` 字段覆盖率极低，因此本页不给出发表年份分布，也无法用年份评估时效性；frontmatter 的 `library_papers` 为历史手写值，与 tags 归一化统计相差数倍，**不可引用**。

## 8. 历史正文说明

本页 2026-11-03 之前的正文为人工/LLM 撰写，未与证据逐条对齐，含不可核的行内断言缺引用、格式残留与跨主题内容混入。该正文已原样归档至 `_review/synthesis_legacy_20261103`，保留供追溯，**不得再作为结论来源**。原“与大豆项目关联”的定性判断保留在 frontmatter 的 `soybean_relevance` 字段，其论证过程同样需重新取证。

## 9. 行内引用密度自检

本页正文 3710 个中文字符，行内证据链接 65 处，密度 **8.8 处/500 字**（目标 ≥1）。链接指向证据页，不直接指向出版社；引用前须沿证据页回到原文核对。
