---
title: Single-cell RNA sequencing profiles reveal cell type-specific transcriptional regulation networks conditioning fungal invasion in maize roots
created: 2026-05-28
type: concept
themes: [single-cell-spatial-omics]
- single-cell-spatial-omics
tags:
- single-cell-spatial
- papers
doi: 10.1111/pbi.14097
confidence: medium
aliases:
- Single-cell RNA sequencing profiles reveal cell type-specific transcriptional re
status: draft
updated: '2026-05-29'
title_fixed_from: Single-cell RNA sequencing profiles reveal cell type-specific transcriptional re
theme_status: mapped
theme_basis: tag+keyword

---

# Single-cell RNA sequencing profiles reveal cell type-specific transcriptional regulation networks conditioning fungal invasion in maize roots




**期刊**: 
**DOI**: [10.1111/pbi.14097](https://doi.org/10.1111/pbi.14097)
**作者**: 

## 摘要
Stalk rot caused by Fusarium verticillioides (Fv) is one of the most destructive diseases in maize production. The defence response of root system to Fv invasion is important for plant growth and development. Dissection of root cell type-specific response to Fv infection and its underlying transcription regulatory networks will aid in understanding the defence mechanism of maize roots to Fv invasion. Here, we reported the transcriptomes of 29 217 single cells derived from root tips of two maize inbred lines inoculated with Fv and mock condition, and identified seven major cell types with 21 transcriptionally distinct cell clusters. Through the weighted gene co-expression network analysis, we identified 12 Fv-responsive regulatory modules from 4049 differentially expressed genes (DEGs) that were activated or repressed by Fv infection in these seven cell types. Using a machining-learning approach, we constructed six cell type-specific immune regulatory networks by integrating Fv-induced DEGs from the cell type-specific transcriptomes, 16 known maize disease-resistant genes, five experimentally validated genes (ZmWOX5b, ZmPIN1a, ZmPAL6, ZmCCoAOMT2, and ZmCOMT), and 42 QTL or QTN predicted genes that are associated with Fv resistance. Taken together, this study provides not only a global view of maize cell fate determination during root development but also insights into the immune regulatory networks in major cell types of maize root tips at single-cell resolution, thus laying the foundation for dissecting molecular mechanisms underlying disease resistance in maize.


## 全文 (PMC)

### PERMALINK

Correspondence(Tel +86 136 9141 2318; fax 86 10 82109608; emailduancanxing@caas.cn(C.D.), Tel +86 186 0056 1850; fax +86 10 82346928; emailwanxiangyuan@ustb.edu.cn(X.W.) and Tel +86 158 1133 2686; fax +86 10 82346928; emaillongyan@ustb.edu.cn(Y.L.)) These authors contributed equally to this work. Revised 2023 Apr 24; Received 2023 Mar 9; Accepted 2023 May 29; Collection date 2023 Sep. This is an open access article under the terms of thehttp://creativecommons.org/licenses/by-nc-nd/4.0/License, which permits use and distribution in any medium, provided the original work is properly cited, the use is non‐commercial and no modifications or adaptations are made. Stalk rot caused byFusarium verticillioides(Fv) is one of the most destructive diseases in maize production. The defence response of root system toFvinvasion is important for plant growth and development. Dissection of root cell type‐specific response toFvinfection and its underlying transcription regulatory networks will aid in understanding the defence mechanism of maize roots toFvinvasion. Here, we reported the transcriptomes of 29 217 single cells derived from root tips of two maize inbred lines inoculated withFvand mock condition, and identified seven major cell types with 21 transcriptionally distinct cell clusters. Through the weighted gene co‐expression network analysis, we identified 12Fv‐responsive regulatory modules from 4049 differentially expressed genes (DEGs) that were activated or repressed byFvinfection in these seven cell types. Using a machining‐learning approach, we constructed six cell type‐specific immune regulatory networks by integratingFv‐induced DEGs from the cell type‐specific transcriptomes, 16 known maize disease‐resistant genes, five experimentally validated genes (ZmWOX5b,ZmPIN1a,ZmPAL6,ZmCCoAOMT2, andZmCOMT), and 42 QTL or QTN predicted genes that are associated withFvresistance. Taken together, this study provides not only a global view of maize cell fate determination during roo

### Yanyong Cao

Correspondence(Tel +86 136 9141 2318; fax 86 10 82109608; emailduancanxing@caas.cn(C.D.), Tel +86 186 0056 1850; fax +86 10 82346928; emailwanxiangyuan@ustb.edu.cn(X.W.) and Tel +86 158 1133 2686; fax +86 10 82346928; emaillongyan@ustb.edu.cn(Y.L.)) These authors contributed equally to this work. Revised 2023 Apr 24; Received 2023 Mar 9; Accepted 2023 May 29; Collection date 2023 Sep. This is an open access article under the terms of thehttp://creativecommons.org/licenses/by-nc-nd/4.0/License, which permits use and distribution in any medium, provided the original work is properly cited, the use is non‐commercial and no modifications or adaptations are made.

### 

Correspondence(Tel +86 136 9141 2318; fax 86 10 82109608; emailduancanxing@caas.cn(C.D.), Tel +86 186 0056 1850; fax +86 10 82346928; emailwanxiangyuan@ustb.edu.cn(X.W.) and Tel +86 158 1133 2686; fax +86 10 82346928; emaillongyan@ustb.edu.cn(Y.L.)) These authors contributed equally to this work. Revised 2023 Apr 24; Received 2023 Mar 9; Accepted 2023 May 29; Collection date 2023 Sep. This is an open access article under the terms of thehttp://creativecommons.org/licenses/by-nc-nd/4.0/License, which permits use and distribution in any medium, provided the original work is properly cited, the use is non‐commercial and no modifications or adaptations are made.


**OA PDF**: https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/pbi.14097


## 相关文献

- [[b3-L7GZnhJuEotGMug-3oD2oA]]
- [[b3-hec2f2m1kP9Y-33yozL7Bg]]
- [[xr-10-1016-j-molp-2019-04-004]]
- [[b4-A4eRtTpTuVLrP6mvHWMndA]]
- [[b5-I9J_3tEggQGIGk7z9SmwOw]]
- [[featurecounts-an-efficient-general-purpose-program-for-assigning-seque]]
- [[moderated-estimation-of-fold-change-and-dispersion-for-rna]]



## PMC 全文

**PMC ID**: PMC10440994

### Introduction
Stalk rot is one of the most devastating and prevalent diseases in maize ( Zea mays ) production worldwide, causing yield loss and deterioration of grain quality (Ye et al ., 2019 ), and the disease frequently results from a mixed invasion of two or more causal pathogens (Wang et al ., 2017 ). To establish the disease cycle, Fusarium fungi survive from one growing season to the next in soil, infested maize debris or seeds (Gai et al ., 2018 ). They may infect the root system, cause root rot early in the growing season and later grow up into the stalk with the result that stalk rot happens (Gai et al ., 2018 ; Zhang et al ., 2016 ). Fusarium verticillioides ( Fv ), an important maize pathogen that produces fumonisins and causes stalk rot and ear rot, has become one of the most aggressive causal agents of maize diseases during recent years (Liu et al ., 2019 ). Previous studies indicate that maize resistance to Gibberella stalk rot caused by F. graminearum is a quantitatively inherited trait, and ZmCCT and ZmAuxRP1 have been identified to act in different ways to confer resistance to F. graminearum infection (Wang et al ., 2017 ; Ye et al ., 2019 ). Whereas there is few study on the Fusarium stalk rot (FSR) caused by Fv in terms of interactions between Fv and its host maize plants, and molecular mechanisms underlying maize resistance to Fv invasion, which hinders the progress toward effectively controlling the disease in maize molecular breeding.
Roots are not only essential fo

## 深度提炼

**物种**: Oryza sativa, Zea mays, Triticum aestivum
**方法**: transcriptomics (RNA-seq), single-cell RNA-seq, RNAi/VIGS, overexpression, GWAS, QTL mapping
**来源**: DOI:10.1111/pbi.14097
**来源类型**: PDF全文 (10.1111_pbi.14097.pdf)

### 核心发现
1. Taken together, this study provides not only a global view of maize cell fate determination during root development but also insights into the immune regulatory networks in major cell types of maize root tips at single-cell resolution, thus laying the foundation for dissecting molecular mechanisms underlying disease resistance in maize.
2. In each of the homologous cell types, we found that 79%–95% of expressed genes were shared between B104 and Qi319 for the seven cell types upon Fv treatment and mock condition (Figure S2e,f).
3. Moreover, through integrating published QTLs and QTNs that were associated with maize Fusarium ear rot (FER) disease and other 24 diseases (pathogens), we found that 86 genes out of 195 overlapped genes among 4049 Fv-induced DEGs, previously published 85 QTL clusters, and 358 QTN clusters (Figure S5f, Table S8) were involved in Fv-responsive co-expression modules.
4. By measuring the rot symptoms and DSI of these plants, we found that the silencing of ZmPAL6, ZmCOMT, and ZmCCoAOMT2 facilitated the Fv infection in the silenced-plant roots, and caused more severe rot symptoms than those in the control roots (Figure 6d).
5. We found that the SA content was increased by Fv infection, however, its accumulation in ZmPAL6-silenced plant roots was not as intensively increased in BMV-GFP infected plant roots (Figure 6i).
6. Collectively, we established a high-resolution cell atlas of maize root tips, constructed six immune regulatory networks controlling Fv pathogenesis during maize root development, and demonstrated the signiﬁcance of scRNA-seq, comparative transcriptome, and integrated bioinformatics by combining QTL mapping and genome-wide association study (GWAS) results to dissect root response mechanisms condit
7. Collectively, Fv only spread above the RAM regions in the inoculated roots of both resistant (Qi319) and susceptible (B104) lines, demonstrating that the RAM, including stem cells and QC, is resistant to Fv invasion.
8. Taken together, seven broad populations were revealed using the t-SNE projection, and included cortex (clusters 0, 1, 6, 8, 9, 11, 12, 15, and 16), endodermis (clusters 5 and 17), the epidermis (clusters 2, 4, and 7), stele (clusters 3, 10, 14, and 20), metaxylem (cluster 19), RAM (cluster 18), and RC (cluster 13) (Figure 2g).