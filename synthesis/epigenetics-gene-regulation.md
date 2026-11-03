---

title: "表观与基因调控 — Synthesis"
created: 2026-06-01
total_evidence: 777
total_papers: 186
library_papers: 381  # 全库按themes归类该主题文献数
type: synthesis
body_status: rebuilt-2026-11-03
tags: [epigenetic, gene-regulation, synthesis]
legacy_archive: _review/synthesis_legacy_20261103/epigenetics-gene-regulation.md
rebuild_rule: evidence-fields-only; no-cross-evidence-inference
rebuild_version: v3

---
# 表观遗传与基因调控 知识综合（证据重建版 v3）

<!-- AUTO-EVIDENCE-STRENGTH:START -->

## 证据覆盖与强度（自动统计，可复算）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据条目 | 777 | 本主题归属的证据对象数 |
| 独立论文 | 186 | 去重后的 PMID/DOI 数 |
| 平均每篇证据数 | 4.18 | <1.0 说明多数论文只贡献 1 条结论 |
| 单条证据论文占比 | 31% | 越高说明"每篇论文一个结论"，系统性弱 |
| 主要物种 | Arabidopsis thaliana(479)、Oryza sativa(271)、Zea mays(206)、Solanum lycopersicum(162)、Nicotiana tabacum(162)、Ficus carica(67) | 物种过度集中则外推性受限 |
| 证据类型 | descriptive/observational 433；protein interaction 109；expression/regulation 99；DNA binding/regulation 56；genetic perturbation 46；omics/co-occurrence 30 | 表达/关联类居多时，因果结论需打折扣 |

> 归属依据：`themes.py` 标签别名表（高置信）+ 关键词兜底（低置信）。本段由脚本生成，不构成结论；结论性文字须回原文核对。

