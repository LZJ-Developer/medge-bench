# Medge-bench 扩展调研报告

## 执行摘要

这轮调研的结论很明确：如果 Medge-bench 只是把 BiomniBench-DA 的 17 类任务向“更多模态”平移，那么它仍然会低估 2024–2026 年高影响力生物医学论文里最值得评测的能力边界。真正新增的，不只是数据类型，而是**分析对象**与**推断单位**的改变：从“基因/细胞/队列”扩展到“空间生态位”“病理图像 patch 的隐式分子表征”“全长 isoform”“cfDNA 片段组学/甲基化组学信号”“扰动后的细胞状态转移”“宿主–微生物共定位结构”“生物年龄时钟”等。这个转变在 Nature、Nature Medicine、Nature Methods、Nature Genetics、Nature Immunology、Nature Biotechnology、Nature Neuroscience、Nature Cancer 以及 Cell/Cell 家族近年的论文中已经非常清晰。citeturn16view2turn38view1turn38view2turn33view2turn13view3turn24view0turn23view3

从评测设计角度看，这些新增任务之所以重要，不在于“看起来新”，而在于它们系统性暴露了 LLM Agent 的典型薄弱点：空间坐标与分子矩阵的对齐、分层 batch/section 泄漏、spot/patch/细胞分辨率错配、长读长 isoform 与 gene-level count 混用、cfDNA 肿瘤知情与肿瘤无关设定混淆、受控访问人群数据与公开 summary statistics 的边界、以及 ex vivo drug response 中 AUC/IC50 的误读。换句话说，这些任务天然适合做“可复现、可评测、可设计陷阱”的 agent benchmark。citeturn37view2turn33view0turn14view2turn14view4turn20view5turn24view4turn31view2

基于可核验的官方期刊页与官方数据仓储信息，本批次交付 **20 篇高置信度 CNS/高影响力子刊正样本候选论文**。它们大多有公开代码，并且公开底层数据、处理后矩阵、交互式浏览器或受控访问的人类原始数据；少数人类临床论文虽然原始序列受 EGA/JGA/按申请访问约束，但统计代码与关键结果表公开，仍然适合作为 benchmark 候选。citeturn13view4turn24view4turn31view0turn31view2turn14view2turn14view6

按本报告可核验的基线累计，当前进度为 **20/175**。本轮按用户要求**暂不处理 PubPeer 负样本**，也**不做与 BiomniBench-DA 源论文的重叠排除**。

## BiomniBench-DA 基线与 Medge-bench 的扩展原则

按用户提供信息，BiomniBench-DA 已覆盖的 17 类任务为：Association testing、Mutation analysis、Multi-omic integration、Pathway enrichment、Differential expression、Clustering、Predictive modeling、Cell-composition analysis、Survival analysis、Chromatin profiling、Signature scoring、Longitudinal analysis、Cross-cohort comparison、GWAS–eQTL colocalization、T-cell receptor repertoire analysis、Co-expression network construction、Cell–cell communication inference。

但从第一性原理看，这 17 类大多仍然围绕三种基本对象展开：**表达矩阵、变异表、细胞/样本人群统计关系**。而 2024–2026 年的新范式，已经把评测对象推向了另外五个维度：

1. **空间结构成为一等公民**：不只是“哪个基因上调”，而是“哪个细胞群在什么空间邻域、以什么组织拓扑共同出现”。citeturn16view2turn37view1turn37view2  
2. **图像不再只是可视化，而是可预测分子状态的输入**：病理图像与空间转录组/蛋白组之间的双向映射，要求 agent 同时理解 CV 与 omics。citeturn38view1turn38view2  
3. **转录本层而非基因层成为分析单位**：长读长测序让 isoform switch、TSS/polyA 差异、读穿转录本进入主舞台。citeturn33view0turn33view2turn33view4  
4. **液体活检信号从“找突变”升级为多信号融合**：甲基化、片段长度、末端 motif、核小体 footprint、肿瘤知情 panel 共同决定任务形态。citeturn14view0turn14view2turn14view6  
5. **“反应”取代“相关”**：Perturb-seq、功能 precision oncology、药敏筛选等任务要求 agent 处理干预、动态变化与决策优先级，而不是只做静态关联。citeturn38view3turn20view5turn20view3

下面这张图可以把 Medge-bench 扩展的核心方向压缩成一个结构图：

