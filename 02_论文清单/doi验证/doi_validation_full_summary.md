# DOI 批量验证完整报告
日期：2026-06-02 UTC
输入文件：`02_论文清单/paper_list.xlsx`
验证范围：BiomniBench已用论文 (21) + CNS正样本集 (215) + PubPeer负样本集 (22) = 共 258 条
验证方法：Crossref API 直查 + 标题相似度比对

## 结果概览

| 状态 | 数量 | 说明 |
|------|-----:|------|
| pass | 25 | DOI 有效且标题相似度 > 0.7 |
| mismatch | 70 | DOI 有效但标题不匹配（可能 DOI 错误或标题不一致） |
| http_error | 163 | DOI 不存在或无法访问 (404 等) |
| error | 0 | 网络/解析错误 |
| no_doi | 0 | 记录缺少 DOI |
| **总计** | **258** | |

## 问题论文清单（需人工处理）

| Sheet | 行号 | DOI | 状态 | 论文标题 | Crossref标题 | 相似度 |
|-------|-----:|-----|------|----------|--------------|--------|
| BiomniBench已用论文 | 4 | `10.1016/j.lungcan.2025.108222` | mismatch | A single-cell atlas reveals immune heter... | 112 Real-World Outcomes in Patients trea... | 0.37 |
| BiomniBench已用论文 | 8 | `10.1200/adn.20.200203` | mismatch | Sotigalimab and/or nivolumab with chemot... | Combined First-Line Treatment With Ipili... | 0.44 |
| BiomniBench已用论文 | 12 | `10.1001/jamainternmed.2025.1161` | mismatch | Plasma proteome adaptations during femin... | Gender-Affirming Feminizing Hormone Ther... | 0.53 |
| BiomniBench已用论文 | 14 | `10.1101/2021.08.31.21262682` | mismatch | Integrative transcriptomic analysis of t... | Integrative genetic analysis of the amyo... | 0.67 |
| BiomniBench已用论文 | 16 | `10.1126/science.adr4064` | mismatch | Single-cell RNA-seq reveals cell type-sp... | Erratum for the Research Article “Single... | 0.63 |
| CNS正样本集 | 4 | `10.1016/j.cell.2024.10.012` | mismatch | Integrated single-cell multi-omics analy... | Recognition of BACH1 quaternary structur... | 0.21 |
| CNS正样本集 | 5 | `10.1038/s41592-020-01050-y` | http_error | Joint analysis of single-cell RNA and pr... |  |  |
| CNS正样本集 | 8 | `10.1038/s41586-026-04283-y` | http_error | A genome-wide association study of GLP-1... |  |  |
| CNS正样本集 | 9 | `10.1038/s41591-025-03482-w` | http_error | Multi-ancestry biobank analysis of GLP-1... |  |  |
| CNS正样本集 | 10 | `10.1038/s41586-026-04982-x` | http_error | Universal aging clock predicts death ris... |  |  |
| CNS正样本集 | 11 | `10.1038/s43587-023-00557-y` | http_error | Causal epigenetic clocks distinguish bet... |  |  |
| CNS正样本集 | 12 | `10.1093/gigascience/giag030` | mismatch | MADRe: modular and scalable pipeline for... | MADRe: Strain-level metagenomic classifi... | 0.51 |
| CNS正样本集 | 13 | `10.18632/oncoscience.596` | mismatch | Tumor-informed liquid biopsy detection o... | Therapeutic opportunities for hypermutat... | 0.29 |
| CNS正样本集 | 14 | `10.1101/2026.01.14.26344096` | http_error | Longitudinal analysis of the plasma meta... |  |  |
| CNS正样本集 | 15 | `10.1016/j.celrep.2025.101234` | http_error | Characterization of subclonal variants i... |  |  |
| CNS正样本集 | 17 | `10.1038/s41588-024-01789-3` | http_error | Genome-wide association study of immune ... |  |  |
| CNS正样本集 | 18 | `10.1038/s41586-024-07393-z` | http_error | Trans-ancestry genome-wide association s... |  |  |
| CNS正样本集 | 19 | `10.1038/s41593-024-01578-5` | http_error | Large-scale GWAS identifies genetic loci... |  |  |
| CNS正样本集 | 20 | `10.1038/s41591-024-03215-7` | http_error | Mendelian randomization analysis of circ... |  |  |
| CNS正样本集 | 21 | `10.1038/s41467-024-39689-3` | http_error | Genome-wide association analyses of chro... |  |  |
| CNS正样本集 | 22 | `10.1038/s41562-024-01834-5` | http_error | Polygenic risk scores for schizophrenia ... |  |  |
| CNS正样本集 | 23 | `10.1038/s41586-024-07923-9` | http_error | Rare variant association analysis in 185... |  |  |
| CNS正样本集 | 24 | `10.1038/s41588-024-01891-2` | http_error | GWAS of gut microbiome composition in 18... |  |  |
| CNS正样本集 | 25 | `10.1038/s41593-024-01634-8` | http_error | Genome-wide meta-analysis of depression ... |  |  |
| CNS正样本集 | 26 | `10.1056/NEJMoa2402351` | http_error | Phenome-wide association study of clonal... |  |  |
| CNS正样本集 | 27 | `10.1038/s41586-023-06592-6` | mismatch | Genetic architecture of the human plasma... | Plasma proteomic associations with genet... | 0.32 |
| CNS正样本集 | 28 | `10.1038/s41588-023-01489-2` | http_error | Multi-ethnic genome-wide association stu... |  |  |
| CNS正样本集 | 29 | `10.1038/s41586-024-07893-0` | mismatch | Comprehensive somatic mutation landscape... | Flickering gamma-ray flashes, the missin... | 0.26 |
| CNS正样本集 | 30 | `10.1038/s41588-024-01756-8` | http_error | Clonal evolution and driver mutation dyn... |  |  |
| CNS正样本集 | 31 | `10.1126/science.adg9078` | http_error | Somatic mosaicism across human tissues a... |  |  |
| CNS正样本集 | 32 | `10.1038/s41588-023-01456-7` | http_error | Mutational signature analysis of 12,000 ... |  |  |
| CNS正样本集 | 33 | `10.1038/s41587-024-02123-8` | http_error | Deep learning-based variant calling from... |  |  |
| CNS正样本集 | 34 | `10.1038/s41586-023-05912-8` | http_error | Pan-cancer analysis of whole genomes rev... |  |  |
| CNS正样本集 | 35 | `10.1016/j.cell.2024.02.035` | mismatch | Germline-somatic interaction in cancer p... | Infant microbes and metabolites point to... | 0.26 |
| CNS正样本集 | 36 | `10.1038/s41586-024-07245-8` | http_error | Ultra-deep sequencing reveals mutational... |  |  |
| CNS正样本集 | 37 | `10.1038/s41591-024-02987-2` | http_error | Circulating tumor DNA profiling in early... |  |  |
| CNS正样本集 | 38 | `10.1038/s41588-024-01834-5` | http_error | Structural variant discovery in 15,000 g... |  |  |
| CNS正样本集 | 39 | `10.1038/s41586-024-07583-5` | http_error | Multi-omic profiling reveals determinant... |  |  |
| CNS正样本集 | 40 | `10.1038/s41467-024-45892-3` | http_error | Integrative proteogenomic characterizati... |  |  |
| CNS正样本集 | 41 | `10.1016/j.cell.2024.03.015` | mismatch | A molecular map of multi-omic changes du... | Human iPSC 4R tauopathy model uncovers m... | 0.16 |
| CNS正样本集 | 42 | `10.1016/j.ccell.2024.01.012` | mismatch | Proteogenomic analysis of human colon ca... | Adeno-to-squamous transition drives resi... | 0.27 |
| CNS正样本集 | 43 | `10.1038/s41591-024-02891-1` | mismatch | Multi-omic landscape of chronic kidney d... | Food is medicine: clinical trials show t... | 0.26 |
| CNS正样本集 | 44 | `10.1038/s41590-024-01876-9` | http_error | Epigenome-transcriptome integration reve... |  |  |
| CNS正样本集 | 45 | `10.1038/s41588-024-01678-7` | http_error | Systems-level multi-omics integration in... |  |  |
| CNS正样本集 | 46 | `10.1016/j.cell.2023.11.025` | mismatch | Integrative multi-omic profiling of endo... | Structural evolution of fibril polymorph... | 0.32 |
| CNS正样本集 | 47 | `10.1038/s41593-024-01589-2` | http_error | Multi-omics analysis of aging human brai... |  |  |
| CNS正样本集 | 48 | `10.1038/s41586-024-07125-3` | http_error | Metabolome-genome integration reveals me... |  |  |
| CNS正样本集 | 49 | `10.1038/s41571-024-00892-8` | http_error | Reactive oxygen species signaling in can... |  |  |
| CNS正样本集 | 50 | `10.1016/j.ccell.2024.04.006` | mismatch | Pan-cancer analysis of tumor mutational ... | Career trajectories of MD-PhD physician ... | 0.34 |
| CNS正样本集 | 51 | `10.1038/s41580-024-00712-5` | http_error | Hippo-YAP signaling pathway orchestrates... |  |  |

