<!-- TASK_ID: medge-002-1 -->

# Task: Inferring Gene Regulatory Networks from Single-Cell Multiome Data Using Atlas-Scale External Data

## Question

You are given single-cell SNARE-seq data (RNA + ATAC-seq) from human brain cortex samples at different developmental stages (adult and postnatal day 0), along with cell line mixture controls. Your goal is to:

1. Integrate the multiome data (RNA + ATAC modalities) from SNARE-seq
2. Infer gene regulatory networks (GRNs) by leveraging both the multiome data and external atlas-scale bulk data
3. Identify the top 10 key transcription factors (TFs) that drive cell type-specific regulation in brain cortex development

Provide a ranked list of key TFs and explain the biological rationale for each.

## Data Files

数据在 `/app/data/` 目录下，保持原始格式：

- `GSE126074_AdBrainCortex_SNAREseq_cDNA.*`: Adult brain cortex SNARE-seq RNA data (barcodes, counts matrix, genes)
- `GSE126074_AdBrainCortex_SNAREseq_chromatin.*`: Adult brain cortex SNARE-seq ATAC data (barcodes, counts matrix, peaks)
- `GSE126074_P0_BrainCortex_SNAREseq_cDNA.*`: Postnatal day 0 brain cortex SNARE-seq RNA data
- `GSE126074_P0_BrainCortex_SNAREseq_chromatin.*`: Postnatal day 0 brain cortex SNARE-seq ATAC data
- `GSE126074_CellLineMixture_SNAREseq_*`: Cell line mixture control SNARE-seq data
- `GSE126074-GPL*_series_matrix.txt`: GEO series metadata
- `41587_2024_2182_MOESM2_ESM.xlsx`: Supplementary information from the original paper
- `LINGER-main/`: LINGER tool source code and documentation for GRN inference

## Required Outputs

You MUST create the following output files:

### 1. Analysis Trace (`/app/trace.md`)

Document your complete analysis process in markdown format, following this structure. This trace is evaluated by an expert judge: thoroughness and clarity directly affect your score.

**Required sections (use these as headings in your trace):**

1. **Objective**: Restate the question; define what "success" looks like.
2. **Data Sources**: For each file: name, dimensions, key columns, example values for any column you'll filter or group by, data quality notes.
3. **Approach**: Numbered analytical steps. For each step, document:
   - **Description**: what was done.
   - **Decision and rationale**: which method, threshold, normalization, or filter was chosen, and why; what alternatives were considered or rejected; any assumption or judgment call.
   - **Code**: paste the actual code (Python / R / shell) used for each non-trivial operation in this step. Use real, copy-pasteable code (not pseudocode).
   - **Quantitative intermediate result** (counts, p-values, dimensions after filtering).
4. **Results**: Specific quantitative findings (numbers, gene names, statistics); biological interpretation; limitations.
5. **References**: Real, identifiable citations (author + year, DOI, PubMed ID, named database) for biological mechanisms and methodology choices.

**Key principles:**
- Show intermediate result counts at every filtering step
- Name specific entities and quantities, avoid vague summaries
- Justify analytical choices explicitly
- Ground biological claims in real references
- State what the analysis cannot conclude (limitations)

### 2. Final Answer (`/app/answer.txt`)

Write your final answer to the question above in plain text format. Include:
- Ranked list of top 10 key TFs
- Brief biological rationale for each TF
- Confidence level for each TF (high/medium/low)

### 3. GRN Network (`/app/output/grn_network.csv`)

Gene regulatory network with TF-target relationships:
- Columns: TF, target, weight, evidence_type
- Should include both cis-regulatory (TF-RE) and trans-regulatory (TF-TG) relationships

### 4. TF Activity Scores (`/app/output/tf_activity.csv`)

Transcription factor activity scores per cell:
- Columns: cell_id, TF, activity_score
- Should cover at least top 50 TFs across different cell types

## Environment

- Python 3.10 and R are pre-installed
- LINGER tool is available in `/app/data/LINGER-main/`
- Install additional packages as needed (scanpy, anndata, torch, etc.)
- Internet access is available for package installation
- **You may search for method documentation, tool references, and general domain knowledge.**
- **Do not search for or read the specific source paper, figures, or supplementary materials** that this dataset comes from.

## Hints

- The LINGER tool in `/app/data/LINGER-main/` is specifically designed for this type of analysis
- SNARE-seq data requires careful handling of RNA and ATAC modalities separately before integration
- Consider developmental stage differences (adult vs P0) when identifying key TFs
- Use the supplementary Excel file for additional metadata about samples and experimental design