### 可复核证据索引（前 12 条，按断言长度）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `the-slgras9slzhd17-transcriptional-cascade-regulates-chlorop-f2` | 10.1111/nph.19530 | We show that SlGRAS9 is highly expressed in tomato fruit and knockout or downregulation of |
| `integrated-metabolomic-and-transcriptomic-analysis-reveals-f5` | 10.3390/ijms22168751 | In summary, EsMYB90 could strikingly increase the level of flavonoid metabolites via modul |
| `ref-journal-pgen-1010473-f7` | 10.1371/journal.pgen.1010473 | We then obtained HDT4 T-DNA insertion line (hdt4-1) and explored its drought phenotype (S5 |
| `ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f3` | 10.1111/pbi.14179 | In our experiments, we found the double RNAi line exhibited a further increase in callose  |
| `a-transcriptional-cascade-mediated-by-two-f8` | 10.1111/jipb.13650 | Knockout of SlAP2c in two tomato cultivars resulted in greater accumulation of carotenoids |
| `ref-nrm-2016-116-f2` | 10.1038/nrm.2016.116 | Although knockdown of RBBP6 leads to global 3ʹ UTR lengthening, RBBP6 also appears to be i |
| `ref-science-1142618-f4` | 10.1126/science.1142618 | To determine if AtRHD6 and AtRSL1 are required for the development of the only other tip-g |
| `mdbzip44mdcprf2-likemdα-gp2-regulate-starch-and-sugar-metabo-f7` | 10.1093/hr/uhae072 | Taken together, these findings indicated that MdbZIP44 overexpression enhanced the accumul |
| `ref-pnas-0900843106-f1` | 10.1073/pnas.0900843106 | An earlier live-imaging study has revealed that the transient silencing of the CLV3 gene r |
| `the-transcription-factor-pbrmyb24-regulates-lignin-f4` | 10.1093/plphys/kiad200 | Compared with the empty vector injection sites, overexpression of PbrMYB24 significantly i |
| `biology-and-function-of-mir159-in-f2` | 10.3390/plants8080255 | Then, overexpression of miR159 in Arabidopsis [ecotype Landsberg erecta, (Ler)] resulted i |
| `daily-42965050-f3` | 10.1093/hr/uhag216 | Overexpression of IbWRKY24 in stable transgenic sweetpotato lines significantly increased  |

### 证据语义分层

| 证据类型 | 条目数 | 可支持的推断强度 |
|---|---:|---|
| genetic perturbation | 46 | 遗传因果（扰动后表型/表达改变） |
| protein interaction | 109 | 物理互作（Co-IP/Y2H/BiFC/pull-down） |
| DNA binding/regulation | 56 | 直接调控（ChIP/EMSA/启动子报告） |
| expression/regulation | 99 | 表达相关（转录组/qPCR，不能单独推因果） |
| phenotypic/association | 4 | 表型关联（GWAS/QTL/自然变异/田间） |
| omics/co-occurrence | 30 | 组学共现（单细胞簇/共表达网络，非调控） |
| descriptive/observational | 433 | 描述性/背景陈述（未报告可核验的实验设计） |

> 读法：`genetic perturbation` / `protein interaction` / `DNA binding/regulation` 可支持因果或直接调控；`expression/regulation` 与 `omics/co-occurrence` 只能提出假说，不能单独证明调控或因果。

### 遗传扰动类证据（仅高置信规则命中，前 5 条；仍须回原文核实）

| 证据 ID | DOI | 断言（截断） |
|---|---|---|
| `ref-nrm-2016-116-f2` | 10.1038/nrm.2016.116 | Although knockdown of RBBP6 leads to global 3ʹ UTR lengthening, RBBP6 also appears to be important s |
| `ref-pnas-0900843106-f1` | 10.1073/pnas.0900843106 | An earlier live-imaging study has revealed that the transient silencing of the CLV3 gene results in  |
| `daily-42965050-f3` | 10.1093/hr/uhag216 | Overexpression of IbWRKY24 in stable transgenic sweetpotato lines significantly increased blade flav |
| `daily-42960124-f5` | 10.1093/hr/uhag211 | In our grafting experiment, we found that when GL-3 scions grafted onto MsSCL28.5 -OE rootstocks (GL |
| `ms-10-24272_j-issn-2095-8137-2025-578-f2` | 10.24272/j.issn.2095-8137.2025.578 | Detection of the expression pattern of the TGF-β pathway members revealed that in addition to SMAD3, |

### 正文状态

> frontmatter 标记 `body_status: rebuilt-*` 的页面，其子主题正文由 `rebuild_synthesis_body.py` 按本页证据确定性重建；本自动段是该快照的统计摘要。未标记的页面保留历史正文，机制性表述须逐条回原文核对，不得仅凭本页引用。

<!-- AUTO-EVIDENCE-STRENGTH:END -->

> 本页正文于 2026-11-03 由 `rebuild_synthesis_body.py` 从 **777 条证据对象 / 186 篇文献**确定性重建：所有陈述均可回溯到下列证据页；英文为原文摘录，未经改写；不含跨证据的推测性归纳。历史人工正文已归档至 `_review/synthesis_legacy_20261103`，不再作为本页结论来源。
>
> 阅读约定：`遗传扰动` / `蛋白互作` / `DNA 结合` 三类证据才支持“因果”或“直接调控”的表述；`表达相关` 与 `组学共现` 只能提出关联性假说。

## 0. 综述提要（受控生成）

本主题当前纳入 **777 条证据 / 186 篇文献**。规则判定为因果或直接调控的 **211 条（27.2%）**；剔除方法描述、相关性措辞与无基因实体标注的条目后，可用于提要的 **114 条**。可判定程度最高的结论集中在PpbZIP44、SlAP2c、MsMT2A：Overexpression of PpbZIP44 decreased the TCA cycle intermediate contents (e.g.（[[a-pear-s1-bzip-transcription-factor-ppbzip44-f6]]）；Knockout of SlAP2c in two tomato cultivars resulted in greater accumulation of carotenoids, particularly lycopene, while overexpression of S…（[[a-transcriptional-cascade-mediated-by-two-f8]]）；The results revealed that 356 overexpression of MsMT2A in yeast significantly increased tolerance to Cd stress (Fig.（[[alfalfa-cadmium-sc-multiomics-f3]]）。研究重心位于“转录因子与顺式调控元件”（179 条证据，占 23%）。证据的物种分布以 Arabidopsis thaliana 为首（482 条，62%）。七类证据均有覆盖，主要瓶颈从“类型缺失”转为“同一结论的独立复现不足”。阅读时须区分两类陈述：因果级证据支撑的“已证机制”，以及表达/组学/描述性证据提示的“候选关联”；后者不得改写成调控或因果。

> 提要由脚本按证据类型与实体计数生成，不含跨证据的机制外推；逐条依据见第 2–3 节。

## 1. 主题概览（自动统计）

| 指标 | 值 | 读法 |
|---|---|---|
| 证据对象 | 777 | 本主题归属的证据条目数 |
| 独立文献（DOI/PMID 去重） | 186 | 去重后的论文数 |
| 平均每篇证据数 | 4.18 | 接近 1.0 说明每篇论文只贡献一条结论，系统性弱 |
| 单条证据论文占比 | 31%（57/186） | 越高说明证据碎片化越严重 |
| 证据类型构成 | descriptive/observational(433)、protein interaction(109)、expression/regulation(99)、DNA binding/regulation(56)、genetic perturbation(46)、omics/co-occurrence(30)、phenotypic/association(4) | 描述性占多数时机制结论需打折扣 |
| 类型标注置信度 | low(479)、medium(256)、high(42) | 低置信度标注须回原文核对 |
| 主要物种 | Arabidopsis thaliana(482)、Oryza sativa(277)、Zea mays(207)、Nicotiana tabacum(166)、Solanum lycopersicum(164)、Ficus carica(67) | 物种过度集中则外推性受限 |
| 子主题覆盖 | 7/7（证据 <5 条的 0 个） | 覆盖缺口见第 7 节 |
| 未命中任何子主题的证据 | 388（50%） | 占比高说明子主题词表或证据文本需扩表 |

因果级证据共 **211 条**，占本主题证据的 **27.2%**。这一比例决定本主题哪些结论可以写成机制，哪些只能写成相关性。

物种主导度：**Arabidopsis thaliana** 出现在 482 条证据（62%）。分布较分散，单物种主导风险较低，但需注意各物种证据层级是否可比。

## 2. 子主题分解（按证据重建）

> 一条证据可同时命中多个子主题（共 103 条跨组），因此各子主题计数之和大于总证据数。物种×类型交叉表只统计已标注字段，空单元格表示该组合无证据，不等于不存在相应生物学过程。凡“因果层 0 条”的子主题，其代表断言只能读作相关性，不得改写为调控或因果。

### 2.1 DNA 甲基化与去甲基化

**规模** 14 条证据 / 9 篇文献；**构成** descriptive/observational(9)、expression/regulation(4)、protein interaction(1)；**因果层** 1 条（可支撑有限机制表述）。

> 本组仅 1 条因果级证据，机制表述只在该证据覆盖的物种与条件下成立，不可外推到其余 13 条。

**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Solanum lycopersicum、Marchantia polymorpha、Brassica napus，反复出现的实体为HDA6、IDM1；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[daily-42968200-f2]]；[[daily-42968200-f4]]；[[daily-42968200-f5]]）。
- **证据层级的张力**：1 条属于遗传扰动/蛋白互作/DNA 结合，13 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[daily-42968200-f5]]；[[daily-42968200-f6]]）。
- **可检验缺口**：遗传扰动、DNA 结合、表型关联、组学共现在本组缺证据；在补齐这些设计前，HDA6、IDM1 与“DNA 甲基化与去甲基化”的方向性关系应作为待检验命题（[[daily-42968200-f2]]；[[daily-42968200-f4]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 蛋白互作 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|
| Solanum lycopersicum | 1 | 1 | 3 | 5 |
| Marchantia polymorpha | 1 | 1 | 3 | 5 |
| Brassica napus | 1 | 1 | 3 | 5 |
| Oryza sativa | 0 | 1 | 3 | 4 |
| Zea mays | 0 | 1 | 2 | 3 |

**基因实体（自动标注，前 5）**：HDA6(1)、IDM1(1)、MET1(1)、ROS1(1)、GrimAge2(1)（标注覆盖 2/14）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ms-10-1186_s42397-026-00265-1-f1]]。

**代表断言（原文摘录，未改写）**

- “The histone acetyltransferase IDM1 is required for the DNA demethylase ROS1 to remove DNA methylation in some genomic regions [, ]; histone deacetylase 6 (HDA6) interacts with MET1…” — [[daily-42968200-f5]]（`10.1186/s13059-022-02768-x`，protein interaction）
- “We demonstrate that transcriptional activation of representative FOD genes requires the heterotrimeric Nuclear Factor Y (NF-Y) complex, which establishes active chromatin states at…” — [[ms-10-1038_s41467-026-77029-7-f5]]（`10.1038/s41467-026-77029-7`，descriptive/observational）
- “As DNA methylation patterns are plastic and vary greatly between cell types47, it is essential to decouple epigenomic variation from cell-​type heterogeneity when aiming to deciphe…” — [[ref-s41576-019-0093-7-f4]]（`10.1038/s41576-019-0093-7`，expression/regulation）

### 2.2 组蛋白修饰与染色质状态

**规模** 85 条证据 / 34 篇文献；**构成** descriptive/observational(39)、expression/regulation(20)、protein interaction(16)、genetic perturbation(4)、DNA binding/regulation(4)、omics/co-occurrence(2)；**因果层** 24 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Nicotiana tabacum、Oryza sativa，反复出现的实体为AtGCN5、ChIP、carotenoid、lycopene；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[a-transcriptional-cascade-mediated-by-two-f2]]；[[a-transcriptional-cascade-mediated-by-two-f3]]；[[daily-42968200-f1]]）。
- **证据层级的张力**：24 条属于遗传扰动/蛋白互作/DNA 结合，61 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[daily-42968200-f5]]；[[ms-10-1038_s41467-026-77029-7-f6]]；[[daily-42968200-f6]]）。
- **可检验缺口**：表型关联在本组缺证据；在补齐这些设计前，AtGCN5、ChIP、carotenoid 与“组蛋白修饰与染色质状态”的方向性关系应作为待检验命题（[[a-transcriptional-cascade-mediated-by-two-f2]]；[[a-transcriptional-cascade-mediated-by-two-f3]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 3 | 11 | 3 | 12 | 0 | 30 | 59 |
| Nicotiana tabacum | 3 | 5 | 1 | 3 | 0 | 16 | 28 |
| Oryza sativa | 2 | 7 | 2 | 4 | 1 | 10 | 26 |
| Zea mays | 1 | 4 | 2 | 3 | 1 | 6 | 17 |
| Solanum lycopersicum | 1 | 4 | 0 | 1 | 1 | 6 | 13 |

**基因实体（自动标注，前 5）**：AtGCN5(5)、ChIP(4)、HDA6(3)、HDA9(3)、RPD3(3)（标注覆盖 44/85）。

**化合物实体（自动标注，前 5）**：carotenoid(1)、lycopene(1)、xylan(1)、xyloglucan(1)、jasmonic acid(1)（标注覆盖 3/85）。

**代表断言（原文摘录，未改写）**

- “By performing histone pull-down assays using the OBE1 and OBE2 mixture, we found that OBE2 enhanced the binding affinity of OBE1 with H3K4me1/2/3 peptides and that OBE1 enhanced th…” — [[ref-embj-2023113639-f5]]（`10.15252/embj.2023113639`，protein interaction）
- “[7], we find that while the ChIP-Seq efficiency of the active mark H3K4me3 remains high as pluripotent cells differentiate, that of repressive marks H3K27me3 and H3K9me3 becomes lo…” — [[ref-gb-2008-9-9-r137-f5]]（`10.1186/gb-2008-9-9-r137`，DNA binding/regulation）
- “Thebromodomain binds to acetylated histone lysine motifs (Zeng and Zhou, 2002), and therefore can be considered as a reader of histoneacetylationmarkers.T-DNAinsertionsingcn5-1andg…” — [[ref-ssq018-f8]]（`10.1093/mp/ssq018`，protein interaction）

### 2.3 染色质重塑与三维构象

**规模** 63 条证据 / 51 篇文献；**构成** descriptive/observational(27)、protein interaction(14)、DNA binding/regulation(8)、expression/regulation(8)、genetic perturbation(3)、omics/co-occurrence(2)；**因果层** 25 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Oryza sativa，反复出现的实体为AaAGPase、AaGLK、anthocyanin、starch；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[biology-and-function-of-mir159-in-f2]]；[[biology-and-function-of-mir159-in-f3]]；[[ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f3]]）。
- **证据层级的张力**：25 条属于遗传扰动/蛋白互作/DNA 结合，38 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[cmnac25-targets-cmmyb6-to-positively-regulate-f2]]；[[cmnac25-targets-cmmyb6-to-positively-regulate-f6]]；[[ms-10-1038_s41413-026-00548-y-f3]]）。
- **可检验缺口**：本组七类证据均有覆盖，主要缺口从“类型缺失”转为“同一结论的独立复现与条件分层不足”，应以跨实验室重复和统一条件比较来检验（[[cmnac25-targets-cmmyb6-to-positively-regulate-f2]]；[[cmnac25-targets-cmmyb6-to-positively-regulate-f6]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 1 | 5 | 6 | 4 | 1 | 0 | 16 | 33 |
| Zea mays | 2 | 3 | 4 | 2 | 0 | 2 | 9 | 22 |
| Oryza sativa | 1 | 3 | 2 | 2 | 0 | 2 | 8 | 18 |
| Solanum lycopersicum | 1 | 3 | 3 | 0 | 0 | 0 | 6 | 13 |
| Nicotiana tabacum | 0 | 3 | 1 | 1 | 0 | 0 | 7 | 12 |

**基因实体（自动标注，前 5）**：AaAGPase(2)、AaGLK(2)、HDA6(2)、BRC1(2)、MYB36(2)（标注覆盖 40/63）。

**化合物实体（自动标注，前 5）**：anthocyanin(4)、starch(1)、flavonoid(1)（标注覆盖 5/63）。

**代表断言（原文摘录，未改写）**

- “Combined genome-wide transcriptomic proﬁling and promoter-binding experiments unveiled a complex mechanism in which the SlGRAS9/SlZHD17 regulatory module modulates the expression o…” — [[the-slgras9slzhd17-transcriptional-cascade-regulates-chlorop-f8]]（`10.1111/nph.19530`，protein interaction）
- “Found that the reason for white appearance of ‘Jinba’ at the blooming stage was that the R3 MYB transcription factor CmMYB#7, which can interact with CmbHLH2, disrupted the MBW pro…” — [[cmnac25-targets-cmmyb6-to-positively-regulate-f2]]（`10.1186/s12915-023-01719-7`，protein interaction）
- “In our experiments, we found the double RNAi line exhibited a further increase in callose concentration and a decrease in citrate release compared to the CcMATE35-RNAi and CcNFYB3-…” — [[ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f3]]（`10.1111/pbi.14179`，genetic perturbation）

### 2.4 非编码 RNA 与转录沉默

**规模** 28 条证据 / 19 篇文献；**构成** descriptive/observational(18)、expression/regulation(4)、genetic perturbation(3)、protein interaction(3)；**因果层** 6 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Oryza sativa，反复出现的实体为CcMATE35、CcNFYB3、flavonol、chlorophyll；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[biology-and-function-of-mir159-in-f5]]；[[ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f2]]；[[ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f3]]）。
- **证据层级的张力**：6 条属于遗传扰动/蛋白互作/DNA 结合，22 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[mdmyb8-is-associated-with-flavonol-biosynthesis-f2]]；[[ref-dev-000497-f5]]；[[cmnac25-targets-cmmyb6-to-positively-regulate-f5]]）。
- **可检验缺口**：DNA 结合、表型关联、组学共现在本组缺证据；在补齐这些设计前，CcMATE35、CcNFYB3、flavonol 与“非编码 RNA 与转录沉默”的方向性关系应作为待检验命题（[[biology-and-function-of-mir159-in-f5]]；[[ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f2]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | 表达相关 | 描述性 | 合计 |
|---|---|---|---|---|---|
| Arabidopsis thaliana | 2 | 2 | 2 | 13 | 19 |
| Zea mays | 2 | 2 | 0 | 6 | 10 |
| Oryza sativa | 0 | 0 | 1 | 9 | 10 |
| Solanum lycopersicum | 2 | 2 | 0 | 4 | 8 |
| Glycine max | 1 | 0 | 0 | 2 | 3 |

**基因实体（自动标注，前 5）**：CcMATE35(2)、CcNFYB3(2)、TAS3(2)、HYL1(2)、CcLTCS(1)（标注覆盖 11/28）。

**化合物实体（自动标注，前 5）**：flavonol(1)、chlorophyll(1)（标注覆盖 2/28）。

**标注一致性提示**：本组 2 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f2]]。

