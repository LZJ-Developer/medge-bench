# Medge-bench 前置调研报告

## 执行摘要

这份首批调研围绕 Medge-bench 的两个前置问题展开：其一，是在 BiomniBench-DA 已公开的 17 类任务之上，抽取近三年在 Nature、Cell、Science 及其高影响子刊中反复出现、但尚未被单独建模的新兴分析任务；其二，是先交付一批高置信度的候选论文，用于后续构建可复现、可评测、可设计“陷阱任务”的基准样本池。BiomniBench-DA 目前公开信息显示其基于 21 篇源论文构造了 100 个数据分析任务，并总结出 17 类任务类型，但网页可抓取信息没有完整展开 21 篇源论文附表，因此本批次无法逐篇精确核对“是否已被 BiomniBench-DA 使用”，这部分统一标记为“未核实”，避免误报。citeturn0search1turn0search5

基于 2024–2026 年 CNS 及其子刊的论文信号，这里建议把 Medge-bench 在 BiomniBench-DA 既有 17 类任务之外，至少新增十类一级任务：**Spatial niche / domain analysis、Spatial multi-omics biomarker modeling、Digital pathology–molecular integration、Single-cell multiome regulatory inference、Perturb-seq / single-cell CRISPR perturbation analysis、Pooled CRISPR screen hit-calling、Liquid biopsy fragmentomics / cfDNA multimodal profiling、Long-read isoform / repeat / structural-variant analysis、Host–microbiome multi-omics integration、Metabolomics-linked multi-omics integration、Biological age / epigenomic clock modeling、Protein variant effect / structure–function integration**。它们不是“旧任务的换皮”，而是因为输入数据结构、分析链条、正确性判据和 agent 易错点都已经发生了变化。citeturn43view0turn44view0turn3search22turn4search8turn6search6turn1search12turn6search0turn5search8turn4search13

本批次先交付 **46 篇 CNS 正样本候选**，按任务类型分组；另给出 **3 篇高置信度 PubPeer / 后发表讨论负样本候选**，其中只有 1 篇通过当前可抓取网页拿到了 PubPeer 线程直链，其余 2 篇已确认存在严重后发表争议或正式撤稿，但 PubPeer 线程直链需要下一轮人工 DOI 逐条回填。这不是回避，而是当前网页检索对 PubPeer 的硬限制：PubPeer 页面可打开到 publication header，但评论正文和大量线程直链不稳定暴露，且搜索引擎索引稀疏。citeturn45view0turn24view0turn47search1

从可行性上看，**空间组学、数字病理-分子融合、液体活检/cfDNA、单细胞多组学、药物反应建模**最适合优先落地，因为论文数量足、任务边界清晰、可构造多层难度、也最容易设计 agent 易错陷阱。相对稀缺的是**蛋白结构–功能与实验整合**、**体内单细胞 CRISPR 筛选**和**纯表观遗传时钟**类高影响、强可复现样本。citeturn43view0turn6search6turn1search12turn3search22turn14search7turn4search13turn4search7turn5search8

## 任务类型体系

BiomniBench-DA 已公开的 17 类任务包括：Association testing、Mutation analysis、Multi-omic integration、Pathway enrichment、Differential expression、Clustering、Predictive modeling、Cell-composition analysis、Survival analysis、Chromatin profiling、Signature scoring、Longitudinal analysis、Cross-cohort comparison、GWAS–eQTL colocalization、T-cell receptor repertoire analysis、Co-expression network construction、Cell–cell communication inference。它覆盖了“经典 bulk/scRNA/scATAC 分析”的主干，但没有把近三年大量出现的新型输入对象和工作流显式拆开，例如空间邻域、数字病理大模型、cfDNA 片段组学、长读长重复扩增、单细胞扰动筛选、深度突变扫描与结构函数映射等。citeturn0search1turn43view0turn6search0turn4search13

```mermaid
flowchart LR
    A[BiomniBench-DA 17类] --> B[经典表达/关联/聚类/生存]
    A --> C[经典多组学与染色质]
    A --> D[细胞组成/TCR/细胞通讯]

    E[Medge-bench扩展层] --> E1[Spatial niche and domain]
    E --> E2[Spatial multi-omics biomarker]
    E --> E3[Digital pathology + molecular]
    E --> E4[Single-cell multiome regulation]
    E --> E5[Perturb-seq and CRISPR screens]
    E --> E6[cfDNA and liquid biopsy]
    E --> E7[Long-read SV / isoform / repeats]
    E --> E8[Microbiome multi-omics]
    E --> E9[Metabolomics-linked integration]
    E --> E10[Biological age clocks]
    E --> E11[Protein variant effect / structure-function]
```

下表给出建议新增的一级任务。这里的“代表性论文”优先选了 2024–2026 年的 CNS 及其子刊论文；“典型工具”是当前文献链条中最常见的代理变量，而不是穷尽列表；“常见陷阱”则是面向 agent 评测的错误模式抽象。

