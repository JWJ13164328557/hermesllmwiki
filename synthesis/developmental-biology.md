---

title: "发育生物学 — Synthesis"
created: 2026-06-01
total_evidence: 609
total_papers: 136
library_papers: 779  # 全库按themes归类该主题文献数
type: synthesis
body_status: rebuilt-2026-11-03
tags: [synthesis, development]


soybean_relevance: ⭐高
legacy_archive: _review/synthesis_legacy_20261103/developmental-biology.md
rebuild_rule: evidence-fields-only; no-cross-evidence-inference
rebuild_version: v3

---
# 植物发育生物学 知识综合（证据重建版 v3）

<!-- AUTO-EVIDENCE-STRENGTH:START -->

## 证据覆盖与强度（自动统计，可复算）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据条目 | 609 | 本主题归属的证据对象数 |
| 独立论文 | 136 | 去重后的 PMID/DOI 数 |
| 平均每篇证据数 | 4.48 | <1.0 说明多数论文只贡献 1 条结论 |
| 单条证据论文占比 | 23% | 越高说明"每篇论文一个结论"，系统性弱 |
| 主要物种 | Arabidopsis thaliana(425)、Oryza sativa(234)、Zea mays(230)、Solanum lycopersicum(115)、Nicotiana tabacum(77)、Citrus spp.(76) | 物种过度集中则外推性受限 |
| 证据类型 | descriptive/observational 386；expression/regulation 90；protein interaction 69；DNA binding/regulation 24；genetic perturbation 18；omics/co-occurrence 16 | 表达/关联类居多时，因果结论需打折扣 |

> 归属依据：`themes.py` 标签别名表（高置信）+ 关键词兜底（低置信）。本段由脚本生成，不构成结论；结论性文字须回原文核对。

### 可复核证据索引（前 12 条，按断言长度）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `ref-tab-0120-f2` | 10.1199/tab.0120 | Overexpression of CDC6 or CDT1, E2F targets encoding subunits of the pre-replication compl |
| `ms-10-3389_fgeed-2026-1815812-f1` | 10.3389/fgeed.2026.1815812 | Collectively, this study demonstrates the feasibility of marker-free biolistic-mediated CR |
| `daily-42773404-f5` | 10.1111/nph.71592 | Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) cond |
| `ms-10-1038_s41467-026-77023-z-f3` | 10.1038/s41467-026-77023-z | Using genetic loss-of-function experiments and pharmacological inhibition of FAO both in v |
| `ref-j-pbi-2013-11-011-f1` | 10.1016/j.pbi.2013.11.011 | Expression of both PIN1 and DR5 diminishes in lfy mutant floral primordia, increases after |
| `ref-journal-pbio-0040143-f1` | 10.1371/journal.pbio.0040143 | These results suggests that the SHR:GR fusion protein fully complements the shr-2 mutant w |
| `ref-j-pbi-2009-11-001-f1` | 10.1016/j.pbi.2009.11.001 | Remarkably, CYCD3;1 appears to be also the target of cytokinin signaling and triple mutant |
| `ref-j-pbi-2011-10-008-f4` | 10.1016/j.pbi.2011.10.008 | Current Opinion in Plant Biology 2012, 15:10–16 www.sciencedirect.com silencing of ARR7 an |
| `ms-10-1038_s41467-026-77029-7-f6` | 10.1038/s41467-026-77029-7 | Altering BRC1 levels through overexpression or decapitation leads to dose-dependent change |
| `ref-nph-70171-f1` | 10.1111/nph.70171 | The CALMO- DULIN BINDING PROTEIN 60G (CBP60g), a transcriptional target of NPR3/4, is requ |
| `ms-10-1038_s41467-026-77023-z-f7` | 10.1038/s41467-026-77023-z | Given that etomoxir has been shown to exhibit a variety of off-target effects49, we also s |
| `ref-pnas-2201350119-f1` | 10.1073/pnas.2201350119 | Here we report a root angle regulatory gene termed ENHANCED GRAVI- TROPISM1 (EGT1) that en |

### 证据语义分层

| 证据类型 | 条目数 | 可支持的推断强度 |
|---|---:|---|
| genetic perturbation | 18 | 遗传因果（扰动后表型/表达改变） |
| protein interaction | 69 | 物理互作（Co-IP/Y2H/BiFC/pull-down） |
| DNA binding/regulation | 24 | 直接调控（ChIP/EMSA/启动子报告） |
| expression/regulation | 90 | 表达相关（转录组/qPCR，不能单独推因果） |
| phenotypic/association | 6 | 表型关联（GWAS/QTL/自然变异/田间） |
| omics/co-occurrence | 16 | 组学共现（单细胞簇/共表达网络，非调控） |
| descriptive/observational | 386 | 描述性/背景陈述（未报告可核验的实验设计） |

> 读法：`genetic perturbation` / `protein interaction` / `DNA binding/regulation` 可支持因果或直接调控；`expression/regulation` 与 `omics/co-occurrence` 只能提出假说，不能单独证明调控或因果。

