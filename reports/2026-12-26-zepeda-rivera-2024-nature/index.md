---
title: "一个特有的具核梭杆菌进化枝在结直肠癌生态位中占主导地位"
date: 2026-12-26
presenter: "Yang Lun"
paper_title: "A distinct Fusobacterium nucleatum clade dominates the colorectal cancer niche"
paper_authors: "Martha Zepeda-Rivera et al."
paper_journal: "Nature (2024)"
paper_doi: "10.1038/s41586-024-07182-w"
citation_key: "zepeda-riveraDistinctFusobacteriumNucleatum2024b"
tags:

---

> **一句话总结**：作者为 135 株具核梭杆菌（_Fusobacterium nucleatum_，Fn）建立 closed genome 与 methylome，把在结直肠癌中富集的 Fna 亚种进一步拆成 C1、C2 两个 clade，并证明真正驱动"Fn 在 CRC 中富集"的是 C2；C2 携带一套可被肠道代谢物诱导的代谢—毒力模块和一套谷氨酸依赖性耐酸系统，在细胞、小鼠与多个人群队列中逐层得到验证。

## 研究背景与科学问题

结直肠癌（colorectal cancer，CRC）是最常见的消化道恶性肿瘤之一，而肿瘤内细菌作为肿瘤微环境的组成部分，近十余年已被证实参与肿瘤的发生、进展与治疗反应 <sup>1–3</sup>。在众多菌中，具核梭杆菌（_Fusobacterium nucleatum_，Fn）是被研究得最充分的一个：流行病学上，肿瘤内高载量的 Fn 与复发、转移和不良预后相关；机制上，Fn 可通过 FadA 与 E-cadherin 相互作用调节 β-catenin 相关信号，并通过 Fap2 与宿主免疫抑制性受体 TIGIT 结合抑制免疫细胞的抗肿瘤活性。；临床上，以 Fn 为靶点的检测与干预也已进入转化研究 <sup>1,2</sup>。因此，Fn 与 CRC 之间已经具备"相关性—空间定位—促瘤机制—临床转化"四层证据链。但一个基础问题始终没有答案：Fn 的原发定植部位是口腔，在健康个体的结肠中只是低丰度、间断检出，并非常驻菌，那么它究竟是如何到达肿瘤、又是哪一个群体在肿瘤中占据优势？目前认为，口腔来源 Fn 可能通过短暂菌血症或消化道转运等途径到达结直肠肿瘤组织。其中，消化道转运途径面临胃酸环境的选择压力，因此，Fn 是否具备相应的胃酸耐受能力，是理解其肠道生态位适应的重要科学问题。

![具核梭杆菌概述](Overview_of_Fn.png)

*背景图 1｜具核梭杆菌（Fn）概述：口腔为原发定植部位，健康个体结肠中仅低丰度、间断检出；口腔来源 Fn 到达肿瘤的两条可能途径，以及 Fn 与 CRC 关联的四层证据链 <sup>1–3</sup>。*

以往研究之所以无法回答上述问题，瓶颈在于分辨率与代表性。这一领域的证据主要沿三条线索积累。其一是属水平与种水平的病例—对照研究和人群队列：粪便宏基因组可以区分 CRC 患者与健康个体，也能沿腺瘤—癌序列观察到菌群结构的渐进改变，但这些工作给出的都是"菌群整体"或"Fn 属/种"的关联，无法回答"哪一群 Fn" <sup>6–9</sup>。其二是跨队列的宏基因组 meta 分析：随着公共数据积累，研究者反复发现 CRC 相关的微生物标志在队列之间仅部分可重复，提示标志物的稳定性受人群、样本处理与统计模型影响 <sup>10–12</sup>。其三是 Fn 与 CRC 关系的机制研究：从肿瘤组织中 Fn 的富集与丰度定量，到 FadA–E-cadherin/β-catenin、Fap2–TIGIT 与 Fap2–Gal-GalNAc 等黏附与免疫逃逸通路，再到肿瘤内 Fn 的持续定植与抗生素干预，Fn 的促瘤作用已被逐层验证 <sup>13–19</sup>。问题出在菌株层面：这些工作大多依赖单一参考菌株——常用的模式株包括 _F. nucleatum_ subsp. _nucleatum_ ATCC 25586、ATCC 23726 以及 Fna 7_1，而这些菌株多分离自口腔或炎症性肠病，并不能代表肿瘤中实际存在的那一群。另一方面，不同 Fn 菌株在遗传组成及部分毒力相关表型方面存在差异，因此，基于单一模式菌株获得的实验结果，其适用范围可能受到菌株遗传背景的限制，未必能够代表整个物种的生物学特征。于是作者提出了本文的核心科学问题：Fn 在结直肠癌中富集，究竟由哪一个亚群主导并起作用？

![以往研究成果及其瓶颈](research_bottlenecks.png)

*背景图 2｜以往研究成果及其瓶颈：既往研究多停留于属或种水平，或依赖 Fnn ATCC 25586、ATCC 23726、Fna 7_1 等单一模式株，难以代表 CRC 相关亚群 <sup>6–19</sup>。*

要理解后面的比较，需要先厘清 Fn 的分类框架与毒力因子谱。Fn 在种下分为四个亚种（subspecies）：_F. nucleatum_ subsp. _nucleatum_（Fnn）、_subsp. polymorphum_（Fnp）、_subsp. vincentii_（Fnv）与 _subsp. animalis_（Fna）。其经典毒力因子按功能大致分三类：负责黏附与侵入的 FadA、RadD、CmpA；负责免疫逃逸与宿主—微生物互作的 Fap2；以及酶与毒素类的 Fusolisin、Aim1与 FplA <sup>4,5</sup>。

![Fn 毒力因子及亚种](virulence_factors.png)