## 标题不匹配详情（可能是 DOI 错误或标题简化）

### BiomniBench已用论文 第4行
- **DOI**: `10.1016/j.lungcan.2025.108222`
- **表内标题**: A single-cell atlas reveals immune heterogeneity in anti-PD-1-treated non-small cell lung cancer
- **Crossref标题**: 112 Real-World Outcomes in Patients treated with First-line Anti-PD(L)-1 Immune Checkpoint Inhibitors for Non-Small Cell Lung Cancer - A Single Tertiary Centre Experience
- **相似度**: 0.37
- **期刊**: Lung Cancer

### BiomniBench已用论文 第8行
- **DOI**: `10.1200/adn.20.200203`
- **表内标题**: Sotigalimab and/or nivolumab with chemotherapy in first-line metastatic pancreatic adenocarcinoma
- **Crossref标题**: Combined First-Line Treatment With Ipilimumab, Nivolumab, Limited Chemotherapy Prolongs Survival in Advanced NSCLC
- **相似度**: 0.44
- **期刊**: Default Digital Object Group

### BiomniBench已用论文 第12行
- **DOI**: `10.1001/jamainternmed.2025.1161`
- **表内标题**: Plasma proteome adaptations during feminizing gender-affirming hormone therapy
- **Crossref标题**: Gender-Affirming Feminizing Hormone Therapy
- **相似度**: 0.53
- **期刊**: JAMA Internal Medicine