### 遗传扰动类证据（仅高置信规则命中，前 5 条；仍须回原文核实）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `ref-tab-0120-f2` | 10.1199/tab.0120 | Overexpression of CDC6 or CDT1, E2F targets encoding subunits of the pre-replication complex are suf |
| `daily-42773404-f5` | 10.1111/nph.71592 | Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) conditions, bu |
| `ref-j-pbi-2013-11-011-f1` | 10.1016/j.pbi.2013.11.011 | Expression of both PIN1 and DR5 diminishes in lfy mutant floral primordia, increases after inducible |
| `ref-j-pbi-2009-11-001-f1` | 10.1016/j.pbi.2009.11.001 | Remarkably, CYCD3;1 appears to be also the target of cytokinin signaling and triple mutants for all  |
| `ref-j-pbi-2011-10-008-f4` | 10.1016/j.pbi.2011.10.008 | Current Opinion in Plant Biology 2012, 15:10–16 www.sciencedirect.com silencing of ARR7 and ARR15 re |

### 正文状态

> frontmatter 标记 `body_status: rebuilt-*` 的页面，其子主题正文由 `rebuild_synthesis_body.py` 按本页证据确定性重建；本自动段是该快照的统计摘要。未标记的页面保留历史正文，机制性表述须逐条回原文核对，不得仅凭本页引用。

<!-- AUTO-EVIDENCE-STRENGTH:END -->

> 本页正文于 2026-11-03 由 `rebuild_synthesis_body.py` 从 **609 条证据对象 / 136 篇文献**确定性重建：所有陈述均可回溯到下列证据页；英文为原文摘录，未经改写；不含跨证据的推测性归纳。历史人工正文已归档至 `_review/synthesis_legacy_20261103`，不再作为本页结论来源。
>
> 阅读约定：`遗传扰动` / `蛋白互作` / `DNA 结合` 三类证据才支持“因果”或“直接调控”的表述；`表达相关` 与 `组学共现` 只能提出关联性假说。

## 0. 综述提要（受控生成）

本主题当前纳入 **609 条证据 / 136 篇文献**。规则判定为因果或直接调控的 **111 条（18.2%）**；剔除方法描述、相关性措辞与无基因实体标注的条目后，可用于提要的 **50 条**。可判定程度最高的结论集中在ZmSPL12、BRC1、CYCD3：Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) conditions, but this effect was substantially attenuat…（[[daily-42773404-f5]]）；Altering BRC1 levels through overexpression or decapitation leads to dose-dependent changes in H3K27me3 deposition at FOD gene loci, enablin…（[[ms-10-1038_s41467-026-77029-7-f6]]）；Remarkably, CYCD3;1 appears to be also the target of cytokinin signaling and triple mutants for all three CYCD3 subfamily members in Arabido…（[[ref-j-pbi-2009-11-001-f1]]）。研究重心位于“分生组织维持与干细胞稳态”（115 条证据，占 19%）。证据的物种分布以 Arabidopsis thaliana 为首（425 条，70%）。七类证据均有覆盖，主要瓶颈从“类型缺失”转为“同一结论的独立复现不足”。阅读时须区分两类陈述：因果级证据支撑的“已证机制”，以及表达/组学/描述性证据提示的“候选关联”；后者不得改写成调控或因果。

> 提要由脚本按证据类型与实体计数生成，不含跨证据的机制外推；逐条依据见第 2–3 节。

## 1. 主题概览（自动统计）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据对象 | 609 | 本主题归属的证据条目数 |
| 独立文献（DOI/PMID 去重） | 136 | 去重后的论文数 |
| 平均每篇证据数 | 4.48 | 接近 1.0 说明每篇论文只贡献一条结论，系统性弱 |
| 单条证据论文占比 | 23%（31/136） | 越高说明证据碎片化越严重 |
| 证据类型构成 | descriptive/observational(386)、expression/regulation(90)、protein interaction(69)、DNA binding/regulation(24)、genetic perturbation(18)、omics/co-occurrence(16)、phenotypic/association(6) | 描述性占多数时机制结论需打折扣 |
| 类型标注置信度 | low(448)、medium(146)、high(15) | 低置信度标注须回原文核对 |
| 主要物种 | Arabidopsis thaliana(425)、Oryza sativa(234)、Zea mays(230)、Solanum lycopersicum(115)、Nicotiana tabacum(77)、Citrus spp.(76) | 物种过度集中则外推性受限 |
| 子主题覆盖 | 7/7（证据 <5 条的 0 个） | 覆盖缺口见第 7 节 |
| 未命中任何子主题的证据 | 329（54%） | 占比高说明子主题词表或证据文本需扩表 |

因果级证据共 **111 条**，占本主题证据的 **18.2%**。这一比例决定本主题哪些结论可以写成机制，哪些只能写成相关性。

物种主导度：**Arabidopsis thaliana** 出现在 425 条证据（70%）。分布较分散，单物种主导风险较低，但需注意各物种证据层级是否可比。

## 2. 子主题分解（按证据重建）

> 一条证据可同时命中多个子主题（共 77 条跨组），因此各子主题计数之和大于总证据数。物种×类型交叉表只统计已标注字段，空单元格表示该组合无证据，不等于不存在相应生物学过程。凡“因果层 0 条”的子主题，其代表断言只能读作相关性，不得改写为调控或因果。

