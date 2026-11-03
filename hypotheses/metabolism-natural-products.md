---
title: "Hypotheses: Metabolism & Natural Products"
title_zh: "代谢与天然产物：可证伪假说"
type: hypothesis
topic: "metabolism-natural-products"
theme_basis: "tag"
total_evidence: 1048
total_papers: 264
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Metabolism & Natural Products — 可证伪假说（6 条）

> 生成口径：主题内 1048 条证据 / 264 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Metabolism & Natural Products |
| 证据条目 | 1048 |
| 独立论文 | 264 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：WZM6 → 黄酮醇合成（方向裁决）

**假说**：WZM6 正向促进黄酮醇合成。判别性检验：在 Brassica napus 中敲低或敲除 WZM6，黄酮醇合成应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- （未识别到明显缺口）

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同发育期材料；必要时用异源宿主（酵母/大肠杆菌）表达体系 |
| 操纵或比较变量 | WZM6 的敲除/敲低、过表达，或体外酶促反应（底物浓度梯度） |
| 对照 | 野生型 + 空载体；体外反应设热失活酶与无底物对照 |
| 读出 | LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中黄酮醇合成显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后黄酮醇合成无方向一致的变化，或变化与 WZM6 的表达量无关 |

**证据基础**：252 条证据 / 136 篇独立论文（置信度：高）
- `the-flavour-of-grape-colour-anthocyanin-f8`
- `ref-s13059-021-02537-2-f5`
- `daily-42926806-f4`
- `daily-42857650-f3`
- `daily-42967137-f2`
- `gibberellin-biosynthesis-is-required-for-cppu-induced-f2`

**领域特异性**：领域特异读出：LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性

**原始断言（摘自证据页，供核对）**
> The significant upregulation of HAK5, a core high-affinity K transporter [33], was higher in WZM6 (log2FC = 4.57) than in ZZ9 (log2FC = 3.18) directly enhances the high affinity K uptake capacity of WZM6, which is the main reason for its higher leaf K content under low K stress.
> <sub>来源：`daily-42204669-f1`</sub>


### H2：Ptr7 → 单木质醇合成（共同上游排除）

**假说**：Ptr7 与单木质醇合成在本主题的多项研究中被同时报道，但二者目前只是表达层面的共变。判别性检验：阻断 Ptr7，看单木质醇合成是否随之改变，而非二者共受上游驱动。

**为什么值得做（证据缺口）**

- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同发育期材料；必要时用异源宿主（酵母/大肠杆菌）表达体系 |
| 操纵或比较变量 | Ptr7 的敲除/敲低、过表达，或体外酶促反应（底物浓度梯度） |
| 对照 | 野生型 + 空载体；体外反应设热失活酶与无底物对照 |
| 读出 | LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性（至少两项独立读出交叉验证） |
| 若假说为真 | 阻断 Ptr7 后单木质醇合成发生可测变化，而共同上游因子的活性或丰度未同步改变 |
| 若假说为假 | 阻断 Ptr7 后单木质醇合成不变，或共同上游因子改变时两者同步变化（提示平行而非上下游） |

**证据基础**：24 条证据 / 20 篇独立论文（置信度：高）
- `ms-10-1038_s41929-026-01551-6-f2`
- `daily-42803725-f3`
- `the-combination-of-dna-methylation-and-f3`
- `daily-42298774-f3`
- `integration-of-metabolomics-and-transcriptomics-reveals-f3`
- `ref-s13059-022-02845-1-f2`

**领域特异性**：领域特异读出：LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性

