# Medge-bench 任务体系与高置信候选论文种子清单

## 执行摘要

公开摘要显示，BiomniBench-DA 以 100 个数据分析任务、17 个任务类型为基础构建评测集；在此之上，若要把 Medge-bench 做成更能代表 2024–2026 年生物医学数据分析前沿的 Agent benchmark，最值得新增的并不是“再多几个传统统计任务”，而是那些在数据形态、推断目标、误差模式和工具链上都已经明显脱离传统 RNA-seq / bulk-omics 时代范式的任务：空间多模态、病理—分子跨模态翻译、Perturb-seq / 空间 CRISPR、cfDNA fragmentomics、长读长异构体分析、宿主—微生物跨层整合、单细胞/空间代谢组、老化时钟、结构—功能整合、以及谱系—状态耦合。它们在主流 CNS 及高影响子刊中已经形成稳定论文流，且多数论文同时具备公开数据、可复算分析链和明确的“Agent 易错点”。 citeturn2search12turn31view0turn31view1turn31view2turn33view0turn31view3turn33view4turn31view6turn37view3turn31view9turn35view8turn33view9

本批次优先产出“高置信、可落地”的种子集，因此策略上宁可少，也不凑数。结果是：先把 Medge-bench 的任务体系从 17 类扩展到 **29 类**，其中新增 **12 类**；再给出 **34 篇高置信 CNS 正样本**，全部来自 2021–2026 年、且大多有明确的数据可得性说明和可抽取为独立分析任务的流程。这个批次明显偏向“难题型”，因为目的是为 LLM Agent 设计真正能拉开差距的任务，而不是补齐最容易的传统基线。 citeturn32view0turn32view1turn32view2turn34view0turn34view1turn34view4turn36view4turn36view7turn38view0turn38view1

负样本方面，**25 篇 PubPeer 负样本在原则上是可行的**，但本会话中 PubPeer 个体讨论页的深链索引与检索不稳定，无法像期刊官网那样 DOI 级稳定抓取，因此这批次不输出“伪精确”的 25 篇正式表，而是给出可行性判断与后续采集策略边界：要得到高置信负样本，必须做“按 DOI 逐篇回填 PubPeer 页面 + 期刊文章 + 数据可得性”的专门采集，而不是依赖普通搜索引擎索引。PubPeer 首页本身说明了其以 DOI / PMID 为检索入口；同时，外部研究诚信报道也显示，PubPeer 评论经常先于更正、撤稿或表达关切出现。 citeturn19view0turn26search1turn29search7turn29search13

## 任务类型体系

### BiomniBench-DA 的既有基础类型

下表沿用用户给出的 17 类作为 base taxonomy；公开摘要也说明 BiomniBench-DA 的任务总量为 100、任务类型为 17。 citeturn2search12

| 既有类型 | 简要说明 |
|---|---|
| Association testing | 变量/分子/表型之间的统计关联检验 |
| Mutation analysis | 突变负荷、突变谱、驱动改变及其下游分析 |
| Multi-omic integration | 多组学联合表征与联合聚类/解释 |
| Pathway enrichment | 通路富集、基因集富集、功能解释 |
| Differential expression | 条件间差异表达 |
| Clustering | 样本/细胞无监督分群 |
| Predictive modeling | 风险预测、分类、回归 |
| Cell-composition analysis | 细胞组成估计与去卷积 |
| Survival analysis | 生存终点与风险建模 |
| Chromatin profiling | ATAC/ChIP 等染色质层分析 |
| Signature scoring | 预定义 signature / module 的打分 |
| Longitudinal analysis | 纵向/时间序列追踪 |
| Cross-cohort comparison | 队列间复现、异质性和转移 |
| GWAS–eQTL colocalization | 共定位与变异—表达联系 |
| T-cell receptor repertoire analysis | TCR 克隆、扩增、谱系特征 |
| Co-expression network construction | 共表达网络构建与模块化 |
| Cell–cell communication inference | 配体—受体/细胞互作推断 |

### Medge-bench 建议新增任务类型

下表只列 **BiomniBench-DA 未显式覆盖、且在 2024–2026 年 CNS 论文中已经形成稳定分析范式** 的新增类型。为了保证可评测性，任务定义强调的是“分析对象—输入输出—错误模式”三者是否与旧任务发生本质变化，而不是是否能牵强地塞回原来的大类里。