```mermaid
flowchart TD
    A[Legacy biomarker-style tasks] --> B[Space-aware tasks]
    A --> C[Isoform-aware tasks]
    A --> D[Liquid-biopsy multimodal tasks]
    A --> E[Perturbation/response tasks]
    A --> F[Image-omics alignment tasks]
    A --> G[Host-microbe integration tasks]
    A --> H[Aging-clock tasks]

    B --> B1[Spatial niche inference]
    B --> B2[Spatial host-microbiome mapping]

    C --> C1[Long-read isoform discovery]

    D --> D1[cfDNA methylome/fragmentome/MRD]

    E --> E1[Perturb-seq / CRISPR state mapping]
    E --> E2[Drug-response profiling]

    F --> F1[Histopathology to molecular prediction]

    G --> G1[Microbiome-metabolome integration]

    H --> H1[Biological age acceleration]
```

## 新增任务类型体系

### BiomniBench-DA 未充分覆盖的新任务类型

下表给出建议纳入 Medge-bench 的 **11 类新增任务类型**。为了保证可执行性，下表把“任务名、定义、真实论文例子、典型问题、常用格式、常用工具、常见陷阱、代表论文”合并在一个结构里。这里的重点不是把模态机械拆细，而是把**agent 必须学会操作的分析原语**抽出来。

