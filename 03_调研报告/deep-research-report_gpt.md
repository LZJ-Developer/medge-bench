# Medge-bench 前置调研报告

## 核心结论

BiomniBench-DA 已经把“经典生物医学数据分析”做到了相当完整的第一版：其首个发布版本包含 100 个 data-analysis 任务，覆盖 17 个任务类型，强调过程级评分而不是只看最终答案。这个设计非常适合作为 Medge-bench 的出发点，但它天然更偏向“传统生物统计 / 单细胞常规分析 / 分子组学关联分析”，对 2024–2026 年迅速增多的 **空间组学、组织图像-分子融合、长读长、多模态单细胞、cfDNA 片段组学、药物反应和功能性衰老时钟** 等任务，覆盖仍然不够。

基于本轮检索，Medge-bench 最值得新增的不是“再造一个更大的 DEG / clustering / pathway benchmark”，而是补齐那些 **输入对象、核心中间表示、评价维度和常见失败模式都已经变化** 的任务：例如从二维 spot 表达到三维空间亚克隆重建、从 H&E 图像到虚拟空间蛋白表达、从短读长基因计数到 isoform / splicing QTL、从 bulk ctDNA variant calling 到全基因组 fragmentomics、多组学药物反应建模、以及功能性 aging clock。代表性 CNS / 子刊论文已经显示，这些任务的输出不再只是“一个差异基因列表”，而是空间邻域、亚克隆-微环境界面、虚拟分子图谱、药物反应表型、isoform 机制和跨模态风险分数。

论文清单方面，本轮能够**高置信核验**的正样本更适合先作为“种子池”而不是直接宣称已经完成 175 篇终版清单。原因不是论文不够，而是要满足用户要求的字段质量——尤其是 **题名、DOI、数据源、是否公开、是否适合作陷阱任务**——逐篇核验成本很高。当前已经核验出一批高价值种子，足以支撑 Medge-bench 的扩展方向设计；但 PubPeer 负样本方面，本轮不建议直接给出 25 篇明细，因为 PubPeer 页面在当前环境下只能稳定确认“页面存在”，难以可靠抽取“评论正文”和“问题摘要”，如果硬填，误报风险很高。

## BiomniBench-DA 基线与扩展原则

BiomniBench-DA 的公开描述已经确认：它的第一版是 100 个数据分析任务、17 个任务类型。用户给出的 17 类可以直接视为 Medge-bench 的 legacy taxonomy。

### BiomniBench-DA 的 17 类已知任务

| Legacy task type | 简要含义 |
|---|---|
| Association testing | 关联检验 / 协变量与表型或分子特征的统计关联 |
| Mutation analysis | 突变谱、克隆或变异功能分析 |
| Multi-omic integration | 多层组学联合建模 |
| Pathway enrichment | 通路富集与功能注释 |
| Differential expression | 差异表达 |
| Clustering | 聚类与亚群识别 |
| Predictive modeling | 监督式预测 |
| Cell-composition analysis | 细胞成分估计 / 去卷积 |
| Survival analysis | 生存分析 |
| Chromatin profiling | 染色质可及性 / 表观组学 profiling |
| Signature scoring | 基因签名打分 |
| Longitudinal analysis | 纵向 / 时间序列分析 |
| Cross-cohort comparison | 队列间比较 |
| GWAS–eQTL colocalization | GWAS-eQTL 共定位 |
| T-cell receptor repertoire analysis | TCR repertoire 分析 |
| Co-expression network construction | 共表达网络构建 |
| Cell–cell communication inference | 细胞通讯推断 |

### 扩展原则

Medge-bench 不宜只按“方法名”扩容，而应该按 **任务的输入结构、核心推断对象、常见错误模式和复现实操负担** 来扩容。换句话说，判断一种任务是否值得单列，不是看它是否“用了新技术”，而是看它是否改变了 agent 的基本推理单元。例如：

