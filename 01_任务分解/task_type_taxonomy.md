# Medge-bench 任务类型体系

> 版本：v0.3 | 日期：2026-06-02 | 作者：刘梓杰
>
> 本文档定义了 Medge-bench 评测集的完整任务类型体系，共 32 类任务（13 经典 + 19 新兴），作为构建 SOP 的核心分类依据。基于 paper_list.xlsx 实际论文分布校准。

---

## 一、体系概览

Medge-bench 的任务类型体系在 BiomniBench-DA 的经典生物医学数据分析任务基础上，扩展了前沿分析类型，形成 32 类任务的完整矩阵（基于实际论文分布校准：13 经典 + 19 新兴）。

| 属性 | 经典任务 | 新兴任务 | 合计 |
|------|---------|---------|------|
| 类型数 | 13 | 19 | 32 |
| 已有CNS论文数 | ~50 篇 | ~105 篇 | 155 篇 |
| 目标权重 | 35% | 65% | 100% |

---

## 二、经典任务（17 类）

### 01. 关联分析 (Association Testing)

- **目标权重**：6.0%
- **一句话定义**：探究遗传变异或分子标志物与临床表型之间的统计关联。
- **输入数据格式**：`.vcf`, `.tsv`
- **推荐工具**：PLINK, gwas-assoc
- **常见陷阱**：
  - 未对种群结构分层进行 PCA 协变量校正
  - 多重检验校正（Bonferroni / FDR）遗漏
  - 对罕见变异使用不适用的统计检验

### 02. 突变分析 (Mutation Analysis)

- **目标权重**：5.0%
- **一句话定义**：全基因组/外显子组测序中的变异识别、功能预测与克隆演化推导。
- **输入数据格式**：`.bam`, `.vcf`
- **推荐工具**：MuTect2, VarScan2
- **常见陷阱**：
  - 混淆体细胞突变与生殖系突变
  - 未设置合适的 matched normal 对照
  - 变异注释数据库版本不一致

### 03. 多组学整合 (Multi-Omic Integration)

- **目标权重**：5.0%
- **一句话定义**：在块状组学水平上对转录组、蛋白质组及表观组进行关联整合。
- **输入数据格式**：`.csv`, `.rds`
- **推荐工具**：mixOmics, MOFA+
- **常见陷阱**：
  - 直接对异质尺度的矩阵做水平拼接
  - 忽略不同组学层之间的批次效应
  - 未对缺失模态进行合理的插补或排除

### 04. 通路富集分析 (Pathway Enrichment)

- **目标权重**：4.0%
- **一句话定义**：基于 KEGG/GO 等先验数据库对差异基因集进行统计学功能富集。
- **输入数据格式**：`.txt`, `.gmt`
- **推荐工具**：clusterProfiler, GSEA
- **常见陷阱**：
  - 使用过时的基因注释数据库
  - 混淆 over-representation analysis 与 GSEA 的适用场景
  - 未对基因长度偏倚进行校正

### 05. 差异表达分析 (Differential Expression)

- **目标权重**：4.0%
- **一句话定义**：定量评估不同生物学状态间基因丰度的显著变化。
- **输入数据格式**：`.tsv`, `.csv`
- **推荐工具**：DESeq2, limma
- **常见陷阱**：
  - 对单细胞数据错误使用 bulk RNA-seq 方法
  - 未进行文库大小归一化
  - 在极低计数基因上应用参数检验

### 06. 聚类分析 (Clustering)

- **目标权重**：4.0%
- **一句话定义**：对单细胞或样本在高维空间中进行非监督群落划分。
- **输入数据格式**：`.h5ad`, `.rds`
- **推荐工具**：Seurat, Scanpy
- **常见陷阱**：
  - 聚类分辨率选择缺乏系统验证
  - 高维降维时 PCA 成分数选择不当
  - 忽略 doublet 检测

### 07. 预测模型 (Predictive Modeling)

- **目标权重**：4.0%
- **一句话定义**：利用机器学习训练分类器/回归器预测临床终点或药物敏感性。
- **输入数据格式**：`.csv`, `.h5`
- **推荐工具**：scikit-learn, xgboost
- **常见陷阱**：
  - 训练/测试集存在样本泄露（如同一个患者的不同样本分布两侧）
  - 交叉验证未考虑数据分层
  - 类别不平衡未处理

