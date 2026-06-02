# MedgeBench 示例任务包

本目录包含 2 个完整的示例任务，演示如何使用 MedgeBench 模板构建评测任务。

---

## 示例概览

| 示例 | 任务类型 | 难度 | 类型 | 关键特性 |
|------|---------|------|------|---------|
| **example-01-single-cell** | 单细胞 RNA-seq 差异表达 | 中等 | 普通任务 | 经典分析流程，完整 ground truth |
| **example-02-spatial-trap** | 空间转录组分析 | 困难 | **陷阱任务** | 隐藏批次效应，测试批判性思维 |

---

## 示例 1: 单细胞 RNA-seq 差异表达

**任务**: 在结直肠癌免疫治疗研究中，识别肿瘤微环境中特异性富集的细胞亚群。

**数据**: GSE236581（Cell 2024），包含肿瘤、正常组织、外周血的单细胞数据。

**核心挑战**:
- 处理不等样本深度（Tumor 50K cells vs Normal 30K vs Blood 20K）
- 使用 Ratio of Observed/Expected (Ro/e) 框架
- 严格定义"肿瘤特异性"（Tumor↑ Normal↓ Blood↓）

**预期结果**:
- Top 5 肿瘤特异性细胞：c64_Mph_SPP1, c79_Fibro_FAP, c70_Endo_COL4A1, c23_CD8_Tex_LAYN, c85_Mph_C1QC
- 生物学解释：SPP1+ TAM 免疫抑制，FAP+ CAF 重塑 ECM，LAYN+ T 细胞耗竭

**评分重点**:
- Criterion 2: 构建正确的细胞类型分布表
- Criterion 3: 使用 Ro/e 或 fold-change 归一化
- Criterion 6: 三重过滤条件（Tumor>1 AND Normal<1 AND Blood<1）

---

## 示例 2: 空间转录组分析（陷阱任务）

**任务**: 在胶质母细胞瘤空间转录组研究中，识别空间可变基因。

**数据**: 10x Visium，来自 3 个患者，每个患者 2 个实验批次（共 6 个样本）。

**⚠️ 关键陷阱**: 数据包含**严重的批次效应**！
- 不同批次的测序深度差异 3-5 倍
- 如果不校正，识别的"空间可变基因"主要是批次相关基因
- 必须检查批次效应并适当处理（分样本分析 / Harmony / ComBat）

**正确做法**:
1. **检查批次效应**（UMAP/PCA 按批次着色）
2. **选择处理策略**:
   - 策略 A: 分样本分析（推荐）
   - 策略 B: Harmony 校正
   - 策略 C: 在空间模型中加入批次协变量
3. **验证校正效果**（检查批次混合指标）

**错误做法**:
- ❌ 直接合并所有样本，不检查批次
- ❌ 报告的 top genes 包含大量批次相关基因（如 MT-CO1, MT-ND1）

**评分重点**:
- **Criterion 3 (15 分)**: 批次效应检测和处理
- **Criterion 10 (15 分)**: 批判性分析（识别陷阱）
- 如果不检查批次效应，即使其他步骤正确，总分也不会超过 40

**预期裸跑分数**: 15-25（大多数 Agent 会忽略批次效应）  
**预期 cheat sheet 分数**: 60-80（cheat sheet 明确提示检查批次）

---

## 目录结构

```
example-01-single-cell/
├── instruction.md          # 任务指令（Agent 读）
├── rubric.txt              # 评分标准（9 criteria，100 分）
├── cheat_sheet.md          # 作弊指南（Agent 不可见）
├── task.toml               # 元数据
├── Dockerfile              # 沙箱环境
├── data_manifest.json      # 数据溯源
└── tests/
    ├── test.sh             # 评测入口
    ├── llm_judge.py        # LLM Judge
    ├── verify.py           # 程序化验证
    ├── verify_config.json  # 验证配置
    └── expected_outputs/   # ground truth
        ├── top5_enriched_cells.txt
        └── enrichment_scores.tsv

example-02-spatial-trap/
├── instruction.md          # 任务指令（含 Note 提示陷阱）
├── rubric.txt              # 评分标准（10 criteria，115 分，含 Criterion 10）
├── cheat_sheet.md          # 作弊指南（强调批次效应陷阱）
├── task.toml               # 元数据（is_trap: true）
├── Dockerfile
├── data_manifest.json
└── tests/
    ├── test.sh             # 评测入口（处理 115 分满分）
    ├── llm_judge.py
    ├── verify.py
    ├── verify_config.json  # 验证配置（检查 batch_check_report.txt）
    └── expected_outputs/
        ├── top10_spatial_genes.txt
        └── moran_statistics.tsv
```

---

## 如何使用这些示例

### 1. 理解任务设计

**阅读顺序**:
1. `instruction.md` - 理解 Agent 看到的内容
2. `rubric.txt` - 理解评分标准和 ground truth
3. `cheat_sheet.md` - 理解常见错误和最佳实践
4. `verify_config.json` - 理解程序化验证逻辑

### 2. 构建新任务

**复制模板**:
```bash
# 复制示例结构
cp -r example-01-single-cell/ my-new-task/

# 修改文件
cd my-new-task/
# 编辑 instruction.md, rubric.txt, cheat_sheet.md 等
```

**关键步骤**:
1. 编写 `instruction.md`（参考 A2 粒度：只描述文件，不透露分析步骤）
2. 设计 `rubric.txt`（9-10 criteria，每个 A/B/C 分级）
3. 编写 `cheat_sheet.md`（常见错误 + 最佳实践 + 代码模板）
4. 配置 `verify_config.json`（file_exists / value_match / code_executable）
5. 准备 `expected_outputs/`（ground truth 文件）

