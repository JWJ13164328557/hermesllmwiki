---
title: Comparative Analysis of Single-Cell RNA Sequencing Methods.
created: 2026-05-28
type: concept
themes: [methods-tools, single-cell-spatial-omics]
tags: [single-cell-spatial-omics, papers]
doi: 10.1016/j.molcel.2017.01.023
confidence: medium
aliases: [Comparative Analysis of Single-Cell RNA Sequencing Methods.]
status: draft
updated: '2026-05-29'
theme_status: mapped
theme_basis: tag+keyword

---

# Comparative Analysis of Single-Cell RNA Sequencing Methods.




**期刊**: 
**DOI**: [10.1016/j.molcel.2017.01.023](https://doi.org/10.1016/j.molcel.2017.01.023)
**作者**: 

## 摘要
Single-cell RNA sequencing (scRNA-seq) offers new possibilities to address biological and medical questions. However, systematic comparisons of the performance of diverse scRNA-seq protocols are lacking. We generated data from 583 mouse embryonic stem cells to evaluate six prominent scRNA-seq methods: CEL-seq2, Drop-seq, MARS-seq, SCRB-seq, Smart-seq, and Smart-seq2. While Smart-seq2 detected the most genes per cell and across cells, CEL-seq2, Drop-seq, MARS-seq, and SCRB-seq quantified mRNA levels with less amplification noise due to the use of unique molecular identifiers (UMIs). Power simulations at different sequencing depths showed that Drop-seq is more cost-efficient for transcriptome quantification of large numbers of cells, while MARS-seq, SCRB-seq, and Smart-seq2 are more efficient when analyzing fewer cells. Our quantitative comparison offers the basis for an informed choice among six prominent scRNA-seq methods, and it provides a framework for benchmarking further improvements of scRNA-seq protocols.



**OA PDF**: http://repositori.upf.edu/bitstream/10230/34928/1/guillaumet_molcel_comp.pdf


## 相关文献

- [[b3-L7GZnhJuEotGMug-3oD2oA]]
- [[b3-hec2f2m1kP9Y-33yozL7Bg]]
- [[xr-10-1016-j-molp-2019-04-004]]
- [[b4-A4eRtTpTuVLrP6mvHWMndA]]
- [[b5-I9J_3tEggQGIGk7z9SmwOw]]
- [[featurecounts-an-efficient-general-purpose-program-for-assigning-seque]]
- [[moderated-estimation-of-fold-change-and-dispersion-for-rna]]


## 深度提炼

**物种**: Citrus spp.
**方法**: transcriptomics (RNA-seq), single-cell RNA-seq
**来源**: DOI:10.1016/j.molcel.2017.01.023
**来源类型**: PDF全文 (10.1016_j.molcel.2017.01.023.pdf)

### 核心发现
1. For the four UMI methods, we calculated the number of UMIs per library, and we found that libraries that have more than twice the mean total UMI count can be readily identiﬁed (Figure S1C).
2. However, we found that genes speciﬁc to Smart-seq2 and Smart-seq/C1 map as well to 30 ends as genes with similar length distribution that are not speciﬁcally detected by full-length methods (Figure S3B).
3. In summary, we processed and ﬁltered our data so that we ended up with a total of 583 high-quality scRNA-seq libraries that could be used for a fair comparison of the sensitivity, accu- racy, precision, power, and efﬁciency of the methods.
4. In summary, we ﬁnd that Smart-seq2 is the most sensitive method, as it detects the highest number of genes per cell and the most genes in total across cells and has the most even coverage across transcripts.
5. In summary, Smart-seq2 detects the common set of 13,361 genes in more cells than the UMI methods, but it has, as ex- pected, more ampliﬁcation noise than the UMI-based methods.
6. In summary, SCRB-seq is the most powerful method at one million reads and half a million reads, but CEL- seq2/C1 is the most powerful method at a sequencing depth of 250,000 reads.
7. In summary, we ﬁnd that Drop-seq, SCRB-seq, and MARS-seq are the most cost-effective methods, closely followed by Smart-seq2, if using an in-house-produced transposase.
8. Notably, CEL-seq2/C1 and MARS-seq showed a steeper slope at low sequencing depths than both Drop-seq and SCRB-seq, poten- tially due to a less biased ampliﬁcation by in vitro transcription.