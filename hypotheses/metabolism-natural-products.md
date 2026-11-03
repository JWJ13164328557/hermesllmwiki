---
title: "Hypotheses: Metabolism & Natural Products"
title_zh: "代谢与天然产物：可证伪假说"
type: hypothesis
topic: "metabolism-natural-products"
theme_basis: "tag"
total_evidence: 3218
total_papers: 594
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-04
---

# 💡 Metabolism & Natural Products — 可证伪假说（6 条）

> 生成口径：主题内 3218 条证据 / 594 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Metabolism & Natural Products |
| 证据条目 | 3218 |
| 独立论文 | 594 |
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
| 数据/体系 | 同物种、同发育期材料；必要时用异源宿主（酵母/大肠杆菌）表达体系 |
| 操纵或比较变量 | FaMYB5 的敲除/敲低、过表达，或体外酶促反应（底物浓度梯度） |
| 对照 | 野生型 + 空载体；体外反应设热失活酶与无底物对照 |
| 读出 | LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性（至少两项独立读出交叉验证） |
| 若假说为真 | 在统一遗传背景与同一读出下，FaMYB5 的效应方向由组织或处理条件稳定预测 |
| 若假说为假 | 条件对齐后方向差异消失，说明原分歧来自体系差异或统计噪声 |

**证据基础**：670 条证据 / 319 篇独立论文（置信度：高）
- `the-flavour-of-grape-colour-anthocyanin-f8`
- `pdf-j-cell-2014-04-027-f2`
- `daily-41829754-f5`
- `integrated-multi-omic-analysis-reveals-the-cytokinin-f1`
- `daily-42204464-f2`
- `daily-42926806-f4`

**领域特异性**：领域特异读出：LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性