*背景图 3｜Fn 的四个亚种（Fnn、Fnp、Fnv、Fna）与三类经典毒力因子：黏附与侵入（FadA、RadD、CmpA）、免疫逃逸（Fap2）、酶与毒素（Fusolisin、Aim1、FplA） <sup>4,5</sup>。*

## 核心方法与数据规模

作者对 130 例初治 CRC 患者的肿瘤组织做梭杆菌属靶向培养，从 59 例患者中获得 65 株肿瘤来源菌株；同时纳入 81 株来自无癌个体的口腔菌株作为对照。所有菌株经 SMRT（single-molecule real-time）长读长测序，获得完成基因组序列，并利用测序数据分析其基因组 DNA 甲基化特征，其中 135 株为 Fn（55 株 CRC 来源、80 株口腔来源）。这套"同一批菌、同一套测序平台、两侧均为完成图"的设计，是全文能够做亚种乃至 clade 水平比较的前提。分析工具链相应分成几层：Anvi'o 用于泛基因组分析和基因簇识别；PPanGGOLiN 用于构建分区泛基因组图，辅助识别不同 clade 特异的基因家族及其邻接结构，并结合功能注释和基因组排列信息鉴定候选操纵子。表型端配套 HCT116 共培养侵袭实验、Biolog PM10 生长谱、SGF（simulated gastric fluid，模拟胃液）存活实验与 RNA-seq；体内用 Apc<sup>Min+/-</sup> 小鼠；人群端用 16S rRNA 基因 V3–V4 扩增子测序（DADA2 去噪）与基于 MetaPhlAn4 的公共粪便宏基因组。

## 主要发现

以下按证据链的顺序展开：先看泛基因组层面的生态位信号，再逐步下推到 clade、基因、表型与人群。

### 一、Fn 的泛基因组结构与 Fna 亚种的生态位富集

pangenome 分析给出的第一个结论是：Fn 的 core genome 很小，全部 14,429 个 gene cluster 中 collection core 仅 1,087 个（7.5%），collection cloud 为 3,016 个（20.9%），collection rare 为 1,689 个（11.7%）；按生态位拆分后，oral rare 多达 4,477 个（31.0%）、oral accessory 425 个（2.9%），均高于 CRC rare 的 1,809 个（12.5%）与 CRC accessory 的 262 个（1.8%）（Fig. 1c）。也就是说，CRC 来源菌株表现出相对较小的 accessory gene cluster 规模，而口腔来源菌株具有更丰富的稀有基因簇。这提示不同生态位来源的 Fn 菌株可能存在不同的遗传组成特征，但其形成机制仍需要结合菌株来源、宿主背景及生态位选择压力进一步研究。

富集检验鉴定出 483 个 CRC 相关富集 gene cluster 与 241 个口腔相关富集 gene cluster（_q_ < 0.05），两者方向一致、互相印证（Fig. 1d）；对合计 724 个生态位富集 gene cluster 做 KEGG 注释，31.2% 归属代谢通路，主要是碳水化合物、氨基酸、能量、辅因子与维生素代谢以及膜转运，信息处理类占比相对较低（Fig. 1e）。把分辨率下推到亚种后，只有 Fna 在 CRC 相关菌株中显著富集（_P_ = 0.0232），Fnn 在口腔相关菌株中富集（_P_ = 0.00932），Fnp 与 Fnv 均无显著差异（Fig. 1f）——富集信号由此从"种"收缩到"亚种"。

一个自然的假设是 Fna 携带了更多经典毒力因子，但亚种层面（Fna 对 Fnv）的比较否定了这一假设：没有任何一个毒力因子在 Fna 中的携带比例显著更高（Extended Data Fig. 1f）。作者于是把分辨率再提高一层，把七个经典毒力因子（fadA、fap2、fplA、radD、aim1、cmpA、fusolisin）的 presence–absence 矩阵按 rpoB 系统发育树排列，覆盖 Fna 75 株、Fnn 17 株、Fnp 33 株、Fnv 10 株（Fig. 1g）。关键读数不是某一个基因，而是一小部分 Fna 同时缺失 fap2、cmpA 与 fusolisin，并且这些菌株在 rpoB 树上并非随机散落，而是倾向聚成一个独立分支。

![原文 Fig. 1](Fig.1.png)

*Fig. 1｜Fn 的生态位特征。**a,** 梭杆菌属菌株收集（n = 146）与测序策略。**b,** 各梭杆菌属物种在 CRC（橙）与口腔（蓝）中的比例。**c,** 按生态位拆分的 Fn 泛基因组组成；core ≥95%、accessory 5%–95%、rare <5%，disparate 为不属于以上任何分箱者。**d,** 生态位富集 gene cluster 的比例。**e,** 生态位富集 gene cluster 的 KEGG 注释。**f,** 按亚种分组的 Fn 在 CRC 与口腔中的比例；two-sample z-test，NS 为无显著差异。**g,** 经典毒力因子在 Fn 各亚种中的 presence–absence 热图。*

### 二、Fna 内部的两个 clade：C1 与 C2

Fig. 2 用五类彼此独立的证据把这个线索坐实：全基因组最大似然树（Fig. 2a）、ANI（Fig. 2b）、GiG-map 基因含量（Fig. 2c）、gene cluster PCA（Fig. 2d）与 methylome PCA（Fig. 2e）。全基因组树上，Fna 明显分成两支，作者分别命名为 clade 1（C1）与 clade 2（C2），且 CRC 来源菌株高度集中于 C2。C1 与 C2 之间的 ANI 为 91.61%–93.11%，低于常用的 95% species threshold，但与其他 Fn 亚种之间的 ANI 水平相当——    这提示两者具有较深的基因组分化。然而，ANI 结果本身不足以完成正式物种分类，还需要结合系统发育关系、基因组特征及分类学证据综合判断。表观层面同样分裂：GTNm<sup>6</sup>AC 与 GCm<sup>6</sup>AG 在 C1 中为 100%、在 C2 中为 0%，而 Gm<sup>6</sup>ANTC 在 C1 中为 0%、在 C2 中为 66%，说明两个 clade 连 restriction–modification（R-M）系统带来的甲基化标记都不同，这会直接影响基因表达调控。生态位分布上，C1 与 C2 均可在口腔来源菌株中检出，但 C2 与 CRC 来源显著相关，提示两者可能具有不同的生态位适应特征（_P_ < 0.00001）（Fig. 2f）。