- 空间组学把“样本”变成了 **带坐标和组织上下文的点 / 区域 / 邻域 / 3D 体素**。
- 长读长把“基因表达”变成了 **isoform、外显子-连接、剪接位点和等位特异转录本**。
- 液体活检把“变异检测”扩展为 **fragment length、end motifs、核小体 footprint、甲基化和 tissue-of-origin**。
- 药物反应建模把“关联分析”升级为 **带处方时间、基线值、随访窗口、依从性、适应证偏倚和纵向混杂** 的因果近邻问题。
- 历龄时钟把“预测年龄”升级成 **功能性衰老表型与免疫 / 炎症 / 生存终点的联动建模**。

## Medge-bench 新增任务类型体系

下面给出建议新增的 12 类任务。命名上故意保持“analysis task”而不是“assay name”，避免把 CITE-seq / CODEX / cfMeDIP-seq 之类技术名误当任务名。

| New task type | 一句话定义 | 典型分析问题 | 常见数据格式 | 常用工具/包 | 常见陷阱 | 代表性论文 |
|---|---|---|---|---|---|---|
| **Spatial niche and microregion modeling** | 从空间表达与组织坐标中识别组织域、邻域、边界和微区，并量化其与表型 / 预后的关系 | 例如在多癌种样本中，从 Visium + snRNA-seq + CODEX 重建 2D/3D spatial subclones 与 immune hot/cold neighbourhoods。 | `.h5ad`, `.mtx`, `spatial/`, TIFF/OME-TIFF, segmentation masks | Seurat, Scanpy, Squidpy, Giotto, RCTD/CARD/cell2location | 把坐标忽略成“普通表达矩阵”；把 spot 当作单细胞；忽视组织边界和切片批次效应 | *Tumour evolution and microenvironment interactions in 2D and 3D space*, Nature 2024, DOI `10.1038/s41586-024-08087-4`; *Integrative spatial analysis reveals a multi-layered architecture of glioblastoma*, Cell 2024, DOI `10.1016/j.cell.2024.03.029`.  |
| **Spatial proteogenomic biomarker discovery** | 联合空间蛋白 / 空间转录组建立可解释的 response / resistance signature | 例如在 NSCLC 中，用空间蛋白和 compartment transcriptomics 构建 immunotherapy response / resistance signatures。 | OME-TIFF, per-cell CSV/Parquet, GeoMx DSP tables, `.h5ad` | QuPath, MCMICRO, scimap, Seurat, survival models, LASSO-Cox | 把空间蛋白 marker 当普通 bulk abundance；错误地在 ROI 层面和 patient 层面混用统计单位 | *Spatial signatures for predicting immunotherapy outcomes using multi-omics in non-small cell lung cancer*, Nat Genet 2025, DOI `10.1038/s41588-025-02351-7`; *Spatial proteomics identifies JAKi as treatment for a lethal skin disease*, Nature 2024, DOI `10.1038/s41586-024-08061-0`.  |
| **Histology-to-molecular translation** | 直接从 H&E / whole-slide image 预测空间蛋白、分子亚型或转录特征，并与真实分子数据融合 | 例如把 H&E 映射成“virtual spatial proteomics”，再用于 NSCLC 预后与 ICI 反应预测。 | `.svs`, `.ndpi`, `.tiff`, tile HDF5/NPY, matched `.h5ad` / proteomics tables | QuPath, TIAToolbox, MONAI, PyTorch, pathology foundation models | 训练/验证切分发生 slide leakage；把 tile 级指标误当 patient 级结论；忽略 stain/scanner domain shift | *AI-enabled virtual spatial proteomics from histopathology for interpretable biomarker discovery in lung cancer*, Nat Med 2026, DOI `10.1038/s41591-025-04060-4`; *Hist2Cell: Deciphering fine-grained cellular architectures from histology images using spatial transcriptomics*, Cell Genomics 2025.  |
| **Single-cell perturbation transcriptomics** | 在单细胞尺度上分析 CRISPR perturbation 对细胞状态和基因程序的影响 | 例如在体内 Perturb-seq 中解析细胞类型特异的转录网络；或用 Perturb-seq 分析 alternative polyadenylation 的调控。 | `fastq`, feature-barcode H5/MTX, sgRNA assignment tables, `.h5ad` | mixscape/Seurat, Scanpy, scvi-tools, perturbation pipelines, GLM/DE frameworks | sgRNA assignment 错误；把未感染细胞当对照；忽略 MOI、多重扰动和细胞状态基线差异 | *Massively parallel in vivo Perturb-seq reveals cell-type-specific transcriptional networks in cortical development*, Cell 2024, DOI `10.1016/j.cell.2024.04.050`; *Multiplexed single-cell characterization of alternative polyadenylation by Perturb-seq*, Cell 2024.  |
| **Perturb-multiome regulatory inference** | 将 CRISPR 扰动与 RNA+ATAC 等多模态 readout 联合建模，以定位调控网络和因果元件 | 例如通过 perturb-multiome 同时恢复三个 readout，识别 disease-associated variant 富集的 TF network。 | `fragments.tsv.gz`, `h5mu`, `h5ad`, peak/gene matrices | ArchR, Signac, Muon, scvi-tools, GLUE | 把 RNA 和 ATAC 当作独立任务做“后拼接”；峰-基因配对过度自由；把 motif enrichment 误解为因果 | *Transcription factor networks disproportionately enrich for disease-associated variants through perturb-multiome*, Science 2025.  |
| **Paired single-cell multi-omic genotype–phenotype integration** | 对同一细胞同时利用多模态信息，重建克隆、调控状态和表型耦合 | 例如在白血病中联合 CITE-seq / multiome 追踪 genetic subclone 与 immunophenotype。 | `h5mu`, `h5ad`, `loom`, fragments, ADT tables | Seurat + Signac, Muon, totalVI / multiVI, clone inference tools | 把 batch correction 做成 biology erasure；把抗体 panel 限制误当成“全表型”；忽略 clone-aware split | *Single-cell multiomics analysis reveals dynamic clonal architecture...*, Nat Genet 2024, DOI `10.1038/s41588-024-01999-x`; *Chinese Immune Multi-Omics Atlas*, Science 2026, DOI `10.1126/science.adt3130`.  |
| **Long-read isoform and splicing genetics** | 用 PacBio / Nanopore 级别的全长转录本解析 isoform、novel transcript 和 sQTL 机制 | 例如在人类小胶质细胞中构建 isoform atlas，并把病种风险位点映射到 specific splice usage。 | `fastq`, `bam`, `pod5/fast5`, GTF/GFF3, SQANTI tables | minimap2, Iso-Seq, FLAIR, TALON, StringTie2, SQANTI3, bambu | 用 gene-level count 代替 isoform-level inference；忽略 read-length / coverage 偏倚；novel isoform 质量控制不足 | *Long-read RNA sequencing atlas of human microglia isoforms elucidates disease-associated genetic regulation of splicing*, Nat Genet 2025, DOI `10.1038/s41588-025-02099-0`; *Long-read sequencing for 29 immune cell subsets reveals...*, Nat Commun 2024, DOI `10.1038/s41467-024-48615-4`.  |
| **Synchronized long-read multi-ome diagnosis** | 在同一次长读长测序中联立 genome / methylome / chromatin / transcriptome，解析复杂致病机制 | 例如利用 synchronized long-read 解析平衡易位导致的 fusion transcript、enhancer adoption 与异常 X inactivation。 | long-read `bam/fastq`, methylation calls, accessibility tracks, full-length transcript tables | minimap2, phasing tools, methylation callers, Fiber-seq / FIRE | 只看 structural variant 本身，不做 allele-specific 和跨组学验证；把机制解释停留在“看到断点” | *Synchronized long-read genome, methylome, epigenome and transcriptome profiling resolve a Mendelian condition*, Nat Genet 2025, DOI `10.1038/s41588-024-02067-0`.  |
| **cfDNA fragmentomics and liquid-biopsy deconvolution** | 从 cfDNA 的长度分布、端点模式、核小体 footprint、甲基化或全基因组特征推断癌症与 tissue of origin | 例如用 WGS-derived multidimensional cfDNA fragmentomics 做 multi-cancer early detection 和来源预测。 | `fastq`, `bam/cram`, fragment BED, BigWig/coverage tracks, methylation matrices | GATK/bwa, mosdepth, ichorCNA, custom fragmentomics feature extraction, ML classifiers | 把 ctDNA variant calling 经验机械套用到 fragmentomics；训练/验证病例构成不匹配；把 case-control 信号误当筛查性能 | *Early detection of multiple cancer types using multidimensional cell-free DNA fragmentomics*, Nat Med 2025, DOI `10.1038/s41591-025-03735-2`; *Cell-free DNA testing for the detection and prognosis of pancreatic cancer*, Nat Commun 2025, DOI `10.1038/s41467-025-61890-z`.  |
| **Pharmacogenomic drug-response modeling** | 把基因型、处方、基线指标和随访表型联合起来，建模真实世界药物反应 | 例如在 UK Biobank + All of Us 中对 statin / metformin / antihypertensive 反应做 GWAS、rare-variant burden 和 PRS 分析。 | `vcf/bgen/plink`, EHR tables, prescriptions CSV/Parquet, GWAS summary stats | PLINK2, REGENIE, Hail, Cox/linear mixed models | 错把基线调整当“更科学”；忽略新用药者定义、适应证混杂、依从性和时间窗偏差 | *Leveraging large-scale biobank EHRs to enhance pharmacogenetics of cardiometabolic disease medications*, Nat Commun 2025, DOI `10.1038/s41467-025-58152-3`; *Clinical impact of pharmacogenetic risk variants in a large...*, Nat Commun 2025.  |
| **Epigenomic clock and functional aging modeling** | 从 DNA methylation / multi-omics 构建功能性衰老表型，而不是只预测 chronological age | 例如构建 intrinsic-capacity clock，并检验其与死亡、免疫炎症和生活方式的关系。 | IDAT / beta matrix, covariate tables, survival outcomes | minfi, ChAMP, ENmix, glmnet, Cox models | 忽视免疫细胞组成变化；把年龄预测误认为生物学机制；过度使用 chronAge 作为唯一标尺 | *A blood-based epigenetic clock for intrinsic capacity predicts mortality and is associated with clinical, immunological and lifestyle factors*, Nat Aging 2025, DOI `10.1038/s43587-025-00883-5`; *Conserved epigenetic hallmarks of T cell aging...*, Nat Aging 2024.  |
| **Microbiome–host multi-omics integration** | 将微生物组成 / 基因组变异 / 代谢物与宿主免疫和临床结局联合建模 | 例如在 pan-cancer immunotherapy 中联立 gut microbial communities 与 metabolites 构建 response model。 | metagenomic `fastq`, taxonomic / functional tables, metabolomics matrices, host transcriptomics | QIIME2, MetaPhlAn, HUMAnN, phyloseq, mixOmics, MOFA+ | 污染控制不足；把 compositional effect 当真实 abundance；忽视饮食、抗生素和队列偏差 | *Interplay between gut microbial communities and metabolites modulates pan-cancer immunotherapy responses*, Cell Metab 2025, DOI `10.1016/j.cmet.2024.12.013`; *Biodiversity and biogeography of the multi-kingdom cancer microbiome*, Cell 2026.  |
| **Structure-informed protein function analysis** | 用蛋白结构预测、DMS 或实验结构约束来解释变异 / 功能而非只做序列注释 | 例如将 deep mutational scanning 与结构模型结合解释 GPCR 激活残基；或把 AlphaFold 与实验片段拼接整合 | PDB/mmCIF, FASTA, DMS count tables, variant matrices | AlphaFold/ESM, FoldX/Rosetta, Enrich2, dms_tools2 | 把结构置信度误当功能证据；忽略 conformational state；把 in silico 结果直接外推到病理结论 | *Molecular basis of proton sensing by G protein-coupled receptor GPR68*, Cell 2025; *Unmasking AlphaFold to integrate experiments and ...*, Nat Commun 2024, DOI `10.1038/s41467-024-52951-w`.  |