### 08. 细胞组分去卷积 (Cell-Composition Analysis)

- **目标权重**：4.0%
- **一句话定义**：通过参考单细胞图谱对块状转录组数据进行免疫或间质细胞比例推导。
- **输入数据格式**：`.txt`, `.csv`
- **推荐工具**：CIBERSORTx, MuSiC
- **常见陷阱**：
  - 参考图谱与目标组织的细胞类型覆盖不匹配
  - 未对批量效应进行校正
  - 将去卷积比例视为绝对值而非相对比例

### 09. 生存分析 (Survival Analysis)

- **目标权重**：3.0%
- **一句话定义**：结合时间终点进行 Cox 比例风险模型或 Kaplan-Meier 生存曲线拟合。
- **输入数据格式**：`.tsv`, `.csv`
- **推荐工具**：survival, survminer
- **常见陷阱**：
  - 未检验 Cox 模型的比例风险假设
  - 对删失数据处理不当
  - 最优截断值选择存在数据窥探

### 10. 染色质谱分析 (Chromatin Profiling)

- **目标权重**：3.0%
- **一句话定义**：对 ATAC-seq、ChIP-seq 或 CUT&Tag 数据进行峰图调用与表观调控网络构建。
- **输入数据格式**：`.bam`, `.peaks`
- **推荐工具**：MACS3, ChIPseeker
- **常见陷阱**：
  - 未设置合适的 input/IgG 对照
  - 峰图调用参数（q-value 阈值）选择缺乏依据
  - 忽略黑名单区域过滤

### 11. 特征评分 (Signature Scoring)

- **目标权重**：3.0%
- **一句话定义**：评估特定基因集在特定细胞亚群中的累积活性得分。
- **输入数据格式**：`.h5ad`, `.rds`
- **推荐工具**：UCell, scDRS
- **常见陷阱**：
  - 基因集大小偏倚未校正
  - 未设置合适的背景基因集
  - 对稀疏数据直接使用均值而非稳健统计量

### 12. 纵向时间序列分析 (Longitudinal Analysis)

- **目标权重**：3.0%
- **一句话定义**：对多时间点动态采样的数据进行轨迹推导与分子波动建模。
- **输入数据格式**：`.tsv`, `.rds`
- **推荐工具**：Monocle3, TradeSeq
- **常见陷阱**：
  - 拟时间排序起点选择缺乏生物学依据
  - 未处理采样时间点的非均匀性
  - 将相关性误认为因果性

### 13. 跨队列比较 (Cross-Cohort Comparison)

- **目标权重**：3.0%
- **一句话定义**：验证特定分子标记物在独立外部患者队列中的鲁棒性。
- **输入数据格式**：`.csv`, `.tsv`
- **推荐工具**：Combat-seq, sva
- **常见陷阱**：
  - 批次效应校正过度，消除了真实生物学信号
  - 队列间特征空间不完全重叠时处理不当
  - 未报告独立验证集的效应量置信区间

### 14. 共定位分析 (GWAS–eQTL Colocalization)

- **目标权重**：2.0%
- **一句话定义**：整合全基因组关联分析与表达定量性状位点，识别潜在致病基因。
- **输入数据格式**：`.summary`, `.vcf`
- **推荐工具**：coloc, susieR
- **常见陷阱**：
  - 对 LD 结构差异不敏感
  - 混淆共定位与因果推断
  - 先验概率设置缺乏敏感性分析

### 15. TCR 图谱分析 (T-Cell Receptor Repertoire)

- **目标权重**：2.0%
- **一句话定义**：重构 TCR V(D)J 重排，评估克隆增殖、分化及抗原特异性。
- **输入数据格式**：`.tsv`, `.fastq`
- **推荐工具**：scRepertoire, MiXCR
- **常见陷阱**：
  - 克隆型定义阈值不统一
  - 忽略 TCR 测序深度差异对多样性指数的影响
  - 将 V(D)J 注释错误与真实克隆扩增混淆

### 16. 共表达网络构建 (Co-Expression Network)

- **目标权重**：2.0%
- **一句话定义**：基于 WGCNA 等方法识别基因调控模块及核心枢纽基因。
- **输入数据格式**：`.csv`, `.tsv`
- **推荐工具**：WGCNA, scWGCNA
- **常见陷阱**：
  - soft-thresholding power 选择缺乏无尺度拓扑检验
  - 将共表达关系误读为调控关系
  - 对单细胞稀疏数据直接应用 bulk WGCNA

