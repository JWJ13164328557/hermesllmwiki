---
title: "Hypotheses: Stress & Immunity"
title_zh: "逆境与免疫：可证伪假说"
type: hypothesis
topic: "stress-immunity"
theme_basis: "tag"
total_evidence: 869
total_papers: 229
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Stress & Immunity — 可证伪假说（6 条）

> 生成口径：主题内 869 条证据 / 229 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Stress & Immunity |
| 证据条目 | 869 |
| 独立论文 | 229 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：HDA6 → 茉莉酸响应（方向裁决）

**假说**：HDA6 正向促进茉莉酸响应。判别性检验：在 Arabidopsis thaliana 中敲低或敲除 HDA6，茉莉酸响应应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | HDA6 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中茉莉酸响应显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后茉莉酸响应无方向一致的变化，或变化与 HDA6 的表达量无关 |

**证据基础**：37 条证据 / 19 篇独立论文（置信度：高）
- `ms-10-1007_s44372-026-00844-1-f7`
- `ms-10-1186_s43897-026-00236-9-f6`
- `ref-erv562-f1`
- `ms-10-3389_fpls-2026-1903199-f3`
- `ms-10-3390_ijms27125408-f1`
- `ms-10-3389_fpls-2026-1815183-f1`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> Recently, it was demonstrated that HDA6 can interact with CORONATINE-INSENSITIVE1 (COI1), an F-box protein that is involved in jasmonate (JA)-mediated plant defense responses, suggesting a possible role for HDA6 in plant–pathogen interaction (Devoto et al., 2002).
> <sub>来源：`ref-tpc-104-028514-f8`</sub>


### H2：NYF1（剂量—效应）

**假说**：NYF1 已有 24 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | NYF1 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 NYF1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：26 条证据 / 24 篇独立论文（置信度：高）
- `ms-10-1038_s41598-026-70243-9-f1`
- `ms-10-1038_s41598-026-68193-3-f1`
- `ms-10-1371_journal-pone-0353726-f1`
- `ms-10-3389_fpls-2026-1941259-f5`
- `ms-10-1038_s10038-026-01511-9-f2`
- `daily-42728787-f1`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> Together, these findings suggest that NYF1 has evolved greater degradation of ROS, leading to lower oxidative stress and preserving mitochondrial function when formate is added.
> <sub>来源：`ms-10-1038_s44160-026-01076-7-f4`</sub>


### H3：OsDUF1223 → 耐旱性（rice seedlings）（方向裁决）

**假说**：OsDUF1223 负向抑制耐旱性（rice seedlings）。判别性检验：在 Oryza sativa 中敲低或敲除 OsDUF1223，耐旱性（rice seedlings） 应上升；过表达应使其下降。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | OsDUF1223 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中耐旱性（rice seedlings） 显著上升且可被回补，过表达株系下降 |
| 若假说为假 | 遗传操纵后耐旱性（rice seedlings） 无方向一致的变化，或变化与 OsDUF1223 的表达量无关 |

**证据基础**：21 条证据 / 12 篇独立论文（置信度：高）
- `ms-10-1186_s43897-026-00236-9-f1`
- `daily-42824406-f1`
- `ms-10-1371_journal-pgen-1012295-f3`
- `ref-pct167-f2`
- `dpdf-10-1016-j-f1`
- `ms-10-1007_s00344-026-12441-3-f8`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> Collectively, this study elucidates that OsDUF1223 regu lates drought tolerance at the seedling stage in rice through functional association with the ABA and nitrogen signaling pathways, thereby providing a candidate gene resource for the genetic improvement of drought tolerance in rice.
> <sub>来源：`ms-10-1371_journal-pgen-1012295-f3`</sub>


### H4：ZmPAL6（剂量—效应）

**假说**：ZmPAL6 已有 15 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | ZmPAL6 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 ZmPAL6 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：20 条证据 / 15 篇独立论文（置信度：高）
- `integration-of-metabolomics-and-transcriptomics-reveals-f8`
- `ref-tpj-15725-f5`
- `daily-42803725-f3`
- `ref-pbi-14097-f3`
- `ms-10-3389_fpls-2026-1941259-f1`
- `banana-manac1-activates-secondary-cell-wall-f2`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> By measuring the rot symptoms and DSI of these plants, we found that the silencing of ZmPAL6, ZmCOMT, and ZmCCoAOMT2 facilitated the Fv infection in the silenced-plant roots, and caused more severe rot symptoms than those in the control roots (Figure 6d).
> <sub>来源：`ref-pbi-14097-f3`</sub>


### H5：T5H（剂量—效应）

**假说**：T5H 已有 15 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | T5H 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 T5H 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：17 条证据 / 15 篇独立论文（置信度：高）
- `daily-42174430-f2`
- `ms-10-1038_s41598-026-56192-3-f5`
- `ms-10-1371_journal-pgen-1012295-f4`
- `ms-10-3389_fpls-2026-1880971-f2`
- `dpdf-10-1038-s41597-026-07449-z-f2`
- `ms-10-1038_s41598-026-67892-1-f1`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> Achieving sufficient purity for recombinant tag-free proteins typically involves combining several general protein fractionation methods, such as ACCEPTED MANUSCRIPT ARTICLE IN PRESS ARTICLE IN PRESS 4 differential precipitation, ion-exchange chromatography, and size-exclusion chromatography, into a multistep proced…
> <sub>来源：`ms-10-1038_s41598-026-56192-3-f5`</sub>


### H6：NLRP1（剂量—效应）

**假说**：NLRP1 已有 14 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | NLRP1 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 NLRP1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：14 条证据 / 14 篇独立论文（置信度：高）
- `ms-10-1038_s44318-026-00829-6-f2`
- `ms-10-3389_fpls-2026-1845669-f3`
- `potato-leaf-heat-scrna-f5`
- `ms-10-3389_fpls-2026-1880143-f7`
- `ms-10-1371_journal-pgen-1012295-f6`
- `ms-10-1038_s41467-026-75618-0-f3`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> The cryo-EM structures show that DPP9 plays a critical role in maintaining NLRP1 in its inhibitory state.54,55 It directly binds to both full-length NLRP1 (NLRP1FL) and NLRP1CT.
> <sub>来源：`ms-10-1038_s41422-026-01287-9-f1`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