| 新任务类型 | 一句话定义 | 典型分析问题与真实论文例子 | 常用数据格式 | 常用工具/包 | Agent 常见错误 | 代表论文 |
|---|---|---|---|---|---|---|
| **Spatial niche and tissue architecture analysis** | 在保留组织坐标的条件下识别空间域、细胞邻域、混合 spot 组成与 niche 特异程序。 | 例如：哪些巨噬细胞—T 细胞空间邻域对应 CRC 中的促肿瘤与抗肿瘤状态？`High-definition spatial transcriptomic profiling of immune cell populations in colorectal cancer` 给出了这类问题的直接范式。 | Visium/Visium HD 矩阵、Xenium/MERFISH 输出、h5ad、mtx、TIFF/OME-TIFF | Seurat, Scanpy, squidpy, Giotto, cell2location, Tangram, BayesSpace | 把 spot 当单细胞；忽略捕获面积与空间分辨率；把去卷积结果当“真值”；忽视相邻切片配准误差 | `Spatial transcriptomics reveals substantial heterogeneity in triple-negative breast cancer...` DOI **10.1038/s41467-024-54145-w**；`High-definition spatial transcriptomic profiling of immune cell populations in colorectal cancer` DOI **10.1038/s41588-025-02193-3** citeturn31view0turn32view0turn31view1turn32view1 |
| **Spatial multimodal co-registration and molecular cartography** | 将空间转录组、空间蛋白组、空间代谢组、病理图像或微生物原位信息在同一组织框架下对齐并联合推断。 | 例如：如何把损伤组织中的 Visium 表达、MSI 代谢物与形态学共同对齐，恢复局部损伤程序？MAGPIE 就是这类问题。 | h5ad、imzML/mzML、SVS/TIFF、ROI/GeoJSON、表型元数据 | scanpy, squidpy, scikit-image, ANTs, napari, cell2location, 自定义配准流程 | 误把连续切片当完美同位；忽略不同模态分辨率和 spot/ROI 尺度；将跨模态相关误读为同位生物过程 | `Spatially resolved integrative analysis of transcriptomic and metabolomic changes in tissue injury studies` DOI **10.1038/s41467-025-68003-w**；`A multi-omics spatial framework for host-microbiome dissection within the intestinal tissue microenvironment` DOI **10.1038/s41467-025-56237-7** citeturn35view4turn36view4turn35view5turn36view5 |
| **Histology-to-omics translation** | 由 H&E / WSI 直接预测空间表达、蛋白、细胞状态或病理微环境分子读出。 | 例如：能否仅凭病理切片恢复肺癌的空间蛋白标志物，并提高结局预测？HEX 给出代表性答案。 | SVS/NDPI/OME-TIFF、patch embedding、h5ad、paired ST/proteomics tables | PyTorch, MONAI, pathology foundation models, MIL, Scanpy | patch 泄漏造成假高分；按 patch 随机切分而非按患者切分；只看基因相关、不看空间一致性与外部泛化 | `A visual–omics foundation model to bridge histopathology with spatial transcriptomics` DOI **10.1038/s41592-025-02707-1**；`AI-enabled virtual spatial proteomics from histopathology...` DOI **10.1038/s41591-025-04060-4** citeturn35view0turn36view0turn31view2turn32view2 |
| **Single-cell regulatory multiome integration** | 联合 RNA+ATAC / multiome 等配对单细胞模态，重建细胞状态特异的转录因子、增强子—基因和调控网络。 | 例如：PTSD 脑组织中，哪些细胞类型的开放染色质与转录变化共同定义疾病 regulome？ | h5mu、h5ad、fragments.tsv.gz、peak matrix、loom | ArchR, Signac, Seurat v5, Harmony, muon, Cicero, SCENIC+ | 把 unpaired 数据强行按细胞一一对齐；忽视 donor effect；peak-gene link 过度调用；把 motif enrichment 当成因果 | `Single-cell transcriptomic and chromatin dynamics of the human brain in PTSD` DOI **10.1038/s41586-025-09083-y** citeturn37view1turn38view1 |
| **Perturbation-aware single-cell or spatial functional genomics** | 在 pooled CRISPRi/a / Cas9 screen 中，以单细胞或空间读出恢复扰动引起的因果分子程序。 | 例如：在 intact tissue 中，某个 knockout 如何同时改变细胞内转录程序与微环境互作？`Spatial perturb-seq` 正是这种“因果 + 空间”的新范式。 | FASTQ、guide/sgRNA count matrix、cellranger 输出、h5ad、CROP-seq tables、spatial matrices | MAGeCK, Seurat, Scanpy, mixscape, scvi-tools, 自定义 guide assignment | guide 归因错误；低 MOI / 多重感染未控制；把 composition shift 错当细胞内效应；单细胞 DE 与伪重复处理不当 | `In vivo single-cell CRISPR uncovers distinct TNF programmes in tumour evolution` DOI **10.1038/s41586-024-07663-y**；`Spatial perturb-seq: single-cell functional genomics within intact tissue architecture` DOI **10.1038/s41467-026-69677-6** citeturn33view1turn34view1turn33view0turn34view0 |
| **Liquid biopsy fragmentomics and cell-of-origin inference** | 从 cfDNA 的片段长度、末端 motif、核小体 footprint、甲基化和覆盖模式中推断组织来源、疾病状态或疗效。 | 例如：如何用 cfDNA 的核小体间距与参考单细胞转录组做 disease-agnostic 细胞来源推断？ | FASTQ/BAM/CRAM、BED、fragment table、methylation table | DELFI 类流程、ichorCNA、mosdepth、R/Python ML、methylation 工具链 | GC/长度偏倚校正错误；病例/批次泄漏；把肿瘤负荷和 tissue-of-origin 信号混淆 | `Cell type signatures in cell-free DNA fragmentation profiles reveal disease biology` DOI **10.1038/s41467-024-46435-0**；`DNA methylation and gene expression as determinants of genome-wide cell-free DNA fragmentation` DOI **10.1038/s41467-024-50850-8** citeturn31view3turn32view3turn37view2turn38view2 |
| **Long-read isoform and allele-specific transcript analysis** | 利用 PacBio / Nanopore 全长 reads 解析新异构体、剪接切换、等位特异表达和转录本结构。 | 例如：在免疫细胞子群中，哪些新的 disease-linked isoform 是短读长方案看不到的？ | long-read FASTQ/BAM、GTF/GFF3、BED12、isoform count table | minimap2, TALON, StringTie2, flair, SQANTI3, IsoQuant, bambu, Longcell | 用低深度长读长过度宣称新异构体；忽略平台错误率；barcode/UMI 恢复失败；把 paralog 混成 isoform | `Long-read sequencing for 29 immune cell subsets reveals disease-linked isoforms` DOI **10.1038/s41467-024-48615-4**；`Single cell and spatial alternative splicing analysis with Nanopore long read sequencing` DOI **10.1038/s41467-025-60902-2** citeturn33view4turn34view4turn33view6turn34view6 |
| **Host–microbiome multi-omics integration** | 联合微生物组成/功能与宿主转录、表观、代谢或空间信息，识别可解释的 host–microbe 模块。 | 例如：儿科 UC 中，哪组黏膜微生物 + 宿主 omics 能预测病程与复发？ | FASTQ、BIOM/TSV、表型表、mzML、h5ad | QIIME2, HUMAnN, MetaPhlAn, MaAsLin2, mixOmics, MOFA+, 网络分析 | 忽略 compositionality；低生物量污染；把共现当因果；不同 cohort 的技术批次覆盖宿主—微生物信号 | `Multi-omic integration of microbiome data for identifying disease-associated modules` DOI **10.1038/s41467-024-46888-3**；`Combining mucosal microbiome and host multi-omics data shows prognostic potential in paediatric ulcerative colitis` DOI **10.1038/s41467-025-62533-z** citeturn31view6turn32view6turn31view7turn32view7 |
| **Single-cell and spatial metabolomics integration** | 将质谱代谢组与单细胞状态、空间位置或表型信号联合起来，恢复代谢异质性和细胞互作。 | 例如：肿瘤细胞与巨噬细胞共培养时，哪些代谢活动在单细胞层面发生定向重塑？ | imzML/mzML、MassIVE/MetaboLights、图像 mask、h5ad | XCMS, MZmine, MetaboAnalyst, Python isotope tracing pipeline, scanpy | peak 对齐/注释歧义；零值误读；批次校正把真实代谢梯度抹平；把定性 feature 当定量证据 | `Dynamic single-cell metabolomics reveals cell-cell interaction between tumor cells and macrophages` DOI **10.1038/s41467-025-59878-w**；`Integrative single-cell metabolomics and phenotypic profiling reveals metabolic heterogeneity...` DOI **10.1038/s41467-025-57992-3** citeturn37view4turn38view4turn37view3turn38view3 |
| **Biological age and aging-clock modeling** | 用蛋白、甲基化、转录组或单细胞特征估计 chronological / biological age 及 age acceleration。 | 例如：哪些蛋白能组成跨人群泛化的 proteomic aging clock，并预测死亡/多病共存？ | cohort matrix、proteomics、methylation beta matrix、h5ad、长期随访表 | glmnet, Cox model, XGBoost/LightGBM, survival, scanpy | train/test cohort 泄漏；细胞组成和疾病负担未校正；把 age acceleration 直接当机制结论 | `Proteomic aging clock predicts mortality and risk of common age-related diseases in diverse populations` DOI **10.1038/s41591-024-03164-7**；`Single-cell immune aging clocks reveal inter-individual heterogeneity...` DOI **10.1038/s43587-025-00819-z** citeturn31view9turn32view9turn33view7turn34view7 |
| **Structure-informed protein variant and function integration** | 把蛋白结构先验与 DMS、临床变异或功能 readout 联合起来推断 variant mechanism / structure-function constraint。 | 例如：给定 missense variant，能否从序列、结构与相互作用背景判断其更像 GOF、LOF 还是 dominant-negative？ | PDB/mmCIF、FASTA、MaveDB 表、ClinVar/gnomAD 表 | AlphaFold DB, ESM/PLM, PyTorch Geometric, Rosetta/FoldX, Biopython | residue 编号对不上；把 pathogenicity 和 mechanism class 混为一谈；对动态蛋白只看静态结构 | `PreMode predicts mode-of-action of missense variants...` DOI **10.1038/s41467-025-62318-4**；`Deep-learning structure elucidation from single-mutant deep mutational scanning` DOI **10.1038/s41467-025-62261-4** citeturn35view8turn36view7turn35view9turn36view8 |
| **Clonal lineage–state coupling** | 将条形码、mtDNA、表观突变或系统发育与转录/染色质状态联合，推断克隆命运偏向及演化轨迹。 | 例如：在人类造血系统中，如何同时读出 cell state 与 genealogy，而不是只看某一个模态？ | BAM/VCF、mtDNA variant matrix、h5ad、tree table | Cassiopeia, CellTag, 系统发育包, scvi-tools, ArchR/Signac | 谱系 dropout；树不确定性被忽略；把 clone abundance 误读成 fitness；忽视 sampling bias | `Deciphering cell states and genealogies of human haematopoiesis` DOI **10.1038/s41586-024-07066-z**；`Multi-omic lineage tracing predicts the transcriptional, epigenetic and genetic determinants of cancer evolution` DOI **10.1038/s41467-024-51424-4** citeturn33view9turn34view9turn37view0turn38view0 |

