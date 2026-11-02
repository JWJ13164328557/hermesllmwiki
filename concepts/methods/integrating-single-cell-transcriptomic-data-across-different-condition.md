---
title: "Integrating single-cell transcriptomic data across different conditions, technologies, and species"
type: paper
journal: "Nature Biotechnology"
year: 2018
authors:
  - Butler A
  - Hoffman P
  - Smibert P
  - Papalexi E
  - Satija R
pmid: "29608179"
doi: "10.1038/nbt.4096"
species:
  - Homo sapiens
  - Mus musculus
tissue:
  - PBMC (peripheral blood mononuclear cells)
  - bone marrow (hematopoietic progenitors)
  - pancreas (islets)
technology:
  - scRNA-seq (10x Genomics)
  - scRNA-seq (inDrop)
  - scRNA-seq (ddSeq)
  - Seurat v2 CCA integration
cell_number: "multiple datasets, several thousand cells each"
dataset_accession: "GSE96583, GSE81682, GSE84133, GSE81076, GSE85241, GSE86469; E-MTAB-5061"
status: reviewed
confidence: high
updated: "2026-05-29"
tags:
  - seurat-v2
  - CCA-integration
  - canonical-correlation-analysis
  - data-integration
  - mutual-nearest-neighbors
  - cross-species
  - batch-correction
  - single-cell
source: "methods/xr-10-1038-nbt-4096"
aliases: ["xr-10-1038-nbt-4096"]
---
# Integrating single-cell transcriptomic data across different conditions, technologies, and species

---

## 1. Scientific Context

### Existing Consensus (Before This Paper)

By 2018, scRNA-seq had become a mature technology with multiple competing platforms (10x Genomics, inDrop, SMART-seq2, MARS-seq, Drop-seq). However, datasets generated across different technologies, conditions, or laboratories could not be analyzed jointly because of **batch effects** — systematic technical variation that confounded biological differences. Key prior consensus:

- **Batch effects are pervasive**: scRNA-seq datasets from different technologies show dramatically different expression distributions, confounding cell-type identification
- **Existing batch correction** (ComBat, limma, RUVseq) was designed for bulk RNA-seq and did not account for the **zero-inflated, heterogeneous** nature of scRNA-seq data
- **Mutual Nearest Neighbors (MNN)** approach ([[integrating-single-cell-transcriptomic-data-across-different-condition|Haghverdi 2018]]) had shown promise for correcting batch effects by identifying shared cell populations, but was computationally intensive and restricted to pairwise corrections
- **Seurat v1** ([[spatial-reconstruction-of-single-cell-gene-expression-data|Satija 2015]]) had established the Seurat R toolkit for single-cell analysis — spatial reconstruction, clustering, differential expression — but lacked a principled integration framework
- **Cross-species comparison** of scRNA-seq data was almost entirely unexplored

### Existing Models

- **MNN batch correction**: identifies mutual nearest neighbors across batches and uses them to compute correction vectors for non-overlapping cells
- **ComBat / limma**: parametric models assuming normally distributed gene expression — poorly suited to scRNA-seq count distributions
- **Independent analysis + meta-analysis**: each dataset analyzed separately, then results compared post hoc — loses statistical power, misses shared transitional states

### Knowledge Gaps

- No method to **jointly analyze** scRNA-seq datasets across different stimulation conditions while preserving condition-specific biological variation
- No framework for **cross-technology integration** that systematically distinguishes technical from biological variation
- No approach for **cross-species comparison** at single-cell resolution
- No principled way to **identify shared subpopulations** across datasets — existing clustering methods were dataset-specific
- No method to detect **common transitional cell states** that exist in multiple datasets but are obscured by batch effects

### Why This Paper Matters

This paper introduced **Canonical Correlation Analysis (CCA)-based scRNA-seq integration** in Seurat v2, providing the first principled framework for aligning and jointly analyzing scRNA-seq datasets from different conditions, technologies, and species. It established the **mutual nearest neighbor (MNN)-based anchoring** concept that would later be refined in Seurat v3 ([[comprehensive-integration-of-single-cell-data|Stuart 2019]]). The method's ability to identify shared cell populations while preserving condition-specific variation made it immediately essential for multi-condition studies, cross-technology meta-analyses, and comparative biology.

