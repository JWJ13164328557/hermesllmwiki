---
title: "Synthesis: #Methods-Tools"
total_evidence: 580
total_papers: 168
library_papers: 656  # 全库按themes归类该主题文献数
type: synthesis
body_status: rebuilt-2026-11-03
topics: ["#methods-tools"]


relevance_soybean: "低 — 间接关联"
auto_discovered: true
cluster_size: 1 tags
status: auto-generated
updated: 2026-11-03
legacy_archive: _review/synthesis_legacy_20261103/methods-tools.md
rebuild_rule: evidence-fields-only; no-cross-evidence-inference
rebuild_version: v3

---
# 方法与工具 知识综合（证据重建版 v3）

<!-- AUTO-EVIDENCE-STRENGTH:START -->

## 证据覆盖与强度（自动统计，可复算）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据条目 | 580 | 本主题归属的证据对象数 |
| 独立论文 | 168 | 去重后的 PMID/DOI 数 |
| 平均每篇证据数 | 3.45 | <1.0 说明多数论文只贡献 1 条结论 |
| 单条证据论文占比 | 36% | 越高说明"每篇论文一个结论"，系统性弱 |
| 主要物种 | Arabidopsis thaliana(152)、Zea mays(137)、Oryza sativa(136)、Ficus carica(131)、Citrus spp.(81)、Plant (unspecified)(75) | 物种过度集中则外推性受限 |
| 证据类型 | descriptive/observational 434；expression/regulation 66；omics/co-occurrence 35；protein interaction 34；phenotypic/association 8；genetic perturbation 2 | 表达/关联类居多时，因果结论需打折扣 |

> 归属依据：`themes.py` 标签别名表（高置信）+ 关键词兜底（低置信）。本段由脚本生成，不构成结论；结论性文字须回原文核对。