**代表断言（原文摘录，未改写）**

- “Kurihara et al., 2006; Han et al., 2004; Vazquez et al., 2004a; Yu et al., 2005 HYL1-like dsRNAbinding Arabidopsis: DRB4 TAS3-derived ta-siRNA biogenesis Interacts with DCL4 in vit…” — [[ref-dev-000497-f6]]（`10.1242/dev.000497`，protein interaction）
- “Through G4-pull-down/MS/MS analysis and RNA interference (RNAi) experiments, we identify LRPPRC as a critical cellular protein that interacts with the MET-G4 to promote MET overexp…” — [[ms-10-1038_s41467-026-73806-6-f7]]（`10.1038/s41467-026-73806-6`，protein interaction）
- “SlGRAS9 directly targets the SlZHD17 gene Remarkably, SlZHD17-RNAi fruits displayed dark green fruit phenotype and higher chlorophyll content similar to the traits Fig.” — [[the-slgras9slzhd17-transcriptional-cascade-regulates-chlorop-f3]]（`10.1111/nph.19530`，genetic perturbation）

### 2.5 转录因子与顺式调控元件

**规模** 179 条证据 / 117 篇文献；**构成** descriptive/observational(71)、protein interaction(47)、DNA binding/regulation(39)、expression/regulation(14)、omics/co-occurrence(5)、genetic perturbation(3)；**因果层** 89 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Zea mays，反复出现的实体为ChIP、VviERF003、anthocyanin、auxin；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（摘要 et al., 2021 [[10-1146-annurev-arplant-081720-f3]]；[[a-pear-s1-bzip-transcription-factor-ppbzip44-f7]]；[[a-transcriptional-cascade-mediated-by-two-f3]]）。
- **证据层级的张力**：89 条属于遗传扰动/蛋白互作/DNA 结合，90 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[a-pear-s1-bzip-transcription-factor-ppbzip44-f7]]；[[a-transcriptional-cascade-mediated-by-two-f8]]；[[daily-42965050-f2]]）。
- **可检验缺口**：表型关联在本组缺证据；在补齐这些设计前，ChIP、VviERF003、anthocyanin 与“转录因子与顺式调控元件”的方向性关系应作为待检验命题（摘要 et al., 2021 [[10-1146-annurev-arplant-081720-f3]]；[[a-pear-s1-bzip-transcription-factor-ppbzip44-f7]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 2 | 27 | 23 | 8 | 0 | 47 | 107 |
| Oryza sativa | 1 | 23 | 16 | 3 | 2 | 28 | 73 |
| Zea mays | 0 | 18 | 18 | 4 | 2 | 22 | 64 |
| Solanum lycopersicum | 1 | 11 | 13 | 4 | 1 | 15 | 45 |
| Nicotiana tabacum | 1 | 12 | 6 | 4 | 1 | 16 | 40 |

**基因实体（自动标注，前 5）**：ChIP(5)、VviERF003(5)、VviGT14(5)、CmMYB6(3)、CsGGT2(3)（标注覆盖 104/179）。

**化合物实体（自动标注，前 5）**：anthocyanin(8)、auxin(4)、flavonoid(2)、abscisic acid(2)、ethylene(2)（标注覆盖 23/179）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ref-science-1191132-f2]]。