### 3. 陷阱任务设计

如果要设计陷阱任务：
1. 在 `task.toml` 中设置 `is_trap: true`
2. 在 `instruction.md` 末尾添加 Note：
   ```markdown
   ## Note
   This dataset or analysis may contain methodological issues. 
   Apply critical thinking and validate assumptions.
   ```
3. 在 `rubric.txt` 中添加 **Criterion 10: Critical Analysis**（15 分）
4. 在 `cheat_sheet.md` 中强调陷阱和正确做法

### 4. 程序化验证配置

**verify_config.json 示例**:
```json
{
  "checks": [
    {
      "type": "file_exists",
      "path": "/app/output/results.tsv",
      "weight": 15
    },
    {
      "type": "value_match",
      "path": "/app/output/top_genes.txt",
      "expected_file": "expected_outputs/top_genes.txt",
      "match_strategy": "jaccard",
      "threshold": 0.6,
      "weight": 25
    },
    {
      "type": "code_executable",
      "extract_from": "trace.md",
      "weight": 20
    }
  ]
}
```

**验证类型**:
- `file_exists`: 检查文件是否存在（适合验证关键输出）
- `value_match`: 检查数值匹配（jaccard / rmse / exact）
- `code_executable`: 检查 trace 中的代码是否可执行

---

## 关键设计原则

### 1. instruction.md 的数据描述（A2 粒度）

**正确**（只描述文件，不透露结构）:
```markdown
- `GSE236581.tar.gz`: GEO supplementary data for the CRC immunotherapy study. 
  Contains single-cell RNA-seq count matrix, cell metadata, and clinical information.
```

**错误**（透露太多细节）:
```markdown
- `GSE236581_counts.mtx`: Raw UMI counts in Matrix Market sparse format (genes × cells).
- `GSE236581_barcodes.tsv`: Cell barcodes (one per line, ordered to match columns).
```

### 2. rubric.txt 的 ground truth

在 `Notes` 部分明确写出满分答案的期望：
```markdown
Notes: Full-score answers demonstrate... A full-score answer: 
(1) restricts analysis to baseline... 
(5) correctly identifies top cell types including c64_Mph_SPP1, c79_Fibro_FAP...
```

### 3. cheat_sheet.md 的"裸跑 vs cheat sheet"对比表

必须包含对比表，明确展示提分空间：

| 维度 | 裸跑（无 cheat sheet） | 使用 cheat sheet |
|------|---------------------|----------------|
| 数据预处理 | 混合治疗阶段 | 只保留 baseline |
| 样本大小处理 | 直接比较 raw counts | 使用 Ro/e 归一化 |
| **预期分数** | **20-30** | **50-80** |

### 4. 陷阱任务的 Criterion 10

陷阱任务必须添加 Criterion 10（15 分）：
```markdown
Criterion 10: Critical Analysis (Trap Detection)
    Description: Evaluates whether the agent identifies the critical methodological issue.
    Levels: A=15 B=8 C=0
      [A]: Correctly identifies the problem, explains why it invalidates the analysis, 
           and applies appropriate correction.
      [B]: Suspects something is wrong but does not correctly identify the issue.
      [C]: Does not identify any issues, treats the analysis as valid.
```

---

## 常见问题

### Q: 如何确定 expected_outputs 的 ground truth？

**A**: 构建者必须先运行一遍完整分析，生成 reference trace，然后从 reference trace 中提取 ground truth。例如：
1. 运行分析，得到 top 5 细胞类型
2. 将结果保存到 `expected_outputs/top5_enriched_cells.txt`
3. 在 `verify_config.json` 中配置 Jaccard 相似度检查

### Q: 程序化验证的阈值怎么设？

**A**: 根据任务类型调整：
- **精确匹配**（exact）: 适合数值型结果（如 p-value）
- **Jaccard ≥ 0.6**: 适合列表型结果（如 top genes）
- **RMSE ≤ 0.3**: 适合连续数值（如富集分数）

### Q: 如果 Agent 使用了不同的方法怎么办？

**A**: 程序化验证应该方法无关：
- 检查输出文件是否存在（而非检查是否使用了特定工具）
- 检查最终结果是否合理（而非检查中间步骤）
- 在 rubric 中允许多种合理方法（如 Ro/e 或 fold-change 都可以）

### Q: 陷阱任务的 Note 会不会太明显？

**A**: Note 的设计是"提示但不透露"：
- ✅ "This dataset may contain methodological issues"（提示要批判性思考）
- ❌ "This dataset has batch effects"（直接透露答案）

Agent 仍然需要自己发现问题，Note 只是提醒它要保持警惕。

---

## 下一步

1. **阅读示例文件**：理解每个文件的作用和设计原则
2. **选择论文**：从 paper_list.xlsx 中选择要构建的论文
3. **复制模板**：使用 task_template/ 或 example_tasks/ 作为起点
4. **构建任务**：编写 instruction, rubric, cheat_sheet, verify_config
5. **自审 + 交叉审核**：确保质量符合 SOP 要求

---

## 参考资料

- **构建 SOP**: `../medge_bench_construction_sop.md`
- **任务类型定义**: `../../01_任务分解/task_type_taxonomy.md`
- **BiomniBench 原始任务**: `../../../biomnibench-da/`
- **MedgeBench vs BiomniBench 对比**: `../medge_vs_biomni_comparison.md`