### 2.1 分生组织维持与干细胞稳态

**规模** 115 条证据 / 53 篇文献；**构成** descriptive/observational(61)、expression/regulation(27)、protein interaction(13)、omics/co-occurrence(6)、DNA binding/regulation(4)、phenotypic/association(2)；**因果层** 19 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Zea mays，反复出现的实体为CLV3、ARR15、auxin、sucrose；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f1]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f3]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f4]]）。
- **证据层级的张力**：19 条属于遗传扰动/蛋白互作/DNA 结合，96 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f8]]；[[daily-42773404-f3]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f1]]）。
- **可检验缺口**：本组七类证据均有覆盖，主要缺口从“类型缺失”转为“同一结论的独立复现与条件分层不足”，应以跨实验室重复和统一条件比较来检验（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f8]]；[[daily-42773404-f3]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 2 | 11 | 3 | 22 | 2 | 2 | 45 | 87 |
| Oryza sativa | 1 | 8 | 4 | 13 | 1 | 0 | 25 | 52 |
| Zea mays | 0 | 7 | 3 | 15 | 0 | 1 | 18 | 44 |
| Solanum lycopersicum | 0 | 4 | 1 | 9 | 1 | 0 | 12 | 27 |
| Citrus spp. | 2 | 3 | 0 | 5 | 2 | 1 | 13 | 26 |

**基因实体（自动标注，前 5）**：CLV3(5)、ARR15(3)、ARR7(3)、WOX5(3)、TCX2(3)（标注覆盖 44/115）。

**化合物实体（自动标注，前 5）**：auxin(10)、sucrose(1)（标注覆盖 11/115）。

**代表断言（原文摘录，未改写）**

- “KEY WORDS: Arabidopsis thaliana, Cell detachment, Cell wall, NAC transcription factor, Root cap INTRODUCTION The root cap has unique functions that facilitate root growth through t…” — [[ref-dev-142331-f5]]（`10.1242/dev.142331`，protein interaction）
- “While it has been shown that SHR-SCR can bind to JACKDAW and MAGPIE (and may be required to do so for SHR-SCR DNA-binding function), the expression domains of JACKDAW and MAGPIE ar…” — [[ref-j-tig-2017-05-002-f6]]（`10.1016/j.tig.2017.05.002`，protein interaction）
- “This genetic pathway de®nes a mechanism for differentiating between stem cells and organ founder cells within the shoot apical meristem and demonstrates that genes expressed in org…” — [[ref-35050091-f5]]（`10.1038/35050091`，protein interaction）

### 2.2 细胞分裂与细胞周期

**规模** 24 条证据 / 10 篇文献；**构成** descriptive/observational(12)、protein interaction(8)、DNA binding/regulation(2)、genetic perturbation(1)、expression/regulation(1)；**因果层** 11 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Oryza sativa，反复出现的实体为RBR1、CYCD3；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[ms-10-1038_s41598-026-65673-4-f3]]；[[ref-978-1-4939-3142-2_13-f3]]；[[ref-Chapter-Three---Defining-the-P-f1]]）。
- **证据层级的张力**：11 条属于遗传扰动/蛋白互作/DNA 结合，13 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[ref-j-pbi-2019-03-010-f1]]；[[ref-j-pbi-2019-03-010-f3]]；[[ref-tpc-106-044834-f1]]）。
- **可检验缺口**：表型关联、组学共现在本组缺证据；在补齐这些设计前，RBR1、CYCD3 与“细胞分裂与细胞周期”的方向性关系应作为待检验命题（[[ms-10-1038_s41598-026-65673-4-f3]]；[[ref-978-1-4939-3142-2_13-f3]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 0 | 5 | 1 | 1 | 6 | 13 |
| Zea mays | 1 | 4 | 0 | 1 | 5 | 11 |
| Oryza sativa | 0 | 4 | 1 | 1 | 3 | 9 |
| Nicotiana tabacum | 1 | 3 | 0 | 0 | 4 | 8 |
| Solanum lycopersicum | 1 | 3 | 0 | 0 | 2 | 6 |

**基因实体（自动标注，前 5）**：RBR1(2)、CYCD3(1)、CDC6(1)、CDT1(1)、CYCB1(1)（标注覆盖 5/24）。

**代表断言（原文摘录，未改写）**

- “Overexpression of CDC6 or CDT1, E2F targets encoding subunits of the pre-replication complex are sufficient to increase ploidy level in trichomes (Castellano et al., 2001; Castella…” — [[ref-tab-0120-f2]]（`10.1199/tab.0120`，genetic perturbation）
- “ICK/KRP proteins are generally thought to interact with CDKA and CYCDs (Wang et al., 1998; De Veylder et al., 2001), although two recent reports indicate that some family members m…” — [[ref-tpc-106-044834-f4]]（`10.1105/tpc.106.044834`，protein interaction）
- “After initially interacting with another transcription factor, SCARECROW (SCR), together they activate a D-type cyclin, which specifically regulates this asymmetric cell division.” — [[ref-Chapter-Three---Defining-the-P-f1]]（`10.1016/bs.ctdb.2015.12.002`，protein interaction）

### 2.3 细胞命运决定与分化

**规模** 66 条证据 / 35 篇文献；**构成** descriptive/observational(43)、expression/regulation(15)、protein interaction(3)、omics/co-occurrence(3)、genetic perturbation(1)、DNA binding/regulation(1)；**因果层** 5 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Zea mays，反复出现的实体为EpSC、VND6、auxin、brassinosteroid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[b3-qnkDB6_AeT3N0ZaAwqrgng-f4]]；[[b3-qnkDB6_AeT3N0ZaAwqrgng-f5]]；[[endodermis-800-dynamic-genes]]）。
- **证据层级的张力**：5 条属于遗传扰动/蛋白互作/DNA 结合，61 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[b3-qnkDB6_AeT3N0ZaAwqrgng-f5]]；[[ref-koab243-f2]]；[[endodermis-800-dynamic-genes]]）。
- **可检验缺口**：表型关联在本组缺证据；在补齐这些设计前，EpSC、VND6、auxin 与“细胞命运决定与分化”的方向性关系应作为待检验命题（[[b3-qnkDB6_AeT3N0ZaAwqrgng-f4]]；[[b3-qnkDB6_AeT3N0ZaAwqrgng-f5]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 0 | 3 | 0 | 14 | 1 | 31 | 49 |
| Oryza sativa | 0 | 3 | 0 | 6 | 0 | 16 | 25 |
| Zea mays | 0 | 3 | 0 | 9 | 0 | 10 | 22 |
| Ficus carica | 1 | 0 | 1 | 0 | 0 | 7 | 9 |
| Solanum lycopersicum | 0 | 0 | 0 | 4 | 0 | 5 | 9 |

**基因实体（自动标注，前 5）**：EpSC(2)、VND6(2)、VND7(2)、WIND1(2)、AGL6(1)（标注覆盖 17/66）。

**化合物实体（自动标注，前 5）**：auxin(3)、brassinosteroid(1)（标注覆盖 4/66）。

**代表断言（原文摘录，未改写）**

- “Using genetic loss-of-function experiments and pharmacological inhibition of FAO both in vitro and in vivo, we show that blocking this metabolic pathway disrupts EpSC differentiati…” — [[ms-10-1038_s41467-026-77023-z-f3]]（`10.1038/s41467-026-77023-z`，genetic perturbation）
- “Rice SEP proteins of the LOFSEP subclade (OsMADS1, OsMADS5, and OsMADS34) are critical for spikelet and floret organ identity and have been shown to interact with SQUAMOSA proteins…” — [[ref-koab243-f2]]（`10.1093/plcell/koab243`，protein interaction）
- “In tetraploid wheat, AGL6 interacts with multiple classes of MADS-box genes within the ABCDE model, coordinating their functions to regulate floral organ differentiation (Kong et a…” — [[b3-qnkDB6_AeT3N0ZaAwqrgng-f5]]（`10.1007/s44412-025-00004-4`，protein interaction）

### 2.4 器官发生与形态建成

**规模** 35 条证据 / 28 篇文献；**构成** descriptive/observational(17)、expression/regulation(8)、protein interaction(5)、genetic perturbation(3)、omics/co-occurrence(1)、DNA binding/regulation(1)；**因果层** 9 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Zea mays，反复出现的实体为WOX11、ZmSPL12、auxin、flavonoid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[daily-42773404-f5]]；[[dpdf-10-1002-advs-f5]]；[[ms-10-1007_s44372-026-00675-0-f1]]）。
- **证据层级的张力**：9 条属于遗传扰动/蛋白互作/DNA 结合，26 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[daily-42773404-f5]]；[[ref-j-tig-2017-05-002-f4]]；[[ms-10-67693_bjcr-3jqlrcre-f6]]）。
- **可检验缺口**：表型关联在本组缺证据；在补齐这些设计前，WOX11、ZmSPL12、auxin 与“器官发生与形态建成”的方向性关系应作为待检验命题（[[daily-42773404-f5]]；[[dpdf-10-1002-advs-f5]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 2 | 4 | 1 | 7 | 1 | 10 | 25 |
| Oryza sativa | 2 | 2 | 1 | 2 | 1 | 7 | 15 |
| Zea mays | 3 | 2 | 1 | 0 | 1 | 2 | 9 |
| Citrus spp. | 0 | 0 | 0 | 2 | 0 | 7 | 9 |
| Solanum lycopersicum | 1 | 0 | 0 | 0 | 0 | 4 | 5 |

**基因实体（自动标注，前 5）**：WOX11(2)、ZmSPL12(1)、ABA2(1)、ARF2(1)、DA1(1)（标注覆盖 16/35）。

**化合物实体（自动标注，前 5）**：auxin(6)、flavonoid(1)（标注覆盖 7/35）。

**代表断言（原文摘录，未改写）**

- “Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) conditions, but this effect was substantially attenuated under soil compaction stress, resulti…” — [[daily-42773404-f5]]（`10.1111/nph.71592`，genetic perturbation）
- “The direct effect of CO2 on root biomass may be weaker, and its effect often interacts with environmental factors such as water status or temperature, for example, CO2 can indirect…” — [[ms-10-3389_fpls-2026-1830107-f1]]（`10.3389/fpls.2026.1830107`，protein interaction）
- “Based on their structural similarity, it is tempting to speculate that the SYMRKL1 and SYMRK ectodomains interact with the same proteins and/or bind the same ligand and fine-tune i…” — [[ref-s41467-023-42911-1-f2]]（`10.1038/s41467-023-42911-1`，protein interaction）

