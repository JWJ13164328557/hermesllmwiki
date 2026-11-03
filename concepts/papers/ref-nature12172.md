---
title: Single-cell transcriptomics reveals bimodality in expression and splicing in immune cells
created: 2026-05-28
type: concept
themes: [genomics-evolution]
- single-cell-spatial-omics
tags:
- genomics-evolution
- papers
doi: 10.1038/nature12172
confidence: medium
aliases:
- cr-10-1038-nature12172
- Single-cell transcriptomics reveals bimodality in expression and splicing in imm
status: draft
updated: '2026-05-29'
title_fixed_from: Single-cell transcriptomics reveals bimodality in expression and splicing in imm
scope_status: excluded-nonplant
excluded_reason: nonplant|Single-cell transcriptomics reveals bimodality in expression and splicing in imm
theme_status: mapped
theme_basis: tag+keyword

---
> [!warning] 已排除（非植物研究对象）
> 本文研究对象为动物/临床/工业体系，其生物学断言不得进入植物学主题。
> 保留本页仅为追溯 DOI 与排除理由；证据对象已归档。

# Single-cell transcriptomics reveals bimodality in expression and splicing in immune cells




**期刊**: 
**DOI**: [10.1038/nature12172](https://doi.org/10.1038/nature12172)
**作者**: 

## 摘要
Recent molecular studies have shown that, even when derived from a seemingly homogenous population, individual cells can exhibit substantial differences in gene expression, protein levels and phenotypic output, with important functional consequences. Existing studies of cellular heterogeneity, however, have typically measured only a few pre-selected RNAs or proteins simultaneously, because genomic profiling methods could not be applied to single cells until very recently. Here we use single-cell RNA sequencing to investigate heterogeneity in the response of mouse bone-marrow-derived dendritic cells (BMDCs) to lipopolysaccharide. We find extensive, and previously unobserved, bimodal variation in messenger RNA abundance and splicing patterns, which we validate by RNA-fluorescence in situ hybridization for select transcripts. In particular, hundreds of key immune genes are bimodally expressed across cells, surprisingly even for genes that are very highly expressed at the population average. Moreover, splicing patterns demonstrate previously unobserved levels of heterogeneity between cells. Some of the observed bimodality can be attributed to closely related, yet distinct, known maturity states of BMDCs; other portions reflect differences in the usage of key regulatory circuits. For example, we identify a module of 137 highly variable, yet co-regulated, antiviral response genes. Using cells from knockout mice, we show that variability in this module may be propagated through an interferon feedback circuit, involving the transcriptional regulators Stat2 and Irf7. Our study demonstrates the power and promise of single-cell genomics in uncovering functional diversity between cells and in deciphering cell states and circuits.


## 全文 (PMC)

### PERMALINK

To whom correspondence should be addressed:Hongkun_Park@harvard.edu(HP),aregev@broadinstitute.org(AR) These authors contributed equally to this work. Users may view, print, copy, download and text and data- mine the content in such
documents, for the purposes of academic research, subject always to the full Conditions of use:http://www.nature.com/authors/editorial_policies/license.html#terms Recent molecular studies have revealed that, even when derived from a seemingly
homogenous population, individual cells can exhibit substantial differences in gene expression,
protein levels, and phenotypic output1–5, with important functional consequences4,5. Existing studies of cellular
heterogeneity, however, have typically measured only a few pre-selected RNAs1,2or proteins5,6simultaneously
because genomic profiling methods3could not be
applied to single cells until very recently7–10. Here, we use single-cell RNA-Seq
to investigate heterogeneity in the response of bone marrow derived dendritic cells (BMDCs) to
lipopolysaccharide (LPS). We find extensive, and previously unobserved, bimodal variation in mRNA
abundance and splicing patterns, which we validate by RNA-fluorescencein situhybridization (RNA-FISH) for select transcripts. In particular, hundreds of key immune genes are
bimodally expressed across cells, surprisingly even for genes that are very highly expressed at the
population average. Moreover, splicing patterns demonstrate previously unobserved levels of
heterogeneity between cells. Some of the observed bimodality can be attributed to closely related,
yet distinct, known maturity states of BMDCs; other portions reflect differences in the usage of key
regulatory circuits. For example, we identify a module of 137 highly variable, yet co-regulated,
antiviral response genes. Using cells from knockout mice, we show that variability in this module
may be propagated through an interferon feedback circuit involving the transcriptional regulators
Stat2 and Irf7. Our study 

### Alex K Shalek

To whom correspondence should be addressed:Hongkun_Park@harvard.edu(HP),aregev@broadinstitute.org(AR) These authors contributed equally to this work. Users may view, print, copy, download and text and data- mine the content in such
documents, for the purposes of academic research, subject always to the full Conditions of use:http://www.nature.com/authors/editorial_policies/license.html#terms

### 

To whom correspondence should be addressed:Hongkun_Park@harvard.edu(HP),aregev@broadinstitute.org(AR) These authors contributed equally to this work. Users may view, print, copy, download and text and data- mine the content in such
documents, for the purposes of academic research, subject always to the full Conditions of use:http://www.nature.com/authors/editorial_policies/license.html#terms

### Author Contributions

AR, HP, JZL, NH, AKS, RS, AlG, & AG conceived and designed the study. AKS, XA, RSG, JTG, RR,
CM, DL, JTT, DG & JG performed experiments. RS, AKS, SS, & NY performed computational
analyses. RS, AKS, AlG, NH, JZL, HP, & AR wrote the manuscript, with extensive input from all
authors. The authors declare no competing financial interests.


**OA PDF**: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3683364


## 相关文献

- [[b3-L7GZnhJuEotGMug-3oD2oA]]
- [[b3-hec2f2m1kP9Y-33yozL7Bg]]
- [[xr-10-1016-j-molp-2019-04-004]]
- [[b4-A4eRtTpTuVLrP6mvHWMndA]]
- [[b5-I9J_3tEggQGIGk7z9SmwOw]]
- [[featurecounts-an-efficient-general-purpose-program-for-assigning-seque]]
- [[moderated-estimation-of-fold-change-and-dispersion-for-rna]]



## PMC 全文

**PMC ID**: PMC3683364

### Abstract
replicate populations of 10,000 cells, and two negative controls (empty wells), and sequenced each
to an average depth of 27-million read-pairs. Negative control libraries failed to align
( 0.25%) to the mouse genome, and were discarded from all further analyses. Library
quality metrics, such as genomic alignment rates, rRNA contamination, and 3′ or 5′
coverage bias, were similar across all libraries ( Supplementary Table 1 ). We estimated expression levels for all UCSC-annotated genes using
RSEM 14 ( Supplementary Table 2, SI ) and discarded genes that were
not appreciably expressed (transcripts per million (TPM) 1) in at least three individual cells,
retaining 6,313 genes for further analysis.
While the gene expression levels of population replicates were tightly correlated with
one another (Pearson r 0.98, log-scale, Fig.
1a ), there were substantial differences in expression between individual cells (0.29
r 0.62, mean: 0.48, Fig. 1b , Supplementary Fig. 1 ). Despite this extensive
cell-to-cell variation, expression levels for an “average” single cell correlated
well with the population samples (0.79 r 0.81, Fig. 1c , Supplementary Fig.
Figure 1. Single-cell RNA-Seq of LPS-stimulated BMDCs reveals extensive transcriptome
a–c , Correlations of transcript expression levels (x y-axes: log-scale
TPM+1) between two 10,000-cell population replicates ( a ), two single cells
( b ), and the ‘average’ single cell and a population ( c ).
d,e , RNA-Seq read densities in single cells (

## 深度提炼

**物种**: Citrus spp.
**方法**: transcriptomics (RNA-seq), single-cell RNA-seq, ChIP-seq/qPCR, knockout/mutant
**来源**: DOI:10.1038/nature12172
**来源类型**: PDF全文 (10.1038_nature12172.pdf)

### 核心发现
1. Using cells from knockout mice, we show that variability in this module may be propagated through an interferon feedback circuit, invol- ving the transcriptional regulators Stat2 and Irf7.
2. Furthermore, we found that splicing patterns also showed previ- ously unobserved levels of heterogeneity across single cells.
3. We found substantial expression variability in overall Irf7 levels between individual cells (as reflected by the ‘constitutive’ probes; Fig.
4. We found two distinct subpopulations, clearly distin- guishable by the first principal component (PC1, 15% of the total variation; Fig.
5. In these cells, we found markedly reduced expression for both Stat2 and Irf7, as well as all other measured cluster genes (Fig.
6. We reasoned that co-variation across single cells between the mRNA levels of a transcription factor and its targets would represent a potential regula- tory interaction, and, furthermore, would suggest that heterogeneity in the regulator’s expression may underlie the variability of its targets.
7. As both Stat2 and Irf7 are targets of the interferon-signalling pathway, we stimulated and profiled BMDCs from interferon receptor knockout (Ifnr2/2) mice.
8. One compelling possibility is that upstream noise is propagated from the interferon-signalling pathway first to Stat2 and Irf7 and then to the target genes25,26.