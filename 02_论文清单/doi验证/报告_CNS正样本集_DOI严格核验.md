# CNS正样本集 DOI-标题严格核验报告

日期：2026-06-02 05:35 UTC
输入文件：`medge_bench/02_论文清单/paper_list.xlsx`
核验范围：`CNS正样本集`，共 268 条带 DOI 记录。

## 输出文件

- TSV：`medge_bench/02_论文清单/doi验证/数据_CNS正样本集_DOI严格核验.tsv`
- Excel sheet：`CNS正样本集_DOI严格核验`
- Crossref 缓存：`medge_bench/02_论文清单/doi验证/crossref_cache_cns_strict.json`
- 写入前备份：`medge_bench/02_论文清单/paper_list.before_cns_strict_validation.xlsx`

## 结论统计

| 结论 | 数量 |
|---|---:|
| 通过 | 28 |
| 标题略写待确认 | 2 |
| 需修正DOI | 9 |
| 候选DOI待人工确认 | 31 |
| 需人工确认目标论文 | 198 |

## 高置信 DOI 修正

| 源行 | 当前 DOI | 建议 DOI | 表内标题 | 建议/元数据标题 | 备注 |
|---:|---|---|---|---|---|
| 228 | `10.1126/sciimmunol.adn4970` | `10.1126/sciimmunol.add6774` | Targeting T cell plasticity in kidney and gut inflammation by in vivo single-cell CRISPR screening | Targeting T cell plasticity in kidney and gut inflammation by pooled single-cell CRISPR screening | 当前DOI未高置信匹配；Crossref标题反查找到高置信不同DOI。 |
| 233 | `10.1038/s41591-025-03922-1` | `10.1038/s41591-025-03982-3` | A multimodal whole-slide foundation model for pathology | A multimodal whole-slide foundation model for pathology | 当前DOI未高置信匹配；Crossref标题反查找到高置信不同DOI。 |
| 236 | `10.1038/s12276-025-01457-x` | `10.1038/s12276-026-01718-y` | Machine learning-based integration of transcriptome and digital pathology images for predicting chemoresistance in muscle-invasive bladder cancer | Machine learning-based integration of transcriptome and digital pathology for predicting chemoresistance in muscle-invasive bladder cancer | 当前DOI未高置信匹配；Crossref标题反查找到高置信不同DOI。 |
| 248 | `10.1038/s41586-025-09052-9` | `10.1038/s41586-025-09290-7` | Structural variation in 1,019 diverse humans from long-read sequencing | Structural variation in 1,019 diverse humans based on long-read sequencing | 当前DOI未高置信匹配；Crossref标题反查找到高置信不同DOI。 |
| 249 | `10.1038/s41588-026-02419-5` | `10.1038/s41588-026-02537-7` | A repeat expansion in GOLGA8A is a major risk factor for atypical frontotemporal lobar degeneration with ubiquitinated inclusions | A repeat expansion in GOLGA8A is a major risk factor for atypical frontotemporal lobar degeneration with ubiquitin-positive inclusions | 当前DOI未高置信匹配；Crossref标题反查找到高置信不同DOI。 |
| 252 | `10.1038/s41586-025-08849-y` | `10.1038/s41586-025-09584-w` | Somatic mutation and selection at population scale | Somatic mutation and selection at population scale | 当前DOI未高置信匹配；Crossref标题反查找到高置信不同DOI。 |
| 253 | `10.1038/s41586-026-08934-8` | `10.1038/s41586-026-10542-3` | Universal transcriptomic hallmarks of mammalian ageing and rejuvenation | Universal transcriptomic hallmarks of mammalian ageing and mortality | 当前DOI未高置信匹配；Crossref标题反查找到高置信不同DOI。 |
| 260 | `10.1038/s41467-026-60607-4` | `10.1038/s41467-026-72762-5` | High-resolution multi-omics enhances prediction and detection of smORF-encoded proteins in the human gut microbiome | High-resolution multi-omics enhances prediction and detection of smORF-encoded proteins in the human gut microbiome | 当前DOI未高置信匹配；Crossref标题反查找到高置信不同DOI。 |
| 261 | `10.1038/s41591-025-03887-1` | `10.1038/s41591-025-03957-4` | Microbial signals in primary and metastatic brain tumors | Microbial signals in primary and metastatic brain tumors | 当前DOI未高置信匹配；Crossref标题反查找到高置信不同DOI。 |