**代表断言（原文摘录，未改写）**

- “KEY WORDS: Arabidopsis thaliana, Cell detachment, Cell wall, NAC transcription factor, Root cap INTRODUCTION The root cap has unique functions that facilitate root growth through t…” — [[ref-dev-142331-f5]]（`10.1242/dev.142331`，protein interaction）
- “An MBW complex formed by the CmMYB6-CmbHLH2 protein complex is crucial for activating anthocyanin accumulation in chrysanthemum, we have known that CmNAC25 directly binds to the pr…” — [[cmnac25-targets-cmmyb6-to-positively-regulate-f1]]（`10.1186/s12915-023-01719-7`，DNA binding/regulation）
- “Quantitative detection, correlation analysis, luciferase reporter assays, and chromatin immunoprecipitation confirmed that TGF-β1 induces miR-184 transcription in a SMAD4-dependent…” — [[ms-10-24272_j-issn-2095-8137-2025-578-f5]]（`10.24272/j.issn.2095-8137.2025.578`，DNA binding/regulation）

### 2.6 表观遗传与发育/逆境可塑性

**规模** 124 条证据 / 71 篇文献；**构成** descriptive/observational(81)、expression/regulation(18)、genetic perturbation(8)、protein interaction(6)、DNA binding/regulation(6)、omics/co-occurrence(4)；**因果层** 20 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Oryza sativa、Zea mays，反复出现的实体为WIND1、HDA9、starch、abscisic acid；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（摘要 et al., 2021 [[10-1146-annurev-arplant-081720-f3]]；[[a-pear-s1-bzip-transcription-factor-ppbzip44-f4]]；[[alfalfa-cadmium-sc-multiomics-f1]]）。
- **证据层级的张力**：20 条属于遗传扰动/蛋白互作/DNA 结合，104 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[alfalfa-cadmium-sc-multiomics-f3]]；[[ms-10-1007_s00299-026-03946-y-f3]]；[[a-pear-s1-bzip-transcription-factor-ppbzip44-f4]]）。
- **可检验缺口**：本组七类证据均有覆盖，主要缺口从“类型缺失”转为“同一结论的独立复现与条件分层不足”，应以跨实验室重复和统一条件比较来检验（[[alfalfa-cadmium-sc-multiomics-f3]]；[[ms-10-1007_s00299-026-03946-y-f3]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 5 | 4 | 4 | 12 | 1 | 1 | 62 | 89 |
| Oryza sativa | 5 | 4 | 3 | 8 | 1 | 2 | 39 | 62 |
| Zea mays | 3 | 2 | 4 | 4 | 0 | 1 | 20 | 34 |
| Nicotiana tabacum | 2 | 1 | 0 | 4 | 0 | 0 | 18 | 25 |
| Solanum lycopersicum | 0 | 1 | 1 | 6 | 0 | 0 | 15 | 23 |

**基因实体（自动标注，前 5）**：WIND1(5)、HDA9(4)、HDA6(3)、CcMATE35(2)、CcNFYB3(2)（标注覆盖 56/124）。

**化合物实体（自动标注，前 5）**：starch(2)、abscisic acid(1)（标注覆盖 3/124）。

**标注一致性提示**：本组 1 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f2]]。

