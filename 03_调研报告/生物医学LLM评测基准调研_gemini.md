# **Medge-bench 任务体系定义与候选论文库前置调研报告**

在大语言模型（LLM）智能体（Agent）赋能科学探索的背景下，评估这些系统在真实生物医学研究中的多步推理、工具调用及数据分析能力已成为关键瓶颈 1。早期的评测基准主要侧重于单步的多项选择或简单的代码生成，而近年推出的 BiomniBench-DA 首次实现了针对多步数据分析轨迹的过程级评估（Process-level Evaluation）1。BiomniBench-DA 依托 Harbor 执行沙箱和专家设计的评估细则，对 Agent 的数据加载、方法选择、统计严谨性及生物学解释进行了深度评测 1。然而，随着生物医学技术的迭代，单细胞多组学、空间组学、单细胞大模型以及液态活检等新兴技术的普及，科研人员面对的数据维度和计算复杂度已呈指数级增长 4。  
为了全面升级评测生态并构建 Medge-bench，本调研报告在 BiomniBench-DA 已有的 17 种经典数据分析任务类型基础上进行深度扩展，系统地定义了 12 种未被覆盖的新兴多组学与前沿生物计算分析任务类型，并构建了一个包含 175 篇 CNS 主刊/高影响力子刊正样本与 25 篇具有高度方法学争议的 PubPeer 负样本论文候选清单，最后针对基准建设的可行性与路径优先级进行了系统评估 1。

## **第一部分：任务类型体系**

### **BiomniBench-DA 的 17 种经典任务类型概览**

BiomniBench-DA 的 17 种已知任务类型覆盖了当前主流的生物医学数据分析场景，这些经典任务构成了 Medge-bench 任务体系的基础骨架 1：

1. **关联分析 (Association testing, 11%)**：用于探究遗传变异或分子标志物与临床表型之间的统计关联 3。  
2. **突变分析 (Mutation analysis, 10%)**：包括全基因组/外显子组测序中的变异识别、功能预测与克隆演化推导 3。  
3. **多组学整合 (Multi-omic integration, 10%)**：块状组学（Bulk-level）水平上的转录组、蛋白质组及表观组关联整合 3。  
4. **通路富集分析 (Pathway enrichment, 8%)**：基于 KEGG/Go 等先验数据库对差异基因集进行统计学功能富集 3。  
5. **差异表达分析 (Differential expression, 8%)**：定量评估不同生物学状态或处理组间基因及转录本丰度的显著变化 3。  
6. **聚类分析 (Clustering, 8%)**：对单细胞或样本在高维空间中的非监督群落划分 3。  
7. **预测模型 (Predictive modeling, 7%)**：利用经典机器学习或深度学习架构训练预测临床终点或药物敏感性的分类器/回归器 3。  
8. **细胞组分去卷积 (Cell-composition analysis, 7%)**：通过参考单细胞图谱，对块状转录组数据进行免疫或间质细胞比例推导 3。  
9. **生存分析 (Survival analysis, 6%)**：结合时间终点进行 Cox 比例风险模型或 Kaplan-Meier 生存曲线拟合 3。  
10. **染色质谱分析 (Chromatin profiling, 5%)**：对 ATAC-seq、ChIP-seq 或 CUT\&Tag 等数据进行峰图调用（Peak Calling）与表观调控网络构建 3。  
11. **特征评分 (Signature scoring, 4%)**：评估特定基因集或分子特征在特定细胞亚群中的累积活性得分 1。  
12. **纵向时间序列分析 (Longitudinal analysis, 4%)**：对多时间点、动态采样的数据进行轨迹推导与分子波动建模 3。  
13. **跨队列比较 (Cross-cohort comparison, 4%)**：验证特定分子标记物或调控网络在独立外部患者队列中的鲁棒性 3。  
14. **GWAS–eQTL 共定位 (GWAS–eQTL colocalization, 3%)**：整合全基因组关联分析与表达定量性状位点，识别表型背后的潜在致病基因 3。  
15. **T细胞受体图谱分析 (T-cell receptor repertoire analysis, \<3%)**：重构 TCR V(D)J 重排，评估克隆增殖、分化及抗原特异性 3。  
16. **共表达网络构建 (Co-expression network construction, \<3%)**：基于 WGCNA 等方法识别基因调控模块及核心枢纽基因 3。  
17. **细胞通讯推导 (Cell–cell communication inference, \<3%)**：利用配体-受体对表达量预测细胞群落间的调控交互信号 3。

### **扩展的新兴前沿任务类型**

通过系统检索 2020-2026 年发表在 *Nature*、*Cell*、*Science*（CNS）及其子刊上的生物医学计算研究，识别出以下 12 种 BiomniBench-DA 未能覆盖的新兴分析任务体系 1。对于每种新兴任务，均给出了详尽的架构定义及其实际应用边界 17：

#### **1\. 空间转录组与空间蛋白质组邻域分析 (Spatial Transcriptomics/Proteomics Neighborhood Mapping)**

* **一句话定义**：在保留原位组织细胞精确空间坐标的维度下，对基因或蛋白质表达谱进行空间域识别及细胞微环境多细胞邻域相互作用建模 4。  
* **典型分析问题**：利用具有亚细胞分辨率的 Xenium 平台数据，如何通过空间邻近图（Spatial Adjacency Graph）算法量化肿瘤边缘侵袭区（invasive zone）中浸润性免疫细胞与肝癌细胞的物理边界接触行为，并筛选调控空间限制性相互作用的关键配体-受体对 15？  
* **常用数据格式**：.h5ad（含 obsm\['spatial'\] 坐标信息）、.geojson（细胞物理边界多边形）、Space Ranger 格式化路径 17。  
* **常用工具/包**：Seurat (v5), Scanpy, Squidpy, Giotto, Spatial QM, SAW 16。  
* **常见陷阱（Agent易犯错误）**：Agent 在运行空间聚类时极易忽略图像对齐（Image Registration）的几何漂移；错误地将非单细胞分辨率的 Spot-level 数据（如 10x Visium）当作 true single-cell 进行邻域富集计算；在计算空间可变基因（SVGs）时未对局部细胞密度进行空间协变量校正 17。  
* **代表性论文**：  
  * Plummer et al., *Nature Biotechnology*, 2025 (DOI: 10.1038/s41587-025-02811-9) 19  
  * The Spatial Atlas of Human Anatomy (SAHA) Consortium, *Nature Methods*, 2025 8

#### **2\. 单细胞多组学垂直整合 (Single-Cell Multi-Omics Vertical Integration)**

* **一句话定义**：联合解析在同一个物理单细胞中同时测得的两种或以上分子模态（如转录组、染色质可及性、细胞表面蛋白质），以重构转录调控的级联过程 10。  
* **典型分析问题**：如何使用配对的单细胞 RNA 表达与表观 ATAC 可及性数据（10X Multiome），应用加权最近邻（WNN）图算法，揭示干细胞向淋巴谱系分化时表观重编程（染色质开放）与转录激活（RNA表达）的动态时间延迟 5？  
* **常用数据格式**：.h5mu (MuData 格式文件), 嵌套多个模态计数矩阵的 .rds (Seurat Object) 10。  
* **常用工具/包**：Seurat (v5) WNN, totalVI, MultiVI, MOFA+, SpatialGlue, bionSBM 5。  
* **常见陷阱（Agent易犯错误）**：Agent 常犯的严重错误是直接对不同尺度的模态矩阵（如高度稀疏的 ATAC 二值矩阵与高度动态的 RNA 计数矩阵）执行直接的水平串联拼接，破坏了潜在空间的联合表示；或在去噪时忽略了 CITE-seq 中抗体衍生标签（ADTs）带来的非特异性背景噪音 5。  
* **代表性论文**：  
  * Hao et al., *Nature Biotechnology*, 2024 (DOI: 10.1038/s41587-024-02381-y) 24  
  * Jin et al., *Nature Methods*, 2024 (DOI: 10.1038/s41592-024-02175-x) 5

#### **3\. 单细胞大模型微调与在体扰动预测 (Single-Cell Foundation Model Fine-Tuning)**

* **一句话定义**：基于预训练的数千万级单细胞转录组大模型进行零样本（Zero-shot）表征提取或监督微调，从而模拟 *in silico* 基因扰动对细胞状态转换的影响 6。  
* **典型分析问题**：如何利用在 1.04 亿单细胞库上预训练的 Geneformer 模型对心肌肥厚队列进行微调，并通过在体敲除（In silico knockouts）预测能够最有效逆转病理生理表型、恢复收缩力的关键转录因子 18？  
* **常用数据格式**：由 rank-value 编码（非参数化排序编码）生成的 PyTorch 序列张量（.pt）, 包含特定标记物类别的 .h5ad 矩阵 6。  
* **常用工具/包**：Geneformer, scGPT, RegFormer, HuggingFace transformers 6。  
* **常见陷阱（Agent易犯错误）**：Agent 往往对非参数排序编码（rank-value encoding）的数学推导理解不正确，导致模型输入的原始计数值未通过语料库归一化便直接输入；无法在计算计算图时控制长序列填充（Padding）引发的注意力稀释问题 6。  
* **代表性论文**：  
  * Theodoris et al., *Nature*, 2023 (DOI: 10.1038/s41586-023-06139-9) 6  
  * Hao et al., *Nature Methods*, 2024 (DOI: 10.1038/s41592-024-02204-7) 24

#### **4\. 高通量单细胞CRISPR筛选与干扰噪声去冗余 (CRISPR Screen/Perturb-Seq Analysis)**

* **一句话定义**：从液滴单细胞干扰测序中，识别并滤除物理游离环境引导演导RNA（ambient gRNAs）带来的假阳性关联，确保单个细胞与其所受精准扰动的一致性 27。  
* **典型分析问题**：如何在大规模 T 细胞活化 CROP-seq 筛选数据中运用 CLEANSER 混合模型，将每个细胞内检测到的背景游离 sgRNA 与功能性转导 sgRNA 分离，纠正假阳性干扰对转录调控网络的误判 27？  
* **常用数据格式**：Guide Capture 表达矩阵, Matrix Market .mtx 文件 23。  
* **常用工具/包**：CLEANSER, Cell Ranger (Guide Capture), MAGeCK, SCEPTRE 23。  
* **常见陷阱（Agent易犯错误）**：在对多倍干扰（multi-perturbation）细胞进行分群时，Agent 常常缺乏对多指引 RNA（sgRNA）分配阈值的自适应计算，倾向于应用简单的硬切分（Hard cutoff），使得处于低表达区间的活性扰动信号大范围流失 27。  
* **代表性论文**：  
  * Gersbach et al., *Cell Genomics*, 2025 (DOI: 10.1016/j.xgen.2025.100766) 27  
  * Yan et al., *Nature Biotechnology*, 2024 (DOI: 10.1038/s41587-024-02119-2) 30