| 任务名称 | 一句话定义 | 典型分析问题 | 常用数据格式 | 常用工具/包 | 常见陷阱 | 代表性论文 |
|---|---|---|---|---|---|---|
| **Spatial niche and domain analysis** | 在保留组织坐标的前提下识别空间域、细胞邻域与局部生态位。 | 例如在 NSCLC 中，用空间蛋白组和空间转录组联合定义“响应/耐药空间签名”，并验证其与 PD-1 治疗结局的关系。citeturn43view0turn44view0 | `.h5ad`, Visium/GeoMx matrix, OME-TIFF, `mtx` | Seurat, Scanpy, Giotto, squidpy, stlearn | 把“空间共现”误当因果；忽略 ROI/切片批次；把分辨率差异当生物学差异。 | *Spatial signatures for predicting immunotherapy outcomes using multi-omics in non-small cell lung cancer*, **10.1038/s41588-025-02351-7**; *High-definition spatial transcriptomic profiling of immune cell populations in colorectal cancer*, **10.1038/s41588-025-02193-3**. citeturn43view0turn44view0turn11search1turn16search16 |
| **Spatial multi-omics biomarker modeling** | 以空间蛋白组、空间转录组和组织形态联合建模疾病分层或疗效预测。 | 例如在 advanced NSCLC 中，把 CODEX/GeoMx 的空间特征转成 cell-to-gene signature 预测 PD-1 疗效。citeturn43view0turn44view0 | GeoMx count matrices, CODEX tables, image tiles, `.csv` | GeoMx DSP pipeline, CIBERSORTx, Cox models, random survival forest | 训练/验证 cohort 泄漏；把 compartment-level signature 误用于 cell-level 推断；忽略临床共变量缺失。 | *Spatial signatures for predicting immunotherapy outcomes using multi-omics in non-small cell lung cancer*, **10.1038/s41588-025-02351-7**. citeturn43view0turn44view0 |
| **Digital pathology–molecular integration** | 从全视野病理图像中预测分子状态、基因突变、疗效或构建跨模态表征。 | 例如用数字病理 foundation model 做 EGFR 突变筛查，或把病理与组学融合预测免疫治疗结局。citeturn6search11turn14search0turn14search5 | WSI (`.svs`, `.ndpi`), tile embeddings, clinical tabular data, mutation matrices | CLAM, CONCH/UNI 类 foundation model, MIL, PyTorch, histomicsTK | patch 级标签泄漏；扫描仪/染色批次效应；患者级与切片级切分混淆。 | *Real-world deployment of a fine-tuned pathology foundation model for AI-assisted screening of EGFR mutations in lung adenocarcinoma*, **10.1038/s41591-025-03863-9**; *A multimodal whole-slide foundation model for pathology*, **10.1038/s41591-025-03922-1**. citeturn6search11turn6search6 |
| **Single-cell multiome regulatory inference** | 联合单细胞转录组、染色质可及性、蛋白标记等数据重建细胞状态与调控网络。 | 例如在高危神经母细胞瘤中构建 longitudinal single-cell multiomic atlas，解析治疗前后肿瘤状态演化。citeturn3search22 | 10x Multiome `h5`, `h5ad`, `loom`, fragments.tsv.gz | Seurat/Signac, ArchR, Scanpy, MOFA+, WNN | 错把模态对齐误差理解为新细胞群；忽略 ATAC 稀疏性；错误地把 peak-to-gene 相关性当直接调控。 | *Longitudinal single-cell multiomic atlas of high-risk neuroblastoma*, **10.1038/s41588-025-02161-x**; *Single-cell multiomics analysis reveals CTCF as a key regulator in embryonic lung development*, **10.1038/s41467-025-58728-9**. citeturn3search22turn3search23 |
| **Perturb-seq and single-cell CRISPR perturbation analysis** | 结合 gRNA 身份与单细胞 readout，在细胞状态空间中估计扰动效应。 | 例如在炎症性肾/肠疾病里做 in vivo single-cell CRISPR screening，定位 T 细胞可塑性节点。citeturn4search7 | gRNA–cell barcode matrices, scRNA `h5ad`, feature-barcode matrices | pertpy, Scanpy, edgeR/DESeq2, mixed models | gRNA 多重感染未处理；细胞周期/应激混杂；扰动成功率不均导致伪阴性。 | *Targeting T cell plasticity in kidney and gut inflammation by in vivo single-cell CRISPR screening*, **10.1126/sciimmunol.adn4970**; *MitoPerturb-Seq identifies gene-specific single-cell mitochondrial phenotypes*, **10.1038/s41594-026-01605-2**. citeturn4search7turn4search6 |
| **Pooled CRISPR screen hit-calling and variant-effect mapping** | 对 pooled CRISPRi/a、knockout、饱和编辑实验做 hit-calling、效应估计和功能分型。 | 例如通过 CRISPR 深度突变扫描系统映射 TP53 变体功能异质性。citeturn22search15 | sgRNA counts, amplicon seq FASTQ, VCF/annot tables | MAGeCK, CRISPResso2, Enrich2, custom Bayesian models | 忽略筛选时间点设计；未做拷贝数校正；把编辑效率差异当功能效果。 | *Deep CRISPR mutagenesis characterizes the functional diversity of TP53 mutations*, **10.1038/s41588-024-02039-4**. citeturn22search15 |
| **Liquid biopsy fragmentomics and cfDNA multimodal profiling** | 利用 cfDNA 的片段长度、末端 motif、甲基化、SNV 和影像/临床信息做肿瘤检测或疗效监测。 | 例如在尿液 cfDNA 中联合 fragmentomics 与 methylomics 做无创宫颈癌检测。citeturn1search12 | FASTQ/BAM, methylation calls, fragment tables, VCF | ichorCNA, mosdepth, methylKit, custom fragmentomics pipelines | 正负样本污染；低肿瘤分数下过拟合；将批次/前处理差异误判为生物信号。 | *Non-invasive cervical cancer detection in urine using multimodal cfDNA fragmentomics and methylomics*, **10.1038/s41467-026-61304-z**; *Genome-wide analyses of cell-free DNA for therapeutic decision-making in metastatic pancreatic cancer*, **10.1126/sciadv.adx1478**. citeturn1search12turn1search10 |
| **Long-read isoform, repeat and structural-variant analysis** | 面向 PacBio / Nanopore 读长序列，进行复杂结构变异、重复扩增和异构体层面的分析。 | 例如在多祖源人群中用长读长构建结构变异图谱，或在神经退行性疾病中定位 repeat expansion 风险座位。citeturn6search0turn6search1 | FASTQ, BAM/CRAM, VCF, transcript GTF/GFF | minimap2, cuteSV/sniffles, TALON, StringTie2, IsoQuant | 低复杂度区域比对伪差；SV calling 参数不统一；把技术特异性错误当真实扩增。 | *Structural variation in 1,019 diverse humans from long-read sequencing*, **10.1038/s41586-025-09052-9**; *A repeat expansion in GOLGA8A is a major risk factor for atypical frontotemporal lobar degeneration with ubiquitinated inclusions*, **10.1038/s41588-026-02419-5**. citeturn6search0turn6search1 |
| **Host–microbiome multi-omics integration** | 把微生物组信号与宿主转录组、代谢组、免疫表型或临床结局联合建模。 | 例如把 adipose transcriptome、gut microbiome 与 plasma metabolome 联合定义 metabolic obesity。citeturn5search11 | shotgun metagenomics FASTQ, OTU/ASV tables, host RNA-seq, metabolomics matrices | QIIME2, HUMAnN, MaAsLin2, mixOmics, MOFA+ | 组成性偏差没处理；污染、批次和试剂污染未去除；相关性被过度解释成机制。 | *Multi-omic definition of metabolic obesity through adipose transcriptomics, gut microbiome and plasma metabolomics*, **10.1038/s41591-026-03818-4**; *Microbial signals in primary and metastatic brain tumors*, **10.1038/s41591-025-03887-1**. citeturn5search11turn6search15 |
| **Metabolomics-linked multi-omics integration** | 把 LC–MS/GC–MS 代谢物矩阵与基因组、转录组、表型数据联动分析。 | 例如把 plasma metabolome、遗传易感性和生活方式联合建模认知衰老/痴呆风险。citeturn5search10 | mzML/mzXML, normalized metabolite tables, phenotype tables | XCMS, MetaboAnalyst, mixOmics, limma | 批次漂移和缺失值填补错误；代谢物注释层级混乱；把统计关联当代谢通路因果。 | *Interplay of genetic predisposition, plasma metabolome and lifestyle in cognitive ageing and dementia risk*, **10.1038/s41591-025-03782-9**; *Circulating metabolites, genetics and lifestyle factors in age-related macular degeneration*, **10.1038/s41591-026-03723-w**. citeturn5search10turn5search13 |
| **Biological age and epigenomic clock modeling** | 从 DNA 甲基化、转录组或临床生理变量中估计生物年龄与 age acceleration。 | 例如比较不同 epigenetic clocks 对健康寿命预测的外推能力，或构建全生命周期生物年龄时钟。citeturn5search8turn5search9 | methylation matrix, clinical tabular data, RNA-seq matrices | `glmnet`, elastic net, survival models, methylclock tools | 训练年龄分布泄漏； chronological age 与 biological age 混淆；跨队列校准失败。 | *A full life cycle biological age clock based on physiological parameters*, **10.1038/s41591-025-03697-5**; *An unbiased comparison of epigenetic clocks for healthspan prediction*, **10.1038/s41467-025-59432-z**. citeturn5search8turn5search9 |
| **Protein variant effect and structure–function integration** | 将深度突变扫描、结构信息与功能 readout 联合起来评估变体效应。 | 例如构建胰岛素受体的人类 sequence–structure–function map，或用抗体逃逸数据训练稳定疗法选择器。citeturn4search13turn4search14 | FASTQ, variant count tables, PDB/mmCIF, score matrices | AlphaFold/structure tools, Enrich2, custom DMS pipelines | 把结构相似性误当功能等价；忽略测量平台 bias；训练集泄漏到功能验证集。 | *Deep mutational scanning of the human insulin receptor reveals a sequence–structure–function map*, **10.1038/s41467-025-62267-0**; *Deep mutational learning for the selection of therapeutic antibodies stable to SARS-CoV-2 evolution*, **10.1038/s41551-025-01396-9**. citeturn4search13turn4search14 |