Extended Data Fig. 2 从三个方向补充了同一判断。五个单拷贝 housekeeping gene（16S rRNA、rpoB、zinc protease、nusA、nusG）各自建树，均支持 Fna 内的二分（Extended Data Fig. 2a）；常用的 Fna 7_1 实际落在 C2 一侧，这提示只用7_1菌株代表Fna，不足以覆盖Fna的多样性（Extended Data Fig. 2b）；C2 携带 innate defence system 与 intact prophage 的基因组比例高于 C1，提示两个 clade 在可移动元件与防御系统的获取上也有差异（Extended Data Fig. 2f）。

![原文 Fig. 2](Fig.2.png)

*Fig. 2｜Fna 两 clade 的遗传与表观遗传特征。**a,** kSNP3 全基因组最大似然树（n = 135）；Fna C1（绿）与 C2（紫）。**b,** ANI 矩阵的聚类树状图。**c,** GiG-map 展示蛋白编码基因含量，插图突出 C1 与 C2 之间成组不同的基因。**d,** gene cluster presence–absence 的 PCA（椭圆为 95% 置信区间）。**e,** 左：全基因组甲基化 motif 的 PCA 及驱动 clade 分化的前五个 motif；右：各 motif 在 C1 与 C2 中的分布。**f,** 按 clade 拆分的 CRC 相关与口腔相关基因组比例；two-sample z-test，NS 为无显著差异。*

![原文 Extended Data Fig. 2](ED_Fig2.jpg)

*Extended Data Fig. 2｜Fna 两 clade 的系统发育与基因组学。**a,** 五个单标记基因（16S rRNA、rpoB、zinc protease、nusA、nusG）的最大似然树（n = 135）。**b,** GiG-map 展示 Fna 基因组间蛋白编码基因含量。**c,** 两 clade 的泛基因组大小（24 株 C1、51 株 C2，10,000 次随机抽样，中位数 ± 标准差）。**d,** 按 clade 拆分的泛基因组组成。**e,** 染色体大小（C1 n = 24、C2 n = 51；均值 ± 标准误，双侧 Welch's t 检验）。**f,** 携带先天防御系统、intact prophage 等元件的基因组比例（PADLOC、PHASTER 检索）；two-sample z-test。*

### 三、C1 与 C2 的两套毒力因子组合与侵袭表型

有了"两个 clade、只有一个进肿瘤"的结论，问题就变成 C2 凭什么。第一层解释是毒力因子组合不同。九个经典毒力因子在 C1 与 C2 之间的携带比例显示，C2 显著富集的是 fap2、cmpA 与 fusolisin（_P_ < 0.00001），偏向侵入与组织损伤；C1 显著富集的是 fadA2、radD 与 aim1（_P_ < 0.00001），偏向种间黏附与口腔黏膜互作；fplA 无显著差异（Fig. 3a）。因此并不存在单一的"促癌基因"，而是两套功能取向不同的组合——C1 更像口腔定植型，C2 更像肠道侵袭型。

这一差异在表型上可以被测到：把代表性 C1 与 C2 菌株分别与 HCT116 结肠癌上皮细胞共培养，统计"含胞内菌的细胞比例"，C2 组显著高于 C1 组（76% 对 50%，双侧 Welch's t 检验，_P_ = 0.0113，n = 3 次生物学重复、每次 3 个 z-stack）（Fig. 3b）。菌体形态也支持这种分化：C2 平均长度 5.26 µm、C1 为 2.01 µm，宽度分别为 0.33 µm 与 0.39 µm，即 C2 更长更细（_P_ < 0.00001，每枝 45 个细胞）（Extended Data Fig. 3d）。

### 四、eut 与 pdu：可被肠道代谢物诱导的代谢—毒力模块

第二层解释是代谢。Fna 泛基因组的网络图在 C2 accessory genome 一侧给出两条连续的邻接链，分别注释为乙醇胺（ethanolamine，EA）与 1,2-丙二醇（1,2-propanediol，1,2-PD）利用相关的 eut 与 pdu 操纵子，二者合计约占 C2 特有基因含量的 20%，而在 C1 中缺失（Fig. 3c,d）。这两个操纵子在沙门氏菌与李斯特菌中是"代谢优势 + 肠道定植"的经典模块：细菌既利用宿主产生的 EA 与 1,2-PD 作为碳源与能源，又通过感知这些分子上调毒力相关基因的表达。

作者据此做了转录层面的验证：把 C2 代表株 SB010 分别暴露于 EA 或 1,2-PD 并做 RNA-seq，同时用 C1 代表株 KCOM 3764 剔除在两个 clade 中都差异表达的基因，只保留 C2 特有的响应。结果显示，EA 使 eut 操纵子基因显著上调，radD 与 aim1 也上调但仅见于 C2，C2 特有的 cmpA、fusolisin 与 fap2 同样上调（Fig. 3e）；1,2-PD 使 pdu 操纵子基因上调，并诱导 fap2（Fig. 3f）。两种底物合计使 13.02% 的 C2 相关基因上调。换句话说，EA 与 1,2-PD 对 C2 而言不只是碳源，还是一套"感知—代谢—毒力"的联动开关。

![原文 Fig. 3](Fig.3.png)