### Medge-bench 任务类型汇总表

建议的 Medge-bench 总表可以组织成 **17 个 legacy task + 12 个新增 task = 29 个任务类型**。其中，legacy 部分覆盖经典统计、单细胞常规分析和分子组学关联；新增部分则覆盖 **空间-组织层、图像-分子层、长读长-isoform 层、液体活检层、真实世界药物反应层和功能性衰老层**。这样做的收益不是“任务变多”，而是 benchmark 的 **输入对象分布、常见失败模式分布和中间推理对象分布** 变得更接近 2024–2026 的真实文献。

## 高置信正样本候选清单

下面先给出 **已核验高置信种子池**。这些条目满足两个条件：一是论文元数据已核验；二是数据/代码可得性已经从论文页或数据可用性声明中确认。它们更适合直接进入 Medge-bench 的第一批任务构建。

### 已核验高置信种子池

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---|---|---|---|---|---|---|---|---|
| Spatial proteomics identifies JAKi as treatment for a lethal skin disease | 10.1038/s41586-024-08061-0 | Nature | 2024 | Spatial proteogenomic biomarker discovery | Immunology / dermatology | PRIDE `PXD044477`; BioImage Archive `S-BSST1430` | Yes | 困难 | 是 | 典型“空间蛋白→机制→治疗靶点”任务，且公开数据直接可取。  |
| Tumour evolution and microenvironment interactions in 2D and 3D space | 10.1038/s41586-024-08087-4 | Nature | 2024 | Spatial niche and microregion modeling | Oncology | HTAN dbGaP `phs002371.v3.p1` + HTAN DCC Portal | Partial | 困难 | 是 | 同时具备 Visium、snRNA-seq、CODEX、WES 与 3D reconstruction，极适合构造多步任务。  |
| Spatial signatures for predicting immunotherapy outcomes using multi-omics in non-small cell lung cancer | 10.1038/s41588-025-02351-7 | Nature Genetics | 2025 | Spatial proteogenomic biomarker discovery | Oncology / immunotherapy | GEO `GSE271689`, `GSE221733`; LuCA Zenodo | Yes | 困难 | 是 | 可以拆成 signature learning、跨队列验证、空间 compartment 解释三类子任务。  |
| AI-enabled virtual spatial proteomics from histopathology for interpretable biomarker discovery in lung cancer | 10.1038/s41591-025-04060-4 | Nature Medicine | 2026 | Histology-to-molecular translation | Oncology / lung cancer | TCGA GDC; NLST TCIA; PLCO controlled access; in-house sensitive datasets | Partial | 困难 | 是 | 这是“图像→分子→临床终点”的标准长链任务，错误空间很大。  |
| Long-read RNA sequencing atlas of human microglia isoforms elucidates disease-associated genetic regulation of splicing | 10.1038/s41588-025-02099-0 | Nature Genetics | 2025 | Long-read isoform and splicing genetics | Neuroscience / neurodegeneration | Synapse, EGA `EGAD00001005736`, NIAGADS `ng00105`, GEO `GSE240907`, Zenodo | Yes / Partial | 困难 | 是 | 极适合构造 isoform-level QTL、novel isoform QC、疾病位点解释任务。  |
| Synchronized long-read genome, methylome, epigenome and transcriptome profiling resolve a Mendelian condition | 10.1038/s41588-024-02067-0 | Nature Genetics | 2025 | Synchronized long-read multi-ome diagnosis | Rare disease genetics | BioProject `PRJNA1124997`; dbGaP UDN controlled; Zenodo | Partial | 困难 | 是 | 适合测试 agent 是否能把断点、甲基化、转录异常和等位状态整合成单一机制解释。  |
| Leveraging large-scale biobank EHRs to enhance pharmacogenetics of cardiometabolic disease medications | 10.1038/s41467-025-58152-3 | Nature Communications | 2025 | Pharmacogenomic drug-response modeling | Cardiometabolic | UK Biobank; All of Us; GWAS Catalog `GCST90455589-GCST90455608` | Partial | 困难 | 是 | 该文对 baseline adjustment、新用药者定义、纵向偏差有明确讨论，非常适合“陷阱任务”。  |
| A blood-based epigenetic clock for intrinsic capacity predicts mortality and is associated with clinical, immunological and lifestyle factors | 10.1038/s43587-025-00883-5 | Nature Aging | 2025 | Epigenomic clock and functional aging modeling | Aging / general medicine | INSPIRE-T controlled; FHS dbGaP `phs000007` | Partial | 中等偏难 | 是 | 非常适合测试 cell-composition confounding、survival endpoint 和 aging clock 的解释边界。  |
| Early detection of multiple cancer types using multidimensional cell-free DNA fragmentomics | 10.1038/s41591-025-03735-2 | Nature Medicine | 2025 | cfDNA fragmentomics and liquid-biopsy deconvolution | Oncology | Geneseeq research data portal | Partial | 困难 | 是 | 代表了“cfDNA 不止看变异”的新范式，可拆分为 feature engineering、class imbalance、TOO prediction 等子任务。  |