### 2.5 激素与发育信号整合

**规模** 53 条证据 / 33 篇文献；**构成** descriptive/observational(25)、expression/regulation(14)、DNA binding/regulation(7)、protein interaction(4)、genetic perturbation(2)、omics/co-occurrence(1)；**因果层** 13 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Zea mays，反复出现的实体为WOX11、ARR1、auxin、ethylene；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f3]]；[[daily-42773404-f1]]；[[daily-42773404-f3]]）。
- **证据层级的张力**：13 条属于遗传扰动/蛋白互作/DNA 结合，40 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[daily-42773404-f3]]；[[ref-annurev-arplant-042811-10-f2]]；[[ms-10-5539_jas-v18n7p35-f4]]）。
- **可检验缺口**：表型关联在本组缺证据；在补齐这些设计前，WOX11、ARR1、auxin 与“激素与发育信号整合”的方向性关系应作为待检验命题（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f3]]；[[daily-42773404-f1]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 2 | 3 | 6 | 13 | 1 | 18 | 43 |
| Oryza sativa | 1 | 2 | 4 | 3 | 1 | 9 | 20 |
| Zea mays | 0 | 2 | 6 | 3 | 0 | 7 | 18 |
| Solanum lycopersicum | 0 | 1 | 3 | 2 | 0 | 4 | 10 |
| Rosa spp. | 0 | 0 | 0 | 4 | 0 | 2 | 6 |

**基因实体（自动标注，前 5）**：WOX11(3)、ARR1(3)、AHP6(3)、ZmSPL12(2)、ZmYUC5(2)（标注覆盖 29/53）。

**化合物实体（自动标注，前 5）**：auxin(36)、ethylene(4)、abscisic acid(2)、brassinosteroid(1)、gibberellin(1)（标注覆盖 39/53）。

**代表断言（原文摘录，未改写）**

- “STM directly activates transcription of the cytokinin biosynthetic enzyme gene IPT7 in the shoot meristem, and exogenous application of cytokinins or expression of a cytokinin bios…” — [[ref-annurev-arplant-042811-10-f2]]（`10.1146/annurev-arplant-042811-105555`，DNA binding/regulation）
- “More in-depth studies found that WUS directly regulates additional cytokininand auxin-related genes, possibly controlling the balance between these two hormones, and also regulates…” — [[10-1146-annurev-arplant-042817-f3]]（`10.1146/annurev-arplant-042817`，DNA binding/regulation）
- “ZmSPL12 directly binds to the promoter of the auxin biosynthesis gene ZmYUC5 and suppresses its expression, establishing a buffered basal auxin state in root tips, preventing droug…” — [[daily-42773404-f3]]（`10.1111/nph.71592`，DNA binding/regulation）

### 2.6 表观调控与发育可塑性

**规模** 25 条证据 / 14 篇文献；**构成** descriptive/observational(15)、expression/regulation(6)、DNA binding/regulation(2)、protein interaction(2)；**因果层** 4 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Oryza sativa，反复出现的实体为AtGCN5、HAG1、auxin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[b3-qnkDB6_AeT3N0ZaAwqrgng-f1]]；[[daily-42773404-f1]]；[[dpdf-10-1038-s41586-026-10644-y-f4]]）。
- **证据层级的张力**：4 条属于遗传扰动/蛋白互作/DNA 结合，21 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[ref-gb-2009-10-2-210-f2]]；[[ref-j-molp-2026-03-005-f2]]；[[ms-10-1038_s41467-026-77029-7-f2]]）。
- **可检验缺口**：遗传扰动、表型关联、组学共现在本组缺证据；在补齐这些设计前，AtGCN5、HAG1、auxin 与“表观调控与发育可塑性”的方向性关系应作为待检验命题（[[b3-qnkDB6_AeT3N0ZaAwqrgng-f1]]；[[daily-42773404-f1]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | DNA 结合 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|---|
| Arabidopsis thaliana | 2 | 2 | 3 | 8 | 15 |
| Zea mays | 1 | 1 | 2 | 10 | 14 |
| Oryza sativa | 0 | 0 | 1 | 7 | 8 |
| Nicotiana tabacum | 1 | 1 | 1 | 5 | 8 |
| Solanum lycopersicum | 1 | 0 | 0 | 3 | 4 |

**基因实体（自动标注，前 5）**：AtGCN5(5)、HAG1(2)、ZmSPL12(1)、ZmYUC5(1)、BRC1(1)（标注覆盖 12/25）。

**化合物实体（自动标注，前 5）**：auxin(1)（标注覆盖 1/25）。

**代表断言（原文摘录，未改写）**

- “Thebromodomain binds to acetylated histone lysine motifs (Zeng and Zhou, 2002), and therefore can be considered as a reader of histoneacetylationmarkers.T-DNAinsertionsingcn5-1andg…” — [[ref-ssq018-f8]]（`10.1093/mp/ssq018`，protein interaction）
- “[1] use chromatin immunoprecipitation and electrophoretic mobility shift experiments to show that the ARR1 protein interacts with the SHY2 promoter in vivo and with a GATC-containi…” — [[ref-gb-2009-10-2-210-f2]]（`10.1186/gb-2009-10-2-210`，DNA binding/regulation）
- “When compared with the YFP fluorescence observed for the class II histone deacetylase HDA5, which is known to localize to the nucleus but does not directly interact with WIND1 (Ali…” — [[ref-j-molp-2026-03-005-f2]]（`10.1016/j.molp.2026.03.005`，protein interaction）

### 2.7 再生与愈伤组织形成

**规模** 50 条证据 / 27 篇文献；**构成** descriptive/observational(35)、expression/regulation(9)、omics/co-occurrence(4)、protein interaction(2)；**因果层** 2 条（可支撑有限机制表述）。

> 本组仅 2 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 48 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Ficus carica、Solanum lycopersicum，反复出现的实体为WIND1、CB037、auxin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[dpdf-10-1038-s41586-026-10644-y-f4]]；[[dpdf-10-1111-pce-f10]]；[[ms-10-1007_s12374-026-09525-8-f4]]）。
- **证据层级的张力**：2 条属于遗传扰动/蛋白互作/DNA 结合，48 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[ref-nph-70171-f7]]；[[ms-10-1038_s41598-026-75301-w-f4]]）。
- **可检验缺口**：遗传扰动、DNA 结合、表型关联在本组缺证据；在补齐这些设计前，WIND1、CB037、auxin 与“再生与愈伤组织形成”的方向性关系应作为待检验命题（[[dpdf-10-1038-s41586-026-10644-y-f4]]；[[dpdf-10-1111-pce-f10]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|
| Arabidopsis thaliana | 2 | 5 | 2 | 15 | 24 |
| Ficus carica | 0 | 1 | 1 | 9 | 11 |
| Solanum lycopersicum | 0 | 0 | 2 | 9 | 11 |
| Zea mays | 2 | 0 | 2 | 7 | 11 |
| Oryza sativa | 2 | 1 | 0 | 7 | 10 |

**基因实体（自动标注，前 5）**：WIND1(3)、CB037(2)、EMF2(1)、ARF6(1)、ARF8(1)（标注覆盖 10/50）。

**化合物实体（自动标注，前 5）**：auxin(5)（标注覆盖 5/50）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ms-10-1007_s12374-026-09525-8-f4]]。

