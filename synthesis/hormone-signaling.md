---

title: "激素与信号转导 — Synthesis"
created: 2026-06-01
total_evidence: 655
total_papers: 171
library_papers: 473  # 全库按themes归类该主题文献数
type: synthesis
body_status: rebuilt-2026-11-03
tags: [hormone, signaling, synthesis]
legacy_archive: _review/synthesis_legacy_20261103/hormone-signaling.md
rebuild_rule: evidence-fields-only; no-cross-evidence-inference
rebuild_version: v3

---
# 激素与信号转导 知识综合（证据重建版 v3）

<!-- AUTO-EVIDENCE-STRENGTH:START -->

## 证据覆盖与强度（自动统计，可复算）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据条目 | 655 | 本主题归属的证据对象数 |
| 独立论文 | 171 | 去重后的 PMID/DOI 数 |
| 平均每篇证据数 | 3.83 | <1.0 说明多数论文只贡献 1 条结论 |
| 单条证据论文占比 | 40% | 越高说明"每篇论文一个结论"，系统性弱 |
| 主要物种 | Arabidopsis thaliana(355)、Oryza sativa(267)、Zea mays(263)、Solanum lycopersicum(134)、Nicotiana tabacum(100)、Citrus spp.(59) | 物种过度集中则外推性受限 |
| 证据类型 | descriptive/observational 404；protein interaction 84；expression/regulation 81；DNA binding/regulation 32；genetic perturbation 31；omics/co-occurrence 15 | 表达/关联类居多时，因果结论需打折扣 |

> 归属依据：`themes.py` 标签别名表（高置信）+ 关键词兜底（低置信）。本段由脚本生成，不构成结论；结论性文字须回原文核对。

### 可复核证据索引（前 12 条，按断言长度）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `daily-42967137-f2` | 10.1093/hr/uhag234 | Overexpression of NtMYB1 and NtMYB1 / NtbZIP53 in transgenic narcissus upregulated the exp |
| `daily-42967137-f7` | 10.1093/hr/uhag234 | The tiny-plant phenotype of the oeNtMYB1 narcissus bulb and Arabidopsis partially recovere |
| `daily-42958739-f5` | 10.1111/tpj.71175 | When dipinoculated with Pst DC3000, the impa1 mutants exhibited increased susceptibility,  |
| `daily-42773404-f5` | 10.1111/nph.71592 | Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) cond |
| `ms-10-1007_s11295-026-01747-8-f2` | 10.1007/s11295-026-01747-8 | Heterologous overexpression of EgrARF10 in hybrid poplar did not alter overall growth or m |
| `biology-and-function-of-mir159-in-f2` | 10.3390/plants8080255 | Then, overexpression of miR159 in Arabidopsis [ecotype Landsberg erecta, (Ler)] resulted i |
| `ref-science-1086391-f3` | 10.1126/science.1086391 | Although there were no effects of G C content on T-DNA integration sites observed at the g |
| `ms-10-1007_s44372-026-00825-4-f4` | 10.1007/s44372-026-00825-4 | Studies conducted by [43, 44] highlight that overexpression of the auxin efflux transporte |
| `ms-10-1007_s00299-026-03946-y-f8` | 10.1007/s00299-026-03946-y | Overexpression of NtMADS91 significantly increased the number of tobacco axillary buds and |
| `ms-10-1007_s12374-026-09525-8-f7` | 10.1007/s12374-026-09525-8 | Using VIGE-gener ated knockout lines, researchers produced myc2/3 double knockout mutants  |
| `ref-j-pbi-2009-11-001-f1` | 10.1016/j.pbi.2009.11.001 | Remarkably, CYCD3;1 appears to be also the target of cytokinin signaling and triple mutant |
| `daily-42960074-f4` | 10.1093/hr/uhag215 | Under drought stress, overexpression of SlERF26 reduced the accumulation of reactive oxyge |

### 证据语义分层

| 证据类型 | 条目数 | 可支持的推断强度 |
|---|---:|---|
| genetic perturbation | 31 | 遗传因果（扰动后表型/表达改变） |
| protein interaction | 84 | 物理互作（Co-IP/Y2H/BiFC/pull-down） |
| DNA binding/regulation | 32 | 直接调控（ChIP/EMSA/启动子报告） |
| expression/regulation | 81 | 表达相关（转录组/qPCR，不能单独推因果） |
| phenotypic/association | 8 | 表型关联（GWAS/QTL/自然变异/田间） |
| omics/co-occurrence | 15 | 组学共现（单细胞簇/共表达网络，非调控） |
| descriptive/observational | 404 | 描述性/背景陈述（未报告可核验的实验设计） |

> 读法：`genetic perturbation` / `protein interaction` / `DNA binding/regulation` 可支持因果或直接调控；`expression/regulation` 与 `omics/co-occurrence` 只能提出假说，不能单独证明调控或因果。