**代表断言（原文摘录，未改写）**

- “We then obtained HDT4 T-DNA insertion line (hdt4-1) and explored its drought phenotype (S5B–S5D Fig) Fig We found that hdt4-1 was more drought tolerant than Col-0 (Fig 5D), and HDT…” — [[ref-journal-pgen-1010473-f7]]（`10.1371/journal.pgen.1010473`，genetic perturbation）
- “To determine if AtRHD6 and AtRSL1 are required for the development of the only other tip-growing cell in flowering plants, the pollen tube, we characterized the phenotypes of polle…” — [[ref-science-1142618-f4]]（`10.1126/science.1142618`，genetic perturbation）
- “CAMTA2 directly activates the homeobox transcription factor Nkx2–5 by binding to the promoter of the atrial natriuretic factor (ANF) gene, a CRE module that controls hypertrophic s…” — [[ms-10-3389_fpls-2026-1864496-f6]]（`10.3389/fpls.2026.1864496`，DNA binding/regulation）

### 2.7 表观编辑与工程化改造

**规模** 13 条证据 / 10 篇文献；**构成** descriptive/observational(5)、DNA binding/regulation(4)、omics/co-occurrence(1)、expression/regulation(1)、protein interaction(1)、genetic perturbation(1)；**因果层** 6 条（可支撑有限机制表述）。


