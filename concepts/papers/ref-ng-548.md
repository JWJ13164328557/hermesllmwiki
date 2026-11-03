---
title: Variance component model to account for sample structure in genome-wide association studies
created: 2026-05-28
type: concept
themes: [genomics-evolution, methods-tools]
- methods-tools
tags:
- genomics-evolution
- papers
doi: 10.1038/ng.548
confidence: medium
aliases:
- Variance component model to account for sample structure in genome-wide associat
status: draft
updated: '2026-05-29'
title_fixed_from: Variance component model to account for sample structure in genome-wide associat
theme_status: mapped
theme_basis: tag+keyword

---

# Variance component model to account for sample structure in genome-wide association studies




**期刊**: 
**DOI**: [10.1038/ng.548](https://doi.org/10.1038/ng.548)
**作者**: 

## 摘要
Although genome-wide association studies (GWASs) have identified numerous loci associated with complex traits, imprecise modeling of the genetic relatedness within study samples may cause substantial inflation of test statistics and possibly spurious associations. Variance component approaches, such as efficient mixed-model association (EMMA), can correct for a wide range of sample structures by explicitly accounting for pairwise relatedness between individuals, using high-density markers to model the phenotype distribution; but such approaches are computationally impractical. We report here a variance component approach implemented in publicly available software, EMMA eXpedited (EMMAX), that reduces the computational time for analyzing large GWAS data sets from years to hours. We apply this method to two human GWAS data sets, performing association analysis for ten quantitative traits from the Northern Finland Birth Cohort and seven common diseases from the Wellcome Trust Case Control Consortium. We find that EMMAX outperforms both principal component analysis and genomic control in correcting for sample structure.


## 全文 (PMC)

### PERMALINK

Correspondence should be addressed to C.S. (sabatti@stanford.edu) or E.E. (eeskin@cs.ucla.edu) These authors contributed equally to this work. Although genome-wide association studies (GWASs) have identified numerous loci associated with complex traits, imprecise modeling of the genetic relatedness within study samples may cause substantial inflation of test statistics and possibly spurious associations. Variance component approaches, such as efficient mixed-model association (EMMA), can correct for a wide range of sample structures by explicitly accounting for pairwise relatedness between individuals, using high-density markers to model the phenotype distribution; but such approaches are computationally impractical. We report here a variance component approach implemented in publicly available software, EMMA eXpedited (EMMAX), that reduces the computational time for analyzing large GWAS data sets from years to hours. We apply this method to two human GWAS data sets, performing association analysis for ten quantitative traits from the Northern Finland Birth Cohort and seven common diseases from the Wellcome Trust Case Control Consortium. We find that EMMAX outperforms both principal component analysis and genomic control in correcting for sample structure. GWASs may utilize either case-control cohorts to test for associations with diseases or population cohorts to identify associations with quantitative traits. In both cases, it is assumed that the cohorts consist of unrelated individuals that share the same population background, although this may not hold in practice for cohorts used in many current GWASs. The presence of related individuals within a study sample results in sample structure, a term that encompasses population stratification and hidden relatedness. Population stratification refers to the inclusion of individuals from different populations within the same study sample. Hidden relatedness refers to the presence of unknown genetic relationships betwee

### Hyun Min Kang

Correspondence should be addressed to C.S. (sabatti@stanford.edu) or E.E. (eeskin@cs.ucla.edu) These authors contributed equally to this work.

### 

Correspondence should be addressed to C.S. (sabatti@stanford.edu) or E.E. (eeskin@cs.ucla.edu) These authors contributed equally to this work.

### AUTHOR CONTRIBUTIONS

AUTHOR CONTRIBUTIONSH.M.K., J.H.S., C.S. and E.E. designed the methods and experiments; H.M.K., J.H.S., S.K.S., S.-y.K., N.B.F., C.S. and E.E. jointly analyzed the NFBC66 data set; H.M.K., J.H.S., N.A.Z., C.S. and E.E. jointly analyzed the WTCCC data set; H.M.K., J.H.S., S.K.S., N.B.F., C.S. and E.E. wrote the manuscript; all authors contributed their critical reviews of the manuscript during its preparation. Note: Supplementary information is available on the Nature Genetics website. COMPETING FINANCIAL INTERESTSThe authors declare no competing financial interests.


**OA PDF**: http://deepblue.lib.umich.edu/bitstream/2027.42/147866/3/gepi22175.pdf


## 相关文献

- [[b3-L7GZnhJuEotGMug-3oD2oA]]
- [[b3-hec2f2m1kP9Y-33yozL7Bg]]
- [[xr-10-1016-j-molp-2019-04-004]]
- [[b4-A4eRtTpTuVLrP6mvHWMndA]]
- [[b5-I9J_3tEggQGIGk7z9SmwOw]]
- [[featurecounts-an-efficient-general-purpose-program-for-assigning-seque]]
- [[moderated-estimation-of-fold-change-and-dispersion-for-rna]]


## 深度提炼

**物种**: Plant (unspecified)
**方法**: GWAS
**来源**: DOI:10.1038/ng.548
**来源类型**: PDF全文 (10.1038_ng.548.pdf)

### 核心发现
1. We report here a variance component approach implemented in publicly available software, EMMA eXpedited (EMMAX), that reduces the computational time for analyzing large GWAS data sets from years to hours.