### 扩展候选队列

下面这些条目具有较高价值，但本轮没有逐篇把 accession / 数据声明完全抽到“可直接建 benchmark”的粒度，因此更适合作为第二批核验队列。

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---|---|---|---|---|---|---|---|---|
| Integrative spatial analysis reveals a multi-layered architecture of glioblastoma | 10.1016/j.cell.2024.03.029 | Cell | 2024 | Spatial niche and microregion modeling | Glioma | 需二次抽取 | 待核验 | 困难 | 是 | 典型空间转录组 + 空间蛋白多层融合案例。  |
| Massively parallel in vivo Perturb-seq reveals cell-type-specific transcriptional networks in cortical development | 10.1016/j.cell.2024.04.050 | Cell | 2024 | Single-cell perturbation transcriptomics | Neuroscience / development | 需二次抽取 | 待核验 | 困难 | 是 | 体内 Perturb-seq 任务对 guide assignment、cell-state 和效应归因要求很高。  |
| Single-cell multiomics analysis reveals dynamic clonal architecture … | 10.1038/s41588-024-01999-x | Nature Genetics | 2024 | Paired single-cell multi-omic genotype–phenotype integration | Hematology / oncology | 需二次抽取 | 待核验 | 困难 | 是 | 非常适合 clone-aware integration 任务。  |
| Chinese Immune Multi-Omics Atlas | 10.1126/science.adt3130 | Science | 2026 | Paired single-cell multi-omic genotype–phenotype integration | Immunology | 需二次抽取 | 待核验 | 困难 | 是 | population-scale immune 多组学图谱，适合调控网络与 cross-population comparison。  |
| Kidney multiome-based genetic scorecard reveals … | 10.1126/science.adp4753 | Science | 2025 | Paired single-cell multi-omic genotype–phenotype integration | Nephrology | 需二次抽取 | 待核验 | 困难 | 是 | 利用 single-nucleus multiome 连接遗传信号与细胞类型。  |
| Long-read sequencing for 29 immune cell subsets reveals … | 10.1038/s41467-024-48615-4 | Nature Communications | 2024 | Long-read isoform and splicing genetics | Immunology | 需二次抽取 | 待核验 | 中等偏难 | 是 | immune-cell isoform 注释资源价值很高。  |
| Mapping glioblastoma's isoform diversity using long-read … | 10.1038/s41467-026-72258-2 | Nature Communications | 2026 | Long-read isoform and splicing genetics | Glioblastoma | 需二次抽取 | 待核验 | 困难 | 是 | 单细胞长读长 isoform 图谱，极适合高级任务。  |
| Cell-free DNA testing for the detection and prognosis of pancreatic cancer | 10.1038/s41467-025-61890-z | Nature Communications | 2025 | cfDNA fragmentomics and liquid-biopsy deconvolution | Pancreatic cancer | 需二次抽取 | 待核验 | 中等偏难 | 是 | 早筛 + 预后双终点，适合 binary 与 survival 复合任务。  |
| Fragmentomic liquid biopsy enables early breast cancer screening | 10.1038/s41467-026-70204-w | Nature Communications | 2026 | cfDNA fragmentomics and liquid-biopsy deconvolution | Breast cancer | 需二次抽取 | 待核验 | 困难 | 是 | 多中心 case-control 设计，适合泛化和偏移鲁棒性任务。  |
| Interplay between gut microbial communities and metabolites modulates pan-cancer immunotherapy responses | 10.1016/j.cmet.2024.12.013 | Cell Metabolism | 2025 | Microbiome–host multi-omics integration | Oncology / immunotherapy | 需二次抽取 | 待核验 | 困难 | 是 | 典型“菌群 + 代谢物 + 临床反应”整合分析。  |
| Body-wide multi-omic counteraction of aging with GLP-1R agonism | 10.1016/j.cmet.2025.10.014 | Cell Metabolism | 2025 | Metabolomics-centered multi-omics integration | Aging / metabolism | 需二次抽取 | 待核验 | 中等偏难 | 否 | 适合做 intervention-aware multi-omics integration。  |
| Unmasking AlphaFold to integrate experiments and … | 10.1038/s41467-024-52951-w | Nature Communications | 2024 | Structure-informed protein function analysis | General biology / structural biology | 需二次抽取 | 待核验 | 中等偏难 | 否 | 适合作为“结构预测 + 实验约束整合”类任务。  |