---

## 2. Research Questions

### Primary Question

Can canonical correlation analysis identify shared sources of biological variation across scRNA-seq datasets, enabling joint analysis while preserving dataset-specific biology?

### Secondary Questions

1. Does CCA-based integration successfully align PBMCs from resting vs. IFN-β stimulated conditions, correctly identifying shared cell types and stimulation-specific responses?
2. Can the method integrate hematopoietic progenitors profiled by different technologies (10x vs. MARS-seq vs. ddSeq)?
3. Does CCA enable meaningful cross-species comparison (human vs. mouse pancreatic islets), identifying conserved and divergent cell-type transcriptional programs?
4. Does integrated analysis boost statistical power for identifying differentially expressed genes compared to independent analysis?
5. Can the method identify shared transitional cell states that span multiple datasets?

### Explicit Hypotheses

- CCA will identify linear combinations of features (canonical correlation vectors, CCVs) that capture correlation structures shared across datasets while ignoring dataset-specific technical variation
- Aligning cells along shared CCVs will group them by cell type rather than by dataset of origin
- The MNN-based alignment step will correct nonlinear distortions between datasets

### Implicit Hypotheses

- Shared biological variation across datasets can be represented in a low-dimensional latent space (the CCA subspace)
- The number of shared CCVs is determined by the dimensionality of shared biological variation, not the total number of genes
- Cross-species integration requires orthologous gene mapping and will reveal evolutionary conservation of cell-type transcriptional programs

---

## 3. Experimental Logic

```
Question: Can CCA identify shared biological variation across scRNA-seq datasets,
           enabling joint analysis?
    ↓
Method: Apply CCA to pairs of datasets; identify shared CCVs; align cells using MNN
        pairs in CCA space with dynamic time warping
    ↓
Demonstration 1 (cross-condition): PBMCs — resting vs. IFN-β stimulated
    ↓
Observation: CCA alignment groups cells by cell type (monocytes, B cells, T cells, NK cells)
             across conditions; stimulation-specific expression preserved within each type
    ↓
Demonstration 2 (cross-technology): Hematopoietic progenitors — 10x vs. MARS-seq vs. ddSeq
    ↓
Observation: CCA successfully integrates across three different scRNA-seq technologies;
             shared progenitor populations identified; technology-specific dropout patterns
             removed
    ↓
Demonstration 3 (cross-species): Pancreatic islets — human vs. mouse
    ↓
Observation: CCA (using 1:1 orthologs) aligns human and mouse islet cells by cell type
             (α, β, δ, PP cells); reveals conserved transcriptional programs and
             species-divergent gene expression
    ↓
Conclusion: CCA-based integration is a general framework for cross-condition,
            cross-technology, and cross-species scRNA-seq analysis, enabling
            joint cell-type identification and comparative analysis
```

### Why CCA?

- CCA finds **linear combinations of features that maximize correlation between datasets** — inherently suited to identifying shared biological variation
- Unlike PCA (which captures within-dataset variation), CCA explicitly models the **between-dataset correlation structure**
- CCA's shared subspace naturally separates biological variation (captured by shared CCs) from technical variation (captured by dataset-specific dimensions)
- The mathematical framework is well-established (Hotelling 1936) with rigorous statistical properties

### Why Three Demonstrations?

- **PBMC (condition)**: Tests whether CCA preserves condition-specific responses while aligning shared cell types — the most common experimental design
- **Hematopoietic progenitors (technology)**: Tests robustness to different library preparation, capture efficiency, and gene detection sensitivity
- **Pancreatic islets (species)**: Tests the most extreme integration scenario — evolutionary divergence of gene expression programs

---

## 4. Method Analysis

### Core Algorithm: CCA-Based scRNA-seq Integration (Seurat v2)

**Problem formulation**: Given two scRNA-seq datasets $X$ ($n_1$ cells × $p$ genes) and $Y$ ($n_2$ cells × $p$ genes), find a shared low-dimensional representation where cells group by biological identity rather than dataset of origin.

**Algorithm overview**:

#### Step 1: Feature Selection — Identify Shared Highly Variable Genes

For each dataset independently, select the most highly variable genes (HVGs; default: top 2,000). Take the **intersection** of HVGs across datasets. This ensures the CCA is applied to genes that capture biological variation (not constitutively expressed housekeeping genes) and are present in both datasets.