*Fig. 3｜Fna 两 clade 的组间比较。**a,** 经典毒力因子在 C1（绿）与 C2（紫）中的携带比例；two-sample z-test。**b,** 左：与 HCT116 细胞（灰）共培养后的共聚焦图像，比例尺 4 µm；右：含胞内 Fna 的细胞百分比（n = 3 次生物学重复 × 3 个 z-stack，均值 ± 标准误，双侧 Welch's t 检验）。**c,** PPanGGOLiN 泛基因组图：节点为基因家族，节点大小为 prevalence，颜色含义：Fna core 红、C1 accessory 绿、C2 accessory 紫；白色标记指示 eut 与 pdu operon。**d,** 两个 C2 operon 的结构示意（eut 约 16 kb、pdu 约 15.5 kb）。**e,f,** SB010 暴露于 EA（e）或 1,2-PD（f）后的差异表达基因（log<sub>2</sub>[fold change] ≥ 0.58 或 ≤ −0.58，且 −log<sub>10</sub>[P value] ≥ 1.30），已剔除 KCOM 3764 中同样差异表达者；颜色示 pangenome 分区，星号为 eut 与 pdu 基因。*

### 五、gdar 与谷氨酸依赖性耐酸系统

那么 C2 又是如何通过胃酸屏障的？Extended Data Fig. 5 给出第三层解释。作者先提出了一个假设：口腔→胃→肠道→肿瘤（Extended Data Fig. 5a），再用 Biolog PM10 测两枝的 pH 生长谱：Biolog PM10 结果显示，C2 在中性至弱碱性环境中的生长活性较高，而 C1 在强碱性环境中的生长活性较高。进一步的模拟胃液实验则用于评估两种 clade 在极端酸性条件下的存活能力（Extended Data Fig. 5b）。负责编码谷氨酸依赖性耐酸系统的操纵子gdar，出现在C2附属基因组中，而在C1中缺失（Extended Data Fig. 5b）。

其机制是一个质子消耗循环：胞外谷氨酸经逆向转运蛋白 GadC 进入细胞，由谷氨酸脱羧酶 GadB 脱羧生成 GABA（γ-氨基丁酸），这一步消耗一个胞内质子；GadC 再把 GABA 排出、同时换入下一分子谷氨酸，如此循环维持胞内 pH（Extended Data Fig. 5d）。整个过程的GDAR 系统通过谷氨酸脱羧及谷氨酸/GABA 反向转运，消耗胞内质子并有助于维持细胞内 pH 稳态。，但必须有外源谷氨酸作为底物。

功能上，快速谷氨酰胺酶显色法显示 C2 把底物转化为 GABA 的能力强于 C1（C1 对对照 _P_ = 0.0103，C2 对对照 _P_ < 0.0001，C2 对 C1 P < 0.0001）（Extended Data Fig. 5f）。存活实验则直接检验了这套系统的生理意义：在 pH 3 的 SGF 中，无论 C1 还是 C2 在 10 分钟内均不可培养；补充 10 mM 谷氨酸后，C2 至 60 分钟仍可检出，C1 始终检测不到；而 TSB（tryptic soy broth；pH 约 6.7）中，C1、C2 均正常生长，说明操作本身没有问题（Extended Data Fig. 5g）。既然耐酸是 C2 的优势，那么携带这套系统的菌在 CRC 患者肠道中应当更容易被检出——9 个公共粪便队列的宏基因组数据支持这一点，操纵子 gdar 在 CRC 患者中显著富集（Extended Data Fig. 5h）。

![原文 Extended Data Fig. 5](ED_Fig5.jpg)

*Extended Data Fig. 5｜Fna 两 clade 的 pH 偏好与耐酸性差异。**a,** 口腔→消化道→肿瘤的假设路线示意图。**b,** Biolog PM10 生长谱（C1 绿、C2 紫；各 pH 下双侧 Welch's t 检验；NG 为无生长）。**c,** PPanGGOLiN 泛基因组图，白箭头指示 gdar（glutamate-dependent acid resistance）操纵子。**d,** GDAR 耐酸系统机制示意图。**e,f,** 谷氨酰胺→谷氨酸、谷氨酸→GABA 的比色法定性（e）与定量（f）结果（均值 ± 标准误，ANOVA）。**g,** pH 3 的 SGF ± 10 mM 谷氨酸暴露 1 小时后的生长，对照为 pH 约 6.7 的 TSB。**h,** 粪便宏基因组中检出 gdar 操纵子的样本比例（CRC 橙、健康黑；two-sample z-test）。*

### 六、C2 在 Apc<sup>Min+/-</sup> 小鼠中促进腺瘤发生

体外证据齐备后，第四问是优势能否在体内变成表型。作者用 6–8 周龄 Apc<sup>Min+/-</sup> 小鼠，先经链霉素清空原有菌群，再用 1.5% DSS （dextran sodium sulfate，葡聚糖硫酸钠）诱导结肠炎，随后单次灌胃，分三组：载体对照、三株代表性 C1 混合、三株代表性 C2 混合；病理每组 8 只、代谢组每组 4 只（Fig. 4a）。大肠腺瘤计数显示，C2 组显著高于对照组（_P_ = 0.0009）与 C1 组（_P_ = 0.0070），而 C1 与对照组之间无显著差异（one-way ANOVA）（Fig. 4b）——C1 在此充当了"同亚种近亲"的天然对照，使表型差异可以归因于 clade 而不是物种或灌胃操作。

对 1,296 个检出代谢物做 PLS-DA（partial least squares discriminant analysis，偏最小二乘判别分析），C2 组形成独立聚类，C1 组与对照组则聚在一起（Fig. 4c），说明 C2 对肠道代谢的影响是"质"的差异而非"量"的差异；通路富集指向谷胱甘肽代谢与 γ-谷氨酰氨基酸通路，C2 组 GSSG/GSH（氧化型/还原型谷胱甘肽）比值较对照升高 3.5 倍、较 C1 组升高 3.0 倍（_P_ = 0.0031 与 0.0047），提示氧化应激增强（Extended Data Fig. 8d）。