### 当前清单的统计摘要

如果只看上面的“已核验高置信种子池”，当前已经覆盖了 **空间组学、空间蛋白组学、图像-分子融合、长读长 isoform、多组学诊断、cfDNA fragmentomics、药物反应药理基因组学、aging clock** 八个高价值方向；疾病领域以 **肿瘤学** 为主，同时覆盖神经退行、罕见病、心代谢和衰老。这个分布与构建 benchmark 的实用目标是匹配的：先优先捕捉“新范式、高失败率、高区分度”的任务，而不是平均撒网。

一个非常关键的标注原则是：**“可申请访问”与“即时公开下载”不能合并记为 Yes。** 例如 INSPIRE-T / FHS、UK Biobank / All of Us、HTAN dbGaP / UDN dbGaP 都属于 controlled access；这类数据对 benchmark reproducibility 的影响很大，应该在 Medge-bench 中单独标成 `Partial` 或 `Controlled`，而不是与 GEO / PRIDE / Zenodo 混为一类。

## PubPeer 负样本可行性与初筛现状

本轮不建议直接输出“25 篇 PubPeer 负样本终表”。原因很具体：当前环境可以稳定确认 **PubPeer 页面存在**，但很难稳定提取 **评论正文、作者回复、争议焦点和证据链**；如果在这种前提下给出“Issue Summary / Trap Design Idea”，很容易把模糊争议写成确定结论。对 benchmark 来说，这种误报比漏报更危险。