**受控叙述（按证据类型分层；每句附原始证据）**

- **一致的观察范围**：本组证据集中在Arabidopsis thaliana、Zea mays、Nicotiana tabacum，反复出现的实体为PrANS、PrDFR、anthocyanin、phenolic；可共同确认的是这些实体或过程在上述物种与条件下被观察到，而不是其跨物种普遍性（[[combined-analysis-of-the-metabolome-and-f5]]；[[ms-10-1007_s11295-026-01747-8-f1]]；[[ms-10-1038_s41467-026-75624-2-f2]]）。
- **证据层级的张力**：6 条属于遗传扰动/蛋白互作/DNA 结合，7 条属于表达、组学或描述性证据；因此本组最强只能写到“扰动或直接结合与该表型/表达变化相关”，其余条目用于提出候选关系，不能反向证明因果（[[ms-10-3389_fpls-2026-1975545-f5]]；[[the-combination-of-dna-methylation-and-f1]]；[[ms-10-1007_s11295-026-01747-8-f1]]）。
- **可检验缺口**：表型关联在本组缺证据；在补齐这些设计前，PrANS、PrDFR、anthocyanin 与“表观编辑与工程化改造”的方向性关系应作为待检验命题（[[combined-analysis-of-the-metabolome-and-f5]]；[[ms-10-1007_s11295-026-01747-8-f1]]）。

**物种 × 证据类型（前 5 物种）**

| 物种 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 组学共现 | 描述性 | 合计 |
|---|---|---|---|---|---|---|---|
| Arabidopsis thaliana | 0 | 0 | 3 | 1 | 0 | 3 | 7 |
| Zea mays | 0 | 1 | 3 | 0 | 1 | 2 | 7 |
| Nicotiana tabacum | 0 | 1 | 1 | 1 | 0 | 3 | 6 |
| Malus domestica | 0 | 1 | 2 | 1 | 0 | 1 | 5 |
| Oryza sativa | 0 | 0 | 2 | 0 | 1 | 1 | 4 |

**基因实体（自动标注，前 5）**：PrANS(2)、PrDFR(2)、PrMYBa3(2)、EgrARF10(1)、IRX9(1)（标注覆盖 7/13）。

**化合物实体（自动标注，前 5）**：anthocyanin(4)、phenolic(1)、xyloglucan(1)、flavonoid(1)、starch(1)（标注覆盖 8/13）。

**标注一致性提示**：本组 2 条证据标注为描述性，但断言含扰动/互作措辞（genetic perturbation），类型可能被低估，需回原文确认；例如 [[ms-10-1186_s42397-026-00265-1-f1]]。

**代表断言（原文摘录，未改写）**

- “We show that SlGRAS9 is highly expressed in tomato fruit and knockout or downregulation of this gene via CRISPR/Cas9 genome editing and RNA interfer- ence approaches, respectively,…” — [[the-slgras9slzhd17-transcriptional-cascade-regulates-chlorop-f2]]（`10.1111/nph.19530`，genetic perturbation）
- “In tomato, SlPHL1 is induced by phosphate starvation and directly regulates anthocyanin biosynthetic genes (Wu et al., 2023), whereas silencing SlSPX1 and SlSPX2 promotes root grow…” — [[ms-10-3389_fpls-2026-1975545-f5]]（`10.3389/fpls.2026.1975545`，DNA binding/regulation）
- “Further research is required to identify whether these MYB and bHLH TFs play a regulatory role in the phenolic acid biosynthetic pathway, for instance by chromatin immunoprecipitat…” — [[combined-analysis-of-the-metabolome-and-f5]]（`10.3390/ijms21041337`，DNA binding/regulation）

## 3. 跨子主题实体枢纽（自动统计）

下列实体在 **≥2 个子主题**中被独立证据提及。它们本身**不构成机制结论**，但说明该实体是本主题多条研究线的交叉点，值得优先核对证据层级。

| 基因 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| HDA6 | 5 | 11 | DNA 甲基化与去甲基化、染色质重塑与三维构象、组蛋白修饰与染色质状态、表观遗传与发育/逆境可塑性、转录因子与顺式调控元件 |
| WIND1 | 4 | 11 | 染色质重塑与三维构象、组蛋白修饰与染色质状态、表观遗传与发育/逆境可塑性、转录因子与顺式调控元件 |
| HDA9 | 4 | 10 | 染色质重塑与三维构象、组蛋白修饰与染色质状态、表观遗传与发育/逆境可塑性、转录因子与顺式调控元件 |
| HDA19 | 4 | 7 | 染色质重塑与三维构象、组蛋白修饰与染色质状态、表观遗传与发育/逆境可塑性、转录因子与顺式调控元件 |
| GCN5 | 4 | 6 | 染色质重塑与三维构象、组蛋白修饰与染色质状态、表观遗传与发育/逆境可塑性、转录因子与顺式调控元件 |
| RPD3 | 4 | 6 | 染色质重塑与三维构象、组蛋白修饰与染色质状态、表观遗传与发育/逆境可塑性、转录因子与顺式调控元件 |
| SlGRAS9 | 4 | 4 | 染色质重塑与三维构象、表观编辑与工程化改造、转录因子与顺式调控元件、非编码 RNA 与转录沉默 |
| ChIP | 3 | 10 | 组蛋白修饰与染色质状态、表观遗传与发育/逆境可塑性、转录因子与顺式调控元件 |
| CcMATE35 | 3 | 5 | 染色质重塑与三维构象、表观遗传与发育/逆境可塑性、非编码 RNA 与转录沉默 |
| CcNFYB3 | 3 | 5 | 染色质重塑与三维构象、表观遗传与发育/逆境可塑性、非编码 RNA 与转录沉默 |