| Task Type | 一句话定义 | 真实论文例子 | 典型分析问题 | 常用数据格式 | 常用工具/包 | Agent 常见陷阱 | 代表论文 |
|---|---|---|---|---|---|---|---|
| **Spatial niche detection and tissue architecture inference** | 从 spatial transcriptomics / imaging-based omics 中识别重复出现的空间生态位、邻域或组织架构单元，并把它们与疾病分层或进展联系起来。 | PF 研究用图像型 ST 对 35 个肺样本、160 万细胞进行建模，并沿肺泡重塑严重度对空间 airspace 进行分段排序。citeturn37view1 | 哪些空间 niche 与免疫排斥、纤维化进展、预后不良相关？ | h5ad、zarr、MTX、Visium 输出、OME-TIFF、坐标 CSV | Scanpy、Squidpy、Giotto、Seurat、Space Ranger | 把 cell-composition 当成 niche；忽略 spot 分辨率；把相邻切片泄漏当成泛化；只做 marker enrichment 不做空间统计 | Vannan et al., *Nat Genet* 2025, **10.1038/s41588-025-02080-x**；Zhang et al., *Nature* 2026, **10.1038/s41586-026-10452-4**。citeturn37view1turn16view2 |
| **Histopathology–omics representation learning and virtual biomarker inference** | 把 H&E/WSI 图像与空间转录组或蛋白组对齐，学习可从图像预测的分子表征或虚拟 biomarker。 | OmiCLIP 用 H&E patch 与 Visium 数据训练 visual–omics foundation model；HEX 用 H&E 生成“虚拟空间蛋白组”并提升 NSCLC 预后/疗效预测。citeturn38view2turn38view1 | 能否从病理图像恢复关键分子程序、免疫表型或预后信息？ | .svs/.tiff/.ome.tiff、patch embeddings、h5ad、AnnData、坐标矩阵 | PyTorch、MONAI、timm、Scanpy、OpenSlide、QuPath | patch–spot 配准错误；染色批次漂移；按 patch 切分而不是按患者切分导致泄漏；把形态伪影当成 biology | Chen et al., *Nat Methods* 2025, **10.1038/s41592-025-02707-1**；Li et al., *Nat Med* 2026, **10.1038/s41591-025-04060-4**。citeturn38view2turn38view1 |
| **Perturbational single-cell or spatial CRISPR response mapping** | 在单细胞或空间尺度上，把 CRISPR 扰动与细胞状态改变、免疫调控回路或治疗敏化联系起来。 | 卵巢癌研究把空间转录组、Perturb-seq 和遗传调控结合起来，定位免疫逃逸 malignant state 及其可药物化调控因子。citeturn37view2turn38view3 | 哪些基因扰动会把肿瘤细胞从免疫排斥状态推向可被 T/NK 清除的状态？ | FASTQ、guide-assignment 表、h5ad、MuData、barcode/UMI 矩阵 | Cell Ranger、MAGeCK、Scanpy、Seurat、Muon | guide multiplet/empty droplet 处理不当；负对照设定错误；把 perturbation 混合态粗暴平均；忽略 cell-state-specific effect | Yeh et al., *Nat Immunol* 2024, **10.1038/s41590-024-01943-5**。citeturn37view2turn38view3turn38view4 |
| **Single-cell multi-layer atlas integration** | 把 scRNA、scATAC、蛋白组、VDJ、基因型、甚至 metagenomics 等多层数据统一到 cell state 上解释调控机制。 | OASIS 把 scRNA、宿主基因型、血浆蛋白和肠道 metagenomics 联到单细胞免疫图谱；Nature 2025 免疫衰老图谱把 scRNA、proteomics 与流式结合。citeturn30view1turn31view2turn30view0turn31view0 | 哪些 cell state 承载动态 eQTL、年龄相关重编程、疫苗应答差异？ | h5ad、h5mu、fragment.tsv.gz、VCF、ADT/HTO 矩阵、VDJ 表 | Seurat WNN、Signac、ArchR、Muon、Harmony、scVI/multiVI | over-correction 抹平真实生物差异；单纯 pseudobulk 代替 cell state 分析；错误 label transfer；把 donor effect 当 biology | Gong et al., *Nature* 2025, **10.1038/s41586-025-09686-5**；Edahiro et al., *Nat Genet* 2025, **10.1038/s41588-025-02266-3**。citeturn30view0turn31view0turn30view1turn31view2 |
| **Long-read isoform discovery and isoform-switch analysis** | 用 PacBio / Nanopore 全长读长解析转录本结构，检测疾病相关 isoform、TSS/polyA 使用或 isoform switch。 | 长读长前额叶研究把 deep long-read RNA-seq 与 proteomics 结合，找到了 medically relevant isoform diversity；脑组织 sc long-read 研究系统比较脑区、细胞类型和发育阶段 isoform。citeturn33view2turn32view0turn33view0 | 哪些疾病机制在 gene-level count 中被隐藏，但在 isoform-level 明显？ | FASTQ、BAM、GTF/GFF、FLAIR/TALON/bambu 输出、h5ad | minimap2、FLAIR、TALON、bambu、SQANTI3、IsoQuant | 把 isoform count 当 gene count；过度 collapsing 新转录本；忽略 secondary alignment/MAPQ；只比较 gene DE 不比较 isoform switch | Joglekar et al., *Nat Neurosci* 2024, **10.1038/s41593-024-01616-4**；Aguzzoli Heberle et al., *Nat Biotechnol* 2025, **10.1038/s41587-024-02245-9**。citeturn33view0turn33view2 |
| **cfDNA multimodal signal extraction and MRD detection** | 从 cfDNA/ctDNA 中联合抽取突变、甲基化、fragment length、end motif、nucleosome footprint 等信号做检测、分型或 MRD。 | Nature Cancer 2026 构建了 1,294 例 cfDNA methylome+fragmentome 资源；Nature Medicine 2025/2024 分别把超灵敏 ctDNA 用于肺腺癌分层和 CRC MRD。citeturn13view3turn14view6turn13view1turn13view2 | plasma 信号能否在影像学前发现复发、给出 tissue-of-origin 或分层高风险患者？ | FASTQ、BAM、BED、VCF/MAF、methylation matrix、fragment tables | Bismark、fgbio、ichorCNA、Picard、R survival、XGBoost | 混淆肿瘤知情与肿瘤无关设定；忽略 CHIP；片段特征与深度/批次耦合；基线风险与 PPV 误读 | Baca et al., *Nat Med* 2023, **10.1038/s41591-023-02605-z**；Black et al., *Nat Med* 2025, **10.1038/s41591-024-03216-y**；Zeng et al., *Nat Cancer* 2026, **10.1038/s43018-026-01116-3**。citeturn13view0turn13view1turn13view3 |
| **Functional precision oncology and drug-response profiling** | 把 ex vivo / organoid / patient-derived response 与分子数据结合，做疗法优先级排序或药敏机制解释。 | 胶母瘤研究用患者样本高通量药筛、scRNA 和多组学验证神经活性药物；多发性骨髓瘤研究把药敏异质性、蛋白组与临床轨迹联结。citeturn19view3turn20view5turn19view2turn20view3 | 哪个药或组合对目标恶性细胞最有效，且其分子解释是什么？ | dose-response table、成像特征、bulk/scRNA、proteomics matrix、突变表 | CellProfiler、limma、DESeq2、sklearn、xgboost | 直接比较不同剂量网格上的 IC50/AUC；把一般毒性当选择性杀伤；忽略 assay time/培养条件差异 | Lee et al., *Nat Med* 2024, **10.1038/s41591-024-03224-y**；Kropivsek et al., *Nat Cancer* 2023, **10.1038/s43018-023-00544-9**；Acanda De La Rocha et al., *Nat Med* 2024, **10.1038/s41591-024-02848-4**。citeturn20view7turn20view2turn19view0 |
| **Microbiome multi-omics integration** | 联合 metagenomics / metabolomics / 临床表型，解释宿主–微生物功能轴。 | Nature Medicine 2025 把 impaired glucose control 与 microbiome–metabolome dynamics 对接；Nature 2025 把大规模 metagenomics、饮食和 cardiometabolic markers 联合建模。citeturn23view0turn24view0turn23view2turn24view2 | 哪些微生物—代谢物链路最可能中介疾病风险或干预反应？ | FASTQ、species/pathway abundance 表、mzML/feature table、临床 metadata | MetaPhlAn、HUMAnN、QIIME2、MaAsLin2、mixOmics、Songbird | 忽略 compositionality；不校正药物/饮食/肥胖等混杂；把关联硬解释为因果 | Wu et al., *Nat Med* 2025, **10.1038/s41591-025-03642-6**；Asnicar et al., *Nature* 2025, **10.1038/s41586-025-09854-7**。citeturn23view0turn23view2 |
| **Spatial host–microbiome co-mapping** | 在组织空间中同时定位宿主转录/蛋白状态与微生物分布，研究共定位微环境。 | SHM-seq 在小鼠肠道同时捕获组织形态、宿主 RNA 和 16S；MicroCart 联合空间 proteomics、transcriptomics、glycomics。citeturn23view3turn24view4turn23view4turn24view6 | 哪些细菌生态位与上皮损伤、免疫重塑或炎症区域共现？ | spatial barcodes、FASTQ、16S abundance、OME-TIFF/FISH image、h5ad | Space Ranger、Scanpy、Squidpy、FISH/segmentation 工具、16S pipeline | 宿主与细菌信号串扰；空间坐标漂移；微生物稀疏计数过拟合 | Lötstedt et al., *Nat Biotechnol* 2024, **10.1038/s41587-023-01988-1**；Zhu et al., *Nat Commun* 2025, **10.1038/s41467-025-56237-7**。citeturn23view3turn23view4 |
| **Aging clock and biological age acceleration modeling** | 从甲基化组、蛋白组、代谢组或多模态特征估计 biological age，并检验 age acceleration 与干预/结局的关系。 | Nature Aging 2026 用纵向 epigenetic clock 变化预测死亡；Nature Aging 2025 用 blood-based epigenetic clock 预测 intrinsic capacity/mortality。citeturn26search0turn26search12 | 哪些干预真的减缓生物年龄，而不是仅仅改变相关标志物？ | DNAm beta matrix、proteomics/metabolomics table、longitudinal metadata | minfi、glmnet、elastic net、survival、xgboost | 不校正 chronological age；把时钟分数当因果；重复样本泄漏；跨平台 clock 不可直接比较 | Kuo et al., *Nat Aging* 2026, **10.1038/s43587-026-01066-6**；Fuentealba et al., *Nat Aging* 2025, **10.1038/s43587-025-00883-5**。citeturn26search0turn26search12 |
| **Structure-guided variant effect and function interpretation** | 把蛋白结构预测/蛋白语言模型与实验或人群变异数据结合，做功能损伤或致病性优先级排序。 | Nature Genetics 2025 训练 proteome-wide model 对人类变异效应做严重度排序。citeturn9search27 | 哪些 missense/rare variant 在结构上和功能上最可能有害？ | FASTA、PDB/mmCIF、VCF/TSV、embedding matrix | AlphaFold/ColabFold、ESM、FoldX/Rosetta、VEP | 把 pLDDT 误当功能分数；将结构不确定性与致病性混淆；忽略实验 context | Orenbuch et al., *Nat Genet* 2025, **10.1038/s41588-025-02400-1**。citeturn9search27 |