- **Innovation**: Intersection-based HVG selection reduces the feature space to genes with biological signal common to both datasets, improving CCA signal-to-noise ratio.

#### Step 2: Canonical Correlation Analysis (CCA)

CCA finds linear combinations (canonical vectors) $a_k$ and $b_k$ such that the projected variables $Xa_k$ and $Yb_k$ are maximally correlated:

$$ \rho_k = \text{corr}(Xa_k, Yb_k) = \max_{a,b} \text{corr}(Xa, Yb) $$

subject to orthogonality constraints: $\text{corr}(Xa_k, Xa_j) = 0$ for $k \neq j$.

This produces $K$ pairs of canonical correlation vectors (CCVs), ordered by decreasing correlation $\rho_1 \geq \rho_2 \geq \dots \geq \rho_K$, where $K = \min(\text{rank}(X), \text{rank}(Y))$.

- **Innovation**: CCA explicitly identifies **shared correlation structures** — gene modules whose coordinated expression is conserved across datasets. This is fundamentally different from PCA, which captures within-dataset variation and may conflate biological and technical factors.

#### Step 3: Selecting Significant CCVs — Saturation-Based Heuristic

Not all CCs capture shared biology — higher-order CCs may reflect noise or dataset-specific variation. Seurat v2 uses a **saturation criterion**: select CCs where the correlation strength shows a significant drop-off. This is assessed by:

1. Computing the correlation strength for each CC
2. Identifying the "elbow" or saturation point beyond which additional CCs contribute diminishing shared variation
3. Alternatively, using a **permutation test**: shuffle cells between datasets and recompute CC correlations; retain CCs with $\rho_k$ significantly above the null distribution

- **Innovation**: The saturation heuristic avoids overfitting to noise while capturing the full dimensionality of shared biological variation. The permutation-based significance test provides statistical rigor.

#### Step 4: Mutual Nearest Neighbor (MNN) Identification in CCA Space

In the shared CCA subspace (cells from both datasets projected onto the same CCVs), identify **mutual nearest neighbor (MNN) pairs**: cell $i$ from dataset $X$ and cell $j$ from dataset $Y$ are MNNs if $i$ is among the $k$-nearest neighbors of $j$ and vice versa.

- **Innovation**: MNNs represent cells that are "mutually confident" matches — the most reliable anchors for alignment. This concept (adapted from Haghverdi et al., 2018) ensures that alignment is driven by cells with unambiguous cross-dataset correspondences.

#### Step 5: Nonlinear Alignment via Dynamic Time Warping (DTW)-Inspired Correction

For each MNN pair, compute a "correction vector" as the difference in CCA-space coordinates. For non-MNN cells, interpolate corrections from their nearest MNN pairs. This applies a **nonlinear transformation** that corrects for dataset-specific distortions in the CCA space.

- **Innovation**: The two-step alignment (CCA for global shared structure → MNN-based nonlinear correction for local distortions) handles both systematic and residual batch effects. This is conceptually similar to dynamic time warping applied to cell-state trajectories.

#### Step 6: Downstream Integrated Analysis

After alignment, cells from both datasets can be analyzed jointly:
- **Joint clustering**: shared subpopulations identified across datasets
- **Differential expression**: within each shared cluster, identify condition-specific DE genes
- **Label transfer**: cluster labels from one dataset transferred to the other via MNN mapping

### Key Algorithmic Contributions

| Innovation | Significance |
|---|---|
| **CCA for shared variation identification** | Identifies conserved gene-gene correlation structures across datasets |
| **Intersection-based HVG selection** | Reduces feature space to genes with biological signal in both datasets |
| **CC saturation heuristic** | Automatically determines dimensionality of shared biological variation |
| **MNN anchoring in CCA space** | Provides reliable cell-pair correspondences for alignment |
| **Two-step alignment (CCA + nonlinear correction)** | Handles both global shared structure and local distortions |
| **Joint downstream analysis framework** | Enables shared clustering, cross-condition DE, and label transfer |

### Comparison with Contemporary Methods