### 可复核证据索引（前 12 条，按断言长度）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `ref-tpc-107-056069-f1` | 10.1105/tpc.107.056069 | We show that in the altered phloem development mutant, a hybrid cell type with phloem and  |
| `ms-10-3389_fpls-2026-1893606-f4` | 10.3389/fpls.2026.1893606 | Dual-target PCR was employed for T-DNA detection, yielding amplification of a 489-bp Bar g |
| `ms-10-3389_fgeed-2026-1815812-f2` | 10.3389/fgeed.2026.1815812 | The most rapidly growing technology is a bacterial monomeric DNA endonuclease called CRISP |
| `ms-10-1038_s41467-026-72937-0-f2` | 10.1038/s41467-026-72937-0 | HSMUG1 binds to DNA via R124, R215 and region H239-K249 hSMUG1 was co-crystallised in the  |
| `ms-10-1038_s41467-026-76730-x-f6` | 10.1038/s41467-026-76730-x | Rather than directly activating the receptor, PAMs bind to distinct allosteric sites and s |
| `ref-s41576-019-0145-z-f3` | 10.1038/s41576-019-0145-z | B / The 3ʹ end processing complex is composed of four subcomplexes (cleavage and polyadeny |
| `ms-10-1038_s41467-026-72937-0-f4` | 10.1038/s41467-026-72937-0 | Given that SMUG1 has been shown to be involved in telomere processing and to directly inte |
| `ms-10-1038_s42256-026-01268-y-f5` | 10.1038/s42256-026-01268-y | The fitted model indicates that this overhead interacts with tool count ( ̂βO%×T = −0.033, |
| `ms-10-3389_fcomm-2026-1830832-f2` | 10.3389/fcomm.2026.1830832 | Lobato (2019) contextualized Netflix’s recommendation infrastructure within the broader ge |
| `ref-s41576-019-0145-z-f4` | 10.1038/s41576-019-0145-z | Subcomplexes interact with the indicated sequence motifs (‘AAUAAA’ being the canonical pol |
| `sel-elife-26792-001-f4` | 10.7554/eLife.26792.001 | For each new system, the AutoIt scripts must be modified to correctly interact with the cr |
| `ref-s41576-019-0145-z-f5` | 10.1038/s41576-019-0145-z | Poly(A) binding protein 1 (PABPN1) binds to the growing poly(A) tail, disrupting the inter |

### 证据语义分层

| 证据类型 | 条目数 | 可支持的推断强度 |
|---|---:|---|
| genetic perturbation | 2 | 遗传因果（扰动后表型/表达改变） |
| protein interaction | 34 | 物理互作（Co-IP/Y2H/BiFC/pull-down） |
| DNA binding/regulation | 1 | 直接调控（ChIP/EMSA/启动子报告） |
| expression/regulation | 66 | 表达相关（转录组/qPCR，不能单独推因果） |
| phenotypic/association | 8 | 表型关联（GWAS/QTL/自然变异/田间） |
| omics/co-occurrence | 35 | 组学共现（单细胞簇/共表达网络，非调控） |
| descriptive/observational | 434 | 描述性/背景陈述（未报告可核验的实验设计） |

> 读法：`genetic perturbation` / `protein interaction` / `DNA binding/regulation` 可支持因果或直接调控；`expression/regulation` 与 `omics/co-occurrence` 只能提出假说，不能单独证明调控或因果。

### 遗传扰动类证据（仅高置信规则命中，前 5 条；仍须回原文核实）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `ref-tpc-107-056069-f1` | 10.1105/tpc.107.056069 | We show that in the altered phloem development mutant, a hybrid cell type with phloem and xylem char |
| `ms-10-3389_fpls-2026-1893606-f4` | 10.3389/fpls.2026.1893606 | Dual-target PCR was employed for T-DNA detection, yielding amplification of a 489-bp Bar gene fragme |

### 正文状态

> frontmatter 标记 `body_status: rebuilt-*` 的页面，其子主题正文由 `rebuild_synthesis_body.py` 按本页证据确定性重建；本自动段是该快照的统计摘要。未标记的页面保留历史正文，机制性表述须逐条回原文核对，不得仅凭本页引用。

<!-- AUTO-EVIDENCE-STRENGTH:END -->

> 本页正文于 2026-11-03 由 `rebuild_synthesis_body.py` 从 **580 条证据对象 / 168 篇文献**确定性重建：所有陈述均可回溯到下列证据页；英文为原文摘录，未经改写；不含跨证据的推测性归纳。历史人工正文已归档至 `_review/synthesis_legacy_20261103`，不再作为本页结论来源。
>
> 阅读约定：`遗传扰动` / `蛋白互作` / `DNA 结合` 三类证据才支持“因果”或“直接调控”的表述；`表达相关` 与 `组学共现` 只能提出关联性假说。

## 0. 综述提要（受控生成）

本主题当前纳入 **580 条证据 / 168 篇文献**。规则判定为因果或直接调控的 **37 条（6.4%）**；剔除方法描述、相关性措辞与无基因实体标注的条目后，可用于提要的 **7 条**。可判定程度最高的结论集中在HSMUG1、PLT3、LIKE15：HSMUG1 binds to DNA via R124, R215 and region H239-K249 hSMUG1 was co-crystallised in the presence of a 12-base long uracilcontaining dsDNA …（[[ms-10-1038_s41467-026-72937-0-f2]]）；First, they promote the transcription of WRKY23, which directly binds to and activates the promoters of PLETHORA 3 (PLT3) and PLT7 (Xu et al…（[[ms-10-3389_fpls-2026-1918195-f5]]）；SCARECROW-LIKE15 interacts with HISTONE DEACETYLASE19 and is essential for repressing the seed maturation programme.（[[ref-j-crstbi-2024-100136-f1]]）。研究重心位于“计算工具与数据整合”（53 条证据，占 9%）。证据的物种分布以 Arabidopsis thaliana 为首（152 条，26%）。七类证据均有覆盖，但遗传扰动、DNA 结合各仅 1–2 条；主要瓶颈从“类型缺失”转为“同一结论的独立复现不足”。阅读时须区分两类陈述：因果级证据支撑的“已证机制”，以及表达/组学/描述性证据提示的“候选关联”；后者不得改写成调控或因果。

> 提要由脚本按证据类型与实体计数生成，不含跨证据的机制外推；逐条依据见第 2–3 节。

## 1. 主题概览（自动统计）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据对象 | 580 | 本主题归属的证据条目数 |
| 独立文献（DOI/PMID 去重） | 168 | 去重后的论文数 |
| 平均每篇证据数 | 3.45 | 接近 1.0 说明每篇论文只贡献一条结论，系统性弱 |
| 单条证据论文占比 | 36%（60/168） | 越高说明证据碎片化越严重 |
| 证据类型构成 | descriptive/observational(434)、expression/regulation(66)、omics/co-occurrence(35)、protein interaction(34)、phenotypic/association(8)、genetic perturbation(2)、DNA binding/regulation(1) | 描述性占多数时机制结论需打折扣 |
| 类型标注置信度 | low(477)、medium(101)、high(2) | 低置信度标注须回原文核对 |
| 主要物种 | Arabidopsis thaliana(152)、Zea mays(137)、Oryza sativa(136)、Ficus carica(131)、Citrus spp.(81)、Plant (unspecified)(75) | 物种过度集中则外推性受限 |
| 子主题覆盖 | 7/7（证据 <5 条的 0 个） | 覆盖缺口见第 7 节 |
| 未命中任何子主题的证据 | 453（78%） | 占比高说明子主题词表或证据文本需扩表 |

因果级证据共 **37 条**，占本主题证据的 **6.4%**。这一比例决定本主题哪些结论可以写成机制，哪些只能写成相关性。

物种主导度：**Arabidopsis thaliana** 出现在 152 条证据（26%）。分布较分散，单物种主导风险较低，但需注意各物种证据层级是否可比。

## 2. 子主题分解（按证据重建）

> 一条证据可同时命中多个子主题（共 11 条跨组），因此各子主题计数之和大于总证据数。物种×类型交叉表只统计已标注字段，空单元格表示该组合无证据，不等于不存在相应生物学过程。凡“因果层 0 条”的子主题，其代表断言只能读作相关性，不得改写为调控或因果。

### 2.1 测序与文库构建

**规模** 15 条证据 / 11 篇文献；**构成** descriptive/observational(9)、omics/co-occurrence(4)、protein interaction(1)、phenotypic/association(1)；**因果层** 1 条（可支撑有限机制表述）。

> 本组仅 1 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 14 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Plant (unspecified)、Ficus carica、Citrus spp.，反复出现的实体为MuA3、scDblFinder；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[featureCounts-speed-10x]]；[[ms-10-1038_s41598-026-55253-x-f1]]；[[ms-10-1038_s41598-026-55253-x-f7]]）。
- **证据层级的张力**：1 条属于遗传扰动/蛋白互作/DNA 结合，14 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（；[[ms-10-1038_s42003-026-10625-x-f3]]）。
- **可检验缺口**：遗传扰动、DNA 结合、表达相关在本组缺证据；在补齐这些设计前，MuA3、scDblFinder 与“测序与文库构建”的方向性关系应作为待检验命题（[[featureCounts-speed-10x]]；[[ms-10-1038_s41598-026-55253-x-f1]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|
| Plant (unspecified) | 1 | 0 | 1 | 6 | 8 |
| Ficus carica | 0 | 1 | 2 | 1 | 4 |
| Citrus spp. | 0 | 0 | 1 | 1 | 2 |

**基因实体（自动标注，前 5）**：MuA3(1)、scDblFinder(1)（标注覆盖 2/15）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ms-10-3389_fmicb-2026-1843102-f4]]。

**代表断言（原文摘录，未改写）**

- “This alternative primer (MuA3'F) was designed to bind to the MuA recognition sequence inserted into the DNA by the transposase in the fragmentation step (Figure 1B) (Oxford Nanopor…” — [[ms-10-1038_s41598-026-55253-x-f7]]（`10.1038/s41598-026-55253-x`，protein interaction）
- “Investigating further, we found this was correlated with an increase in UMIs with two errors in which the single error intermediate was not observed, as detected by counting the nu…” — [[ref-gr-209601-116-f2]]（`10.1101/gr.209601.116`，phenotypic/association）
- “Real-time analysis means that sequencing data can be processed during generation, which significantly shortens the time from sample collection to result acquisition, and this is cr…” — [[ms-10-3389_fmicb-2026-1843102-f6]]（`10.3389/fmicb.2026.1843102`，descriptive/observational）

### 2.2 成像与空间定位技术

**规模** 11 条证据 / 5 篇文献；**构成** descriptive/observational(9)、protein interaction(2)；**因果层** 2 条（可支撑有限机制表述）。

> 本组仅 2 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 9 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Oryza sativa，反复出现的实体为TipTracker；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[ms-10-1007_s12311-026-02054-7-f1]]；[[ms-10-1007_s12311-026-02054-7-f5]]；[[ms-10-1007_s12311-026-02054-7-f6]]）。
- **证据层级的张力**：2 条属于遗传扰动/蛋白互作/DNA 结合，9 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（）。
- **可检验缺口**：遗传扰动、DNA 结合、表达相关、表型关联、组学共现在本组缺证据；在补齐这些设计前，TipTracker 与“成像与空间定位技术”的方向性关系应作为待检验命题（[[ms-10-1007_s12311-026-02054-7-f1]]；[[ms-10-1007_s12311-026-02054-7-f5]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | 描述性 | 合计 |
|---|---|---|---|
| Arabidopsis thaliana | 2 | 6 | 8 |
| Zea mays | 2 | 4 | 6 |
| Oryza sativa | 0 | 5 | 5 |
| Ficus carica | 0 | 3 | 3 |

**基因实体（自动标注，前 5）**：TipTracker(3)（标注覆盖 3/11）。

**代表断言（原文摘录，未改写）**

- “TipTracker can interact with the graphical user interfaces of various commercial microscope software programs.” — [[sel-elife-26792-001-f1]]（`10.7554/eLife.26792.001`，protein interaction）
- “Opti mized acquisition and postprocessing techniques, including QSM, fast gray matter acquisition T1 inversion recovery (FGATIR), and advanced diffusion imaging of tracts such as t…” — [[ms-10-1007_s12311-026-02054-7-f5]]（`10.1007/s12311-026-02054-7`，descriptive/observational）
- “Showed that use of caffeic acid as a standard organic acid matrix enhances endogenous protein imaging of soybean seeds with MALDI-MSI, demonstrating that a well-established and app…” — [[ref-j-xplc-2022-100508-f6]]（`10.1016/j.xplc.2022.100508`，descriptive/observational）

### 2.3 基因编辑与遗传转化

**规模** 17 条证据 / 8 篇文献；**构成** descriptive/observational(16)、protein interaction(1)；**因果层** 1 条（可支撑有限机制表述）。

> 本组仅 1 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 16 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Zea mays、Oryza sativa、Arabidopsis thaliana，反复出现的实体为MsBRI1、MsDG1；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（Gao et al., 2026 [[daily-42958684-f1]]；Gao et al., 2026 [[daily-42958684-f7]]；[[ms-10-1038_s41467-026-77310-9-f7]]）。
- **证据层级的张力**：1 条属于遗传扰动/蛋白互作/DNA 结合，16 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（）。
- **可检验缺口**：遗传扰动、DNA 结合、表达相关、表型关联、组学共现在本组缺证据；在补齐这些设计前，MsBRI1、MsDG1 与“基因编辑与遗传转化”的方向性关系应作为待检验命题（Gao et al., 2026 [[daily-42958684-f1]]；Gao et al., 2026 [[daily-42958684-f7]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | 描述性 | 合计 |
|---|---|---|---|
| Zea mays | 1 | 9 | 10 |
| Oryza sativa | 1 | 5 | 6 |
| Arabidopsis thaliana | 1 | 4 | 5 |
| Plant (unspecified) | 0 | 4 | 4 |
| Glycine max | 0 | 4 | 4 |

**基因实体（自动标注，前 5）**：MsBRI1(1)、MsDG1(1)、MsSIG6(1)、FlexII(1)（标注覆盖 2/17）。

**标注一致性提示**：本组 9 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[daily-42958684-f1]]。

**代表断言（原文摘录，未改写）**

- “The most rapidly growing technology is a bacterial monomeric DNA endonuclease called CRISPR/Cas9 (Clustered Regularly Interspaced Short Palindromic Repeats-associated protein 9), w…” — [[ms-10-3389_fgeed-2026-1815812-f2]]（`10.3389/fgeed.2026.1815812`，protein interaction）
- “Further more, the direct delivery of Cas9-sgRNA RNP complexes into protoplasts allows for DNA-free genome editing, effectively avoiding transgene integration and minimizing off-tar…” — [[ms-10-1186_s13765-026-01101-5-f6]]（`10.1186/s13765-026-01101-5`，descriptive/observational）
- “The workflow of CRISPR/Cas9 gene editing comprises selecting target sites, designing and synthesizing sgRNA, introducing transformation constructs or ribonucleoprotein (RNP) in pla…” — [[ms-10-30574_wjarr-2026-31-1-1883-f1]]（`10.30574/wjarr.2026.31.1.1883`，descriptive/observational）

### 2.4 计算工具与数据整合

**规模** 53 条证据 / 40 篇文献；**构成** descriptive/observational(33)、expression/regulation(9)、protein interaction(6)、omics/co-occurrence(3)、phenotypic/association(2)；**因果层** 6 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Plant (unspecified)、Zea mays、Ficus carica，反复出现的实体为TipTracker、MEGA12；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（Wei et al., 2026 [[daily-42764577-f5]]；[[ms-10-1007_s12311-026-02054-7-f3]]；[[ms-10-1007_s40725-026-00283-x-f8]]）。
- **证据层级的张力**：6 条属于遗传扰动/蛋白互作/DNA 结合，47 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（；[[ms-10-1007_s40725-026-00283-x-f8]]）。
- **可检验缺口**：遗传扰动、DNA 结合在本组缺证据；在补齐这些设计前，TipTracker、MEGA12 与“计算工具与数据整合”的方向性关系应作为待检验命题（Wei et al., 2026 [[daily-42764577-f5]]；[[ms-10-1007_s12311-026-02054-7-f3]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|
| Plant (unspecified) | 1 | 3 | 1 | 0 | 9 | 14 |
| Zea mays | 4 | 0 | 0 | 1 | 7 | 12 |
| Ficus carica | 0 | 5 | 0 | 0 | 7 | 12 |
| Oryza sativa | 1 | 0 | 0 | 1 | 9 | 11 |
| Arabidopsis thaliana | 3 | 0 | 1 | 2 | 3 | 9 |

**基因实体（自动标注，前 5）**：TipTracker(2)、MEGA12(1)、AF3(1)、CASP15(1)、CrRNAs(1)（标注覆盖 8/53）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ms-10-30574_wjarr-2026-31-1-1883-f1]]。

**代表断言（原文摘录，未改写）**

- “The fitted model indicates that this overhead interacts with tool count ( ̂βO%×T = −0.033, P = 0.211), a directional pattern that is not retained under cluster-robust inference in …” — [[ms-10-1038_s42256-026-01268-y-f5]]（`10.1038/s42256-026-01268-y`，protein interaction）
- “Lobato (2019) contextualized Netflix’s recommendation infrastructure within the broader geography of digital distribution, showing how algorithmic systems interact with licensing r…” — [[ms-10-3389_fcomm-2026-1830832-f2]]（`10.3389/fcomm.2026.1830832`，protein interaction）
- “For each new system, the AutoIt scripts must be modified to correctly interact with the crucial control buttons of the software GUI, and we provide an illustration of this process …” — [[sel-elife-26792-001-f4]]（`10.7554/eLife.26792.001`，protein interaction）

### 2.5 单细胞与组学方法

**规模** 12 条证据 / 11 篇文献；**构成** omics/co-occurrence(10)、descriptive/observational(1)、expression/regulation(1)；**因果层** 0 条（仅关联/描述，不得写因果）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Zea mays、Arabidopsis thaliana，反复出现的实体为scDblFinder；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[ms-10-3389_fmolb-2026-1795393-f4]]；[[ref-advs-202307835-f1]]；[[ref-bbaa273-f2]]）。
- **证据层级的张力**：本组 0 条因果级证据，全部 12 条为表达、组学或描述性；任何“调控/导致”表述都必须降级为待检验命题（[[ms-10-3389_fmolb-2026-1795393-f4]]；[[ref-advs-202307835-f1]]）。
- **可检验缺口**：遗传扰动、DNA 结合、蛋白互作、表型关联在本组缺证据；在补齐这些设计前，scDblFinder 与“单细胞与组学方法”的方向性关系应作为待检验命题（[[ms-10-3389_fmolb-2026-1795393-f4]]；[[ref-advs-202307835-f1]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|
| Oryza sativa | 1 | 4 | 0 | 5 |
| Zea mays | 1 | 3 | 0 | 4 |
| Arabidopsis thaliana | 1 | 3 | 0 | 4 |
| Plant (unspecified) | 0 | 3 | 0 | 3 |
| Ficus carica | 0 | 2 | 0 | 2 |

**基因实体（自动标注，前 5）**：scDblFinder(1)（标注覆盖 1/12）。

**代表断言（原文摘录，未改写）**

- “The problem of PCR duplicates is more acute when greater numbers of PCR cycles are required to increase the library concentration, as in single-cell RNA-seq, or when the alignment …” — [[ref-gr-209601-116-f4]]（`10.1101/gr.209601.116`，omics/co-occurrence）
- “Collectively, our study represents a benchmark-setting data resource of single-cell transcriptome atlas for rice seedlings and an illustration of exploiting such resources to drive…” — [[ref4-10-1016-j-jgg-2021-06-001-f1]]（`10.1016/j.jgg.2021.06.001`，omics/co-occurrence）
- “Collectively, these advancements expand the applicability of plant single-cell genomics across a wider range of species and tissues, paving the way for comprehensive Plant Cell Atl…” — [[ref-s41592-025-02900-2-f4]]（`10.1038/s41592-025-02900-2`，omics/co-occurrence）

### 2.6 表型组与高通量筛选

**规模** 14 条证据 / 10 篇文献；**构成** descriptive/observational(9)、phenotypic/association(3)、omics/co-occurrence(2)；**因果层** 0 条（仅关联/描述，不得写因果）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Zea mays、Oryza sativa、Triticum aestivum，反复出现的实体为MsDG1、scDblFinder；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（Wei et al., 2026 [[daily-42764577-f5]]；Gao et al., 2026 [[daily-42958684-f5]]；[[ms-10-1007_s00122-026-05354-y-f7]]）。
- **证据层级的张力**：本组 0 条因果级证据，全部 14 条为表达、组学或描述性；任何“调控/导致”表述都必须降级为待检验命题（Wei et al., 2026 [[daily-42764577-f5]]；Gao et al., 2026 [[daily-42958684-f5]]）。
- **可检验缺口**：遗传扰动、DNA 结合、蛋白互作、表达相关在本组缺证据；在补齐这些设计前，MsDG1、scDblFinder 与“表型组与高通量筛选”的方向性关系应作为待检验命题（Wei et al., 2026 [[daily-42764577-f5]]；Gao et al., 2026 [[daily-42958684-f5]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|
| Zea mays | 2 | 0 | 5 | 7 |
| Oryza sativa | 1 | 0 | 5 | 6 |
| Triticum aestivum | 1 | 0 | 4 | 5 |
| Ficus carica | 0 | 1 | 2 | 3 |
| Solanum lycopersicum | 1 | 0 | 1 | 2 |

**基因实体（自动标注，前 5）**：MsDG1(1)、scDblFinder(1)（标注覆盖 2/14）。

**代表断言（原文摘录，未改写）**

- “By integrating multivariate statistical analysis, diﬀerential metabolites screening, chemical classiﬁcation, and KEGG pathway enrichment analysis, we aimed to characterize stage-de…” — [[ms-10-3389_fmicb-2026-1921106-f2]]（`10.3389/fmicb.2026.1921106`，descriptive/observational）
- “We do not attempt a comprehensive review of a broad and often diffuse literature, but rather highlight promising breeding targets based on the magnitude of potential benefits given…” — [[ref-s11104-023-06301-2-f4]]（`10.1007/s11104-023-06301-2`，phenotypic/association）
- “Based on the Breeding 5.0 intelligent breeding framework, AI technologies span the entire breeding pipeline-from predicting gene targets and assessing sgRNA risks to designing func…” — [[daily-42764577-f5]]（`10.1080/15592324.2026.2735211`，descriptive/observational）

### 2.7 数据库与知识资源

**规模** 19 条证据 / 15 篇文献；**构成** descriptive/observational(12)、omics/co-occurrence(4)、expression/regulation(3)；**因果层** 0 条（仅关联/描述，不得写因果）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Arabidopsis thaliana、Zea mays，反复出现的实体为scDblFinder；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（Dörpholz et al., 2026 [[daily-42307005-f1]]；[[ms-10-1007_s00122-026-05354-y-f4]]；[[ms-10-1007_s00203-026-05166-0-f1]]）。
- **证据层级的张力**：本组 0 条因果级证据，全部 19 条为表达、组学或描述性；任何“调控/导致”表述都必须降级为待检验命题（Dörpholz et al., 2026 [[daily-42307005-f1]]；[[ms-10-1007_s00122-026-05354-y-f4]]）。
- **可检验缺口**：遗传扰动、DNA 结合、蛋白互作、表型关联在本组缺证据；在补齐这些设计前，scDblFinder 与“数据库与知识资源”的方向性关系应作为待检验命题（Dörpholz et al., 2026 [[daily-42307005-f1]]；[[ms-10-1007_s00122-026-05354-y-f4]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|
| Oryza sativa | 1 | 2 | 4 | 7 |
| Arabidopsis thaliana | 2 | 1 | 3 | 6 |
| Zea mays | 0 | 1 | 3 | 4 |
| Plant (unspecified) | 1 | 1 | 2 | 4 |
| Dracaena spp. | 0 | 1 | 2 | 3 |

**基因实体（自动标注，前 5）**：scDblFinder(1)（标注覆盖 1/19）。

**代表断言（原文摘录，未改写）**

- “The core idea — that each organism thrives within a specific niche defined by multiple environmental dimensions — maps onto the educational setting where each learner occupies a co…” — [[ms-10-1038_s41598-026-56933-4-f2]]（`10.1038/s41598-026-56933-4`，descriptive/observational）
- “Discussion: Collectively, these findings support a putative “progressive metabolic continuum” model (P→MZ→LZ), illustrating a hypothesized metabolic gradient and a dynamic shift in…” — [[ms-10-3389_fmolb-2026-1795393-f2]]（`10.3389/fmolb.2026.1795393`，descriptive/observational）
- “The CWL script wraps around the processing script and defines how to run the processing script, which parameters and parameter formats are required for execution, and which resourc…” — [[daily-42307005-f1]]（`10.1515/jib-2025-0056`，expression/regulation）

## 3. 跨子主题实体枢纽（自动统计）

下列实体在 **≥2 个子主题**中被独立证据提及。它们本身**不构成机制结论**，但说明该实体是本主题多条研究线的交叉点，值得优先核对证据层级。

| 基因 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| scDblFinder | 4 | 4 | 单细胞与组学方法、数据库与知识资源、测序与文库构建、表型组与高通量筛选 |
| TipTracker | 2 | 5 | 成像与空间定位技术、计算工具与数据整合 |
| MsDG1 | 2 | 2 | 基因编辑与遗传转化、表型组与高通量筛选 |

### 3.1 跨子主题受控叙述

- **交叉实体**：scDblFinder、TipTracker、MsDG1 等实体在 ≥2 个子主题中重复出现；这只能说明多条研究线指向同一候选，不能说明同一机制（Dörpholz et al., 2026 [[daily-42307005-f1]]；Dörpholz et al., 2026 [[daily-42307005-f2]]）。
- **层级不均**：因果层证据在子主题间分布不均，最高为“计算工具与数据整合”（6 条），最低为“单细胞与组学方法”（0 条）；跨子主题比较结论强度前须先对齐这一差异。
- **共同缺口**：七类证据齐全，瓶颈是同一结论的独立复现与条件分层，而非证据类型。

## 4. 研究设计缺口矩阵（子主题 × 证据类型）

> 单元格为证据条数，`—` 表示该组合在本主题无证据。最后一列之后按行读：一行里若前三列全为 `—`，该子主题**没有任何因果层证据**。

| 子主题 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 |
|---|---|---|---|---|---|---|---|
| 测序与文库构建 | — | 1 | — | — | 1 | 4 | 9 |
| 成像与空间定位技术 | — | 2 | — | — | — | — | 9 |
| 基因编辑与遗传转化 | — | 1 | — | — | — | — | 16 |
| 计算工具与数据整合 | — | 6 | — | 9 | 2 | 3 | 33 |
| 单细胞与组学方法 | — | — | — | 1 | — | 10 | 1 |
| 表型组与高通量筛选 | — | — | — | — | 3 | 2 | 9 |
| 数据库与知识资源 | — | — | — | 3 | — | 4 | 12 |

**零因果层子主题（3/7）**：单细胞与组学方法、表型组与高通量筛选、数据库与知识资源。

这些子主题目前只能产出相关性假说；若研究方案把它们写成“X 调控 Y”，属于超越证据的表达，须在方案中降级为待验证命题。

## 5. 可直接引用的因果级证据（自动筛选）

以下 37 条证据的实验设计属于扰动或直接互作，可作为机制论断的一手依据；引用时须核对原文的物种、组织与处理条件。

| 证据页 | DOI | 类型 | 断言（摘录） |
|---|---|---|---|
| [[ms-10-1007_s00216-026-06595-y-f3]] | `10.1007/s00216-026-06595-y` | protein interaction | Serum contains a variety of proteins, ions, and other biological molecules that interact with the sensor surface and enh… |
| [[ms-10-1038_s41467-026-72937-0-f2]] | `10.1038/s41467-026-72937-0` | protein interaction | HSMUG1 binds to DNA via R124, R215 and region H239-K249 hSMUG1 was co-crystallised in the presence of a 12-base long ura… |
| [[ms-10-1038_s41467-026-72937-0-f3]] | `10.1038/s41467-026-72937-0` | protein interaction | The 3′ end of the AP site interacts with T178, while the 5′ phosphate forms hydrogen bonds with S137 and S241. |
| [[ms-10-1038_s41467-026-72937-0-f4]] | `10.1038/s41467-026-72937-0` | protein interaction | Given that SMUG1 has been shown to be involved in telomere processing and to directly interact with Dyskerin pseudouridi… |
| [[ms-10-1038_s41467-026-76730-x-f6]] | `10.1038/s41467-026-76730-x` | protein interaction | Rather than directly activating the receptor, PAMs bind to distinct allosteric sites and selectively enhance the activit… |
| [[ms-10-1038_s41598-026-55253-x-f3]] | `10.1038/s41598-026-55253-x` | protein interaction | The fragmented DNA is then amplified by PCR using primers that bind to the transposase-inserted sequences. |
| [[ms-10-1038_s41598-026-55253-x-f4]] | `10.1038/s41598-026-55253-x` | protein interaction | (i) The RLB primer (from ONT's Rapid PCR Barcoding Kit) binds to the MuA recognition sequence inserted by either FRM or … |
| [[ms-10-1038_s41598-026-55253-x-f5]] | `10.1038/s41598-026-55253-x` | protein interaction | (ii) The MuA3'F primer (an in-house diagnostic primer) binds to the MuA recognition sequence. |
| [[ms-10-1038_s41598-026-55253-x-f7]] | `10.1038/s41598-026-55253-x` | protein interaction | This alternative primer (MuA3'F) was designed to bind to the MuA recognition sequence inserted into the DNA by the trans… |
| [[ms-10-1038_s42256-026-01268-y-f5]] | `10.1038/s42256-026-01268-y` | protein interaction | The fitted model indicates that this overhead interacts with tool count ( ̂βO%×T = −0.033, P = 0.211), a directional pat… |
| [[ms-10-3389_fcomm-2026-1830832-f2]] | `10.3389/fcomm.2026.1830832` | protein interaction | Lobato (2019) contextualized Netflix’s recommendation infrastructure within the broader geography of digital distributio… |
| [[ms-10-3389_fgeed-2026-1815812-f2]] | `10.3389/fgeed.2026.1815812` | protein interaction | The most rapidly growing technology is a bacterial monomeric DNA endonuclease called CRISPR/Cas9 (Clustered Regularly In… |
| [[ms-10-3389_fpls-2026-1855385-f4]] | `10.3389/fpls.2026.1855385` | protein interaction | Under specific ionic conditions, GO can also bind to double-stranded DNA or RNA (Dong et al., 2022; Li et al., 2022). |
| [[ms-10-3389_fpls-2026-1893606-f4]] | `10.3389/fpls.2026.1893606` | genetic perturbation | Dual-target PCR was employed for T-DNA detection, yielding amplification of a 489-bp Bar gene fragment and a 432-bp Ubi1… |
| [[ms-10-3389_fpls-2026-1918195-f5]] | `10.3389/fpls.2026.1918195` | protein interaction | First, they promote the transcription of WRKY23, which directly binds to and activates the promoters of PLETHORA 3 (PLT3… |
| [[ms-10-3389_fpls-2026-1918195-f8]] | `10.3389/fpls.2026.1918195` | DNA binding/regulation | Subsequently, cytokinin signaling triggers the phosphorylation of B-type Arabidopsis RESPONSE REGULATORS (B-ARRs), which… |
| [[ref-1471-2229-12-116-f4]] | `10.1186/1471-2229-12-116` | protein interaction | Of course, the outputs of algorithms do interact with each other, so modification of a segmentation algorithm that leads… |
| [[ref-j-crstbi-2024-100136-f1]] | `10.1016/j.crstbi.2024.100136` | protein interaction | SCARECROW-LIKE15 interacts with HISTONE DEACETYLASE19 and is essential for repressing the seed maturation programme. |
| [[ref-j-crstbi-2024-100136-f8]] | `10.1016/j.crstbi.2024.100136` | protein interaction | Plant HDACs have been shown in previous studies to interact with different regulatory com plexes and other HDACs. |
| [[ref-j-xplc-2022-100508-f2]] | `10.1016/j.xplc.2022.100508` | protein interaction | Different cells interact with each other during this process of continuous differentiation and development. |

（另有 17 条未列出，可在 `evidence/` 按 evidence_type 过滤。）

## 6. 证据间的张力与矛盾（自动筛查）

未筛查到方向相反的表述。注意：这**不等于**结论一致——多数证据只报告单一方向的观察，缺少反证不等于已被重复验证。

## 7. 覆盖与代表性缺口

- **因果级证据占比仅 6.4%**：机制结论的可信度受限于此，建议对排名靠前的子主题定向补做扰动实验或查找已有突变体表型数据。
- **3 个子主题完全没有因果层证据**（单细胞与组学方法、表型组与高通量筛选、数据库与知识资源）：这些方向目前只能写相关性。
- **单篇证据物种 7 个**（Azolla、Fragaria × ananassa、Quercus spp.、Morus alba、Daucus carota…）：跨物种外推缺乏支撑。
- **453 条证据（78%）未命中任何子主题**：说明子主题词表覆盖不足，这部分证据目前无法进入结构性讨论。
- **证据类型以摘要级断言为主**：本知识库对多数文献仅收录摘要/图表级断言，无法支撑实验条件比较与因果推断；全文覆盖率是当前深度的上限约束。
- **文献元数据不全**：论文页 `year` / `journal` 字段覆盖率极低，因此本页不给出发表年份分布，也无法用年份评估时效性；frontmatter 的 `library_papers` 为历史手写值，与 tags 归一化统计相差数倍，**不可引用**。

## 8. 历史正文说明

本页 2026-11-03 之前的正文为人工/LLM 撰写，未与证据逐条对齐，含不可核的行内断言缺引用、格式残留与跨主题内容混入。该正文已原样归档至 `_review/synthesis_legacy_20261103`，保留供追溯，**不得再作为结论来源**。原“与大豆项目关联”的定性判断保留在 frontmatter 的 `soybean_relevance` 字段，其论证过程同样需重新取证。

## 9. 行内引用密度自检

本页正文 4018 个中文字符，行内证据链接 92 处，密度 **11.4 处/500 字**（目标 ≥1）。链接指向证据页，不直接指向出版社；引用前须沿证据页回到原文核对。
