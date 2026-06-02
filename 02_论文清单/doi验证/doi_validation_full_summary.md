# DOI 批量验证完整报告
日期：2026-06-02 UTC
输入文件：`02_论文清单/paper_list.xlsx`
验证范围：BiomniBench已用论文 (21) + CNS正样本集 (215) + PubPeer负样本集 (22) = 共 258 条
验证方法：Crossref API 直查 + 标题相似度比对

## 结果概览

| 状态 | 数量 | 说明 |
|------|-----:|------|
| pass | 97 | DOI 有效且标题相似度 > 0.7 |
| mismatch | 58 | DOI 有效但标题不匹配（可能 DOI 错误或标题不一致） |
| http_error | 152 | DOI 不存在或无法访问 (404 等) |
| error | 0 | 网络/解析错误 |
| no_doi | 0 | 记录缺少 DOI |
| **总计** | **307** | |

## 问题论文清单（需人工处理）

| Sheet | 行号 | DOI | 状态 | 论文标题 | Crossref标题 | 相似度 |
|-------|-----:|-----|------|----------|--------------|--------|
| CNS正样本集 | 4 | `10.1016/j.cell.2024.10.012` | mismatch | Integrated single-cell multi-omics analy... | Recognition of BACH1 quaternary structur... | 0.21 |
| CNS正样本集 | 5 | `10.1038/s41592-020-01050-y` | http_error | Joint analysis of single-cell RNA and pr... |  |  |
| CNS正样本集 | 9 | `10.1038/s41591-025-03482-w` | http_error | Multi-ancestry biobank analysis of GLP-1... |  |  |
| CNS正样本集 | 10 | `10.1038/s41586-026-04982-x` | http_error | Universal aging clock predicts death ris... |  |  |
| CNS正样本集 | 11 | `10.1038/s43587-023-00557-y` | http_error | Causal epigenetic clocks distinguish bet... |  |  |
| CNS正样本集 | 12 | `10.1093/gigascience/giag030` | mismatch | MADRe: modular and scalable pipeline for... | MADRe: Strain-level metagenomic classifi... | 0.51 |
| CNS正样本集 | 14 | `10.1101/2026.01.14.26344096` | http_error | Longitudinal analysis of the plasma meta... |  |  |
| CNS正样本集 | 19 | `10.1038/s41593-024-01578-5` | http_error | Large-scale GWAS identifies genetic loci... |  |  |
| CNS正样本集 | 22 | `10.1038/s41562-024-01834-5` | http_error | Polygenic risk scores for schizophrenia ... |  |  |
| CNS正样本集 | 23 | `10.1038/s41586-024-07923-9` | http_error | Rare variant association analysis in 185... |  |  |
| CNS正样本集 | 24 | `10.1038/s41588-024-01891-2` | http_error | GWAS of gut microbiome composition in 18... |  |  |
| CNS正样本集 | 25 | `10.1038/s41593-024-01634-8` | http_error | Genome-wide meta-analysis of depression ... |  |  |
| CNS正样本集 | 26 | `10.1056/NEJMoa2402351` | http_error | Phenome-wide association study of clonal... |  |  |
| CNS正样本集 | 27 | `10.1038/s41586-023-06592-6` | mismatch | Genetic architecture of the human plasma... | Plasma proteomic associations with genet... | 0.32 |
| CNS正样本集 | 28 | `10.1038/s41588-023-01489-2` | http_error | Multi-ethnic genome-wide association stu... |  |  |
| CNS正样本集 | 29 | `10.1038/s41586-024-07893-0` | mismatch | Comprehensive somatic mutation landscape... | Flickering gamma-ray flashes, the missin... | 0.26 |
| CNS正样本集 | 32 | `10.1038/s41588-023-01456-7` | http_error | Mutational signature analysis of 12,000 ... |  |  |
| CNS正样本集 | 33 | `10.1038/s41587-024-02123-8` | http_error | Deep learning-based variant calling from... |  |  |
| CNS正样本集 | 34 | `10.1038/s41586-023-05912-8` | http_error | Pan-cancer analysis of whole genomes rev... |  |  |
| CNS正样本集 | 35 | `10.1016/j.cell.2024.02.035` | mismatch | Germline-somatic interaction in cancer p... | Infant microbes and metabolites point to... | 0.26 |
| CNS正样本集 | 36 | `10.1038/s41586-024-07245-8` | http_error | Ultra-deep sequencing reveals mutational... |  |  |
| CNS正样本集 | 37 | `10.1038/s41591-024-02987-2` | http_error | Circulating tumor DNA profiling in early... |  |  |
| CNS正样本集 | 38 | `10.1038/s41588-024-01834-5` | http_error | Structural variant discovery in 15,000 g... |  |  |
| CNS正样本集 | 39 | `10.1038/s41586-024-07583-5` | http_error | Multi-omic profiling reveals determinant... |  |  |
| CNS正样本集 | 41 | `10.1016/j.cell.2024.03.015` | mismatch | A molecular map of multi-omic changes du... | Human iPSC 4R tauopathy model uncovers m... | 0.16 |
| CNS正样本集 | 44 | `10.1038/s41590-024-01876-9` | http_error | Epigenome-transcriptome integration reve... |  |  |
| CNS正样本集 | 46 | `10.1016/j.cell.2023.11.025` | mismatch | Integrative multi-omic profiling of endo... | Structural evolution of fibril polymorph... | 0.32 |
| CNS正样本集 | 47 | `10.1038/s41593-024-01589-2` | http_error | Multi-omics analysis of aging human brai... |  |  |
| CNS正样本集 | 48 | `10.1038/s41586-024-07125-3` | http_error | Metabolome-genome integration reveals me... |  |  |
| CNS正样本集 | 49 | `10.1038/s41571-024-00892-8` | http_error | Reactive oxygen species signaling in can... |  |  |
| CNS正样本集 | 50 | `10.1016/j.ccell.2024.04.006` | mismatch | Pan-cancer analysis of tumor mutational ... | Career trajectories of MD-PhD physician ... | 0.34 |
| CNS正样本集 | 51 | `10.1038/s41580-024-00712-5` | http_error | Hippo-YAP signaling pathway orchestrates... |  |  |
| CNS正样本集 | 52 | `10.1038/s41593-024-01612-4` | http_error | Transcriptomic meta-analysis of neurodeg... |  |  |
| CNS正样本集 | 53 | `10.1038/s41577-024-01023-8` | http_error | NF-κB signaling in chronic inflammation ... |  |  |
| CNS正样本集 | 54 | `10.1136/ard-2024-225678` | http_error | Integrative pathway analysis of multi-om... |  |  |
| CNS正样本集 | 55 | `10.1038/s41586-024-07189-3` | mismatch | Single-cell transcriptomic analysis reve... | Double-side 2D/3D heterojunctions for in... | 0.29 |
| CNS正样本集 | 56 | `10.1016/j.cell.2024.05.023` | mismatch | Metabolic pathway rewiring in drug-resis... | An atlas of human vector-borne microbe i... | 0.35 |
| CNS正样本集 | 58 | `10.1056/NEJMoa2401573` | http_error | Transcriptomic signatures of treatment r... |  |  |
| CNS正样本集 | 59 | `10.1038/s41588-024-01745-3` | mismatch | Bulk RNA-seq differential expression ana... | GAGE-seq concurrently profiles multiscal... | 0.33 |
| CNS正样本集 | 60 | `10.1016/j.cell.2024.04.018` | mismatch | Longitudinal transcriptomic profiling of... | An age-progressive platelet differentiat... | 0.27 |
| CNS正样本集 | 63 | `10.1038/s41591-024-02954-3` | mismatch | Cell-free RNA transcriptomic profiling f... | Immune signatures of disease stages and ... | 0.39 |
| CNS正样本集 | 64 | `10.1016/j.cmet.2024.03.012` | mismatch | Exercise-induced transcriptomic changes ... | The intersection of frailty and metaboli... | 0.20 |
| CNS正样本集 | 66 | `10.1016/j.cell.2024.02.042` | mismatch | Cell type discovery in the human heart u... | It took a long, long time: Ras and the r... | 0.23 |
| CNS正样本集 | 67 | `10.1038/s41588-024-01689-4` | http_error | High-resolution single-cell atlas of the... |  |  |
| CNS正样本集 | 68 | `10.1038/s41592-024-02234-9` | http_error | Integration of 100 single-cell datasets ... |  |  |
| CNS正样本集 | 69 | `10.1038/s41588-023-01567-9` | mismatch | Trajectory inference reveals development... | m6A methylation of super-enhancer RNAs f... | 0.42 |
| CNS正样本集 | 70 | `10.1016/j.cmet.2024.01.008` | mismatch | Cross-species single-cell analysis of pa... | Itaconate impairs immune control of Plas... | 0.21 |
| CNS正样本集 | 71 | `10.1038/s41587-024-02198-3` | http_error | Deep learning-based clustering of spatia... |  |  |
| CNS正样本集 | 72 | `10.1038/s41587-023-02028-2` | http_error | Reference mapping of 5 million single ce... |  |  |
| CNS正样本集 | 75 | `10.1126/science.adn6245` | http_error | Foundation model for predicting effects ... |  |  |