### 遗传扰动类证据（仅高置信规则命中，前 5 条；仍须回原文核实）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `daily-42967137-f2` | 10.1093/hr/uhag234 | Overexpression of NtMYB1 and NtMYB1 / NtbZIP53 in transgenic narcissus upregulated the expression of |
| `daily-42967137-f7` | 10.1093/hr/uhag234 | The tiny-plant phenotype of the oeNtMYB1 narcissus bulb and Arabidopsis partially recovered after 4  |
| `daily-42958739-f5` | 10.1111/tpj.71175 | When dipinoculated with Pst DC3000, the impa1 mutants exhibited increased susceptibility, along with |
| `daily-42773404-f5` | 10.1111/nph.71592 | Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) conditions, bu |
| `ms-10-1007_s11295-026-01747-8-f2` | 10.1007/s11295-026-01747-8 | Heterologous overexpression of EgrARF10 in hybrid poplar did not alter overall growth or morphology  |

### 正文状态

> frontmatter 标记 `body_status: rebuilt-*` 的页面，其子主题正文由 `rebuild_synthesis_body.py` 按本页证据确定性重建；本自动段是该快照的统计摘要。未标记的页面保留历史正文，机制性表述须逐条回原文核对，不得仅凭本页引用。

<!-- AUTO-EVIDENCE-STRENGTH:END -->

> 本页正文于 2026-11-03 由 `rebuild_synthesis_body.py` 从 **655 条证据对象 / 171 篇文献**确定性重建：所有陈述均可回溯到下列证据页；英文为原文摘录，未经改写；不含跨证据的推测性归纳。历史人工正文已归档至 `_review/synthesis_legacy_20261103`，不再作为本页结论来源。
>
> 阅读约定：`遗传扰动` / `蛋白互作` / `DNA 结合` 三类证据才支持“因果”或“直接调控”的表述；`表达相关` 与 `组学共现` 只能提出关联性假说。

## 0. 综述提要（受控生成）

本主题当前纳入 **655 条证据 / 171 篇文献**。规则判定为因果或直接调控的 **147 条（22.4%）**；剔除方法描述、相关性措辞与无基因实体标注的条目后，可用于提要的 **88 条**。可判定程度最高的结论集中在PbrARF13、PbrMYB132、ZmSPL12：Overexpression of PbrARF13 decreased stone cell content in pear fruit and secondary cell wall (SCW) thickness in transgenic Arabidopsis plan…（[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f5]]）；As expected, overexpression or knockdown of PbrMYB132 increased or decreased stone cell content in pear fruit and SCW thickness in Arabidops…（[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f6]]）；Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) conditions, but this effect was substantially attenuat…（[[daily-42773404-f5]]）。研究重心位于“转录调控与激素响应基因”（83 条证据，占 13%）。证据的物种分布以 Arabidopsis thaliana 为首（357 条，55%）。七类证据均有覆盖，主要瓶颈从“类型缺失”转为“同一结论的独立复现不足”。阅读时须区分两类陈述：因果级证据支撑的“已证机制”，以及表达/组学/描述性证据提示的“候选关联”；后者不得改写成调控或因果。

> 提要由脚本按证据类型与实体计数生成，不含跨证据的机制外推；逐条依据见第 2–3 节。

## 1. 主题概览（自动统计）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据对象 | 655 | 本主题归属的证据条目数 |
| 独立文献（DOI/PMID 去重） | 171 | 去重后的论文数 |
| 平均每篇证据数 | 3.83 | 接近 1.0 说明每篇论文只贡献一条结论，系统性弱 |
| 单条证据论文占比 | 40%（69/171） | 越高说明证据碎片化越严重 |
| 证据类型构成 | descriptive/observational(404)、protein interaction(84)、expression/regulation(81)、DNA binding/regulation(32)、genetic perturbation(31)、omics/co-occurrence(15)、phenotypic/association(8) | 描述性占多数时机制结论需打折扣 |
| 类型标注置信度 | low(455)、medium(170)、high(30) | 低置信度标注须回原文核对 |
| 主要物种 | Arabidopsis thaliana(357)、Oryza sativa(271)、Zea mays(264)、Solanum lycopersicum(134)、Nicotiana tabacum(103)、Citrus spp.(59) | 物种过度集中则外推性受限 |
| 子主题覆盖 | 7/7（证据 <5 条的 0 个） | 覆盖缺口见第 7 节 |
| 未命中任何子主题的证据 | 434（66%） | 占比高说明子主题词表或证据文本需扩表 |

因果级证据共 **147 条**，占本主题证据的 **22.4%**。这一比例决定本主题哪些结论可以写成机制，哪些只能写成相关性。

物种主导度：**Arabidopsis thaliana** 出现在 357 条证据（55%）。分布较分散，单物种主导风险较低，但需注意各物种证据层级是否可比。

## 2. 子主题分解（按证据重建）

> 一条证据可同时命中多个子主题（共 32 条跨组），因此各子主题计数之和大于总证据数。物种×类型交叉表只统计已标注字段，空单元格表示该组合无证据，不等于不存在相应生物学过程。凡“因果层 0 条”的子主题，其代表断言只能读作相关性，不得改写为调控或因果。