### 17. 细胞通讯推导 (Cell–Cell Communication)

- **目标权重**：2.0%
- **一句话定义**：利用配体-受体对表达量预测细胞群落间的调控交互信号。
- **输入数据格式**：`.h5ad`, `.rds`
- **推荐工具**：CellChat, CellPhoneDB
- **常见陷阱**：
  - 配体-受体数据库版本不一致
  - 未考虑空间邻近性约束（对 dissociated 数据过度解读）
  - 置换检验次数不足导致假阳性

---

## 三、新兴任务（12 类）

### 18. 空间组学邻域分析 (Spatial Neighborhood Mapping)

- **目标权重**：6.0%
- **一句话定义**：在保留原位组织细胞空间坐标的条件下，对空间域及细胞微环境多细胞邻域相互作用建模。
- **典型分析问题**：利用 Xenium 平台数据，如何通过空间邻近图算法量化肿瘤边缘侵袭区中浸润性免疫细胞与肿瘤细胞的物理边界接触行为，并筛选关键配体-受体对？
- **输入数据格式**：`.h5ad`（含 `obsm['spatial']` 坐标）、`.geojson`（细胞边界多边形）、Space Ranger 格式化路径
- **推荐工具**：Seurat v5, Scanpy, Squidpy, Giotto, SpatialQM, SAW
- **常见陷阱**：
  - 忽略图像对齐的几何漂移
  - 将非单细胞分辨率的 Spot-level 数据（如 Visium）当作 true single-cell 进行邻域富集
  - 计算空间可变基因时未对局部细胞密度进行空间协变量校正
- **代表性论文**：
  - Plummer et al., *Nat. Biotechnol.*, 2025 (DOI: 10.1038/s41587-025-02811-9)
  - SAHA Consortium, *Nat. Methods*, 2025

### 19. 单细胞多组学垂直整合 (Single-Cell Multi-Omics Integration)

- **目标权重**：6.0%
- **一句话定义**：联合解析同一物理单细胞中同时测得的两种以上分子模态，重构转录调控级联。
- **典型分析问题**：如何使用配对的 RNA + ATAC 数据（10X Multiome），应用加权最近邻图算法，揭示干细胞分化时表观重编程与转录激活的动态时间延迟？
- **输入数据格式**：`.h5mu`（MuData）、嵌套多模态计数矩阵的 `.rds`
- **推荐工具**：Seurat v5 WNN, totalVI, MultiVI, MOFA+, SpatialGlue
- **常见陷阱**：
  - 对不同尺度的模态矩阵直接水平拼接，破坏潜在空间联合表示
  - CITE-seq 中 ADTs 非特异性背景噪音未去噪
  - 忽略模态间的时间/批次不一致
- **代表性论文**：
  - Hao et al., *Nat. Biotechnol.*, 2024 (DOI: 10.1038/s41587-024-02381-y)
  - Jin et al., *Nat. Methods*, 2024 (DOI: 10.1038/s41592-024-02175-x)

### 20. 单细胞大模型微调与扰动预测 (Single-Cell Foundation Model)

- **目标权重**：5.0%
- **一句话定义**：基于预训练的数千万级单细胞转录组大模型进行零样本表征提取或监督微调，模拟 *in silico* 基因扰动。
- **典型分析问题**：如何利用 Geneformer 对心肌肥厚队列进行微调，通过 *in silico* 敲除预测能最有效逆转病理表型的关键转录因子？
- **输入数据格式**：rank-value 编码生成的 PyTorch 序列张量 (`.pt`)、`.h5ad`
- **推荐工具**：Geneformer, scGPT, RegFormer, HuggingFace transformers
- **常见陷阱**：
  - 对非参数排序编码的数学推导理解不正确，原始计数值未经语料库归一化便直接输入
  - 长序列填充引发注意力稀释
  - 微调时未冻结底层 transformer 导致灾难性遗忘
- **代表性论文**：
  - Theodoris et al., *Nature*, 2023 (DOI: 10.1038/s41586-023-06139-9)

### 21. CRISPR 筛选与扰动噪声去冗余 (CRISPR Screen / Perturb-Seq)