## 标题不匹配详情（可能是 DOI 错误或标题简化）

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

### CNS正样本集 第86行
- **DOI**: `10.1101/gr.278456.123`
- **表内标题**: Bayesian deconvolution framework for dissecting cellular heterogeneity in epigenomic data
- **Crossref标题**: Accelerated somatic mutation calling for whole-genome and whole-exome sequencing data from heterogenous tumor samples
- **相似度**: 0.36
- **期刊**: Genome Research

### CNS正样本集 第88行
- **DOI**: `10.1016/j.ccell.2024.03.007`
- **表内标题**: Single-cell informed deconvolution reveals myeloid cell diversity in pancreatic cancer
- **Crossref标题**: Having the cake and eating it? Clofazimine boosts immunotherapy while limiting side effects
- **相似度**: 0.23
- **期刊**: Cancer Cell

### CNS正样本集 第97行
- **DOI**: `10.1016/j.cell.2024.03.028`
- **表内标题**: Single-cell ATAC-seq reveals chromatin regulatory programs in cancer
- **Crossref标题**: A glycolytic metabolite that drives BRCA2 haploinsufficiency
- **相似度**: 0.09
- **期刊**: Cell

### CNS正样本集 第99行
- **DOI**: `10.1038/s41590-024-01856-3`
- **表内标题**: Epigenetic reprogramming during immune checkpoint therapy revealed by ChIP-seq
- **Crossref标题**: Cell shape sensing licenses dendritic cells for homeostatic migration to lymph nodes
- **相似度**: 0.27
- **期刊**: Nature Immunology