### 2.1 受体感知与早期信号转导

**规模** 24 条证据 / 22 篇文献；**构成** protein interaction(11)、descriptive/observational(9)、expression/regulation(2)、DNA binding/regulation(1)、genetic perturbation(1)；**因果层** 13 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Oryza sativa，反复出现的实体为CLV1、CLV3、abscisic acid、auxin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f1]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f7]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f8]]）。
- **证据层级的张力**：13 条属于遗传扰动/蛋白互作/DNA 结合，11 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f7]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f8]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f1]]）。
- **可检验缺口**：表型关联、组学共现在本组缺证据；在补齐这些设计前，CLV1、CLV3、abscisic acid 与“受体感知与早期信号转导”的方向性关系应作为待检验命题（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f1]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f7]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 1 | 6 | 1 | 1 | 5 | 14 |
| Zea mays | 0 | 9 | 0 | 1 | 3 | 13 |
| Oryza sativa | 0 | 6 | 0 | 1 | 5 | 12 |
| Solanum lycopersicum | 0 | 2 | 1 | 1 | 2 | 6 |
| Citrus spp. | 0 | 1 | 0 | 0 | 3 | 4 |

**基因实体（自动标注，前 5）**：CLV1(3)、CLV3(3)、CLE40(2)、CT2(1)、RPK2(1)（标注覆盖 16/24）。

**化合物实体（自动标注，前 5）**：abscisic acid(2)、auxin(2)、brassinosteroid(2)、sucrose(1)、jasmonic acid(1)（标注覆盖 8/24）。

**代表断言（原文摘录，未改写）**

- “In Arabidopsis thaliana, ARF activity is dynamically regulated by AUX/IAA proteins: in the absence of auxin, AUX/IAAs (e.g., IAA9) interact with ARFs (e.g., ARF7) to inhibit their …” — [[ms-10-3389_fpls-2026-1830107-f3]]（`10.3389/fpls.2026.1830107`，protein interaction）
- “CLV3 is active as a 13–amino acid arabinosylated peptide that diffuses until it binds to its receptors: the LRR receptor kinase CLV1, the receptor-like kinase CLV2, and the Ser-Thr…” — [[ref-tpc-110-073924-f1]]（`10.1105/tpc.110.073924`，protein interaction）
- “First, the effect of CLE40 is mediated by a receptor kinase unrelated to CLV1/2: ARA- BIDOPSIS CRINKLY4 (ACR4), which restricts cell division in the columella [14], is required for…” — [[ref-j-pbi-2010-08-001-f1]]（`10.1016/j.pbi.2010.08.001`，protein interaction）

### 2.2 转录调控与激素响应基因

**规模** 83 条证据 / 40 篇文献；**构成** descriptive/observational(38)、protein interaction(22)、genetic perturbation(8)、DNA binding/regulation(8)、expression/regulation(4)、omics/co-occurrence(2)；**因果层** 38 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Zea mays，反复出现的实体为PbrARF13、PbrNSC、auxin、lignin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f1]]；[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f2]]；[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f3]]）。
- **证据层级的张力**：38 条属于遗传扰动/蛋白互作/DNA 结合，45 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f5]]；[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f6]]；[[far-red-light-suppresses-glucosinolate-profiles-of-f3]]）。
- **可检验缺口**：本组七类证据均有覆盖，主要缺口从“类型缺失”转为“同一结论的独立复现与条件分层不足”，应以跨实验室重复和统一条件比较来检验（[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f5]]；[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f6]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 1 | 11 | 4 | 4 | 0 | 0 | 18 | 38 |
| Oryza sativa | 5 | 14 | 3 | 0 | 0 | 2 | 11 | 35 |
| Zea mays | 2 | 12 | 3 | 2 | 0 | 2 | 13 | 34 |
| Solanum lycopersicum | 2 | 7 | 1 | 2 | 0 | 2 | 15 | 29 |
| Nicotiana tabacum | 4 | 5 | 0 | 1 | 0 | 0 | 6 | 16 |

**基因实体（自动标注，前 5）**：PbrARF13(6)、PbrNSC(5)、CsbZIP44(5)、PbrMYB132(4)、EgrARF10(4)（标注覆盖 63/83）。

**化合物实体（自动标注，前 5）**：auxin(16)、lignin(5)、cellulose(5)、anthocyanin(5)、ethylene(4)（标注覆盖 35/83）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ref-science-1191132-f2]]。

**代表断言（原文摘录，未改写）**

- “Overexpression of NtMYB1 and NtMYB1 / NtbZIP53 in transgenic narcissus upregulated the expression of upstream genes NtKS1 and NtGA20ox in the GA biosynthesis pathway; however, NtMY…” — [[daily-42967137-f2]]（`10.1093/hr/uhag234`，genetic perturbation）
- “Activated ethylene signaling can also reduce levels of bioactive GAs by inhibiting GA biosynthesis enzymes such as GA20ox (Achard et al., 2007), and the ethylene-regulated transcri…” — [[ms-10-3389_fpls-2026-1905836-f3]]（`10.3389/fpls.2026.1905836`，protein interaction）
- “We also provide evidence that PbrNSC positively regulates the expression of PbrMYB132, which encodes a protein that can bind to the promoters of genes encoding cellulose synthase (…” — [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f9]]（`10.1111/pbi.14046`，protein interaction）