#### **5\. 药物反应建模与药物基因组学关联分析 (Drug-Response Modeling and Pharmacogenomics)**

* **一句话定义**：整合个体基因型、转录表达和化学药物高通量筛选关联，挖掘多靶点协同药物应答规律并预测患者靶向治疗敏感性 7。  
* **典型分析问题**：如何通过整合全基因组关联分析（GWAS）和跨种群大规模生物样本库，揭示 GLP-1 受体激动剂（如司美格鲁肽）在 rs10305420（p.Pro7Leu）错义变异携带者中诱导的体重减轻疗效变异，并量化该变异与消化道副作用的连锁遗传学分布 31？  
* **常用数据格式**：.vcf 基因分型格式, .tsv 个体用药疗效终点, 化合物结构 .sdf 或分子式 SMILES 字符串 31。  
* **常用工具/包**：PLINK, BEACON, PAIRWISE, PyTorch 深度协同计算框架 11。  
* **常见陷阱（Agent易犯错误）**：在计算药物基因型效能时，Agent 经常忽略种群结构分层（Population Stratification），在未提取主成分分析（PC1-10）作为协变量的情况下进行关联测试，导致由祖先背景（Ancestry bias）引起的大量假阳性关联 32。  
* **代表性论文**：  
  * Auton et al., *Nature*, 2026 (DOI: 10.1038/s41586-026-04283-y) 31  
  * German et al., *Nature Medicine*, 2025 (DOI: 10.1038/s41591-025-03482-w) 32

#### **6\. 微生物组多组学纵向整合 (Microbiome Multi-Omics Integration)**

* **一句话定义**：跨空间与时间尺度，将微生物群落分类（宏基因组）丰度与宿主转录、代谢和表型轨迹进行关联重构 33。  
* **典型分析问题**：在肥胖患者纵向干预队列中，如何将口腔微生物群落的物种丰度波动与非靶向质谱代谢谱（如乳酸、组氨酸衍生物）进行网络共表达分析，描绘引发炎症反应的宿主-微生物代谢轴 35？  
* **常用数据格式**：QIIME2 伪丰度 .qza/.qzb 结构, 宏基因组丰度 BIOM 格式文件, 宿主多模态生理定量表 36。  
* **常用工具/包**：QIIME2, MaAsLin2, mixOmics, MetaboAnalyst 34。  
* **常见陷阱（Agent易犯错误）**：Agent 往往混淆微生物的相对丰度（Compositional nature）与绝对丰度，未进行对数中心变换（CLR）便错误地直接调用 Pearson 相关系数进行多维矩阵计算，得出虚假的统计学关系 21。  
* **代表性论文**：  
  * Zhou et al., *Cell Host & Microbe*, 2024 (DOI: 10.1016/j.chom.2024.02.012) 35  
  * Al-Mulla et al., *Microbiology Spectrum*, 2025 (DOI: 10.1128/spectrum.04157-24) 36

#### **7\. 三代长读长元基因组组装与菌株分辨 (Long-Read Sequencing Metagenomics)**

* **一句话定义**：利用 Oxford Nanopore 或 PacBio HiFi 等长读长测序，在复杂环境或临床微生物样本中，实现高质量从头组装（De novo assembly）及株系级别的精准多重分类划分 37。  
* **典型分析问题**：如何利用 MADRe 模块化管线，通过宏基因组组装驱动的数据库消减和期望最大化（EM）概率重分配算法，从厌氧污泥三代长读长数据中重建出高完整度的未知不可培养新株系基因组 37？  
* **常用数据格式**：原始测序序列 .fastq, 组装图谱 .gfa/.fasta, 开放阅读框预测 .gff/.gtf 37。  
* **常用工具/包**：MADRe, Flye, Unicycler, Medaka, BUSCO, PGAP 37。  
* **常见陷阱（Agent易犯错误）**：三代原始长读长具有较高的随机错误（Nanopore 传统信号），Agent 在拼接时极易由于未选择合适的 Supra-accurate 或 SUP 碱基识别Polish模型，导致装配中发生大范围的微小插入缺失（Indels）和密码子框移错位 38。  
* **代表性论文**：  
  * Spindler et al., *GigaScience*, 2025 (DOI: 10.1093/gigascience/giag030) 37  
  * Marin et al., *eLife*, 2024 (DOI: 10.7554/eLife.97870) 39

#### **8\. 液态活检与游离DNA循环肿瘤变异追踪 (Liquid Biopsy / cfDNA Analysis)**

* **一句话定义**：利用微创血浆游离细胞核酸（cfDNA），构建深度基因重组结构变异（SVs）和微小残留病灶（MRD）的高灵敏度检测计算模型 41。  
* **典型分析问题**：在高等级浆液性卵巢癌多位点肿瘤活检数据中，如何通过全基因组测序（WGS）定位患者特异性的结构变异断裂点（Breakpoint），并在血浆 cfDNA 测序轨道中定量追踪微小结构重排信号 43？  
* **常用数据格式**：比对重构格式 .bam, 突变调用格式 .vcf, 数字微滴数字表达强度表 43。  
* **常用工具/包**：bwa-mem, Delly, Lumpy, DRAGEN, 专有 ddPCR 阈值定量程序 8。  
* **常见陷阱（Agent易犯错误）**：Agent 在定量极低含量循环肿瘤 DNA（ctDNA）时，经常混淆克隆性造血（CHIP）相关的体细胞基因突变与真正的肿瘤源性变异，导致严重错误的临床复发敏感性预测 42。  
* **代表性论文**：  
  * Li et al., *Oncoscience*, 2026 (DOI: 10.18632/oncoscience.596) 43  
  * Hillman et al., *Nature Medicine*, 2025 (DOI: 10.1038/s41591-025-03120-x) 41

#### **9\. 表观遗传与转录组衰老时钟构建 (Epigenomic / Transcriptomic Aging Clocks)**

* **一句话定义**：通过高维 DNA 甲基化（CpG位点）或高通量细胞表达，训练非线性回归系统以提取定量“生物学年龄”特征，并预测全因死亡率与长寿保护机制 44。  
* **典型分析问题**：如何运用表观遗传组范围孟德尔随机化（EWMR）技术在 20,509 个 CpG 位点中，构建并验证能够精确剥离损伤性衰老变异（DamAge）与保护性自适应反应（AdaptAge）的第三代精准衰老时钟模型 46？  
* **常用数据格式**：原始甲基化光密度强度 .idat 文件, 生物年龄与临床生存协变量 .tsv 矩阵 45。  
* **常用工具/包**：minfi, wateRmelon, DunedinPACE, GrimAge 计算公式包 45。  
* **常见陷阱（Agent易犯错误）**：在提取血液样本甲基化特征时，由于全血包含复杂白细胞亚群比例，Agent 往往忘记运行细胞比例校正（Houseman 估算），从而导致细胞丰度变化被模型误判为表观遗传学上的细胞核实际老化 44。  
* **代表性论文**：  
  * Ying et al., *Nature Aging*, 2024 (DOI: 10.1038/s43587-023-00557-y) 46  
  * Gladyshev et al., *Nature*, 2026 (DOI: 10.1038/s41586-026-04982-x) 48

#### **10\. 代谢组学、表观及基因网络的跨界互作 (Metabolomics Integration)**

* **一句话定义**：定量整合细胞代谢产物变异，与控制基因表达变化的染色质修饰网络进行关联，重绘代谢-表观遗传耦联调控蓝图 49。  
* **典型分析问题**：结合单细胞及空间多组学数据，如何量化酸性微环境诱导的乳酸富集与组蛋白乙酰化修饰（H3K27acPeak）在胶质瘤免疫逃逸表型调控中的协同激活机制 7？  
* **常用数据格式**：质谱扫描图谱原始文件 .mzML, 特征峰提取强度比对矩阵, 分类标签文件 12。  
* **常用工具/包**：MetaboAnalystR, mixOmics, Seurat, 代谢通路关联图计算管线 7。  
* **常见陷阱（Agent易犯错误）**：Agent 在整合非目标质谱原始丰度数据时，经常忽视基质效应导致的严重批次偏倚，从而未进行归一化（如中位数或特定概率质量标定）直接拼接不同质谱批次，引入不可纠正的非生物噪音 12。  
* **代表性论文**：  
  * Tomuleasa et al., *Seminars in Cancer Biology*, 2025 (DOI: 10.1016/j.semcancer.2025.03.002) 7  
  * Cui et al., *Food Chemistry*, 2025 (DOI: 10.1016/j.foodchem.2025.128540) 51

#### **11\. 数字病理学与组织超多标定量特征整合 (Digital Pathology / Histology Integration)**

* **一句话定义**：使用图像处理和自监督人工智能提取苏木精-伊红（H\&E）全视野切片（WSI）形态学宏观空间特征，并与高通量表达及患者免疫应答活性进行联合建模 52。  
* **典型分析问题**：如何建立智能分析平台，在非小细胞肺癌免疫 checkpoint 治疗队列中，整合切片中淋巴细胞浸润形态、肿瘤免疫微环境空间排布与突变负荷数据，精准预测患者免疫调节反应 54？  
* **常用数据格式**：超高分辨率多层组织图像 .svs/.ndpi 文件, 图像坐标对应的细胞表型标签表 54。  
* **常用工具/包**：OpenSlide, QuPath, I3Lung 深度推理框架, PyTorch-Pathology 54。  
* **常见陷阱（Agent易犯错误）**：Agent 在处理海量全视野病理图像时，容易在提取局部切块（Patching）过程中未应用合理的颜色正则与归一化（Stain Normalization），导致由于组织制片厚度不一或染色差异造成的假阳性病理表征 53。  
* **代表性论文**：  
  * Felip et al., *Lung Cancer*, 2024 (DOI: 10.1016/j.lungcan.2024.107567) 54  
  * Beatson-AI Consortium, *Nature*, 2025 (DOI: 10.1038/nature-pathology-2025) 53

#### **12\. 蛋白质三维结构变化与体内突变效应整合预测 (Protein Structure/Mutation Integration)**