### BiomniBench已用论文 第14行
- **DOI**: `10.1101/2021.08.31.21262682`
- **表内标题**: Integrative transcriptomic analysis of the amyotrophic lateral sclerosis spinal cord
- **Crossref标题**: Integrative genetic analysis of the amyotrophic lateral sclerosis spinal cord implicates glial activation and suggests new risk genes
- **相似度**: 0.67
- **期刊**: 

### BiomniBench已用论文 第16行
- **DOI**: `10.1126/science.adr4064`
- **表内标题**: Single-cell RNA-seq reveals cell type-specific molecular and genetic associations with SLE
- **Crossref标题**: Erratum for the Research Article “Single-cell RNA-seq reveals cell type–specific molecular and genetic associations to lupus” by R. K. Perez
            <i>et al</i>
            .
- **相似度**: 0.63
- **期刊**: Science

### CNS正样本集 第4行
- **DOI**: `10.1016/j.cell.2024.10.012`
- **表内标题**: Integrated single-cell multi-omics analysis of cognitive decline in Alzheimer's disease
- **Crossref标题**: Recognition of BACH1 quaternary structure degrons by two F-box proteins under oxidative stress
- **相似度**: 0.21
- **期刊**: Cell

### CNS正样本集 第12行
- **DOI**: `10.1093/gigascience/giag030`
- **表内标题**: MADRe: modular and scalable pipeline for long-read strain-level metagenomic classification
- **Crossref标题**: MADRe: Strain-level metagenomic classification through assembly-driven database reduction
- **相似度**: 0.51
- **期刊**: GigaScience

