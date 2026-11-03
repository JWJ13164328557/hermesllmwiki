---
title: Massively parallel digital transcriptional profiling of single cells.
created: 2026-05-28
type: concept
themes: []
tags: [single-cell-spatial-omics, papers]
doi: 10.1038/ncomms14049
confidence: medium
aliases: [Massively parallel digital transcriptional profiling of single cells.]
status: draft
updated: '2026-05-29'
theme_status: excluded-nonplant
theme_basis: purity:nonplant
scope_status: nonplant

---

# Massively parallel digital transcriptional profiling of single cells.




**期刊**: 
**DOI**: [10.1038/ncomms14049](https://doi.org/10.1038/ncomms14049)
**作者**: 

## 摘要
Characterizing the transcriptome of individual cells is fundamental to understanding complex biological systems. We describe a droplet-based system that enables 3' mRNA counting of tens of thousands of single cells per sample. Cell encapsulation, of up to 8 samples at a time, takes place in ∼6 min, with ∼50% cell capture efficiency. To demonstrate the system's technical performance, we collected transcriptome data from ∼250k single cells across 29 samples. We validated the sensitivity of the system and its ability to detect rare populations using cell lines and synthetic RNAs. We profiled 68k peripheral blood mononuclear cells to demonstrate the system's ability to characterize large immune populations. Finally, we used sequence variation in the transcriptome data to determine host and donor chimerism at single-cell resolution from bone marrow mononuclear cells isolated from transplant patients.



**OA PDF**: https://www.nature.com/articles/ncomms14049.pdf


## 相关文献

- [[b3-L7GZnhJuEotGMug-3oD2oA]]
- [[b3-hec2f2m1kP9Y-33yozL7Bg]]
- [[xr-10-1016-j-molp-2019-04-004]]
- [[b4-A4eRtTpTuVLrP6mvHWMndA]]
- [[b5-I9J_3tEggQGIGk7z9SmwOw]]
- [[featurecounts-an-efficient-general-purpose-program-for-assigning-seque]]
- [[moderated-estimation-of-fold-change-and-dispersion-for-rna]]



## PMC 全文

**PMC ID**: PMC5241818

### Abstract
Characterizing the transcriptome of individual cells is fundamental to understanding complex biological systems. We describe a droplet-based system that enables 3′ mRNA counting of tens of thousands of single cells per sample. Cell encapsulation, of up to 8 samples at a time, takes place in ∼6 min, with ∼50% cell capture efficiency. To demonstrate the system's technical performance, we collected transcriptome data from ∼250k single cells across 29 samples. We validated the sensitivity of the system and its ability to detect rare populations using cell lines and synthetic RNAs. We profiled 68k peripheral blood mononuclear cells to demonstrate the system's ability to characterize large immune populations. Finally, we used sequence variation in the transcriptome data to determine host and donor chimerism at single-cell resolution from bone marrow mononuclear cells isolated from transplant patients.
Single-cell gene expression analysis is challenging. This work describes a new droplet-based single cell RNA-seq platform capable of processing tens of thousands of cells across 8 independent samples in minutes, and demonstrates cellular subtypes and host–donor chimerism in transplant patients.
Understanding of biological systems requires the knowledge of their individual components. Single-cell RNA-sequencing (scRNA-seq) can be used to dissect transcriptomic heterogeneity that is masked in population-averaged measurements 1 , 2 . scRNA-seq studies have led to the discovery of novel c
### Discussion
Here we present a droplet-based scRNA-seq technology that enables encapsulation of tens of thousands of single cells within minutes. We demonstrated the scalability and robustness of the system through transcriptome analysis of ∼250k single cells across 29 samples. scRNA-seq of cell lines and synthetic RNAs showed the system's comparable sensitivity to other droplet-based methods 7 , 8 .
The GemCode technology platform enables high-throughput scRNA-seq with rapid cell encapsulation and a high cell capture rate that addresses the challenges associated with existing scRNA-seq platforms ( Supplementary Table 6 ). Single gel beads are encapsulated into GEMS at ∼80% fill rate. This fill rate combined with Poisson loading of cells results in ∼50% cell capture rate, enabling the processing of samples with limited cell input material. We demonstrate the ability to load from 1,000 to 23,000 cells per well, from four different cell lines and two primary cell types (PBMCs and BMMCs), illustrating the applicability of the GemCode platform to a wide variety of cell types. The GEM-based encapsulation of single cells within the microfluidics platform reduces the need for expensive sorting equipment and complicated workflows involving large numbers of plates ( Supplementary Table 6 ). The scalability and high-throughput nature of the GemCode platform is achieved in two ways: hundreds to thousands of cells can be encapsulated per channel, and each chip has eight channels. Therefore, a large n

## 深度提炼

**物种**: Ficus carica
**方法**: transcriptomics (RNA-seq), single-cell RNA-seq
**来源**: DOI:10.1038/ncomms14049
**来源类型**: PDF全文 (10.1038_ncomms14049.pdf)

### 核心发现
1. We found that mean UMI counts from sequencing was highly correlated (r ¼ 0.96) with molecule counts calculated from the loading concentration of ERCC (Fig.
2. However, the complementary results of Seurat’s and our analysis suggest that more sophisticated clustering and classiﬁcation methods can help address these problems.
3. Relative to BMMCs from two healthy controls, we found the median number of UMI counts per cell to be 3–5 times higher in AML samples at B15k reads per cell, suggesting their vastly abnormal transcriptional programs (Supplementary Fig.
4. Taken together, the analysis provided insights into the cellular composition and possible presence of residual disease in the bone marrows of HSCT recipients that was not available from routine clinical assays.
5. However, previously described scRNA-seq methods face practical challenges when scaling to tens of thousands of cells or when it is necessary to capture as many cells as possible from a limited sample4–9.
6. The sensitivity of scRNA-seq methods is critical to many applications.