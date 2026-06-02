# Medge-bench 高置信度正样本候选论文下一批清单

## 执行摘要

本批次先不追求凑满最终的 175 篇，而是优先交付一组**高置信度、可复现性较强、可直接转化为独立评测任务**的候选论文。该批次共整理出 **32 篇** 2022–2025 年的 CNS 与高影响力子刊论文，覆盖 **空间转录组、单细胞图谱、微生物组多组学、蛋白质组/蛋白基因组、预测建模、GWAS、长读长测序、CRISPR 筛选、液体活检/cfDNA** 等九类任务。其中，最适合 Medge-bench 先行建库的，是**空间组学、单细胞图谱、CRISPR 屏、cfDNA、蛋白基因组**这五类，因为这几类论文同时满足“多步骤分析链长、文件格式标准化、工具链成熟、陷阱点丰富”四个条件。citeturn11view2turn23view6turn11view0turn34view0turn17view1turn18view0turn30search0turn41view0turn11view5turn19view1

从本批次人工核验结果看，**肿瘤学**仍然是正样本最丰富的来源；若按任务可评测性排序，最“稳”的不是最炫的新模型，而是那些能够切成稳定子任务的论文：例如“细胞亚群注释 + 差异表达 + 细胞比例比较 + 空间共定位 + 生存/反应关联”的组合，或者“CRISPR guide 丰度计算 + 命中基因排序 + 富集解释 + 验证队列比较”的组合。相反，一些表面上影响因子更高的纯 foundation model 论文，若缺乏清晰公共原始数据、公开代码或能够抽成封闭式分析题的真实分析流程，反而不如资源型 atlas / multi-omics 论文适合 benchmark。citeturn22view2turn22view4turn17view0turn17view5turn13view0turn42view0

本批次中，至少有一半以上论文可以直接落到 Medge-bench 的经典或扩展任务类型上，例如：**differential expression、clustering、cell-composition analysis、cell–cell communication inference、multi-omic integration、predictive modeling、survival/response association、CRISPR screen analysis、liquid biopsy fragmentomics、long-read isoform analysis**。对 benchmark 设计而言，这意味着下一轮继续扩展到 175 篇时，完全可以优先沿这些“高供给任务簇”推进，而不用一开始就追逐极稀缺的边缘类型。citeturn22view0turn34view0turn17view0turn17view1turn10view7turn41view0

## 筛选口径与判定标准

本批次遵循两个原则。第一，优先使用**期刊主页、GEO/SRA/EGA/PRIDE/ArrayExpress/Zenodo/GitHub**等一手来源核验标题、DOI、数据可得性与代码入口。第二，优先选择可以切出**独立分析任务**的论文，而不是单纯“提出一个模型然后做大规模基准”的方法论文。像 HTAN/HTAPP、HECA、Brain Cell Atlas、多个 CRISPR 屏与 cfDNA 论文，都明确给出了数据入口或代码入口，因此很适合作为 benchmark 的母体论文。citeturn11view2turn11view3turn34view0turn23view2turn23view3turn18view0turn17view1turn41view0

这里对“Data Availability”的判定采用较保守标准。若原始或处理后核心数据可以在公共仓库直接下载，记为 **Yes**；若主要数据在 dbGaP/EGA/UK Biobank 等受控仓库，或仅开放处理后矩阵/补充材料，记为 **Partial**；若当前批次未能从一手来源确认，则标记 **未指定**。同样，“Code”列中的“未指定”表示**本批次未从一手来源中高置信度抽取到代码入口**，并不等于论文一定无代码。代表性的开放与受控访问情形，在 HTAPP 乳腺癌、HECA、NSCLC 蛋白基因组、MILTON、GEMINI 等论文中体现得很清楚。citeturn11view2turn11view3turn34view0turn20view0turn20view1turn42view0turn42view1turn41view0turn41view1

## 本批高置信度候选论文清单

### 空间转录组与空间整合