### Medge-bench 的完整任务类型汇总

在任务体系设计上，更合理的做法不是推翻 BiomniBench-DA，而是把它视为“老世界的通用分析母表”，再把新世界中最具 Agent 区分度的任务并入。这样得到的 Medge-bench 汇总表如下。

| Task Type | Status |
|---|---|
| Association testing | Existing |
| Mutation analysis | Existing |
| Multi-omic integration | Existing |
| Pathway enrichment | Existing |
| Differential expression | Existing |
| Clustering | Existing |
| Predictive modeling | Existing |
| Cell-composition analysis | Existing |
| Survival analysis | Existing |
| Chromatin profiling | Existing |
| Signature scoring | Existing |
| Longitudinal analysis | Existing |
| Cross-cohort comparison | Existing |
| GWAS–eQTL colocalization | Existing |
| T-cell receptor repertoire analysis | Existing |
| Co-expression network construction | Existing |
| Cell–cell communication inference | Existing |
| Spatial niche and tissue architecture analysis | **New** |
| Spatial multimodal co-registration and molecular cartography | **New** |
| Histology-to-omics translation | **New** |
| Single-cell regulatory multiome integration | **New** |
| Perturbation-aware single-cell or spatial functional genomics | **New** |
| Liquid biopsy fragmentomics and cell-of-origin inference | **New** |
| Long-read isoform and allele-specific transcript analysis | **New** |
| Host–microbiome multi-omics integration | **New** |
| Single-cell and spatial metabolomics integration | **New** |
| Biological age and aging-clock modeling | **New** |
| Structure-informed protein variant and function integration | **New** |
| Clonal lineage–state coupling | **New** |

