---
title: Scalable multiplexed machine learning gas sensor chips for food classification.
created: 2026-06-20
type: concept
themes: [methods-tools]
tags: [papers]
doi: 10.1126/sciadv.aec7965
confidence: moderate
source: openalex
status: pollution
theme_status: mapped
theme_basis: keyword

---

# Scalable multiplexed machine learning gas sensor chips for food classification.

## 论文信息
- **期刊**: Science Advances (2026)
- **DOI**: [10.1126/sciadv.aec7965](https://doi.org/10.1126/sciadv.aec7965)
- **作者**: Carla Bassil, Kichul Lee, Xun Liao, Divya Krishnan, Yifei Zhan
- **来源**: openalex
- **概念**: Computer science, Scalability, Multiplexing, Artificial intelligence, Chip

## 摘要
Multiplexed gas sensor arrays combined with machine learning have unlocked previously inaccessible applications for scent-based sensing. Current platforms are limited by overlapping sensing materials with similar compositions, leading to highly correlated responses, or multistep deposition processes that hinder scalability. In this work, we developed a 16-element monolithic chip with fully distinct sensing layers, enabling a truly heterogeneous array. The system consists of highly sensitive carbon nanotube field effect transistors that are functionalized through a single-step microdispensing method compatible with automated pipetting systems. The resulting chip produces characteristic signal patterns in response to object-specific scent profiles and, when combined with machine learning algorithms, can perform automated object identification. We demonstrate the classification of 16 different objects, including food spoilage and nut allergens, with a 92.6% overall prediction accuracy.

> [!note] 全文去重
> 本页原始抓取在重试循环中重复追加了同一份 PMC 全文 135 次，已折叠为最长的一份（31181 字符）。原始文件见备份。

## PMC 全文

**来源**: PMC PMC13274616
**下载日期**: 2026-08-23

### Full Text

Scalable multiplexed machine learning gas sensor chips for food classification - PMC

### Carla Bassil
1 Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, CA, USA.
2 Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, CA, USA.
3 Berkeley Sensor and Actuator Center, University of California, Berkeley, CA, USA.
Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Project administration, Software, Supervision, Validation, Visualization, Writing - original draft, Writing - review &amp; editing

### Kichul Lee
1 Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, CA, USA.
4 Department of Mechanical Engineering, KAIST, Daejeon 34141, Republic of Korea.
Data curation, Formal analysis, Investigation, Software, Validation, Visualization, Writing - original draft, Writing - review &amp; editing

### Xun Liao
1 Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, CA, USA.
2 Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, CA, USA.
Data curation, Formal analysis, Investigation, Software, Validation

### Divya Krishnan
1 Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, CA, USA.
2 Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, CA, USA.
Data curation, Formal analysis, Investigation, Software, Validation
Find articles by Divya Krishnan

### Yifei Zhan
1 Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, CA, USA.
2 Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, CA, USA.
3 Berkeley Sensor and Actuator Center, University of California, Berkeley, CA, USA.
Formal analysis, Methodology, Software, Writing - review &amp; editing
1, 2, 3 , Theodorus Jonathan Wijaya

### Theodorus Jonathan Wijaya
1 Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, CA, USA.
2 Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, CA, USA.
3 Berkeley Sensor and Actuator Center, University of California, Berkeley, CA, USA.
Methodology, Writing - review &amp; editing
Find articles by Theodorus Jonathan Wijaya

### Edward Hester
1 Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, CA, USA.

### Minhyun Kim
5 Department of Materials Science and Engineering, KAIST, Daejeon 34141, Republic of Korea.

### Il-Doo Kim
5 Department of Materials Science and Engineering, KAIST, Daejeon 34141, Republic of Korea.

### Inkyu Park
4 Department of Mechanical Engineering, KAIST, Daejeon 34141, Republic of Korea.
Conceptualization, Funding acquisition, Project administration, Resources, Supervision, Writing - review &amp; editing

### Ali Javey
1 Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, CA, USA.
2 Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, CA, USA.
3 Berkeley Sensor and Actuator Center, University of California, Berkeley, CA, USA.
6 Kavli Energy NanoScience Institute, Berkeley, CA, USA.
Conceptualization, Funding acquisition, Methodology, Project administration, Supervision, Validation, Writing - review &amp; editing
Copyright and License information
1 Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, CA, USA.
2 Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, CA, USA.
3 Berkeley Sensor and Actuator Center, University of California, Berkeley, CA, USA.
4 Department of Mechanical Engineering, KAIST, Daejeon 34141, Republic of Korea.
5 Department of Materials Science and Engineering, KAIST, Daejeon 34141, Republic of Korea.
6 Kavli Energy NanoScience Institute, Berkeley, CA, USA.
* Corresponding author. Email: inkyu@kaist.ac.kr (I.P.);
* Corresponding author. Email: ajavey@berkeley.edu (A.J.)
† These authors equally contributed to this work.
Carla Bassil : Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Project administration, Software, Supervision, Validation, Visualization, Writing - original draft, Writing - review &amp; editing
Kichul Lee : Data curation, Formal analysis, Investigation, Software, Validation, Visualization, Writing - original draft, Writing - review &amp; editing
Xun Liao : Data curation, Formal analysis, Investigation, Software, Validation
Divya Krishnan : Data curation, Formal analysis, Investigation, Software, Validation
Yifei Zhan : Formal analysis, Methodology, Software, Writing - review &amp; editing
Theodorus Jonathan Wijaya : Methodology, Writing - review &amp; editing
Inkyu Park : Conceptualization, Funding acquisition, Project administration, Resources, Supervision, Writing - review &amp

### Abstract
Multiplexed gas sensor arrays combined with machine learning have unlocked previously inaccessible applications for scent-based sensing. Current platforms are limited by overlapping sensing materials with similar compositions, leading to highly correlated responses, or multistep deposition processes that hinder scalability. In this work, we developed a 16-element monolithic chip with fully distinct sensing layers, enabling a truly heterogeneous array. The system consists of highly sensitive carbon nanotube field effect transistors that are functionalized through a single-step microdispensing method compatible with automated pipetting systems. The resulting chip produces characteristic signal patterns in response to object-specific scent profiles and, when combined with machine learning algorithms, can perform automated object identification. We demonstrate the classification of 16 different objects, including food spoilage and nut allergens, with a 92.6% overall prediction accuracy.

### INTRODUCTION
Scent is composed of complex mixtures of gas molecules including volatile organic compounds (VOCs), a class of chemicals that easily evaporate at room temperature ( 1 , 2 ). Gas profiles can inform us of the identity or presence of objects and their status. For example, most food products can be identified by their scent, and, over time, that scent profile evolves because of the volatiles released from bacterial metabolization and cellular processes ( 3 – 5 ). Capturing and making use of these gas composition data are heavily aided by large, multiplexed sensor arrays combined with machine learning (ML) ( 6 , 7 ). Currently, most single-chip gas detection systems rely on only 2 to 10 different sensors, and integrating multiple devices fabricated on separate chips introduces wiring complexity and bulky form factors ( 8 – 10 ). High-throughput evaporation methods have allowed for larger arrays; however, neighboring sensors share similar materials, resulting in overlapping responses ( 11 , 12 ). Further, most studies have relied on metal oxide semiconductors (MOSs) as the gas-sensitive layer, which typically requires high-temperature operation, restricting the platform to heat-tolerant materials ( 13 – 16 ). Achieving robust classification accuracy for a wide range of applications requires both many sensors and the use of wholly distinct sensing materials to generate diverse, nonoverlapping signal patterns.

### Functionalized CNT-FET arrays for ML-based food classification
Multiplexed 4 × 4 gas sensor arrays are developed by fabricating CNT-FET devices with gas-sensitive materials deposited on top of the channel ( Fig. 1A and fig. S1). Sixteen materials were downselected and individually optimized for solution processing techniques, following literature data mining of previously demonstrated VOC-sensitive layers ( Fig. 1B ) ( 20 – 24 ). The array uses chemical and electronic diversity, incorporating four primary material classes: conductive polymers ( 22 , 25 , 26 ), porphyrins ( 24 , 27 ), organic semiconductors ( 28 – 31 ), and metal oxides ( 32 – 34 ). These film selections cause the variations observed in the I D versus V G characteristics across the array (fig. S2). This deliberate heterogeneity allows each sensor to interact differently to the same gas molecules, eliciting distinct response signals. The diversity in sensing behavior, rather than specificity toward any single analyte, serves as the informational foundation for ML-assisted object discrimination. This broad chemical coverage is required because identification of everyday foods involves decoding complex mixtures of gases that no single sensor material can distinguish. A series of solvents, concentrations, and drying temperatures were tested to refine film uniformity and reduce coffee-ring effects over the sensing area. The materials were microdispensed in one step over a custom laser-cut, single-sided adhesive mask, enabling a scalable process that can be easily automated using robotic pipetting systems ( Fig. 1C ). Figure 1D depicts an optical image of the full 7.5 mm–by–7.5 mm chip following solvent evaporation and mask removal, showing zero leakage of functional agents between adjacent sensors. We highlight indium tin oxide (ITO) dispersion in Fig. 1E , depicting homogeneous coverage of the film over the entire device channel.
Fig. 1. Overview of this study.
( A ) Single-device cross-sectional structure with arrows depicting possible current pathways. SWNT, singl

### Gas performance of ML-SCENT platform
ML-SCENT was tested for durability and repeatability over the course of 2 days using the walnut VOC scent profile (fig. S4A). Figure S4B depicts four pulsed exposures to 5 g of freshly chopped walnuts taken at 15.5-hour intervals, overlaid and normalized to the first-pulse baseline. The sensors show uniformity in both response magnitude and kinetics, indicating that these chips can be operated continuously for several days without requiring recalibration.
To characterize concentration dependency, we used varying quantities of chopped walnuts (0.05, 0.5, and 5 g) as a proxy for increasing VOC headspace concentration. Figure S5A illustrates the dynamic sensor responses across these conditions, while fig. S5B highlights the logarithmic relationship between sample mass and signal magnitude at the 120-s mark. While sensors S3 (PANI) and S13 (ITO) exhibited negligible sensitivity to these specific VOCs, the remaining 14 sensors showed distinct, concentration-dependent responses with signal magnitude scaling predictably with object quantity.
All real-food objects are expected to naturally release moisture, which becomes part of the overall gaseous headspace mixture. Hence, we characterized the effect of pure humidity to understand response trends and moisture susceptibility (fig. S6). We found that S2 (PEDOT:PSS HTL Solar) was the most reactive to moisture, while S3, S8, and S13 (PANI, pentacene, and ITO, respectively) were least affected. Porous materials such as S4 to S6 and S14 to S15 (porphyrin and Bi-In 2 O 3 variants) displayed a higher humidity tolerance than S16 (pristine CNT), likely a result of physically blocking water vapor diffusion into the CNT matrix. Across all sensors, an initial “spike” was observed in the response profile. This can be attributed to the accumulation of water vapor in the headspace of the Erlenmeyer flask, to which the sensor is momentarily exposed to before reaching a lower steady-state response by the 120-s mark. A similar, albeit less p

### Data preparation and ML implementation
The time-series data underwent preprocessing before introduction to the ML model. Since the data was originally collected at a rate of 0.25 Hz, it was resampled at 1-s intervals using interpolation that preserved the transient shape of the original data. The raw measurements were segmented into 280-s datasets, each consisting of 30-s baseline, 95-s gas exposure, and 155-s recovery ( Fig. 3A ). The recovery period exceeded the t 10 of all sensing films, minimizing carryover effects between measurements. Each dataset was normalized to the baseline at 30 s, and the first pulse was omitted to remove initialization artifacts. The 19 remaining datasets were then randomly split into a 13:3:3 ratio, separated for training, validation, and testing, respectively ( Fig. 3B ). For clarity and ease of understanding, from Fig. 3C onward, we present the preprocessing procedure using only one sensor and a single-gas exposure cycle as an example.
Fig. 3. Workflow of data preprocessing and model training in this study.
( A ) Data collection using 16 sensors simultaneously, repeated for 20 cycles across multiple objects (first pulse removed to mitigate initialization effects). ( B ) Data splitting into training, validation, and test sets in a 13:3:3 ratio after excluding the first cycle. ( C ) Data preprocessing by applying a sliding window to the 280-s 1D signals; both 170- and 280-s windows were fed into the model. ( D ) Prediction of the object with the highest probability after passing through three 1D convolutional layers, followed by an FC layer. Within these partitioned data buckets, a sliding window of 170 s with 1-s shifts was applied to generate 111 additional datasets, corresponding to all possible 170-s windows within the 280-s cycle ( Fig. 3C-i ). In addition, the entire 280-s cycle was treated as one dataset, resulting in a total of 112 datasets per gas pulse ( Fig. 3C-ii and iii ). Using a window size smaller than the full dataset allows the CNN to focus specifically on

### Inter- and intracategory object classification results
Here, we demonstrate our ML-SCENT for use in food safety. According to the Centers for Disease Control and Prevention, approximately 48 million Americans suffer from foodborne illnesses each year ( 59 ). Foodborne bacteria emit characteristic gases as they metabolize organic products for which gas sensors can be developed and trained to detect. In this study, an ML-SCENT chip was exposed to the gaseous headspace of 15 g of raw chicken, 24 g of boiled egg, and 75 ml of whole milk in their safe-to-eat state and then subsequently 1 and 2 days after being left out at room temperature. A second chip was prepared to further investigate the utility of our platform to discriminate between 3 g of nut varieties (walnut, hazelnut, cashew, and peanut), which are listed among the Food and Drug Administration’s top 9 food allergen categories in the United States. To our knowledge, this is the first demonstration of a gas sensor array being used as a method to detect the presence of different nut allergens. Last, to evaluate intercategorical discrimination using the same chip we added 2 g of freeze-dried fruits (blueberries, strawberries, and bananas) to the object repository.
We trained a single model on sensor response data collected from all tested objects ( Fig. 2E and figs. S12 and S13). This model, demonstrated in Fig. 4 , resulted in a 92.6% overall accuracy, which was calculated by dividing the number of correct predictions by the total number of predictions in the dataset. The largest confusion arose between hazelnut and peanut VOCs, indicating some cross-over between nut odorants or shared dominant compounds that elicit a similar sensor response. The prediction mistakes between 48-hour spoiled boiled egg and raw chicken again suggest similar gaseous compound development between the two foods, likely due to increased levels of amines, sulfides, and thiols. The confusion matrix results demonstrate that our platform can near-perfectly discriminate between intercategory obje

### Application-specific models for food spoilage and nut allergen detection
We address the issue of intracategorical confusion by training application-specific models for the food spoilage and nut categories. Using the same food spoilage data as before, Fig. 5A depicts the prediction accuracy for raw chicken, boiled egg, and whole milk. Here, we can see the model effectively predicts which food and spoilage state each gas profile represents, with an overall accuracy of 99.0%. When the training set is restricted to just food spoilage objects, the model can properly extract and highlight the features seen in Fig. 2E and fig. S12, resulting in near-perfect classification.
Fig. 5. Confusion matrices for two separate applications trained on different ML models.

### Optimizing sensor count
Classification accuracy is expected to rise as additional sensors are added to the array. Here, we randomly selected a subset of sensors to test how sensor count affects model prediction accuracy across all 16 objects. Three random sensor groupings were used for each subset, and their SDs are depicted in Fig. 6A . Performance rose from 49.9 to 92.6% as additional sensors were included. As expected, the increasing trend eventually saturated, and there was a point at which adding more sensors no longer had a significant effect on the outcome.
Fig. 6. Empirical and theoretical assessment of model accuracy and number of identifiable objects as a function of the number of sensors in an array.

### Functional material preparation
Functionalized materials for 15 sensors (excluding the pristine CNT matrix on sensor 16) were optimized for drop-casting compatibility.
1) Sensors 1 and 2: PEDOT:PSS HTL Solar (1:2.5, w/w) and AI4083 (1:6, w/w) were purchased from Ossila and prepared as a 25% (v/v) H 2 O solution. The solution was briefly vortexed and dispensed immediately. The relative ratios of PEDOT and PSS in these two formulations allow for differences in conductivity, acidity, and film composition.
2) Sensor 3: PANI (weight-average molecular weight &gt; 15,000) powder was purchased from Sigma-Aldrich and prepared in a dimethyl sulfoxide (DMSO) solution (50 mg/ml) stirred at 60°C overnight, followed by filtration through a 5-μm pore size.
3) Sensors 4 to 6: 5,10,15,20-(Tetraphenyl)porphyrin (H 2 TPP), 2,3,7,8,12,13,17,18-(octaethyl)porphyrin (OEP), and copper(II) 5,10,15,20-(tetraphenyl)porphyrin (CuTPP) were purchased from PorphyChem and dissolved in a 4.4 mM dichloromethane solution. All porphyrins were stirred in solvent at 50°C for 4 hours.
4) Sensor 7: 4,4′-Cyclohexylidenebis[ N , N -bis(4-methylphenyl) benzenamine] (TAPC) was purchased from Osilla, dissolved in a chlorobenzene solution (10 mg/ml), and stirred at 50°C for 2 hours.
5) Sensor 8: Poly(9,9-di- n -octylfluorenyl-2,7-diyl) (PFO) and pentacene were purchased from Luminescence Technology Corporation and dissolved together in a 1,2-dichlorobenzene (oDCB) solution (15 and 0.3 mg/ml), respectively. Pentacene:PFO was stirred in solvent at 150°C overnight.
6) Sensor 9: Poly[(2,6-(4,8-bis(5-(2-ethylhexyl)-4-fluorothiophen-2-yl)-benzo[1,2-b:4,5-b’]dithiophene))-alt-(5,5-(1’,3’-di-2-thienyl-5’,7’-bis(2-ethylhexyl)benzo[1’,2’-c:4’,5’-c’]dithiophene-4,8-dione))] (PM6) was purchased from 1-Material, prepared in a chloroform solution (0.9 mg/ml), and stirred at 50°C for 4 hours.
7) Sensor 10: PCBM was purchased from Solaris Chem and dissolved in a oDCB solution (90 mg/ml) stirred at 60°C overnight, followed by filtration through a 5-μm pore s