- **目标权重**：5.0%
- **一句话定义**：从单细胞干扰测序中识别并滤除环境引导 RNA 带来的假阳性关联，确保单个细胞与其精准扰动的一致性。
- **典型分析问题**：在大规模 CROP-seq 筛选中，如何运用混合模型将背景游离 sgRNA 与功能性转导 sgRNA 分离，纠正假阳性干扰对转录调控网络的误判？
- **输入数据格式**：Guide Capture 表达矩阵、Matrix Market `.mtx`
- **推荐工具**：CLEANSER, Cell Ranger (Guide Capture), MAGeCK, SCEPTRE
- **常见陷阱**：
  - 多倍干扰细胞的 sgRNA 分配阈值使用简单硬切分，低表达区间的活性扰动信号大范围流失
  - 未考虑多 sgRNA 协同效应
  - 忽略转导效率的批次差异
- **代表性论文**：
  - Gersbach et al., *Cell Genomics*, 2025 (DOI: 10.1016/j.xgen.2025.100766)

### 22. 药物反应建模与药物基因组学 (Drug-Response Modeling)

- **目标权重**：4.0%
- **一句话定义**：整合基因型、转录表达和化学药物高通量筛选，挖掘多靶点协同药物应答规律并预测患者靶向治疗敏感性。
- **典型分析问题**：如何整合 GWAS 和跨种群大规模生物样本库，揭示 GLP-1 受体激动剂的药效变异并量化连锁遗传学分布？
- **输入数据格式**：`.vcf`、`.tsv`（疗效终点）、`.sdf` / SMILES（化合物结构）
- **推荐工具**：PLINK, BEACON, PAIRWISE, PyTorch
- **常见陷阱**：
  - 忽略种群结构分层，未提取 PCA 协变量导致祖先背景引起假阳性
  - 药物协同评分模型未考虑单药剂量-反应曲线的非线性
  - 训练集与验证集化合物结构泄露
- **代表性论文**：
  - Auton et al., *Nature*, 2026 (DOI: 10.1038/s41586-026-04283-y)
  - German et al., *Nat. Med.*, 2025 (DOI: 10.1038/s41591-025-03482-w)

### 23. 微生物组多组学纵向整合 (Microbiome Multi-Omics)

- **目标权重**：4.0%
- **一句话定义**：跨空间与时间尺度，将微生物群落分类丰度与宿主转录、代谢和表型轨迹进行关联重构。
- **典型分析问题**：在肥胖患者纵向队列中，如何将口腔微生物物种丰度波动与非靶向质谱代谢谱进行网络共表达分析？
- **输入数据格式**：QIIME2 `.qza/.qzb`、BIOM 格式、宿主多模态表型表
- **推荐工具**：QIIME2, MaAsLin2, mixOmics, MetaboAnalyst
- **常见陷阱**：
  - 混淆微生物的相对丰度与绝对丰度，未进行 CLR 变换便直接调用 Pearson 相关
  - 纵向采样时间间隔不均匀未校正
  - 忽略宿主饮食/用药等混杂因素
- **代表性论文**：
  - Zhou et al., *Cell Host & Microbe*, 2024 (DOI: 10.1016/j.chom.2024.02.012)

### 24. 三代长读长元基因组组装 (Long-Read Metagenomics)

- **目标权重**：3.0%
- **一句话定义**：利用 Nanopore 或 PacBio HiFi 长读长测序，实现高质量从头组装及株系级别精准分类。
- **典型分析问题**：如何利用 MADRe 管线，通过宏基因组组装驱动的数据库消减和 EM 概率重分配，从厌氧污泥三代长读长数据中重建未知新株系基因组？
- **输入数据格式**：`.fastq`、`.gfa/.fasta`、`.gff/.gtf`
- **推荐工具**：MADRe, Flye, Unicycler, Medaka, BUSCO, PGAP
- **常见陷阱**：
  - 未选择合适的 Supra-accurate 碱基识别模型，导致大范围 Indels 和密码子框移
  - 组装质量评估仅用 N50 而忽略完整性指标
  - 未进行 contamination 检查
- **代表性论文**：
  - Spindler et al., *GigaScience*, 2025 (DOI: 10.1093/gigascience/giag030)

### 25. 液态活检与循环肿瘤变异追踪 (Liquid Biopsy / cfDNA)