## 候选 DOI 待人工确认

| 源行 | 当前 DOI | 建议 DOI | 表内标题 | 建议/元数据标题 | 备注 |
|---:|---|---|---|---|---|
| 8 | `10.1164/ajrccm-conference.2012.185.1_meetingabstracts.a2512` | `10.1038/s41586-026-10330-z` | A genome-wide association study of GLP-1 receptor agonist response | Genetic predictors of GLP1 receptor agonist weight loss and side effects. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 18 | `10.1093/hmg/ddae024` | `10.26226/morressier.5d9b6228ea541d6ca84937ab` | Trans-ancestry genome-wide association study of type 2 diabetes in 1.4 million individuals | Trans-ethnic association study of type 2 diabetes in more than a million individuals | 标题反查有中等置信不同DOI，但标题可能过泛或主题偏移，需人工确认。 |
| 22 | `10.1038/s41562-024-01834-5` | `10.1186/s12888-026-07775-x` | Polygenic risk scores for schizophrenia predict cognitive trajectory from childhood | Polygenic risk for schizophrenia predicting test-measured and self-reported cognitive performance in individuals without psychosis. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 28 | `10.1038/s41588-023-01489-2` | `10.1371/journal.pgen.1006728` | Multi-ethnic genome-wide association study of blood pressure identifies novel loci | Single-trait and multi-trait genome-wide association analyses identify novel loci for blood pressure in African-ancestry populations. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 33 | `10.1038/s41587-024-02123-8` | `10.1101/2024.11.17.624050` | Deep learning-based variant calling from long-read sequencing data | Clair3-RNA: A deep learning-based small variant caller for long-read RNA sequencing data | 标题反查有中等置信不同DOI，但标题可能过泛或主题偏移，需人工确认。 |
| 47 | `10.1038/s41593-024-01589-2` | `10.1038/s43587-024-00583-6` | Multi-omics analysis of aging human brain reveals cell-type-specific changes | A single-nuclei paired multiomic analysis of the human midbrain reveals age- and Parkinson's disease-associated glial changes. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 52 | `10.1038/s41593-024-01612-4` | `10.1186/s40478-014-0093-y` | Transcriptomic meta-analysis of neurodegenerative diseases reveals convergent pathways | Integrated multi-cohort transcriptional meta-analysis of neurodegenerative diseases. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 55 | `10.1038/s41586-024-07189-3` | `10.1038/s41598-025-24720-2` | Single-cell transcriptomic analysis reveals immune checkpoint pathway heterogeneity in tumor microenvironment | Single-cell RNA sequencing reveals age-related heterogeneity in the tumor microenvironment of breast cancer patients. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 57 | `10.1038/s41586-024-07493-y` | `10.1152/ajplung.00191.2025` | Single-cell transcriptomic atlas of the human lung across development and disease | A spatial transcriptomic atlas of acute neonatal lung injury across development and disease severity. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 58 | `10.1056/NEJMoa2401573` | `10.1016/j.micres.2026.128511` | Transcriptomic signatures of treatment response in inflammatory bowel disease | Multi-omics gut microbiome signatures for treat-to-target management in inflammatory bowel disease. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 76 | `10.1038/s41591-024-02879-7` | `10.3389/fmicb.2020.00048` | Machine learning models predict antibiotic resistance from whole-genome sequences | Evaluation of Machine Learning Models for Predicting Antimicrobial Resistance of Actinobacillus pleuropneumoniae From Whole Genome Sequences. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 122 | `10.1038/s41593-024-01578-8` | `10.1016/j.bbr.2026.116068` | Transcriptome-wide association study with colocalization identifies schizophrenia risk genes | Transcriptomic integration nominates FOXN2 as a candidate schizophrenia risk gene. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 143 | `10.1038/s41587-024-02156-8` | `10.1038/s41592-021-01276-3` | Spatial metabolomics reveals metabolic zonation in the liver microenvironment | SEAM is a spatial single nuclear metabolomics method for dissecting tissue microenvironment. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 153 | `10.1038/s41592-024-02234-8` | `10.1038/s41467-025-56523-4` | Benchmarking multi-omic integration methods for single-cell data | Spatial integration of multi-omics single-cell data with SIMO. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 163 | `10.1038/s41587-024-02198-4` | `10.1016/bs.pmbts.2026.01.011` | Transfer learning from single-cell models to spatial transcriptomics data | Artificial Intelligence in single-cell and spatial transcriptomics data analyses. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 167 | `10.1038/s41587-024-02156-4` | `10.1186/s13059-024-03254-2` | SCEPTRE: robust analysis of single-cell CRISPR screens with improved statistical power | Robust differential expression testing for single-cell CRISPR screens at low multiplicity of infection. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 170 | `10.1038/s41587-024-02198-6` | `10.1016/j.gde.2019.04.004` | Base editing screens identify therapeutic vulnerabilities in leukemia | Genome-scale drop-out screens to identify cancer cell vulnerabilities in AML. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 173 | `10.1038/s41587-024-02156-7` | `10.1109/JBHI.2026.3650933` | Deep learning predicts drug combination synergy across cancer cell lines | Order-Aware Deep Learning for Drug Combination Benefit Prediction in Cancer Cell Lines. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 183 | `10.2340/00015555-3514` | `10.1002/9781119593058.ch9` | Integrated multi-omics of the skin microbiome in atopic dermatitis | Dysbiosis of the Skin Microbiome in Atopic Dermatitis | 标题反查有中等置信不同DOI，但标题可能过泛或主题偏移，需人工确认。 |
| 184 | `10.1038/s41564-024-01678-3` | `10.1016/j.jhazmat.2026.142147` | Functional metagenomics reveals antibiotic resistance gene reservoirs in urban microbiomes | Non-biodegradable microplastics amplify antibiotic resistance and pathogen spread in bay plastisphere. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 190 | `10.1093/bioinformatics/btae189` | `10.1093/bioinformatics/btag212` | Benchmarking metagenomic binning tools for strain-level resolution | StrainMake: reproducible hybrid metagenomics with MAG recovery and strain-level resolution. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 195 | `10.1038/s41586-024-07392-2` | `10.1101/2025.10.20.683167` | Whole-genome cell-free DNA analysis for comprehensive cancer detection | Knowledge-informed multimodal cfDNA analysis improves sensitivity and generalization in cancer detection. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 198 | `10.1016/j.tins.2018.05.005` | `10.1136/jnnp-2022-330931` | Epigenetic age acceleration and risk of neurodegenerative diseases | Epigenetic clocks in neurodegenerative diseases: a systematic review. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 209 | `10.3390/ijms27010379` | `10.32604/or.2026.074185` | Digital pathology and genomic data integration for precision oncology | Navigating the Labyrinth of Hepatocellular Carcinoma: Leveraging AI/ML for Precision Oncology. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 222 | `10.1038/s41588-025-02161-x` | `10.1038/s41588-025-02158-6` | Longitudinal single-cell multiomic atlas of high-risk neuroblastoma | Longitudinal single-cell multiomic atlas of high-risk neuroblastoma reveals chemotherapy-induced tumor microenvironment rewiring. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 223 | `10.1038/s41467-025-58728-9` | `10.1038/s41467-025-65757-1` | Single-cell multiomics analysis reveals CTCF as a key regulator in embryonic lung development | Single-cell multiomics analysis reveals CTCF as a key regulator of lung morphogenesis and progenitor maintenance. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 227 | `10.1038/s41594-026-01605-2` | `10.1096/mmdmr2025.s05.p01` | MitoPerturb-Seq identifies gene-specific single-cell mitochondrial phenotypes | MitoPerturb-Seq identifies gene-specific single-cell responses to mitochondrial DNA depletion | 标题反查有中等置信不同DOI，但标题可能过泛或主题偏移，需人工确认。 |
| 242 | `10.1126/science.adr4039` | `10.1126/science.adp3971` | Platelets sequester extracellular DNA, capturing tumor-derived mutations | Platelets sequester extracellular DNA, capturing tumor-derived and free fetal DNA | 标题反查有中等置信不同DOI，但标题可能过泛或主题偏移，需人工确认。 |
| 255 | `10.1038/s41467-025-59432-z` | `10.1038/s41467-025-66106-y` | An unbiased comparison of epigenetic clocks for healthspan prediction | An unbiased comparison of 14 epigenetic clocks in relation to 174 incident disease outcomes. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 258 | `10.1038/s41467-025-56655-3` | `10.1038/s41467-025-57992-3` | Integrative single-cell metabolomics and phenotypic profiling reveals heterogeneity during oxidative stress and senescence | Integrative single-cell metabolomics and phenotypic profiling reveals metabolic heterogeneity of cellular oxidation and senescence. | PubMed列有不同DOI候选，但表内标题与PubMed标题相似度不足以自动替换。 |
| 262 | `10.1016/j.xcrm.2025.102170` | `10.1016/j.xcrm.2025.102516` | Integrative multi-omics reveals microbial genomic variants linked to autism spectrum disorder | Integrative multi-omics reveals microbial genomic variants driving altered host-microbe interactions in autism spectrum disorder | 标题反查有中等置信不同DOI，但标题可能过泛或主题偏移，需人工确认。 |