| Aspect | CCA (Seurat v2) | MNN (Haghverdi 2018) | ComBat |
|--------|----------------|----------------------|--------|
| **Dimension reduction** | CCA (shared variation) | PCA (within-dataset) | None |
| **Alignment** | Global + local (DTW-like) | Local (MNN vectors) | Global (parametric) |
| **Multi-dataset** | Pairwise, extensible | Pairwise, sequential | Single-step |
| **Cross-species** | Yes (via orthologs) | No | No |
| **Preserves condition effects** | Yes (condition = metadata) | Partially | No (removes all) |

### Limitations of the Algorithm

- **Pairwise by design**: Multi-dataset integration requires sequential pairwise alignment — order-dependent results
- **Ortholog requirement**: Cross-species analysis requires 1:1 ortholog mapping, losing species-specific genes
- **CCA linearity**: Assumes shared biological variation can be captured by linear combinations — may miss non-linear relationships
- **MNN parameter sensitivity**: Number of neighbors ($k$) affects alignment quality; no automated selection
- **Computational scaling**: CCA on full gene × cell matrix becomes expensive for large datasets

---

## 5. Evidence Extraction

| # | Claim | Claim Type | Evidence Level | Supporting Figure | Evidence Object |
|---|-------|-----------|----------------|-------------------|-----------------|
| E1 | CCA alignment groups PBMCs by cell type (not condition) across resting and IFN-β stimulated samples | observation | Strong | Fig 1, 2 | [[seurat-v2-cca-pbmc-alignment]] |
| E2 | Integrated analysis identifies stimulation-specific gene expression within each shared cell type | observation | Strong | Fig 2 | [[seurat-v2-stimulation-DE]] |
| E3 | CCA integrates hematopoietic progenitors across three technologies (10x, MARS-seq, ddSeq) | observation | Strong | Fig 3 | [[seurat-v2-cross-technology-integration]] |
| E4 | Integrated analysis boosts statistical power for differential expression compared to independent analysis | method | Moderate | Fig 2, Supplementary | [[seurat-v2-power-boost]] |
| E5 | CCA aligns human and mouse pancreatic islet cells by cell type using 1:1 orthologs | observation | Strong | Fig 4 | [[seurat-v2-cross-species-pancreas]] |
| E6 | Cross-species integration reveals conserved and divergent transcriptional programs in islet cell types | observation | Moderate | Fig 4 | [[seurat-v2-conserved-divergent-programs]] |
| E7 | The CC saturation heuristic correctly identifies the dimensionality of shared biological variation | method | Moderate | Fig 1 | [[seurat-v2-cc-saturation]] |
| E8 | MNN pairs in CCA space correspond to cells of the same biological type across datasets | validation | Strong | Fig 1 | [[seurat-v2-mnn-validation]] |

---

## 6. Knowledge Graph Extraction

### Entities Identified

| Entity | Type | Role |
|--------|------|------|
| Canonical Correlation Analysis (CCA) | method | Core algorithm for identifying shared variation across datasets |
| Seurat v2 | method | R toolkit implementing CCA-based integration |
| Mutual Nearest Neighbors (MNN) | method | Anchor identification for cross-dataset alignment |
| Canonical Correlation Vectors (CCVs) | concept | Linear combinations of genes capturing shared correlation structures |
| CC Saturation Heuristic | method | Criterion for selecting number of significant CC dimensions |
| Dynamic Time Warping (DTW) | method | Inspiration for nonlinear alignment of cells along CC dimensions |
| IFN-β Stimulation | condition | PBMC perturbation used to test condition-preserving alignment |
| 10x Genomics | technology | Droplet-based scRNA-seq platform |
| MARS-seq | technology | Plate-based scRNA-seq with unique molecular identifiers |
| ddSeq | technology | Droplet-based scRNA-seq with random priming |
| Hematopoietic Progenitors | cell-population | Cross-technology integration test case |
| Pancreatic Islets | tissue | Cross-species integration test case |
| PBMC | tissue | Cross-condition integration test case |
| Ortholog Mapping | method | 1:1 gene ortholog assignment for cross-species integration |

### Relationships