### Acknowledgments
We acknowledge N. Davis for work in laboratory infrastructure that supported the collection of the humidity data in this paper.

### This PDF file includes:
sciadv.aec7965_sm.pdf (4.6MB, pdf)

### REFERENCES
Sensors for volatile organic compounds. ACS Nano
[ DOI ] [ PubMed ] [ Google Scholar ]
2. Zhou X., Zhou X., Wang C., Zhou H.,
Environmental and human health impacts of volatile organic compounds: A perspective review. Chemosphere
[ DOI ] [ PubMed ] [ Google Scholar ]
3. Phan N.-T., Kim K.-H., Jeon E.-C., Kim U.-H., Sohn J. R., Pandey S. K.,
Analysis of volatile organic compounds released during food decaying processes. Environ. Monit. Assess.
[ DOI ] [ PubMed ] [ Google Scholar ]
4. Harris N., Gonzalez Viejo C., Barnes C., Pang A., Fuentes S.,
Wine quality assessment for Shiraz vertical vintages based on digital technologies and machine learning modeling. Food Biosci.
103354 (2023). [ Google Scholar ]
5. Mahata B., Acharyya S., Banerji P., Guha P. K.,
Assessment of fish adulteration using SnO 2 nanopetal-based gas sensor and machine learning. Food Chem.
[ DOI ] [ PubMed ] [ Google Scholar ]
6. Rath R. J., Farajikhah S., Oveissi F., Dehghani F., Naficy S.,
Chemiresistive sensor arrays for gas/volatile organic compounds monitoring: A review. Adv. Eng. Mater.
2200830 (2023). [ Google Scholar ]
7. Nagle H. T., Gutierrez-Osuna R., Schiffman S. S.,
The how and why of electronic noses. IEEE Spectr.
22–31 (1998). [ Google Scholar ]
8. Lee K., Cho I., Kang M., Jeong J., Choi M., Woo K. Y., Yoon K.-J., Cho Y.-H., Park I.,
Ultra-low-power E-nose system based on multi-micro-LED-integrated, nanostructured gas sensors and deep learning. ACS Nano
[ DOI ] [ PubMed ] [ Google Scholar ]
9. Kang M., Cho I., Park J., Jeong J., Lee K., Lee B., Del Orbe Henriquez D., Yoon K., Park I.,
High accuracy real-time multi-gas identification by a batch-uniform gas sensor array and deep learning algorithm. ACS Sens.
[ DOI ] [ PubMed ] [ Google Scholar ]
10. Wang X., Kang X., Chen X., Xu Y., Ye P., Cui J., Ai B.,
Pocket electronic nose integrating an ultra-compact sensor array chip and spatiotemporal network enables highly selective gas sensing. ACS Sens.
[ DOI ] [ PubMed ] [ Google Scholar ]
11. K