### 2.3 激素合成与稳态

**规模** 55 条证据 / 37 篇文献；**构成** descriptive/observational(35)、expression/regulation(7)、DNA binding/regulation(6)、protein interaction(6)、genetic perturbation(1)；**因果层** 13 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Solanum lycopersicum，反复出现的实体为PbrNSC、PbrARF13、auxin、ethylene；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f2]]；[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f1]]；[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f10]]）。
- **证据层级的张力**：13 条属于遗传扰动/蛋白互作/DNA 结合，42 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f8]]；[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f9]]；[[comparative-transcriptome-profiling-reveals-the-multiple-f2]]）。
- **可检验缺口**：表型关联、组学共现在本组缺证据；在补齐这些设计前，PbrNSC、PbrARF13、auxin 与“激素合成与稳态”的方向性关系应作为待检验命题（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f2]]；[[auxin-inhibits-lignin-and-cellulose-biosynthesis-f1]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 0 | 3 | 3 | 6 | 19 | 31 |
| Zea mays | 0 | 2 | 3 | 3 | 9 | 17 |
| Solanum lycopersicum | 0 | 1 | 1 | 2 | 12 | 16 |
| Oryza sativa | 1 | 1 | 2 | 3 | 7 | 14 |
| Nicotiana tabacum | 1 | 0 | 0 | 0 | 9 | 10 |

**基因实体（自动标注，前 5）**：PbrNSC(5)、PbrARF13(4)、ERF109(4)、PbrMYB132(3)、ZmSPL12(2)（标注覆盖 37/55）。

**化合物实体（自动标注，前 5）**：auxin(19)、ethylene(7)、lignin(6)、cellulose(6)、flavonoid(4)（标注覆盖 37/55）。

**代表断言（原文摘录，未改写）**

- “PbRR9-like directly activates the expression of the auxin biosynthesis gene indole-3- pyruvate monooxygenase 4 (PbYUC4) to increase the content of IAA (auxin) while directly inhibi…” — [[gibberellin-biosynthesis-is-required-for-cppu-induced-f2]]（`10.1093/hr/uhad084`，DNA binding/regulation）
- “The transcriptional regulatory module CsHB5-CsbZIP44 positively regulates carotenoid biosynthesis The results presented above demonstrate that CsHB5 directly activates the expressi…” — [[the-transcriptional-regulatory-module-cshb5csbzip44-positive-f2]]（`10.1111/pbi.14219`，DNA binding/regulation）
- “(2010) demonstrated that the CK-activated transcription factor ARR2 interacts with the SA response factor TGA3 in an NPR1-dependent manner, thereby inducing the defense gene PR1 an…” — [[ms-10-3389_fpls-2026-1911890-f2]]（`10.3389/fpls.2026.1911890`，protein interaction）

### 2.4 激素间互作与权衡

**规模** 15 条证据 / 15 篇文献；**构成** descriptive/observational(6)、expression/regulation(4)、protein interaction(3)、DNA binding/regulation(1)、genetic perturbation(1)；**因果层** 5 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Arabidopsis thaliana、Zea mays，反复出现的实体为NtMYB1、NtGA3ox2、auxin、starch；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f3]]；[[daily-42967137-f2]]；[[ms-10-1038_s41598-026-55601-x-f5]]）。
- **证据层级的张力**：5 条属于遗传扰动/蛋白互作/DNA 结合，10 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[daily-42967137-f2]]；[[red-and-blue-light-promote-tomato-f1]]；[[ms-10-21674_2448-0479-121-38-47-f3]]）。
- **可检验缺口**：表型关联、组学共现在本组缺证据；在补齐这些设计前，NtMYB1、NtGA3ox2、auxin 与“激素间互作与权衡”的方向性关系应作为待检验命题（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f3]]；[[daily-42967137-f2]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|---|---|
| Oryza sativa | 1 | 1 | 1 | 2 | 3 | 8 |
| Arabidopsis thaliana | 0 | 2 | 0 | 3 | 3 | 8 |
| Zea mays | 0 | 0 | 1 | 2 | 2 | 5 |
| Solanum lycopersicum | 0 | 1 | 1 | 0 | 0 | 2 |
| Nicotiana tabacum | 1 | 0 | 0 | 0 | 1 | 2 |

**基因实体（自动标注，前 5）**：NtMYB1(1)、NtGA3ox2(1)、NtbZIP53(1)、NtGA20ox(1)、NtGA2ox8(1)（标注覆盖 5/15）。

**化合物实体（自动标注，前 5）**：auxin(1)、starch(1)、salicylic acid(1)（标注覆盖 3/15）。

**代表断言（原文摘录，未改写）**

- “In conclusion, the observed physical interaction between ERF115 and PAT1 combined with the co-expression of their genes and additive effects of the double mutants and overexpressio…” — [[ref-nplants-2016-165-f2]]（`10.1038/nplants.2016.165`，protein interaction）
- “The signaling molecule jasmonate plays a central role in this process, and studies indicate that the interaction between jasmonate signaling and other hormones (e.g., salicylic aci…” — [[ms-10-3389_fpls-2026-1815183-f1]]（`10.3389/fpls.2026.1815183`，protein interaction）
- “More in-depth studies found that WUS directly regulates additional cytokininand auxin-related genes, possibly controlling the balance between these two hormones, and also regulates…” — [[10-1146-annurev-arplant-042817-f3]]（`10.1146/annurev-arplant-042817`，DNA binding/regulation）

### 2.5 生长发育中的激素功能

**规模** 15 条证据 / 12 篇文献；**构成** descriptive/observational(6)、expression/regulation(4)、protein interaction(3)、genetic perturbation(2)；**因果层** 5 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Zea mays，反复出现的实体为ZmSPL12、CO2、auxin、ethylene；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[daily-42773404-f5]]；[[ms-10-1007_s44372-026-00844-1-f7]]；[[ms-10-1038_s41598-026-68020-9-f2]]）。
- **证据层级的张力**：5 条属于遗传扰动/蛋白互作/DNA 结合，10 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[daily-42773404-f5]]；[[ms-10-3389_fpls-2026-1830107-f6]]；[[ms-10-3389_fpls-2026-1830107-f8]]）。
- **可检验缺口**：DNA 结合、表型关联、组学共现在本组缺证据；在补齐这些设计前，ZmSPL12、CO2、auxin 与“生长发育中的激素功能”的方向性关系应作为待检验命题（[[daily-42773404-f5]]；[[ms-10-1007_s44372-026-00844-1-f7]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|---|
| Arabidopsis thaliana | 2 | 2 | 4 | 2 | 10 |
| Oryza sativa | 1 | 3 | 2 | 1 | 7 |
| Zea mays | 1 | 2 | 2 | 1 | 6 |
| Triticum aestivum | 0 | 0 | 0 | 2 | 2 |
| Selaginella spp. | 0 | 0 | 0 | 2 | 2 |

**基因实体（自动标注，前 5）**：ZmSPL12(1)、CO2(1)、OsGER4(1)、ACID17(1)、AXR3(1)（标注覆盖 7/15）。

**化合物实体（自动标注，前 5）**：auxin(5)、ethylene(1)、jasmonic acid(1)、abscisic acid(1)（标注覆盖 7/15）。

**代表断言（原文摘录，未改写）**

- “Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) conditions, but this effect was substantially attenuated under soil compaction stress, resulti…” — [[daily-42773404-f5]]（`10.1111/nph.71592`，genetic perturbation）
- “The direct effect of CO2 on root biomass may be weaker, and its effect often interacts with environmental factors such as water status or temperature, for example, CO2 can indirect…” — [[ms-10-3389_fpls-2026-1830107-f1]]（`10.3389/fpls.2026.1830107`，protein interaction）
- “While one would expect the gh3oct mutant to be fully insensitive to KKI treatment, we found that primary root growth in gh3oct is inhibited by KKI to a similar extent as in the wil…” — [[ms-10-1038_s42003-026-10431-5-f1]]（`10.1038/s42003-026-10431-5`，genetic perturbation）