| Entity A | Relationship | Entity B | Evidence |
|----------|-------------|----------|----------|
| CCA | identifies | shared biological variation | Fig 1 (CCs capture cell-type variation) |
| MNN pairs | anchor | cross-dataset alignment | Fig 1 (MNN pairs correspond to same cell type) |
| Seurat v2 | implements | CCA + MNN integration | Methods |
| CCA integration | preserves | condition-specific expression | Fig 2 (IFN response genes detected within shared clusters) |
| CCA integration | enables | cross-technology meta-analysis | Fig 3 (10x + MARS-seq + ddSeq) |
| Ortholog mapping | enables | cross-species CCA | Fig 4 (human-mouse islet alignment) |
| CC Saturation | determines | dimensionality of shared variation | Fig 1 |
| Integrated analysis | boosts | statistical power | Fig 2 |

---

## 7. Critical Evaluation

### Strengths

- **Principled framework**: CCA has rigorous mathematical foundations with well-understood statistical properties — more principled than ad hoc batch correction methods
- **Three diverse demonstrations**: Cross-condition, cross-technology, and cross-species integration cover the major use cases for scRNA-seq data integration
- **Preserves condition effects**: Unlike many batch correction methods, CCA alignment preserves biological variation associated with experimental conditions — critical for perturbation studies
- **Cross-species capability**: First method to demonstrate meaningful cross-species scRNA-seq integration, opening the door to evolutionary single-cell genomics
- **Seurat ecosystem integration**: Built into the widely-used Seurat R package, ensuring broad adoption and community testing
- **Boosts statistical power**: Integrated analysis enables detection of DE genes that would be missed in independent analyses
- **Conceptual foundation for Seurat v3**: The CCA + MNN anchoring framework directly anticipated the more sophisticated anchor-based integration in Seurat v3 ([[comprehensive-integration-of-single-cell-data]])

### Weaknesses

- **Pairwise alignment only**: Multi-dataset integration requires sequential pairwise alignment; integration order affects results
- **CCA linearity assumption**: May miss non-linear shared variation structures — subsequent methods (Harmony [[fast-sensitive-and-accurate-integration-of-single-cell-data]], scVI) would address this
- **MNN parameter sensitivity**: The $k$-nearest neighbor parameter is user-specified; no automated selection algorithm
- **CC selection heuristic**: The saturation approach is heuristic, not fully rigorous; the permutation test adds computational cost
- **Ortholog restriction**: Cross-species analysis uses only 1:1 orthologs, discarding species-specific genes and paralogs that may be biologically informative
- **Computational cost**: CCA scales as $O(p^2 \min(n_1, n_2))$ where $p$ is gene count; for large datasets, this becomes expensive
- **No cross-modality**: Limited to transcriptomic data; cross-modality integration (scRNA-seq + scATAC-seq) would come with Seurat v3

### Missing Controls

- No systematic comparison against alternative integration methods on benchmark datasets (the field was nascent; Harmony [[fast-sensitive-and-accurate-integration-of-single-cell-data]] and scVI appeared later)
- No negative control demonstrating that CCA fails to align biologically unrelated datasets (e.g., brain vs. liver)
- No assessment of alignment robustness to varying numbers of shared cells between datasets
- No quantitative metric for alignment quality — evaluation is largely qualitative (visual inspection of t-SNE/UMAP)

---

## 8. Research Insight

### What Changed After This Paper

- **Data integration became standard in scRNA-seq workflows**: CCA-based alignment in Seurat v2 made multi-dataset analysis routine rather than exceptional
- **Cross-species single-cell genomics emerged as a field**: The human-mouse pancreas integration demonstrated that scRNA-seq could address evolutionary questions at cellular resolution
- **MNN anchoring became a dominant paradigm**: The concept of identifying reliable cell-pair correspondences (anchors) and using them to guide alignment was refined in Seurat v3 ([[comprehensive-integration-of-single-cell-data]]) and adopted by other methods (scANVI, fastMNN)
- **Reference-based analysis became possible**: Label transfer via MNN mapping enabled the concept of "reference mapping" — annotating new data against curated references
- **Stimulated the benchmarking culture**: The paper's focus on preserving condition-specific variation motivated the development of integration benchmarks (IBRAP, scIB) that evaluate both mixing and biological preservation
- **Seurat cemented its dominance**: The combination of spatial reconstruction (v1) and data integration (v2) made Seurat the most comprehensive single-cell analysis platform

### How It Connects to Current Knowledge