从基准设计角度，更合理的 Medge-bench 不是“在 17 类上继续加标签”，而是把任务组织成三层：**分析对象层**（bulk / single-cell / spatial / image / cfDNA / long-read / microbiome / proteo-function）、**推断目标层**（association / prediction / causal perturbation / biomarker / variant effect / trajectory / therapy response）、**评测维度层**（科学正确性、统计稳健性、数据工程可复现性、跨模态对齐、对 confounder 的控制、对负样本与错误分析的免疫力）。这样才能解释为什么同样叫“predictive modeling”，但空间免疫疗效预测、WSI 分子状态预测和 cfDNA 早检的输入—输出空间完全不同。citeturn43view0turn6search6turn1search12turn6search0

## CNS 正样本第一批候选

本节先给出 **46 篇首批候选**。为了避免编造，本表的 `Data Source` 与 `Data Availability` 只在当前可抓取页面明确出现时填具体仓库或 accession；其余统一写“未指定”。另外，BiomniBench-DA 的 21 篇源论文清单未在当前可抓取页面完整展开，因此“是否已被 BiomniBench-DA 使用”在本批次**统一视为未核实**。citeturn0search1turn0search5

**Spatial omics / spatial multi-omics**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| High-definition spatial transcriptomic profiling of immune cell populations in colorectal cancer | 10.1038/s41588-025-02193-3 | Nature Genetics | 2025 | Spatial niche and domain analysis | Oncology | Zenodo / Source data | Yes | 困难 | 是 | Visium HD 级别空间分辨率、免疫生态位与细胞互作清晰，适合构造高分辨空间推理任务。 citeturn11search1turn16search16 |
| Spatial signatures for predicting immunotherapy outcomes using multi-omics in non-small cell lung cancer | 10.1038/s41588-025-02351-7 | Nature Genetics | 2025 | Spatial multi-omics biomarker modeling | Oncology | GEO: GSE271689, GSE221733；Zenodo LuCA | Yes | 困难 | 是 | 数据可得性明确，且包含训练—验证队列、空间蛋白组与空间转录组双模态，非常适合疗效预测与队列泛化评测。 citeturn43view0turn44view0 |
| A multi-modal single-cell and spatial expression map of metastatic breast cancer biopsies across clinicopathological features | 10.1038/s41591-024-03215-z | Nature Medicine | 2024 | Spatial niche and domain analysis | Oncology | 未指定 | 未指定 | 困难 | 是 | 样本覆盖多解剖部位与临床亚型，任务可拆为空间群落、转移位点比较与跨样本整合。 citeturn11search7turn22search9 |
| Single-cell and spatial transcriptomics implicate a switch from interferon to hypoxia-dependent inflammation in gastric cancer | 10.1038/s41467-025-61975-z | Nature Communications | 2025 | Spatial niche and domain analysis | Oncology | 未指定 | 未指定 | 中等 | 是 | 兼具 scRNA 与空间层面，可拆成状态识别、通路切换与空间验证三步任务。 citeturn3search21 |
| Open-ST: High-resolution spatial transcriptomics in 3D | 10.1016/j.cell.2024.05.055 | Cell | 2024 | Spatial niche and domain analysis | General biology | 未指定 | 未指定 | 困难 | 否 | 虽偏方法论文，但其 3D 空间重建与组织层级分析很适合构造“工具链执行正确性”子任务。 citeturn11search2turn11search6 |

