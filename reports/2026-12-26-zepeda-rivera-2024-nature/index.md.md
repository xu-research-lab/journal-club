---
title: "一个特有的具核梭杆菌进化枝在结直肠癌生态位中占主导地位"
date: 2026-12-26
presenter: "Yang Lun"
paper_title: "A distinct Fusobacteriumnucleatum clade dominates the colorectal cancer niche"
paper_authors: "Martha Zepeda-Rivera et al."
paper_journal: "Nature (2024)"
paper_doi: "10.1038/s41586-024-07182-w"
citation_key: "zepeda-riveraDistinctFusobacteriumNucleatum2024b"
tags:
  - 
---

> **一句话总结**：基于135株具核梭杆菌（Fn）泛基因组分析，将CRC来源Fna亚种进一步拆分为C1与C2两个进化支，并证明仅Fna C2主导结直肠癌生态位；C2携带代谢与耐酸相关遗传特征，在体外、小鼠模型及多个人群队列中均得到验证。

## 研究背景与科学问题

- 核心科学问题：Fn在CRC中富集究竟由哪一个亚种或分支主导？
- 领域内此前的主要瓶颈：Fn菌株间基因型与表型异质性大，动物和细胞模型中促癌表型的可重复性受限；既往研究多停留在属/种水平，或依赖Fnn ATCC 25586、Fnn ATCC 23726、Fna 7_1等模式株，难以代表CRC相关亚群。

## 核心方法与实验设计

- 菌株与测序：对130例CRC患者肿瘤组织行梭杆菌属靶向培养，获65株CRC相关菌株（59例患者）；另纳入81株无癌个体口腔菌株。SMRT长读长测序获146株梭杆菌基因组与甲基化组，其中135株Fn（55株CRC来源、80株口腔来源），均为 closed genomes 。
- 泛基因组与分支界定：Anvi’o分析基因簇的 prevalence ，collection core（≥95% in all strains within the collection）、collection cloud（≥5% and <95%）、collection rare（<5%）  并按生态位拆分附属/稀有基因簇；结合KofamKOALA/KEGG、kSNP3系统发育树、ANI、GiG-map、基因簇及甲基化组PCA界定Fna C1和C2。
- 体外实验：Biolog PM10比较C1和C2不同pH生长；比色法检测谷氨酰胺→谷氨酸→GABA转化；pH 3 ± 谷氨酸SGF存活实验；C2代表株SB010与C1代表株KCOM 3764经EA或1,2-PD暴露后作RNA-seq。
- 体内实验：Apc^Min/+小鼠经链霉素降低肠道菌群、DSS诱导结肠炎后，单次灌胃载体对照、Fna C1混合组或Fna C2混合组；评估肠道腺瘤数量并作肠道LC-MS代谢组分析。
- 人群验证：116例CRC肿瘤组织16S rRNA测序，62例含配对癌旁组织；构建含Fnv序列的16S参考数据库以提高C1鉴定特异性，扩增子分析区分C1和C2；整合9个公共粪便宏基因组队列（627例CRC、619例健康对照），基于MetaPhlAn4 SGB丰度，以随机效应模型获得合并效应量。

## 主要发现

- Fig. 1 & S1 结论:  Fna 在 CRC 来源菌株中显著富集，且以代谢功能为主， 另外 Fna 内部可能存在遗传分化。
- Fig. 2 & S2 结论:  Fna C1与 C2 在遗传和甲基化特征上不同； C2 与 CRC 生态位关联更强。
- Fig. 3 & S4 & S5 结论:  C2具有独特的毒力基因组合；eut、pdu可响应肠道相关底物，并伴随毒力 基因表达变改变；GDAR系统提高了C2 在肠道中的存活能力。
- Fig. 3 & S4 & S5 结论:  C2具有独特的毒力基因组合；eut、pdu可响应肠道相关底物，并伴随毒力 基因表达变改变；GDAR系统提高了C2 在肠道中的存活能力。
- Fig. 5 结论:  以往研究中提及"Fn 在 CRC 中富集”的结论，主要是由 Fna C2 驱动的

## 个人思考与局限性

- 启示：1. 研究微生物功能时，应结合基因组预测、体外生理表型和人群证据，并设计基因敲除/ 回补等实验。2. 对高度共现的微生物类群，除多变量模型外，可开展排除共现样本的敏感性分析。3. 比较菌株功能时，尽可能采用遗传背景接近的同种菌株作为对照，以减少物种和菌株 背景差异带来的混杂。
- 局限性：1. 因果闭环 缺少对eut、pdu和gdar操纵子的敲除与回补实验，其对定植、耐酸及促瘤 表型的因果贡献仍待验证。2. 共现互作 排除C1/C2共现样本不能完全替代联合建模；动物实验也未设置混合定植组， 无法判断二者互作。3. 解析与时序 人群数据主要为横断面相对丰度，缺少纵向追踪和绝对定量。
