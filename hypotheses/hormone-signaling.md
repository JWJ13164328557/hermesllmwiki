---
title: "Hypotheses: Hormone Signalling"
title_zh: "激素与信号转导：可证伪假说"
type: hypothesis
topic: "hormone-signaling"
theme_basis: "tag"
total_evidence: 1320
total_papers: 223
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Hormone Signalling — 可证伪假说（6 条）

> 生成口径：主题内 1320 条证据 / 223 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Hormone Signalling |
| 证据条目 | 1320 |
| 独立论文 | 223 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：PUB22 → expression of some ABI5 target genes（方向裁决）

**假说**：PUB22 正向促进 expression of some ABI5 target genes。判别性检验：在 Solanum lycopersicum 中敲低或敲除 PUB22，expression of some ABI5 target genes 应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- （未识别到明显缺口）

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期突变体与野生型；外源激素处理梯度 |
| 操纵或比较变量 | PUB22 的敲除/敲低、过表达，或受体/激酶活性突变体 |
| 对照 | 野生型 + 空载体；溶剂 mock 处理 |
| 读出 | 激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 expression of some ABI5 target genes 显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后 expression of some ABI5 target genes 无方向一致的变化，或变化与 PUB22 的表达量无关 |

**证据基础**：207 条证据 / 113 篇独立论文（置信度：高）
- `integrated-multi-omic-analysis-reveals-the-cytokinin-f1`
- `gibberellin-biosynthesis-is-required-for-cppu-induced-f2`
- `daily-42245099-f7`
- `ms-10-3389_fpls-2026-1830107-f3`
- `ref-pnas-0709559105-f3`
- `daily-42510539-f5`

**领域特异性**：领域特异读出：激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（本条正文命中：敲除）

**原始断言（摘自证据页，供核对）**
> Here, we found that expression of the JA-responsive genes ARG2 and TD2 was decreased in pub22 mutants upon exposure to herbivores and in response to exogenous JA but increased by deletion of JAZ4, which was degraded by PUB22 (Figures 1G, 1H, 5D, and 5E and Supplemental Figures 20B and 20C).
> <sub>来源：`the-myc2pub22jaz4-module-plays-a-crucial-f8`</sub>


### H2：PbCBL2（剂量—效应）

**假说**：PbCBL2 已有 25 项独立研究；但其中仅 0 条给出不同表达/活性水平的梯度或剂量—响应参数，效应量随水平变化的定量关系无法从现有文献取得（受检索覆盖限制，需系统检索复核）。判别性检验：构建梯度表达系并做定量表型曲线。

**为什么值得做（证据缺口）**

- 现有证据以表达/关联为主，缺少遗传操纵的因果证据
- 缺少蛋白—DNA 或蛋白—蛋白互作证据，调控是直接还是间接未知
- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期突变体与野生型；外源激素处理梯度 |
| 操纵或比较变量 | PbCBL2 的敲除/敲低、过表达，或受体/激酶活性突变体 |
| 对照 | 野生型 + 空载体；溶剂 mock 处理 |
| 读出 | 激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（至少两项独立读出交叉验证） |
| 若假说为真 | 表型随 PbCBL2 表达或活性单调变化，半数效应点可在独立实验室复现 |
| 若假说为假 | 表型与表达量无单调关系（阈值型或非单调），提示存在缓冲或旁路 |

**证据基础**：26 条证据 / 25 篇独立论文（置信度：高）
- `daily-42535028-f3`
- `ms-10-1038_s41598-026-57333-4-f1`
- `daily-42728787-f1`
- `ms-10-1038_s41598-026-52788-x-f1`
- `cotton-fiber-development-molecular-regulation-f5`
- `ms-10-4238_8n3t4d48-f2`

**领域特异性**：领域特异读出：激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（本条正文命中：剂量）

**原始断言（摘自证据页，供核对）**
> These findings suggest that PbCBL2 may play a crucial role in the response of pear to high-temperature stress [ ].
> <sub>来源：`daily-42654832-f1`</sub>


### H3：GmPHD3（必要性检验）

**假说**：GmPHD3 已有 1 条遗传扰动证据，但读出体系不一致，方向与必要性仍未确定。判别性检验：获得功能缺失等位基因，做表型、回补与组织特异性验证。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期突变体与野生型；外源激素处理梯度 |
| 操纵或比较变量 | GmPHD3 的敲除/敲低、过表达，或受体/激酶活性突变体 |
| 对照 | 野生型 + 空载体；溶剂 mock 处理 |
| 读出 | 激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（至少两项独立读出交叉验证） |
| 若假说为真 | 功能缺失等位基因产生稳定、可回补的表型缺陷 |
| 若假说为假 | 功能缺失无表型，或表型不可回补（提示脱靶或冗余基因补偿） |

**证据基础**：16 条证据 / 7 篇独立论文（置信度：高）
- `daily-42588879-f5`
- `daily-42490842-f8`
- `daily-42490842-f7`
- `daily-42588879-f4`
- `daily-42477532-f2`
- `daily-42477532-f3`

**领域特异性**：领域特异读出：激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50

**原始断言（摘自证据页，供核对）**
> Our previous studies preliminarily identified a HTH-responsive transcription factor, GmPHD3, which interacts with the key HTH stress regulator GmSBH1 and exhibits distinct expression patterns in soybean cultivars with different HTH tolerance, implying its potential regulatory function in the soybean HTH stress respo…
> <sub>来源：`daily-42588879-f5`</sub>


### H4：受体—配体结合的定量证据（受体结合）