| Title | DOI | Journal | Year | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Code | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| A multi-modal single-cell and spatial expression map of metastatic breast cancer biopsies across clinicopathological features | 10.1038/s41591-024-03215-z | Nature Medicine | 2024 | Oncology | dbGaP `phs002371`; HTAN Portal; Broad SCP2702 citeturn11view2 | Partial | hard | yes | GitHub `HTAPP_MBC` citeturn11view3 | 同时包含单细胞、空间表达、临床病理分层与公共门户数据，极适合拆解为“空间亚区识别 + 细胞组成 + 差异表达 + 批次处理”复合任务。 citeturn10view8turn11view2turn11view3 |
| Single cell and spatial transcriptomics highlight the interaction of club-like cells with immunosuppressive myeloid cells in prostate cancer | 10.1038/s41467-024-54364-1 | Nature Communications | 2024 | Oncology | GEO `GSE278936`（处理后空间数据；原始测序受限） citeturn23view4 | Partial | hard | yes | GitHub `ST-prostate` citeturn23view5 | 适合作为“空间共定位 + 细胞状态注释 + 免疫抑制关联 + 处理后/原始数据边界识别”的陷阱样本。 citeturn22view2turn23view4turn23view5 |
| Spatial transcriptomics reveals distinct and conserved tumor core and edge architectures that predict survival and targeted therapy response | 10.1038/s41467-023-40271-4 | Nature Communications | 2023 | Oncology | GEO `GSE208253`; figshare 上提供 Seurat/loom/scPred 对象 citeturn23view6 | Yes | hard | yes | 未指定 | 这类“tumor core vs edge”论文天然适合构造空间区域划分、邻域组成与响应关联任务，且最容易诱发区域标签泄漏与错误共定位推断。 citeturn22view4turn23view6 |
| A data-driven single-cell and spatial transcriptomic map of the human dorsolateral prefrontal cortex | 10.1126/science.adh1938 | Science | 2024 | Neuroscience | HCA 项目 `7b393e4d-65bc-4c03-b402-aae769299329`; `spatialDLPFC` GitHub citeturn29search22turn29search4 | Yes | hard | no | GitHub `spatialDLPFC` citeturn29search4 | 对 Medge-bench 很有价值，因为它把空间域发现、单核整合与神经解剖解释放在同一分析链上，能测试 agent 是否会把“层级结构”误当成监督标签。 citeturn29search1turn29search4turn29search22 |
| Single-cell spatial transcriptomics reveals immunotherapy-driven bone marrow niche remodeling in AML | 10.1126/sciadv.adw4871 | Science Advances | 2025 | Oncology | Zenodo 图像资源；作者 GitHub 仓库 `AML-Spatial` citeturn29search6turn29search9 | Partial | hard | yes | GitHub `AML-Spatial` citeturn29search9 | 适合作为“免疫治疗前后空间重塑”任务母本，尤其适合考察 cell segmentation、niche 注释与治疗时间点比较中的错误。 citeturn27search14turn29search6turn29search9 |

### 单细胞图谱与细胞状态解剖