![原文 Fig. 4](Fig.4.png)

*Fig. 4｜Fna C2 对肠道肿瘤发生与代谢的影响。**a,** 研究设计示意：6–8 周龄 Apc<sup>Min+/-</sup> 小鼠经链霉素与 DSS 处理后，分别灌胃载体对照、三株代表性 C1 混合与三株代表性 C2 混合；三株混合用于覆盖更高比例的 clade 特异 accessory 基因（Extended Data Fig. 2d）；观察至灌胃后 6 周（15–17 周龄）。**b,** 各处理组大肠腺瘤数目（每组 n = 8 只，均值 ± 标准误，one-way ANOVA）。**c,** 1,296 个检出肠道代谢物的 PLS-DA。*

### 七、人群队列中仅有 C2 与 CRC 相关

最后一问是人群验证。作者对 116 例初治 CRC 患者的肿瘤组织做 16S rRNA 基因 V3–V4 扩增子测序，其中 62 例有癌旁正常组织，构成 62 对配对样本（Fig. 5a）。在具有配对癌旁正常组织的 62 例患者中，Fn 在肿瘤组织中的相对丰度显著高于癌旁正常组织（_P_ = 0.0022）；在亚种与 clade 层面，只有 Fna C2 在肿瘤中富集（_P_ = 0.0093），C1 无显著差异。这一步的关键在于注释策略：作者用本文 135 株基因组的 16S 序列构建参考数据库，并特意加入 Fnv 的 16S 序列，先排除 SILVA 138.1 中与之匹配的序列，再把 C1、C2、Fnv 的标签写入，经 DADA2 得到 ASV 后比对到这套参考数据库，提高了对 Fna C1 和 C2 的识别能力。

两个独立队列重复了这一观察：本研究的 116 例与公共队列 PRJNA362951 的 86 例，肿瘤内 C2 的相对丰度均显著高于 C1（_P_ = 0.0009 与 _P_ = 0.0014）（Fig. 5b）。把视野扩展到粪便样本后，9 个公共队列、627 例 CRC 患者与 619 名健康个体的宏基因组数据显示，基于 MetaPhlAn4 的 SGB（species-level genome bin）丰度、以 random-effects model 合并 SMD（standardized mean difference），C2 的 effect size 为 0.45（95% CI 0.34–0.56，_P_ = 5.55×10⁻¹⁵）；而当去除 C1 与 C2 共现的样本后（1,246 例降至 1,212 例），C1 与 CRC 的关联不再显著，C2 仍然显著（Fig. 5c）。627 例 CRC 粪便中，C2 单独检出 147 例，C1 单独检出仅 5 例，两者共现 31 例，均未检出 444 例（Fig. 5d）。也就是说，以往文献中"Fn 在 CRC 中富集"的结论，主要是由 Fna C2 驱动的。

![原文 Fig. 5](Fig.5.png)

*Fig. 5｜人体组织与粪便宏基因组中的 Fn。**a,** 62 对肿瘤（橙）与癌旁正常组织（黑）的 16S rRNA 基因测序结果：左为各梭杆菌属物种（Fg、Fh、Fm、Fnavi 分别为 _F. gonidiaformans_、_F. hwasookii_、_F. mortiferum_、_F. naviforme_）的相对丰度，右为 Fn 亚种与 Fna clade 的相对丰度；clade 分辨率来自 ASV；均值 ± 标准误，单侧配对 t 检验。**b,** 两个独立队列肿瘤组织中 C1（绿）与 C2（紫）的相对丰度（队列 1 为本研究 n = 116，队列 2 为 PRJNA362951 n = 86）；单侧配对 t 检验。**c,** 基于 MetaPhlAn4 SGB 丰度的随机效应模型合并 SMD：左为全部样本（627 例 CRC、619 名健康个体），右为去除 C1 与 C2 共现样本后；双侧 Wald 检验，P 值经多重检验校正。**d,** 627 例 CRC 粪便中 C1 与 C2 的检出分布（C1 单独 5 例、C2 单独 147 例、共现 31 例、均未检出 444 例）。*

## 组内讨论与启示

### 创新点

从研究设计上看，这篇文章最值得学的是三点。其一是分辨率意识：先用"种→亚种"排除粗粒度解释（Extended Data Fig. 1f 否定了毒力因子的简单假设），再用"亚种→clade"找到真正的信号，而且用五类正交证据（housekeeping gene 树、全基因组 SNP 树、ANI、基因含量、methylome）交叉确认同一个二分，而不是靠一棵树定案。其二是对照的设计：全程用同亚种、同生态位来源的 C1 作天然近亲对照，通过选取遗传背景相对接近的不同 clade 代表菌株作为比较对象，作者在一定程度上降低了物种层级差异对表型比较的干扰，从而进一步评估不同 clade 相关的生物学表型差异；这在菌株比较类研究中比"空白对照 + 单一模式株"稳健得多。其三是资源与可复核性：146 个 closed genome 与 methylome、交互式 GiG-map 图谱、自建 16S 参考数据库以及 9 个队列的宏基因组结果都公开可查，C1、C2 的判定可以被他人用不同方法独立复算。

### 局限性

局限性包括以下几点。一是，“携带”与“必需”之间仍缺最小遗传学验证。全文对eut、pdu与gdar的论证停留在“存在、可被诱导、表型相关”，尚未通过基因缺失建立因果关系。在SB010遗传操作体系可行的前提下，可优先对gadC（或eutC）做单基因缺失，重做Extended Data Fig. 5g的pH 3 + 10 mM谷氨酸存活实验与Extended Data Fig. 5f的GABA比色实验；若 gadC 缺失导致 C2 的谷氨酸依赖性耐酸表型显著减弱，并且通过遗传互补能够恢复该表型，则可以进一步支持 GadC 在该耐酸机制中的功能作用。

