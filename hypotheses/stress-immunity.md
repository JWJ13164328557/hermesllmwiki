---
title: "Hypotheses: Stress & Immunity"
title_zh: "逆境与免疫：可证伪假说"
type: hypothesis
topic: "stress-immunity"
theme_basis: "tag"
total_evidence: 5647
total_papers: 977
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-04
---

# 💡 Stress & Immunity — 可证伪假说（6 条）

> 生成口径：主题内 5647 条证据 / 977 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Stress & Immunity |
| 证据条目 | 5647 |
| 独立论文 | 977 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：SOS2（剂量—效应）

**假说**：SOS2 已有 253 项独立研究；但其中仅 2 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | SOS2 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 SOS2 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：421 条证据 / 253 篇独立论文（置信度：高）
- `ms-10-1021_acsomega-5c13275-f1`
- `daily-42384783-f1`
- `daily-42410657-f1`
- `daily-42328082-f6`
- `the-flavour-of-grape-colour-anthocyanin-f8`
- `daily-41829754-f5`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> At the plasma membrane, the rice transceptor OsNRT1.1B integrates nitrate availability directly with ABA-mediated stress signaling (Ma et al., 2025b), while the SOS2 kinase selectively phosphorylates AMT1;1 to sustain ammonium uptake under Na+-induced depolarization (Ma et al., 2025a).
> <sub>来源：`ms-10-3389_fpls-2026-1922452-f1`</sub>


### H2：SsSMD1 → expression of hormone-related molecules（方向裁决）

**假说**：SsSMD1 正向促进 expression of hormone-related molecules。判别性检验：在 Arabidopsis thaliana 中敲低或敲除 SsSMD1，expression of hormone-related molecules 应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | SsSMD1 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 expression of hormone-related molecules 显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后 expression of hormone-related molecules 无方向一致的变化，或变化与 SsSMD1 的表达量无关 |

**证据基础**：170 条证据 / 145 篇独立论文（置信度：高）
- `daily-42657124-f1`
- `ms-10-1038_s41598-026-70243-9-f1`
- `ms-10-1038_s41598-026-68193-3-f1`
- `daily-42570317-f5`
- `daily-42502872-f1`
- `daily-42709221-f1`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> Collectively, these findings suggest that upon fungal infection, VDAL specifically induces the expression of hormone-related molecules, reactive oxygen, stress response genes, and immune-related proteins, thereby activating plant defense signaling and enhancing resistance to F.
> <sub>来源：`daily-42226102-f1`</sub>


### H3：OsSTRK1 → re-localization and StPRXIIF degradation（方向裁决）

**假说**：OsSTRK1 正向促进 re-localization and StPRXIIF degradation。判别性检验：在 Zea mays 中敲低或敲除 OsSTRK1，re-localization and StPRXIIF degradation 应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞
- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | OsSTRK1 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 re-localization and StPRXIIF degradation 显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后 re-localization and StPRXIIF degradation 无方向一致的变化，或变化与 OsSTRK1 的表达量无关 |

**证据基础**：122 条证据 / 101 篇独立论文（置信度：高）
- `daily-42278650-f6`
- `daily-41960143-f1`
- `daily-42305607-f4`
- `daily-42312081-f1`
- `daily-42267128-f2`
- `daily-42432464-f7`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> Collectively, these results suggest that BL and StNRL-30 induce re-localization and StPRXIIF degradation, thereby subverting its positive regulatory effects in plant immunity.
> <sub>来源：`daily-42226070-f2`</sub>


### H4：NHX1（剂量—效应）

**假说**：NHX1 已有 82 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | NHX1 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 NHX1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：89 条证据 / 82 篇独立论文（置信度：高）
- `daily-40455831-f1`
- `daily-42500478-f1`
- `daily-42218383-f1`
- `daily-42588820-f1`
- `daily-42432500-f3`
- `daily-42410972-f3`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> The NHX1 gene encodes a vacuolar cation/H+ antiporter that plays a critical role in maintaining ion homeostasis by facilitating the sequestration of toxic cations into the vacuole.
> <sub>来源：`daily-40893112-f6`</sub>


### H5：AtCESA1 → GhPsbO expression during infection（方向裁决）

**假说**：AtCESA1 负向抑制 GhPsbO expression during infection。判别性检验：在 Musa spp. 中敲低或敲除 AtCESA1，GhPsbO expression during infection 应上升；过表达应使其下降。

**为什么值得做（证据缺口）**

- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | AtCESA1 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 GhPsbO expression during infection 显著上升且可被回补，过表达株系下降 |
| 若假说为假 | 遗传操纵后 GhPsbO expression during infection 无方向一致的变化，或变化与 AtCESA1 的表达量无关 |

**证据基础**：78 条证据 / 61 篇独立论文（置信度：高）
- `ms-10-3390_plants15121856-f1`
- `daily-42301775-f2`
- `daily-42218383-f4`
- `daily-42683150-f2`
- `daily-42307249-f4`
- `ref-tpj-15725-f5`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> We found that the transcription factor GhMYB44 represses GhPsbO expression during infection, fine-tuning ROS-mediated immunity to maintain homeostasis.
> <sub>来源：`daily-42319077-f5`</sub>


### H6：MaGELP81 → roles in responses（共同上游排除）

**假说**：MaGELP81 与 roles in responses 在本主题的多项研究中被同时报道，但二者目前只是表达层面的共变。判别性检验：阻断 MaGELP81，看 roles in responses 是否随之改变，而非二者共受上游驱动。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | MaGELP81 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 阻断 MaGELP81 后 roles in responses 发生可测变化，而共同上游因子的活性或丰度未同步改变 |
| 若假说为假 | 阻断 MaGELP81 后 roles in responses 不变，或共同上游因子改变时两者同步变化（提示平行而非上下游） |

**证据基础**：54 条证据 / 49 篇独立论文（置信度：高）
- `daily-42514539-f3`
- `daily-42712577-f2`
- `daily-42298782-f1`
- `daily-42666449-f4`
- `ms-10-1007_s40858-026-00814-8-f1`
- `ms-10-3389_fhort-2026-1923332-f5`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> Conclusion Collectively, this study provides a comprehensive view of the composition and evolutionary features of the banana GELP family, elucidates their potential roles in responses to Foc TR4 stress, and pinpoints MaGELP81 as a key candidate gene.
> <sub>来源：`daily-42436383-f1`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-04；生成器版本 2026-11-02-evidence-grounded*
