title: MUSCLE: multiple sequence alignment with high accuracy and high throughput.
created: 2026-05-28
type: concept
themes: [methods-tools]
tags: [#metabolism-np, papers]
doi: 10.1093/nar/gkh340
confidence: medium
aliases: ["MYMEMORY WARNING: YOU USED ALL AVAILABLE FREE TRANSLATIONS FOR TODAY. NEXT AVAILABLE IN  08 HOURS 46 MINUTES 07 SECONDS VISIT HTTPS://MYMEMORY.TRANSLATED.NET/DOC/USAGELIMITS.PHP TO TRANSLATE MORE"]
aliases_extra: ["MYMEMORY WARNING: YOU USED ALL AVAILABLE FREE TRANSLATIONS FOR TODAY. NEXT AVAILABLE IN  08 HOURS 46 MINUTES 28 SECONDS VISIT HTTPS://MYMEMORY.TRANSLATED.NET/DOC/USAGELIMITS.PHP TO TRANSLATE MORE"]
aliases_extra: ["MYMEMORY WARNING: YOU USED ALL AVAILABLE FREE TRANSLATIONS FOR TODAY. NEXT AVAILABLE IN  08 HOURS 44 MINUTES 46 SECONDS VISIT HTTPS://MYMEMORY.TRANSLATED.NET/DOC/USAGELIMITS.PHP TO TRANSLATE MORE"]
aliases_extra: ["MYMEMORY WARNING: YOU USED ALL AVAILABLE FREE TRANSLATIONS FOR TODAY. NEXT AVAILABLE IN  08 HOURS 46 MINUTES 18 SECONDS VISIT HTTPS://MYMEMORY.TRANSLATED.NET/DOC/USAGELIMITS.PHP TO TRANSLATE MORE"]
aliases_extra: ["MYMEMORY WARNING: YOU USED ALL AVAILABLE FREE TRANSLATIONS FOR TODAY. NEXT AVAILABLE IN  08 HOURS 46 MINUTES 21 SECONDS VISIT HTTPS://MYMEMORY.TRANSLATED.NET/DOC/USAGELIMITS.PHP TO TRANSLATE MORE"]
aliases_extra: ["MUSCLE: multiple sequence alignment high accuracy 和 high throughput."]
aliases_extra: ["MYMEMORY WARNING: YOU USED ALL AVAILABLE FREE TRANSLATIONS FOR TODAY. NEXT AVAILABLE IN  08 HOURS 42 MINUTES 48 SECONDS VISIT HTTPS://MYMEMORY.TRANSLATED.NET/DOC/USAGELIMITS.PHP TO TRANSLATE MORE"]
aliases_extra: ["MYMEMORY WARNING: YOU USED ALL AVAILABLE FREE TRANSLATIONS FOR TODAY. NEXT AVAILABLE IN  08 HOURS 45 MINUTES 31 SECONDS VISIT HTTPS://MYMEMORY.TRANSLATED.NET/DOC/USAGELIMITS.PHP TO TRANSLATE MORE"]
aliases_extra: ["MYMEMORY WARNING: YOU USED ALL AVAILABLE FREE TRANSLATIONS FOR TODAY. NEXT AVAILABLE IN  03 HOURS 27 MINUTES 45 SECONDS VISIT HTTPS://MYMEMORY.TRANSLATED.NET/DOC/USAGELIMITS.PHP TO TRANSLATE MORE"]
aliases_extra: ["肌肉：多序列对齐，高精度和高通量。"]
aliases_extra: ["MUSCLE: multiple sequence alignment with high accuracy and high throughput."]
status: draft
updated: "2026-05-29"

# MUSCLE: multiple sequence alignment with high accuracy and high throughput.




**期刊**: 
**DOI**: [10.1093/nar/gkh340](https://doi.org/10.1093/nar/gkh340)
**作者**: 

## 摘要
We describe MUSCLE, a new computer program for creating multiple alignments of protein sequences. Elements of the algorithm include fast distance estimation using kmer counting, progressive alignment using a new profile function we call the log-expectation score, and refinement using tree-dependent restricted partitioning. The speed and accuracy of MUSCLE are compared with T-Coffee, MAFFT and CLUSTALW on four test sets of reference alignments: BAliBASE, SABmark, SMART and a new benchmark, PREFAB. MUSCLE achieves the highest, or joint highest, rank in accuracy on each of these sets. Without refinement, MUSCLE achieves average accuracy statistically indistinguishable from T-Coffee and MAFFT, and is the fastest of the tested methods for large numbers of sequences, aligning 5000 sequences of average length 350 in 7 min on a current desktop computer. The MUSCLE program, source code and PREFAB test data are freely available at http://www.drive5. com/muscle.


## 全文 (PMC)

### PERMALINK

Received 2004 Jan 19; Revised 2004 Jan 30; Accepted 2004 Feb 24; Issue date 2004. We describe MUSCLE, a new computer program for creating multiple alignments of protein sequences. Elements of the algorithm include fast distance estimation usingkmer counting, progressive alignment using a new profile function we call the log-expectation score, and refinement using tree-dependent restricted partitioning. The speed and accuracy of MUSCLE are compared with T-Coffee, MAFFT and CLUSTALW on four test sets of reference alignments: BAliBASE, SABmark, SMART and a new benchmark, PREFAB. MUSCLE achieves the highest, or joint highest, rank in accuracy on each of these sets. Without refinement, MUSCLE achieves average accuracy statistically indistinguishable from T-Coffee and MAFFT, and is the fastest of the tested methods for large numbers of sequences, aligning 5000 sequences of average length 350 in 7 min on a current desktop computer. The MUSCLE program, source code and PREFAB test data are freely available athttp://www.drive5.com/muscle. Multiple alignments of protein sequences are important in many applications, including phylogenetic tree estimation, structure prediction and critical residue identification. The most natural formulation of the computational problem is to define a model of sequence evolution that assigns probabilities to elementary sequence edits and seeks a most probable directed graph in which edges represent edits and terminal nodes are the observed sequences. No tractable method for finding such a graph is known. A heuristic alternative is to seek a multiple alignment that optimizes the sum of pairs (SP) score, i.e. the sum of pairwise alignment scores. Optimizing the SP score is NP complete (1) and can be achieved by dynamic programming with time and space complexity O(LN) in the sequence lengthLand number of sequencesN(2). A more popular strategy is the progressive method (3,4), which first estimates a tree and then constructs a pairwise alignment of t

### Robert C Edgar

Received 2004 Jan 19; Revised 2004 Jan 30; Accepted 2004 Feb 24; Issue date 2004.

### 

Received 2004 Jan 19; Revised 2004 Jan 30; Accepted 2004 Feb 24; Issue date 2004.


**OA PDF**: https://academic.oup.com/nar/article-pdf/32/5/1792/7055030/gkh340.pdf


## 相关文献

- [[aba-biosynthesis-stress]]
- [[alfalfa-cadmium-sc-multiomics]]
- [[andrographis-msi-sc-spatial]]
- [[b3-9WavxKoXaOzbDzGmHSgUqw]]
- [[b3-BGiBJfPQalD0XaTAW6WgjQ]]
- [[b3-G2N-JJNNVwoyPpAiZEWa8w]]
- [[b3-Ke_NSLIGVqOSAUr7v-xJ6A]]


## 深度提炼

**物种**: Coffea spp., Ficus carica, Rosa spp.
**方法**: molecular biology / biochemistry
**来源**: DOI:10.1093/nar/gkh340
**来源类型**: PDF全文 (10.1093_nar_gkh340.pdf)

### 核心发现
1. (8)], we found that T-Coffee was unable to align more than approximately 102 sequences of typical length on a current desktop computer.