## 高置信论文清单

### CNS 正样本种子集

下面这份表是**本批次的高置信种子集**，共 **34 篇**。考虑到篇幅与核验成本，这一批刻意优先选取了“新增任务类型”的论文，而没有把 BiomniBench-DA 已覆盖的老任务大规模回填进来。`Estimated Difficulty` 与 `Trap Suitability` 是本次调研的人工评估标签，不是论文作者原文表述。

**Spatial niche and tissue architecture analysis**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Spatial transcriptomics reveals substantial heterogeneity in triple-negative breast cancer with potential clinical implications | 10.1038/s41467-024-54145-w | Nature Communications / 2024 | Oncology | EGA **EGAS50000000475** | Partial | Hard | Yes | 92 例 TNBC 的空间转录组与病理联合分析链条完整，适合拆成空间域识别、细胞组成与临床解释三类任务。 citeturn31view0turn32view0 |
| High-definition spatial transcriptomic profiling of immune cell populations in colorectal cancer | 10.1038/s41588-025-02193-3 | Nature Genetics / 2025 | Oncology | 10x dataset + GEO **GSE280318** | Yes | Hard | Yes | 兼具高分辨率空间 profiling、免疫细胞 niche、验证实验三段式流程，是空间 Agent 任务的优选。 citeturn31view1turn32view1 |
| Multimodal single cell-resolved spatial proteomics reveal pancreatic tumor heterogeneity | 10.1038/s41467-024-54438-0 | Nature Communications / 2024 | Oncology | iProX **IPX0005555000**, ProteomeXchange **PXD038882**, BioStudies **S-BIAD1424**, GEO **GSE129455** | Yes | Hard | Yes | 把空间蛋白组、mIHC、单细胞参考与去卷积连成闭环，特别适合构造“配准/细胞类型/功能解释”复合陷阱。 citeturn39view0turn40view0 |

**Spatial multimodal co-registration and molecular cartography**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Integrated histopathology, spatial and single cell transcriptomics resolve cellular drivers of early and late alveolar damage in COVID-19 | 10.1038/s41467-025-56473-x | Nature Communications / 2025 | Infectious / Respiratory | EGA **EGAS00001004442**, **EGAS00001004441**, **EGAS00001005817** + multiple public GEO/EGA studies | Partial | Hard | Yes | 把 histopathology、spatial WTA 与多研究单细胞 atlas 结合，是“跨队列 + 跨模态 + 组织病理分层”难题的理想模板。 citeturn41view0turn42view0 |
| Spatially resolved integrative analysis of transcriptomic and metabolomic changes in tissue injury studies | 10.1038/s41467-025-68003-w | Nature Communications / 2026 | General Biology | GEO **GSE267904**, BioStudies **S-BSST1409**, MetaboLights **MTBLS13445** | Yes | Hard | Yes | 同一组织框架下的 transcriptome–metabolome 配准极具代表性，尤其适合考查 Agent 是否混淆“配准误差”和“生物差异”。 citeturn35view4turn36view4 |
| A multi-omics spatial framework for host-microbiome dissection within the intestinal tissue microenvironment | 10.1038/s41467-025-56237-7 | Nature Communications / 2025 | GI / Inflammation | Zenodo record **14345113** + source data | Yes | Hard | Yes | 宿主与微生物的原位空间整合是典型新范式，容易诱发“相关≠互作”“空间共位≠机制”的错误。 citeturn35view5turn36view5 |