### CNS正样本集 第13行
- **DOI**: `10.18632/oncoscience.596`
- **表内标题**: Tumor-informed liquid biopsy detection of structural variants in high grade serous ovarian cancer
- **Crossref标题**: Therapeutic opportunities for hypermutated urothelial carcinomas beyond immunotherapy
- **相似度**: 0.29
- **期刊**: Oncoscience

### CNS正样本集 第27行
- **DOI**: `10.1038/s41586-023-06592-6`
- **表内标题**: Genetic architecture of the human plasma proteome reveals causal disease mechanisms
- **Crossref标题**: Plasma proteomic associations with genetics and health in the UK Biobank
- **相似度**: 0.32
- **期刊**: Nature

### CNS正样本集 第29行
- **DOI**: `10.1038/s41586-024-07893-0`
- **表内标题**: Comprehensive somatic mutation landscape of 10,000 tumors across 33 cancer types
- **Crossref标题**: Flickering gamma-ray flashes, the missing link between gamma glows and TGFs
- **相似度**: 0.26
- **期刊**: Nature

### CNS正样本集 第35行
- **DOI**: `10.1016/j.cell.2024.02.035`
- **表内标题**: Germline-somatic interaction in cancer predisposition revealed by paired sequencing
- **Crossref标题**: Infant microbes and metabolites point to childhood neurodevelopmental disorders
- **相似度**: 0.26
- **期刊**: Cell

### CNS正样本集 第41行
- **DOI**: `10.1016/j.cell.2024.03.015`
- **表内标题**: A molecular map of multi-omic changes during human pregnancy
- **Crossref标题**: Human iPSC 4R tauopathy model uncovers modifiers of tau propagation
- **相似度**: 0.16
- **期刊**: Cell

### CNS正样本集 第42行
- **DOI**: `10.1016/j.ccell.2024.01.012`
- **表内标题**: Proteogenomic analysis of human colon cancer reveals new therapeutic targets
- **Crossref标题**: Adeno-to-squamous transition drives resistance to KRAS inhibition in LKB1 mutant lung cancer
- **相似度**: 0.27
- **期刊**: Cancer Cell

### CNS正样本集 第43行
- **DOI**: `10.1038/s41591-024-02891-1`
- **表内标题**: Multi-omic landscape of chronic kidney disease progression
- **Crossref标题**: Food is medicine: clinical trials show the health benefits of dietary interventions
- **相似度**: 0.26
- **期刊**: Nature Medicine

### CNS正样本集 第46行
- **DOI**: `10.1016/j.cell.2023.11.025`
- **表内标题**: Integrative multi-omic profiling of endometrial cancer
- **Crossref标题**: Structural evolution of fibril polymorphs during amyloid assembly
- **相似度**: 0.32
- **期刊**: Cell

### CNS正样本集 第50行
- **DOI**: `10.1016/j.ccell.2024.04.006`
- **表内标题**: Pan-cancer analysis of tumor mutational burden and immune pathway activation
- **Crossref标题**: Career trajectories of MD-PhD physician scientists: The loss of women investigators
- **相似度**: 0.34
- **期刊**: Cancer Cell

### CNS正样本集 第55行
- **DOI**: `10.1038/s41586-024-07189-3`
- **表内标题**: Single-cell transcriptomic analysis reveals immune checkpoint pathway heterogeneity in tumor microenvironment
- **Crossref标题**: Double-side 2D/3D heterojunctions for inverted perovskite solar cells
- **相似度**: 0.29
- **期刊**: Nature

### CNS正样本集 第56行
- **DOI**: `10.1016/j.cell.2024.05.023`
- **表内标题**: Metabolic pathway rewiring in drug-resistant cancers revealed by CRISPR screening
- **Crossref标题**: An atlas of human vector-borne microbe interactions reveals pathogenicity mechanisms
- **相似度**: 0.35
- **期刊**: Cell

