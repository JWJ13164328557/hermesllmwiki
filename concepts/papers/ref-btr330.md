---
title: 变体调用格式和VCFtools。
created: 2026-05-28
type: concept
themes: [methods-tools]
- genomics-evolution
- methods-tools
tags:
- methods-tools
- papers
doi: 10.1093/bioinformatics/btr330
confidence: medium
aliases:
- 变体调用格式和VCFtools。
status: draft
updated: '2026-05-29'
title_en: The variant call format and VCFtools
theme_status: mapped
theme_basis: tag

---

# The variant call format and VCFtools




**期刊**: 
**DOI**: [10.1093/bioinformatics/btr330](https://doi.org/10.1093/bioinformatics/btr330)
**作者**: 

## 摘要


**Summary**  The variant call format (VCF) is a generic format for storing DNA polymorphism data such as SNPs, insertions, deletions and structural variants, together with rich annotations. VCF is usually stored in a compressed manner and can be indexed for fast data retrieval of variants from a range of positions on the reference genome. The format was developed for the 1000 Genomes Project, and has also been adopted by other projects such as UK10K, dbSNP and the NHLBI Exome Project. VCFtools is a software suite that implements various utilities for processing VCF files, including validation, merging, comparing and also provides a general Perl API.

**Availability**  http://vcftools.sourceforge.net



⚠️ 全文需VPN/机构访问


## 相关文献

- aba-biosynthesis-stress
- [[alfalfa-anther-sc-atlas]]
- [[arabidopsis-root-sc-atlas-plantcell]]
- [[arabidopsis-root-sc-atlas-review]]
- [[arabidopsis-sam-scrna]]
- [[b3--bs1tAYpaCxa0fWZ49R6kw]]
- [[b3-9WavxKoXaOzbDzGmHSgUqw]]



## PMC 全文


**来源类型**: PMC全文
**PMC ID**: PMC3137218

### Abstract
Summary: The variant call format (VCF) is a generic format for storing DNA polymorphism data such as SNPs, insertions, deletions and structural variants, together with rich annotations. VCF is usually stored in a compressed manner and can be indexed for fast data retrieval of variants from a range of positions on the reference genome. The format was developed for the 1000 Genomes Project, and has also been adopted by other projects such as UK10K, dbSNP and the NHLBI Exome Project. VCFtools is a software suite that implements various utilities for processing VCF files, including validation, merging, comparing and also provides a general Perl API.
Availability: http://vcftools.sourceforge.net

### 1 INTRODUCTION
One of the main uses of next-generation sequencing is to discover variation among large populations of related samples. Recently, a format for storing next-generation read alignments has been standardized by the SAM/BAM file format specification ( Li et al. , 2009 ). This has significantly improved the interoperability of next-generation tools for alignment, visualization and variant calling. We propose the variant call format (VCF) as a standardized format for storing the most prevalent types of sequence variation, including SNPs, indels and larger structural variants, together with rich annotations. The format was developed with the primary intention to represent human genetic variation, but its use is not restricted to diploid genomes and can be used in different contexts as well. Its flexibility and user extensibility allows representation of a wide variety of genomic variation with respect to a single reference sequence.

### 3 CONCLUSIONS
We describe a generic format for storing the most prevalent types of sequence variation. The format is highly flexible, and can be adapted to store a wide variety of information. It has already been adopted by a number of large-scale projects, and is supported by an increasing number of software tools.
Funding : Medical Research Council, UK; British Heart Foundation (grant RG/09/012/28096); Wellcome Trust (grants 090532/Z/09/Z and 075491/Z/04); National Human Genome Research Institute (grants 54 HG003067, R01 HG004719 and U01 HG005208); Intramural Research Program of the National Institutes of Health, the National Library of Medicine.

## 深度提炼

**物种**: Medicago spp.
**方法**: computational method
**来源**: DOI:10.1093/bioinformatics/btr330
**来源类型**: PMC全文
**文本来源**: NCBI PMC HTML (cleaned)

### 核心发现
_（全文信号句不足）_