---
title: "Hypotheses: Single-Cell & Spatial Omics"
title_zh: "单细胞与空间组学：可证伪假说"
type: hypothesis
topic: "single-cell-spatial-omics"
theme_basis: "tag"
total_evidence: 222
total_papers: 120
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Single-Cell & Spatial Omics — 可证伪假说（6 条）

> 生成口径：主题内 222 条证据 / 120 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Single-Cell & Spatial Omics |
| 证据条目 | 222 |
| 独立论文 | 120 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：组织解离方式（原生质体 vs 细胞核）（解离偏好）

**假说**：本主题 13 条证据涉及组织解离，其中原生质体法 4 条、细胞核法 11 条，而在同一份组织内并列比较两者的仅 2 条。因此"原生质体法报告的细胞类型比例能否在细胞核法数据中重现"在本库中没有对照证据；解离偏好与真实的生物学差异目前不可分离。判别性检验：同一样本分半，分别建库，比较类型比例与标记基因表达的一致性。

**为什么值得做（证据缺口）**

- 原生质体法 4 条、细胞核法 11 条，直接并列比较仅 2 条
- 缺少同一样本分半的设计，解离偏好与组织真实构成无法区分

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同一组织的同一样本分半，分别做原生质体与细胞核建库 |
| 操纵或比较变量 | 解离方式（唯一变量）：原生质体酶解 vs 细胞核提取；建库与聚类流程保持一致 |
| 读出 | 类型比例偏差、标记基因表达相关性、类型级召回率 |
| 若假说为真 | 两种方式给出的类型比例偏差落在预注册容差内（例如每类 ±10 个百分点），且标记基因表达高度相关 |
| 若假说为假 | 某一类细胞在原生质体数据中系统性富集或缺失，且偏差随酶解时间或渗透压条件变化，说明是解离偏好而非生物学差异 |

**证据基础**：13 条证据 / 10 篇独立论文（置信度：高）
- `ref-s41592-025-02900-2-f2`
- `differential-accessibility-regulates-cell-type-expression`
- `ref-erae107-f3`
- `nuclei-avoid-protoplast-bias`
- `snATAC-seq-resolves-root-cell-types`
- `cr-annurev-arplant-0817-f4`

**领域特异性**：领域特异读出：类型比例偏差、标记基因表达相关性、类型级召回率（本条正文命中：细胞类型比例、标记基因、解离偏好）