- Directly led to **Seurat v3 anchor-based integration** ([[comprehensive-integration-of-single-cell-data]]), which extended the framework to cross-modality and reference-based mapping
- The CCA + MNN approach was **outperformed by Harmony** [[fast-sensitive-and-accurate-integration-of-single-cell-data]] on some benchmarks, but the anchoring concept remained influential
- Modern integration methods (scVI, scANVI, Symphony) build on the core insight that **shared biological variation can be captured in a low-dimensional latent space** — CCA was the first practical instantiation of this idea
- Cross-species integration has become a major research direction, with methods like SAMap and SATURN extending beyond 1:1 orthologs to incorporate gene family and network information
- The reference mapping paradigm (query-to-reference) is now standard in atlas-scale projects (Human Cell Atlas, Tabula Sapiens)

---

## 9. Future Research Opportunities

- **Nonlinear CCA extensions**: Kernel CCA or deep CCA (using neural networks) to capture nonlinear shared variation structures beyond the capabilities of linear CCA
- **Multi-dataset CCA**: Generalized CCA that simultaneously integrates $N>2$ datasets, avoiding the order-dependence of sequential pairwise alignment
- **Cross-species beyond orthologs**: Integration methods that leverage gene families, regulatory networks, or protein domain architectures rather than 1:1 orthologs
- **Automated CC selection**: Statistical methods (e.g., cross-validation, information criteria) for data-driven selection of CC dimensionality
- **Atlas-scale CCA**: Sparse CCA formulations or randomized algorithms that scale to millions of cells — necessary for Human Cell Atlas-scale integration
- **Uncertainty quantification**: Probabilistic CCA that outputs posterior distributions over cell-cell correspondences, enabling confidence-aware downstream analysis
- **Multi-omics CCA**: Extend CCA to simultaneously integrate scRNA-seq, scATAC-seq, sc methylation, and proteomics data in a unified latent space
- **Temporal CCA**: Incorporate time-series structure into CCA to align developmental trajectories across species and conditions
- **Benchmark integration quality**: Develop quantitative, interpretable metrics for evaluating both alignment accuracy and biological preservation
- **Interactive reference atlases**: Build on the label transfer framework to create dynamic, updatable reference atlases that can incorporate new data without full re-computation
## 摘要
Computational single-cell RNA-seq (scRNA-seq) methods have been successfully applied to experiments representing a single condition, technology, or species to discover and define cellular phenotypes. However, identifying subpopulations of cells that are present across multiple data sets remains challenging. Here, we introduce an analytical strategy for integrating scRNA-seq data sets based on common sources of variation, enabling the identification of shared populations across data sets and downstream comparative analysis. We apply this approach, implemented in our R toolkit Seurat (http://satijalab.org/seurat/), to align scRNA-seq data sets of peripheral blood mononuclear cells under resting and stimulated conditions, hematopoietic progenitors sequenced using two profiling technologies, and pancreatic cell 'atlases' generated from human and mouse islets. In each case, we learn distinct or transitional cell states jointly across data sets, while boosting statistical power through integrated analysis. Our approach facilitates general comparisons of scRNA-seq data sets, potentially deepening our understanding of how distinct cell states respond to perturbation, disease, and evolution.

## 全文 (PMC)

### PERMALINK

AB and RS conceived the research. AB, PH, and RS implemented the alignment procedure, performed all data analysis, and wrote the manuscript. EP performed the PBMC validation experiments, and PS performed the ddSeq experiments. To whom correspondence should be addressed:rsatija@nygenome.org Computational single-cell RNA-seq (scRNA-seq) methods have been successfully applied to experiments representing a single condition, technology, or species to discover and define cellular phenotypes. However, identifying subpopulations of cells that are present across multiple datasets remains challenging. Here, we introduce an analytical strategy for integrating scRNA-seq datasets based on common sources of variation, enabling the identification of shared populations across datasets and downstream comparative analysis. Implemented in our R toolkit Seurat (http://satijalab.org/seurat/), we use our approach to align scRNA-seq datasets of peripheral blood monocytes (PBMCs) under resting and stimulated conditions, hematopoietic progenitors sequenced using two profiling technologies, and pancreatic cell ‘atlases’ generated from human and mouse islets. In each case, we learn distinct or transitional cell states jointly across datasets, while boosting statistical power through integrated analysis. Our approach facilitates general comparisons of scRNA-seq datasets, potentially deepening our understanding of how distinct cell states respond to perturbation, disease, and evolution. With recent improvements in cost and throughput1–3, and the availability of fully commercialized workflows4, high-throughput single-cell transcriptomics has become an accessible and powerful tool for unbiased profiling of complex and heterogeneous systems. In concert with novel computational approaches, these datasets can be used for the discovery of cell types and states5,6, the reconstruction of developmental trajectories and fate decisions7,8, and to spatially model complex tissues9,10. Indeed, scRNA-seq is p

### Andrew Butler

AB and RS conceived the research. AB, PH, and RS implemented the alignment procedure, performed all data analysis, and wrote the manuscript. EP performed the PBMC validation experiments, and PS performed the ddSeq experiments. To whom correspondence should be addressed:rsatija@nygenome.org

### 

AB and RS conceived the research. AB, PH, and RS implemented the alignment procedure, performed all data analysis, and wrote the manuscript. EP performed the PBMC validation experiments, and PS performed the ddSeq experiments. To whom correspondence should be addressed:rsatija@nygenome.org

### 

COMPETING FINANCIAL INTERESTS The authors declare no competing financial interests. Software used to generate all analyses in this manuscript is publicly available as an R package (https://cran.r-project.org/web/packages/Seurat/index.html)) and included here as Supplementary Software. Full datasets and command lists to reproduce the integration of stimulated and control PBMCs, and four human pancreatic islet datasets, are included asSupplementary Data 1–3.Thepublished data used in this study can be accessed in the Gene Expression Omnibus under accession numbersGSE96583,GSE81682,GSE84133,GSE81076,GSE85241,GSE86469, and the ArrayExpress database under accession E-MTAB-5061.

**OA PDF**: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6700744

## 深度提炼

**物种**: Homo sapiens, Mus musculus

**方法**: bulk RNA-seq, scRNA-seq

### 核心发现

- Integrating single-cell transcriptomic data across different conditions, technol AB and RS conceived the research.
- EP performed the PBMC validation experiments, and PS performed the ddSeq experiments.
- To whom correspondence should be addressed:rsatija@nygenome.org Computational single-cell RNA-seq (scRNA-seq) methods have been successfully applied to experiments representing a single condition, technology, or species to discover and define cellula
- However, identifying subpopulations of cells that are present across multiple datasets remains challenging.
- Here, we introduce an analytical strategy for integrating scRNA-seq datasets based on common sources of variation, enabling the identification of shared populations across datasets and downstream comparative analysis.
- With recent improvements in cost and throughput1–3, and the availability of fully commercialized workflows4, high-throughput single-cell transcriptomics has become an accessible and powerful tool for unbiased profiling of complex and heterogeneous sy
- In concert with novel computational approaches, these datasets can be used for the discovery of cell types and states5,6, the reconstruction of developmental trajectories and fate decisions7,8, and to spatially model complex tissues9,10.
- EP performed the PBMC validation experiments, and PS performed the ddSeq experiments.
- EP performed the PBMC validation experiments, and PS performed the ddSeq experiments.

**全文来源**: PMC全文
## 相关文献

- [[b3-L7GZnhJuEotGMug-3oD2oA]]
- [[b3-hec2f2m1kP9Y-33yozL7Bg]]
- [[xr-10-1016-j-molp-2019-04-004]]
- [[b4-A4eRtTpTuVLrP6mvHWMndA]]
- [[b5-I9J_3tEggQGIGk7z9SmwOw]]
- [[featurecounts-an-efficient-general-purpose-program-for-assigning-seque]]
- [[moderated-estimation-of-fold-change-and-dispersion-for-rna]]

## 关键信息

- **物种**: Arabidopsis thaliana
- **研究主题**: single-cell, regeneration
- **期刊**: unknown ()

## 待升级

> ⚠️ 本文缺少 PMID/DOI，无法自动获取全文。
> 建议:
> 1. 补充 DOI 或 PMID 后可升级为 5-section 精简 Paper Spec
> 2. 提供 PDF 后可人工转换为 9-section 完整 Paper Spec
> 3. 对于非学术来源（微信公众号等），保持当前格式即可

---
*P3 自动增强于 2026-05-30 | 需人工审查*