### 2.6 逆境中的激素调控

**规模** 50 条证据 / 27 篇文献；**构成** descriptive/observational(27)、protein interaction(10)、expression/regulation(7)、genetic perturbation(4)、DNA binding/regulation(1)、omics/co-occurrence(1)；**因果层** 15 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Oryza sativa、Zea mays、Arabidopsis thaliana，反复出现的实体为CmBHLH93、PeCHYR1、abscisic acid、auxin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[daily-42755833-f1]]；[[daily-42755833-f2]]；[[daily-42755833-f3]]）。
- **证据层级的张力**：15 条属于遗传扰动/蛋白互作/DNA 结合，35 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[daily-42773404-f3]]；[[daily-42960074-f4]]；[[daily-42755833-f4]]）。
- **可检验缺口**：表型关联在本组缺证据；在补齐这些设计前，CmBHLH93、PeCHYR1、abscisic acid 与“逆境中的激素调控”的方向性关系应作为待检验命题（[[daily-42755833-f1]]；[[daily-42755833-f2]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|
| Oryza sativa | 3 | 8 | 1 | 2 | 1 | 14 | 29 |
| Zea mays | 3 | 8 | 1 | 3 | 0 | 7 | 22 |
| Arabidopsis thaliana | 0 | 8 | 1 | 5 | 0 | 7 | 21 |
| Nicotiana tabacum | 4 | 1 | 0 | 0 | 0 | 6 | 11 |
| Triticum aestivum | 0 | 0 | 0 | 1 | 1 | 6 | 8 |

**基因实体（自动标注，前 5）**：CmBHLH93(4)、PeCHYR1(4)、HDA6(3)、ATAF1(3)、COI1(3)（标注覆盖 26/50）。

**化合物实体（自动标注，前 5）**：abscisic acid(5)、auxin(3)、jasmonic acid(3)、ethylene(2)、gibberellin(1)（标注覆盖 11/50）。

**代表断言（原文摘录，未改写）**

- “Recently, it was demonstrated that HDA6 can interact with CORONATINE-INSENSITIVE1 (COI1), an F-box protein that is involved in jasmonate (JA)-mediated plant defense responses, sugg…” — [[ref-tpc-104-028514-f8]]（`10.1105/tpc.104.028514`，protein interaction）
- “In drought stress, O-GlcNAcylation has been associated with abscisic acid (ABA)-mediated signaling pathways regulating stomatal closure and water-use efficiency, and it may interac…” — [[ms-10-1007_s00344-026-12441-3-f8]]（`10.1007/s00344-026-12441-3`，protein interaction）
- “ZmSPL12 directly binds to the promoter of the auxin biosynthesis gene ZmYUC5 and suppresses its expression, establishing a buffered basal auxin state in root tips, preventing droug…” — [[daily-42773404-f3]]（`10.1111/nph.71592`，DNA binding/regulation）

### 2.7 信号转导的定量与动态特征

**规模** 13 条证据 / 12 篇文献；**构成** descriptive/observational(6)、expression/regulation(5)、omics/co-occurrence(1)、protein interaction(1)；**因果层** 1 条（可支撑有限机制表述）。

> 本组仅 1 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 12 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Zea mays、Oryza sativa、Solanum lycopersicum，反复出现的实体为CLV1、CLV3、auxin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f5]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f6]]；Fania et al., 2026 [[daily-42755859-f4]]）。
- **证据层级的张力**：1 条属于遗传扰动/蛋白互作/DNA 结合，12 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f5]]）。
- **可检验缺口**：遗传扰动、DNA 结合、表型关联在本组缺证据；在补齐这些设计前，CLV1、CLV3、auxin 与“信号转导的定量与动态特征”的方向性关系应作为待检验命题（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f5]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f6]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|
| Zea mays | 0 | 4 | 1 | 3 | 8 |
| Oryza sativa | 0 | 4 | 1 | 0 | 5 |
| Solanum lycopersicum | 0 | 2 | 0 | 2 | 4 |
| Arabidopsis thaliana | 0 | 2 | 0 | 2 | 4 |
| Triticum aestivum | 1 | 0 | 0 | 1 | 2 |