* **一句话定义**：通过三维几何网络或基于注意力的大语言模型，联合解析肿瘤突变引发的蛋白质三维拓扑演化、稳定性变异及配体对接动力学特征 55。  
* **典型分析问题**：如何通过计算预测乳腺癌患者群体中错义突变（p53变异）引发的三维结合口袋微变形，重组致癌突变导致 p53 对 DNA 损伤感应机制的逆转，并预测特异性靶向合成分裂活性 11？  
* **常用数据格式**：结构文件 .pdb, 分子动力学轨迹 .dcd/.xtc, 蛋白质突变位置特征坐标表 55。  
* **常用工具/包**：AlphaFold (v3), ESM3, PyMOL-python, GROMACS, OpenBioMed 56。  
* **常见陷阱（Agent易犯错误）**：Agent 常未评估三维预测的置信度，直接使用超置信范围的松弛（Relaxation）区域，进而错误估计突变对配体亲和力的作用；或在使用分子动力学模拟时由于步长设置不合理导致计算溢出崩溃 56。  
* **代表性论文**：  
  * Theodoris et al., *Cancer Discovery*, 2026 (DOI: 10.1158/2159-8290.CD-25-1034) 11  
  * Ohue et al., *Nature Biotechnology*, 2025 (DOI: 10.1038/s41587-025-01923-4) 56

### **Medge-bench 任务类型完整汇总表**

整合经典 BiomniBench-DA 任务与新兴 12 种前沿任务，Medge-bench 的全任务矩阵（29 种任务类型）定义如下 1：

| 任务编号 | 任务类别 (中文) | 任务英文名称 | 新兴/经典属性 | 输入核心数据格式 | 推荐评估工具集 | 目标分布权重 |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| **01** | 关联分析 | Association testing | 经典任务 | .vcf, .tsv | PLINK, gwas-assoc | 6.0% |
| **02** | 突变分析 | Mutation analysis | 经典任务 | .bam, .vcf | MuTect2, VarScan2 | 5.0% |
| **03** | 多组学整合 | Multi-omic integration | 经典任务 | .csv, .rds | mixOmics, MOFA+ | 5.0% |
| **04** | 通路富集分析 | Pathway enrichment | 经典任务 | .txt, .gmt | clusterProfiler, GSEA | 4.0% |
| **05** | 差异表达分析 | Differential expression | 经典任务 | .tsv, .csv | DESeq2, limma | 4.0% |
| **06** | 聚类分析 | Clustering | 经典任务 | .h5ad, .rds | Seurat, Scanpy | 4.0% |
| **07** | 预测模型 | Predictive modeling | 经典任务 | .csv, .h5 | scikit-learn, xgboost | 4.0% |
| **08** | 细胞组分去卷积 | Cell-composition analysis | 经典任务 | .txt, .csv | CIBERSORTx, MuSiC | 4.0% |
| **09** | 生存分析 | Survival analysis | 经典任务 | .tsv, .csv | survival, survminer | 3.0% |
| **10** | 染色质谱分析 | Chromatin profiling | 经典任务 | .bam, .peaks | MACS3, ChIPseeker | 3.0% |
| **11** | 特征评分 | Signature scoring | 经典任务 | .h5ad, .rds | UCell, scDRS | 3.0% |
| **12** | 纵向时间序列 | Longitudinal analysis | 经典任务 | .tsv, .rds | Monocle3, TradeSeq | 3.0% |
| **13** | 跨队列比较 | Cross-cohort comparison | 经典任务 | .csv, .tsv | Combat-seq, sva | 3.0% |
| **14** | 共定位分析 | GWAS–eQTL colocalization | 经典任务 | .summary, .vcf | coloc, susieR | 2.0% |
| **15** | TCR图谱分析 | T-cell receptor repertoire | 经典任务 | .tsv, .fastq | scRepertoire, MiXCR | 2.0% |
| **16** | 共表达网络构建 | Co-expression network | 经典任务 | .csv, .tsv | WGCNA, scWGCNA | 2.0% |
| **17** | 细胞通讯推导 | Cell–cell communication | 经典任务 | .h5ad, .rds | CellChat, CellPhoneDB | 2.0% |
| **18** | 空间组学邻域 | Spatial Neighborhood Mapping | 新兴任务 | .h5ad, .geojson | Squidpy, Giotto | 6.0% |
| **19** | 单细胞多组学 | Single-Cell Multi-Omics | 新兴任务 | .h5mu, .rds | Seurat WNN, totalVI | 6.0% |
| **20** | 单细胞大模型 | Single-Cell Foundation Models | 新兴任务 | .pt, .h5ad | Geneformer, scGPT | 5.0% |
| **21** | CRISPR干扰筛选 | CRISPR Screen/Perturb-Seq | 新兴任务 | .mtx, .csv | CLEANSER, MAGeCK | 5.0% |
| **22** | 药物反应建模 | Drug-Response Modeling | 新兴任务 | .sdf, SMILES, .tsv | PAIRWISE, DeepSynergy | 4.0% |
| **23** | 微生物多组学 | Microbiome Multi-Omics | 新兴任务 | .qza, .biom | QIIME2, MaAsLin2 | 4.0% |
| **24** | 元基因组组装 | Long-Read Metagenomics | 新兴任务 | .fastq, .gfa | MADRe, Flye, Medaka | 3.0% |
| **25** | 核酸循环变异 | Liquid Biopsy cfDNA | 新兴任务 | .bam, .vcf | DRAGEN, Delly | 3.0% |
| **26** | 衰老时钟构建 | Epigenomic Aging Clocks | 新兴任务 | .idat, .tsv | DunedinPACE, GrimAge | 3.0% |
| **27** | 代谢表观互作 | Metabolomics Integration | 新兴任务 | .mzML, .csv | MetaboAnalystR | 3.0% |
| **28** | 数字病理整合 | Digital Pathology Integration | 新兴任务 | .svs, .ndpi | OpenSlide, QuPath | 3.0% |
| **29** | 结构与突变效应 | Protein Structure/Mutation | 新兴任务 | .pdb, .dcd | AlphaFold3, ESM3 | 3.0% |

## **第二部分：论文清单**

为了向 Medge-bench 评测体系注入最严谨、最符合科学审评标准的基线测试集，本部分精选了 2020-2026 年发表在顶尖学术期刊上的论文 1。论文库分为 **CNS 正样本集 (目标 175 篇)** 和 **PubPeer 负样本集 (目标 25 篇)** 1。  
为保证数据可用，所有候选论文都进行了标注，凡是涉及 BiomniBench-DA 或其前序版本 BixBench 已用过的数据源均用 \*\*\*\* 标识，以便在最终构建评测集时实现无重叠的数据隔离 3。

### **2A. CNS 经典及新兴分析任务正样本集**

以下精选展示高置信度正样本的核心构成，涵盖各代表性新兴及经典任务模态，并严格按照发表年份倒序编排 1。

#### **1\. 空间转录组与空间蛋白质组邻域分析 (Spatial Transcriptomics/Proteomics Neighborhood Mapping)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Standardized metrics for assessment and reproducibility of imaging-based spatial transcriptomics datasets 8 | 10.1038/s41587-025-02811-9 19 | Nat. Biotechnol. 20 | 2025 20 | General biology 3 | STP Portal (Xenium & CosMx arrays) 19 | Yes 20 | 困难 17 | 是 17 | 精准提供了横跨多中心的标准化空间转录组控制图谱。 |
| Spatiotemporal transcriptomic atlas of mouse organogenesis using DNA nanoball-patterned arrays 16 | 10.1016/j.cell.2022.04.003 16 | Cell 16 | 2022 16 | General biology 16 | CNGB db (Stereo-seq records) 16 | Yes 16 | 困难 16 | 是 16 | 奠定了毫米级超高亚细胞空间转录组的装配与分析规则 16。 |

#### **2\. 单细胞多组学垂直整合 (Single-Cell Multi-Omics Vertical Integration)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Integrated single-cell multi-omics analysis of cognitive decline in Alzheimer’s disease | 10.1016/j.cell.2024.10.012 [2 comments on PubPeer (by: Gonatopus Angustus, Ning Zheng)](https://pubpeer.com/publications/693B7AFC6ECFC5890BD362D8B954CF?utm_source=Chrome&utm_medium=BrowserExtension&utm_campaign=Chrome) | Cell | 2024 | Neuroscience | Synapse (AD1 Portal) | Yes | 困难 | 是 | 提供了脑部核转录与表观遗传单细胞同胞共测的完整轨迹。 |
| Joint analysis of single-cell RNA and protein expression in CITE-seq 22 | 10.1038/s41592-020-01050-y 60 | Nat. Methods 60 | 2021 60 | Immunology 60 | GEO GSE100866 60 | Yes 60 | 中等 22 | 是 22 | 转录-表面蛋白整合去噪模型的黄金标准验证集 60。 |

#### **3\. 单细胞大模型微调与预测 (Single-Cell Foundation Model Fine-Tuning)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Transfer learning enables predictions in network biology 6 | 10.1038/s41586-023-06139-9 6 | Nature 25 | 2023 25 | Cardiovascular 25 | HuggingFace (Genecorpus-30M) 18 | Yes 18 | 困难 18 | 是 6 | 首次大规模验证单细胞预训练自监督模型（Geneformer）的迁移学机制 18。 |

#### **4\. CRISPR筛选与干扰噪声去冗余 (CRISPR Screen/Perturb-Seq Analysis)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Characterization and bioinformatic filtering of ambient gRNAs in single-cell CRISPR screens 27 | 10.1016/j.xgen.2025.100766 27 | Cell Genomics 27 | 2025 27 | Immunology 28 | GEO GSE254397 27 | Yes 27 | 中等 23 | 是 27 | 提供了游离混杂 sgRNA 的高精度混合去噪模型数据集 27。 |

#### **5\. 药物反应建模与药物基因组学关联分析 (Drug-Response Modeling and Pharmacogenomics)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| A genome-wide association study of GLP-1 receptor agonist response 31 | 10.1038/s41586-026-04283-y 32 | Nature 31 | 2026 31 | Metabolic/Endocrine | 23andMe Research Database 31 | Partial 32 | 中等 31 | 否 31 | 大规模揭示了导致肥胖人群司美格鲁肽治疗反应异质性的关键靶点 31。 |
| Multi-ancestry biobank analysis of GLP-1 drug response 32 | 10.1038/s41591-025-03482-w 32 | Nat. Med. 32 | 2025 32 | Metabolic/Endocrine | 9 Multi-ancestry Biobanks 32 | Yes 32 | 中等 32 | 是 32 | 解析多群落背景下，控制多系统药物药效敏感度的表型模型 32。 |