**Histology-to-omics translation**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| A visual–omics foundation model to bridge histopathology with spatial transcriptomics | 10.1038/s41592-025-02707-1 | Nature Methods / 2025 | General / Oncology | 多个公开 ST 对齐数据集（论文数据可得性部分明确列出 DOI 链接） | Yes | Hard | Yes | 这是病理—分子跨模态基础模型的代表作，最适合设计 patient-level split、跨组织泛化和空间重建三类评测。 citeturn35view0turn36view0 |
| Digital profiling of gene expression from histology images with linearized attention | 10.1038/s41467-024-54182-5 | Nature Communications / 2024 | Oncology | TCGA GDC + TCIA / CPTAC | Yes | Medium | Yes | 目标清晰、公开资源标准化程度高，适合做“从 WSI 到转录组预测”的基础任务与 leakage 检测。 citeturn35view1turn36view1 |
| AI-enabled virtual spatial proteomics from histopathology for interpretable biomarker discovery in lung cancer | 10.1038/s41591-025-04060-4 | Nature Medicine / 2026 | Oncology | TCGA GDC, cBioPortal, TCIA (NLST) | Yes | Hard | Yes | 从 H&E 生成 virtual spatial proteomics，再提升结局预测，链路长、坑多、非常适合 Agent benchmark。 citeturn31view2turn32view2 |

**Single-cell regulatory multiome integration**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Single-cell transcriptomic and chromatin dynamics of the human brain in PTSD | 10.1038/s41586-025-09083-y | Nature / 2025 | Neuroscience / Psychiatry | Zenodo processed counts + National PTSD Brain Bank raw under DUA | Partial | Hard | Yes | snRNA-seq、snATAC、snMultiome、GWAS 解释和空间验证齐全，是 multiome regulator inference 的标准难题。 citeturn37view1turn38view1 |

**Perturbation-aware single-cell or spatial functional genomics**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Spatial perturb-seq: single-cell functional genomics within intact tissue architecture | 10.1038/s41467-026-69677-6 | Nature Communications / 2026 | Neuroscience | GEO **GSE274447**, **GSE274058** + GitHub / Zenodo | Yes | Hard | Yes | “基因扰动—单细胞转录组—空间坐标—细胞互作”四件套同现，几乎是 Agent 复杂推断能力的压力测试。 citeturn33view0turn34view0 |
| In vivo single-cell CRISPR uncovers distinct TNF programmes in tumour evolution | 10.1038/s41586-024-07663-y | Nature / 2024 | Oncology | GEO **GSE235325** + GitHub | Yes | Hard | Yes | 直接把 in vivo CRISPR、scRNA、CROP-seq 和肿瘤演化耦合起来，因果结构清晰且陷阱密集。 citeturn33view1turn34view1 |
| CRISPRi screening in cultured human astrocytes uncovers distal enhancers controlling genes dysregulated in Alzheimer’s disease | 10.1038/s41593-025-02154-3 | Nature Neuroscience / 2025 | Neuroscience | GEO **GSE236057**, **GSE252965**, **GSE253099**, **GSE255009** 等 | Yes | Hard | Yes | enhancer–gene link 的因果推断难度高，适合构造“关联/调控/验证”三层任务。 citeturn33view3turn34view3 |
| In vivo CRISPR screens identify a dual function of MEN1 in regulating tumor–microenvironment interactions | 10.1038/s41588-024-01874-9 | Nature Genetics / 2024 | Oncology | GEO **GSE194349**, **GSE194355**, **GSE197595**, **GSE194353**, **GSE194354** | Yes | Hard | Yes | 同时涉及 CRISPR screen、RNA-seq、CUT&RUN、ChIP-seq 与体内/体外差异，是多层因果链的优质样本。 citeturn33view2turn34view2 |