**原始断言（摘自证据页，供核对）**
> A recent study showed that the AP2aDWARFBZR1 module positively regulates lycopene biosynthesis (Sang et al., 2022); however, DWARF and BZR1, which are both downstream targets of AP2a, act as positive regulators of fruit softening (Sang et al., 2022;
> <sub>来源：`a-transcriptional-cascade-mediated-by-two-f4`</sub>


### H2：EfCGT1 → specific accumulation（扰动归一）

**假说**：EfCGT1 在本主题内已有遗传扰动证据，但扰动结果尚未被同一读出体系归一，因此它对 specific accumulation 的作用方向仍是空白。判别性检验：用等位基因系列在同一背景下定量 specific accumulation。

**为什么值得做（证据缺口）**

- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同发育期材料；必要时用异源宿主（酵母/大肠杆菌）表达体系 |
| 操纵或比较变量 | EfCGT1 的敲除/敲低、过表达，或体外酶促反应（底物浓度梯度） |
| 对照 | 野生型 + 空载体；体外反应设热失活酶与无底物对照 |
| 读出 | LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性（至少两项独立读出交叉验证） |
| 若假说为真 | 等位基因强度与 specific accumulation 的变化呈单调关系，方向在所有等位系中一致 |
| 若假说为假 | 不同等位系方向相反，或效应量随背景随机波动 |

**证据基础**：80 条证据 / 66 篇独立论文（置信度：高）
- `daily-42681885-f2`
- `daily-42729755-f5`
- `daily-42298774-f8`
- `ms-10-1007_s44372-026-00867-8-f5`
- `daily-42412762-f5`
- `ms-10-3390_molecules31121995-f2`

**领域特异性**：领域特异读出：LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性

**原始断言（摘自证据页，供核对）**
> These findings suggest that EfZHD17 and EfZHD19 not only individually regulate EfCGT1 activity and thus affect FCG accumulation but also that the formation of the complex enhances this inhibitory effect.
> <sub>来源：`b4-uZ39cWEaJqczzAZtUK3Iww-f7`</sub>


### H3：MvPG11 → GhPsbO expression during infection（方向裁决）

**假说**：MvPG11 负向抑制 GhPsbO expression during infection。判别性检验：在 Musa spp. 中敲低或敲除 MvPG11，GhPsbO expression during infection 应上升；过表达应使其下降。

**为什么值得做（证据缺口）**

- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同发育期材料；必要时用异源宿主（酵母/大肠杆菌）表达体系 |
| 操纵或比较变量 | MvPG11 的敲除/敲低、过表达，或体外酶促反应（底物浓度梯度） |
| 对照 | 野生型 + 空载体；体外反应设热失活酶与无底物对照 |
| 读出 | LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 GhPsbO expression during infection 显著上升且可被回补，过表达株系下降 |
| 若假说为假 | 遗传操纵后 GhPsbO expression during infection 无方向一致的变化，或变化与 MvPG11 的表达量无关 |

**证据基础**：54 条证据 / 43 篇独立论文（置信度：高）
- `daily-42307249-f4`
- `daily-42329589-f1`
- `daily-42499785-f4`
- `salvia-tanshinone-sc-spatial-f2`
- `elucidation-of-the-regulatory-network-of-f1`
- `ms-10-1038_s41929-026-01551-6-f2`

**领域特异性**：领域特异读出：LC-MS/GC-MS 代谢物含量、酶活与动力学参数（Km/kcat）、底物特异性

**原始断言（摘自证据页，供核对）**
> In this study, we found that several PG genes (particularly MvPG11) had higher expression levels in mature pericarps and were likely responsible for the dehiscence of Mv fruits.
> <sub>来源：`chromosome-level-genome-assemblies-of-musa-ornata-f2`</sub>


### H4：转录因子—代谢物连接的直接证据（调控连接）

**假说**：本主题 74 条证据（43 篇）把转录因子与某类代谢物联系起来，但其中只有 1 条给出启动子直接结合或反式激活证据。也就是说，"该 TF 调控该代谢分支"在本库中主要建立在表达相关与突变体表型之上，结合事件本身多为推定。缺失环节是：结合位点是否真实、是否在同一组织与生育期发生、以及结合强度是否足以解释代谢物变化幅度。

**为什么值得做（证据缺口）**

- 74 条证据中仅 1 条报告直接结合或反式激活
- 缺少同一组织内的结合—转录—代谢物时间序列

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种；同遗传背景、同生育期、同组织部位 |
| 操纵或比较变量 | 转录因子的功能缺失与回补（唯一变量），代谢物定量方法保持一致 |
| 读出 | TF 与靶启动子的直接结合、靶基因转录变化、代谢物含量的时间先后 |
| 若假说为真 | ChIP 峰与候选靶基因启动子共定位，EMSA 证实结合，反式激活报告系统给出剂量依赖，且 tf 突变体中靶基因转录先于代谢物变化 |
| 若假说为假 | TF 结合位点突变后代谢物含量不变，或结合事件发生在与代谢变化不同的组织，说明该连接是间接的（经发育或胁迫程序） |

**证据基础**：74 条证据 / 43 篇独立论文（置信度：高）
- `slbel11-regulates-flavonoid-biosynthesis-thus-finetuning-f5`
- `cmnac25-targets-cmmyb6-to-positively-regulate-f1`
- `cmnac25-targets-cmmyb6-to-positively-regulate-f2`
- `multiomics-analysis-reveals-the-chemical-and-f3`
- `daily-42299342-f2`
- `the-aba-induced-nac-transcription-factor-mdnac1-f7`

**领域特异性**：领域特异读出：TF 与靶启动子的直接结合、靶基因转录变化、代谢物含量的时间先后（本条正文命中：代谢物含量）

**原始断言（摘自证据页，供核对）**
> SlBEL11 cannot bind to the promoters of flavonoid biosynthesis genes directly but binds to the SlMYB111 promoter To ascertain the specific target genes regulated by SlBEL11, we employed DNA affinity purification sequencing (DAP)seq, an in vitro DNAbinding assay to globally capture the DNA binding sites of transcript…
> <sub>来源：`slbel11-regulates-flavonoid-biosynthesis-thus-finetuning-f5`</sub>


### H5：代谢物含量变化的通量归因

**假说**：本主题 116 条证据（78 篇）报告了代谢物含量或积累量的变化，但仅 1 条给出同位素标记、通量或周转测量。含量是合成、降解与转运三者叠加的稳态结果，因此"某基因提高某代谢物含量"无法区分是合成增强、降解减少还是外排受阻。这一缺口直接限制了代谢工程的靶点选择。

**为什么值得做（证据缺口）**

- 116 条证据报告含量，1 条报告通量/周转
- 缺少合成—降解—转运的分解测量

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种；同一组织、同一生育期，标记喂养条件一致 |
| 操纵或比较变量 | 稳定同位素喂养（13C/14C）与目标基因操纵（唯一变量） |
| 读出 | 合成通量、降解速率与稳态库大小的分解 |
| 若假说为真 | 标记喂养显示合成通量按预期改变，且降解速率与转运速率不变；通量变化的时间早于稳态含量变化 |
| 若假说为假 | 含量升高但合成通量不变、降解或外排速率下降，说明原靶点并非限速步骤 |

**证据基础**：116 条证据 / 78 篇独立论文（置信度：高）
- `gibberellin-biosynthesis-is-required-for-cppu-induced-f2`
- `accumulation-of-tocopherols-and-transcriptional-regulation-f3`
- `cmnac25-targets-cmmyb6-to-positively-regulate-f1`
- `daily-42654910-f3`
- `daily-42252419-f2`
- `daily-42682625-f7`

**领域特异性**：领域特异读出：合成通量、降解速率与稳态库大小的分解（本条正文命中：代谢物含量）

**原始断言（摘自证据页，供核对）**
> PbRR9-like directly activates the expression of the auxin biosynthesis gene indole-3- pyruvate monooxygenase 4 (PbYUC4) to increase the content of IAA (auxin) while directly inhibiting 9-cis-epoxycarotenoid dioxygenase 6 (PbNCED6) from the abscisic acid (ABA) biosynthesis pathway to reduce the content of ABA; fruit…
> <sub>来源：`gibberellin-biosynthesis-is-required-for-cppu-induced-f2`</sub>


### H6：代谢物的区室分配与转运（区室转运）

**假说**：本主题 6 条证据（4 篇）涉及代谢物的亚细胞区室，但仅 1 条涉及转运蛋白或直接的区室分离测量。多数"在液泡/质体中积累"的判断来自共定位或间接推论，区室间的实际分配比例与转运速率未被测定。

**为什么值得做（证据缺口）**

- 6 条涉及区室，1 条有转运/分离证据
- 缺少区室浓度的直接测量

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种；同一组织，原生质体与完整组织并行 |
| 操纵或比较变量 | 转运蛋白功能缺失（唯一变量）与液泡/质体分离 |
| 读出 | 代谢物在区室间的分配比例与转运速率 |
| 若假说为真 | 非水相分离或同位素示踪给出区室浓度，转运蛋白突变体中分配比例发生可预测的改变 |
| 若假说为假 | 区室标记与代谢物定位不一致，或转运蛋白突变不影响分配，说明原定位判断来自成像伪影或抗体交叉反应 |

**证据基础**：6 条证据 / 4 篇独立论文（置信度：中）
- `red-and-blue-light-promote-tomato-f2`
- `integrated-metabolomic-and-transcriptomic-analysis-reveals-f2`
- `daily-42176120-f4`
- `daily-42176120-f2`
- `daily-42176120-f6`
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
*由 Phase 8 生成于 2026-11-04；生成器版本 2026-11-02-evidence-grounded*