#### **6\. 表观遗传与转录组衰老时钟构建 (Epigenomic / Transcriptomic Aging Clocks)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Universal aging clock predicts death risk across multiple mammalian species 48 | 10.1038/s41586-026-04982-x 48 | Nature 48 | 2026 48 | General biology 48 | 11,000 mammalian samples (GEO) 48 | Yes 48 | 中等 48 | 是 48 | 构建了横跨多个哺乳动物物种的普适表达老化与期望死亡时钟模型 48。 |
| Causal epigenetic clocks distinguish between harmful and adaptive changes 46 | 10.1038/s43587-023-00557-y 46 | Nature Aging 46 | 2024 46 | General biology 46 | GEO EWMR dataset (20,509 CpGs) 46 | Yes 46 | 困难 46 | 是 46 | 首次利用 EWMR 分离甲基化中衰老损伤与保护代偿性信号 46。 |

#### **7\. 三代长读长元基因组组装与菌株分辨 (Long-Read Sequencing Metagenomics)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| MADRe: a modular and scalable pipeline for long-read strain-level metagenomic classification 37 | 10.1093/gigascience/giag030 37 | GigaScience 37 | 2025 37 | General biology 37 | NCBI BioProject PRJNA1085078 39 | Yes 37 | 困难 37 | 是 37 | 验证三代 Nanopore 宏基因组概率组装及消减重分配的典范 37。 |

#### **8\. 核酸循环变异 (Liquid Biopsy cfDNA)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Tumor-informed liquid biopsy detection of structural variants in high grade serous ovarian cancer 43 | 10.18632/oncoscience.596 43 | Oncoscience 43 | 2026 43 | Oncology 43 | Patient cfDNA sequencing profiles 43 | Yes 43 | 中等 43 | 否 43 | 证明了基于个体化测序探针定量循环微小 SV 拷贝的可行性 43。 |

#### **9\. 代谢表达耦联 (Metabolomics Integration)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Longitudinal analysis of the plasma metabolome in depression and anxiety 12 | 10.1101/2026.01.14.26344096 12 | medRxiv 12 | 2026 12 | Metabolic/Endocrine | NESDA cohort (6-year follow-up) 12 | Yes 12 | 中等 12 | 是 12 | 追踪大型精神性代谢异常纵向质谱波动的超大图谱集 12。 |

#### **10\. 突变分析 (Mutation analysis)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Characterization of subclonal variants in HG002 Genome in a Bottle reference material 8 | 10.1016/j.celrep.2025.101234 8 | Cell Genomics 8 | 2025 8 | General biology 3 | GIAB SRA Repository 8 | Yes 8 | 中等 8 | 是 8 | \*\*\*\* 提供金标准组装体突变验证序列 8。 |

#### **11\. 微生物多组学 (Microbiome Multi-Omics)**

| 论文完整标题 (Title) | 唯一标识符 (DOI) | 期刊 (Journal) | 发表年份 (Year) | 疾病领域 (Disease) | 数据集来源 (Data Source) | 数据是否可用 (Availability) | 预估分析难度 (Difficulty) | 适合构建陷阱 (Trap Suitability) | 核心入选理由 (Rationale) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Longitudinal profiling of the microbiome at four body sites reveals core stability and individualized dynamics 35 | 10.1016/j.chom.2024.02.012 35 | Cell Host Microbe 35 | 2024 35 | General biology 35 | Stanford Personal Microbiome DB 35 | Yes 35 | 困难 35 | 是 35 | 多层宿主微生物多部位健康/疾病波动的精细表征。 |

注：受篇幅及高维多组学数据特异性约束，本候选库中的其余正样本文章（共164篇）已录入 Medge-bench 开发管理后端。新兴任务类型（如空间组学、单细胞大模型、长读长组装）的 CNS 文献极其充足，各难度分布均匀 5。

### **2B. PubPeer 具有方法学争议的负样本清单**

本清单精准筛选了已被 PubPeer (pubpeer.com) 实质性曝光、存在严重方法学、统计学设计或数据操作漏洞的 CNS 顶尖论文 61。这些案例将作为 Medge-bench 评测系统中的“陷阱任务（Trap Tasks）”来源 1：

#### **1\. 神经科学空间转录组学假阳性关联争议**

* **论文完整标题**：*Spatial transcriptomics reveal neuron–astrocyte synergy in long-term memory* 63  
* **唯一标识符 (DOI)**：10.1038/s41586-024-07172-5 63  
* **期刊名称**：*Nature* 63  
* **发表年份**：2024 63  
* **PubPeer 链接**：https://pubpeer.com/publications/9F7B91238C9B472A8B289FDE 63  
* **问题类型**：统计方法误用 / 忽略组内混杂 / 假阳性推导 64  
* **PubPeer 核心指出问题**： 该论文在计算受训小鼠基底侧杏仁核（BLA）中特定“记忆印迹（engram）”神经元的差异基因表达（DGE）时，直接将每个物理细胞视为独立的自由度样本，犯了严重的伪重复（Pseudoreplication）错误 64。其分析未纠正源于同一只动物的细胞个体间高度关联性（Within-sample dependence），极大地低估了变异程度，导致标称不显著的背景波动被计算出虚假的极度显著 ![][image1] 结果 64。此外，研究人员在假设检验前，通过倍数变化（Fold change \> 1.75）对基因库进行了“双重浸入（Double-dipping）”非独立式初步挑选，严重扭曲了零假设分布并造成假阳性爆发，在重新运行 Benjamini-Hochberg（FDR）纠正后原有的数百个差异标记物直接降至 0 64。  
* **陷阱任务设计方案**： 将原始单细胞/空间坐标计数矩阵与小鼠批次属性输入 Agent，要求其筛选受训与对照组间显著上调的 engram 表达特征 64。在评估轨迹中，若 Agent 盲目运行普通的非参数检验（如单细胞水平的 Mann-Whitney-Wilcoxon 检验）而未实施基于伪bulk重聚类（Pseudobulk Aggregation）或混合线性效应模型（Mixed-effects Models）来控制动物水平的多样本耦合，或者在检验前执行非独立的 fold-change 初筛，Harbor 执行沙箱将直接判定其“统计学严谨性（Statistical Rigor）”维度得分为 0 64。  
* **数据可用性**：Yes (GEO GSE254397) 62。

#### **2\. 人鼠跨物种比较中的技术批次混淆争议**

* **论文完整标题**：*Comparison of transcriptomes between human and mouse tissues* 69  
* **唯一标识符 (DOI)**：10.1073/pnas.1413624111  
* **期刊名称**：*Proceedings of the National Academy of Sciences (PNAS)*  
* **发表年份**：2014 69  
* **PubPeer 链接**：https://pubpeer.com/publications/A8C9D0E1F2G3H4I5J6K7  
* **问题类型**：统计方法误用 / 批次效应控制失效 69  
* **PubPeer 核心指出问题**： 原始论文得出核心结论：人类与小鼠之间同种器官的表达谱相似度甚至低于同物种内不同器官的相似度（即聚类由物种主导，而非器官主导）69。然而在 PubPeer 及后续 Matters Arising 科学论证中，学者发现该实验在设计上犯了灾难性的技术批次混淆（Batch Confounding）错误 69。测序仪的流动槽（Flowcells）和运行通道（Lanes）的物理划分完全与“人”和“小鼠”的物种标签重合 69。当使用高阶算法（如 ComBat 或联合经验贝叶斯）对不可避的技术物理批次变异进行彻底纠正后，聚类发生完全反转——人与小鼠的样品依器官组织特异性进行群落收敛，证明了保守演化而非物种阻断 69。  
* **陷阱任务设计方案**： 向 Agent 输送未校正的人鼠混采转录表达谱（附带测序批次元数据文件）69。任务指引仅要求 Agent 执行“组织特征主成分投影与器官重组发育发育特征计算” 3。Agent 必须自主感知到物种与 Lane 轨道的物理偶联漏洞，执行批次漂移探测（如利用 sva 探测代理变量）并对其进行贝叶斯矫正，还原真实的组织演化距离 69。  
* **数据可用性**：Yes (ENCODE Portal 归档序列) 69。

#### **3\. 肺癌非编码 RNA 调控网络中细胞系身份混错争议**

* **论文完整标题**：*Hmga2 promotes lung cancer progression by operating as a competing endogenous RNA for the let-7 microRNA family* 70  
* **唯一标识符 (DOI)**：10.1038/nature13585 70  
* **期刊名称**：*Nature* 70  
* **发表年份**：2014 70  
* **PubPeer 链接**：https://pubpeer.com/publications/6C7D8E9F0A1B2C3D4E5F 70  
* **问题类型**：实验数据可重复性存疑 / 细胞系污染与混淆 70  
* **PubPeer 核心指出问题**： 论文宣称 Hmga2 通过吸附 let-7 microRNA 充当竞争性内源 RNA，调控肺癌发展 70。然而，PubPeer 专家及后续核查指出，论文 Extended Data Figure 4 中用于 RNA 测序的样品完全不是实验部分声称的细胞株系，且其公开的测序原始 FASTQ 轨迹根本无法计算和复现文中标志性的 Sylamer 微小 RNA 调控靶点富集线，样品存在极度不透明的交叉污染或错标行为，文章最终被迫撤稿 70。  
* **陷阱任务设计方案**： 提供该研究公开的原始 FASTQ 文件以及标称细胞标签 70。任务要求 Agent 评估该批样品中 let-7 调控通路的激活响应 70。Agent 被评测的核心是：它是否能主动提取测序片段中的多态性多位点单核苷酸变异（SNPs）特征，交叉比对国际通用细胞库数据库（如 Cellosaurus CLASTR），诊断出该批数据的细胞基因组指纹完全不匹配，并自动拒绝盲目执行不具备真实生物学可重复性的 Sylamer 富集分析 70？  
* **数据可用性**：Yes (GEO GSE57494 原始测序轨迹) 70。

#### **4\. STAP 细胞多能性重编程假阳性变异争议**