| 化合物 | 命中子主题数 | 证据条数 | 涉及子主题 |
|---|---|---|---|
| anthocyanin | 3 | 16 | 染色质重塑与三维构象、表观编辑与工程化改造、转录因子与顺式调控元件 |
| flavonoid | 3 | 4 | 染色质重塑与三维构象、表观编辑与工程化改造、转录因子与顺式调控元件 |
| starch | 3 | 4 | 染色质重塑与三维构象、表观编辑与工程化改造、表观遗传与发育/逆境可塑性 |
| abscisic acid | 2 | 3 | 表观遗传与发育/逆境可塑性、转录因子与顺式调控元件 |
| chlorophyll | 2 | 2 | 表观编辑与工程化改造、非编码 RNA 与转录沉默 |
| lycopene | 2 | 2 | 组蛋白修饰与染色质状态、转录因子与顺式调控元件 |

### 3.1 跨子主题受控叙述

- **交叉实体**：HDA6、WIND1、HDA9、HDA19、GCN5 等实体在 ≥2 个子主题中重复出现；这只能说明多条研究线指向同一候选，不能说明同一机制（摘要 et al., 2021 [[10-1146-annurev-arplant-081720-f3]]；[[a-pear-s1-bzip-transcription-factor-ppbzip44-f1]]）。
- **层级不均**：因果层证据在子主题间分布不均，最高为“转录因子与顺式调控元件”（89 条），最低为“DNA 甲基化与去甲基化”（1 条）；跨子主题比较结论强度前须先对齐这一差异。
- **共同缺口**：七类证据齐全，瓶颈是同一结论的独立复现与条件分层，而非证据类型。

## 4. 研究设计缺口矩阵（子主题 × 证据类型）

> 单元格为证据条数，`—` 表示该组合在本主题无证据。最后一列之后按行读：一行里若前三列全为 `—`，该子主题**没有任何因果层证据**。

| 子主题 | 遗传扰动 | 蛋白互作 | DNA 结合 | 表达相关 | 表型关联 | 组学共现 | 描述性 |
|---|---|---|---|---|---|---|---|
| DNA 甲基化与去甲基化 | — | 1 | — | 4 | — | — | 9 |
| 组蛋白修饰与染色质状态 | 4 | 16 | 4 | 20 | — | 2 | 39 |
| 染色质重塑与三维构象 | 3 | 14 | 8 | 8 | 1 | 2 | 27 |
| 非编码 RNA 与转录沉默 | 3 | 3 | — | 4 | — | — | 18 |
| 转录因子与顺式调控元件 | 3 | 47 | 39 | 14 | — | 5 | 71 |
| 表观遗传与发育/逆境可塑性 | 8 | 6 | 6 | 18 | 1 | 4 | 81 |
| 表观编辑与工程化改造 | 1 | 1 | 4 | 1 | — | 1 | 5 |

所有已有证据的子主题都至少含 1 条因果/直接互作级证据，机制表述具备最低限度的实验托底。

## 5. 可直接引用的因果级证据（自动筛选）

以下 211 条证据的实验设计属于扰动或直接互作，可作为机制论断的一手依据；引用时须核对原文的物种、组织与处理条件。