**代表断言（原文摘录，未改写）**

- “Commensal and beneficial microbes also interact with the host immunity and influence the hormonal system directly by producing phytohormones and their mimics or indirectly via immu…” — [[ref-nph-70171-f3]]（`10.1111/nph.70171`，protein interaction）
- “Pinus roxburghii regeneration In Vitro was significantly influenced by the type and concentration of plant growth regulators as well as the pH of the culture medium.The findings em…” — [[ms-10-67693_bjcr-3jqlrcre-f5]]（`10.67693/bjcr-3jqlrcre`，descriptive/observational）
- “Inhibition of HISTONE ACETYLTRANSFERASE OF THE GNAT/MYST SUPERFAMILY 1/GENERAL CON- TROL NONREPRESSED 5 (HAG1/GCN5) or histone deacetylases interferes with hormone-induced callus f…” — [[ref-s42003-019-0646-5-f2]]（`10.1038/s42003-019-0646-5`，expression/regulation）

## 3. 跨子主题实体枢纽（自动统计）

下列实体在 **≥2 个子主题**中被独立证据提及。它们本身**不构成机制结论**，但说明该实体是本主题多条研究线的交叉点，值得优先核对证据层级。

| 基因 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| WOX11 | 5 | 9 | 再生与愈伤组织形成、分生组织维持与干细胞稳态、器官发生与形态建成、激素与发育信号整合、细胞命运决定与分化 |
| WIND1 | 4 | 7 | 再生与愈伤组织形成、分生组织维持与干细胞稳态、细胞命运决定与分化、表观调控与发育可塑性 |
| ARR1 | 4 | 6 | 器官发生与形态建成、激素与发育信号整合、细胞命运决定与分化、表观调控与发育可塑性 |
| ZmSPL12 | 4 | 5 | 分生组织维持与干细胞稳态、器官发生与形态建成、激素与发育信号整合、表观调控与发育可塑性 |
| CYCD3 | 3 | 4 | 分生组织维持与干细胞稳态、激素与发育信号整合、细胞分裂与细胞周期 |
| SHY2 | 3 | 4 | 器官发生与形态建成、激素与发育信号整合、表观调控与发育可塑性 |
| ZmYUC5 | 3 | 4 | 分生组织维持与干细胞稳态、激素与发育信号整合、表观调控与发育可塑性 |
| ABPH1 | 3 | 3 | 分生组织维持与干细胞稳态、器官发生与形态建成、激素与发育信号整合 |
| PIN1 | 3 | 3 | 分生组织维持与干细胞稳态、器官发生与形态建成、激素与发育信号整合 |
| ARR15 | 2 | 5 | 分生组织维持与干细胞稳态、激素与发育信号整合 |

