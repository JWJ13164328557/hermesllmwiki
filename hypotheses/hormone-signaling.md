---
title: "Hypotheses: Hormone Signalling"
title_zh: "激素与信号转导：可证伪假说"
type: hypothesis
topic: "hormone-signaling"
theme_basis: "tag"
total_evidence: 655
total_papers: 171
total_hypotheses: 6
specificity_domain: 6
specificity_generic: 0
auto_generated: true
generator: "batch_hypotheses.py (evidence-grounded, 2026-11-02)"
updated: 2026-11-03
---

# 💡 Hormone Signalling — 可证伪假说（6 条）

> 生成口径：主题内 655 条证据 / 171 篇独立论文（主题归属依据：证据标签）。
> 每条假说只在"≥3 条证据且 ≥2 篇独立论文"时生成，并附证据 ID 与证伪条件。
> 本页是**机器生成的候选清单**，不是经同行评议的结论；引用前须回原文核对。

## 主题覆盖概览

| 项目 | 值 |
|---|---|
| 主题 | Hormone Signalling |
| 证据条目 | 655 |
| 独立论文 | 171 |
| 生成假说 | 6 |
| 其中主题专用方案 | 6 |
| 其中缺省回退方案（需改写） | 0 |
| 主题归属依据 | 证据标签 |

### H1：BIN2 → proper radial expansion（方向裁决）

**假说**：BIN2 正向促进 proper radial expansion。判别性检验：在 Arabidopsis thaliana 中敲低或敲除 BIN2，proper radial expansion 应下降；恢复表达应使其回升。

**为什么值得做（证据缺口）**

- 方法学证据与生物学结论混在一起，需分离验证

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期突变体与野生型；外源激素处理梯度 |
| 操纵或比较变量 | BIN2 的敲除/敲低、过表达，或受体/激酶活性突变体 |
| 对照 | 野生型 + 空载体；溶剂 mock 处理 |
| 读出 | 激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（至少两项独立读出交叉验证） |
| 若假说为真 | 敲低/敲除株系中 proper radial expansion 显著下降且可被回补，过表达株系上升 |
| 若假说为假 | 遗传操纵后 proper radial expansion 无方向一致的变化，或变化与 BIN2 的表达量无关 |

**证据基础**：204 条证据 / 126 篇独立论文（置信度：高）
- `ms-10-67693_bjcr-3jqlrcre-f7`
- `ms-10-1007_s44372-026-00844-1-f7`
- `gibberellin-biosynthesis-is-required-for-cppu-induced-f2`
- `ms-10-3389_fpls-2026-1830107-f3`
- `ref-pnas-0709559105-f3`
- `ms-10-3389_fpls-2026-1905836-f3`

**领域特异性**：领域特异读出：激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（本条正文命中：敲除）

**原始断言（摘自证据页，供核对）**
> Simultaneously, kinases of the shaggylike kinase family such as BRASSINOSTEROID-INSENSITIVE 2 (BIN2, also known as ASK7), which are connected to brassinosteroid (BR) signaling, also target and downregulate SPCH protein (Gudesblat et al., 2012).
> <sub>来源：`ref-jcs-228551-f2`</sub>


### H2：HDA19（必要性检验）

**假说**：HDA19 已有 2 条遗传扰动证据，但读出体系不一致，方向与必要性仍未确定。HDA19 属组蛋白去乙酰化酶；判别性检验：构建催化死（HDA 结构域）突变体，比较蛋白水平与靶位点 H3K9ac/H4K16ac 变化。

**为什么值得做（证据缺口）**

- 缺少细胞类型/空间分辨率，无法判定效应发生在哪类细胞

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期突变体与野生型；外源激素处理梯度 |
| 操纵或比较变量 | HDA19 的敲除/敲低、过表达，或受体/激酶活性突变体 |
| 对照 | 野生型 + 空载体；溶剂 mock 处理 |
| 读出 | 激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（至少两项独立读出交叉验证） |
| 若假说为真 | 催化死突变体蛋白稳定但不回补表型，靶位点乙酰化水平不下降 |
| 若假说为假 | 催化/结合缺陷与野生型表现无差异，说明该结构域非必需或存在旁路 |

**证据基础**：12 条证据 / 3 篇独立论文（置信度：中）
- `ref-tpc-104-028514-f2`
- `ref-pp-107-111674-f5`
- `ref-pp-107-111674-f4`
- `ref-pcaa086-f3`
- `ref-pcaa086-f4`
- `ref-tpc-104-028514-f6`