**基因实体（自动标注，前 5）**：CLV1(1)、CLV3(1)、MeJA(1)、CsGA20ox1D(1)、CsHB5(1)（标注覆盖 5/13）。

**化合物实体（自动标注，前 5）**：auxin(5)（标注覆盖 5/13）。

**代表断言（原文摘录，未改写）**

- “Molecular dynamics modeling and the study of the UV–visible spectral characteristics of HSs in the presence of IAA revealed the ability of HSs to bind to this auxin, which helps ma…” — [[ms-10-3390_ijms27125494-f3]]（`10.3390/ijms27125494`，protein interaction）
- “Together, this study provides the first highresolution single-cell atlas of cellular organization and developmental dynamics across oak vegetative organs and identifies the candida…” — [[ms-10-1371_journal-pgen-1012300-f1]]（`10.1371/journal.pgen.1012300`，omics/co-occurrence）
- “Adaptation genes such as Vrn and Ppd modulate growth dynamics by fine-tuning the duration of developmental phases [,, ], exerting pleiotropic effects not only on flowering time but…” — [[daily-42755859-f4]]（`10.1016/j.plaphe.2026.100279`，descriptive/observational）

## 3. 跨子主题实体枢纽（自动统计）

下列实体在 **≥2 个子主题**中被独立证据提及。它们本身**不构成机制结论**，但说明该实体是本主题多条研究线的交叉点，值得优先核对证据层级。

| 基因 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| CsbZIP44 | 3 | 7 | 信号转导的定量与动态特征、激素合成与稳态、转录调控与激素响应基因 |
| CmBHLH93 | 3 | 6 | 激素合成与稳态、转录调控与激素响应基因、逆境中的激素调控 |
| NtMYB1 | 3 | 6 | 激素合成与稳态、激素间互作与权衡、转录调控与激素响应基因 |
| HDA6 | 3 | 5 | 生长发育中的激素功能、转录调控与激素响应基因、逆境中的激素调控 |
| ZmSPL12 | 3 | 5 | 激素合成与稳态、生长发育中的激素功能、逆境中的激素调控 |
| CsHB5 | 3 | 4 | 信号转导的定量与动态特征、激素合成与稳态、转录调控与激素响应基因 |
| ERF115 | 3 | 4 | 受体感知与早期信号转导、激素间互作与权衡、转录调控与激素响应基因 |
| SlERF26 | 3 | 4 | 激素合成与稳态、转录调控与激素响应基因、逆境中的激素调控 |
| ARR2 | 3 | 3 | 激素合成与稳态、转录调控与激素响应基因、逆境中的激素调控 |
| ICS1 | 3 | 3 | 激素合成与稳态、转录调控与激素响应基因、逆境中的激素调控 |