### Medge-bench 任务类型汇总表

建议 Medge-bench 采用 **17 个 BiomniBench-DA 既有类型 + 11 个新增类型 = 28 个任务类型** 的结构。后续如果需要进一步细化，可以把“Perturbational single-cell/spatial CRISPR response mapping”再拆成“Perturb-seq 状态映射”和“基因工程/细胞治疗筛选”两个二级子类；把“cfDNA multimodal signal extraction”再拆成“早筛/分型”和“MRD/治疗监测”两个二级子类。

| 来源 | 任务类型 |
|---|---|
| BiomniBench-DA 已有 | Association testing; Mutation analysis; Multi-omic integration; Pathway enrichment; Differential expression; Clustering; Predictive modeling; Cell-composition analysis; Survival analysis; Chromatin profiling; Signature scoring; Longitudinal analysis; Cross-cohort comparison; GWAS–eQTL colocalization; T-cell receptor repertoire analysis; Co-expression network construction; Cell–cell communication inference |
| Medge-bench 新增 | Spatial niche detection and tissue architecture inference; Histopathology–omics representation learning and virtual biomarker inference; Perturbational single-cell/spatial CRISPR response mapping; Single-cell multi-layer atlas integration; Long-read isoform discovery and isoform-switch analysis; cfDNA multimodal signal extraction and MRD detection; Functional precision oncology and drug-response profiling; Microbiome multi-omics integration; Spatial host–microbiome co-mapping; Aging clock and biological age acceleration modeling; Structure-guided variant effect and function interpretation |