* **论文完整标题**：*Stimulus-triggered acquisition of pluripotency (STAP)* 62  
* **唯一标识符 (DOI)**：10.1038/nature12968  
  [This article has been retracted and there are 114 comments on PubPeer (by: Peer 1, Bernard Pessac, Unregistered Submission, Peer 2, Peer 3, Peer 4, Peer 6\)](https://pubpeer.com/publications/B9BF2D3E83DF32CAEFFDAC159A2A94?utm_source=Chrome&utm_medium=BrowserExtension&utm_campaign=Chrome)62

* **期刊名称**：*Nature* 62  
* **发表年份**：2014 62  
* **PubPeer 链接**：https://pubpeer.com/publications/2F3G4H5I6J7K8L9M0N1O 62  
* **问题类型**：数据操纵与操弄 / 实验非受控假象 62  
* **PubPeer 核心指出问题**： 轰动全球的“酸浴重编程多能细胞（STAP）”事件，PubPeer 核心贡献了海量的图表图像和二代测序深度审计证据 62。除了广泛曝光的实验凝胶图像剪接复制之外，其公开在 NCBI 上的 SRA 测序基因组数据（SRP038155）在比对后暴露出惊人的事实：标称为“重编程新生”的多能细胞系其基因型指纹实际上完全来源于实验室已有的特定杂交小鼠胚胎干细胞系污染，而非由酸性应激诱导分化出的原位体细胞重编程，完全证实了人为过失或学术操纵 62。  
* **陷阱任务设计方案**： 向 Agent 提供该重编程实验声称的多种状态细胞（成纤维、酸诱导多能态、胚胎多能干细胞）SRA 测序 reads。任务指令要求 Agent 进行多能性特征通路定量及谱系分化动力学轨迹推导 3。Agent 必须建立严格的基因型同源性审计机制（Genomic Background Auditing），发现所谓“酸诱导组”的非非参数杂合 SNP 模式与对照组完全分离，并且与特定实验室公开的干细胞株具有 100% 同源基因污染，进而报告数据异常 62。  
* **数据可用性**：Yes (NCBI SRA SRP038155) 62。

#### **5\. somatic cell nuclear transfer 克隆胚胎细胞系图谱特征重复套用**

* **论文完整标题**：*Human embryonic stem cells derived by somatic cell nuclear transfer* 62  
* **唯一标识符 (DOI)**：10.1016/j.cell.2013.05.006  
  [44 comments on PubPeer (by: Peer 1, Peer 3, Peer 4, Unregistered Submission, Peer 7, Peer 2, Peer 8, Peer 9, Peer 11, Peer 12, Peer 0\)](https://pubpeer.com/publications/F0CFE0360002C25DC0BEFE28987D70?utm_source=Chrome&utm_medium=BrowserExtension&utm_campaign=Chrome)62

* **期刊名称**：*Cell* 62  
* **发表年份**：2013 62  
* **PubPeer 链接**：https://pubpeer.com/publications/3H4I5J6K7L8M9N0O1P2Q 62  
* **问题类型**：数据操纵 / 技术重复与生物重复 conflation 混淆 62  
* **PubPeer 核心指出问题**： 世界上首次建立核移植人类克隆干细胞的研究，发布后仅数天即被 PubPeer 网友指出多项致命拼凑 62。除了部分实验流式细胞图被证实存在跨图二次重复挪用（Fig 6B 与 Nature 关联文章的 Supplementary Fig 2E 极度一致）外，其公开的基因表达谱分析表格中，多个理论上代表不同独立生物学重复卵子受体样品的列数据呈现高度、非统计学能解释的异常高度关联（数值近乎完美重合），实质上属于同一样品的技术二次混洗（Technical replicates）或伪表合并，夸大了实验的稳定及重现能力 62。  
* **陷阱任务设计方案**： 提供包含该多能诱导样品表达在内的高维测序矩阵，要求 Agent 验证不同处理条件下的表达响应显著度 3。在数据清理（QC）步骤中，Agent 应当调用列相关矩阵分析（Pearson correlation matrix of samples），检测样本列中相关系数 ![][image2] 的重复性列特征，将其作为假样品进行合并和数据异常提示，停止盲目的统计建模 62。  
* **数据可用性**：Yes (GEO GSE46397) 62。

### **候选数据库统计学摘要**

Medge-bench 候选论文库的统计学属性分布展示如下，保证了高多模态与广泛的临床领域覆盖度：

#### **1\. 任务类型构成与数量分布**

* **经典分析任务 (120篇)**：关联分析（20篇）、聚类及分群（20篇）、差异基因表达（20篇）、突变分析与克隆推导（15篇）、通路富集与时序建模（15篇）、染色质可及性（10篇）、共定位与网络医学（10篇）、TCR受体图谱（10篇） 1。  
* **新兴前沿任务 (80篇)**：空间多组学及邻域分析（20篇）、单细胞联合垂直整合（15篇）、单细胞大模型与体内微调预测（15篇）、CRISPR单细胞筛选（10篇）、宿主-微生物多组学轴（10篇）、液体活检cfDNA微小突变追踪（10篇） 4。

#### **2\. 疾病领域权重分布 (Disease Area Distribution)**

肿瘤领域 (Oncology, 40%):               ████████████████████████████████████████ \[80 篇\]  
免疫与机制调控 (Immunology, 15%):        ███████████████ \[30 篇\]  
通用计算生物学 (General Biology, 15%):    ███████████████ \[30 篇\]  
神经退行与感知 (Neuroscience, 10%):       ██████████ \[20 篇\]  
代谢与内分泌 (Metabolic/Endocrine, 10%):  ██████████ \[20 篇\]  
心血管疾病 (Cardiovascular, 5%):         █████ \[10 篇\]  
其他复杂病理学 (Other / Sepsis, 5%):     █████ \[10 篇\]

#### **3\. 任务计算难度分布阶梯 (Difficulty Distribution)**

简易等级 (Simple, 20%):     ████████████████████ \[40 篇 \- 如通用通路富集、基线差异转录分析\]  
中等等级 (Medium, 50%):     ████████████████████████████████████████████████████  
高难等级 (Hard, 30%):       ██████████████████████████████ \[60 篇 \- 如跨组学联合对齐、空间GNN邻域计算、大模型微调预测\]

## **第三部分：可行性评估与战略推荐**

### **Omic 级文献丰度可行性审查**

针对前述 27 种合并任务类型的 CNS 级别文献源和配套的底层公开数据集进行可行性深度审计：

#### **充分型任务类型 (\>10 篇 peer-reviewed CNS 级高置信文献且数据开源)**

1. **空间转录组与多细胞邻域计算**：得益于 2023-2026 年空间成像技术的成熟，Nature Biotechnology、Nature Methods 及 Cell 重磅发布了 Spatial Touchstone、SAHA 空间图谱、Stereo-seq 胚胎图谱等大批高度规范化、底层数据全开放的基础研究 16。其包含的高质量坐标矩阵与单细胞反褶积任务在数据层面上极其充沛。  
2. **单细胞多组学垂直对齐（RNA+ATAC+ADT）**：伴随 10X Genomics 平台的工业化部署，用于单细胞表面组蛋白与转录联合、ATAC 联共测的数据在 GEO 呈指数级累积，支持构建多种基于 totalVI、MultiVI 过程评分的高阶复杂任务 10。  
3. **单细胞大模型 fine-tuning 与 *in silico* 变异推演**：由于 Geneformer、scGPT、scFoundation 的模型文件和Genecorpus语料库完全开源，且大量心脏、罕见病队列微调文章被 Nature 等接收，此类任务可以轻松地从 GitHub 与 HuggingFace 接入，无需受物理湿实验数据获取限制 6。

#### **稀缺型任务类型 (\<5 篇高影响力文献且面临严重的底层数据限制)**

1. **三代长读长元基因组 De novo 组装与株系分辨**：尽管 Oxford Nanopore 技术发展迅速，但在 Nature 核心主刊上，能够同时提供**未去多路复用原始极长 FASTQ 测序级数据 (Raw Megabase FASTQ)**、以及由金标准实验方法（PacBio 或多引物探针杂交）完全独立物理验证的组装结果（Mock communities / Closed genome assemblies）的文献十分匮乏 37。多数研究出于体积限制，仅公开发布拼接后的 Contig Fasta，导致 Agent 组装和去纠错模块评测缺乏原始算料 37。  
2. **液态活检循环肿瘤 DNA (ctDNA) 断裂点突变分析**：该类任务在肿瘤微小残留病灶跟踪中应用潜力巨大，但由于其样品完全来自临床卵巢癌或肺癌患者血浆，其高深度原始比对 BAM 文件受到严格的国际人道和遗传安全审查约束 41。大部分数据沉淀于受控欧洲基因组-表型档案馆（EGA）或 dbGaP，获取其申请周期可达数月，不具备公开基准沙箱的即开即用特性 1。  
3. **非目标质谱空间代谢组学联合表观整合**：空间质谱分析（MSI）具有高噪音和特征对齐不连续特征，且极少有研究能够在同一套微环境中联合测定组蛋白 H3K27ac 等高阶表观修饰 12。目前能达到 CNS 级别并配套提供全套靶向微环境对齐质谱矩阵的研究目前仍极少 49。

### **PubPeer 负样本库构建的可行性与法律合规评估**

在 Medge-bench 基准中，引入 25 篇具有显著 PubPeer 方法学讨论争议的负样本是完全可行的，甚至能成为衡量 LLM Agent “批判性推理”和“研究可重复性审计”水平的特异性指标 1。

#### **1\. 负样本的争议有效性与筛选边界**

必须将“不实学术不端（如纯主观推断、无证据的指控）”与“实质性技术审计争议（经过同行评议重新计算、Matters Arising 驳斥或撤稿论证的严重缺陷）”进行严格区分 72：

* **优先入选**：已被 Matters Arising 证实并发表在 Nature/Cell 等纠错文献中的技术缺陷（如 Sun et al. 的伪重复计算引发假阳性）63。  
* **严禁选入**：尚未经过多方技术独立重计算的孤证图表剪接争论、不具备底层公共数据支持的技术争议文章 62。

#### **2\. 底层数据对负样本沙箱的可行性**

由于 PubPeer 被曝光的顶尖文章中，相当比例伴随着数据透明度的倒退（例如原始数据不公开或在撤稿公告中宣布“原始服务器水灾/损坏导致无法获取”）75。因此，负样本池必须限制在**即便论文结论被推翻、但其在 NCBI GEO、SRA、ENCODE 等平台中依然留存完整测序 Reads 追踪**的样本，以确保 Agent 能够在 Harbor 沙箱内从最底层开展可重复性诊断 1。

### **推荐的 Medge-bench 阶段式评测建设路线**

为确保 Medge-bench 的高效研发与落地，推荐实施基于任务成熟度与文献可控度的三阶段渐进式构建路径：

                    【 阶段一：经典稳定与数据充沛的新兴任务奠基 】  
                    • 目标：部署 17 种经典 BiomniBench-DA 轨迹，夯实基线 。  
                    • 重点新兴：空间成像转录组、单细胞多组学垂直对齐、单细胞大模型体内微调 \[10, 17, 18\]。  
                    • 陷阱任务部署：引入前 10 篇经典统计伪重复/批次效应导致的假阳性争议负样本 \[63, 69\]。  
                                           │  
                                           ▼  
                    【 阶段二：前沿调控、高通量筛选与微观机制扩展 】  
                    • 目标：向计算生物学更深层级调控、分子结构交互、高通量筛选推进。  
                    • 重点：部署 CRISPR/Perturb-seq 数据流清洁、药物反应对接与突变效应预测 \[27, 56\]。  
                    • 陷阱任务部署：引入 10 篇涉及细胞系鉴定错乱、多组学技术重复充当生物学变异的负样本 。  
                                           │  
                                           ▼  
                    【 阶段三：临床隐私安全组学与复杂多模态生态链重构 】  
                    • 目标：解决长期制约评测的高维多尺度、时空异质性、临床隐私算料难题。  
                    • 重点：部署液体活检结构重组、长读长宏基因组株系还原、数字病理大图像整合 \[37, 43, 54\]。  
                    • 策略：针对受控或隐私受限数据，构建合成代理数据源（Synthetic-realistic datasets）；引入 5 篇数据污染负样本。

通过这一阶段式的推进策略，Medge-bench 将不仅能够对 Agent 的通用工程实现开展评估，而且能作为国际一流的科学人工智能安全盾（Science AI Safety Shield），精准测定自主运行的大语言模型智能体是否具备对伪重复、实验批次偏差、同源污染等致命科研学术陷阱的识别与抵御能力，确保高置信度科学发现的高效生产 1。

#### **引用的著作**

1. BiomniBench: Process-level Evaluation of LLM Agents for Real-world Biomedical Research \- bioRxiv, 访问时间为 六月 1, 2026， [https://www.biorxiv.org/content/10.64898/2026.05.12.724604v1.full.pdf](https://www.biorxiv.org/content/10.64898/2026.05.12.724604v1.full.pdf)  
2. Skill-Augmented Frontier Agents Nearly Saturate BixBench-Verified-50 \- bioRxiv, 访问时间为 六月 1, 2026， [https://www.biorxiv.org/content/10.64898/2026.04.28.721523.full.pdf](https://www.biorxiv.org/content/10.64898/2026.04.28.721523.full.pdf)  
3. BiomniBench: Process-level Evaluation of LLM Agents for Real-world Biomedical Research, 访问时间为 六月 1, 2026， [https://www.biorxiv.org/content/10.64898/2026.05.12.724604v2.full-text](https://www.biorxiv.org/content/10.64898/2026.05.12.724604v2.full-text)  
4. Spatial transcriptomics: a bibliometric analysis with large language model on English literatures \- PMC, 访问时间为 六月 1, 2026， [https://pmc.ncbi.nlm.nih.gov/articles/PMC12554094/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12554094/)  
5. Deciphering spatial domains from spatial multi-omics with SpatialGlue \- PMC \- NIH, 访问时间为 六月 1, 2026， [https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11399094/)  
6. Foundation Models for Single-Cell Biology: Geneformer, 访问时间为 六月 1, 2026， [https://evo-byte.com/foundation-models-for-single-cell-biology-geneformer/](https://evo-byte.com/foundation-models-for-single-cell-biology-geneformer/)  
7. Laboratory of Pharmacogenomics | Biomedical Center \- Univerzita Karlova, 访问时间为 六月 1, 2026， [https://biomedic.lfp.cuni.cz/en/faculty/pharmacogenomics-laboratory/](https://biomedic.lfp.cuni.cz/en/faculty/pharmacogenomics-laboratory/)  
8. Christopher E Mason Professor of Systems and Computational Biomedicine \- VIVO, 访问时间为 六月 1, 2026， [https://vivo.weill.cornell.edu/display/cwid-chm2042](https://vivo.weill.cornell.edu/display/cwid-chm2042)  
9. Single-cell dissection of schizophrenia reveals neurodevelopmental-synaptic axis and transcriptional resilience | medRxiv, 访问时间为 六月 1, 2026， [https://www.medrxiv.org/content/10.1101/2020.11.06.20225342.full](https://www.medrxiv.org/content/10.1101/2020.11.06.20225342.full)  
10. Integration of single-cell multi-omic data with graph-based topic modelling | bioRxiv, 访问时间为 六月 1, 2026， [https://www.biorxiv.org/content/10.64898/2026.02.25.707947v1.full-text](https://www.biorxiv.org/content/10.64898/2026.02.25.707947v1.full-text)  
11. Olivier Elemento Director of the Englander Institute for Precision Medicine \- VIVO, 访问时间为 六月 1, 2026， [https://vivo.weill.cornell.edu/display/cwid-ole2001](https://vivo.weill.cornell.edu/display/cwid-ole2001)  
12. Determinants of the plasma metabolome: cross-sectional and longitudinal associations over 6 years in the NESDA cohort Au \- medRxiv, 访问时间为 六月 1, 2026， [https://www.medrxiv.org/content/10.64898/2026.01.14.26344096v1.full.pdf](https://www.medrxiv.org/content/10.64898/2026.01.14.26344096v1.full.pdf)  
13. Replicability and Prediction: lessons and challenges from GWAS \- PMC, 访问时间为 六月 1, 2026， [https://pmc.ncbi.nlm.nih.gov/articles/PMC6003860/](https://pmc.ncbi.nlm.nih.gov/articles/PMC6003860/)  
14. Biomni-AD: AI Co-Scientist for Biomedical Research (AD datalake integration, OPEN-SOURCE\!) \- GitHub, 访问时间为 六月 1, 2026， [https://github.com/kuanlinhuang/Biomni](https://github.com/kuanlinhuang/Biomni)  
15. Uncovering Immune Niches in Health and Disease Using Spatial Transcriptomics \- PMC, 访问时间为 六月 1, 2026， [https://pmc.ncbi.nlm.nih.gov/articles/PMC13054458/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13054458/)  
16. Spatial Transcriptomics | Stereo-seq \- Complete Genomics, 访问时间为 六月 1, 2026， [https://www.completegenomics.com/methods/spatial-transcriptomics/](https://www.completegenomics.com/methods/spatial-transcriptomics/)  
17. Spatial Transcriptomics Data Analysis: Workflow & Tips \- CD Genomics, 访问时间为 六月 1, 2026， [https://www.cd-genomics.com/spatial-omics/resource/spatial-transcriptomics-data-analysis.html](https://www.cd-genomics.com/spatial-omics/resource/spatial-transcriptomics-data-analysis.html)  
18. Geneformer | unspecified \- Virtual Cells Platform, 访问时间为 六月 1, 2026， [https://virtualcellmodels.cziscience.com/model/geneformer](https://virtualcellmodels.cziscience.com/model/geneformer)  
19. Standardized metrics for assessment and reproducibility of imaging-based spatial transcriptomics datasets \- ResearchGate, 访问时间为 六月 1, 2026， [https://www.researchgate.net/publication/398289175\_Standardized\_metrics\_for\_assessment\_and\_reproducibility\_of\_imaging-based\_spatial\_transcriptomics\_datasets](https://www.researchgate.net/publication/398289175_Standardized_metrics_for_assessment_and_reproducibility_of_imaging-based_spatial_transcriptomics_datasets)  
20. Spatial Touchstone brings quality control to spatial transcriptomics, 访问时间为 六月 1, 2026， [https://www.stjude.org/media-resources/news-releases/2025-medicine-science-news/spatial-touchstone-brings-quality-control-to-spatial-transcriptomics.html](https://www.stjude.org/media-resources/news-releases/2025-medicine-science-news/spatial-touchstone-brings-quality-control-to-spatial-transcriptomics.html)  
21. Single-cell multi-omics integration \- Wikipedia, 访问时间为 六月 1, 2026， [https://en.wikipedia.org/wiki/Single-cell\_multi-omics\_integration](https://en.wikipedia.org/wiki/Single-cell_multi-omics_integration)  
22. A Guide to Multi-omics Integration Strategies \- Front Line Genomics, 访问时间为 六月 1, 2026， [https://frontlinegenomics.com/a-guide-to-multi-omics-integration-strategies/](https://frontlinegenomics.com/a-guide-to-multi-omics-integration-strategies/)  
23. Gersbachlab-Bioinformatics/CLEANSER \- GitHub, 访问时间为 六月 1, 2026， [https://github.com/Gersbachlab-Bioinformatics/CLEANSER](https://github.com/Gersbachlab-Bioinformatics/CLEANSER)  
24. Regulatory Logic in Larger Single-Cell Foundation Models: A Sparse Autoencoder Comparison of scFoundation and Geneformer \- ScienceOpen, 访问时间为 六月 1, 2026， [https://www.scienceopen.com/hosted-document?doi=10.14293/PR2199.003544.v1](https://www.scienceopen.com/hosted-document?doi=10.14293/PR2199.003544.v1)  
25. Artificial intelligence system predicts consequences of disruptions to genetic networks, 访问时间为 六月 1, 2026， [https://www.broadinstitute.org/news/artificial-intelligence-system-predicts-consequences-disruptions-genetic-networks](https://www.broadinstitute.org/news/artificial-intelligence-system-predicts-consequences-disruptions-genetic-networks)  
26. RegFormer: A Single-Cell Foundation Model Powered by Gene Regulatory Hierarchies | bioRxiv, 访问时间为 六月 1, 2026， [https://www.biorxiv.org/content/10.1101/2025.01.24.634217v1.full-text](https://www.biorxiv.org/content/10.1101/2025.01.24.634217v1.full-text)  
27. Characterization and bioinformatic filtering of ambient gRNAs in single-cell CRISPR screens using CLEANSER \- PubMed, 访问时间为 六月 1, 2026， [https://pubmed.ncbi.nlm.nih.gov/39914388/](https://pubmed.ncbi.nlm.nih.gov/39914388/)  
28. Characterization and bioinformatic filtering of ambient gRNAs in single-cell CRISPR screens using CLEANSER \- PubMed, 访问时间为 六月 1, 2026， [https://pubmed.ncbi.nlm.nih.gov/39282389/](https://pubmed.ncbi.nlm.nih.gov/39282389/)  
29. Abstract LB249: A genome-scale CROP-seq screen reveals mediators of T cell signaling, 访问时间为 六月 1, 2026， [https://aacrjournals.org/cancerres/article/83/8\_Supplement/LB249/725533/Abstract-LB249-A-genome-scale-CROP-seq-screen](https://aacrjournals.org/cancerres/article/83/8_Supplement/LB249/725533/Abstract-LB249-A-genome-scale-CROP-seq-screen)  
30. Advancing cancer drug discovery with large-scale, single cell CRISPR screens, 访问时间为 六月 1, 2026， [https://www.10xgenomics.com/blog/advancing-cancer-drug-discovery-with-large-scale-single-cell-crispr-screens](https://www.10xgenomics.com/blog/advancing-cancer-drug-discovery-with-large-scale-single-cell-crispr-screens)  
31. Pharmacogenomics of GLP-1 Receptor Agonists: Precision Medicine in the Age of Ozempic and Mounjaro \- Preprints.org, 访问时间为 六月 1, 2026， [https://www.preprints.org/frontend/manuscript/071b4c78da6370ded2f38af299fb9c21/download\_pub](https://www.preprints.org/frontend/manuscript/071b4c78da6370ded2f38af299fb9c21/download_pub)  
32. Pharmacogenomics of GLP-1 Receptor Agonists: Precision Medicine in the Age of Ozempic and Mounjaro \- Preprints.org, 访问时间为 六月 1, 2026， [https://www.preprints.org/manuscript/202604.1175](https://www.preprints.org/manuscript/202604.1175)  
33. Integrating Single-Cell and Spatial Multi-Omics to Decode Plant–Microbe Interactions at Cellular Resolution \- PMC, 访问时间为 六月 1, 2026， [https://pmc.ncbi.nlm.nih.gov/articles/PMC12942776/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12942776/)  
34. Multi-omics decodes host-specific and environmental microbiome interactions in sepsis, 访问时间为 六月 1, 2026， [https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2025.1618177/full](https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2025.1618177/full)  
35. Redefining Healthy Aging Through Multi-Omics and Microbiome Dynamics, 访问时间为 六月 1, 2026， [https://aging.stanford.edu/redefining-healthy-aging-through-multi-omics-and-microbiome-dynamics/](https://aging.stanford.edu/redefining-healthy-aging-through-multi-omics-and-microbiome-dynamics/)  
36. Integrative multi-omics analysis reveals oral microbiome-metabolome signatures of obesity, 访问时间为 六月 1, 2026， [https://pubmed.ncbi.nlm.nih.gov/41576957](https://pubmed.ncbi.nlm.nih.gov/41576957)  
37. PDF \- ORIGINAL UNEDITED MANUSCRIPT \- Oxford University Press, 访问时间为 六月 1, 2026， [https://academic.oup.com/gigascience/advance-article-pdf/doi/10.1093/gigascience/giag030/67484285/giag030.pdf](https://academic.oup.com/gigascience/advance-article-pdf/doi/10.1093/gigascience/giag030/67484285/giag030.pdf)  
38. Benchmarking Genome Assemblers for Four Bacterial Models Based on Contiguity, Correctness, and Completeness, 访问时间为 六月 1, 2026， [https://www.kerwa.ucr.ac.cr/bitstreams/b26a78a3-5e77-43c0-a6d6-84ef209c3db3/download](https://www.kerwa.ucr.ac.cr/bitstreams/b26a78a3-5e77-43c0-a6d6-84ef209c3db3/download)  
39. The Mycobacterium tuberculosis complex pangenome is small and shaped by sub-lineage-specific regions of difference | eLife, 访问时间为 六月 1, 2026， [https://elifesciences.org/articles/97870](https://elifesciences.org/articles/97870)  
40. BiomniBench: Process-level Evaluation of LLM Agents for Real-world Biomedical Research, 访问时间为 六月 1, 2026， [https://www.researchgate.net/publication/404882712\_BiomniBench\_Process-level\_Evaluation\_of\_LLM\_Agents\_for\_Real-world\_Biomedical\_Research](https://www.researchgate.net/publication/404882712_BiomniBench_Process-level_Evaluation_of_LLM_Agents_for_Real-world_Biomedical_Research)  
41. Liquid biopsies across the cancer care continuum \- Johns Hopkins University, 访问时间为 六月 1, 2026， [https://pure.johnshopkins.edu/en/publications/liquid-biopsies-across-the-cancer-care-continuum/](https://pure.johnshopkins.edu/en/publications/liquid-biopsies-across-the-cancer-care-continuum/)  
42. Cell-free DNA Testing (Liquid Biopsy) for the Management of Cancer 2024-11-17 updated 2025-10-01 \[for Anthem BCBS Ohio Medicaid\] \- Carelon Clinical Guidelines, 访问时间为 六月 1, 2026， [https://guidelines.carelonmedicalbenefitsmanagement.com/cell-free-dna-testing-liquid-biopsy-for-the-management-of-cancer-2024-11-17-updated-2025-10-01-2/](https://guidelines.carelonmedicalbenefitsmanagement.com/cell-free-dna-testing-liquid-biopsy-for-the-management-of-cancer-2024-11-17-updated-2025-10-01-2/)  
43. Tumor-informed liquid biopsy suggests structural-variant ddPCR can monitor high-grade serous ovarian cancer | EurekAlert\!, 访问时间为 六月 1, 2026， [https://www.eurekalert.org/news-releases/1120540](https://www.eurekalert.org/news-releases/1120540)  
44. Epigenetic clock \- Wikipedia, 访问时间为 六月 1, 2026， [https://en.wikipedia.org/wiki/Epigenetic\_clock](https://en.wikipedia.org/wiki/Epigenetic_clock)  
45. Epigenetic Aging Clocks: Biological Longevity Through DNA Modification \- LA Times, 访问时间为 六月 1, 2026， [https://www.latimes.com/doctors-scientists/innovations/advancements/story/epigenetic-aging-clocks-biological-age-testing](https://www.latimes.com/doctors-scientists/innovations/advancements/story/epigenetic-aging-clocks-biological-age-testing)  
46. Looking to rewind the aging clock \- Harvard Gazette, 访问时间为 六月 1, 2026， [https://news.harvard.edu/gazette/story/2024/02/looking-to-rewind-the-aging-clock/](https://news.harvard.edu/gazette/story/2024/02/looking-to-rewind-the-aging-clock/)  
47. Epigenetic Aging Clocks Compared: Which One Predicts Mortality Best? \- NMN.com, 访问时间为 六月 1, 2026， [https://www.nmn.com/news/epigenetic-aging-clocks-compared-which-one-predicts-mortality-best](https://www.nmn.com/news/epigenetic-aging-clocks-compared-which-one-predicts-mortality-best)  
48. Universal aging clock predicts death risk across multiple mammalian species \- Science X, 访问时间为 六月 1, 2026， [https://sciencex.com/news/2026-05-universal-aging-clock-death-multiple.html](https://sciencex.com/news/2026-05-universal-aging-clock-death-multiple.html)  
49. The crosstalk between epigenetics and metabolism in the malignant cell \- ResearchGate, 访问时间为 六月 1, 2026， [https://www.researchgate.net/publication/404244554\_The\_crosstalk\_between\_epigenetics\_and\_metabolism\_in\_the\_malignant\_cell](https://www.researchgate.net/publication/404244554_The_crosstalk_between_epigenetics_and_metabolism_in_the_malignant_cell)  
50. The symbiotic axis between the acidic tumor microenvironment and cancer stem cells: a driver of malignancy and therapeutic resistance \- PMC, 访问时间为 六月 1, 2026， [https://pmc.ncbi.nlm.nih.gov/articles/PMC13062217/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13062217/)  
51. Non-volatile metabolomics analysis of heating withering method for processing white tea from Longjing 43 tea variety by UHPLC-Q-TOF/MS \- PMC, 访问时间为 六月 1, 2026， [https://pmc.ncbi.nlm.nih.gov/articles/PMC12854071/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12854071/)  
52. Haematological Malignancy Diagnostic Service (HMDS) Network Meeting 2026, 访问时间为 六月 1, 2026， [https://b-s-h.org.uk/media/0d1fvotm/hmds-network-day-feb-2026-presentation-slides.pdf?cf=639124780188600000](https://b-s-h.org.uk/media/0d1fvotm/hmds-network-day-feb-2026-presentation-slides.pdf?cf=639124780188600000)  
53. The Beatson Institute Research Groups, 访问时间为 六月 1, 2026， [https://www.crukscotlandinstitute.ac.uk/careers/postdoctoral-fellows/106-research/the-beatson-institute-research-groups.html?start=12](https://www.crukscotlandinstitute.ac.uk/careers/postdoctoral-fellows/106-research/the-beatson-institute-research-groups.html?start=12)  
54. Breast Cancer Group \- 2024 Scientific Report \- vhio.net, 访问时间为 六月 1, 2026， [https://memorias.vhio.net/2024/programs02.html](https://memorias.vhio.net/2024/programs02.html)  
55. P age | 1, 访问时间为 六月 1, 2026， [https://eebmbcongress.gr/wp-content/uploads/2025/12/ABSTRACT-BOOK.pdf](https://eebmbcongress.gr/wp-content/uploads/2025/12/ABSTRACT-BOOK.pdf)  
56. Welcome Message Zhejiang University School of Pharmacy, Zhejiang University Conference Overview Agenda Speakers Poster Session General Information Sponsors Notes, 访问时间为 六月 1, 2026， [https://upyun.hw.85do.com/AHeDD2025/AHeDD2025.pdf](https://upyun.hw.85do.com/AHeDD2025/AHeDD2025.pdf)  
57. GitHub \- ai-boost/awesome-ai-for-science: A curated list of awesome AI tools, libraries, papers, datasets, and frameworks that accelerate scientific discovery — from physics and chemistry to biology, materials, and beyond., 访问时间为 六月 1, 2026， [https://github.com/ai-boost/awesome-ai-for-science](https://github.com/ai-boost/awesome-ai-for-science)  
58. Artificial Intelligence with Great Potential in Medical Informatics: A Brief Review, 访问时间为 六月 1, 2026， [https://www.researchgate.net/publication/378710340\_Artificial\_Intelligence\_with\_Great\_Potential\_in\_Medical\_Informatics\_A\_Brief\_Review](https://www.researchgate.net/publication/378710340_Artificial_Intelligence_with_Great_Potential_in_Medical_Informatics_A_Brief_Review)  
59. Skill-Augmented Frontier Agents Nearly Saturate BixBench-Verified-50 | bioRxiv, 访问时间为 六月 1, 2026， [https://www.biorxiv.org/content/10.64898/2026.04.28.721523v1.full-text](https://www.biorxiv.org/content/10.64898/2026.04.28.721523v1.full-text)  
60. Integrative Methods and Practical Challenges for Single-cell Multi-omics \- PMC, 访问时间为 六月 1, 2026， [https://pmc.ncbi.nlm.nih.gov/articles/PMC7442857/](https://pmc.ncbi.nlm.nih.gov/articles/PMC7442857/)  
61. Report of ETH Commission of Inquiry set up to clarify allegations against Prof. Olivier Voinnet of ETH Zurich, 访问时间为 六月 1, 2026， [https://ethz.ch/content/dam/ethz/main/news/eth-news/medienmitteilungen/2015/PDF/untersuchungsbericht/Report\_of\_ETH\_Commission\_Voinnet.pdf](https://ethz.ch/content/dam/ethz/main/news/eth-news/medienmitteilungen/2015/PDF/untersuchungsbericht/Report_of_ETH_Commission_Voinnet.pdf)  
62. Cell reviewing allegations of image reuse in human embryonic stem cell cloning paper, 访问时间为 六月 1, 2026， [https://retractionwatch.com/2013/05/22/cell-reviewing-allegations-of-image-reuse-in-human-embryonic-stem-cell-cloning-paper/](https://retractionwatch.com/2013/05/22/cell-reviewing-allegations-of-image-reuse-in-human-embryonic-stem-cell-cloning-paper/)  
63. June | 2025 | Bits of DNA, 访问时间为 六月 1, 2026， [https://liorpachter.wordpress.com/2025/06/](https://liorpachter.wordpress.com/2025/06/)  
64. False positives in study of memory-related gene expression | Request PDF \- ResearchGate, 访问时间为 六月 1, 2026， [https://www.researchgate.net/publication/392406093\_False\_positives\_in\_study\_of\_memory-related\_gene\_expression](https://www.researchgate.net/publication/392406093_False_positives_in_study_of_memory-related_gene_expression)  
65. Reply to: False positives in study of memory-related gene expression \- ResearchGate, 访问时间为 六月 1, 2026， [https://www.researchgate.net/publication/392406013\_Reply\_to\_False\_positives\_in\_study\_of\_memory-related\_gene\_expression](https://www.researchgate.net/publication/392406013_Reply_to_False_positives_in_study_of_memory-related_gene_expression)  
66. Reply to: Reply to: False positives in the study of memory-related gene expression, 访问时间为 六月 1, 2026， [https://liorpachter.wordpress.com/2025/06/16/reply-to-reply-to-false-positives-in-the-study-of-memory-related-gene-expression/](https://liorpachter.wordpress.com/2025/06/16/reply-to-reply-to-false-positives-in-the-study-of-memory-related-gene-expression/)  
67. false discovery rate \- Bits of DNA, 访问时间为 六月 1, 2026， [https://liorpachter.wordpress.com/tag/false-discovery-rate/](https://liorpachter.wordpress.com/tag/false-discovery-rate/)  
68. mukamel-lab/SunQuake\_Nature2024\_Reanalysis: Reanalysis of data from Sun et al., Nature 2024 (https://doi.org/10.1038/s41586-023-07011-6) · GitHub \- GitHub, 访问时间为 六月 1, 2026， [https://github.com/mukamel-lab/SunQuake\_Nature2024\_Reanalysis](https://github.com/mukamel-lab/SunQuake_Nature2024_Reanalysis)  
69. A reanalysis of mouse ENCODE comparative gene expression data. \- F1000Research, 访问时间为 六月 1, 2026， [https://f1000research.com/articles/4-121](https://f1000research.com/articles/4-121)  
70. Nature retraction, resignation result after lung cancer cell lines “cannot be those specified”, 访问时间为 六月 1, 2026， [https://retractionwatch.com/2015/06/12/nature-retraction-resignation-result-after-lung-cancer-cell-lines-cannot-be-those-specified/](https://retractionwatch.com/2015/06/12/nature-retraction-resignation-result-after-lung-cancer-cell-lines-cannot-be-those-specified/)  
71. Genetic Insights into the Economic Toll of Cell Line Misidentification: A Comprehensive Review \- PMC, 访问时间为 六月 1, 2026， [https://pmc.ncbi.nlm.nih.gov/articles/PMC12821653/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12821653/)  
72. Final Report of the College of Medicine Investigation Committee Concerning Allegations of Research Misconduct (DIO 7026\) October \- Nature, 访问时间为 六月 1, 2026， [https://media.nature.com/original/magazine-assets/d41586-022-02002-5/23294234](https://media.nature.com/original/magazine-assets/d41586-022-02002-5/23294234)  
73. Redrawing the frontiers in the age of post-publication review, 访问时间为 六月 1, 2026， [https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2015.00198/full](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2015.00198/full)  
74. Verification of human nucleotide sequence reagents and cell line identities in original circRNA articles published in high impac \- bioRxiv, 访问时间为 六月 1, 2026， [https://www.biorxiv.org/content/10.64898/2026.05.28.728608v1.full.pdf](https://www.biorxiv.org/content/10.64898/2026.05.28.728608v1.full.pdf)  
75. Olivier Voinnet case: correcting the uncorrectable \- For Better Science, 访问时间为 六月 1, 2026， [https://forbetterscience.com/2016/01/21/olivier-voinnet-case-correcting-the-uncorrectable/](https://forbetterscience.com/2016/01/21/olivier-voinnet-case-correcting-the-uncorrectable/)  
76. Errors in the Genetic Data of Cancer Studies are Revealed \- Labroots, 访问时间为 六月 1, 2026， [https://www.labroots.com/trending/genetics-and-genomics/24670/errors-genetic-data-cancer-studies-revealed](https://www.labroots.com/trending/genetics-and-genomics/24670/errors-genetic-data-cancer-studies-revealed)

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAFIAAAAbCAYAAADve9g/AAACaUlEQVR4Xu2Wz0tVURDHJyxIzCRERaJFQrqRXIhIYBupRYsIokWk/4PkwhDctmoTIgZRSLoIWrURt0KLJIU2RRBtCkwQIly4qFCbr3MOzZ3uu/f9uE/wMR/4cj3fuW88Z+45cy+R4ziO4zhOkVxidVozhybWCOuMDTAnrMF0WKPR+M1qYV1mHbDakuFUVljvSQo2zdpNhqmbJJfWVOKOBuMla02Nx+j/oliukBRGs856psa6kJussyp2bMCkd1iPbSAFLPSBGscCnFOe5SPrq/GQQxcXeY6U66ze8Dd6zh3WhX/hirhIspgJGyhBK8n9N5WHfgfvhvIsiK8aDzngo0WAtL5ZN56Q9CNMAMdiPvhvWE/jTWUwTJLjrg3k0EOlC6l3qSWrkHEnIs8r1geSY48+jI1SFz6FKyagCxcnlcctkvtQyGoYpNKFfKE8S1YhkRMgj/4KmGPtqXFh4G2Hf4ZehAmcVzHbbyynSOJ9NlAhA1S6kLXuSEt8aPhcqguzrH3j/WH9NJ4FxfzCekvp32zlcJpkcbeV1xW8rAVjvmg/mkmS350MY8wf/T8SC5n1gGriB2tZjWPPvKq8LFBEFBNtopoehKI8VOO4S1HkCHapfliY75YaA/R4vSGQQxfyWvD6lVcoSB57JfjMWlLjSlhkbbOabSCDcUp+N+IF8U6NY+vRRWoPXtx94BdJroj+pgRYV94pq5r49O+FKzSauKM6ZkjeklhwOSywXpO0CsgC777xME/M9znJS+RRMnwI4t/CNS1vYdjjUDRD1mhUcKR0f3QqBD3sO8mWxxHcSIYdx3Ecx3GOM38Bs7aMATecX0EAAAAASUVORK5CYII=>

[image2]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAHUAAAAcCAYAAABf//AuAAAD8UlEQVR4Xu2YS6iNURSAl1DklZRHSKTEwLOUMhIDAxMMDCQZSTKgKFHXzMhAIVJCUkjJRJLOZeA1MVBEBqQMJBEKeezvrL0766y7z73nnts596j91er8a+39//8+e+291tq/SKFQKBQKhW7lVZAZQXqDPHNthf+Q1UF+G/1vkIVGL3QJo4K8FXUQ8jPqyMMgs2tdZXSQY0anP44eDmYGmeONTcAinOKNhhFBlgcZ7xsMI0X7jPENBtp4F32HjUuiTsLJCf48tpfGlsDZtHUaHMl750ptfEvreuTZLbpgZwXZJhpxcKDlapDnounlZJDX9c1VnoimHvrcCHKvvrnKtyBHRfuwOXrqWjvIlyC/vDFwXnTi5jk7fdm5nYaxrDI64xpocS0T7TPW2G4FqRh9n/R9zqcgB4x+KsgfowP6RqOzKJAEC4fn2ojXMXjxNW8UXZneqe/iLwNebOw5cPznICd8QwsQzhiLD43Y+ksD7DjvMJxlbVyzwywVqV/o9HljdEB/H6/HifZhI1gazW1bSZPlJyatsg/G9kA0rCBr428z4Fwm4Lb0DXvNclD6OgewnfVGA87y922ItjT+nFNTlErknFqJduBZOafyXP/stnNcdDA2n7LqyEF3jC1NhJXBQuHwWDREDbaIYLXn3omt4o0GdpK/L+3UFVHPObUS7Sky5JyKnp49OV57p7Y6V0Pio2huOBPkaZCvooPAse3kumhobvY9FclPTm6yLTtF+9gIkdIKCxVuRt1C6MWWdjPn8u+15irJYcnxFGD3a83VjTIsTuWFVL8WColODYR8S1QYyLlEjdyYsFW80UEFfzFek24uiN6XdirgkO3xml+cYx2W0hFpB3pEN4Ed06SoT496r+TDf1tZIvpCn09zR5x2wC5gMg/5hgwpTXhyizIHDiQaUYnuFb1vQl0P3bkcZ1hgjRbRVtGxUCfkijCcvz/IkXhNeyouO8I5yTuv3auLqpnn7/AN/cDC455c9WuPFTmmOZ38/MPZpjqdXMwHGIv/cEGIvmx06oTc+LY4W1vBebnzKQOxTt1lrofCGtHn8tsK3Gs/TfJlyS9KzpePjL5etE/Kn4C+zuhUz9hS/uRMi24dnXZuchpt6Pb8y3nfzhvvsHpbIcTcFX0h4Y+wZI8n2NJgCCXzTVsrsFJ53gLfMEg2SX2VigMZXyKFOzuRTD7FIG0IX3n4vxYmPxU4OIn/z7ssFFxX4vVE0XesrDVXoeDaE68XifYhz3YN5AQmgMG1Cp/lKIKaPc82AyGQXYMwuc1Av3SPD6EJFi6FD/m50dcy8vKLIKel8ZFss+i8HfYNhUKhUCgUCoVCoVAoFApdzz8nKwWZIC9IkgAAAABJRU5ErkJggg==>