| Title | DOI | Journal | Year | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Code | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Longitudinal single-cell multiomic atlas of high-risk neuroblastoma reveals chemotherapy-induced tumor microenvironment rewiring | 10.1038/s41588-025-02158-6 | Nature Genetics | 2025 | Oncology | HTAN portal；Zenodo 处理后 Xenium/scRNA 数据 citeturn11view0turn11view1 | Yes | hard | yes | GitHub `NBL_scMultiomics_Paper` citeturn11view1 | 纵向、多模态、治疗诱导重塑三者同时具备，是构造“时间点对齐 + 多组学整合 + 肿瘤微环境比较”任务的优质样本。 citeturn6view1turn11view0turn11view1 |
| A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer | 10.1016/j.cell.2025.03.018 | Cell | 2025 | Oncology | GEO `GSE243013` citeturn35search2 | Yes | hard | yes | GitHub（文中注明有详细仓库） citeturn35search7 | 非常适合 benchmark，因为可以切成“治疗响应相关亚群识别、TCR/scRNA 结合解释、样本级而非细胞级评价”等多个子题。 citeturn35search0turn35search1turn35search2turn35search7 |
| Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes | 10.1016/j.cell.2024.06.038 | Cell | 2024 | Oncology | GEO `GSE233236` citeturn36search11 | Yes | hard | yes | Code availability 已声明，仓库未在本批次高置信度提取 citeturn36search1 | 适合构造成“跨癌种整合 + B 细胞亚型定义 + 预后/免疫治疗关联”任务，也很容易诱发过度整合与亚型漂移错误。 citeturn36search1turn36search4turn36search11 |
| Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance | 10.1038/s41591-023-02371-y | Nature Medicine | 2023 | Oncology | 多个 EGA/GEO accession；见文中补表与数据说明 citeturn23view0 | Partial | hard | yes | GitHub `TCM` / `TESLA` citeturn23view1 | 这是构造“跨队列整合 + T 细胞状态转移 + 空间验证 + 响应关联”综合题的高价值母本。 citeturn22view0turn23view0turn23view1 |
| Cutaneous T cell lymphoma atlas reveals malignant TH2 cells supported by a B cell-rich tumor microenvironment | 10.1038/s41590-024-02018-1 | Nature Immunology | 2024 | Oncology | ArrayExpress `E-MTAB-14559`, `E-MTAB-12303`, `E-MTAB-13614`; 另含 `GSE173205` 等历史数据 citeturn23view7 | Yes | hard | yes | 在线 portal / h5ad 下载入口已给出；代码未指定 citeturn23view7 | 样本量相对大、数据类型清晰，适合出“恶性 T 细胞识别 + B-rich niche 推断 + 复用外部 atlas”的分析题。 citeturn22view5turn23view7 |
| A single-cell atlas enables mapping of homeostatic cellular shifts in the adult human breast | 10.1038/s41588-024-01688-9 | Nature Genetics | 2024 | General biology / breast cancer risk | ArrayExpress `E-MTAB-13664`; CELLxGENE collection citeturn25view0 | Yes | medium | no | GitHub `hbca` citeturn25view1 | 这是非常合适的“经典型”单细胞任务母本：细胞注释、差异丰度、风险因子分层、标签转移都很标准。 citeturn24view0turn25view0turn25view1 |
| A brain cell atlas integrating single-cell transcriptomes across human brain regions | 10.1038/s41591-024-03150-z | Nature Medicine | 2024 | Neuroscience | Brain Cell Atlas portal 与 dataset 下载页 citeturn23view2 | Yes | hard | no | GitHub `BrainCellAtlas-reproducibility` citeturn23view3 | 该论文非常适合测试跨研究整合、稀有细胞发现与细胞通信推断，但更适合“资源型 benchmark”而非封闭式 one-shot 问题。 citeturn22view1turn23view2turn23view3 |
| An integrated single-cell reference atlas of the human endometrium | 10.1038/s41588-024-01873-w | Nature Genetics | 2024 | Reproductive biology | ArrayExpress `E-MTAB-14039`, `E-MTAB-14058`; BioStudies `S-BIAD1182` citeturn34view0 | Yes | hard | yes | GitHub `HECA-Human-Endometrial-Cell-Atlas` citeturn34view0 | HECA 同时包含 scRNA、snRNA、Visium 与 cell–cell communication，非常适合 Medge-bench 的扩展任务类型。 citeturn34view0 |

### 微生物组多组学整合

| Title | DOI | Journal | Year | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Code | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| An integrated tumor, immune and microbiome atlas of colon cancer | 10.1038/s41591-023-02324-5 | Nature Medicine | 2023 | Oncology | dbGaP `phs002978.v1.p1`; SRA `PRJNA941834`（16S/WGS） citeturn11view4 | Partial | hard | yes | 未指定 | 同时具备肿瘤组学、免疫浸润与微生物组，是“多源证据整合但易过度解释因果”的典型陷阱样本。 citeturn5search0turn11view4 |

### 蛋白质组学、蛋白基因组与代谢组整合