| 化合物 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| auxin | 6 | 61 | 再生与愈伤组织形成、分生组织维持与干细胞稳态、器官发生与形态建成、激素与发育信号整合、细胞命运决定与分化、表观调控与发育可塑性 |
| brassinosteroid | 2 | 2 | 激素与发育信号整合、细胞命运决定与分化 |

### 3.1 跨子主题受控叙述

- **交叉实体**：WOX11、WIND1、ARR1、ZmSPL12、CYCD3 等实体在 ≥2 个子主题中重复出现；这只能说明多条研究线指向同一候选，不能说明同一机制（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f1]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f3]]）。
- **层级不均**：因果层证据在子主题间分布不均，最高为“分生组织维持与干细胞稳态”（19 条），最低为“再生与愈伤组织形成”（2 条）；跨子主题比较结论强度前须先对齐这一差异。
- **共同缺口**：七类证据齐全，瓶颈是同一结论的独立复现与条件分层，而非证据类型。

## 4. 研究设计缺口矩阵（子主题 × 证据类型）

> 单元格为证据条数，`—` 表示该组合在本主题无证据。最后一列之后按行读：一行里若前三列全为 `—`，该子主题**没有任何因果层证据**。

| 子主题 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 |
|---|---|---|---|---|---|---|---|
| 分生组织维持与干细胞稳态 | 2 | 13 | 4 | 27 | 2 | 6 | 61 |
| 细胞分裂与细胞周期 | 1 | 8 | 2 | 1 | — | — | 12 |
| 细胞命运决定与分化 | 1 | 3 | 1 | 15 | — | 3 | 43 |
| 器官发生与形态建成 | 3 | 5 | 1 | 8 | — | 1 | 17 |
| 激素与发育信号整合 | 2 | 4 | 7 | 14 | — | 1 | 25 |
| 表观调控与发育可塑性 | — | 2 | 2 | 6 | — | — | 15 |
| 再生与愈伤组织形成 | — | 2 | — | 9 | — | 4 | 35 |