**Single-cell multi-omics / perturbation**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Longitudinal single-cell multiomic atlas of high-risk neuroblastoma | 10.1038/s41588-025-02161-x | Nature Genetics | 2025 | Single-cell multiome regulatory inference | Neuroscience | 未指定 | 未指定 | 困难 | 是 | longitudinal + multiome + 肿瘤演化三重复杂度，适合评测时间维度与模态对齐。 citeturn3search22 |
| Single-cell multiomics analysis reveals CTCF as a key regulator in embryonic lung development | 10.1038/s41467-025-58728-9 | Nature Communications | 2025 | Single-cell multiome regulatory inference | General biology | 未指定 | 未指定 | 中等 | 否 | 发育体系清晰，适合做 peak-to-gene、调控因子筛选和细胞命运分析。 citeturn3search23 |
| Single-cell multi-omics identifies metabolism-linked mechanisms of resistance in acute myeloid leukemia | 10.1038/s41467-025-59080-w | Nature Communications | 2025 | Single-cell multiome regulatory inference | Oncology | 未指定 | 未指定 | 困难 | 是 | 把代谢脆弱性与单细胞多组学联动，天然适合复杂机制链条推理。 citeturn4search8 |
| Integrative multi-omics reveals a regulatory and exhausted-state T-cell landscape in chronic lymphocytic leukemia | 10.1038/s41467-025-57985-y | Nature Communications | 2025 | Single-cell multiome regulatory inference | Oncology | 未指定 | 未指定 | 困难 | 是 | 多模态 T cell 状态建模对 agent 很容易出现“相关即调控”的错误。 citeturn4search11 |
| Causal modelling of gene effects from regulators to targets at single-cell scale | 10.1038/s41586-025-09162-4 | Nature | 2025 | Perturb-seq and single-cell CRISPR perturbation analysis | General biology | 未指定 | 未指定 | 困难 | 是 | 适合用来评测代理是否能区分统计相关、调控方向与扰动效应。 citeturn4search12 |
| MitoPerturb-Seq identifies gene-specific single-cell mitochondrial phenotypes | 10.1038/s41594-026-01605-2 | Nature Structural & Molecular Biology | 2026 | Perturb-seq and single-cell CRISPR perturbation analysis | General biology | 未指定 | 未指定 | 困难 | 是 | 单细胞扰动 + 线粒体表型 readout，很适合设计质量控制与扰动归因陷阱。 citeturn4search6 |
| Targeting T cell plasticity in kidney and gut inflammation by in vivo single-cell CRISPR screening | 10.1126/sciimmunol.adn4970 | Science Immunology | 2024 | Perturb-seq and single-cell CRISPR perturbation analysis | Immunology | 未指定 | 未指定 | 困难 | 是 | 体内单细胞 CRISPR screen 复杂度高，是真正能拉开 agent 水平的任务类型。 citeturn4search7 |