**原始断言（摘自证据页，供核对）**
> The snRNA-seq data from intact leaves exhibited slight upregulation of wound-response genes, part of the protoplasting-induced gene set, suggesting that nuclear isolation during snRNA-seq preparation can also elicit a mild protoplasting response (that is, part of the protoplasting-affecting genes;
> <sub>来源：`ref-s41592-025-02900-2-f2`</sub>


### H2：细胞类型的空间定位（空间核实）

**假说**：本主题 11 条证据（9 篇）涉及空间转录组或原位杂交，其中 8 条同时描述单细胞数据与空间数据。本库中未见报道在两个独立空间数据集上比较同一类型空间分布的条目（受检索覆盖限制），因此"scRNA-seq 定义的类型在组织中占据可复现位置"这一前提在本库中仍属单向支持。判别性检验：在两个独立空间数据集上用同一标记集重注释，比较类型—位置对应关系。

**为什么值得做（证据缺口）**

- 空间证据仅来自 9 篇论文，跨数据集比较为 0 条
- 缺少统一的类型—位置映射标准，平台间分辨率差异未评估

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同一组织的 >=2 个独立空间转录组数据集（尽可能含两个平台） |
| 操纵或比较变量 | 空间平台与样本来源（唯一变量）；重注释使用同一标记集 |
| 读出 | 类型—位置对应率、空间邻域富集、跨数据集一致性 |
| 若假说为真 | 关键类型在两个独立空间数据集中的分布（层、区、邻域富集）一致，且与标记基因表达位置吻合 |
| 若假说为假 | 同一类型在不同数据集定位到不同区域，或某类型在空间数据中缺乏对应信号，说明注释粒度或取样存在偏差 |

**证据基础**：11 条证据 / 9 篇独立论文（置信度：高）
- `ref-science-aaa6090-f3`
- `ref-j-molp-2023-03-005-f4`
- `ref-science-aaa6090-f1`
- `arabidopsis-root-organ-scale-atlas`
- `seurat-v3-spatial-imputation`
- `ref-nature04269-f1`

**领域特异性**：领域特异读出：类型—位置对应率、空间邻域富集、跨数据集一致性（本条正文命中：标记基因、空间定位、单细胞）

**原始断言（摘自证据页，供核对）**
> Here, we report multiplexed error-robust FISH (MERFISH), a highly multiplexed smFISH imaging method that substantially increases the number of RNA species that can be simultaneously imaged in single cells by using combinatorial labeling and sequential imaging with error-robust encoding schemes.
> <sub>来源：`ref-science-aaa6090-f3`</sub>


### H3：细胞状态转变轨迹（轨迹稳健性）

**假说**：本主题 13 条证据（11 篇）做过轨迹或伪时间推断，涉及 伪时间（未指明实现）、PAGA、最优传输，但本库中没有一条在同一份数据上比较过两种以上实现的分支拓扑（受检索覆盖限制）。"发育顺序与分支点"因此只是单一实现的产物，其对实现选择的敏感性无法判定。判别性检验：固定预处理，换用三种以上推断实现，比较分支数与关键基因排序。

**为什么值得做（证据缺口）**

- 轨迹证据 13 条、实现 3 种，同一数据上的对照为 0 条
- 伪时间顺序缺少独立时间序列数据的外部校准

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同一份预处理后的表达矩阵（同一基因过滤与归一化） |
| 操纵或比较变量 | 轨迹推断实现（唯一变量）：>=3 种（如 Monocle / Slingshot / PAGA） |
| 读出 | 分支数、分支点位置、关键基因沿伪时间的顺序一致性 |
| 若假说为真 | 各实现给出的分支数一致，分支点上调基因的重叠显著高于随机，关键基因沿伪时间的顺序相关高于预注册阈值 |
| 若假说为假 | 分支数或分支位置随实现改变，说明原结论依赖算法而非数据 |

**证据基础**：13 条证据 / 11 篇独立论文（置信度：高）
- `ms-10-1371_journal-pgen-1012300-f1`
- `ms-10-3389_fcell-2026-1764812-f4`
- `endodermis-800-dynamic-genes`
- `ref-j-molp-2021-05-028-f1`
- `ref-journal-pcbi-1009466-f4`
- `pseudotime-tf-motif-enrichment`

**领域特异性**：领域特异读出：分支数、分支点位置、关键基因沿伪时间的顺序一致性

**原始断言（摘自证据页，供核对）**
> Through reconstructing the differentiation process of the HF epidermal cell lineage, we found that HS and IRS are predominantly located in the later stages of the differentiation trajectory, while Mxs are concentrated in the early stages—consistent with previous literature reports (Schweizer et al., 2007).
> <sub>来源：`ms-10-3389_fcell-2026-1764812-f4`</sub>


### H4：细胞类型标记基因的特异性（标记特异性）

**假说**：本主题 16 条证据（16 篇）以标记基因定义细胞类型，其中 1 条明确报告所涉标记基因并非只在单一类型中表达。标记基因在独立数据集与非目标类型中的特异性尚未被系统交叉验证，因此"某类型 = 某标记组合"的等式在本库中只有单侧支持。判别性检验：在独立数据集与原位/空间数据上量化每个标记基因的跨类型泄漏。

**为什么值得做（证据缺口）**

- 1/16 条证据自陈标记基因非特异，其余未报告特异性检验
- 缺少"独立数据集 + 原位"双重验证，特异性只有训练集内证据

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道数据集 + 一个独立数据集（不同实验室或平台） |
| 操纵或比较变量 | 标记基因集（唯一变量）：原报道标记集 vs 交叉验证后收窄的标记集 |
| 读出 | 跨类型表达泄漏率、类型判别 AUC、原位或空间位置吻合度 |
| 若假说为真 | 多数标记基因在非目标类型中的表达低于预注册阈值，类型判别 AUC 在留出数据上保持在原报道水平 |
| 若假说为假 | 相当比例的标记基因存在广泛跨类型表达，类型判别实质上依赖少数高变异基因，则该类型划分需降级或合并 |

**证据基础**：16 条证据 / 16 篇独立论文（置信度：高）
- `daily-42393016-f5`
- `ref-qzae026-f3`
- `dpdf-10-1111-pce-f4`
- `ref-j-xplc-2024-100984-f2`
- `ref-s13059-022-02834-4-f2`
- `ref-science-aav6428-f6`

**领域特异性**：领域特异读出：跨类型表达泄漏率、类型判别 AUC、原位或空间位置吻合度（本条正文命中：标记基因）

**原始断言（摘自证据页，供核对）**
> Here, we show the expression of APL (Os02g0174000), a phloem marker gene (Yan et al., ), and CCR20 (Os08g0441500), which is involved in lignin biosynthesis (Gong et al., ), both of whose expression is localized to the expected cell types.
> <sub>来源：`daily-42393016-f5`</sub>


### H5：数据整合（方法敏感性）

**假说**：在数据整合组内，Harmony、Seurat CCA/RPCA 都被用于支撑本主题结论，但在本知识库 4 条相关证据中，仅 0 条在同一断言内同时比较了两种以上实现；结论对实现选择的敏感性因此在现有文献中无法判定（受检索覆盖限制，需系统检索复核）。判别性检验：固定输入数据与预处理，只替换实现，比较效应量与显著性排名，并报告实现间分歧。

**为什么值得做（证据缺口）**

- 本主题 4 条证据涉及该组工具，其中 0 条做过多实现对照
- 缺少统一数据与预注册指标，无法区分分歧来自数据还是实现

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同一输入数据 + 同一预处理，仅替换待比较的实现 |
| 操纵或比较变量 | 实现（唯一变量）：组内各工具/平台版本 |
| 读出 | 效应量、显著性排名、关键对象方向的一致性 |
| 若假说为真 | 两种实现在留出数据上方向一致，关键对象的排名相关性高于预注册阈值 |
| 若假说为假 | 两种实现的关键结论方向相反，或排名相关性低于阈值，说明原结论依赖实现 |

**证据基础**：4 条证据 / 2 篇独立论文（置信度：低）
- `seurat-v2-cca-pbmc-alignment`
- `harmony-pancreatic-islet-integration`
- `harmony-cross-modality-spatial`
- `harmony-scalability`

**领域特异性**：领域特异读出：效应量、显著性排名、关键对象方向的一致性

**原始断言（摘自证据页，供核对）**
> Harmony integrates scRNA-seq data from five independent pancreatic islet studies (generated with different protocols: inDrop, CEL-Seq2, Smart-seq2, SMARTer, Fluidigm C1) into a unified low-dimensional embedding where cells cluster by cell type rather than by study of origin.
> <sub>来源：`harmony-pancreatic-islet-integration`</sub>


### H6：表皮细胞身份（注释一致性）

**假说**：“表皮”在本主题的 10 篇论文（4 个主要研究物种）中都被独立注释，但各研究使用不同的标记基因集与聚类参数，同一身份是否指向同一细胞群体未知。判别性检验：以其中一套标记集为参照，对另一数据集做标签转移，再用独立标记与空间位置做正交验证。

**为什么值得做（证据缺口）**

- 10 篇论文各自定义 表皮，缺少共享标记集与统一聚类参数
- 同名身份的跨数据集一致性缺少定量评估；10 条证据中仅 0 条涉及标签转移或整合

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 至少两个独立数据集（不同物种或不同平台），同一组织部位 |
| 操纵或比较变量 | 注释方案（参照标记集 vs 目标数据集自有注释），唯一变量 |
| 读出 | 标签转移一致率、独立标记阳性率、空间位置吻合度 |
| 若假说为真 | 标签转移后 表皮 与参照注释高度重合，且被独立标记与空间位置共同支持 |
| 若假说为假 | 标签转移后 表皮 与参照注释大面积错配，说明同名身份实为不同细胞群体 |

**证据基础**：10 条证据 / 10 篇独立论文（置信度：高）
- `ref-j-tplants-2019-10-008-f6`
- `ref-s13059-015-0580-x-f2`
- `daily-42393016-f1`
- `ref-pbi-14097-f6`
- `rice-root-cell-types-10x`
- `ms-10-3389_fcell-2026-1764812-f4`

**领域特异性**：领域特异读出：标签转移一致率、独立标记阳性率、空间位置吻合度（本条正文命中：标签转移、标记基因）

**原始断言（摘自证据页，供核对）**
> However, current methods do allow the capture and identification of QC cells [9,10], highlighting the sensitivity of scRNA-seq in resolving distinct cell states whose differences might be mild across a cell-type file but that are essential to steer the incremental transition of stem cells (e.g., epidermis initials)…
> <sub>来源：`ref-j-tplants-2019-10-008-f6`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