**假说**：本主题 33 条证据（25 篇）提到受体，但仅 1 条报告结合常数或体外结合实验。"受体感知该激素"因此多来自遗传学推断（受体突变体不响应），而非结合化学。缺少 Kd 与结合化学计量，就无法判断受体亚型的配体偏好，也无法解释跨物种剂量阈值差异。

**为什么值得做（证据缺口）**

- 33 条提到受体，1 条有结合实验
- 缺少 Kd 与 EC50 的对应关系

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 体外重组受体蛋白与合成配体；另设体内报告系统 |
| 操纵或比较变量 | 配体类似物与受体结合位点突变（唯一变量） |
| 读出 | 解离常数、结合化学计量与下游响应 EC50 的对应关系 |
| 若假说为真 | 重组受体的 Kd 与体内响应 EC50 量级相容；结合位点突变体丧失结合且体内响应右移 |
| 若假说为假 | 受体突变体表型来自通路组分的间接效应，重组受体无特异结合，说明原受体的配体归属被误判 |

**证据基础**：33 条证据 / 25 篇独立论文（置信度：高）
- `ref-mcz160-f4`
- `daily-42423212-f4`
- `ref-tpc-110-073924-f1`
- `daily-42433895-f6`
- `ref-j-pbi-2010-08-001-f1`
- `far-red-light-suppresses-glucosinolate-profiles-of-f2`

**领域特异性**：领域特异读出：解离常数、结合化学计量与下游响应 EC50 的对应关系（本条正文命中：配体、剂量、突变体）

**原始断言（摘自证据页，供核对）**
> Briefly, ABA binds to intercellular Pyrabactin Resistance/ Regulatory Component of ABA Receptor (PYR/RCAR) receptors to inhibit the PP2C.A type protein phosphatases, which leads to release of SNF1-Related Protein Kinase 2 (SnRK2) family members; these activate ion channels, transcription factors and other targets (H…
> <sub>来源：`ref-mcz160-f4`</sub>


### H5：外源激素处理的定量剂量—响应（剂量定量）

**假说**：本主题 18 条证据（13 篇）涉及外源激素处理，但仅 0 条给出剂量梯度或EC50。单浓度处理只能判断"有响应"，无法区分亲和力差异、受体冗余与组织阈值差异，也无法在不同实验室之间比较敏感度。

**为什么值得做（证据缺口）**

- 18 条外源处理，0 条有剂量梯度
- 缺少统一施加方式与取样时间

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种 + 一个独立物种；同一施加方式与取样时间 |
| 操纵或比较变量 | 外源激素浓度梯度（≥5 个剂量，覆盖生理与超生理范围） |
| 读出 | 剂量—响应曲线、EC50 与 Hill 系数 |
| 若假说为真 | ≥5 个剂量的响应曲线可拟合，EC50 在独立批次间可复现，受体突变体中曲线右移 |
| 若假说为假 | 响应在测试浓度范围内始终饱和或始终无响应，说明所选浓度落在非生理区间，原结论不能外推到体内 |

**证据基础**：18 条证据 / 13 篇独立论文（置信度：高）
- `daily-42967137-f7`
- `daily-42422804-f1`
- `the-myc2pub22jaz4-module-plays-a-crucial-f8`
- `far-red-light-suppresses-glucosinolate-profiles-of-f3`
- `dpdf-10-3390-ijms26094411-f6`
- `daily-42433895-f3`

**领域特异性**：领域特异读出：剂量—响应曲线、EC50 与 Hill 系数（本条正文命中：剂量、突变体）

**原始断言（摘自证据页，供核对）**
> The tiny-plant phenotype of the oeNtMYB1 narcissus bulb and Arabidopsis partially recovered after 4 weeks of growth (; ), indicating that overexpression of NtMYB1 reduced the GA 1 level, resulting in a mini-bulb, GA-deficient like dwarfism plant phenotype, which can be partially rescued by exogenous GA 3 application.
> <sub>来源：`daily-42967137-f7`</sub>


### H6：信号蛋白的降解动力学（蛋白周转）

**假说**：本主题 36 条证据（23 篇）涉及泛素化或蛋白酶体降解，但仅 0 条测量了半衰期或降解速率。"降解介导的信号关闭"因此缺少时间常数，无法与转录层面的变化区分先后。

**为什么值得做（证据缺口）**

- 36 条涉及降解，0 条有半衰期测量
- 缺少降解速率与响应动力学的时间对齐

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种；同一组织，蛋白合成抑制剂处理的时间序列 |
| 操纵或比较变量 | 降解信号突变（唯一变量）与蛋白酶体抑制剂对照 |
| 读出 | 蛋白半衰期、泛素化修饰状态与降解速率常数 |
| 若假说为真 | CHX 追踪给出可复现的半衰期；降解信号突变体半衰期显著延长，且下游响应持续时间相应延长 |
| 若假说为假 | 半衰期不受降解信号突变影响，说明该蛋白的丰度主要由转录而非降解决定 |

**证据基础**：36 条证据 / 23 篇独立论文（置信度：高）
- `ms-10-1186_s12870-026-08649-w-f3`
- `daily-42433895-f4`
- `red-and-blue-light-promote-tomato-f2`
- `daily-42197717-f1`
- `daily-42433895-f7`
- `daily-42433895-f1`

**领域特异性**：领域特异读出：蛋白半衰期、泛素化修饰状态与降解速率常数（本条正文命中：突变体）

**原始断言（摘自证据页，供核对）**
> Generally, the initial step in PHY signal transduction involves PHYA perceiving FR light or PHYB-PHYE perceiving red light, leading to conforma tional changes between Pr and Pfr, upon photoactivation, phytochromes translocate from the cytoplasm to the nucleus [23], where they interact with PIFs, triggering the phosp…
> <sub>来源：`ms-10-1186_s12870-026-08649-w-f3`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