**Liquid biopsy fragmentomics and cell-of-origin inference**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Cancer treatment monitoring using cell-free DNA fragmentomes | 10.1038/s41467-024-53017-7 | Nature Communications / 2024 | Oncology | EGA **EGAS00001006695**, **EGAS00001005340** | Partial | Medium | Yes | 直接聚焦“疗效监测/预后”，任务边界明晰，适合作为 fragmentomics 临床转化题。 citeturn31view4turn32view4 |
| Cell type signatures in cell-free DNA fragmentation profiles reveal disease biology | 10.1038/s41467-024-46435-0 | Nature Communications / 2024 | Oncology / Obstetrics | EGA **EGAS50000000178** + Tabula Sapiens + Fetal Cell Atlas + E-MTAB-6701 | Partial | Hard | Yes | cell-of-origin inference 与分类模型共存，非常适合设计“参考 atlas 选择错误”型陷阱。 citeturn31view3turn32view3 |
| DNA methylation and gene expression as determinants of genome-wide cell-free DNA fragmentation | 10.1038/s41467-024-50850-8 | Nature Communications / 2024 | Oncology | dbGaP study **34536**, EGA **EGAS00001005340**, GEO **GSE122126**, **GSE186458** | Partial | Hard | Yes | 把 fragmentomics 与 methylation / expression 机制联系起来，特别适合评测 Agent 对 confounder 的处理。 citeturn37view2turn38view2 |
| Detection and characterization of lung cancer using cell-free DNA fragmentomes | 10.1038/s41467-021-24994-w | Nature Communications / 2021 | Oncology | EGA **EGAS00001005340** + recount3/TCGA/GTEx IDs | Partial | Medium | Yes | 这是 fragmentomics 走向 prospective detection 的经典样本，适合做早期基线任务。 citeturn31view5turn32view5 |

**Long-read isoform and allele-specific transcript analysis**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Single cell and spatial alternative splicing analysis with Nanopore long read sequencing | 10.1038/s41467-025-60902-2 | Nature Communications / 2025 | Oncology | GEO **GSE295932**, dbGaP **phs001818.v4.p1**, GEO **GSE130708** | Partial | Hard | Yes | 把 single-cell 与 spatial 的长读长剪接分析连起来，非常适合做 isoform-switch 评测。 citeturn33view6turn34view6 |
| Single-cell long-read targeted sequencing reveals transcriptional variation in ovarian cancer | 10.1038/s41467-024-51252-6 | Nature Communications / 2024 | Oncology | SRA **PRJNA993664** + GitHub | Yes | Hard | Yes | 等位不平衡、变体相位与异构体结构在单细胞层面耦合，任务难度高且非常“新”。 citeturn33view5turn34view5 |
| Long-read sequencing for 29 immune cell subsets reveals disease-linked isoforms | 10.1038/s41467-024-48615-4 | Nature Communications / 2024 | Immunology | DDBJ **DRA016285**, ProteomeXchange **PXD040962** | Yes | Hard | Yes | 完整 isoform atlas + immune subset 结构，适合作为长读长转录组基准样本。 citeturn33view4turn34view4 |

**Host–microbiome multi-omics integration**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Combining mucosal microbiome and host multi-omics data shows prognostic potential in paediatric ulcerative colitis | 10.1038/s41467-025-62533-z | Nature Communications / 2025 | GI / Immunology | SRA **PRJNA1181771** + host RNA/epigenetic data on request | Partial | Hard | Yes | 宿主表观/转录组与黏膜菌群同台出现，且问题指向 prognosis，特别适合作任务化。 citeturn31view7turn32view7 |
| Multi-omic integration of microbiome data for identifying disease-associated modules | 10.1038/s41467-024-46888-3 | Nature Communications / 2024 | Microbiome / General | curatedMetagenomicData + 补充表中列明的原始研究与 accession | Yes | Medium | No | 更偏“方法 + 公共多队列复现”，适合作为宿主—微生物任务的稳定 public-data 基座。 citeturn31view6turn32view6 |

**Single-cell and spatial metabolomics integration**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Dynamic single-cell metabolomics reveals cell-cell interaction between tumor cells and macrophages | 10.1038/s41467-025-59878-w | Nature Communications / 2025 | Oncology | MetaboLights **MTBLS11091** + 多个 GEO / CELLxGENE 公共集成资源 | Yes | Hard | Yes | 代谢活性、同位素示踪、肿瘤—巨噬细胞互作三者兼具，非常适合“多步推理”任务。 citeturn37view4turn38view4 |
| Integrative single-cell metabolomics and phenotypic profiling reveals metabolic heterogeneity of cellular oxidation and senescence | 10.1038/s41467-025-57992-3 | Nature Communications / 2025 | Aging / General | MassIVE **MSV000097134** | Partial | Hard | Yes | 把单细胞 live imaging 与 metabolomics 对齐，特别适合测试 Agent 对 cross-modality matching 的稳健性。 citeturn37view3turn38view3 |
| Circulating metabolites, genetics and lifestyle factors in relation to future risk of type 2 diabetes | 10.1038/s41591-025-04105-8 | Nature Medicine / 2026 | Metabolic / Endocrine | NHS, NHS2, HPFS, SOL, WHI, ARIC, FHS, MESA, BPRHS, PREDIMED 等既有 cohort | Partial | Medium | No | 大样本长期随访、多队列 meta-analysis 与遗传解释齐全，适合代谢风险建模与外部验证任务。 citeturn31view8turn32view8 |