| Title | DOI | Journal | Year | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Code | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| The proteogenomic landscape of multiple myeloma reveals insights into disease biology and therapeutic opportunities | 10.1038/s43018-024-00784-3 | Nature Cancer | 2024 | Oncology | PRIDE `PXD038437`, `PXD043580`; GEO `GSE222727` citeturn11view5turn20view4 | Yes | hard | yes | 无新代码；方法所用 R 包公开 citeturn20view4 | 蛋白组、RNA-seq、CRISPR 激活筛选与治疗靶点解释都在同一篇文章中，特别适合设计“多层证据冲突”类 benchmark 题。 citeturn11view5turn20view4 |
| A proteogenomic analysis of cervical cancer reveals therapeutic and biological insights | 10.1038/s41467-024-53830-0 | Nature Communications | 2024 | Oncology | GSA-Human `HRA005516`; PRIDE `PXD055203` citeturn19view1 | Partial | hard | yes | GitHub `CC_multiomics` citeturn19view1 | 兼有 WES、RNA-seq、蛋白/磷酸化/乙酰化蛋白，便于切成“分型 + 通路富集 + 靶点排序”的组合型任务。 citeturn19view1 |
| Proteogenomic analysis reveals non-small cell lung cancer subtypes predicting chromosome instability, and tumor microenvironment | 10.1038/s41467-024-54434-4 | Nature Communications | 2024 | Oncology | EGA `EGAS50000000592`/`EGAD50000000844`; KoNA `KAP210028`; PXD053969/JPST003210 等 citeturn20view0 | Partial | hard | yes | GitHub `PDIAMOND-NSCLC` citeturn20view1 | 很适合 Medge-bench 中的“分型一致性、WGD 关联、免疫生态解释、不同 omics 贡献度比较”任务。 citeturn19view0turn20view0turn20view1 |
| Metabolomic profiles predict individual multidisease outcomes | 10.1038/s41591-022-01980-3 | Nature Medicine | 2022 | General population / metabolic | UK Biobank、Whitehall II、BBMRI-NL（受控访问） citeturn10view5 | Partial | medium | yes | GitHub `MetabolomicsCommonDiseases` citeturn11view9 | 尽管不是肿瘤论文，但非常适合作为“生存/风险预测 + 队列外泛化 + 受控访问数据处理”类任务模板。 citeturn10view5turn11view9 |
| Metabolomic and genomic prediction of common diseases in 700,217 participants in three national biobanks | 10.1038/s41467-024-54357-0 | Nature Communications | 2024 | General population / metabolic | 三个国家生物样本库，受控访问；UKB 入口明示 citeturn11view7 | Partial | medium | yes | 未指定 | 非常适合“多队列复现、模型校准、代谢组 vs PGS 比较”任务；agent 很容易犯 cohort leakage 或 calibration 解释错误。 citeturn10view4turn11view7 |

### 预测建模与多组学风险建模

| Title | DOI | Journal | Year | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Code | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Disease prediction with multi-omics and biomarkers empowers case–control genetic discoveries in the UK Biobank | 10.1038/s41588-024-01898-1 | Nature Genetics | 2024 | General population / multi-disease | UK Biobank；FinnGen summary stats；MILTON portal citeturn42view0 | Partial | hard | yes | Zenodo + GitHub `milton-release` citeturn42view1 | 这篇论文适合构造成“时间切分、病例-对照构造、特征集选择、外部汇总统计对照”的高质量预测 benchmark。 citeturn39search1turn42view0turn42view1 |
| The Molecular Twin artificial-intelligence platform integrates multi-omic data to predict outcomes for pancreatic adenocarcinoma patients | 10.1038/s43018-023-00697-7 | Nature Cancer | 2024 | Oncology | BioProject `PRJNA889519`; PRIDE `PXD037038`; MassIVE `MSV000093118`; TCGA 复用 citeturn14view0turn14view3 | Yes | hard | yes | Zenodo（模型架构/超参） citeturn14view1 | 这类“多模态 + 计算病理 + 生存预测”的论文，非常适合设计时序泄漏、特征泄漏与外部验证不当的陷阱任务。 citeturn13view0turn14view0turn14view1 |

### GWAS 与关联分析

