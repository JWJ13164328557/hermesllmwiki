---
title: "Hypotheses: Stress & Immunity"
title_zh: "逆境与免疫：可证伪假说"
type: hypothesis
topic: "stress-immunity"
theme_basis: "tag"
total_evidence: 2954
total_papers: 555
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Stress & Immunity — 可证伪假说（6 条）

> 生成口径：主题内 2954 条证据 / 555 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Stress & Immunity |
| 证据条目 | 2954 |
| 独立论文 | 555 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：ICE1 → excessive aba responses（扰动归一）

**假说**：ICE1 在本主题内已有遗传扰动证据，但扰动结果尚未被同一读出体系归一，因此它对 excessive aba responses 的作用方向仍是空白。判别性检验：用等位基因系列在同一背景下定量 excessive aba responses。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | ICE1 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 等位基因强度与 excessive aba responses 的变化呈单调关系，方向在所有等位系中一致 |
| 若假说为假 | 不同等位系方向相反，或效应量随背景随机波动 |

**证据基础**：225 条证据 / 139 篇独立论文（置信度：高）
- `the-flavour-of-grape-colour-anthocyanin-f8`
- `daily-42665810-f3`
- `ms-10-1038_s44383-026-00028-6-f8`
- `the-flavour-of-grape-colour-anthocyanin-f7`
- `ms-10-1186_s43897-026-00236-9-f1`
- `daily-42718974-f2`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> SnRK2 kinases in the ABA pathway, such as OST1, can directly phosphorylate ICE1, enhancing its stability and transcriptional activity, while ICE1 can in turn interact with transcription factors such as ABI5 to suppress excessive ABA responses, forming a negative feedback loop (Ding et al., 2015).
> <sub>来源：`daily-42255298-f5`</sub>


### H2：SsSMD1（剂量—效应）

**假说**：SsSMD1 已有 80 项独立研究；但其中仅 1 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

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
| 若假说为真 | 表型随 SsSMD1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：91 条证据 / 80 篇独立论文（置信度：高）
- `daily-42657124-f1`
- `ms-10-1038_s41598-026-70243-9-f1`
- `ms-10-1038_s41598-026-68193-3-f1`
- `daily-42570317-f5`
- `daily-42709221-f1`
- `daily-42729755-f5`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> These findings suggest that SsSMD1 plays a pivotal role in maintaining cell wall homeostasis, as its disruption leads to compromised structural integrity.
> <sub>来源：`daily-42249639-f2`</sub>


### H3：AtCESA1（剂量—效应）

**假说**：AtCESA1 已有 35 项独立研究；但其中仅 1 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | AtCESA1 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 AtCESA1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：49 条证据 / 35 篇独立论文（置信度：高）
- `ms-10-3390_plants15121856-f1`
- `daily-42307249-f4`
- `ref-tpj-15725-f5`
- `daily-42803725-f3`
- `daily-42216478-f4`
- `ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f4`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> We found that the expression levels of AtCESA1, 2, 3, Figure 5.
> <sub>来源：`banana-manac1-activates-secondary-cell-wall-f5`</sub>


### H4：SlILL6（剂量—效应）

**假说**：SlILL6 已有 39 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | SlILL6 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 SlILL6 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：44 条证据 / 39 篇独立论文（置信度：高）
- `ms-10-1038_s41598-026-56192-3-f5`
- `daily-42312081-f1`
- `daily-42267128-f2`
- `daily-42482987-f7`
- `daily-42433123-f8`
- `ms-10-1038_s41598-026-67892-1-f1`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> Collectively, these findings demonstrate that SlILL6 negatively regulates FW by affecting cell size in tomato fruit, highlighting this gene as a potential target for manipulating fruit size in breeding programs.
> <sub>来源：`daily-42643698-f1`</sub>


### H5：NHX1（剂量—效应）

**假说**：NHX1 已有 30 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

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

**证据基础**：32 条证据 / 30 篇独立论文（置信度：高）
- `daily-42588820-f1`
- `daily-42410972-f3`
- `potato-leaf-heat-scrna-f5`
- `ms-10-56946_jspae-v5i2-871-f2`
- `daily-42688251-f4`
- `daily-42666449-f7`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> The NHX1 gene encodes a vacuolar cation/H+ antiporter that plays a critical role in maintaining ion homeostasis by facilitating the sequestration of toxic cations into the vacuole.
> <sub>来源：`daily-40893112-f6`</sub>


### H6：GmRmd1（剂量—效应）

**假说**：GmRmd1 已有 13 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期材料；标准化接种/胁迫处理（>=3 生物学重复） |
| 操纵或比较变量 | GmRmd1 的敲除/敲低、过表达，或效应子/无毒基因组合 |
| 对照 | 野生型 + 空载体；mock 接种与未胁迫对照 |
| 读出 | 病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 GmRmd1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：27 条证据 / 13 篇独立论文（置信度：高）
- `daily-42514610-f2`
- `ms-10-1038_s41598-026-56477-7-f6`
- `daily-42284484-f4`
- `daily-42284484-f3`
- `daily-42197717-f5`
- `ref-ijms20174211-f5`

**领域特异性**：领域特异读出：病情指数/菌量 CFU、活性氧爆发、电解质渗漏、抗性基因表达

**原始断言（摘自证据页，供核对）**
> We found that there are rich PMD resistance resources around the world and that GmRmd1 genotypes are generally clustered into four groups, with groups 1 and 4 having intact GmRmd1 loci (Figure ).
> <sub>来源：`daily-42665973-f5`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
