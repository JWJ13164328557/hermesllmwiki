---
title: "Hypotheses: Epigenetics & Gene Regulation"
title_zh: "表观遗传与基因调控：可证伪假说"
type: hypothesis
topic: "epigenetics-gene-regulation"
theme_basis: "tag"
total_evidence: 2068
total_papers: 316
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-04
---

# 💡 Epigenetics & Gene Regulation — 可证伪假说（6 条）

> 生成口径：主题内 2068 条证据 / 316 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Epigenetics & Gene Regulation |
| 证据条目 | 2068 |
| 独立论文 | 316 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：FaMYB5 → lycopene biosynthesis（分歧裁决）

**假说**：FaMYB5 对 lycopene biosynthesis 的效应在不同研究中方向相反。判别性检验：把各研究的物种、组织与处理条件对齐后重做操纵实验，看方向是否由这些条件系统决定。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 在统一遗传背景与同一读出下，FaMYB5 的效应方向由组织或处理条件稳定预测 |
| 若假说为假 | 条件对齐后方向差异消失，说明原分歧来自体系差异或统计噪声 |

**证据基础**：230 条证据 / 110 篇独立论文（置信度：高）
- `daily-42665810-f3`
- `cmnac25-targets-cmmyb6-to-positively-regulate-f1`
- `a-transcriptional-cascade-mediated-by-two-f4`
- `daily-42665810-f6`
- `cmnac25-targets-cmmyb6-to-positively-regulate-f2`
- `daily-42432473-f6`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> A recent study showed that the AP2aDWARFBZR1 module positively regulates lycopene biosynthesis (Sang et al., 2022); however, DWARF and BZR1, which are both downstream targets of AP2a, act as positive regulators of fruit softening (Sang et al., 2022;
> <sub>来源：`a-transcriptional-cascade-mediated-by-two-f4`</sub>


### H2：C4H（剂量—效应）

**假说**：C4H 已有 36 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞
- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 C4H 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：46 条证据 / 36 篇独立论文（置信度：高）
- `ms-10-3390_plants15121856-f1`
- `daily-42218383-f4`
- `transcriptomic-proteomic-and-metabolic-profiles-of-f5`
- `ref-tpj-15725-f5`
- `elucidation-of-the-regulatory-network-of-f1`
- `ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f4`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> Based on the xanthone biosynthetic pathway diagram and an analysis of the key enzyme genes and intermediate metabolites, we found that the PAL, C4H and 4CL enzyme gene were highly expressed in fruits tissues.
> <sub>来源：`daily-41398646-f1`</sub>


### H3：SERAT2（剂量—效应）

**假说**：SERAT2 已有 29 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 SERAT2 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：39 条证据 / 29 篇独立论文（置信度：高）
- `daily-42312081-f1`
- `daily-42310543-f5`
- `daily-42218383-f5`
- `daily-42422802-f6`
- `daily-42246676-f1`
- `ms-10-1038_s10038-026-01511-9-f2`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> However, SERAT2;2 plays a central role, while SERAT1;1 and SERAT2;1 provide additional contributions.
> <sub>来源：`daily-42288963-f8`</sub>


### H4：NATA1（剂量—效应）

**假说**：NATA1 已有 26 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 NATA1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：29 条证据 / 26 篇独立论文（置信度：高）
- `daily-42499394-f2`
- `daily-42485555-f1`
- `daily-42262578-f4`
- `daily-42483815-f5`
- `ms-10-1007_s11357-026-02359-9-f1`
- `ms-10-1007_s11357-026-02359-9-f4`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> In doing so, we identify a regulatory interaction between coronatine and NATA1 ( N -acetyltransferase 1) (; ), a cytosolic enzyme that plays a key role in polyamine metabolism by catalyzing the acetylation of putrescine, thereby regulating polyamine homeostasis.
> <sub>来源：`daily-42262578-f4`</sub>


### H5：MaACA7（剂量—效应）

**假说**：MaACA7 已有 21 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 MaACA7 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：23 条证据 / 21 篇独立论文（置信度：高）
- `daily-40455831-f1`
- `daily-42218383-f1`
- `ms-10-3390_plants15121856-f3`
- `daily-42514580-f3`
- `daily-40455831-f3`
- `ms-10-1007_s12374-026-09525-8-f1`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> For instance, the MaKAN4 protein in the root endodermis can interact with the promoters of autoinhibited Ca 2+ -ATPase 7 ( MaACA7 ) and Alcohol Dehydrogenase 3 ( MaADH3 ) from Musa acuminata and promote their expression, revealing that MaKAN4 plays a critical role in banana disease resistance by regulating the Zn 2+…
> <sub>来源：`daily-42218383-f1`</sub>


### H6：CMT2 → 种子油合成（共同上游排除）

**假说**：CMT2 与种子油合成在本主题的多项研究中被同时报道，但二者目前只是表达层面的共变。判别性检验：阻断 CMT2，看种子油合成是否随之改变，而非二者共受上游驱动。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 阻断 CMT2 后种子油合成发生可测变化，而共同上游因子的活性或丰度未同步改变 |
| 若假说为假 | 阻断 CMT2 后种子油合成不变，或共同上游因子改变时两者同步变化（提示平行而非上下游） |

**证据基础**：16 条证据 / 16 篇独立论文（置信度：高）
- `daily-42075434-f5`
- `daily-42410097-f3`
- `daily-42608546-f4`
- `ms-10-1038_s41477-026-02319-3-f4`
- `ms-10-1186_s42397-026-00265-1-f3`
- `daily-42643740-f1`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> The third type, chromomethylases (CMTs), i.e., CMT2 and CMT3, support CHH and CHG methylation and play a pivotal role in the expression of genes associated with seed oil biosynthesis (Stroud et al.
> <sub>来源：`ms-10-1186_s42397-026-00265-1-f3`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-04；生成器版本 2026-11-02-evidence-grounded*