**原始断言（摘自证据页，供核对）**
> We found that the scUPlcmUP genes of libriform fibers (Ptr7) are heavily enriched with secondary cell wall (SCW) biosynthesis genes, especially those for monolignol biosynthesis (Additional file 1: Fig.
> <sub>来源：`ref-s13059-022-02845-1-f2`</sub>


### H3：SIRT3（剂量—效应）

**假说**：SIRT3 已有 11 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同发育期材料；必要时用异源宿主（酵母/大肠杆菌）表达体系 |
| 操纵或比较变量 | SIRT3 的敲除/敲低、过表达，或体外酶促反应（底物浓度梯度） |
| 对照 | 野生型 + 空载体；体外反应设热失活酶与无底物对照 |
| 读出 | LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 SIRT3 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：13 条证据 / 11 篇独立论文（置信度：高）
- `b3-dUSuUm6U9HU_uM2NcC4AWg-f5`
- `ms-10-3389_fpls-2026-1941259-f5`
- `ms-10-1371_journal-pgen-1012267-f1`
- `ms-10-1038_s41598-026-54968-1-f1`
- `ms-10-1038_s41467-026-74184-9-f6`
- `ms-10-1038_s41467-026-74184-9-f2`

**领域特异性**：领域特异读出：LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性

**原始断言（摘自证据页，供核对）**
> In summary, these findings suggest that Corylin promotes a molecular state consistent with enhanced mitochondrial metabolic capacity, potentially through SIRT3- associated deacetylation of key enzymes.
> <sub>来源：`ms-10-1038_s41467-026-74184-9-f2`</sub>


### H4：转录因子—代谢物连接的直接证据（调控连接）

**假说**：本主题 35 条证据（17 篇）把转录因子与某类代谢物联系起来，但其中只有 0 条给出启动子直接结合或反式激活证据。也就是说，"该 TF 调控该代谢分支"在本库中主要建立在表达相关与突变体表型之上，结合事件本身多为推定。缺失环节是：结合位点是否真实、是否在同一组织与生育期发生、以及结合强度是否足以解释代谢物变化幅度。

**为什么值得做（证据缺口）**

- 35 条证据中仅 0 条报告直接结合或反式激活
- 缺少同一组织内的结合—转录—代谢物时间序列

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种；同遗传背景、同生育期、同组织部位 |
| 操纵或比较变量 | 转录因子的功能缺失与回补（唯一变量），代谢物定量方法保持一致 |
| 读出 | TF 与靶启动子的直接结合、靶基因转录变化、代谢物含量的时间先后 |
| 若假说为真 | ChIP 峰与候选靶基因启动子共定位，EMSA 证实结合，反式激活报告系统给出剂量依赖，且 tf 突变体中靶基因转录先于代谢物变化 |
| 若假说为假 | TF 结合位点突变后代谢物含量不变，或结合事件发生在与代谢变化不同的组织，说明该连接是间接的（经发育或胁迫程序） |

**证据基础**：35 条证据 / 17 篇独立论文（置信度：高）
- `cmnac25-targets-cmmyb6-to-positively-regulate-f1`
- `cmnac25-targets-cmmyb6-to-positively-regulate-f2`
- `mir156b-targeted-vvsbp813-functions-downstream-of-the-f7`
- `rna-sequencing-analysis-reveals-pgbhlh28-as-f9`
- `daily-42958626-f8`
- `daily-42958626-f1`

**领域特异性**：领域特异读出：TF 与靶启动子的直接结合、靶基因转录变化、代谢物含量的时间先后（本条正文命中：代谢物含量）

**原始断言（摘自证据页，供核对）**
> An MBW complex formed by the CmMYB6-CmbHLH2 protein complex is crucial for activating anthocyanin accumulation in chrysanthemum, we have known that CmNAC25 directly binds to the promoter of CmMYB6 through the above results; furthermore, the results of Y2H and BiFC assays showed that CmNAC25 did not interact with CmM…
> <sub>来源：`cmnac25-targets-cmmyb6-to-positively-regulate-f1`</sub>


### H5：代谢物含量变化的通量归因

**假说**：本主题 54 条证据（36 篇）报告了代谢物含量或积累量的变化，但仅 0 条给出同位素标记、通量或周转测量。含量是合成、降解与转运三者叠加的稳态结果，因此"某基因提高某代谢物含量"无法区分是合成增强、降解减少还是外排受阻。这一缺口直接限制了代谢工程的靶点选择。

**为什么值得做（证据缺口）**

- 54 条证据报告含量，0 条报告通量/周转
- 缺少合成—降解—转运的分解测量

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种；同一组织、同一生育期，标记喂养条件一致 |
| 操纵或比较变量 | 稳定同位素喂养（13C/14C）与目标基因操纵（唯一变量） |
| 读出 | 合成通量、降解速率与稳态库大小的分解 |
| 若假说为真 | 标记喂养显示合成通量按预期改变，且降解速率与转运速率不变；通量变化的时间早于稳态含量变化 |
| 若假说为假 | 含量升高但合成通量不变、降解或外排速率下降，说明原靶点并非限速步骤 |

**证据基础**：54 条证据 / 36 篇独立论文（置信度：高）
- `gibberellin-biosynthesis-is-required-for-cppu-induced-f2`
- `accumulation-of-tocopherols-and-transcriptional-regulation-f3`
- `cmnac25-targets-cmmyb6-to-positively-regulate-f1`
- `integrated-metabolomic-and-transcriptomic-analysis-reveals-f5`
- `integrative-analysis-of-metabolome-and-transcriptome-f4`
- `mir156b-targeted-vvsbp813-functions-downstream-of-the-f3`

**领域特异性**：领域特异读出：合成通量、降解速率与稳态库大小的分解（本条正文命中：代谢物含量）

**原始断言（摘自证据页，供核对）**
> PbRR9-like directly activates the expression of the auxin biosynthesis gene indole-3- pyruvate monooxygenase 4 (PbYUC4) to increase the content of IAA (auxin) while directly inhibiting 9-cis-epoxycarotenoid dioxygenase 6 (PbNCED6) from the abscisic acid (ABA) biosynthesis pathway to reduce the content of ABA; fruit…
> <sub>来源：`gibberellin-biosynthesis-is-required-for-cppu-induced-f2`</sub>


### H6：代谢物的区室分配与转运（区室转运）

**假说**：本主题 3 条证据（3 篇）涉及代谢物的亚细胞区室，但仅 0 条涉及转运蛋白或直接的区室分离测量。多数"在液泡/质体中积累"的判断来自共定位或间接推论，区室间的实际分配比例与转运速率未被测定。

**为什么值得做（证据缺口）**

- 3 条涉及区室，0 条有转运/分离证据
- 缺少区室浓度的直接测量

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种；同一组织，原生质体与完整组织并行 |
| 操纵或比较变量 | 转运蛋白功能缺失（唯一变量）与液泡/质体分离 |
| 读出 | 代谢物在区室间的分配比例与转运速率 |
| 若假说为真 | 非水相分离或同位素示踪给出区室浓度，转运蛋白突变体中分配比例发生可预测的改变 |
| 若假说为假 | 区室标记与代谢物定位不一致，或转运蛋白突变不影响分配，说明原定位判断来自成像伪影或抗体交叉反应 |

**证据基础**：3 条证据 / 3 篇独立论文（置信度：中）
- `red-and-blue-light-promote-tomato-f2`
- `integrated-metabolomic-and-transcriptomic-analysis-reveals-f2`
- `transcription-factor-nnmyb5-controls-petal-color-f1`

**领域特异性**：领域特异读出：代谢物在区室间的分配比例与转运速率

**原始断言（摘自证据页，供核对）**
> We show that both lights expedite the progress of skin coloration in tomato fruit by promoting chlorophyll degradation, stimulating carotenoid biosynthesis, acceler ating plastid conversion, and enhancing plant hormone (i.e., abscisic acid and ethylene) biosynthesis.
> <sub>来源：`red-and-blue-light-promote-tomato-f2`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