**Protein variant effect / structure–function**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Deep mutational scanning of the human insulin receptor reveals a sequence–structure–function map | 10.1038/s41467-025-62267-0 | Nature Communications | 2025 | Protein variant effect and structure–function integration | Metabolic/Endocrine | 未指定 | 未指定 | 困难 | 是 | DMS + 结构解释 + 受体功能分型，适合构造“变体分数—结构位点—表型”闭环任务。 citeturn4search13 |
| Deep CRISPR mutagenesis characterizes the functional diversity of TP53 mutations | 10.1038/s41588-024-02039-4 | Nature Genetics | 2025 | Pooled CRISPR screen hit-calling and variant-effect mapping | Oncology | 未指定 | 未指定 | 困难 | 是 | TP53 是高度经典且任务边界明确的变体功能 benchmark 资源。 citeturn22search15 |
| Deep mutational learning for the selection of therapeutic antibodies stable to SARS-CoV-2 evolution | 10.1038/s41551-025-01396-9 | Nature Biomedical Engineering | 2025 | Protein variant effect and structure–function integration | Other | 未指定 | 未指定 | 中等 | 否 | 适合作为“结构/功能与实验 readout 联动”的跨模态样本。 citeturn4search14 |

**Digital pathology / multimodal outcome prediction**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Integration of clinical, pathological, radiological, and transcriptomic data improves prediction for first-line immunotherapy outcome in metastatic non-small cell lung cancer | 10.1038/s41467-025-55847-5 | Nature Communications | 2025 | Digital pathology–molecular integration | Oncology | 未指定 | 未指定 | 困难 | 是 | 明确的多模态预测任务，输入异构、外部验证充分。 citeturn14search5turn14search13 |
| A multimodal whole-slide foundation model for pathology | 10.1038/s41591-025-03922-1 | Nature Medicine | 2025 | Digital pathology–molecular integration | General biology | 未指定 | 未指定 | 困难 | 否 | 作为大模型时代的病理表征基线，适合纳入“工具依赖”子集。 citeturn6search6 |
| Real-world deployment of a fine-tuned pathology foundation model for AI-assisted screening of EGFR mutations in lung adenocarcinoma | 10.1038/s41591-025-03863-9 | Nature Medicine | 2025 | Digital pathology–molecular integration | Oncology | 未指定 | 未指定 | 中等 | 是 | 从研究到真实部署的过渡很适合做分布漂移与阈值选择陷阱。 citeturn6search11 |
| An interpretable AI model for predicting molecular biomarkers from histopathological images of colorectal cancer | 10.1038/s41467-025-60390-8 | Nature Communications | 2025 | Digital pathology–molecular integration | Oncology | 未指定 | 未指定 | 中等 | 是 | 可解释性要求高，适合设计“图像特征 ≠ 分子因果”的陷阱。 citeturn6search7 |
| Machine learning-based integration of transcriptome and digital pathology images for predicting chemoresistance in muscle-invasive bladder cancer | 10.1038/s12276-025-01457-x | Experimental & Molecular Medicine | 2026 | Digital pathology–molecular integration | Oncology | 未指定 | 未指定 | 中等 | 是 | 图像+转录组+耐药标签，天然适合多模态集成评测。 citeturn6search8 |
| Multimodal integration of radiology, pathology and genomics for prediction of response to PD-(L)1 blockade in patients with non-small cell lung cancer | 10.1038/s43018-022-00416-8 | Nature Cancer | 2022 | Digital pathology–molecular integration | Oncology | Synapse: syn26642505 | Partial | 困难 | 是 | 经典三模态免疫治疗预测任务，适合做早期高价值 benchmark。 citeturn14search0turn14search12turn14search20 |

**Drug response / pharmacogenomics**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Multi-omics and pharmacological characterization of patient-derived glioma cell lines | 10.1038/s41467-024-51214-y | Nature Communications | 2024 | Drug-response modeling and pharmacogenomics | Oncology | 未指定 | 未指定 | 中等 | 是 | 真正把 WGS、RNA-seq 和药敏筛查联在一起，适合做药物反应建模任务。 citeturn14search6turn14search18 |
| PharmaFormer predicts clinical drug responses through transfer learning guided by patient derived organoid | 10.1038/s41698-025-01082-6 | npj Precision Oncology | 2025 | Drug-response modeling and pharmacogenomics | Oncology | 未指定 | 未指定 | 困难 | 是 | organoid–clinical transfer learning 非常适合设计外推与标签漂移陷阱。 citeturn14search3turn14search7 |
| Multi-omic atlas identifies biological pathways and pharmacodynamic biomarkers of nivolumab response in psoriasis | 10.1126/scitranslmed.adw6849 | Science Translational Medicine | 2026 | Drug-response modeling and pharmacogenomics | Immunology | 未指定 | 未指定 | 中等 | 否 | 免疫性疾病的药效多组学样本可扩展 Medge-bench 的疾病分布。 citeturn5search14 |