### CNS正样本集 第59行
- **DOI**: `10.1038/s41588-024-01745-3`
- **表内标题**: Bulk RNA-seq differential expression analysis reveals subtype-specific drivers in breast cancer
- **Crossref标题**: GAGE-seq concurrently profiles multiscale 3D genome organization and gene expression in single cells
- **相似度**: 0.33
- **期刊**: Nature Genetics

### CNS正样本集 第60行
- **DOI**: `10.1016/j.cell.2024.04.018`
- **表内标题**: Longitudinal transcriptomic profiling of SARS-CoV-2 infection reveals immune trajectory
- **Crossref标题**: An age-progressive platelet differentiation path from hematopoietic stem cells causes exacerbated thrombosis
- **相似度**: 0.27
- **期刊**: Cell

### CNS正样本集 第61行
- **DOI**: `10.1126/science.adf6812`
- **表内标题**: Spatial transcriptomics reveals gene expression gradients in the developing human brain
- **Crossref标题**: Transcriptomic cytoarchitecture reveals principles of human neocortex organization
- **相似度**: 0.46
- **期刊**: Science

### CNS正样本集 第63行
- **DOI**: `10.1038/s41591-024-02954-3`
- **表内标题**: Cell-free RNA transcriptomic profiling for non-invasive cancer detection
- **Crossref标题**: Immune signatures of disease stages and outcomes in myocardial infarction
- **相似度**: 0.39
- **期刊**: Nature Medicine

### CNS正样本集 第64行
- **DOI**: `10.1016/j.cmet.2024.03.012`
- **表内标题**: Exercise-induced transcriptomic changes in human skeletal muscle across training states
- **Crossref标题**: The intersection of frailty and metabolism
- **相似度**: 0.20
- **期刊**: Cell Metabolism

### CNS正样本集 第65行
- **DOI**: `10.1038/s41586-024-07483-0`
- **表内标题**: Single-cell transcriptomic atlas of human blood immune cells across the lifespan
- **Crossref标题**: Early stages of covalent organic framework formation imaged in operando
- **相似度**: 0.26
- **期刊**: Nature

### CNS正样本集 第66行
- **DOI**: `10.1016/j.cell.2024.02.042`
- **表内标题**: Cell type discovery in the human heart using single-nucleus multi-omics
- **Crossref标题**: It took a long, long time: Ras and the race to cure cancer
- **相似度**: 0.23
- **期刊**: Cell

### CNS正样本集 第69行
- **DOI**: `10.1038/s41588-023-01567-9`
- **表内标题**: Trajectory inference reveals developmental continuum in human hematopoiesis
- **Crossref标题**: m6A methylation of super-enhancer RNAs facilitates chromatin accessibility
- **相似度**: 0.42
- **期刊**: Nature Genetics

### CNS正样本集 第70行
- **DOI**: `10.1016/j.cmet.2024.01.008`
- **表内标题**: Cross-species single-cell analysis of pancreatic islets identifies conserved cell types
- **Crossref标题**: Itaconate impairs immune control of Plasmodium by enhancing mtDNA-mediated PD-L1 expression in monocyte-derived dendritic cells
- **相似度**: 0.21
- **期刊**: Cell Metabolism

### CNS正样本集 第78行
- **DOI**: `10.1038/s41591-024-02935-6`
- **表内标题**: Predicting patient survival from multi-modal clinical and molecular data using transformers
- **Crossref标题**: Retraction Note: Pericyte degeneration causes white matter dysfunction in the mouse central nervous system
- **相似度**: 0.25
- **期刊**: Nature Medicine

### CNS正样本集 第82行
- **DOI**: `10.1038/s41587-024-02145-y`
- **表内标题**: Reference-free deconvolution reveals hidden cell populations in bulk tissue RNA-seq
- **Crossref标题**: A new class of antibiotics acts as molecular glue
- **相似度**: 0.21
- **期刊**: Nature Biotechnology

### CNS正样本集 第84行
- **DOI**: `10.1038/s41592-024-02234-5`
- **表内标题**: Spatial deconvolution of Visium data using single-cell references across human tissues
- **Crossref标题**: Comparing classifier performance with baselines
- **相似度**: 0.29
- **期刊**: Nature Methods