**Biological age and aging-clock modeling**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Single-cell immune aging clocks reveal inter-individual heterogeneity during infection and vaccination | 10.1038/s43587-025-00819-z | Nature Aging / 2025 | Immunology / Aging | CELLxGENE OneK1K, ArrayExpress **E-MTAB-10026**, GEO **GSE162632** | Yes | Medium | No | 单细胞 age clock 与 infection/vaccination 动态耦合，适合构造年龄偏差与细胞组成偏差区分任务。 citeturn33view7turn34view7 |
| Integrative epigenetics and transcriptomics identify aging genes in human blood | 10.1038/s41467-025-67369-1 | Nature Communications / 2026 | Aging / General | GEO **GSE246337** + biobank controlled-access cohorts | Partial | Medium | Yes | 多组学校准后的 aging genes 可直接转化成 feature selection / replication 任务。 citeturn33view8turn34view8 |
| Proteomic aging clock predicts mortality and risk of common age-related diseases in diverse populations | 10.1038/s41591-024-03164-7 | Nature Medicine / 2024 | Aging / General | UK Biobank, China Kadoorie Biobank, Finnish biobanks | Partial | Medium | No | 终点明确、外部验证强，是 aging-clock benchmark 的临床化代表作。 citeturn31view9turn32view9 |
| Profiling the transcriptomic age of single-cells in humans | 10.1038/s42003-024-07094-5 | Communications Biology / 2024 | Aging / General | CELLxGENE AIDA Data Freeze v1 + CELLxGENE PBMC collection | Yes | Medium | No | 适合构造“单细胞 age estimation 与细胞组成解耦”的基础任务。 citeturn35view6turn36view6 |

**Structure-informed protein variant and function integration**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| PreMode predicts mode-of-action of missense variants by deep graph representation learning of protein sequence and structural context | 10.1038/s41467-025-62318-4 | Nature Communications / 2025 | Human Genetics / General | GitHub, Zenodo, AlphaFold DB, Clinical Knowledge Base, MaveDB | Yes | Hard | Yes | 结构—功能—机制三位一体，非常适合构建 variant mechanism 推理题。 citeturn35view8turn36view7 |
| Deep-learning structure elucidation from single-mutant deep mutational scanning | 10.1038/s41467-025-62261-4 | Nature Communications / 2025 | Protein Biology | PDB + Hugging Face dataset + article/source data | Yes | Medium | No | 把 DMS 与结构预测直接耦合，适合做“结构约束”和“实验 readout 融合”的代表样本。 citeturn35view9turn36view8 |

**Clonal lineage–state coupling**

| Title | DOI | Journal / Year | Disease Area | Data Source | Availability | Difficulty | Trap | Selection Rationale |
|---|---|---|---|---|---|---|---|---|
| Deciphering cell states and genealogies of human haematopoiesis | 10.1038/s41586-024-07066-z | Nature / 2024 | Hematology / General | GEO **GSE219015**, figshare, dbGaP **phs002308.v1.p1** | Partial | Hard | Yes | 同时读出谱系与细胞状态，是“谱系—状态”耦合新任务的最强代表之一。 citeturn33view9turn34view9turn43search3 |
| Multi-omic lineage tracing predicts the transcriptional, epigenetic and genetic determinants of cancer evolution | 10.1038/s41467-024-51424-4 | Nature Communications / 2024 | Oncology | ArrayExpress **E-MTAB-13064 / 13066 / 13896**, GEO **GSE222596**, SRA **PRJNA922938** | Yes | Hard | Yes | 既能考谱系重建，又能考 clone-level state / epigenetic determinant 解释，非常适合高级 Agent 任务。 citeturn37view0turn38view0 |

### PubPeer 负样本状态

本批次**不输出正式的 PubPeer 负样本表**。原因不是“没有问题论文”，而是**当前会话中 PubPeer 个体讨论页无法像期刊官网那样稳定检索和 DOI 级深链打开**。PubPeer 首页明确说明其入口是 DOI / PMID / arXiv ID，但普通搜索引擎对具体讨论页的索引不稳定；同时，外部研究诚信报道也表明，PubPeer 评论往往会先于更正和撤稿出现。若要把负样本做成可信的 benchmark 资源，正确做法是对候选 DOI 做逐篇人工回填，而不是在搜索引擎结果里凑数。 citeturn19view0turn26search1turn29search7turn29search13

### 统计摘要

以下统计仅针对本批次 **34 篇高置信正样本**。

| 维度 | 结果 |
|---|---|
| 任务类型分布 | Spatial niche 3；Spatial multimodal 3；Histology-to-omics 3；Regulatory multiome 1；Perturbation functional genomics 4；Liquid biopsy 4；Long-read 3；Host–microbiome 2；Metabolomics 3；Aging clocks 4；Protein structure/function 2；Lineage-state coupling 2 |
| 疾病/领域分布 | Oncology 约 16；Immunology/GI/Microbiome 约 5；Neuroscience/Psychiatry 3；Infectious/Respiratory 1；Metabolic/Endocrine 1；General biology/Aging/Hematology/Protein 约 8 |
| 难度分布 | Hard 24；Medium 10；Easy 0 |
| Trap suitability | Yes 28；No 6 |
| 年份分布 | 2026：4；2025：16；2024：13；2021：1 |

## 可行性评估