- **目标权重**：3.0%
- **一句话定义**：利用血浆游离核酸构建深度基因重组结构变异和微小残留病灶的高灵敏度检测模型。
- **典型分析问题**：如何通过 WGS 定位患者特异性 SV 断裂点，并在血浆 cfDNA 测序中定量追踪微小结构重排信号？
- **输入数据格式**：`.bam`、`.vcf`、ddPCR 表达强度表
- **推荐工具**：bwa-mem, Delly, Lumpy, DRAGEN
- **常见陷阱**：
  - 混淆克隆性造血（CHIP）相关体细胞突变与肿瘤源性变异
  - 对极低含量 ctDNA 未进行 UMI 去重
  - 忽略片段长度分布特征
- **代表性论文**：
  - Hillman et al., *Nat. Med.*, 2025 (DOI: 10.1038/s41591-025-03120-x)

### 26. 衰老时钟构建 (Epigenomic / Transcriptomic Aging Clocks)

- **目标权重**：3.0%
- **一句话定义**：通过高维 DNA 甲基化或高通量表达，训练非线性回归系统提取定量"生物学年龄"特征。
- **典型分析问题**：如何运用 EWMR 技术在 20,509 个 CpG 位点中构建能精确剥离损伤性变异与保护性自适应反应的第三代衰老时钟？
- **输入数据格式**：`.idat`（甲基化光密度）、临床协变量 `.tsv`
- **推荐工具**：minfi, wateRmelon, DunedinPACE, GrimAge
- **常见陷阱**：
  - 全血样本未进行细胞比例校正（Houseman 估算），细胞丰度变化被误判为表观遗传老化
  - 训练集年龄分布偏倚
  - 未区分因果性衰老信号与代偿性信号
- **代表性论文**：
  - Ying et al., *Nat. Aging*, 2024 (DOI: 10.1038/s43587-023-00557-y)
  - Gladyshev et al., *Nature*, 2026 (DOI: 10.1038/s41586-026-04982-x)

### 27. 代谢组学与表观基因网络互作 (Metabolomics Integration)

- **目标权重**：3.0%
- **一句话定义**：定量整合代谢产物变异与染色质修饰网络，重绘代谢-表观遗传耦联调控蓝图。
- **典型分析问题**：如何量化酸性微环境中乳酸富集与组蛋白乙酰化在胶质瘤免疫逃逸中的协同激活机制？
- **输入数据格式**：`.mzML`（质谱原始文件）、特征峰强度矩阵
- **推荐工具**：MetaboAnalystR, mixOmics, Seurat
- **常见陷阱**：
  - 忽视非目标质谱基质效应导致的批次偏倚，未归一化直接拼接不同批次
  - 代谢物注释置信度层级混淆（Level 1 vs Level 3）
  - 内标归一化策略不一致
- **代表性论文**：
  - Tomuleasa et al., *Seminars in Cancer Biology*, 2025

### 28. 数字病理学与组织特征整合 (Digital Pathology Integration)

- **目标权重**：3.0%
- **一句话定义**：使用图像处理和自监督 AI 提取 H&E 全视野切片形态学特征，与高通量表达及免疫应答联合建模。
- **典型分析问题**：如何在 NSCLC 免疫治疗队列中，整合切片淋巴细胞浸润形态、肿瘤微环境空间排布与突变负荷，预测免疫调节反应？
- **输入数据格式**：`.svs/.ndpi`（超高分辨率全视野图像）
- **推荐工具**：OpenSlide, QuPath, PyTorch-Pathology
- **常见陷阱**：
  - 切块过程中未应用颜色正则与染色归一化，制片差异导致假阳性表征
  - WSI 采样的空间自相关性未纳入统计模型
  - 忽略组织伪影（折叠、气泡、笔迹）
- **代表性论文**：
  - Felip et al., *Lung Cancer*, 2024

### 29. 蛋白质三维结构与突变效应预测 (Protein Structure / Mutation)

- **目标权重**：3.0%
- **一句话定义**：通过几何网络或注意力模型联合解析肿瘤突变引发的蛋白质三维拓扑演化、稳定性变异及配体对接动力学。
- **典型分析问题**：如何通过计算预测乳腺癌 p53 错义突变引发的三维结合口袋微变形，重组致癌突变对 DNA 损伤感应机制的逆转？
- **输入数据格式**：`.pdb`、`.dcd/.xtc`（分子动力学轨迹）
- **推荐工具**：AlphaFold3, ESM3, PyMOL-python, GROMACS
- **常见陷阱**：
  - 未评估预测置信度，直接使用超置信范围的松弛区域，错误估计突变对配体亲和力的作用
  - 分子动力学步长设置不合理导致计算溢出
  - 忽略多构象态的热力学权重