二是，共现处理停留在“剔除”而非“建模”。Fig. 5c通过剔除C1、C2共现样本说明C1的关联主要为伴随效应，但剔除虽能排除伴随信号，却无法估计共现时二者是协同还是竞争。最小补充分析是在9个队列的SGB丰度矩阵上拟合含交互项的双变量回归，报告控制C2后C1的偏效应；同时利用动物实验已保存的粪便DNA，在已有Fusobacterium属qPCR体系上增加C1、C2两对靶标引物，补做双靶标qPCR，确认三组实际定植量与共现情况。

三是，C1、C2边界与队列分辨率尚未做稳健性检验。C1、C2划分依赖ANI 91.61%–93.11%、核心基因集与聚类参数，文中仅报告单一阈值下的二分结果，未检验阈值移动、核心基因重采样或bootstrap后归属是否稳定；人群端Fig. 5c基于MetaPhlAn4的SGB，C1、C2区分依赖有限的marker信息。该点可纯靠计算补齐：对135株基因组做ANI与核心基因重采样及bootstrap，报告C1、C2归属一致率；再将C2特异的accessory基因（eut、pdu、gdar）作为功能marker回贴9个队列原始reads，检验基因层面与SGB层面的C2信号是否同向。若二者一致，C2富集就不再依赖单一注释工具。

### 启示

另外对我的启示有三点。第一，研究微生物功能时，应将基因组预测、体外生理表型和人群证据结合，并通过基因敲除/回补等实验检验因果关系。第二，对高度共现的微生物类群，除多变量模型外，可开展排除共现样本的敏感性分析。第三，比较菌株功能时，尽可能采用遗传背景接近的同种或同亚种菌株作为对照，以减少物种和菌株背景差异带来的混杂。

### 组会提问与回答

**问题 1：Fig. 1c 给出了 rare gene cluster 的统计，后文是否涉及或利用了 rare gene cluster 的分析？**

基本没有进入后续的因果链。Fig. 1c 的 rare 层（collection rare 1,689、CRC rare 1,809、oral rare 4,477）在全文只承担描述功能，用来支撑两个判断：Fn 是 open pangenome（core 仅占 7.5%），以及口腔菌株在稀有层的 gene cluster 明显更多、提示口腔是 Fn 遗传多样性的主要储库。后文的富集检验（Fig. 1d 的 483 与 241，q < 0.05）是在 gene cluster 层面直接比较两个生态位的 prevalence，并不以 Fig. 1c 的 accessory/rare 分类为前提；Fig. 3 的 eut、pdu 与 Extended Data Fig. 5 的 gdar 也都来自 accessory（cloud）层的 C2 特异邻接链，不是 rare 层。所以 rare 是背景分层，既没有单独做功能富集，也没有与 C1、C2 表型挂钩。反过来说，这正是 Fig. 1c 尚未用尽的信息：如果把 rare gene cluster 按 C1、C2 分开做 KEGG 富集，就能检验 C2 是否在稀有层也带有代谢或耐酸信号，是一个成本很低的补充分析。

**问题 2：口腔来源与 CRC 来源的 Fn 样本是否来自同一人的配对样本？**

不是。81 株口腔菌株来自无癌个体，55 株 CRC 菌株来自 59 例 CRC 患者的肿瘤组织，两套样本之间没有同一个体的配对关系，采样部位、时间与宿主背景都不同。因此 Fig. 1 的"CRC 对口腔"是群体水平的生态位比较，差异中混杂了宿主个体差异（年龄、口腔健康状况、用药）与生态位差异。作者用两种方式控制这一点：两侧都做 closed genome，并按生态位分别构建 pangenome 子集，以避免 55 对 80 的抽样不均；统计上用 prevalence 的富集检验，而不是简单比较基因数量。真正的配对设计出现在 Fig. 5a，那是 62 例同一患者的肿瘤/癌旁配对组织，用来验证"肿瘤内富集"，而不是验证"口腔→肿瘤"。这也正是本文传播假说的薄弱处：口腔菌株与肿瘤菌株只能靠基因组相似性与 gdar 的功能来推断同源，无法用同一患者的成对分离株直接证明。要补上这一环，需要同一患者同时采集口腔与肿瘤样本做配对基因组比较，这是本研究没有做的。

**问题 3：Fig. 1g 的 rpoB 系统发育树及热图，是只对 fadA 等毒力基因的分析，还是不止于此？**

不止 fadA，也不止"presence–absence"这一层，但确实只覆盖经典毒力因子。Fig. 1g 是基因 presence–absence 热图（不是拷贝数）：列是单株基因组（Fna 75、Fnn 17、Fnp 33、Fnv 10），行是七个经典毒力因子——fadA、fap2、fplA、radD、aim1、cmpA、fusolisin；热图上方是按 rpoB 序列构建的系统发育树，橙色三角形代表CRC来源菌株，蓝色圆点代表口腔来源菌株。所以它同时回答两个问题：这些毒力因子在四个亚种中的携带比例，以及携带模式是否与系统发育谱系一致。Fig. 1g 的关键读数不是某个单一基因，而是"一小部分 Fna 同时缺失 fap2、cmpA 与 fusolisin，并且在 rpoB 树上聚成一支"——这一步把"毒力因子缺失"从随机分布变成了谱系特征，才引出后面的 C1、C2。需要说明两点：一是 fadA2、fadA3 与 fplA 的显著性比较是在 Fig. 3a 才纳入的，Fig. 1g 的七行里没有 fadA2、fadA3；二是 Extended Data Fig. 1f 是在亚种层面（Fna 对 Fnv）比较，结论是没有任何一个毒力因子在 Fna 中显著更高，这恰好否定了"Fna 靠经典毒力因子富集"的简单假设，Fig. 1g 是在这个否定之后才往下一层找的。