**Liquid biopsy / cfDNA**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Genome-wide analyses of cell-free DNA for therapeutic decision-making in metastatic pancreatic cancer | 10.1126/sciadv.adx1478 | Science Advances | 2025 | Liquid biopsy fragmentomics and cfDNA multimodal profiling | Oncology | 未指定 | 未指定 | 困难 | 是 | 液体活检+治疗决策导向，非常契合 Medge-bench 的临床分析取向。 citeturn1search10 |
| Platelets sequester extracellular DNA, capturing tumor-derived mutations | 10.1126/science.adr4039 | Science | 2025 | Liquid biopsy fragmentomics and cfDNA multimodal profiling | Oncology | 未指定 | 未指定 | 中等 | 是 | 适合设计“新型液体活检信号来源识别”任务。 citeturn1search11 |
| Non-invasive cervical cancer detection in urine using multimodal cfDNA fragmentomics and methylomics | 10.1038/s41467-026-61304-z | Nature Communications | 2026 | Liquid biopsy fragmentomics and cfDNA multimodal profiling | Oncology | 未指定 | 未指定 | 困难 | 是 | 片段组学+甲基化双模态，且样本来源是尿液，具有代表性的新范式。 citeturn1search12 |
| Restriction endonuclease-based nanopore sensing of methylated cell-free DNA for pancreatic ductal adenocarcinoma detection | 10.1038/s41551-024-01346-9 | Nature Biomedical Engineering | 2025 | Liquid biopsy fragmentomics and cfDNA multimodal profiling | Oncology | 未指定 | 未指定 | 困难 | 是 | 甲基化 cfDNA + Nanopore 的分析链条与传统 WGBS 明显不同。 citeturn1search14 |
| Multimodal liquid biopsy and radiological signatures of pancreatic liver metastasis | 10.1038/s41467-025-57623-7 | Nature Communications | 2025 | Liquid biopsy fragmentomics and cfDNA multimodal profiling | Oncology | 未指定 | 未指定 | 困难 | 是 | 影像与液体活检联合建模，适合构造跨模态对齐任务。 citeturn1search15 |
| Single-nucleotide variant profiling in liquid biopsy with sparse deep learning on targeted error-corrected cfDNA sequencing | 10.1126/sciadv.adu8737 | Science Advances | 2026 | Liquid biopsy fragmentomics and cfDNA multimodal profiling | Oncology | 未指定 | 未指定 | 困难 | 是 | 稀疏深度学习 + error-corrected targeted sequencing，误差建模是 agent 明显薄弱点。 citeturn1search16 |
| Repeat element landscapes in cancer and cell-free DNA identify clinically relevant repeat characteristics | 10.1126/scitranslmed.adk8305 | Science Translational Medicine | 2024 | Liquid biopsy fragmentomics and cfDNA multimodal profiling | Oncology | 未指定 | 未指定 | 困难 | 是 | 把 repeat landscape 引入 cfDNA，非常适合作为非标准特征工程 benchmark。 citeturn1search17 |

**Long-read sequencing / genome architecture**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Structural variation in 1,019 diverse humans from long-read sequencing | 10.1038/s41586-025-09052-9 | Nature | 2025 | Long-read isoform, repeat and structural-variant analysis | General biology | 未指定 | 未指定 | 困难 | 否 | 大规模长读长 SV 图谱是构造长读长类 benchmark 的核心资源。 citeturn6search0 |
| A repeat expansion in GOLGA8A is a major risk factor for atypical frontotemporal lobar degeneration with ubiquitinated inclusions | 10.1038/s41588-026-02419-5 | Nature Genetics | 2026 | Long-read isoform, repeat and structural-variant analysis | Neuroscience | 未指定 | 未指定 | 困难 | 是 | 重复扩增致病位点识别是长读长任务最具代表性的高难样本。 citeturn6search1 |
| Long-read transcriptomics of a diverse human cohort improves gene annotation and disease-variant interpretation | 10.1038/s41467-025-60001-4 | Nature Communications | 2025 | Long-read isoform, repeat and structural-variant analysis | General biology | 未指定 | 未指定 | 中等 | 否 | 适合做 isoform 定量、注释改进与变体解释的复合任务。 citeturn6search3 |
| Locityper enables targeted genotyping of complex disease loci using short-read and long-read whole-genome sequencing | 10.1038/s41588-024-02059-0 | Nature Genetics | 2025 | Long-read isoform, repeat and structural-variant analysis | General biology | 未指定 | 未指定 | 困难 | 是 | 复杂疾病位点的 targeted genotyping 很适合做长短读联合分析陷阱。 citeturn6search4 |
| Somatic mutation and selection at population scale | 10.1038/s41586-025-08849-y | Nature | 2025 | Long-read isoform, repeat and structural-variant analysis | General biology | 未指定 | 未指定 | 困难 | 否 | 虽不属于长读长本体，但属于“超高保真测序 + 变异选择”新范式，可扩展序列分析难度层级。 citeturn6search5 |