## 本批高置信候选论文清单

本批交付 **20 篇** 高置信度候选论文，按新增任务类型分组，并在组内按年份倒序排列。筛选逻辑是：优先保留**官方期刊页能明确看到数据/代码可得性**，且研究问题可以抽象成独立 benchmark task 的论文。对少数人类临床论文，如果原始测序受 EGA/JGA/请求访问限制，但统计代码、处理后结果或关键表格公开，则标为 **Partial**，而非强行标 “Yes”。

按本报告可核验的基线累计，当前为 **20/175**。

**空间生态位与组织结构推断**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Non-invasive profiling of the tumour microenvironment with spatial ecotypes citeturn16view2turn13view4 | 10.1038/s41586-026-10452-4 | Nature | 2026 | Spatial niche detection and tissue architecture inference | Oncology | GEO **GSE320042**；预处理归一化数据 DOI 数据集 | Partial | Hard | Yes | 论文把空间生态位从组织切片迁移到液体活检，是极适合 Medge-bench 设计“空间推断→跨模态验证→生存分析”链式任务的样本。citeturn13view4 |

**病理图像与组学表征学习**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| AI-enabled virtual spatial proteomics from histopathology for interpretable biomarker discovery in lung cancer citeturn38view1turn4view0turn4view1 | 10.1038/s41591-025-04060-4 | Nature Medicine | 2026 | Histopathology–omics representation learning and virtual biomarker inference | Oncology | 文章 Data/Code availability 指向公开仓库；本轮抓取到仓库存在，但未完整解析 accession | Yes | Hard | Yes | 适合构造“H&E→虚拟蛋白组→预后/ICI 反应”多步任务，也容易设计患者级泄漏、染色 batch 与 proxy target 陷阱。citeturn38view1turn4view0turn4view1 |
| A visual–omics foundation model to bridge histopathology with spatial transcriptomics citeturn38view2turn4view2turn4view3 | 10.1038/s41592-025-02707-1 | Nature Methods | 2025 | Histopathology–omics representation learning and virtual biomarker inference | General biology | 文章 Data/Code availability 指向公开仓库；本轮抓取到仓库存在，但未完整解析 accession | Yes | Hard | Yes | 尽管偏方法论文，但真实 Visium/H&E 数据充分，能直接转化为 patch-spot 对齐、跨病人泛化与分子预测 benchmark。citeturn38view2turn4view2turn4view3 |

**空间宿主–微生物共定位**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| A multi-omics spatial framework for host-microbiome dissection within the intestinal tissue microenvironment citeturn23view4turn24view6turn24view7 | 10.1038/s41467-025-56237-7 | Nature Communications | 2025 | Spatial host–microbiome co-mapping | General biology | Zenodo **14345113**；analysis code GitHub | Yes | Hard | Yes | 同时涉及空间 proteomics、transcriptomics、glycomics 与 microbiome，适合构造跨模态坐标配准与局部炎症微环境解释任务。citeturn24view6turn24view7 |
| Spatial host–microbiome sequencing reveals niches in the mouse gut citeturn23view3turn24view4turn24view5 | 10.1038/s41587-023-01988-1 | Nature Biotechnology | 2024 | Spatial host–microbiome co-mapping | General biology | SRA **PRJNA999495**；Single Cell Portal **SCP2375**；GitHub | Yes | Hard | Yes | 它把组织形态、宿主转录与 16S 空间信号绑在同一坐标系，非常适合测试 agent 是否会把宿主与微生物信号串扰。citeturn24view4turn24view5 |