从本批次的实际检索密度看，**论文供给非常充足**、适合优先构建的新增任务类型，是：`Spatial niche / architecture`、`Histology-to-omics translation`、`Perturbation-aware functional genomics`、`Liquid biopsy fragmentomics`、`Long-read isoform analysis` 和 `Biological age / aging clocks`。这几类一方面在 2024–2026 年 CNS 子刊中有持续输出，另一方面公开数据、标准工具链和“Agent 常犯错误”都已经比较清晰，因此最容易快速形成高质量 benchmark。 citeturn31view0turn31view1turn35view0turn31view2turn33view0turn33view1turn31view3turn31view4turn33view4turn33view6turn31view9turn33view7

**中等充足**、但需要更精细筛选的类型，是：`Spatial multimodal co-registration`、`Single-cell regulatory multiome integration` 和 `Host–microbiome multi-omics integration`。原因不是论文少，而是这几类里“方法论文”比例高、真实可抽成 benchmark 任务的应用论文比例相对低；如果直接拿所有论文来做任务，很容易把 benchmark 变成“复现实验方法论文”的竞赛，而不是“完成真实数据分析工作流”的 benchmark。 citeturn41view0turn35view4turn35view5turn37view1turn31view6turn31view7

**相对稀缺**、更适合作为高价值少量任务而不是大规模铺开的类型，是：`Single-cell / spatial metabolomics integration`、`Structure-informed protein variant/function integration` 和 `Clonal lineage–state coupling`。这些方向论文质量很高，但要么数据格式与工具链更非标准化，要么论文数量尚不足以在高影响 CNS 生态里迅速凑出十几篇都同等适合 benchmark 化的样本。对 benchmark 设计而言，这类任务应该强调“旗舰任务”和“hard split”，而不是追求数量。 citeturn37view3turn37view4turn35view8turn35view9turn33view9turn37view0

关于用户希望的 **175 篇正样本**，结论是：**完全可行**。本批次只是把“新增任务类型”的高置信种子先扎下去；离 175 还差的部分，既可以继续在新增任务里扩充，也可以回填 BiomniBench-DA 已有类型里的高质量 2020–2026 论文，尤其是生存分析、差异表达、多组学整合、细胞组成、通路富集和细胞互作。换句话说，**最难的不是够不够 175，而是如何保证这 175 篇都真能转成“独立、可复现、可出陷阱”的分析任务**。 citeturn2search12turn31view0turn33view1turn31view3

关于 **25 篇 PubPeer 负样本**，判断是：**在实务上可行，但不能靠这次会话的检索条件一口气高置信完成**。从 PubPeer 的检索机制和外部研究诚信报道来看，候选论文来源并不缺；真正耗时的是把“有实质性讨论”“问题聚焦到统计/方法/可重复性”“且底层数据可拿到”这三件事同时满足。这个负样本集合值得单独做一轮 DOI-by-DOI 采集。 citeturn19view0turn26search1turn29search7

如果按优先级排序，最值得先做成 Medge-bench 正式任务包的顺序是：

| 优先级 | 建议先做的类型 | 原因 |
|---|---|---|
| 最高 | Histology-to-omics；Spatial niche；Perturbation functional genomics；Liquid biopsy fragmentomics | 论文供给足、流程清晰、Agent 易错点集中、临床转化价值高 |
| 较高 | Long-read isoform；Aging clocks；Spatial multimodal | 新颖性强，且与传统 benchmark 区分明显 |
| 中等 | Host–microbiome multi-omics；Single-cell regulatory multiome | 好论文有，但应用/方法混杂，需要精选 |
| 选择性纳入 | Metabolomics integration；Protein structure/function；Lineage-state coupling | 适合做少量旗舰 Hard 题，不适合早期大量铺设 |

## 开放问题与限制

这份报告是**高置信种子集**，不是 175 篇终版全集。它优先覆盖了 BiomniBench-DA 尚未显式覆盖的新任务范式，因此对传统老任务类型的论文回填明显不足。

PubPeer 负样本本批次**没有输出正式表**。这是为了避免在 URL 级证据不稳定的情况下输出“看起来完整、实则不可核验”的名单。对于 benchmark 来说，缺少负样本比引入错误负样本更可接受。 citeturn19view0

“是否与 BiomniBench-DA 的 21 篇源论文或其数据集直接重合”这一点，本会话**没有拿到可机器检索的完整源论文表**，因此只能做保守判断：本批次围绕的新增任务类型与公开摘要中的 17 类 base taxonomy 高度不重合，但“是否精确复用同一源论文/同一 accession”仍需在下一轮把 BiomniBench 源清单显式拉平后再做去重。 citeturn2search12

从 benchmark 设计的第一性原理看，Medge-bench 的真正价值，不在于“论文够不够多”，而在于它是否覆盖了 **新数据形态、新推断目标和新错误模式**。本批次最可靠的结论恰恰是：这三件事在 2024–2026 年的 CNS 生物医学数据分析论文里已经同时发生了，Medge-bench 值得把任务体系从“经典 omics analysis”升级为“空间、多模态、因果扰动、液体活检、长读长、年龄时钟、谱系与结构融合”的新一代 Agent 评测框架。 citeturn31view0turn35view0turn33view0turn31view3turn33view4turn31view9turn35view8turn33view9