- **代表性论文**：
  - Theodoris et al., *Cancer Discovery*, 2026
  - Ohue et al., *Nat. Biotechnol.*, 2025

### 30. 空间蛋白基因组生物标志物发现 (Spatial Proteogenomic Biomarker Discovery)

- **目标权重**：3.0%
- **一句话定义**：联合空间蛋白与空间转录组数据，建立可解释的治疗反应/耐药 signature。
- **典型分析问题**：在 NSCLC 免疫治疗队列中，如何用空间蛋白和 compartment transcriptomics 构建 immunotherapy response/resistance signatures？
- **输入数据格式**：`OME-TIFF`、per-cell `CSV/Parquet`、`GeoMx DSP tables`、`.h5ad`
- **推荐工具**：QuPath, MCMICRO, scimap, Seurat, LASSO-Cox
- **常见陷阱**：
  - 把空间蛋白 marker 当普通 bulk abundance 处理
  - 在 ROI 层面和 patient 层面混用统计单位
  - 忽略空间蛋白的 compartment-specific 表达模式
- **代表性论文**：
  - *Spatial signatures for predicting immunotherapy outcomes using multi-omics in NSCLC*, Nat Genet 2025, DOI: 10.1038/s41588-025-02351-7
  - *Spatial proteomics identifies JAKi as treatment for a lethal skin disease*, Nature 2024, DOI: 10.1038/s41586-024-08061-0

### 31. 扰动多组学调控推断 (Perturb-Multiome Regulatory Inference)

- **目标权重**：2.0%
- **一句话定义**：将 CRISPR 扰动与 RNA+ATAC 等多模态 readout 联合建模，定位调控网络和因果元件。
- **典型分析问题**：如何通过 perturb-multiome 同时恢复 RNA+ATAC+protein 三个 readout，识别 disease-associated variant 富集的 TF network？
- **输入数据格式**：`fragments.tsv.gz`、`h5mu`、`h5ad`、peak/gene matrices
- **推荐工具**：ArchR, Signac, Muon, scvi-tools, GLUE
- **常见陷阱**：
  - 把 RNA 和 ATAC 当作独立任务做"后拼接"
  - 峰-基因配对过度自由，缺乏生物学约束
  - 把 motif enrichment 误解为因果关系
- **代表性论文**：
  - *Transcription factor networks disproportionately enrich for disease-associated variants through perturb-multiome*, Science 2025

### 32. 长读长异构体与剪接遗传学 (Long-Read Isoform and Splicing Genetics)

- **目标权重**：3.0%
- **一句话定义**：用 PacBio/Nanopore 全长转录本解析 isoform、novel transcript 和 sQTL 机制。
- **典型分析问题**：在人类小胶质细胞中构建 isoform atlas，如何把病种风险位点映射到 specific splice usage？
- **输入数据格式**：`fastq`、`bam`、`pod5/fast5`、`GTF/GFF3`、`SQANTI tables`
- **推荐工具**：minimap2, Iso-Seq, FLAIR, TALON, StringTie2, SQANTI3, bambu
- **常见陷阱**：
  - 用 gene-level count 代替 isoform-level inference
  - 忽略 read-length/coverage 偏倚
  - novel isoform 质量控制不足
- **代表性论文**：
  - *Long-read RNA sequencing atlas of human microglia isoforms elucidates disease-associated genetic regulation of splicing*, Nat Genet 2025, DOI: 10.1038/s41588-025-02099-0
  - *Long-read sequencing for 29 immune cell subsets reveals isoform diversity*, Nat Commun 2024, DOI: 10.1038/s41467-024-48615-4

### 33. 同步长读长多组学诊断 (Synchronized Long-Read Multi-Ome Diagnosis)

- **目标权重**：2.0%
- **一句话定义**：在同一次长读长测序中联立 genome/methylome/chromatin/transcriptome，解析复杂致病机制。
- **典型分析问题**：如何利用 synchronized long-read 解析平衡易位导致的 fusion transcript、enhancer adoption 与异常 X inactivation？
- **输入数据格式**：long-read `bam/fastq`、methylation calls、accessibility tracks、full-length transcript tables
- **推荐工具**：minimap2, phasing tools, methylation callers, Fiber-seq/FIRE
- **常见陷阱**：
  - 只看 structural variant 本身，不做 allele-specific 和跨组学验证
  - 把机制解释停留在"看到断点"，缺乏功能验证
  - 忽略 phased haplotype 的重要性