| 化合物 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| auxin | 7 | 51 | 信号转导的定量与动态特征、受体感知与早期信号转导、激素合成与稳态、激素间互作与权衡、生长发育中的激素功能、转录调控与激素响应基因、逆境中的激素调控 |
| ethylene | 4 | 14 | 激素合成与稳态、生长发育中的激素功能、转录调控与激素响应基因、逆境中的激素调控 |
| abscisic acid | 4 | 10 | 受体感知与早期信号转导、激素合成与稳态、生长发育中的激素功能、逆境中的激素调控 |
| jasmonic acid | 3 | 5 | 受体感知与早期信号转导、生长发育中的激素功能、逆境中的激素调控 |
| cellulose | 2 | 11 | 激素合成与稳态、转录调控与激素响应基因 |
| lignin | 2 | 11 | 激素合成与稳态、转录调控与激素响应基因 |

### 3.1 跨子主题受控叙述

- **交叉实体**：CsbZIP44、CmBHLH93、NtMYB1、HDA6、ZmSPL12 等实体在 ≥2 个子主题中重复出现；这只能说明多条研究线指向同一候选，不能说明同一机制（摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f1]]；摘要 et al., 2019 [[10-1146-annurev-arplant-042817-f2]]）。
- **层级不均**：因果层证据在子主题间分布不均，最高为“转录调控与激素响应基因”（38 条），最低为“信号转导的定量与动态特征”（1 条）；跨子主题比较结论强度前须先对齐这一差异。
- **共同缺口**：七类证据齐全，瓶颈是同一结论的独立复现与条件分层，而非证据类型。

## 4. 研究设计缺口矩阵（子主题 × 证据类型）

> 单元格为证据条数，`—` 表示该组合在本主题无证据。最后一列之后按行读：一行里若前三列全为 `—`，该子主题**没有任何因果层证据**。

| 子主题 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 |
|---|---|---|---|---|---|---|---|
| 受体感知与早期信号转导 | 1 | 11 | 1 | 2 | — | — | 9 |
| 转录调控与激素响应基因 | 8 | 22 | 8 | 4 | 1 | 2 | 38 |
| 激素合成与稳态 | 1 | 6 | 6 | 7 | — | — | 35 |
| 激素间互作与权衡 | 1 | 3 | 1 | 4 | — | — | 6 |
| 生长发育中的激素功能 | 2 | 3 | — | 4 | — | — | 6 |
| 逆境中的激素调控 | 4 | 10 | 1 | 7 | — | 1 | 27 |
| 信号转导的定量与动态特征 | — | 1 | — | 5 | — | 1 | 6 |

所有已有证据的子主题都至少含 1 条因果/直接互作级证据，机制表述具备最低限度的实验托底。

## 5. 可直接引用的因果级证据（自动筛选）

以下 147 条证据的实验设计属于扰动或直接互作，可作为机制论断的一手依据；引用时须核对原文的物种、组织与处理条件。