当前能高置信确认的只是“存在可作为负样本候选的 PubPeer 页面”。例如，*Dissecting Immune Circuits by Linking CRISPR-Pooled Screens with Single-Cell RNA-Seq* 在 PubPeer 上有独立页面，页面可确认 DOI 为 `10.1016/j.cell.2016.11.039`；维基归档表还记录了该条目存在 4 条评论。但由于评论正文在当前环境中不可可靠抓取，本报告不进一步概括其问题类型，以避免幻觉式 summarization。

因此，关于用户提出的 “25 篇 PubPeer 负样本是否可行”，结论是：**可行，但需要半人工核验，不适合在当前机器可读条件下直接批量生成。** 更稳妥的做法是把负样本采集标准提高为三联条件：`有 PubPeer 实质讨论 + 评论点可由原文/补充材料/更正声明交叉印证 + 数据仍可用于复现实验`。只满足第一条不应直接入库。

## 可行性评估与优先级

从论文供给看，**论文充足** 的类型主要有四类。第一类是空间组学及其变体，包括空间 transcriptomics、空间 proteomics、空间 biomarker 和 3D spatial reconstruction；Nature / Nature Genetics / Nature Medicine / Cell 在 2024–2026 已经连续出现高影响力案例。第二类是数字病理与分子融合，尤其是 H&E 到分子特征或虚拟空间蛋白的映射。第三类是 cfDNA / liquid biopsy，尤其是从 variant-centric 走向 fragmentomics / methylome / WGS-derived feature space。第四类是药物反应和真实世界多组学药理基因组学，特别是大样本 biobank + EHR 设计。