## 需人工确认目标论文

| 源行 | 当前 DOI | 建议 DOI | 表内标题 | 建议/元数据标题 | 备注 |
|---:|---|---|---|---|---|
| 4 | `10.1016/j.cell.2024.10.012` | `` | Integrated single-cell multi-omics analysis of cognitive decline in Alzheimer's disease | Recognition of BACH1 quaternary structure degrons by two F-box proteins under oxidative stress | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 5 | `10.1038/s41592-020-01050-y` | `` | Joint analysis of single-cell RNA and protein expression in CITE-seq | Joint analysis of heterogeneous single-cell RNA-seq dataset collections | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 9 | `10.1038/s41591-025-03482-w` | `` | Multi-ancestry biobank analysis of GLP-1 drug response | Multi-ancestry genome-wide association meta-analysis of buprenorphine treatment response | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 10 | `10.1038/s41586-026-04982-x` | `` | Universal aging clock predicts death risk across multiple mammalian species | Universal scaling of species‐abundance distributions across multiple scales | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 11 | `10.1038/s43587-023-00557-y` | `` | Causal epigenetic clocks distinguish between harmful and adaptive changes (EWMR) | How Do Plants Distinguish Between Beneficial and Harmful Microorganisms? | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 12 | `10.1093/gigascience/giag030` | `` | MADRe: modular and scalable pipeline for long-read strain-level metagenomic classification | MADRe: Strain-level metagenomic classification through assembly-driven database reduction | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 14 | `10.1101/2026.01.14.26344096` | `` | Longitudinal analysis of the plasma metabolome in depression and anxiety | Longitudinal Effects of Hope on Depression and Anxiety: A Latent Variable Analysis | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 15 | `10.1016/j.xgen.2025.101104` | `` | Characterization of subclonal variants in HG002 Genome in a Bottle reference material | Characterization of subclonal variants in HG002 Genome in a Bottle reference material as a resource for benchmarking variant callers | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 17 | `10.1038/ncomms12048` | `` | Genome-wide association study of immune cell traits identifies novel susceptibility loci for autoimmune diseases | Genome-wide association study identifies novel susceptibility loci for cutaneous squamous cell carcinoma | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 19 | `10.1038/s41593-024-01578-5` | `` | Large-scale GWAS identifies genetic loci associated with brain cortical thickness and surface area | Large-scale genetic study identifies new susceptibility loci associated with prostate cancer | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 20 | `10.1093/eurheartj/ehu208` | `` | Mendelian randomization analysis of circulating metabolites and coronary artery disease risk | Mendelian randomization studies in coronary artery disease | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 21 | `10.1038/s41467-018-08259-7` | `` | Genome-wide association analyses of chronotype in 697,828 individuals | Genome-wide association analyses of chronotype in 697,828 individuals provides insights into circadian rhythms | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 23 | `10.1038/s41586-024-07923-9` | `` | Rare variant association analysis in 185,000 exomes reveals gene-disease connections | An Effective Gene-Based Rare Variant Association Analysis Pipeline for Case-Control Studies of Disease | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 24 | `10.1038/s41588-024-01891-2` | `` | GWAS of gut microbiome composition in 18,000 individuals identifies host genetic determinants | GWAS of canines identifies potential aging determinants | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 25 | `10.1038/s41593-024-01634-8` | `` | Genome-wide meta-analysis of depression identifies 236 risk loci with biological insights | Genome-Wide Meta-Analysis Identifies Two Novel Risk Loci for Epilepsy | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 26 | `10.1056/NEJMoa2402351` | `` | Phenome-wide association study of clonal hematopoiesis in 500,000 individuals | Monocytosis and its association with clonal hematopoiesis in community-dwelling individuals | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 27 | `10.1038/s41586-023-06592-6` | `` | Genetic architecture of the human plasma proteome reveals causal disease mechanisms | Plasma proteomic associations with genetics and health in the UK Biobank | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 29 | `10.1038/s41586-024-07893-0` | `` | Comprehensive somatic mutation landscape of 10,000 tumors across 33 cancer types | Flickering gamma-ray flashes, the missing link between gamma glows and TGFs | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 30 | `10.18632/oncotarget.14509` | `` | Clonal evolution and driver mutation dynamics in therapy-related myeloid neoplasms | Clonal evolution in therapy-related neoplasms | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 31 | `10.1038/s41586-025-09096-7` | `` | Somatic mosaicism across human tissues at single-cell resolution | The Somatic Mosaicism across Human Tissues Network | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 32 | `10.1038/s41588-023-01456-7` | `` | Mutational signature analysis of 12,000 whole genomes reveals novel processes | Regional Mutational Signature Activities in Cancer Genomes | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 34 | `10.1038/s41586-023-05912-8` | `` | Pan-cancer analysis of whole genomes reveals noncoding driver mutations | Pan-cancer analysis of whole genomes | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 35 | `10.1016/j.cell.2024.02.035` | `` | Germline-somatic interaction in cancer predisposition revealed by paired sequencing | Infant microbes and metabolites point to childhood neurodevelopmental disorders | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 36 | `10.1038/s41586-024-07245-8` | `` | Ultra-deep sequencing reveals mutational burden in normal tissues during aging | Ultra-Deep Sequencing Reveals the Mutational Landscape of Classical Hodgkin Lymphoma | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 37 | `10.1038/s41591-024-02987-2` | `` | Circulating tumor DNA profiling in early-stage cancers reveals minimal residual disease | Circulating Tumor DNA as a Marker of Minimal Residual Disease | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 38 | `10.1038/s41588-024-01834-5` | `` | Structural variant discovery in 15,000 genomes using graph-based genotyping | Abstract 7274: Structural variant signature discovery across &amp;gt;8,000 TCGA whole genomes using QuantHDP | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 39 | `10.1038/s41586-024-07583-5` | `` | Multi-omic profiling reveals determinants of human health and disease | Multi-omic profiling reveals age-related immune dynamics in healthy adults | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 41 | `10.1016/j.cell.2024.03.015` | `` | A molecular map of multi-omic changes during human pregnancy | Human iPSC 4R tauopathy model uncovers modifiers of tau propagation | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 43 | `10.1093/lifemeta/loac034` | `` | Multi-omic landscape of chronic kidney disease progression | A multi-omic landscape of steatosis-to-NASH progression | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 44 | `10.1038/s41590-024-01876-9` | `` | Epigenome-transcriptome integration reveals regulatory circuits in immune cell differentiation | Transcriptome analysis reveals microvascular endothelial cell-dependent pericyte differentiation | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 45 | `10.1016/j.imlet.2014.07.014` | `` | Systems-level multi-omics integration in inflammatory bowel disease | Multi-omics analysis of inflammatory bowel disease | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 46 | `10.1016/j.cell.2023.11.025` | `` | Integrative multi-omic profiling of endometrial cancer | Structural evolution of fibril polymorphs during amyloid assembly | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 48 | `10.1038/s41586-024-07125-3` | `` | Metabolome-genome integration reveals metabolic disease risk architecture | Metabolome and transcriptome integration reveals metabolic profile of hepatocellular carcinoma | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 49 | `10.1038/s41571-024-00892-8` | `` | Reactive oxygen species signaling in cancer immunity and immunotherapy resistance | Reactive Oxygen Species (ROS): Key Components in Cancer Immunotherapy | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 50 | `10.1016/j.ccell.2024.04.006` | `` | Pan-cancer analysis of tumor mutational burden and immune pathway activation | Career trajectories of MD-PhD physician scientists: The loss of women investigators | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 51 | `10.1038/s41580-024-00712-5` | `` | Hippo-YAP signaling pathway orchestrates tissue regeneration and cancer progression | Targeting the Hippo Signaling Pathway for Tissue Regeneration and Cancer Therapy | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 53 | `10.1038/s41577-024-01023-8` | `` | NF-κB signaling in chronic inflammation and age-related diseases | NF‐κB signaling in inflammation and cancer | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 54 | `10.1136/ard-2024-225678` | `` | Integrative pathway analysis of multi-omic data in rheumatoid arthritis | Integrative analysis of multi-omic data for the characteristics of Endometrial Cancer | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 56 | `10.1016/j.cell.2024.05.023` | `` | Metabolic pathway rewiring in drug-resistant cancers revealed by CRISPR screening | An atlas of human vector-borne microbe interactions reveals pathogenicity mechanisms | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 59 | `10.1038/s41588-024-01745-3` | `` | Bulk RNA-seq differential expression analysis reveals subtype-specific drivers in breast cancer | GAGE-seq concurrently profiles multiscale 3D genome organization and gene expression in single cells | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 60 | `10.1016/j.cell.2024.04.018` | `` | Longitudinal transcriptomic profiling of SARS-CoV-2 infection reveals immune trajectory | An age-progressive platelet differentiation path from hematopoietic stem cells causes exacerbated thrombosis | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 61 | `10.33545/26649926.2025.v7.i1d.680` | `` | Spatial transcriptomics reveals gene expression gradients in the developing human brain | Spatial transcriptomics mapping of gene expression in developing mouse brain cortex | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 62 | `10.1016/s1471-4914(02)00004-7` | `` | Nanoparticle-mediated gene delivery to immune cells: transcriptomic evaluation | Nanoparticle-mediated gene delivery to tumour neovasculature | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 63 | `10.1038/s41591-024-02954-3` | `` | Cell-free RNA transcriptomic profiling for non-invasive cancer detection | Immune signatures of disease stages and outcomes in myocardial infarction | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 64 | `10.1016/j.cmet.2024.03.012` | `` | Exercise-induced transcriptomic changes in human skeletal muscle across training states | The intersection of frailty and metabolism | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 66 | `10.1016/j.cell.2024.02.042` | `` | Cell type discovery in the human heart using single-nucleus multi-omics | It took a long, long time: Ras and the race to cure cancer | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 67 | `10.1038/s41588-024-01689-4` | `` | High-resolution single-cell atlas of the human kidney reveals disease-associated cell states | A Multimodal Single Cell and Spatial Atlas of the Human Kidney in Health and Disease Delineates Cell States Associated with CKD Outcomes | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 68 | `10.1038/s41592-024-02234-9` | `` | Integration of 100 single-cell datasets reveals a universal immune cell taxonomy | Integration of single‐cell proteomic datasets through distinctive proteins in cell clusters | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 69 | `10.1038/s41588-023-01567-9` | `` | Trajectory inference reveals developmental continuum in human hematopoiesis | m6A methylation of super-enhancer RNAs facilitates chromatin accessibility | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 70 | `10.1016/j.cmet.2024.01.008` | `` | Cross-species single-cell analysis of pancreatic islets identifies conserved cell types | Itaconate impairs immune control of Plasmodium by enhancing mtDNA-mediated PD-L1 expression in monocyte-derived dendritic cells | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 71 | `10.1038/s41587-024-02198-3` | `` | Deep learning-based clustering of spatial transcriptomics data reveals tumor niches | Clustering spatial transcriptomics data | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 72 | `10.1038/s41587-023-02028-2` | `` | Reference mapping of 5 million single cells enables rapid annotation of new datasets | Supervised classification enables rapid annotation of cell atlases | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 73 | `10.1109/tcbb.2020.3046945` | `` | Deep learning prediction of protein-ligand binding affinity for drug discovery | Deep Learning in Drug Design: Protein-Ligand Binding Affinity Prediction | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 74 | `10.1371/journal.pcbi.1010812` | `` | Graph neural networks predict drug-drug interactions from molecular structure | A dual graph neural network for drug–drug interactions prediction based on molecular structure and interactions | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 75 | `10.1126/science.adn6245` | `` | Foundation model for predicting effects of genetic variants on gene expression | THE INFLUENCE OF GENETIC VARIANTS ON BIGLYCAN GENE EXPRESSION | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 77 | `10.1038/s41587-024-02112-5` | `` | AlphaFold-based protein stability prediction enables rapid variant effect mapping | Evaluation of AlphaFold structure-based protein stability prediction on missense variations in cancer | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 78 | `10.1038/s41591-024-02935-6` | `` | Predicting patient survival from multi-modal clinical and molecular data using transformers | Retraction Note: Pericyte degeneration causes white matter dysfunction in the mouse central nervous system | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 79 | `10.1038/s41586-024-07392-0` | `` | Deep generative models design functional protein sequences with desired properties | Deep generative models for T cell receptor protein sequences | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 80 | `10.3233/shti240574` | `` | Explainable AI for clinical risk prediction in cardiovascular disease | Explainable AI Modeling in the Prediction of Cardiovascular Disease Risk | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 81 | `10.1038/s41588-024-01712-6` | `` | Comprehensive single-cell reference atlas enables accurate bulk deconvolution of tumor microenvironment | A single cell atlas of the human liver tumor microenvironment | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 82 | `10.1038/s41587-024-02145-y` | `` | Reference-free deconvolution reveals hidden cell populations in bulk tissue RNA-seq | A new class of antibiotics acts as molecular glue | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 83 | `10.1038/s41588-024-01678-3` | `` | Cell-type-specific eQTL mapping using deconvolution of bulk brain tissue | Cell type eQTL deconvolution of bronchial epithelium through integration of single cell and bulk RNA-seq | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 84 | `10.1038/s41592-024-02234-5` | `` | Spatial deconvolution of Visium data using single-cell references across human tissues | Comparing classifier performance with baselines | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 85 | `10.1038/s41591-024-02891-4` | `` | Immune cell deconvolution of tumor-infiltrating lymphocytes predicts immunotherapy response | Early clonal expansion of tumor-infiltrating lymphocytes predicts response to immune checkpoint therapy | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 86 | `10.1101/gr.278456.123` | `` | Bayesian deconvolution framework for dissecting cellular heterogeneity in epigenomic data | Accelerated somatic mutation calling for whole-genome and whole-exome sequencing data from heterogenous tumor samples | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 87 | `10.1186/s13059-024-03189-6` | `` | Cross-tissue cell composition estimation using methylation deconvolution | Deconvolution of immune cell composition and biological age of hepatocellular carcinoma using DNA methylation | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 88 | `10.1016/j.ccell.2024.03.007` | `` | Single-cell informed deconvolution reveals myeloid cell diversity in pancreatic cancer | Having the cake and eating it? Clofazimine boosts immunotherapy while limiting side effects | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 89 | `10.1182/blood.2024024567` | `` | Multi-omic integration improves survival prediction in acute myeloid leukemia | Venetoclax + Azacitidine Improves Survival in Acute Myeloid Leukemia | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 90 | `10.3892/ol.2019.10275` | `` | Deep learning-based survival analysis reveals prognostic biomarkers in glioblastoma | ceRNA network analysis reveals prognostic markers for glioblastoma | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 91 | `10.1056/NEJMoa2401234` | `` | Clonal hematopoiesis and cardiovascular mortality in 400,000 individuals | Clonal hematopoiesis, aging, and cardiovascular diseases | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 92 | `10.1186/s13059-015-0584-6` | `` | DNA methylation age acceleration predicts all-cause mortality in diverse populations | DNA methylation age of blood predicts all-cause mortality in later life | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 93 | `10.1038/s41586-024-07289-8` | `` | Tumor mutational landscape and immune contexture jointly predict immunotherapy survival | Cancer immune contexture and immunotherapy | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 94 | `10.1161/CIRCULATIONAHA.124.067890` | `` | Longitudinal proteomics reveals dynamic biomarkers for heart failure prognosis | Proteomics Analysis of Serum Reveals Potential Biomarkers for Heart Failure Patients with Phlegm-Blood Stasis Syndrome | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 95 | `10.1007/s11427-025-3039-0` | `` | Chromatin accessibility landscape of the human brain across development | Chromatin accessibility landscape during mammalian preimplantation development | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 96 | `10.1038/s41592-024-02198-7` | `` | CUT&Tag profiling of histone modifications in rare primary cells | Genome-Wide Profiling of Histone Modifications in Fission Yeast Using CUT&amp;Tag | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 97 | `10.1016/j.cell.2024.03.028` | `` | Single-cell ATAC-seq reveals chromatin regulatory programs in cancer | A glycolytic metabolite that drives BRCA2 haploinsufficiency | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 98 | `10.1038/s41588-024-01689-2` | `` | Chromatin conformation capture reveals 3D genome organization in stem cell differentiation | 3C (Chromatin Conformation Capture): A Technique to Study Chromatin Organization | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| 99 | `10.1038/s41590-024-01856-3` | `` | Epigenetic reprogramming during immune checkpoint therapy revealed by ChIP-seq | Cell shape sensing licenses dendritic cells for homeostatic migration to lymph nodes | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 100 | `10.53846/goediss-11897` | `` | Multi-resolution analysis of enhancer-promoter interactions in gene regulation | High-resolution analysis of enhancer-promoter interactions and chromatin hubs | 当前DOI可解析，但解析标题与表内标题不匹配，且没有高置信替代DOI。 |
| 101 | `10.1038/s41587-024-02156-3` | `` | Single-cell gene set enrichment analysis reveals cell-type-specific pathway activation | Single-Cell Network Analysis Reveals Cell-Type–Specific Pathology following Retinal Detachment | 当前DOI无法通过Crossref解析，且标题/PubMed反查未给出高置信替代。 |
| ... | ... | ... | 另有 118 条，见 TSV/Excel | ... | ... |

## 方法说明

- Crossref DOI 直查：`https://api.crossref.org/works/{doi}`。
- Crossref 标题反查：`https://api.crossref.org/works?query.title=...`。
- 结合工作簿现有 PubMed 列作为辅助证据；当 PubMed DOI 与当前 DOI 不一致且标题相似度不足时，不自动替换。
- 本轮采用严格阈值，避免 `A Genome-Wide Association Study Of Bronchodilator Response` 这类泛标题重合被误判为 GLP-1 论文通过。