### Associated Data
This section collects any data citations, data availability statements, or supplementary materials included in this article.

### Supplementary Materials
sciadv.aec7965_sm.pdf (4.6MB, pdf)

### Data Availability Statement
All data and code needed to evaluate and reproduce the results in the paper are present in the paper and/or the Supplementary Materials. All material processing conditions are included in the main text and/or the Supplementary Materials. This study did not generate new materials.
Articles from Science Advances are provided here courtesy of American Association for the Advancement of Science

## 深度提炼

**物种**: Citrus spp., Coffea spp., Juglans regia, Vaccinium spp.
**方法**: molecular biology / biochemistry
**来源**: DOI:10.1126/sciadv.aec7965
**来源类型**: PDF全文 (10.1126_sciadv.aec7965.pdf)

### 核心发现
1. We found that S2 (PEDOT:PSS HTL Solar) was the most reactive to moisture, while S3, S8, and S13 (PANI, pentacene, and ITO, respectively) were least af- fected.
2. We found that ML-­ SCENT falls within sensitivity ranges typical of other established platforms (43–53).
3. We found that in our experi- mental setup, humidity levels are not significantly altered as the chicken spoils, indicating that increasing concentrations of reducing gases are driving the trends in sensor response (fig.
4. Target gases were exposed for 95 s with a 185-­s recovery period be- tween pulses.
5. While the response and recovery times may vary depending on the target analyte, both were quick compared to many other bench- marks that can take tens of minutes to hours (54, 55).
6. (D) Raw data from S10 (PCBM) in response to 20 pulsed exposures to the target gas.
7. DISCUSSION In summary, we present the successful implementation of 16 distinct- ly functionalized sensors integrated monolithically into a single array using a highly scalable microdispensing technique to perform food object classification with CNN algorithms.
8. It should be espe- cially noted that, in contrast to typical MOS devices, no thermal or light assisted resetting of the device was required for recovery.