**领域特异性**：领域特异读出：激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（本条正文命中：突变体）

**原始断言（摘自证据页，供核对）**
> Overexpression of HDA19 in 35S:HDA19 plants decreased histone acetylation levels, whereas downregulation of HDA19 in HDA19-RNA interference (RNAi) plants increased histone acetylation levels.
> <sub>来源：`ref-tpc-104-028514-f2`</sub>


### H3：ERF115（必要性检验）

**假说**：ERF115 在两项研究中被提名参与本主题，但本簇证据中未见在统一背景下检验其必要性的操纵实验（受检索覆盖限制，需回溯原文复核）。ERF115 属 AP2/ERF 类转录因子；判别性检验：用 AP2 结构域突变体配合 GCC/DRE 元件报告系统，判定直接转录调控。

**为什么值得做（证据缺口）**

- 仅 2 篇独立论文支撑，复现性未经第三方验证
- 现有证据以表达/关联为主，缺少遗传操纵的因果证据

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 同物种、同生育期突变体与野生型；外源激素处理梯度 |
| 操纵或比较变量 | ERF115 的敲除/敲低、过表达，或受体/激酶活性突变体 |
| 对照 | 野生型 + 空载体；溶剂 mock 处理 |
| 读出 | 激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（至少两项独立读出交叉验证） |
| 若假说为真 | AP2 结构域突变体丧失回补能力 |
| 若假说为假 | 催化/结合缺陷与野生型表现无差异，说明该结构域非必需或存在旁路 |

**证据基础**：11 条证据 / 2 篇独立论文（置信度：低）
- `ref-nplants-2016-165-f2`
- `ref-nplants-2016-165-f4`
- `ref-pnas-2003346117-f3`
- `ref-pnas-2003346117-f2`
- `ref-pnas-2003346117-f6`
- `ref-nplants-2016-165-f1`

**领域特异性**：领域特异读出：激素含量、响应元件驱动报告基因、磷酸化状态、剂量—响应 EC50（本条正文命中：突变体）

**原始断言（摘自证据页，供核对）**
> In conclusion, the observed physical interaction between ERF115 and PAT1 combined with the co-expression of their genes and additive effects of the double mutants and overexpression lines on tissue regeneration, callus formation and target gene expression strongly support the idea that ERF115 and PAT1 cooperate in d…
> <sub>来源：`ref-nplants-2016-165-f2`</sub>


### H4：受体—配体结合的定量证据（受体结合）

**假说**：本主题 13 条证据（12 篇）提到受体，但仅 1 条报告结合常数或体外结合实验。"受体感知该激素"因此多来自遗传学推断（受体突变体不响应），而非结合化学。缺少 Kd 与结合化学计量，就无法判断受体亚型的配体偏好，也无法解释跨物种剂量阈值差异。

**为什么值得做（证据缺口）**

- 13 条提到受体，1 条有结合实验
- 缺少 Kd 与 EC50 的对应关系

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 体外重组受体蛋白与合成配体；另设体内报告系统 |
| 操纵或比较变量 | 配体类似物与受体结合位点突变（唯一变量） |
| 读出 | 解离常数、结合化学计量与下游响应 EC50 的对应关系 |
| 若假说为真 | 重组受体的 Kd 与体内响应 EC50 量级相容；结合位点突变体丧失结合且体内响应右移 |
| 若假说为假 | 受体突变体表型来自通路组分的间接效应，重组受体无特异结合，说明原受体的配体归属被误判 |

**证据基础**：13 条证据 / 12 篇独立论文（置信度：高）
- `ref-tpc-110-073924-f1`
- `ref-nph-13687-f7`
- `ref-j-pbi-2010-08-001-f1`
- `far-red-light-suppresses-glucosinolate-profiles-of-f2`
- `ref-gb-2009-10-2-210-f3`
- `ms-10-47191_ijmra_v9-i7-41-f2`

**领域特异性**：领域特异读出：解离常数、结合化学计量与下游响应 EC50 的对应关系（本条正文命中：配体、剂量、突变体）