**单细胞多层图谱整合**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Multi-omic profiling reveals age-related immune dynamics in healthy adults citeturn30view0turn31view0turn31view1 | 10.1038/s41586-025-09686-5 | Nature | 2025 | Single-cell multi-layer atlas integration | Immunology | GEO **GSE271896**, **GSE275067**；dbGaP **phs003841.v1.p1**；GitHub/Zenodo | Partial | Hard | Yes | 数据层级清晰、代码公开，适合设计“长纵向+大规模单细胞+proteomics/流式整合”的复杂任务。citeturn31view0turn31view1 |
| Deciphering state-dependent immune features from multi-layer omics data at single-cell resolution citeturn30view1turn31view2turn31view3 | 10.1038/s41588-025-02266-3 | Nature Genetics | 2025 | Single-cell multi-layer atlas integration | Immunology | JGA **JGAS000783 / JGAD000925**；EGA **EGAS00001008016**；NBDC **hum0197**；GitHub/Zenodo | Partial | Hard | Yes | OASIS 结合 scRNA、基因型、蛋白组、metagenomics 与动态 eQTL，是极佳的“多层数据正确对接”压力测试样本。citeturn31view2turn31view3 |

**长读长 isoform 分析**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Mapping medically relevant RNA isoform diversity in the aged human frontal cortex with deep long-read RNA-seq citeturn32view1turn33view2turn33view3 | 10.1038/s41587-024-02245-9 | Nature Biotechnology | 2025 | Long-read isoform discovery and isoform-switch analysis | Neuroscience | Synapse **syn52047893**；SRA **SRP456327**；Zenodo；GitHub | Yes | Hard | Yes | 长读长 + proteomics 验证让它天然适合设计“isoform-level 与 protein-level 一致性”任务。citeturn33view2turn33view3 |
| Single-cell long-read sequencing-based mapping reveals specialized splicing patterns in developing and adult mouse and human brain citeturn32view0turn33view0turn33view1 | 10.1038/s41593-024-01616-4 | Nature Neuroscience | 2024 | Long-read isoform discovery and isoform-switch analysis | Neuroscience | Knowledge Brain Map；NEMO archive **dat-717krsa**；GitHub | Yes | Hard | Yes | 这是把脑区、细胞亚型、发育阶段三条轴同时拉进 isoform 分析的代表性样本，特别适合构造多轴比较题。citeturn33view0turn33view1 |
| Long-read sequencing for 29 immune cell subsets reveals disease-linked isoforms citeturn32view2turn33view4turn33view5 | 10.1038/s41467-024-48615-4 | Nature Communications | 2024 | Long-read isoform discovery and isoform-switch analysis | Immunology | DDBJ **DRA016285**；ProteomeXchange **PXD040962**；GitHub | Yes | Hard | Yes | 该文把 isoform annotation、cell-type specificity 和 disease-linked switch 连在一起，适合设计“基因层结论错误而 isoform 层正确”的陷阱。citeturn33view4turn33view5 |

**cfDNA 多信号融合与 MRD**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| A pan-cancer compendium of 1,294 plasma cell-free DNA methylomes and fragmentomes enabling multicancer detection citeturn13view3turn14view6turn14view7 | 10.1038/s43018-026-01116-3 | Nature Cancer | 2026 | cfDNA multimodal signal extraction and MRD detection | Oncology | 多个 EGA/EGAD 队列；部分 cohort 需申请访问；GitHub | Partial | Hard | Yes | 这是非常适合做标准化 benchmark pool 的大型资源论文，能拆出 detection、classification、feature fusion 三类任务。citeturn14view6turn14view7 |
| Ultrasensitive ctDNA detection for preoperative disease stratification in early-stage lung adenocarcinoma citeturn13view1turn14view2turn14view3 | 10.1038/s41591-024-03216-y | Nature Medicine | 2025 | cfDNA multimodal signal extraction and MRD detection | Oncology | Zenodo 处理结果；EGA **EGAS00001006494**；代码 Zenodo | Partial | Hard | Yes | 典型的“肿瘤知情 ctDNA + 生存分层”任务，尤其适合设计 limit-of-detection 和 cohort censorship 相关陷阱。citeturn14view2turn14view3 |
| ctDNA-based molecular residual disease and survival in resectable colorectal cancer citeturn13view2turn14view4turn14view5 | 10.1038/s41591-024-03254-6 | Nature Medicine | 2024 | cfDNA multimodal signal extraction and MRD detection | Oncology | 文内/补充表公开去标识化结果；更多临床数据按请求；GitHub | Partial | Hard | Yes | 很适合设计“MRD 阳性、ctDNA clearance、DFS/OS 预测”的可评测任务，并且代码公开。citeturn14view4turn14view5 |
| Liquid biopsy epigenomic profiling for cancer subtyping citeturn13view0turn14view0turn14view1 | 10.1038/s41591-023-02605-z | Nature Medicine | 2023 | cfDNA multimodal signal extraction and MRD detection | Oncology | GEO **GSE243474**；GitHub；原始序列按 DUA 请求 | Partial | Hard | Yes | 这篇论文把 cfDNA 从“变异检测”推进到“癌种亚型表征”，非常适合设计 subtype inference 任务。citeturn14view0turn14view1 |

