---
title: "Hypotheses: Plant Developmental Biology"
title_zh: "植物发育生物学：可证伪假说"
type: hypothesis
topic: "developmental-biology"
theme_basis: "tag"
total_evidence: 3871
total_papers: 663
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-04
---

# 💡 Plant Developmental Biology — 可证伪假说（6 条）

> 生成口径：主题内 3871 条证据 / 663 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Plant Developmental Biology |
| 证据条目 | 3871 |
| 独立论文 | 663 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：PIN1 → expression of the PINOID (PID) kinase（方向裁决）

**假说**：PIN1 正向促进 expression of the PINOID (PID) kinase。判别性检验：在同一物种中敲低或敲除 PIN1，expression of the PINOID (PID) kinase 应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | PIN1 的敲除/敲低、过表达或诱导型表达（expression of the PINOID (PID) kinase相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 expression of the PINOID (PID) kinase 显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后 expression of the PINOID (PID) kinase 无方向一致的变化，或变化与 PIN1 的表达量无关 |

**证据基础**：329 条证据 / 195 篇独立论文（置信度：高）
- `dpdf-10-1002-advs-f5`
- `ms-10-67693_bjcr-3jqlrcre-f7`
- `daily-42328082-f6`
- `ref-s13059-021-02537-2-f5`
- `daily-42218306-f3`
- `daily-42481944-f2`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> In Arabidopsis thaliana, ARF activity is dynamically regulated by AUX/IAA proteins: in the absence of auxin, AUX/IAAs (e.g., IAA9) interact with ARFs (e.g., ARF7) to inhibit their function; upon auxin perception, AUX/IAAs are degraded, releasing ARFs to activate target genes (such as PIN-FORMED1 (PIN1)) and promote…
> <sub>来源：`ms-10-3389_fpls-2026-1830107-f3`</sub>


### H2：PbCBL2（剂量—效应）

**假说**：PbCBL2 已有 86 项独立研究；但其中仅 1 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- （未识别到明显缺口）

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | PbCBL2 的敲除/敲低、过表达或诱导型表达（目标表型/过程相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 PbCBL2 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：103 条证据 / 86 篇独立论文（置信度：高）
- `daily-42079765-f4`
- `daily-42038458-f2`
- `daily-42570317-f5`
- `ms-10-47191_ijmra_v9-i7-44-f4`
- `daily-42709221-f1`
- `daily-42325558-f1`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> These findings suggest that PbCBL2 may play a crucial role in the response of pear to high-temperature stress [ ].
> <sub>来源：`daily-42654832-f1`</sub>


### H3：BPC1（剂量—效应）

**假说**：BPC1 已有 45 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- （未识别到明显缺口）

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | BPC1 的敲除/敲低、过表达或诱导型表达（目标表型/过程相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 BPC1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：56 条证据 / 45 篇独立论文（置信度：高）
- `daily-42211481-f4`
- `daily-42514591-f3`
- `daily-42473339-f3`
- `ms-10-1038_s41598-026-75301-w-f2`
- `cr-j-molp-2020-06-010-f7`
- `daily-42643750-f7`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> We found that the expression of BASIC PENTACYSTEINE 1 (BPC1), BPC2, BPC4, BPC6, and WRKY33 is significantly higher in MMCs, EMs, and GMCs (Figure 3B).
> <sub>来源：`cr-j-molp-2020-06-010-f1`</sub>


### H4：EgMADS3（剂量—效应）

**假说**：EgMADS3 已有 44 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | EgMADS3 的敲除/敲低、过表达或诱导型表达（目标表型/过程相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 EgMADS3 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：46 条证据 / 44 篇独立论文（置信度：高）
- `daily-42410972-f3`
- `daily-42318110-f7`
- `daily-42717293-f3`
- `daily-41261851-f2`
- `ref-ijms25147668-f3`
- `daily-42453109-f1`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> Collectively, these results demonstrate that EgMADS3 functions as a strong positive regulator of flowering and plays a critical role in floral organ identity and developmental patterning in A.
> <sub>来源：`daily-42304209-f1`</sub>


### H5：McNADPME1 → integrates stressresponsive signaling（扰动归一）

**假说**：McNADPME1 在本主题内已有遗传扰动证据，但扰动结果尚未被同一读出体系归一，因此它对 integrates stressresponsive signaling 的作用方向仍是空白。判别性检验：用等位基因系列在同一背景下定量 integrates stressresponsive signaling。

**为什么值得做（证据缺口）**

- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | McNADPME1 的敲除/敲低、过表达或诱导型表达（integrates stressresponsive signaling相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 等位基因强度与 integrates stressresponsive signaling 的变化呈单调关系，方向在所有等位系中一致 |
| 若假说为假 | 不同等位系方向相反，或效应量随背景随机波动 |

**证据基础**：40 条证据 / 36 篇独立论文（置信度：高）
- `daily-42489111-f3`
- `daily-42323598-f4`
- `daily-42654866-f2`
- `daily-42514584-f3`
- `daily-42432464-f7`
- `ms-10-15302_j-fase-2027718-f1`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> Our results suggest that McNADPME1 integrates stressresponsive signaling networks involving stomatal CO 2 sensing and secondary metabolism, whereas AtNADPME2 overexpression primarily amplifies basal metabolic flux without activating these protective mechanisms.
> <sub>来源：`daily-42250270-f4`</sub>


### H6：GauERF105（剂量—效应）

**假说**：GauERF105 已有 28 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同遗传背景、同生育期的突变体与野生型材料（>=2 个独立株系） |
| 操纵或比较变量 | GauERF105 的敲除/敲低、过表达或诱导型表达（目标表型/过程相关发育表型） |
| 对照 | 野生型 + 空载体/非靶向 sgRNA 转化体，同批播种 |
| 读出 | 分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 GauERF105 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：30 条证据 / 28 篇独立论文（置信度：高）
- `daily-42630604-f3`
- `daily-42075434-f5`
- `ms-10-1186_s13765-026-01102-4-f3`
- `ms-10-3389_fpls-2026-1925055-f2`
- `daily-42199832-f2`
- `daily-42280737-f2`

**领域特异性**：领域特异读出：分生组织/器官原基大小与细胞分裂面、原位杂交定位、花期与叶序

**原始断言（摘自证据页，供核对）**
> In another study, overexpression of GauERF105 from Gossypium australe in Arabidopsis confirmed that it plays a pivotal role in conferring resistance against Verticillium dahliae infection (Wang YQ et al., 2023).
> <sub>来源：`daily-42494633-f5`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-04；生成器版本 2026-11-02-evidence-grounded*