**中等充足** 的类型包括长读长 isoform / splicing、paired single-cell multiome integration、aging clock / functional aging 和 microbiome–host multi-omics。它们的论文数量明显上升，但真正适合做“可独立复现的 benchmark task”的文章比表面上少，因为很多论文要么依赖专有分析流水线，要么数据访问是混合状态，要么任务太靠近“资源图谱”而不是“单次分析问题”。

**相对稀缺** 的类型有两类。其一是 perturb-multiome / CRISPR + ATAC + RNA 这类高阶扰动整合任务：论文很前沿，但真正能拆成低歧义 benchmark 题的文章数量还不多。其二是 structure-informed protein function analysis：虽然结构预测论文很多，但“同时具备公开实验数据、清晰可复现分析流程、并且可自然转成生物医学 data-analysis 任务”的 CNS 论文仍偏少。

对于 Medge-bench 的构建优先级，建议如下。**最高优先级** 应是 spatial niche / spatial proteogenomics / histology-to-molecular / cfDNA fragmentomics / pharmacogenomic drug response，因为这些任务同时满足三点：文献供给足、路径长、agent 容易犯错。**第二优先级** 是 long-read isoform / synchronized long-read multi-ome / paired single-cell multiome / aging clock，因为它们对 agent 的“数据结构意识”和“机制解释能力”要求高，但样本池略小。**第三优先级** 才是 microbiome–host multi-omics、metabolomics-centered integration 和 structure-informed protein function analysis，这些方向很重要，但对当前 benchmark 的首批稳定落地不如前两层。

