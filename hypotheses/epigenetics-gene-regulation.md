---
title: "Hypotheses: Epigenetics & Gene Regulation"
title_zh: "表观遗传与基因调控：可证伪假说"
type: hypothesis
topic: "epigenetics-gene-regulation"
theme_basis: "tag"
total_evidence: 1396
total_papers: 225
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Epigenetics & Gene Regulation — 可证伪假说（6 条）

> 生成口径：主题内 1396 条证据 / 225 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Epigenetics & Gene Regulation |
| 证据条目 | 1396 |
| 独立论文 | 225 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：FaMYB5 → lycopene biosynthesis（分歧裁决）

**假说**：FaMYB5 对 lycopene biosynthesis 的效应在不同研究中方向相反。判别性检验：把各研究的物种、组织与处理条件对齐后重做操纵实验，看方向是否由这些条件系统决定。

**为什么值得做（证据缺口）**

- （未识别到明显缺口）

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 在统一遗传背景与同一读出下，FaMYB5 的效应方向由组织或处理条件稳定预测 |
| 若假说为假 | 条件对齐后方向差异消失，说明原分歧来自体系差异或统计噪声 |

**证据基础**：152 条证据 / 64 篇独立论文（置信度：高）
- `cmnac25-targets-cmmyb6-to-positively-regulate-f1`
- `identification-of-novel-regulators-required-for-early-development-of-vein-patter-f7`
- `a-transcriptional-cascade-mediated-by-two-f4`
- `cmnac25-targets-cmmyb6-to-positively-regulate-f2`
- `uv-b-promotes-flavonoid-biosynthesis-in-ginkgo-f2`
- `multiomics-analysis-reveals-the-chemical-and-f3`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> A recent study showed that the AP2aDWARFBZR1 module positively regulates lycopene biosynthesis (Sang et al., 2022); however, DWARF and BZR1, which are both downstream targets of AP2a, act as positive regulators of fruit softening (Sang et al., 2022;
> <sub>来源：`a-transcriptional-cascade-mediated-by-two-f4`</sub>


### H2：S6E（剂量—效应）

**假说**：S6E 已有 27 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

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
| 若假说为真 | 表型随 S6E 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：37 条证据 / 27 篇独立论文（置信度：高）
- `ms-10-3390_plants15121856-f1`
- `ref-s12864-017-4082-y-f2`
- `transcriptomic-proteomic-and-metabolic-profiles-of-f5`
- `elucidation-of-the-regulatory-network-of-f1`
- `the-combination-of-dna-methylation-and-f3`
- `ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f4`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> In line with the enhancement of Cd in mir408 mutants, we found that the Cd levels in STTM-3p transgenic plants were increased, both in shoots and roots (Figs 4G and S6E).
> <sub>来源：`daily-42228685-f8`</sub>


### H3：EgMADS3（剂量—效应）

**假说**：EgMADS3 已有 18 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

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
| 若假说为真 | 表型随 EgMADS3 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：19 条证据 / 18 篇独立论文（置信度：高）
- `daily-42239855-f2`
- `ms-10-3390_plants15121856-f3`
- `daily-42656797-f5`
- `daily-42514580-f3`
- `daily-42654830-f5`
- `ms-10-3389_fpls-2026-1925055-f2`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> Collectively, these results demonstrate that EgMADS3 functions as a strong positive regulator of flowering and plays a critical role in floral organ identity and developmental patterning in A.
> <sub>来源：`daily-42304209-f1`</sub>


### H4：RHD6（剂量—效应）

**假说**：RHD6 已有 16 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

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
| 若假说为真 | 表型随 RHD6 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：18 条证据 / 16 篇独立论文（置信度：高）
- `ms-10-1007_s00425-026-05043-6-f7`
- `daily-42312081-f1`
- `daily-42310543-f5`
- `ms-10-1038_s10038-026-01511-9-f2`
- `ms-10-1038_s41540-026-00798-w-f4`
- `identification-of-novel-regulators-required-for-early-development-of-vein-patter-f8`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> Our results suggest that RHD6-LIKE genes functioned in the haploid generation (gametophyte) of these early land plants that had a bryophytelike life cycle, where they controlled the formation of cells with a rooting function.
> <sub>来源：`ref-science-1142618-f3`</sub>


### H5：TaMIR396n → grain development（共同上游排除）

**假说**：TaMIR396n 与 grain development 在本主题的多项研究中被同时报道，但二者目前只是表达层面的共变。判别性检验：阻断 TaMIR396n，看 grain development 是否随之改变，而非二者共受上游驱动。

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
| 若假说为真 | 阻断 TaMIR396n 后 grain development 发生可测变化，而共同上游因子的活性或丰度未同步改变 |
| 若假说为假 | 阻断 TaMIR396n 后 grain development 不变，或共同上游因子改变时两者同步变化（提示平行而非上下游） |

**证据基础**：11 条证据 / 10 篇独立论文（置信度：高）
- `daily-42656797-f6`
- `pdf-j-cell-2014-03-039-f2`
- `sel-j-pbi-2017-09-005-f2`
- `ms-10-1007_s11357-026-02359-9-f6`
- `daily-42324803-f7`
- `daily-42328081-f2`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> For instance, target prediction and enrichment analyses suggest that certain haplotypes, such as TaMIR396n, may be associated with metabolic processes relevant to grain development ( ).
> <sub>来源：`daily-42324803-f7`</sub>


### H6：HDA9 → nuclear accumulation（共同上游排除）

**假说**：HDA9 与 nuclear accumulation 在本主题的多项研究中被同时报道，但二者目前只是表达层面的共变。判别性检验：阻断 HDA9，看 nuclear accumulation 是否随之改变，而非二者共受上游驱动。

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
| 若假说为真 | 阻断 HDA9 后 nuclear accumulation 发生可测变化，而共同上游因子的活性或丰度未同步改变 |
| 若假说为假 | 阻断 HDA9 后 nuclear accumulation 不变，或共同上游因子改变时两者同步变化（提示平行而非上下游） |

**证据基础**：10 条证据 / 3 篇独立论文（置信度：中）
- `ref-erv562-f1`
- `ref-eLife-17214-f1`
- `ref-erv562-f3`
- `ref-erv562-f2`
- `ref-erv562-f4`
- `ref-j-molp-2026-03-005-f8`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> In conclusion, our data suggest that HDA9 may be a major histone deacetylase that modulates the expression levels of a large number of abiotic stress-responsive genes and that different plant HDAC genes may have distinct functions in plant stress responses by regulating different sets of stress-responsive genes.
> <sub>来源：`ref-erv562-f1`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