| Title | DOI | Journal | Year | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Code | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| GWAS of multiple neuropathology endophenotypes identifies new risk loci and provides insights into the genetic risk of dementia | 10.1038/s41588-024-01939-9 | Nature Genetics | 2024 | Neuroscience | NIAGADS summary statistics（发表后可得）；个体级数据受限 citeturn11view8 | Partial | medium | yes | 未指定 | 适合作为“summary statistics 解释、colocalization 前置、endophenotype 与 clinical phenotype 区分”的经典关联分析题。 citeturn10view0turn11view8 |

### 长读长测序分析

| Title | DOI | Journal | Year | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Code | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Long-read sequencing for 29 immune cell subsets reveals disease-linked isoforms | 10.1038/s41467-024-48615-4 | Nature Communications | 2024 | Immunology | DDBJ `DRA016285`; ProteomeXchange `PXD040962` citeturn11view6 | Yes | medium | yes | 未指定 | 可切为“isoform 定义、差异剪接、免疫细胞子群比较、短读长先验冲突排查”等任务，非常适合扩展 Medge-bench。 citeturn10view7turn11view6 |
| Long-read sequencing of an advanced cancer cohort resolves rearrangements, unravels haplotypes, and reveals methylation landscapes | 10.1016/j.xgen.2024.100674 | Cell Genomics | 2024 | Oncology | GEO `GSE270257`（处理后甲基化频率）；Long-Read POG 其他处理后资源见文中说明 citeturn32search3turn33search4 | Partial | hard | yes | 未指定 | 它把 SV、haplotype、eccDNA、甲基化放在同一长读长框架下，非常适合 benchmark 中“多证据联合解释”的高难任务。 citeturn31search8turn32search3turn33search4 |

### CRISPR 筛选分析

| Title | DOI | Journal | Year | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Code | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Systematic discovery of CRISPR-boosted CAR T cell immunotherapies | 10.1038/s41586-025-09507-9 | Nature | 2025 | Oncology / immunotherapy | GEO `GSE266618`; 多类 CRISPR screen 结果在补表与 source data 中开放 citeturn17view1 | Yes | hard | yes | 未指定 | 这是构造“guide abundance → hit ranking → in vivo / FACS / combinatorial validation”多阶段任务的优质样本。 citeturn16search1turn17view1 |
| In vivo single-cell CRISPR uncovers distinct TNF programmes in tumour evolution | 10.1038/s41586-024-07663-y | Nature | 2024 | Oncology | GEO `GSE235325` citeturn18view6 | Yes | hard | yes | GitHub `single-cell_CRISPR` citeturn18view6 | 单细胞 CRISPR 与肿瘤演化结合，特别适合设计“perturbation assignment、program scoring、克隆扩增解释”类难题。 citeturn17view2turn18view6 |
| In vivo CRISPR screens identify a dual function of MEN1 in regulating tumor–microenvironment interactions | 10.1038/s41588-024-01874-9 | Nature Genetics | 2024 | Oncology | GEO `GSE194349`, `GSE194355`, `GSE197595`, `GSE194353`, `GSE194354` citeturn18view0 | Yes | hard | yes | 无 custom code citeturn18view1 | 这篇论文非常适合用来测试 agent 是否会把 in vitro hit 与 in vivo/TME hit 混为一谈。 citeturn17view0turn18view0turn18view1 |
| In vivo CRISPR screens reveal SCAF1 and USP15 as drivers of pancreatic cancer | 10.1038/s41467-024-49450-3 | Nature Communications | 2024 | Oncology | GEO `GSE220556` citeturn18view2 | Yes | hard | yes | 未指定 | 适合设计“driver prioritization + RNA-seq downstream validation + drug sensitivity”联动任务。 citeturn17view3turn18view2 |
| CRISPR screens reveal convergent targeting strategies against evolutionarily distinct chemoresistance in cancer | 10.1038/s41467-024-49673-4 | Nature Communications | 2024 | Oncology | GSA-Human `HRA002646` citeturn18view4 | Yes | hard | yes | 未指定 | 非常适合药物反应建模子基准：可以从不同化疗药、不同细胞背景下定义 hit 与共性/特异耐药机制。 citeturn17view5turn18view4 |

### 液体活检与 cfDNA 分析