**问题 4：Fig. 3c 基于 PPanGGOLiN 的 pangenome 图是怎么绘制的？PPanGGOLiN 的分析原理是什么？节点、连线等标识如何读？eut 和 pdu 是怎么得到的？**

这张网络图是 Fig. 3c（C1、C2 层面的 pangenome 图），Extended Data Fig. 5c 是同一工具的另一张图，用来标出 gdar。PPanGGOLiN 的全称是 Partitioned PanGenome Graph of Linked Neighbors，做法分三步：先把 135 株 Fn 的蛋白序列做同源聚类得到基因家族（阈值 90% identity、90% coverage）；再构建另一张图，一类节点是基因家族、一类节点是基因组，边表示"该基因家族出现在该基因组中"；然后按"持久性"（persistence，一个基因家族出现在多少个基因组里）把基因家族分成 persistent、shell、cloud 三类，并用马尔可夫随机场在图上做平滑，使分类同时考虑基因组的邻接关系而不是只看单一阈值；最后利用基因在染色体上的先后顺序构建"分区 pangenome 图"，把相邻的 cloud 基因家族串成基因组区域。落到图上：每个节点是一个基因家族，节点大小表示它在 Fn 基因组中的相对出现频率，颜色表示所属分区（红为 Fna core、绿为 C1 accessory、紫为 C2 accessory），相邻节点之间的连线表示这两个基因在至少一个基因组中相邻共线，所以一条链就是一段保守排列的基因区，也就是 operon。eut 与 pdu 就是这么读出来的——在紫色的 C2 accessory 节点里有一条连续的、注释为 ethanolamine 利用和 1,2-propanediol 利用的链，只在 C2 基因组中出现、在 C1 中缺失，于是被判定为 C2 特有的 operon；再用基因组坐标核对，得到 Fig. 3d 中约 16 kb 与 15.5 kb 的长度。顺序上是"先由邻接链加功能注释发现 operon"，不是先假设 eut、pdu 再去图上找；这与 Anvi'o 的分析互为印证（两者都指向代谢功能为主）。

**问题 5：Fig. 5a 的结果基于什么测序？右侧 Fn 亚种相对丰度图怎么绘制？是否用已有参考数据库从物种水平注释到亚种水平？**

Fig. 5a 用的是 16S rRNA 基因 V3–V4 区扩增子测序（Zymo 建库，341F/805R 引物），样本是 116 例初治 CRC 患者的肿瘤组织，其中 62 例同时有癌旁正常组织，构成 62 对配对样本，统计用单侧配对 t 检验。右侧那张图的画法是：纵轴是该亚种或 clade 的 ASV 在样本 16S 总读段中的相对丰度，横轴按类群分组（Fn 各亚种、Fna C1、Fna C2、其他 Fn 亚种），每个点代表一个患者，同一患者的肿瘤与癌旁两点相连，柱高为均值 ± 标准误，两组用不同颜色区分。注释确实借助参考库，但不是"拿公共库从物种水平硬往下推"：作者用本文 135 株基因组的 16S 序列自建了一套参考集，并特意加入 Fnv 的 16S（因为 C1 的 16S 与 Fnv 在树上靠得近，不加会误判为 Fnv），先从 SILVA 138.1 中删掉与之匹配的条目，再把 C1、C2、Fnv 的标签写进去，然后用 nf-core AmpliSeq 流程与 DADA2 得到 ASV、比对到这套自建参考数据库，从而把 Fn 的读段分到 C1 或 C2。SILVA 本身只到种一级，没有 C1、C2 这一层，所以这一步是"自建库 + ASV"，而不是"公共库下推"。局限也要讲清楚：16S 只有 V3–V4 一段，C1、C2 的区分实际依赖少数几个位点，因此作者用 Fig. 5c 的鸟枪法宏基因组（MetaPhlAn4 的 SGB）做了正交验证。

**问题 6：本文发表后是否有学者质疑 Fna C1 的分类，以及作者是否作出回应？**

本文发表后，Fna C1 与 C2 的分类学地位经历了进一步讨论。最初的争议主要涉及 C1 是否与此前描述的 Fusobacterium watanabei 为同一分类单元，以及 C2 是否应当作为独立物种进行界定。2025 年相关研究进一步支持将 C1 与 F. watanabei 联系起来，将 C2 与 F. animalis 联系起来。2026 年，Bi 等通过对 540 个 Fusobacterium 基因组开展 ANI 和系统发育分析，进一步支持这两个分群分别对应不同物种。因此，本文提出的 C1、C2 分化具有后续分类学研究的支持，但需要注意，原文发表时采用的是 Fna C1、Fna C2 的命名方式，后续分类学名称的更新不应反向替代原文中的历史命名。

## 参考文献