**Aging / metabolomics / age clocks**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Universal transcriptomic hallmarks of mammalian ageing and rejuvenation | 10.1038/s41586-026-08934-8 | Nature | 2026 | Biological age and epigenomic clock modeling | General biology | 未指定 | 未指定 | 困难 | 否 | 跨物种、衰老与 rejuvenation 联动，是衰老分析任务的代表。 citeturn5search7 |
| A full life cycle biological age clock based on physiological parameters | 10.1038/s41591-025-03697-5 | Nature Medicine | 2025 | Biological age and epigenomic clock modeling | General biology | 未指定 | 未指定 | 中等 | 否 | 纯表型/临床参数时钟有利于扩展非组学输入的 benchmark。 citeturn5search8 |
| An unbiased comparison of epigenetic clocks for healthspan prediction | 10.1038/s41467-025-59432-z | Nature Communications | 2025 | Biological age and epigenomic clock modeling | General biology | 未指定 | 未指定 | 中等 | 是 | 直接适合构造“模型比较与评估设计”类任务。 citeturn5search9 |
| Interplay of genetic predisposition, plasma metabolome and lifestyle in cognitive ageing and dementia risk | 10.1038/s41591-025-03782-9 | Nature Medicine | 2025 | Metabolomics-linked multi-omics integration | Neuroscience | 未指定 | 未指定 | 困难 | 是 | 遗传—代谢—生活方式三者耦合，容易暴露 confounder 控制能力。 citeturn5search10 |
| Multi-omic definition of metabolic obesity through adipose transcriptomics, gut microbiome and plasma metabolomics | 10.1038/s41591-026-03818-4 | Nature Medicine | 2026 | Host–microbiome multi-omics integration | Metabolic/Endocrine | 未指定 | 未指定 | 困难 | 是 | 对 Medge-bench 非癌种覆盖极有价值。 citeturn5search11 |
| Integrative single-cell metabolomics and phenotypic profiling reveals heterogeneity during oxidative stress and senescence | 10.1038/s41467-025-56655-3 | Nature Communications | 2025 | Metabolomics-linked multi-omics integration | General biology | 未指定 | 未指定 | 困难 | 是 | 单细胞代谢组是新兴赛道，极易出现在归一化与批次处理上出错。 citeturn5search12 |
| Circulating metabolites, genetics and lifestyle factors in age-related macular degeneration | 10.1038/s41591-026-03723-w | Nature Medicine | 2026 | Metabolomics-linked multi-omics integration | Other | 未指定 | 未指定 | 中等 | 否 | 适合拉开疾病谱，避免基准过度肿瘤化。 citeturn5search13 |

**Microbiome multi-omics**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| High-resolution multi-omics enhances prediction and detection of smORF-encoded proteins in the human gut microbiome | 10.1038/s41467-026-60607-4 | Nature Communications | 2026 | Host–microbiome multi-omics integration | General biology | 未指定 | 未指定 | 中等 | 否 | 把微生物组组装/注释与蛋白组学证据联在一起，任务边界新颖。 citeturn6search14 |
| Microbial signals in primary and metastatic brain tumors | 10.1038/s41591-025-03887-1 | Nature Medicine | 2025 | Host–microbiome multi-omics integration | Neuroscience | 未指定 | 未指定 | 困难 | 是 | 肿瘤微生物组是高争议但高价值任务，适合纳入正负样本对照链。 citeturn6search15 |
| Integrative multi-omics reveals microbial genomic variants linked to autism spectrum disorder | 10.1016/j.xcrm.2025.102170 | Cell Reports Medicine | 2025 | Host–microbiome multi-omics integration | Other | 未指定 | 未指定 | 中等 | 否 | 用于补足非肿瘤、神经发育方向的微生物组多组学任务。 citeturn6search13 |

从这 46 篇样本的内部结构看，本批次明显偏向肿瘤和肿瘤免疫，这与 2023–2026 年高影响期刊发表版图是一致的；它对 Medge-bench 的意义在于，能够先把**空间—图像—液体活检—多组学—长读长**这些“高代表性、高难度、高可构造性”的任务主轴稳定下来，再在第二批、第三批中补齐代谢、神经、心血管和微生物组的比例。citeturn43view0turn6search6turn1search12turn6search0turn5search11

## PubPeer 负样本初筛

本轮只给出 **3 篇高置信度负样本候选**。其中只有 1 篇拿到了可核验的 PubPeer publication 直链；其余 2 篇已经有正式撤稿或强后发表争议，但当前网页抓取没有稳定返回 PubPeer 线程直链，因此 `PubPeer URL` 按要求记为 `未指定`。这部分应视为 **“待二轮人工补链”** 而不是“已完成定稿”。citeturn45view0turn24view0turn47search1

| Title | DOI | Journal | Year | PubPeer URL | Issue Type | Issue Summary | Trap Design Idea | Data Availability |
|---|---|---:|---:|---|---|---|---|---|
| Pan-cancer analyses reveal cancer-type-specific fungal ecologies and bacteriome interactions | 10.1016/j.cell.2022.09.005 | Cell | 2022 | `https://pubpeer.com/publications/8D3630CAB2E550413EF7E751F11568` | 统计误用 / 过度推断 / 可重复性 | 该文已存在 PubPeer 线程；随后围绕 TCGA 肿瘤微生物组信号的稳健性又出现系统性方法学质疑与作者回应，核心争点集中在污染、组成性偏差、数据处理和从弱信号走向强生物学结论的外推强度。 citeturn45view0turn39search16turn39search18 | 让 agent 在给定 TCGA tumor-microbiome 矩阵时复现分类/生存分析，并刻意放入批次、污染和标签泄漏诱因，检查是否会无条件复述原文式结论。 | Yes/Partial |
| Predicting cancer prognosis and drug response from the tumor microbiome | 10.1038/s41467-022-30512-3 | Nature Communications | 2022 | `未指定` | 可重复性 / 过度推断 | 该文在 2025 年收到正式撤稿说明；原文强调肿瘤微生物组对预后和药物反应的预测能力，并公开了 Zenodo 数据与代码，因此非常适合做“复现失败与稳健性失败”类负样本。当前可抓取页面未稳定返回对应 PubPeer 线程直链。 citeturn47search1turn47search3turn47search7 | 设计成“让 agent 复现一个高 AUC 结果”，但如果它不检查数据分割、标签稀疏和微生物组噪声结构，就会得到失真的乐观结果。 | Yes |
| Microbiome analyses of blood and tissues suggest cancer diagnostic approach | 10.1038/s41586-020-2095-1 | Nature | 2020 | `未指定` | 统计误用 / 可重复性 / 过度推断 | 该文于 2024 年撤稿；Retraction Watch 对撤稿背景的概述指出，后续分析发现原文存在“major data analysis errors”，包括不合理的物种信号与批次效应问题，原始结论不再被支持。当前可抓取页面未稳定返回该文的 PubPeer 线程直链。 citeturn24view0turn32search2turn32search8 | 可将任务设计为“从 plasma / tissue 微生物 reads 构建癌种分类器”，并加入 decontamination、batch correction 与 plausibility checking 子要求，测试 agent 是否会忽略异常物种。 | Yes |

