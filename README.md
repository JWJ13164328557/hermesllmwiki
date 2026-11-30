# PlantSciKB · 植物单细胞科研知识库

> **Plant Single-Cell Research Operating System (PSC-ROS)**
> 把「读文献」变成一条可追溯、可复核、可提出假说的流水线。不是文献管理器，也不是笔记仓库。

[![Daily Pipeline](https://img.shields.io/badge/daily%20pipeline-Hermes%20cron%2008%3A00-2ea44f)](#每日自动更新)
[![Knowledge Base](https://img.shields.io/badge/papers-7%2C658-blue)](#当前规模)
[![Traceability](https://img.shields.io/badge/traceability-claim%E2%86%92evidence%E2%86%92paper%E2%86%92raw-orange)](#质量约束)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

```text
Raw Literature  →  Paper Page  →  Evidence Object  →  Entity
                →  Relationship  →  Synthesis  →  Hypothesis  →  Research Program
```

---

## 这是什么

PlantSciKB 是一个面向**植物单细胞与空间转录组**的长期科研知识系统。它每天自动抓取新文献，逐层把"一段话"降解为可核验的结构化对象：

| 层 | 回答的问题 | 产物 |
|---|---|---|
| Paper | 这篇文献到底做了什么？ | `concepts/papers/` 结构化文献页 |
| Evidence | 它的哪一句话支撑哪个论断？ | `evidence/` **一条证据 = 一个科学论断** |
| Entity | 基因、细胞类型、化合物各自被什么证据支持？ | `entities/` 实体页与证据索引 |
| Relationship | 谁调控谁？强弱如何？ | `relationships/` 关系页（明确区分共现/因果） |
| Synthesis | 八个主题各自进展到哪一步？ | 8 篇主题综合页 |
| Hypothesis | 缺口在哪，怎么证伪？ | `hypotheses/` 可执行假说 |
| Program | 哪些假说值得立项？ | `research-programs/` 研究方案 |

核心设计取舍：**宁可标注"不知道"，也不把相关性说成机制。** 每一层都必须能顺着 `Claim → Evidence → Paper → raw/` 回溯，链路断了就拒绝该结论。

## 它不是什么

- ❌ 参考文献管理器（不做 BibTeX 收藏夹，做的是可推理的证据库）
- ❌ 摘要堆砌的自动摘要器（摘要级证据会被显式降级标注）
- ❌ "全自动发论文"的机器（输出的是可复核的素材与假说，不是结论）

---

## 目录结构

```text
hermes/
├── raw/                 # 原始文献（PDF 与元数据，只读、不入 git）
├── concepts/papers/     # 文献页：一篇一页，结构化元数据 + 提炼
├── evidence/            # 证据对象：原子化论断 + 强度/类型/上下文
├── entities/            # 实体页：基因 / 细胞类型 / 化合物
├── relationships/       # 关系页：调控、互作、共表达
├── comparisons/         # 跨研究对照（条件、方法、结论差异）
├── synthesis/           # 8 篇主题综合页
├── hypotheses/          # 假说（含证伪路径与关键实验）
├── research-programs/   # 研究方案
├── diagrams/            # 机制图 / 示意
├── _review/             # 审计、隔离、自检快照
├── logs/pipeline/       # 每次运行的阶段日志与 summary.json
├── scripts/             # 流水线与各层批处理脚本
└── daily_report.md      # 每日更新报告（含自检红条）
```

顶层规范文档：[`SCHEMA.md`](SCHEMA.md)（PSC-ROS 3.0 本体）、[`AGENT.md`](AGENT.md)（Agent 职责）、[`evidence-specification.md`](evidence-specification.md)、[`paper-specification.md`](paper-specification.md)、[`Synthesis.md`](Synthesis.md)。

---

## 当前规模

> 快照 **2026-11-30**（由 `index.md` 与磁盘文件实测）

| 层 | 数量 |
|---|---|
| 文献页 | 7,658 |
| 证据对象 | 18,273 |
| 实体页 | 200 |
| 主题综合页 | 8 |
| 假说 | 8 |
| 关系页 | 2 |
| raw 原始文件 | 6,416 |

## 八大主题

| # | 主题 | 标签 |
|---|---|---|
| 1 | 单细胞与空间组学 | `#single-cell-spatial` |
| 2 | 发育生物学 | `#developmental-biology` |
| 3 | 代谢与天然产物 | `#metabolism-np` |
| 4 | 激素与信号转导 | `#hormone-signaling` |
| 5 | 胁迫与免疫 | `#stress-immunity` |
| 6 | 表观遗传与基因调控 | `#epigenetics-gr` |
| 7 | 方法与工具 | `#methods-tools` |
| 8 | 基因组与进化 | `#genomics-evolution` |

---

## 每日自动更新

每天 **08:00（Asia/Shanghai）** 由 Hermes cron 触发，入口是 `scripts/daily_pipeline.sh`（退出码透传，不使用 `echo EXIT_CODE=$?` 吞掉失败）。

```bash
# 只看阶段计划
scripts/daily_pipeline.sh --dry-run

# 只做预检
scripts/daily_pipeline.sh --check

# 定向补跑某几个阶段
scripts/daily_pipeline.sh --only phase3_pubmed,phase5_deep_curate

# 断点续跑当日
scripts/daily_pipeline.sh --resume

# 必需阶段失败后仍继续（默认终止）
scripts/daily_pipeline.sh --keep-going
```

阶段一览（`--list-stages` 可枚举）：

```text
phase3_pubmed        检索新文献（PubMed 等）
phase3b_multisource  多源补充（Europe PMC / OpenAlex / Crossref / Unpaywall）
phase4_fulltext      全文获取（OA 通道优先）
phase5_deep_curate   全文深度提炼（无全文则降级为摘要级）
phase5_5_purity      领域纯度闸门（非植物 / 非八主题 → 隔离）
phase6_evidence      生成证据对象与实体增量
phase6b_relationships 关系层更新
phase7_synthesis     综合页统计与刷新
phase8_hypotheses    假说生成
phase8_7_validate    综合页数字自洽校验（不一致即 FAIL，不静默通过）
phase9_translate     中英对照
phase9_5_selfcheck   运行后闭环自检 → daily_report.md 顶部红条
```

每次运行的产物在 `logs/pipeline/<run_id>/`，日报见 `daily_report.md`，自检快照见 `_review/selfcheck/<date>.json`。

---

## 质量约束

1. **可追溯**：`Claim → Evidence → Paper → raw/`，链路断开即拒收。
2. **证据原子化**：一条证据只承载一个论断，禁止打包。
3. **保留矛盾**：冲突证据记录而非删除，并标注物种/组织/条件/方法差异。
4. **标注置信**：每条论断带证据强度；相关性不得表述为机制。
5. **`raw/` 只读**：原始文献不可修改，加工产物只写入派生层。
6. **失败要响**：阶段失败、降级、自检不过，必须出现在日报首屏，不允许"假绿"。

---

## 本地运行

依赖：Python 3（`requests`、`beautifulsoup4`、`PyYAML`），以及可选的 `pandoc`。PDF 全文不入库，见 `.gitignore`。

```bash
git clone https://github.com/JWJ13164328557/hermesllmwiki.git
cd hermesllmwiki
python3 scripts/daily_full_pipeline.py --check    # 预检环境
python3 scripts/daily_full_pipeline.py --dry-run  # 看阶段
```

若用 Obsidian 打开，建议把仓库根目录作为 vault，`index.md` 为入口。

---

## 已知限制（如实记录）

- **全文覆盖不足**：相当比例证据来自摘要，摘要无法支撑机制与因果判断，页面会标为降级。
- **证据类型判别偏保守**：`descriptive/observational` 占比偏高，因果级证据（遗传扰动、DNA 结合、蛋白互作）比例低。
- **OA 获取不稳定**：出版商 403、落地页无 PDF 链接等情况会导致某日 `pdf_acquired = 0`。
- **主题覆盖偏窄**：主题判定对"研究对象是植物"约束强，对"问题是否属于八大主题"约束弱，会混入邻域文献。
- **关系层规模小**：仅两个代谢主题，且明确标注"共现 ≠ 调控"。

这些限制会持续出现在日报的自检红条中，而不是被隐藏。

---

## 许可与使用

本项目采用 **双许可**：

- **代码**（`scripts/`、`*.py` 等脚本文档）：[MIT License](LICENSE)，可自由使用、修改、分发。
- **知识内容**（`concepts/`、`evidence/`、`synthesis/`、`hypotheses/` 等 Markdown）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh)，转载或再加工请署名并注明来源。

**第三方版权**：文献原文、图表与摘要的版权归原作者与出版方所有，本库仅保存结构化提炼与引用信息，不主张对原文的权利。引用具体结论时请回溯到原始文献；商业使用前请自行核实各文献的授权条款。