1. Jiang, S. S., Chen, Y. X. & Fang, J. Y. *Fusobacterium nucleatum*: ecology, pathogenesis and clinical implications. *Nat. Rev. Microbiol.* **24**, 197–214 (2026). 
2. Krieger, M. et al. Stratification of *Fusobacterium nucleatum* by local health status in the oral cavity defines its subspecies disease association. *Cell Host Microbe* **32**, 479–488.e4 (2024). 
3. Brennan, C. A. & Garrett, W. S. *Fusobacterium nucleatum* — symbiont, opportunist and oncobacterium. *Nat. Rev. Microbiol.* **17**, 156–166 (2019).
4. Wang, N. & Fang, J. Y. *Fusobacterium nucleatum*, a key pathogenic factor and microbial biomarker for colorectal cancer. *Trends Microbiol.* **31**, 159–172 (2023). 
5. Borozan, I. et al. Molecular and pathology features of colorectal tumors and patient outcomes are associated with *Fusobacterium nucleatum* and its subspecies *animalis*. *Cancer Epidemiol. Biomarkers Prev.* **31**, 210–220 (2022). 
6. Zeller, G. et al. Potential of fecal microbiota for early-stage detection of colorectal cancer. *Mol. Syst. Biol.* **10**, 766 (2014).
7. Feng, Q. et al. Gut microbiome development along the colorectal adenoma–carcinoma sequence. *Nat. Commun.* **6**, 6528 (2015).
8. Yu, J. et al. Metagenomic analysis of faecal microbiome as a tool towards targeted non-invasive biomarkers for colorectal cancer. *Gut* **66**, 70–78 (2017).
9. Vogtmann, E. et al. Colorectal cancer and the human gut microbiome: reproducibility with whole-genome shotgun sequencing. *PLoS One* **11**, e0155362 (2016).
10. Wirbel, J. et al. Meta-analysis of fecal metagenomes reveals global microbial signatures that are specific for colorectal cancer. *Nat. Med.* **25**, 679–689 (2019).
11. Thomas, A. M. et al. Metagenomic analysis of colorectal cancer datasets identifies cross-cohort microbial diagnostic signatures and a link with choline degradation. *Nat. Med.* **25**, 667–678 (2019).
12. Yachida, S. et al. Metagenomic and metabolomic analyses reveal distinct stage-specific phenotypes of the gut microbiota in colorectal cancer. *Nat. Med.* **25**, 968–976 (2019).
13. Kostic, A. D. et al. Genomic analysis identifies association of *Fusobacterium* with colorectal carcinoma. *Genome Res.* **22**, 292–298 (2012).
14. Castellarin, M. et al. *Fusobacterium nucleatum* infection is prevalent in human colorectal carcinoma. *Genome Res.* **22**, 258–268 (2012).
15. Tahara, T. et al. *Fusobacterium* in colonic flora and molecular features of colorectal carcinoma. *Cancer Res.* **74**, 1311–1318 (2014).
16. Rubinstein, M. R. et al. *Fusobacterium nucleatum* promotes colorectal carcinogenesis by modulating E-cadherin/β-catenin signaling via its FadA adhesin. *Cell Host Microbe* **14**, 195–206 (2013).
17. Gur, C. et al. Binding of the Fap2 protein of *Fusobacterium nucleatum* to human inhibitory receptor TIGIT protects tumors from immune cell attack. *Immunity* **42**, 344–355 (2015).
18. Abed, J. et al. Fap2 mediates *Fusobacterium nucleatum* colorectal adenocarcinoma enrichment by binding to tumor-expressed Gal-GalNAc. *Cell Host Microbe* **20**, 215–225 (2016).
19. Bullman, S. et al. Analysis of *Fusobacterium* persistence and antibiotic response in colorectal cancer. *Science* **358**, 1443–1448 (2017).
20. Eren, A. M. et al. Anvi'o: an advanced analysis and visualization platform for 'omics data. *PeerJ* **3**, e1319 (2015).
21. Enright, A. J., Van Dongen, S. & Ouzounis, C. A. An efficient algorithm for large-scale detection of protein families. *Nucleic Acids Res.* **30**, 1575–1584 (2002).
22. Aramaki, T. et al. KofamKOALA: KEGG ortholog assignment based on profile HMM and adaptive score threshold. *Bioinformatics* **36**, 2251–2252 (2020).
23. Gardner, S. N., Slezak, T. & Hall, B. G. kSNP3.0: SNP detection and phylogenetic analysis of genomes without genome alignment or reference genome. *Bioinformatics* **31**, 2877–2878 (2015).
24. Richter, M. & Rosselló-Móra, R. Shifting the genomic gold standard for the prokaryotic species definition. *Proc. Natl Acad. Sci. USA* **106**, 19126–19131 (2009).
25. Payne, L. J. et al. PADLOC: a web server for the identification of antiviral defence systems in microbial genomes. *Nucleic Acids Res.* **50**, W541–W550 (2022).
26. Arndt, D. et al. PHASTER: a better, faster version of the PHAST phage search tool. *Nucleic Acids Res.* **44**, W16–W21 (2016).
27. Gautreau, G. et al. PPanGGOLiN: depicting microbial diversity via a partitioned pangenome graph. *PLoS Comput. Biol.* **16**, e1007732 (2020).
28. Callahan, B. J. et al. DADA2: high-resolution sample inference from Illumina amplicon data. *Nat. Methods* **12**, 581–583 (2015).
29. Blanco-Míguez, A. et al. Extending and improving metagenomic taxonomic profiling with uncharacterized species using MetaPhlAn 4. *Nat. Biotechnol.* **41**, 1633–1644 (2023).
30. Tomida, J. et al. *Fusobacterium watanabei* sp. nov. as additional species within the genus *Fusobacterium*, isolated from human clinical specimens. *Anaerobe* **69**, 102323 (2021). 
31. Molteni, C., Forni, D., Cagliani, R. & Sironi, M. Comparative genomics reveal a novel phylotaxonomic order in the genus *Fusobacterium*. *Commun. Biol.* **7**, 1102 (2024). 
32. Sivertsen, A. et al. Reassessing taxonomy and virulence in the *Fusobacterium nucleatum* group—rebuttal of *Fusobacterium animalis* clades "Fna C1" and "Fna C2," genome announcement for *Fusobacterium watanabei*, and description of *Fusobacterium paranimalis* sp. nov. *mBio* **16**, e00941-25 (2025). 
33. Zepeda-Rivera, M. A. et al. Genome sequences of eight *Fusobacterium watanabei* sp. isolates. *Microbiol. Resour. Announc.* **14**, e00132-25 (2025). 
34. Zepeda-Rivera, M. A., Dewhirst, F. E., Bullman, S. & Johnston, C. D. Addressing controversy in *Fusobacterium* nomenclature: what exactly does "*F. nucleatum*" refer to? *Gut Microbes* **17**, 2514797 (2025).