**功能性精准肿瘤学与药物反应**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| High-throughput identification of repurposable neuroactive drugs with potent anti-glioblastoma activity citeturn19view3turn20view5turn20view6turn20view7 | 10.1038/s41591-024-03224-y | Nature Medicine | 2024 | Functional precision oncology and drug-response profiling | Oncology | GEO **GSE214965**, **GSE214966**, **GSE214967**, **GSE214968**；GitHub | Yes | Hard | Yes | 这是一套“药筛→scRNA→转录因子网络→体内验证”的标准多步流程，天然适合 benchmark。citeturn20view5turn20view6turn20view7 |
| Feasibility of functional precision medicine for guiding treatment of relapsed or refractory pediatric cancers citeturn19view0turn20view0turn20view1 | 10.1038/s41591-024-02848-4 | Nature Medicine | 2024 | Functional precision oncology and drug-response profiling | Oncology | 论文与补充表；无自定义代码 | Partial | Medium | Yes | 原始多组学公开程度不如资源型论文，但它非常适合作为“功能药敏+临床可行动时间窗”任务原型。citeturn20view0turn20view1 |
| Ex vivo drug response heterogeneity reveals personalized therapeutic strategies for patients with multiple myeloma citeturn20view2turn20view3turn20view4 | 10.1038/s43018-023-00544-9 | Nature Cancer | 2023 | Functional precision oncology and drug-response profiling | Oncology | **myelomics.com**；MassIVE **MSV000088992** | Yes | Medium | Yes | 数据门户 + 质谱原始文件都在，且任务可被自然拆成“药敏排序、亚克隆差异、蛋白组解释”三段。citeturn20view3turn20view4 |

**扰动型单细胞与空间 CRISPR**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Mapping spatial organization and genetic cell-state regulators to target immune evasion in ovarian cancer citeturn37view2turn38view3turn38view4 | 10.1038/s41590-024-01943-5 | Nature Immunology | 2024 | Perturbational single-cell/spatial CRISPR response mapping | Oncology | Zenodo **10.5281/zenodo.12613839**；Single Cell Portal **SCP2640/SCP2641/SCP2650/SCP2644/SCP2646/SCP2707**；GitHub | Yes | Hard | Yes | 空间图谱与 Perturb-seq 强耦合，非常适合做“发现恶性状态→验证扰动→推断免疫效应”的复杂任务。citeturn38view3turn38view4 |

**微生物组多组学整合**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Gut micro-organisms associated with health, nutrition and dietary interventions citeturn23view2turn24view2turn24view3 | 10.1038/s41586-025-09854-7 | Nature | 2025 | Microbiome multi-omics integration | Metabolic/Endocrine | ENA **PRJEB75460 / PRJEB75462 / PRJEB75463 / PRJEB75464**；GitHub/Zenodo | Yes | Medium | No | 它是大样本 metagenomics + diet + cardiometabolic marker 的范例，适合做“人群关联/可解释建模”类任务，但陷阱性略弱于空间/液体活检任务。citeturn24view2turn24view3 |
| Microbiome–metabolome dynamics associated with impaired glucose control and responses to lifestyle changes citeturn23view0turn24view0turn24view1 | 10.1038/s41591-025-03642-6 | Nature Medicine | 2025 | Microbiome multi-omics integration | Metabolic/Endocrine | GSA-Human **HRA000020 / HRA000933**；omicsdata summary server；GitHub | Partial | Hard | Yes | 适合构造“菌群–代谢物–血糖状态–生活方式干预”链式推断任务，也是微生物组多组学 benchmark 的好入口。citeturn24view0turn24view1 |

## 统计摘要与优先级建议

### 本批样本的结构统计

| 维度 | 数量 |
|---|---:|
| 本批高置信度候选论文 | 20 |
| 按本报告可核验累计进度 | 20 / 175 |
| 公开数据明确可用 Yes | 10 |
| 受控访问或部分公开 Partial | 10 |
| Hard 难度 | 15 |
| Medium 难度 | 5 |
| Trap Suitability = Yes | 18 |
| Trap Suitability = No | 2 |

