---
title: "Hypotheses: Plant Developmental Biology"
title_zh: "植物发育生物学：可证伪假说"
type: hypothesis
topic: "developmental-biology"
theme_basis: "tag"
total_evidence: 609
total_papers: 136
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Plant Developmental Biology — 可证伪假说（6 条）

> 生成口径：主题内 609 条证据 / 136 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Plant Developmental Biology |
| 证据条目 | 609 |
| 独立论文 | 136 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：PLT1 → proper radial expansion（方向裁决）

**假说**：PLT1 正向促进 proper radial expansion。判别性检验：在 Arabidopsis thaliana 中敲低或敲除 PLT1，proper radial expansion 应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- （未识别到明显缺口）

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | PLT1 的敲除/敲低、过表达或诱导型表达（proper radial expansion相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 proper radial expansion 显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后 proper radial expansion 无方向一致的变化，或变化与 PLT1 的表达量无关 |

**证据基础**：33 条证据 / 25 篇独立论文（置信度：高）
- `ref-s41467-018-08083-z-f1`
- `ref-erw213-f5`
- `ms-10-1007_s44372-026-00675-0-f3`
- `ref-nrm3790-f4`
- `ref-gb-2009-10-2-210-f3`
- `ref-annurev-arplant-042811-10-f2`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> Inducible overexpression of PLT1 or PLT2 is sufficient for the formation of ectopic root stem cell niches106,107, which indicates that the auxin–PLT/BBM readout provides a mechanism for concentration-based specification and maintenance of root stem cells (BOX 2).
> <sub>来源：`ref-nrm3790-f4`</sub>


### H2：KCS11（剂量—效应）