**原始断言（摘自证据页，供核对）**
> CLV3 is active as a 13–amino acid arabinosylated peptide that diffuses until it binds to its receptors: the LRR receptor kinase CLV1, the receptor-like kinase CLV2, and the Ser-Thr kinase CORYNE (Rojo et al., 2002;
> <sub>来源：`ref-tpc-110-073924-f1`</sub>


### H5：激素互作的遗传上位性（互作上位性）

**假说**：本主题 218 条证据（124 篇）同时涉及两种以上激素，但仅 2 条做过双突变或上位性分析。"协同/拮抗"在本库中多由平行处理的表型比较得出，两条通路在同一细胞内的先后关系与必要性未被区分。

**为什么值得做（证据缺口）**

- 218 条涉及多激素，2 条有上位性实验
- 缺少同一遗传背景下的剂量矩阵

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种；同遗传背景，单、双、三突变并列 |
| 操纵或比较变量 | 两条激素通路的遗传操纵（唯一变量）：单突变 vs 双突变 |
| 读出 | 双突变相对单突变的效应偏离（上位性指数）与剂量矩阵响应面 |
| 若假说为真 | 双突变效应显著偏离单突变效应的加和，上位性指数稳定；剂量矩阵显示响应面非加和 |
| 若假说为假 | 双突变效应等于单突变加和，说明所谓互作只是两条独立通路作用于同一表型 |

**证据基础**：218 条证据 / 124 篇独立论文（置信度：高）
- `ms-10-67693_bjcr-3jqlrcre-f7`
- `daily-42773404-f1`
- `ms-10-1007_s44372-026-00844-1-f7`
- `daily-42967137-f2`
- `gibberellin-biosynthesis-is-required-for-cppu-induced-f2`
- `ms-10-3389_fpls-2026-1830107-f3`

**领域特异性**：领域特异读出：双突变相对单突变的效应偏离（上位性指数）与剂量矩阵响应面（本条正文命中：剂量）

**原始断言（摘自证据页，供核对）**
> Elaeocarpus grandiflorus callus cultures exhibited differential growth responses on MS medium supplemented with varying concentrations of plant growth regulators.The study demonstrated that optimization of auxin and cytokinin levels is essential for enhancing callus proliferation, providing valuable insights for In…
> <sub>来源：`ms-10-67693_bjcr-3jqlrcre-f7`</sub>


### H6：信号蛋白的降解动力学（蛋白周转）

**假说**：本主题 15 条证据（10 篇）涉及泛素化或蛋白酶体降解，但仅 0 条测量了半衰期或降解速率。"降解介导的信号关闭"因此缺少时间常数，无法与转录层面的变化区分先后。

**为什么值得做（证据缺口）**

- 15 条涉及降解，0 条有半衰期测量
- 缺少降解速率与响应动力学的时间对齐

**可证伪检验**
| 要素 | 内容 |
|---|---|
| 数据/体系 | 原报道物种；同一组织，蛋白合成抑制剂处理的时间序列 |
| 操纵或比较变量 | 降解信号突变（唯一变量）与蛋白酶体抑制剂对照 |
| 读出 | 蛋白半衰期、泛素化修饰状态与降解速率常数 |
| 若假说为真 | CHX 追踪给出可复现的半衰期；降解信号突变体半衰期显著延长，且下游响应持续时间相应延长 |
| 若假说为假 | 半衰期不受降解信号突变影响，说明该蛋白的丰度主要由转录而非降解决定 |

**证据基础**：15 条证据 / 10 篇独立论文（置信度：高）
- `red-and-blue-light-promote-tomato-f2`
- `mdbhlh162-connects-the-gibberellin-and-jasmonic-f7`
- `ms-10-3389_fpls-2026-1920456-f2`
- `the-myc2pub22jaz4-module-plays-a-crucial-f1`
- `ref-science-1072831-f5`
- `daily-42958909-f5`

**领域特异性**：领域特异读出：蛋白半衰期、泛素化修饰状态与降解速率常数（本条正文命中：突变体）

**原始断言（摘自证据页，供核对）**
> We show that both lights expedite the progress of skin coloration in tomato fruit by promoting chlorophyll degradation, stimulating carotenoid biosynthesis, acceler ating plastid conversion, and enhancing plant hormone (i.e., abscisic acid and ethylene) biosynthesis.
> <sub>来源：`red-and-blue-light-promote-tomato-f2`</sub>





## 使用方式

1. 先按"证据缺口"排序：单一物种、单篇论文、缺因果证据的假说优先补验证；
2. 每条假说的"若假说为假"一栏即为**止损条件**，实验设计阶段就应确定样本量；
3. 证据 ID 可直接在 `evidence/` 下打开原文摘要核对，禁止跳过核对直接引用。

---
*由 Phase 8 生成于 2026-11-03；生成器版本 2026-11-02-evidence-grounded*