| Task Type | Count |
|---|---:|
| Spatial niche detection and tissue architecture inference | 1 |
| Histopathology–omics representation learning and virtual biomarker inference | 2 |
| Spatial host–microbiome co-mapping | 2 |
| Single-cell multi-layer atlas integration | 2 |
| Long-read isoform discovery and isoform-switch analysis | 3 |
| cfDNA multimodal signal extraction and MRD detection | 4 |
| Functional precision oncology and drug-response profiling | 3 |
| Perturbational single-cell/spatial CRISPR response mapping | 1 |
| Microbiome multi-omics integration | 2 |

| Disease Area | Count |
|---|---:|
| Oncology | 10 |
| Immunology | 3 |
| Neuroscience | 2 |
| Metabolic/Endocrine | 2 |
| General biology and host–microbiome | 3 |

### 哪些任务类型论文充足，哪些稀缺

从这轮检索信号看，**最容易扩充到 >10 篇** 的类型，是 **cfDNA/liquid biopsy**、**空间转录组/空间蛋白组与数字病理整合**、**long-read isoform 分析**、**functional precision oncology / drug-response**、以及**单细胞多层图谱整合**。这些方向一方面论文密度已经上来，另一方面官方代码与公开仓储也相对完善，最适合优先做 benchmark 主干。citeturn13view3turn38view1turn38view2turn33view2turn20view7turn31view2

相对稀缺的方向，是严格限定在 CNS/高影响子刊且同时满足“真实生物问题 + 公共数据 + 可独立抽题”的 **空间宿主–微生物共定位**、**扰动型 CRISPR/ in vivo Perturb-seq 生物学应用**、**aging clock**、以及**protein structure + experimental integration**。这些方向在方法论文层面不少，但真正适合转成统一 benchmark 任务的“高质量、公开、可复现”样本仍然偏少。citeturn23view3turn23view4turn37view2turn26search0turn9search27

### 建议的优先级排序

如果目标是尽快形成一个**既能跑通、又能显著拉开 agent 差距**的 Medge-bench 初版，建议优先级按下面顺序推进：

首先构建 **cfDNA multimodal、spatial niche / digital pathology、long-read isoform、functional precision oncology** 四个板块。它们的共同特点是：任务边界清晰、真实论文多、分析流程长、陷阱足够自然，而且能覆盖从统计到数据工程再到生物解释的多个失败模式。citeturn14view2turn14view6turn16view2turn38view1turn33view0turn20view5

其次构建 **single-cell multi-layer atlas integration** 与 **microbiome multi-omics integration**。这两类任务虽然有很强的研究价值，但对 benchmark 设计者的 schema 设计要求更高，尤其需要提前定义好“正确答案”究竟是 marker、state、eQTL、feature importance，还是 downstream clinical association。citeturn31view2turn23view0

最后再做 **spatial host–microbiome**、**perturbational CRISPR response mapping**、**aging clocks**、**structure-guided variant effect**。这些方向并非不重要，而是更容易受到样本稀缺、定义模糊、或 ground-truth 难规范化的影响，适合作为 Medge-bench 的后续高阶子集，而不是第一阶段主干。citeturn23view3turn37view2turn26search12turn9search27

## 开放问题与局限

这轮报告刻意遵守了“高置信度优先”的原则，因此没有为了追求数量去填充数据可得性不清晰的论文。结果是，本批 20 篇的**可信度较高，但覆盖面仍然保守**。特别是 CRISPR screen、aging clock、protein structure+experimental integration 三类，在“严格公共数据 + 高影响期刊 + 可直接抽成 benchmark 任务”的交集上，样本仍然偏少。citeturn37view2turn26search0turn9search27

另一个结构性限制是：不少高价值人类队列论文的原始 FASTQ/BAM 位于 **EGA/JGA/dbGaP/受控访问仓储**，或者只公开处理后矩阵与代码。这并不妨碍它们成为 benchmark 候选，但会影响“从头复现到原始 reads”这一层级的可用性。因此，后续构建 Medge-bench 时，最好明确区分两种可复现等级：**full raw-data reproducibility** 与 **processed-data/code reproducibility**。这一点在 OASIS、TRACERx ctDNA、cfDNA epigenomic profiling、CRC MRD 等论文里都非常典型。citeturn31view2turn14view2turn14view0turn14view4

最后，本轮按用户要求**没有处理 PubPeer 负样本**，也**没有对 BiomniBench-DA 已使用源论文做去重排除**。因此，这份清单适合作为“候选池增量”，而不是终版 175 篇定稿。后续整合前序批次时，应该以 **DOI 去重** 为唯一标准。