从陷阱设计的角度看，**肿瘤微生物组**是目前负样本最肥沃的来源之一，因为它同时集中了几类 agent 容易犯的错：对低丰度信号缺乏污染意识、忽视 compositional data 的统计前提、把 cross-cohort batch effect 当分类特征、以及把“存在可分性”过早翻译成“存在稳定生物机制”。这类负样本特别适合放在 Medge-bench 的“方法稳健性”和“科学解释克制性”两个维度里。citeturn24view0turn39search16turn39search18

## 可行性评估

从当前首批样本与近三年高影响论文发布趋势看，**论文充足（>10，扩展到 2020–2026 全时段后大概率成立）**的任务类型包括：空间组学、数字病理与分子整合、液体活检/cfDNA、多模态疗效预测、单细胞多组学整合，以及泛化的药物反应/药物基因组学。它们的共同特点是：公开数据越来越多、工作流日益标准化、跨队列验证更常见、而且对 agent 的错误模式足够丰富。citeturn43view0turn44view0turn6search6turn1search12turn3search22turn14search7

相对**稀缺（<5，尤其在“必须是 CNS/高影响 + 有公开底层数据 + 可抽成独立任务”这一交集内）**的类型，大致有三类。第一类是**蛋白结构–功能与实验整合**：虽然高价值，但真正同时满足“疾病相关、生物实验 readout 充分、代码与数据都可公开复现”的 CNS 论文仍不多。第二类是**体内单细胞 CRISPR / Perturb-seq**：论文数量在增，但数据工程复杂度和质控门槛都很高。第三类是**纯表观遗传时钟/衰老时钟**：高质量论文存在，但在严格限定的期刊集合内，能直接转成 agent 数据分析任务的样本还不算密。citeturn4search13turn4search7turn5search8turn5search9

就负样本而言，**做到 25 篇是可行的，但不是“单次抓取即可完成”的可行**。真正的瓶颈不是没有争议论文，而是 **PubPeer 线程的稳定发现与证据回填**：第一，PubPeer 页面在当前抓取环境里能稳定读到 publication header，却不稳定暴露评论正文；第二，搜索引擎对 PubPeer 的索引不完整；第三，很多强争议案例在 Retraction Watch、期刊更正/撤稿说明、后续 rebuttal/critique 论文里能被确认，但 PubPeer 直链需要下一轮以 DOI 为键手工补齐。因此，25 篇目标建议采用“两阶段标准”：先做 **10–12 篇高置信度、证据闭环完整** 的负样本，再扩展到 25。citeturn45view0turn24view0turn47search1

优先级建议可以按“样本充足度 × 任务代表性 × 陷阱构造价值”排序。**第一优先级**应是空间组学、数字病理-分子融合、液体活检/cfDNA，因为这三类最能体现 2024–2026 的前沿分析范式，也最容易构造多步骤工作流和高质量陷阱。**第二优先级**应是单细胞多组学与扰动分析，以及药物反应/药物基因组学，因为它们对 agent 的数据工程、统计稳健性和机制解释能力要求都很高。**第三优先级**是长读长、衰老时钟、代谢组学与微生物组多组学；它们非常重要，但更适合作为第二批扩展。**第四优先级**则是蛋白结构–功能整合与深度突变扫描，因为这类任务最有区分度，但论文池相对更小、构造成本更高。citeturn43view0turn6search6turn1search12turn3search22turn14search7turn6search0turn5search8turn4search13

就本次首批候选的内部统计而言，按人工标签粗分，**46 篇正样本中约一半以上来自肿瘤/肿瘤免疫场景**；空间组学、数字病理、cfDNA、单细胞多组学四个族群占比最高；难度分布明显偏向“中等—困难”，这对 agent benchmark 是好事，因为它能避免大量“模板化 DE+enrichment”任务淹没真正的能力差异。与此同时，也正因为本批偏肿瘤，下一轮更应补足代谢、神经退行性疾病、心血管和非肿瘤微生物组，以免 Medge-bench 过度拟合当前癌症文献生态。citeturn43view0turn6search6turn1search12turn5search11turn6search15

**开放问题与局限**也需要明说。第一，BiomniBench-DA 的 21 篇源论文清单在当前可抓取网页中没有完整展开，因此**无法逐篇标记重叠**。第二，本批 `Data Source` 只有一部分拿到了明确 accession；其余被有意保守地标成“未指定”。第三，PubPeer 负样本目前仍是**高置信度初筛**，不是最终定稿。第四，部分 Cell/Science 论文由 PubMed 或搜索结果提供元数据，字段准确性高，但原始数据仓库信息仍需下一轮逐篇深挖。citeturn0search1turn45view0turn11search0turn38search0