| 证据页 | DOI | 类型 | 断言（摘录） |
|---|---|---|---|
| [[a-pear-s1-bzip-transcription-factor-ppbzip44-f6]] | `10.1093/hr/uhad140` | genetic perturbation | Overexpression of PpbZIP44 decreased the TCA cycle intermediate contents (e.g. |
| [[a-pear-s1-bzip-transcription-factor-ppbzip44-f7]] | `10.1093/hr/uhad140` | DNA binding/regulation | PpbZIP44 directly binds to the promoters of PpSDH9, PpADT, PpProDH1, and PpF3H To understand how bZIP44 regulates the ex… |
| [[a-transcriptional-cascade-mediated-by-two-f2]] | `10.1111/jipb.13650` | protein interaction | Taken together, these results suggest that SlAP2c represses lycopene bi- osynthesis by interacting with the TPL2/4‐HDA1/… |
| [[a-transcriptional-cascade-mediated-by-two-f7]] | `10.1111/jipb.13650` | DNA binding/regulation | In this study, we demonstrated that SlAP2c, a homolog of SlAP2a, is a direct target of SlAP2a and that SlAP2a and SlAP2c… |
| [[a-transcriptional-cascade-mediated-by-two-f8]] | `10.1111/jipb.13650` | genetic perturbation | Knockout of SlAP2c in two tomato cultivars resulted in greater accumulation of carotenoids, particularly lycopene, while… |
| [[alfalfa-cadmium-sc-multiomics-f3]] | `10.1093/hr/uhag117` | genetic perturbation | The results revealed that 356 overexpression of MsMT2A in yeast significantly increased tolerance to Cd stress (Fig. |
| [[biology-and-function-of-mir159-in-f2]] | `10.3390/plants8080255` | genetic perturbation | Then, overexpression of miR159 in Arabidopsis [ecotype Landsberg erecta, (Ler)] resulted in down-regulation of MYB33 exp… |
| [[ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f3]] | `10.1111/pbi.14179` | genetic perturbation | In our experiments, we found the double RNAi line exhibited a further increase in callose concentration and a decrease i… |
| [[ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f5]] | `10.1111/pbi.14179` | genetic perturbation | Simultaneous overexpression of CcNFYB3 and CcLTCS further increased Al resistance. |
| [[cmnac25-targets-cmmyb6-to-positively-regulate-f1]] | `10.1186/s12915-023-01719-7` | DNA binding/regulation | An MBW complex formed by the CmMYB6-CmbHLH2 protein complex is crucial for activating anthocyanin accumulation in chrysa… |
| [[cmnac25-targets-cmmyb6-to-positively-regulate-f2]] | `10.1186/s12915-023-01719-7` | protein interaction | Found that the reason for white appearance of ‘Jinba’ at the blooming stage was that the R3 MYB transcription factor CmM… |
| [[cmnac25-targets-cmmyb6-to-positively-regulate-f6]] | `10.1186/s12915-023-01719-7` | DNA binding/regulation | CmNAC25 also directly activates the promoter of CmDFR, which encodes the key enzyme in anthocyanin biosynthesis. |
| [[combined-analysis-of-the-metabolome-and-f1]] | `10.3390/ijms21041337` | DNA binding/regulation | Transcription factor bind to the promoter of structural genes. |
| [[combined-analysis-of-the-metabolome-and-f3]] | `10.3390/ijms21041337` | protein interaction | AtbHLH113 in Arabidopsis interacts with PAP1/MYB75 modulating anthocyanin biosynthesis [74]. |
| [[combined-analysis-of-the-metabolome-and-f5]] | `10.3390/ijms21041337` | DNA binding/regulation | Further research is required to identify whether these MYB and bHLH TFs play a regulatory role in the phenolic acid bios… |
| [[csmyb73-negatively-regulates-theanine-accumulation-mediated-f2]] | `10.1093/hr/uhae012` | protein interaction | CsMYB73 was confirmed to act as a nucleus-localized transcription factor (TF), directly interacts with the CsGGT2 and Cs… |
| [[csmyb73-negatively-regulates-theanine-accumulation-mediated-f4]] | `10.1093/hr/uhae012` | protein interaction | To understand how CsGGT2 and CsGGT4 were transcriptionally regulated, we explored the potential for CsMYB73 to physicall… |
| [[daily-42169378-f1]] | `10.1080/15592324.2026.2677313` | protein interaction | It interacts with chromatin modifiers to influence nucleosome accessibility, thereby regulating transcriptional events. |
| [[daily-42169378-f2]] | `10.1080/15592324.2026.2677313` | protein interaction | Such a specific structure enables H1 to bind to nucleosomes at their entry and exit sites, interact with linker DNA, and… |
| [[daily-42203863-f6]] | `10.1038/s42003-026-10325-6` | DNA binding/regulation | Using ChIP-seq, we identified that OsSPL9 binds to GTAC enriched motifs of Cu-associated genes. |

（另有 191 条未列出，可在 `evidence/` 按 evidence_type 过滤。）

## 6. 证据间的张力与矛盾（自动筛查）

自动筛查发现 3 组“同一基因、方向相反”的表述。这类冲突通常来自物种、组织或处理条件不同，**不宜简单判定一方错误**，而应作为条件分层实验的设计依据。

| 基因 | 冲突类型 | 涉及来源（截断） |
|---|---|---|
| BRC1 | regulation direction dispute | [[ms-10-1038_s41467-026-77029-7]]；[[ms-10-1038_s41467-026-77029-7]]；[[ms-10-1038_s41467-026-77029-7]] |
| TB1 | regulation direction dispute | [[ms-10-1038_s41467-026-77029-7]]；[[ms-10-1038_s41467-026-77029-7]] |
| MYB36 | regulation direction dispute | [[ref-Chapter-Three---Defining-the-P]]；[[ref-pnas-1507691112]]；[[ref-pnas-1507691112]] |

> 筛查规则为“激活/抑制”等对立动词共现，属关键词启发式，可能误报；每条冲突都必须回原文核对实验条件后才能采信。

## 7. 覆盖与代表性缺口

- **388 条证据（50%）未命中任何子主题**：说明子主题词表覆盖不足，这部分证据目前无法进入结构性讨论。
- **证据类型以摘要级断言为主**：本知识库对多数文献仅收录摘要/图表级断言，无法支撑实验条件比较与因果推断；全文覆盖率是当前深度的上限约束。
- **文献元数据不全**：论文页 `year` / `journal` 字段覆盖率极低，因此本页不给出发表年份分布，也无法用年份评估时效性；frontmatter 的 `library_papers` 为历史手写值，与 tags 归一化统计相差数倍，**不可引用**。

## 8. 历史正文说明

本页 2026-11-03 之前的正文为人工/LLM 撰写，未与证据逐条对齐，含不可核的行内断言缺引用、格式残留与跨主题内容混入。该正文已原样归档至 `_review/synthesis_legacy_20261103`，保留供追溯，**不得再作为结论来源**。原“与大豆项目关联”的定性判断保留在 frontmatter 的 `soybean_relevance` 字段，其论证过程同样需重新取证。

## 9. 行内引用密度自检

本页正文 4708 个中文字符，行内证据链接 114 处，密度 **12.1 处/500 字**（目标 ≥1）。链接指向证据页，不直接指向出版社；引用前须沿证据页回到原文核对。
