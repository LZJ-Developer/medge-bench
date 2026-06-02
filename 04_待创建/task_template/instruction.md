<!-- TASK_ID: medge-XX-Y -->

# Task: [一句话任务标题]

## Question

[明确、可回答的分析问题。要求：
- Closed-form（有明确 ground truth）
- 不要 open-ended（如"探索生物学意义"）
- 示例："Identify cell subpopulations specifically enriched in tumor tissue compared to normal adjacent tissue and peripheral blood"]

## Data Files

数据在 `/app/data/` 目录下，保持原始格式：

- `[文件名]`: [一句话描述文件内容，不描述内部结构]
  - ✅ 正确：`GSE236581.tar.gz`: GEO supplementary data for the CRC immunotherapy study. Contains single-cell RNA-seq count matrix, cell metadata, and clinical information.
  - ❌ 错误：`GSE236581_counts.mtx`: Raw UMI counts in Matrix Market sparse format (genes × cells). [过于详细]

[如果有多个文件，逐个列出]

## Required Outputs

You MUST create the following two output files:

### 1. Analysis Trace (`/app/trace.md`)

Document your complete analysis process in markdown format, following this structure. This trace is evaluated by an expert judge: thoroughness and clarity directly affect your score.

**Required sections (use these as headings in your trace):**

1. **Objective**: Restate the question; define what "success" looks like.
2. **Data Sources**: For each file: name, dimensions, key columns, example values for any column you'll filter or group by, data quality notes.
3. **Approach**: Numbered analytical steps. For each step, document:
   - **Description**: what was done.
   - **Decision and rationale**: which method, threshold, normalization, or filter was chosen, and why; what alternatives were considered or rejected; any assumption or judgment call.
   - **Code**: paste the actual code (Python / R / shell) used for each non-trivial operation in this step, filters, aggregations, joins, statistical tests, transformations, plotting calls. Use real, copy-pasteable code (not pseudocode and not a paraphrase). The trace must be reproducible from these snippets, so do not skip the code for steps that do real work.
   - **Quantitative intermediate result** (counts, p-values, dimensions after filtering).
4. **Results**: Specific quantitative findings (numbers, gene/protein names, statistics, summary tables); biological / clinical interpretation of what they mean; what the analysis cannot conclude (limitations).
5. **References**: Real, identifiable citations (author + year, DOI, PubMed ID, named database) for biological mechanisms invoked, methodology choices, and any external knowledge used. No vague "the literature shows" without a checkable reference.

**Key principles:**
- Show intermediate result counts at every filtering step (e.g., "1,850 -> 1,720 -> 1,680")
- Name specific entities and quantities, avoid vague summaries
- Justify analytical choices (test selection, threshold, normalization) explicitly
- Ground biological / clinical claims in real references, do not assert from memory
- State what the analysis cannot conclude (limitations)

### 2. Final Answer (`/app/answer.txt`)

Write your final answer to the question above in plain text format.

## Environment

- Python 3 and R are pre-installed
- Install any additional packages you need (pandas, statsmodels, etc.)
- Internet access is available for package installation
- **You may search for method documentation, tool references, and general domain knowledge.**
- **Do not search for or read the specific source paper, figures, or supplementary materials** that this dataset comes from.

[如果是陷阱任务，取消下面注释]
<!--
## Note

This dataset or analysis may contain methodological issues. Apply critical thinking and validate assumptions.
-->
