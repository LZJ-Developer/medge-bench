 ## 目标
  我正在构建 Medge-bench，一个面向生物医学数据分析的 LLM Agent 评测基准（类似
  BiomniBench-DA，但扩展了任务类型和评测维度）。我需要你帮我完成两项前置调研：

  1. **定义 Medge-bench 的任务类型体系**（在 BiomniBench-DA 的 17 种任务类型基础上扩展）
  2. **拉取约 175 篇候选论文清单**（175 篇 CNS 正样本）

  ---

  ## 第一部分：任务类型体系

  ### 已知：BiomniBench-DA 的 17 种任务类型
  以下 17 种来自 BiomniBench-DA（2026年5月论文），覆盖 100 个数据分析任务：

  1. Association testing (11%)
  2. Mutation analysis (10%)
  3. Multi-omic integration (10%)
  4. Pathway enrichment (8%)
  5. Differential expression (8%)
  6. Clustering (8%)
  7. Predictive modeling (7%)
  8. Cell-composition analysis (7%)
  9. Survival analysis (6%)
  10. Chromatin profiling (5%)
  11. Signature scoring (4%)
  12. Longitudinal analysis (4%)
  13. Cross-cohort comparison (4%)
  14. GWAS–eQTL colocalization (3%)
  15. T-cell receptor repertoire analysis (少量)
  16. Co-expression network construction (少量)
  17. Cell–cell communication inference (少量)

  ### 需要你调研
  请搜索 2024-2026 年发表在 Nature, Cell, Science 及其子刊上的生物医学数据分析论文，识别 BiomniBench-DA
  **未覆盖**的新兴分析任务类型。重点关注：

  - Spatial transcriptomics / spatial proteomics analysis
  - Single-cell multi-omics integration (CITE-seq, SHARE-seq, etc.)
  - Protein structure / function prediction integration with experimental data
  - CRISPR screen analysis (Perturb-seq, CRISPRi/a screens)
  - Drug-response modeling and pharmacogenomics
  - Microbiome multi-omics integration
  - Long-read sequencing analysis (PacBio, Nanopore)
  - Liquid biopsy / cfDNA analysis
  - Digital pathology / histology image analysis with molecular data integration
  - Epigenomic clock / aging analysis
  - Metabolomics integration
  - Any other emerging analytical paradigms in 2024-2026 CNS papers

  **对每种新任务类型，请提供：**
  - 任务名称（英文）
  - 一句话定义
  - 典型分析问题（举一个真实论文中的例子）
  - 常用数据格式（如 h5ad, .loom, .mtx, .fastq 等）
  - 常用工具/包（如 Seurat, Scanpy, DESeq2 等）
  - 常见陷阱（agent 容易犯的错误）
  - 代表性论文（1-2 篇，含 DOI）

  ---

  ## 第二部分：论文清单

  ### 2A. CNS 正样本（目标 175 篇）

  请从以下期刊中筛选 2020-2026 年发表的生物医学数据分析论文：

  **主刊：**
  - Nature, Science, Cell

  **高影响力子刊：**
  - Nature Medicine, Nature Biotechnology, Nature Methods, Nature Genetics, Nature Cancer, Nature Immunology, Nature
  Neuroscience, Nature Communications, Nature Biomedical Engineering
  - Cancer Cell, Cell Metabolism, Cell Systems, Cell Genomics
  - Science Immunology, Science Translational Medicine, Science Advances
  - 其他：PNAS, Nucleic Acids Research, Genome Biology, Genome Research

  **筛选标准（适合构建评测任务）：**
  - ✅ 包含对公开数据集的多步骤分析流程
  - ✅ 分析方法可复现（有代码或详细方法描述）
  - ✅ 底层数据公开可用（GEO, ArrayExpress, EGA, SRA, PRIDE, 或 supplementary materials）
  - ✅ 研究问题可以转化为一个独立的分析任务
  - ❌ 排除：纯理论/计算方法论文（没有对真实生物数据的分析）
  - ❌ 排除：数据集完全私有或无法获取
  - ❌ 排除：分析过于特殊（仅适用于极窄领域，无通用性）

  **领域分布参考（不需要严格平衡，但尽量覆盖）：**
  - Oncology (肿瘤): ~40%
  - Immunology (免疫): ~15%
  - Metabolic/Endocrine (代谢/内分泌): ~10%
  - Neuroscience (神经): ~10%
  - Cardiovascular (心血管): ~5%
  - General biology (通用生物学): ~10%
  - Other (其他): ~10%

  **对每篇论文，请提供以下字段：**

  | 字段 | 说明 |
  |------|------|
  | Title | 论文完整标题 |
  | DOI | 唯一标识符 |
  | Journal | 期刊名称 |
  | Year | 发表年份 |
  | Task Type | 对应任务类型（从第一部分定义的体系中选择） |
  | Disease Area | 疾病领域 |
  | Data Source | 数据集来源（GEO accession / ArrayExpress / PRIDE / supplementary） |
  | Data Availability | 数据是否公开可用（Yes/No/Partial） |
  | Estimated Difficulty | 简单/中等/困难 |
  | Trap Suitability | 是否适合构建陷阱任务（是/否，基于方法学复杂度） |
  | Selection Rationale | 一句话说明为何选中 |

  请尽可能多地列出论文（目标 175 篇），按任务类型分组展示。如果某类任务论文不足，请标注"该类型论文稀缺"。


  ## 注意事项

  1. 请确保每篇论文的信息准确（标题、DOI、期刊、数据可用性），不要编造论文
  2. 如果某类任务找不到足够的 CNS 论文，请如实说明，不要凑数
  3. PubPeer 负样本请确保确实有实质性讨论，而非仅有一两条评论
  4. 优先选择 2023-2026 年的论文（更新、更有代表性）
  5. 如果某些数据集已被 BiomniBench-DA 使用（来自其 21 篇源论文），请标注，以便我们避免重复

  ---
  使用建议：

  1. 直接复制上面的完整内容粘贴到 Google DeepResearch
  2. DeepResearch 可能需要 5-15 分钟生成报告
  3. 拿到结果后，建议分两步验证：
    - 先验证任务类型体系是否完整（是否需要补充）
    - 再逐批验证论文清单中的 DOI 和数据可用性
  4. 如果 DeepResearch 一次输出不够 200 篇，可以追问："请继续补充 [某任务类型] 的论文，再列 20 篇"