关于用户特别关心的 “175 篇 CNS 正样本 + 25 篇 PubPeer 负样本是否可行”，本报告的判断是：**175 篇正样本是可行的，25 篇负样本只有在引入半人工 PubPeer 复核后才可行。** 正样本之所以可行，是因为高影响力期刊在 2024–2026 的空间组学、液体活检、病理 AI、多模态单细胞和长读长方向已经形成稳定供稿；负样本之所以不能直接自动化完成，是因为“有 PubPeer 页面”不等于“已经形成可用于 benchmark 的清晰错误类型”。

## 开放问题与限制

本轮没有把正样本扩展到用户目标的 175 篇终版清单，原因不是缺论文，而是要把每一篇都核验到 **标题、DOI、数据源、可用性状态、陷阱适配性** 的精度，需要明显更多的逐篇抽取。当前列表更适合作为 **高置信种子池**。

本轮也未能高置信标记“是否已被 BiomniBench-DA 的 21 篇源论文使用”，因为公开可见的 BiomniBench 页面和预印本文本能确认其含有 100 个任务、17 个任务类型，但没有在可机器读取层面给出完整、结构化的源论文列表。因此，这一字段当前应统一标成 `Unknown`，直到拿到 BiomniBench-DA 的源论文表为止。

最后，一个实践上很重要的限制是：Medge-bench 若追求“真实科研场景”，就必须接受很多高价值队列并非完全开放下载，而是 **controlled access**。这并不意味着不能做 benchmark，但意味着需要在数据层面明确区分 `Open`、`Controlled`、`Partial` 三种模式，并相应设计 benchmark 发布形式，例如公开提供衍生矩阵、最小工作子集或容器化结果检查脚本，而不是只写一个笼统的 `Yes/No`。