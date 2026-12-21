---
title: "未分箱重叠群揭示全球微生物组中大量未知多样性"
date: 2026-12-21
presenter: "Zhang Yunchen"
paper_title: "Unbinned contigs expand known diversity in the global microbiome"
paper_authors: "Prasoodanan PK et al. (Peer Bork & Thomas S. B. Schmidt)"
paper_journal: "Nature Microbiology (2026)"
paper_doi: "10.1038/s41564-026-02314-6"
citation_key: "prasoodananpkUnbinnedContigsExpand2026"
tags:
  - Metagenomics
  - Environmental microbiology
  - Classification and taxonomy
  - Evolutionary ecology
---

> **一句话总结**：通过对跨生境 **92,187** 个宏基因组中的 **5.02 亿条**（130 个）标记基因序列进行聚类，作者发现全球微生物组中绝大多数未被描述的细菌与古菌物种级分支隐藏在**未分箱重叠群（unbinned contigs）**中，并据此预测了约 70.5 万个细菌物种级分支与 145 个潜在新细菌门。

## 研究背景与科学问题

- 地球微生物生命普查长期受限于三个瓶颈：不同生境采样不均衡、未培养微生物难以分离、16S 等扩增子标记基因分辨率有限。
- 近年来广泛使用的宏基因组组装基因组（MAGs）同样存在明显盲区——大量低丰度或组装碎片化的序列未能进入高质量分箱（unbinned contigs），从而在常规基于 MAG 的多样性评估中被系统性忽略。

## 核心方法与数据规模

![研究思路与核心发现概览](overview.svg)

- **数据规模**：整合了经过严格质控与整理的跨生境公共宏基因组数据集，共 **92,187** 个样本。
- **标记基因聚类**：从全部组装序列（含未分箱重叠群）中提取 **130 个通用单拷贝标记基因**，总计 **5.02 亿条**基因序列进行大规模聚类分析，以估算物种级分支（species-level clades）及更高分类阶元的潜在多样性。

## 主要发现

1. **未分箱重叠群蕴含绝大多数未知多样性**：
   - 在该数据集中预测出约 **705,000 个细菌**和 **27,000 个古菌**物种级分支，其中**绝大多数**来自此前未被分箱的重叠群，而非已恢复的 MAGs。
   - 估算尚有约 **145 个细菌门**和 **10 个古菌门**此前未被描述。
2. **生境分布特征**：
   - **土壤（soils）**和**水生环境（aquatic environments）**是可发现新谱系的热点生境；
   - 但未被描述的分类群在**所有生境**中均保持较高丰度。
3. **宏观演化规律**：
   - 原核生物多样性在整个生命之树（Tree of Life）上呈现出一致的宏观演化模式——不同分支大小（clade size）的分布普遍遵循**幂律分布（power laws）**。

## 组内讨论与启示（范例）

- **对分析流程的启发**：在做跨生境宏基因组多样性或新谱系挖掘时，若仅统计高/中质量 MAGs，会严重低估低丰度与复杂群落中的真实多样性；结合标记基因层面（unbinned contigs）的补充分析能显著提升覆盖度。
- **写作规范提示**：本篇为范例笔记；实际汇报时可在「主要发现」中直接拖拽上传关键图件，并在「组内讨论」中补充方法细节与局限性。