| Title | DOI | Journal | Year | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Code | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Genome-wide repeat landscapes in cancer and cell-free DNA | 10.1126/scitranslmed.adj9283 | Science Translational Medicine | 2024 | Oncology | EGA `EGAS00001005340`, `EGAS00001007248`; Zenodo 代码/数据归档 citeturn30search0turn30search6 | Partial | hard | yes | GitHub `artemis_pipeline` / Zenodo 归档 citeturn30search5turn30search6 | fragmentomics + repeat landscape 是 Medge-bench 很值得单列的新类型；agent 极易把 tumor-informed 与 tumor-agnostic 特征混用。 citeturn29search2turn30search0turn30search5turn30search6 |
| Genome-wide analyses of cell-free DNA for therapeutic response in metastatic pancreatic cancer | 10.1126/sciadv.ads5002 | Science Advances | 2025 | Oncology | EGA `EGAS50000000923` citeturn27search10 | Partial | hard | yes | 未指定 | 该论文非常适合构造“治疗前后 cfDNA 变化、患者级交叉验证、肿瘤知情/非知情方法对比”的 response-monitoring 任务。 citeturn27search1turn27search10 |
| Single-molecule genome-wide mutation profiles of cell-free DNA for non-invasive detection of cancer | 10.1038/s41588-023-01446-3 | Nature Genetics | 2023 | Oncology | EGA `EGAS00001005340`, `EGAS00001007248`, `EGAS00001007249`; PCAWG 复用 citeturn41view0turn41view2 | Partial | hard | yes | GitHub `gemini_wflow` citeturn41view1 | 这篇论文适合作为“早筛/监测基准母本”，能够直接测试 feature engineering、患者级切分与多癌种泛化是否被正确处理。 citeturn40view0turn41view0turn41view1 |

## 统计摘要

### 按任务类型统计

| Task Type | Count |
|---|---:|
| 空间转录组与空间整合 | 5 |
| 单细胞图谱与细胞状态解剖 | 8 |
| 微生物组多组学整合 | 1 |
| 蛋白质组学、蛋白基因组与代谢组整合 | 5 |
| 预测建模与多组学风险建模 | 2 |
| GWAS 与关联分析 | 1 |
| 长读长测序分析 | 2 |
| CRISPR 筛选分析 | 5 |
| 液体活检与 cfDNA 分析 | 3 |
| 合计 | 32 |

### 按疾病领域统计

| Disease Area | Count |
|---|---:|
| Oncology | 23 |
| Neuroscience | 3 |
| General population / metabolic | 3 |
| Reproductive biology | 1 |
| General biology / breast cancer risk | 1 |
| Immunology | 1 |
| 合计 | 32 |

### 按难度统计

| Estimated Difficulty | Count |
|---|---:|
| hard | 27 |
| medium | 5 |
| simple | 0 |
| 合计 | 32 |

### 本批次的结构性结论

如果目标是尽快把 Medge-bench 推到一个“可运行的第一版”，那么本批数据已经说明：**先做高供给、高标准化、高陷阱密度的任务簇最划算**。具体就是空间组学、单细胞 atlas、CRISPR 屏、cfDNA、蛋白基因组。它们的共同特点是：数据结构稳定、工具链成熟、论文方法写得细、并且很容易设计出“看似合理但实则错误”的步骤，例如批次校正跨条件泄漏、以 cell-level 代替 patient-level 评价、把处理后矩阵当作原始数据、把相关性当因果、或把 controlled-access 误判为不可复现。citeturn23view4turn34view0turn18view0turn17view1turn41view0turn11view5turn19view1

相对而言，**GWAS 与长读长**在本批次中是“值得保留、但不宜最先大规模铺开”的类型。前者经常只有 summary statistics 或受限个体数据，后者则对文件体量、算力、比对/变异调用链条要求更高。它们非常适合做 benchmark 的第二梯队：先做少量高质量任务，证明可行，再扩展。citeturn11view8turn10view7turn32search3

## 对 Medge-bench 的建库建议

建议将本批次论文按**“能否直接转成封闭式评测问题”**而不是按期刊名排序。以第一性原理看，benchmark 评测的不是“论文有多大”，而是“任务边界是否清晰、输入输出是否可封装、错误是否可观察”。因此，第一批正式入库样本应优先选择这三类：