所有已有证据的子主题都至少含 1 条因果/直接互作级证据，机制表述具备最低限度的实验托底。

## 5. 可直接引用的因果级证据（自动筛选）

以下 111 条证据的实验设计属于扰动或直接互作，可作为机制论断的一手依据；引用时须核对原文的物种、组织与处理条件。

| 证据页 | DOI | 类型 | 断言（摘录） |
|---|---|---|---|
| [[10-1146-annurev-arplant-042817-f3]] | `10.1146/annurev-arplant-042817` | DNA binding/regulation | More in-depth studies found that WUS directly regulates additional cytokininand auxin-related genes, possibly controllin… |
| [[10-1146-annurev-arplant-042817-f4]] | `10.1146/annurev-arplant-042817` | protein interaction | HOMEODOMAIN LEUCINE ZIPPER (HD-ZIP III) genes, whose protein products interact with the type-B RRs and bind the same WUS… |
| [[10-1146-annurev-arplant-042817-f7]] | `10.1146/annurev-arplant-042817` | protein interaction | CIKs also interact with other CLV receptors and are phosphorylated by CLV1, suggesting that they act as a direct downstr… |
| [[10-1146-annurev-arplant-042817-f8]] | `10.1146/annurev-arplant-042817` | protein interaction | CT2/Gα interacts with the β and γ subunits, and, indeed, Gβ mutants in Arabidopsis have enlarged meristems and function … |
| [[b3-qnkDB6_AeT3N0ZaAwqrgng-f5]] | `10.1007/s44412-025-00004-4` | protein interaction | In tetraploid wheat, AGL6 interacts with multiple classes of MADS-box genes within the ABCDE model, coordinating their f… |
| [[daily-42773404-f3]] | `10.1111/nph.71592` | DNA binding/regulation | ZmSPL12 directly binds to the promoter of the auxin biosynthesis gene ZmYUC5 and suppresses its expression, establishing… |
| [[daily-42773404-f5]] | `10.1111/nph.71592` | genetic perturbation | Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) conditions, but this effect was su… |
| [[ms-10-1038_s41467-026-77023-z-f3]] | `10.1038/s41467-026-77023-z` | genetic perturbation | Using genetic loss-of-function experiments and pharmacological inhibition of FAO both in vitro and in vivo, we show that… |
| [[ms-10-1038_s41467-026-77023-z-f7]] | `10.1038/s41467-026-77023-z` | genetic perturbation | Given that etomoxir has been shown to exhibit a variety of off-target effects49, we also suppressed mitochondrial FAO by… |
| [[ms-10-1038_s41467-026-77029-7-f3]] | `10.1038/s41467-026-77029-7` | protein interaction | BRC1/TB1 interacts with and suppresses the florigen protein FT, thereby influencing floral transition, seasonal growth, … |
| [[ms-10-1038_s41467-026-77029-7-f6]] | `10.1038/s41467-026-77029-7` | genetic perturbation | Altering BRC1 levels through overexpression or decapitation leads to dose-dependent changes in H3K27me3 deposition at FO… |
| [[ms-10-1038_s41467-026-77573-2-f1]] | `10.1038/s41467-026-77573-2` | DNA binding/regulation | STK directly regulates sugar metabolism-related genes MADS-box transcription factors regulate transcription by binding c… |
| [[ms-10-1038_s41467-026-77573-2-f2]] | `10.1038/s41467-026-77573-2` | DNA binding/regulation | This suggests that, although STK directly regulates many genes, several of the DEGs in the abs stk mutant compared to wt… |
| [[ms-10-33545_2618060x-2026-v9-i9sa-6455-f1]] | `10.33545/2618060x.2026.v9.i9sa.6455` | protein interaction | Ethylene interacts with auxin and other hormonal pathways to regulate cell division, root primordium initiation and subs… |
| [[ms-10-3389_fgeed-2026-1815812-f1]] | `10.3389/fgeed.2026.1815812` | genetic perturbation | Collectively, this study demonstrates the feasibility of marker-free biolistic-mediated CRISPR/Cas9 editing in pigeonpea… |
| [[ms-10-3389_fgeed-2026-1815812-f2]] | `10.3389/fgeed.2026.1815812` | protein interaction | The most rapidly growing technology is a bacterial monomeric DNA endonuclease called CRISPR/Cas9 (Clustered Regularly In… |
| [[ms-10-3389_fmicb-2026-1951767-f1]] | `10.3389/fmicb.2026.1951767` | protein interaction | Beneficial microorganisms also interact with pollinators and natu ral enemies of pests. |
| [[ms-10-3389_fpls-2026-1830107-f1]] | `10.3389/fpls.2026.1830107` | protein interaction | The direct effect of CO2 on root biomass may be weaker, and its effect often interacts with environmental factors such a… |
| [[ms-10-3389_fpls-2026-1893606-f4]] | `10.3389/fpls.2026.1893606` | genetic perturbation | Dual-target PCR was employed for T-DNA detection, yielding amplification of a 489-bp Bar gene fragment and a 432-bp Ubi1… |
| [[ref-35050091-f1]] | `10.1038/35050091` | protein interaction | In contrast, several other genes known to interact with STM, including the CLV genes, WUS and CUC2 (refs 23, 24, 25), ar… |

（另有 91 条未列出，可在 `evidence/` 按 evidence_type 过滤。）

## 6. 证据间的张力与矛盾（自动筛查）

自动筛查发现 4 组“同一基因、方向相反”的表述。这类冲突通常来自物种、组织或处理条件不同，**不宜简单判定一方错误**，而应作为条件分层实验的设计依据。

| 基因 | 冲突类型 | 涉及来源（截断） |
|---|---|---|
| CLV3 | regulation direction dispute | [[10-1146-annurev-arplant-042817]]；[[10-1146-annurev-arplant-042817]]；[[ref-annurev-arplant-042811-10]] |
| BRC1 | regulation direction dispute | [[ms-10-1038_s41467-026-77029-7]]；[[ms-10-1038_s41467-026-77029-7]]；[[ms-10-1038_s41467-026-77029-7]] |
| TB1 | regulation direction dispute | [[ms-10-1038_s41467-026-77029-7]]；[[ms-10-1038_s41467-026-77029-7]] |
| MYB36 | regulation direction dispute | [[ref-Chapter-Three---Defining-the-P]]；[[ref-j-tig-2017-05-002]]；[[ref-j-tig-2017-05-002]] |

> 筛查规则为“激活/抑制”等对立动词共现，属关键词启发式，可能误报；每条冲突都必须回原文核对实验条件后才能采信。

## 7. 覆盖与代表性缺口

- **单篇证据物种 7 个**（Catharanthus roseus、Punica granatum、Cicer arietinum、Ceratopteris richardii、Quercus spp.…）：跨物种外推缺乏支撑。
- **329 条证据（54%）未命中任何子主题**：说明子主题词表覆盖不足，这部分证据目前无法进入结构性讨论。
- **证据类型以摘要级断言为主**：本知识库对多数文献仅收录摘要/图表级断言，无法支撑实验条件比较与因果推断；全文覆盖率是当前深度的上限约束。
- **文献元数据不全**：论文页 `year` / `journal` 字段覆盖率极低，因此本页不给出发表年份分布，也无法用年份评估时效性；frontmatter 的 `library_papers` 为历史手写值，与 tags 归一化统计相差数倍，**不可引用**。

## 8. 历史正文说明

本页 2026-11-03 之前的正文为人工/LLM 撰写，未与证据逐条对齐，含不可核的行内断言缺引用、格式残留与跨主题内容混入。该正文已原样归档至 `_review/synthesis_legacy_20261103`，保留供追溯，**不得再作为结论来源**。原“与大豆项目关联”的定性判断保留在 frontmatter 的 `soybean_relevance` 字段，其论证过程同样需重新取证。

## 9. 行内引用密度自检

本页正文 4389 个中文字符，行内证据链接 113 处，密度 **12.9 处/500 字**（目标 ≥1）。链接指向证据页，不直接指向出版社；引用前须沿证据页回到原文核对。
