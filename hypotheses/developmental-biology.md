---
title: "Hypotheses: Plant Developmental Biology"
title_zh: "植物发育生物学：可证伪假说"
type: hypothesis
topic: "developmental-biology"
theme_basis: "tag"
total_evidence: 1306
total_papers: 231
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Plant Developmental Biology — 可证伪假说（6 条）

> 生成口径：主题内 1306 条证据 / 231 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Plant Developmental Biology |
| 证据条目 | 1306 |
| 独立论文 | 231 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：WIND1 → proper radial expansion（方向裁决）

**假说**：WIND1 正向促进 proper radial expansion。判别性检验：在 Arabidopsis thaliana 中敲低或敲除 WIND1，proper radial expansion 应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- （未识别到明显缺口）

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | WIND1 的敲除/敲低、过表达或诱导型表达（proper radial expansion相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 proper radial expansion 显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后 proper radial expansion 无方向一致的变化，或变化与 WIND1 的表达量无关 |

**证据基础**：101 条证据 / 63 篇独立论文（置信度：高）
- `ref-nph-17594-f2`
- `ms-10-47191_ijmra_v9-i7-41-f3`
- `ref-annurev-arplant-050718-10-f6`
- `ref-j-pbi-2019-09-003-f2`
- `daily-42243683-f8`
- `ref-s41467-018-08083-z-f1`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> Finally, consistent with the upregulation of ERF115 and ANAC071 by WIND1, their downstream target genes such as the wound-responsible small peptide PHYTOSULFOKINE 5 (PSK5;
> <sub>来源：`ref-nph-17594-f2`</sub>


### H2：Ptr7 → 单木质醇合成（共同上游排除）

**假说**：Ptr7 与单木质醇合成在本主题的多项研究中被同时报道，但二者目前只是表达层面的共变。判别性检验：阻断 Ptr7，看单木质醇合成是否随之改变，而非二者共受上游驱动。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | Ptr7 的敲除/敲低、过表达或诱导型表达（单木质醇合成相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 阻断 Ptr7 后单木质醇合成发生可测变化，而共同上游因子的活性或丰度未同步改变 |
| 若假说为假 | 阻断 Ptr7 后单木质醇合成不变，或共同上游因子改变时两者同步变化（提示平行而非上下游） |

**证据基础**：23 条证据 / 14 篇独立论文（置信度：高）
- `cr-j-molp-2020-06-010-f7`
- `ref-s13059-021-02537-2-f2`
- `ref-s13007-019-0417-9-f5`
- `ref-s13059-021-02537-2-f1`
- `ref-j-xplc-2024-100984-f5`
- `ref-tpc-006791-f7`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> We found that the scUPlcmUP genes of libriform fibers (Ptr7) are heavily enriched with secondary cell wall (SCW) biosynthesis genes, especially those for monolignol biosynthesis (Additional file 1: Fig.
> <sub>来源：`ref-s13059-022-02845-1-f2`</sub>


### H3：CDEF1（剂量—效应）

**假说**：CDEF1 已有 15 项独立研究；但其中仅 1 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | CDEF1 的敲除/敲低、过表达或诱导型表达（目标表型/过程相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 CDEF1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：18 条证据 / 15 篇独立论文（置信度：高）
- `daily-42197698-f3`
- `daily-42514609-f2`
- `daily-42643075-f3`
- `daily-42038471-f2`
- `ref-science-1191132-f7`
- `daily-42197698-f1`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> Together with cytological observations showing that self-pollen rejection occurs at the stigma surface, our results suggest that yellow passion fruit may employ an SSI-like regulatory framework while exhibiting a lineage-specific spatial deployment of SI-related regulators.
> <sub>来源：`daily-42197698-f3`</sub>


### H4：WIND1（必要性检验）

**假说**：WIND1 在 3 项研究中被提名参与本主题，但本簇证据中未见在统一背景下检验其必要性的操纵实验（受检索覆盖限制，需回溯原文复核）。WIND1 属 AP2/ERF 类转录因子；判别性检验：用 AP2 结构域突变体配合 GCC/DRE 元件报告系统，判定直接转录调控。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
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

**证据基础**：12 条证据 / 3 篇独立论文（置信度：中）
- `ref-j-molp-2026-03-005-f3`
- `ref-j-cub-2011-02-020-f4`
- `ref-j-molp-2026-03-005-f4`
- `ref-j-cub-2011-02-020-f1`
- `ref-j-molp-2026-03-005-f5`
- `ref-nph-17594-f4`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> Molecular Plant 19, 1019–1035, May 4 2026 1021 WIND1 controls cell fate transition Molecular Plant Notably, XVE:WIND1 seedlings continued to form true leaves around the shoot apical meristem after 1 or 2 days of induction, indicating that at least 3 days of WIND1 activation is required to fully suppress shoot identi…
> <sub>来源：`ref-j-molp-2026-03-005-f3`</sub>


### H5：EPF1（剂量—效应）

**假说**：EPF1 已有 11 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | EPF1 的敲除/敲低、过表达或诱导型表达（目标表型/过程相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 EPF1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：12 条证据 / 11 篇独立论文（置信度：高）
- `daily-42452253-f1`
- `cr-10-1038-nature08152-f1`
- `ref-j-cell-2019-01-005-f1`
- `ref-science-1160158-f3`
- `daily-42038471-f1`
- `ref-j-cell-2019-01-005-f2`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> Our results show that SPCH displays a pattern similar to that of ERL1, EPF1, and HDG2 along pseudotime progression (Figure 7A and 7B).
> <sub>来源：`cr-j-molp-2020-06-010-f3`</sub>


### H6：AtWOX13 → initiation and development（共同上游排除）

**假说**：AtWOX13 与 initiation and development 在本主题的多项研究中被同时报道，但二者目前只是表达层面的共变。判别性检验：阻断 AtWOX13，看 initiation and development 是否随之改变，而非二者共受上游驱动。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | AtWOX13 的敲除/敲低、过表达或诱导型表达（initiation and development相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 阻断 AtWOX13 后 initiation and development 发生可测变化，而共同上游因子的活性或丰度未同步改变 |
| 若假说为假 | 阻断 AtWOX13 后 initiation and development 不变，或共同上游因子改变时两者同步变化（提示平行而非上下游） |

**证据基础**：12 条证据 / 10 篇独立论文（置信度：高）
- `daily-42410972-f3`
- `daily-42318110-f7`
- `ms-10-1186_s13765-026-01102-4-f3`
- `ref-ijms25147668-f3`
- `daily-42453109-f1`
- `ref-pnas-2201350119-f5`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> AtWOX13, which is dynamically expressed during the initiation and development of primary and lateral roots, promotes the initiation of primordial and lateral roots [31], and it plays a critical role in the cell fate specification of callus [74].
> <sub>来源：`ref-ijms25147668-f3`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