### CNS正样本集 第103行
- **DOI**: `10.1016/j.cell.2024.04.023`
- **表内标题**: Drug response signatures predict clinical benefit of combination therapies
- **Crossref标题**: Osr2 functions as a biomechanical checkpoint to aggravate CD8+ T cell exhaustion in tumor
- **相似度**: 0.39
- **期刊**: Cell

### CNS正样本集 第106行
- **DOI**: `10.1093/bioinformatics/btae234`
- **表内标题**: Pathway activity inference from transcriptomics using single-sample GSEA variants
- **Crossref标题**: REUNION: transcription factor binding prediction and regulatory association inference from single-cell multi-omics data
- **相似度**: 0.35
- **期刊**: Bioinformatics

### CNS正样本集 第110行
- **DOI**: `10.1016/j.cell.2024.05.018`
- **表内标题**: Dynamic transcriptomic landscape of wound healing in diabetic patients
- **Crossref标题**: The ribotoxic stress response drives UV-mediated cell death
- **相似度**: 0.29
- **期刊**: Cell

### CNS正样本集 第112行
- **DOI**: `10.1038/s41588-024-01689-8`
- **表内标题**: RNA velocity analysis reveals lineage bifurcation in intestinal stem cells
- **Crossref标题**: Single-cell multi-ome regression models identify functional and disease-associated enhancers and enable chromatin potential analysis
- **相似度**: 0.17
- **期刊**: Nature Genetics

### CNS正样本集 第114行
- **DOI**: `10.1038/s41587-024-02156-9`
- **表内标题**: Replicability of single-cell atlases across laboratories and platforms
- **Crossref标题**: Biologic patent challenges under the America Invents Act
- **相似度**: 0.24
- **期刊**: Nature Biotechnology

### CNS正样本集 第120行
- **DOI**: `10.1053/j.gastro.2024.03.018`
- **表内标题**: Fine-mapping and colocalization reveal drug target genes for inflammatory bowel disease
- **Crossref标题**: Relative Efficacies of Interventions to Improve the Quality of Screening-Related Colonoscopy: A Systematic Review and Network Meta-Analysis of Randomized Controlled Trials
- **相似度**: 0.27
- **期刊**: Gastroenterology