- **代表性论文**：
  - *Synchronized long-read genome, methylome, epigenome and transcriptome profiling resolve a Mendelian condition*, Nat Genet 2025, DOI: 10.1038/s41588-024-02067-0

---

## 四、分布权重汇总

| 编号 | 任务类型 | 英文 | 属性 | 目标权重 |
|------|---------|------|------|---------|
| 01 | 关联分析 | Association Testing | 经典 | 6.0% |
| 02 | 突变分析 | Mutation Analysis | 经典 | 5.0% |
| 03 | 多组学整合 | Multi-Omic Integration | 经典 | 5.0% |
| 04 | 通路富集 | Pathway Enrichment | 经典 | 4.0% |
| 05 | 差异表达 | Differential Expression | 经典 | 4.0% |
| 06 | 聚类分析 | Clustering | 经典 | 4.0% |
| 07 | 预测模型 | Predictive Modeling | 经典 | 4.0% |
| 08 | 细胞组分去卷积 | Cell-Composition Analysis | 经典 | 4.0% |
| 09 | 生存分析 | Survival Analysis | 经典 | 3.0% |
| 10 | 染色质谱分析 | Chromatin Profiling | 经典 | 3.0% |
| 11 | 特征评分 | Signature Scoring | 经典 | 3.0% |
| 12 | 纵向时序分析 | Longitudinal Analysis | 经典 | 3.0% |
| 13 | 跨队列比较 | Cross-Cohort Comparison | 经典 | 3.0% |
| 14 | 共定位分析 | GWAS–eQTL Colocalization | 经典 | 2.0% |
| 15 | TCR 图谱 | TCR Repertoire | 经典 | 2.0% |
| 16 | 共表达网络 | Co-Expression Network | 经典 | 2.0% |
| 17 | 细胞通讯 | Cell–Cell Communication | 经典 | 2.0% |
| 18 | 空间组学邻域 | Spatial Neighborhood Mapping | 新兴 | 6.0% |
| 19 | 单细胞多组学 | Single-Cell Multi-Omics | 新兴 | 6.0% |
| 20 | 单细胞大模型 | Single-Cell Foundation Model | 新兴 | 5.0% |
| 21 | CRISPR 筛选 | CRISPR Screen / Perturb-Seq | 新兴 | 5.0% |
| 22 | 药物反应建模 | Drug-Response Modeling | 新兴 | 4.0% |
| 23 | 微生物多组学 | Microbiome Multi-Omics | 新兴 | 4.0% |
| 24 | 元基因组组装 | Long-Read Metagenomics | 新兴 | 3.0% |
| 25 | 液态活检 | Liquid Biopsy / cfDNA | 新兴 | 3.0% |
| 26 | 衰老时钟 | Epigenomic Aging Clocks | 新兴 | 3.0% |
| 27 | 代谢表观互作 | Metabolomics Integration | 新兴 | 3.0% |
| 28 | 数字病理整合 | Digital Pathology Integration | 新兴 | 3.0% |
| 29 | 结构与突变效应 | Protein Structure / Mutation | 新兴 | 3.0% |
| 30 | 空间蛋白基因组标志物 | Spatial Proteogenomic Biomarker | 新兴 | 3.0% |
| 31 | 扰动多组学调控推断 | Perturb-Multiome Regulatory Inference | 新兴 | 2.0% |
| 32 | 长读长异构体与剪接遗传学 | Long-Read Isoform and Splicing Genetics | 新兴 | 3.0% |
| 33 | 同步长读长多组学诊断 | Synchronized Long-Read Multi-Ome Diagnosis | 新兴 | 2.0% |

---

## 五、待确认事项

| # | 事项 | 状态 |
|---|------|------|
| 1 | 任务权重是否需要与 leader 对齐确认 | 待定 |
| 2 | 33 类是否需要裁剪（部分新兴类型文献稀缺） | 待定 |
| 3 | BiomniBench 已用论文的去重范围 | 待核实 |
| 4 | PubPeer 负样本的伦理审查要求 | 待定 |
| 5 | 新增 4 类（#30-33）是否需要调整权重分配 | 待定 |