**假说**：KCS11 已有 10 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | KCS11 的敲除/敲低、过表达或诱导型表达（目标表型/过程相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 KCS11 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：18 条证据 / 10 篇独立论文（置信度：高）
- `ref-s13059-021-02537-2-f5`
- `ref-s13059-021-02537-2-f2`
- `ref-s13007-019-0417-9-f5`
- `ref-s13059-021-02537-2-f1`
- `ref-fgene-2022-863253-f1`
- `ref-j-molp-2021-05-028-f5`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> We found that the suberin biosynthetic gene, ASFT (ALIPHATIC SUBERIN FERULOYL TRANSFERASE) [56, 57], and several genes involved in biosynthesis of lignin and very long-chain fatty acids, including PEROXIDASE 52 (PRX52), PRX72, 3-KETOACYL-COA SYNTHASE 11 (KCS11), LONG-CHAIN ACYL-COA SYNTHASE 1 (LACS1), and LACS2 [58,…
> <sub>来源：`ref-s13059-021-02537-2-f5`</sub>


### H3：WIND1（必要性检验）

**假说**：WIND1 在 3 项研究中被提名参与本主题，但本簇证据中未见在统一背景下检验其必要性的操纵实验（受检索覆盖限制，需回溯原文复核）。WIND1 属 AP2/ERF 类转录因子；判别性检验：用 AP2 结构域突变体配合 GCC/DRE 元件报告系统，判定直接转录调控。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | WIND1 的敲除/敲低、过表达或诱导型表达（目标表型/过程相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | AP2 结构域突变体丧失回补能力 |
| 若假说为假 | 催化/结合缺陷与野生型表现无差异，说明该结构域非必需或存在旁路 |

**证据基础**：9 条证据 / 3 篇独立论文（置信度：中）
- `ref-j-molp-2026-03-005-f3`
- `ref-s42003-019-0646-5-f2`
- `ref-j-pbi-2007-07-001-f6`
- `ref-j-molp-2026-03-005-f4`
- `ref-j-molp-2026-03-005-f2`
- `ref-j-molp-2026-03-005-f5`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> Molecular Plant 19, 1019–1035, May 4 2026 1021 WIND1 controls cell fate transition Molecular Plant Notably, XVE:WIND1 seedlings continued to form true leaves around the shoot apical meristem after 1 or 2 days of induction, indicating that at least 3 days of WIND1 activation is required to fully suppress shoot identi…
> <sub>来源：`ref-j-molp-2026-03-005-f3`</sub>


### H4：MYB36 → genes involved in Casparian strip formation（方向裁决）

**假说**：MYB36 正向促进 genes involved in Casparian strip formation。判别性检验：在 Arabidopsis thaliana 中敲低或敲除 MYB36，genes involved in Casparian strip formation 应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | MYB36 的敲除/敲低、过表达或诱导型表达（genes involved in Casparian strip formation相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 genes involved in Casparian strip formation 显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后 genes involved in Casparian strip formation 无方向一致的变化，或变化与 MYB36 的表达量无关 |

**证据基础**：6 条证据 / 3 篇独立论文（置信度：中）
- `ref-j-tig-2017-05-002-f7`
- `ref-j-tig-2017-05-002-f8`
- `ref-pnas-1515576112-f1`
- `ref-pnas-1515576112-f3`
- `ref-pnas-1515576112-f4`
- `ref-Chapter-Three---Defining-the-P-f5`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> MYB36 can directly bind to the upstream regulatory regions of CASPs and other CS-related genes [43], although this interaction likely requires a co-factor, which is also downstream of MYB36 [44].
> <sub>来源：`ref-j-tig-2017-05-002-f7`</sub>


### H5：TaTOC1（必要性检验）

**假说**：TaTOC1 在本主题内由 6 条证据支持，其中 6 条为表达/调控型；本簇证据中没有出现遗传操纵的结果，功能必要性因此未在本知识库内被直接检验（受检索覆盖限制，需回溯原文与系统检索复核）。TaTOC1 属生物钟组分；判别性检验：在恒温恒光/恒暗条件下测自由运行周期，并用节律相位回补实验判定功能。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | TaTOC1 的敲除/敲低、过表达或诱导型表达（目标表型/过程相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 突变体周期或相位改变，且只在特定光周期下产生表型差异 |
| 若假说为假 | 催化/结合缺陷与野生型表现无差异，说明该结构域非必需或存在旁路 |

**证据基础**：6 条证据 / 6 篇独立论文（置信度：高）
- `ref-j-pbi-2019-09-003-f2`
- `ref-nature02100-f1`
- `ref-pnas-1820882116-f1`
- `ref-35050091-f3`
- `ref-15592324-2020-1820681-f4`
- `ref-pp-110-165126-f2`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> The tae-miR408-mediated control of TaTOC1 gene transcription is required for the regulation of heading time in wheat.
> <sub>来源：`ref-15592324-2020-1820681-f4`</sub>


### H6：CLV1 → 激素响应（互作必需性）

**假说**：CLV1 与激素响应的直接结合/互作已有报道，但"结合是否为功能所必需"未被检验。判别性检验：引入破坏结合界面的点突变，比较蛋白丰度与激素响应的变化。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | CLV1 的敲除/敲低、过表达或诱导型表达（激素响应相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 互作缺陷突变体中激素响应不再被改变，而 CLV1 蛋白丰度与野生型相当 |
| 若假说为假 | 互作缺陷突变体仍改变激素响应，说明结合非必需或存在旁路 |

**证据基础**：5 条证据 / 4 篇独立论文（置信度：中）
- `ref-tpc-110-073924-f1`
- `ref-j-pbi-2010-08-001-f4`
- `10-1146-annurev-arplant-042817-f5`
- `ref-annurev-arplant-042811-10-f4`
- `10-1146-annurev-arplant-042817-f7`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> CLV3 is active as a 13–amino acid arabinosylated peptide that diffuses until it binds to its receptors: the LRR receptor kinase CLV1, the receptor-like kinase CLV2, and the Ser-Thr kinase CORYNE (Rojo et al., 2002;
> <sub>来源：`ref-tpc-110-073924-f1`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