| 证据页 | DOI | 类型 | 断言（摘录） |
|---|---|---|---|
| [[10-1146-annurev-arplant-042817-f3]] | `10.1146/annurev-arplant-042817` | DNA binding/regulation | More in-depth studies found that WUS directly regulates additional cytokininand auxin-related genes, possibly controllin… |
| [[10-1146-annurev-arplant-042817-f4]] | `10.1146/annurev-arplant-042817` | protein interaction | HOMEODOMAIN LEUCINE ZIPPER (HD-ZIP III) genes, whose protein products interact with the type-B RRs and bind the same WUS… |
| [[10-1146-annurev-arplant-042817-f7]] | `10.1146/annurev-arplant-042817` | protein interaction | CIKs also interact with other CLV receptors and are phosphorylated by CLV1, suggesting that they act as a direct downstr… |
| [[10-1146-annurev-arplant-042817-f8]] | `10.1146/annurev-arplant-042817` | protein interaction | CT2/Gα interacts with the β and γ subunits, and, indeed, Gβ mutants in Arabidopsis have enlarged meristems and function … |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f4]] | `10.1111/pbi.14046` | protein interaction | PbrNSC was shown to bind to an auxin response factor, PbrARF13. |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f5]] | `10.1111/pbi.14046` | genetic perturbation | Overexpression of PbrARF13 decreased stone cell content in pear fruit and secondary cell wall (SCW) thickness in transge… |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f6]] | `10.1111/pbi.14046` | genetic perturbation | As expected, overexpression or knockdown of PbrMYB132 increased or decreased stone cell content in pear fruit and SCW th… |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f8]] | `10.1111/pbi.14046` | DNA binding/regulation | We showed that PbrARF13 directly binds to the promoter of PbrNSC, a key gene for lignin and cellulose biosynthesis in st… |
| [[auxin-inhibits-lignin-and-cellulose-biosynthesis-f9]] | `10.1111/pbi.14046` | protein interaction | We also provide evidence that PbrNSC positively regulates the expression of PbrMYB132, which encodes a protein that can … |
| [[biology-and-function-of-mir159-in-f2]] | `10.3390/plants8080255` | genetic perturbation | Then, overexpression of miR159 in Arabidopsis [ecotype Landsberg erecta, (Ler)] resulted in down-regulation of MYB33 exp… |
| [[comparative-transcriptome-profiling-reveals-the-multiple-f7]] | `10.1111/pbi.14063` | DNA binding/regulation | Y1H and EMSA results indicated that BnaC2.FUS3 could directly bind to the P1 site of the BnaA6.KO promoter (Figure 3g,h)… |
| [[daily-42773404-f3]] | `10.1111/nph.71592` | DNA binding/regulation | ZmSPL12 directly binds to the promoter of the auxin biosynthesis gene ZmYUC5 and suppresses its expression, establishing… |
| [[daily-42773404-f5]] | `10.1111/nph.71592` | genetic perturbation | Overexpression of ZmSPL12 suppresses maize root growth under normal, wellwatered (WW) conditions, but this effect was su… |
| [[daily-42948850-f1]] | `10.1093/hr/uhag229` | DNA binding/regulation | We show that CmBHLH93 directly binds to the CmSOS1 promoter and represses its transcription. |
| [[daily-42948850-f2]] | `10.1093/hr/uhag229` | DNA binding/regulation | CmBHLH93 directly binds to the promoter of CmAOS and represses its transcription. |
| [[daily-42958739-f5]] | `10.1111/tpj.71175` | genetic perturbation | When dipinoculated with Pst DC3000, the impa1 mutants exhibited increased susceptibility, along with significant stomata… |
| [[daily-42958739-f6]] | `10.1111/tpj.71175` | protein interaction | Classical NLSs (cNLSs) of cargo proteins are recognized by the adaptor protein importin α, which interacts with the carr… |
| [[daily-42958909-f4]] | `10.1111/tpj.71203` | genetic perturbation | CRISPR/Cas9mediated knockout of SDEF led to PHS susceptibility, while overexpression significantly enhanced dormancy. |
| [[daily-42958909-f7]] | `10.1111/tpj.71203` | protein interaction | We further confirmed that SDEF interacts with OSK1 ( LOC_Os11g26910 ), a member of the SCFtype E3 ligase, and provide ev… |
| [[daily-42960074-f4]] | `10.1093/hr/uhag215` | genetic perturbation | Under drought stress, overexpression of SlERF26 reduced the accumulation of reactive oxygen species (ROS), including H₂O… |

（另有 127 条未列出，可在 `evidence/` 按 evidence_type 过滤。）

## 6. 证据间的张力与矛盾（自动筛查）

自动筛查发现 2 组“同一基因、方向相反”的表述。这类冲突通常来自物种、组织或处理条件不同，**不宜简单判定一方错误**，而应作为条件分层实验的设计依据。

| 基因 | 冲突类型 | 涉及来源（截断） |
|---|---|---|
| IAA9 | regulation direction dispute | [[ms-10-1007_s11295-026-01747-8]]；[[ms-10-3389_fpls-2026-1830107]] |
| PIN1 | regulation direction dispute | [[ms-10-3389_fpls-2026-1830107]]；[[ref-tpc-110-073924]] |

> 筛查规则为“激活/抑制”等对立动词共现，属关键词启发式，可能误报；每条冲突都必须回原文核对实验条件后才能采信。

## 7. 覆盖与代表性缺口

- **单篇证据物种 8 个**（Coptis spp.、Populus trichocarpa、Vaccinium spp.、Catharanthus roseus、Cicer arietinum…）：跨物种外推缺乏支撑。
- **434 条证据（66%）未命中任何子主题**：说明子主题词表覆盖不足，这部分证据目前无法进入结构性讨论。
- **证据类型以摘要级断言为主**：本知识库对多数文献仅收录摘要/图表级断言，无法支撑实验条件比较与因果推断；全文覆盖率是当前深度的上限约束。
- **文献元数据不全**：论文页 `year` / `journal` 字段覆盖率极低，因此本页不给出发表年份分布，也无法用年份评估时效性；frontmatter 的 `library_papers` 为历史手写值，与 tags 归一化统计相差数倍，**不可引用**。

## 8. 历史正文说明

本页 2026-11-03 之前的正文为人工/LLM 撰写，未与证据逐条对齐，含不可核的行内断言缺引用、格式残留与跨主题内容混入。该正文已原样归档至 `_review/synthesis_legacy_20261103`，保留供追溯，**不得再作为结论来源**。原“与大豆项目关联”的定性判断保留在 frontmatter 的 `soybean_relevance` 字段，其论证过程同样需重新取证。

## 9. 行内引用密度自检

本页正文 4490 个中文字符，行内证据链接 105 处，密度 **11.7 处/500 字**（目标 ≥1）。链接指向证据页，不直接指向出版社；引用前须沿证据页回到原文核对。
