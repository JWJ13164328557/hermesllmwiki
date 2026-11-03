---
title: "Hypotheses: Epigenetics & Gene Regulation"
title_zh: "表观遗传与基因调控：可证伪假说"
type: hypothesis
topic: "epigenetics-gene-regulation"
theme_basis: "tag"
total_evidence: 777
total_papers: 186
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Epigenetics & Gene Regulation — 可证伪假说（6 条）

> 生成口径：主题内 777 条证据 / 186 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Epigenetics & Gene Regulation |
| 证据条目 | 777 |
| 独立论文 | 186 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：CmNAC25（剂量—效应）

**假说**：CmNAC25 已有 11 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 CmNAC25 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：38 条证据 / 11 篇独立论文（置信度：高）
- `cmnac25-targets-cmmyb6-to-positively-regulate-f1`
- `cmnac25-targets-cmmyb6-to-positively-regulate-f2`
- `uv-b-promotes-flavonoid-biosynthesis-in-ginkgo-f2`
- `integrated-metabolomic-and-transcriptomic-analysis-reveals-f5`
- `daily-42965050-f6`
- `psbzip1-and-psbzip10-induce-anthocyanin-synthesis-f2`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> An MBW complex formed by the CmMYB6-CmbHLH2 protein complex is crucial for activating anthocyanin accumulation in chrysanthemum, we have known that CmNAC25 directly binds to the promoter of CmMYB6 through the above results; furthermore, the results of Y2H and BiFC assays showed that CmNAC25 did not interact with CmM…
> <sub>来源：`cmnac25-targets-cmmyb6-to-positively-regulate-f1`</sub>


### H2：PpbZIP44 → 可溶性糖积累（pear fruits）（方向裁决）

**假说**：PpbZIP44 正向促进可溶性糖积累（pear fruits）。判别性检验：在 Pyrus spp. 中敲低或敲除 PpbZIP44，可溶性糖积累（pear fruits） 应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中可溶性糖积累（pear fruits） 显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后可溶性糖积累（pear fruits） 无方向一致的变化，或变化与 PpbZIP44 的表达量无关 |

**证据基础**：25 条证据 / 7 篇独立论文（置信度：高）
- `the-slgras9slzhd17-transcriptional-cascade-regulates-chlorop-f8`
- `the-slgras9slzhd17-transcriptional-cascade-regulates-chlorop-f2`
- `a-pear-s1-bzip-transcription-factor-ppbzip44-f7`
- `mdbzip44mdcprf2-likemdα-gp2-regulate-starch-and-sugar-metabo-f7`
- `mdbzip44mdcprf2-likemdα-gp2-regulate-starch-and-sugar-metabo-f2`
- `dpdf-10-1038-s41467-017-02782-9-f3`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> PpbZIP44 directly binds to the promoters of PpSDH9, PpADT, PpProDH1, and PpF3H To understand how bZIP44 regulates the expression of the downstream target genes, we performed the promoter analysis for identifying the G-boxes cis-element and the dual luciferase transient expression assays.
> <sub>来源：`a-pear-s1-bzip-transcription-factor-ppbzip44-f7`</sub>


### H3：HDA6 → 非生物胁迫响应（互作必需性）

**假说**：HDA6 与非生物胁迫响应的直接结合/互作已有报道，但"结合是否为功能所必需"未被检验。判别性检验：引入破坏结合界面的点突变，比较蛋白丰度与非生物胁迫响应的变化。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 互作缺陷突变体中非生物胁迫响应不再被改变，而 HDA6 蛋白丰度与野生型相当 |
| 若假说为假 | 互作缺陷突变体仍改变非生物胁迫响应，说明结合非必需或存在旁路 |

**证据基础**：16 条证据 / 6 篇独立论文（置信度：高）
- `ref-eLife-03271-f5`
- `daily-42968200-f5`
- `ref-erq154-f3`
- `ref-pp-107-111674-f1`
- `ref-pp-107-111674-f2`
- `ref-pp-107-111674-f5`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> The histone acetyltransferase IDM1 is required for the DNA demethylase ROS1 to remove DNA methylation in some genomic regions [, ]; histone deacetylase 6 (HDA6) interacts with MET1, which methylates DNA [, ]; alterations in other histone marks (including H3K36me3, H3K27me1, H3K4me3, and H3K27me3) do not have a notab…
> <sub>来源：`daily-42968200-f5`</sub>


### H4：VND6（剂量—效应）

**假说**：VND6 已有 15 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 VND6 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：16 条证据 / 15 篇独立论文（置信度：高）
- `ref-s12864-017-4082-y-f2`
- `the-combination-of-dna-methylation-and-f3`
- `ccnfyb3ccmate35-and-lncrna-ccltcscccs-modules-jointly-f4`
- `ref-gad-1331305-f2`
- `ms-10-1371_journal-pbio-3003993-f1`
- `ref-tpc-006791-f7`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> In this study, we identified VND6 and VND7, which belong to plant-specific transcription factors, NAC-domain proteins that can induce transdifferentiation of various types of cells into metaxylemand protoxylem-like vessel elements, respectively.
> <sub>来源：`ref-gad-1331305-f2`</sub>


### H5：WIND1（剂量—效应）

**假说**：WIND1 已有 11 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞
- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 WIND1 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：15 条证据 / 11 篇独立论文（置信度：高）
- `ref-nph-17594-f2`
- `ms-10-1038_s41467-026-75624-2-f2`
- `ref-genetics-104-033142-f6`
- `ref-s42003-019-0646-5-f3`
- `ref-eLife-17214-f2`
- `ref-j-molp-2026-03-005-f2`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> Finally, consistent with the upregulation of ERF115 and ANAC071 by WIND1, their downstream target genes such as the wound-responsible small peptide PHYTOSULFOKINE 5 (PSK5;
> <sub>来源：`ref-nph-17594-f2`</sub>


### H6：PRC1 → involved in development（共同上游排除）

**假说**：PRC1 与 involved in development 在本主题的多项研究中被同时报道，但二者目前只是表达层面的共变。判别性检验：阻断 PRC1，看 involved in development 是否随之改变，而非二者共受上游驱动。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞
- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同组织、同发育期的染色质图谱 + 转录组，生物学重复 >=2 |
| 操纵或比较变量 | 目标因子扰动（敲除/诱导降解）或修饰酶抑制剂 |
| 对照 | 输入对照（input/IgG）与非靶向对照 sgRNA |
| 读出 | 峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达（至少两项独立读出交叉验证） |
| 若假说为真 | 阻断 PRC1 后 involved in development 发生可测变化，而共同上游因子的活性或丰度未同步改变 |
| 若假说为假 | 阻断 PRC1 后 involved in development 不变，或共同上游因子改变时两者同步变化（提示平行而非上下游） |

**证据基础**：15 条证据 / 13 篇独立论文（置信度：高）
- `ms-10-1007_s00425-026-05043-6-f7`
- `ms-10-1038_s10038-026-01511-9-f2`
- `ms-10-1038_s41540-026-00798-w-f4`
- `ref-science-1142618-f3`
- `daily-42968200-f1`
- `ms-10-3389_fpls-2026-1925055-f3`

**领域特异性**：领域特异读出：峰质量与分布、差异可及性、H3K27me3/H3K4me3 富集、靶基因表达

**原始断言（摘自证据页，供核对）**
> PRC1 plays a central role in maintaining cell identity, primarily by repressing genes involved in development and differentiation.
> <sub>来源：`ms-10-64898_2026-06-03-724934-f5`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