第一类是**标准化单细胞/空间任务**。这类任务的输入通常是 `h5ad`、Seurat 对象、10x Visium 输出、cell type annotation 表或 patient metadata；输出则是 cluster labels、marker genes、cell proportions、空间域差异或 ligand-receptor 结果。它们最容易形成统一 JSON/CSV 评测接口。代表性母本包括 HTAPP 乳腺癌、前列腺空间组学、OSCC core-edge、HECA、neuroblastoma multiome。citeturn11view2turn23view4turn23view6turn34view0turn11view0

第二类是**CRISPR 与 cfDNA**。这两类任务特别适合做“陷阱任务”。CRISPR 常见坑包括：guide 计数归一化错误、忽略 library coverage、把 in vitro hit 误当 in vivo/TME hit、把 enrichment 与 essentiality 搞混。cfDNA 常见坑包括：患者级切分被样本级切分替代、治疗前后样本泄漏、tumor-informed 与 tumor-agnostic 特征混杂、对 fragmentomics/repeat landscape 的生物学解释过度外推。代表性母本包括 MEN1、TNF/CROP-seq、CAR-T CRISPR、ARTEMIS、GEMINI、CheckPAC cfDNA 响应论文。citeturn18view0turn18view6turn17view1turn30search0turn30search6turn41view0turn27search1

第三类是**蛋白基因组与多组学预测建模**。这类任务对 agent 的真正考验不在“会不会跑一个包”，而在“会不会在互相矛盾的数据层中保持统计与生物学解释的边界”。最常见错误包括：把 cohort effect 当 disease signal、把 feature importance 当机制结论、把受控访问数据误解为完全不可复现、或在训练/验证拆分上暗含信息泄漏。代表性母本包括 multiple myeloma proteogenomics、cervical cancer proteogenomics、NSCLC proteogenomics、MILTON、Molecular Twin。citeturn11view5turn19view1turn20view0turn42view0turn13view0

如果接下来继续向 175 篇终版推进，建议下一轮优先继续补足四个高供给方向：**更多经典单细胞肿瘤生态论文、更多空间组学临床反应论文、更多液体活检/cfDNA 监测论文、更多 proteogenomics/predictive modeling 论文**。这四类最容易迅速形成规模，也最容易做出“难而公平”的 benchmark。citeturn22view0turn22view2turn41view0turn13view0

## 开放问题与限制

本批次是“高置信度优先”的交付，因此故意放弃了若干**看上去很相关、但当前一手来源核验不够完整**的条目。比如部分 Cell/Science 文章，浏览器对全文抓取有限，虽然题名、DOI 与 GEO/EGA 入口可以通过期刊摘要页、PubMed 或仓库记录交叉确认，但代码仓库名未必都能在本轮稳定抽取出来，因此表中使用了“未指定”。这是一种保守处理，而不是否定论文价值。citeturn35search1turn35search2turn36search4turn36search11turn27search1turn27search10

另一个需要提前面对的现实是：**“可复现”不等于“原始 FASTQ 可立刻完全公开下载”**。很多最好的高影响力论文同时具备公开代码与受控访问原始数据。对 benchmark 设计来说，这不是致命问题，因为 Medge-bench 完全可以把评测单元放在**处理后矩阵、公开 summary statistics、source data、figure-linked tables**这一层，而不是强迫所有任务都从 raw reads 重跑到终点。HTAPP、HECA、MILTON、GEMINI 这几类论文都说明，这种“上移一层”的设计既现实，也能保留足够多的方法学难点。citeturn11view2turn34view0turn42view0turn41view0

最后，本批次尚不是终版样本池，而是一个**可直接进入下一轮扩充与任务拆解**的“强种子集”。如果后续需要，最自然的下一步不是继续无差别搜文，而是对这里的 32 篇先做一轮**任务拆解表**：把每篇论文拆成输入文件、核心问题、期望输出、允许工具、标准答案、常见错误和可设计陷阱。这会比继续盲目扩充论文数量，更快地把 Medge-bench 从“文献池”推到“可执行 benchmark”。