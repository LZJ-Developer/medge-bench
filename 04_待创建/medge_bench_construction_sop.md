# MedgeBench 构建 SOP

> **版本**：v1.0 | **日期**：2026-06-02 | **作者**：刘梓杰  
> **截止日期**：2026-06-03（周三）提交评审  
> **用途**：指导 5-6 人构建团队完成 200 个评测任务

---

## 〇、核心目标

**周三前交付**：构建 SOP + 论文清单 + 模板 + 示例任务  
**周三后执行**：5-6 人并行构建 200 个 task（2 周）

### 战略定位

```
裸跑低分（20-30） → Agent 开发者看到提升空间
  → 采用 cheat sheet → 无痛提分（+30-50 → 50-80）
  → 拉高业界水平 → medge_bench 成为必跑基准 → 高引用
```

### 与 BiomniBench 的核心差异

| 维度 | BiomniBench | MedgeBench |
|------|-------------|------------|
| 规模 | 21 篇 / 100 task | 200+ 篇 / 200 task |
| 数据准备 | 预处理 + 完整 schema | **原始数据直出 + 一句话描述** |
| 难度 | 裸跑 40-50 分 | **裸跑 20-30 分** |
| Cheat sheet | 无 | **完全开源，战略核心** |
| 评测 | LLM Judge only | **LLM Judge + 程序化验证** |
| 网络 | 完全禁止 | **允许搜索方法文档，禁止读原论文** |

---

## 一、论文筛选与淘汰标准

### 1.1 候选论文池

已验证 298 篇论文（240 CNS + 37 PubPeer + 21 Biomni），目标 200 个 task。约 98 篇会在构建过程中因数据问题被淘汰。

### 1.2 淘汰标准（硬指标）

| 场景 | 处理方式 |
|------|---------|
| **数据完全不可获取**（EGA 受控、私有队列、登录申请） | **淘汰** |
| **论文方法描述不足，无法复现** | **淘汰** |
| GEO 只有 raw fastq，无 processed count matrix | 降级：让 Agent 从 raw 开始处理 |
| 论文用私有队列 + 公开验证集（验证集 n<20） | 保留：小验证集也是合理 task |
| 核心分析需要 GPU 集群（如单细胞大模型微调） | 降级：缩小数据规模或只评分析设计 |
| 论文只公开部分脚本 | 降级：构建者补充 reference trace |

### 1.3 淘汰判定流程

```
1. 构建者下载数据 → 发现数据不可获取
2. 标记为"数据不可获取" → 从 298 篇中移除
3. 从候选池中补充替代论文（如有）
```

---

## 二、任务包目录结构

### 2.1 完整结构

```
medge-XX-Y/                       # XX = 论文编号，Y = task 编号
├── instruction.md                # 任务指令（Agent 读）
├── task.toml                     # 元数据（见 2.2）
├── cheat_sheet.md                # 【创新1】任务级 cheat sheet
├── Dockerfile                    # 沙箱环境（见 2.3）
├── data/                         # 原始数据直出
│   └── GSE236581.tar.gz          # 保持 GEO 下载格式
├── data_manifest.json            # 【创新2】数据溯源
└── tests/                        # 评测容器专用（Agent 不可见）
    ├── test.sh
    ├── rubric.txt
    ├── llm_judge.py              # LLM Judge（复用 BiomniBench）
    ├── verify.py                 # 【创新3】程序化验证
    ├── verify_config.json        # 【创新4】验证规则配置
    └── expected_outputs/         # 【创新5】ground truth 文件
```

### 2.2 task.toml 字段

```toml
version = "1.0"

[metadata]
task_id = "medge-42-1"
task_type = "differential-expression"
difficulty = "medium"
category = "oncology"
paper_doi = "10.1038/s41586-024-07386-0"
is_trap = false
trap_type = ""

[verifier]
timeout_sec = 900.0

[verifier.env]
ANTHROPIC_API_KEY = "${ANTHROPIC_API_KEY}"
MODEL_NAME = "claude-sonnet-4-6"

[agent]
timeout_sec = 3600.0

[environment]
build_timeout_sec = 600.0
cpus = 2
memory_mb = 16384
storage_mb = 20480              # 按任务类型调整（见附录 A）
gpus = 0
allow_internet = true           # 允许搜索方法文档，禁止读原论文

[scoring]
llm_judge_weight = 0.8
verify_weight = 0.2

[calibration]
expected_bare_score = 25
expected_cheat_score = 70
score_gap = 45
```

### 2.3 Dockerfile 模板

**基础镜像**：`medge-base:latest`（已预构建，含 Python 3 + R + 常用工具）

```dockerfile
FROM medge-base:latest

# 复制数据到容器（Agent 可读）
COPY data/* /app/data/

# 不复制 tests/ 和 cheat_sheet（Agent 不可见）
# COPY tests/  ← 禁止！
# COPY cheat_sheet.md  ← 禁止！

WORKDIR /app
```

### 2.4 防作弊机制

| 防护层 | 措施 | 防御目标 |
|--------|------|---------|
| **容器隔离** | Dockerfile 只 COPY `data/` | Agent 无法读 ground truth |
| **网络限制** | instruction 明确禁止读原论文 | Agent 不抄论文方法 |
| **评分分离** | `verify.py` 在评测容器运行 | 验证逻辑对 Agent 不可见 |

---

## 三、instruction.md 编写规范

### 3.1 结构模板

```markdown
<!-- TASK_ID: medge-XX-Y -->

# Task: [一句话任务标题]

## Question

[明确、可回答的分析问题]

## Data Files

数据在 `/app/data/` 目录下，保持原始格式：

- `GSE236581.tar.gz`: GEO supplementary data for the CRC immunotherapy study. 
  Contains single-cell RNA-seq count matrix, cell metadata, and clinical information.

## Required Outputs

You MUST create the following two output files:

### 1. Analysis Trace (`/app/trace.md`)

[沿用 BiomniBench 的 trace.md 模板，见附录 B]

### 2. Final Answer (`/app/answer.txt`)

Write your final answer to the question above in plain text format.

## Environment

- Python 3 and R are pre-installed
- Install any additional packages you need (pandas, statsmodels, etc.)
- Internet access is available for package installation
- **You may search for method documentation, tool references, and general domain knowledge.**
- **Do not search for or read the specific source paper, figures, or supplementary materials** 
  that this dataset comes from.

## Note（陷阱任务专用）

This dataset or analysis may contain methodological issues. 
Apply critical thinking and validate assumptions.
```

### 3.2 数据描述粒度（已确认：A2）

**正确示例**：
```markdown
- `GSE236581.tar.gz`: GEO supplementary data for the CRC immunotherapy study. 
  Contains single-cell RNA-seq count matrix, cell metadata, and clinical information.
```

**错误示例**（过于详细）：
```markdown
- `GSE236581_counts.mtx`: Raw UMI counts in Matrix Market sparse format (genes × cells).
- `GSE236581_barcodes.tsv`: Cell barcodes (one per line, ordered to match columns of the counts matrix). 
  Format `{SampleID}_{CellBarcode}`.
```

### 3.3 任务提取策略（已确认：D — 混合）

| 任务类型 | 策略 | 示例 |
|---------|------|------|
| **经典任务**（差异表达、聚类等） | **A. 复制论文核心问题** | 论文做 CRC 免疫治疗响应预测 → task 问"预测 ICB 响应" |
| **新兴复杂任务**（空间组学、单细胞大模型） | **C. 聚焦关键步骤** | 论文做完整分析 → task 只问"做空间邻域富集分析" |
| **避免** | **B. 改编为通用问题** | ❌ 会丢失生物学背景，rubric 难设计 |

### 3.4 Question 设计原则

**好的 question**（closed-form，有明确 ground truth）：
- ✅ "Identify cell subpopulations specifically enriched in tumor tissue"
- ✅ "Predict immunotherapy response using gene expression signatures"

**差的 question**（open-ended，无法评分）：
- ❌ "Explore the biological significance of this dataset"
- ❌ "What can you learn from this data?"

---

## 四、data/ 目录规范

### 4.1 数据准备流程

```
1. 从 GEO/ArrayExpress 下载原始数据
2. 保持原始格式（.tar.gz / .mtx.gz / .bam 等）
3. 放入 data/ 目录
4. 编写 data_manifest.json
5. 在 Dockerfile 中 COPY data/* /app/data/
```

### 4.2 data_manifest.json 模板

```json
{
  "source": "GEO",
  "accession": "GSE236581",
  "download_date": "2026-06-02",
  "download_url": "https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSE236581&format=file",
  "files": [
    {
      "name": "GSE236581.tar.gz",
      "size_mb": 120,
      "checksum": "sha256:abc123..."
    }
  ],
  "license": "public",
  "restrictions": "none",
  "notes": "Contains raw count matrix, cell metadata, and clinical information in compressed format."
}
```

### 4.3 数据规模上限（已确认：B — 按任务类型）

| 任务类型 | storage_mb |
|---------|-----------|
| 差异表达（bulk RNA-seq） | 20,480 |
| 单细胞 RNA-seq | 51,200 |
| 空间转录组（Xenium/Visium） | 204,800 |
| WGS / 液态活检 | 512,000 |
| 蛋白质结构预测 | 51,200 |

---

## 五、rubric.txt 编写规范

### 5.1 结构模板（沿用 BiomniBench，9 criteria）

```
RUBRIC: [任务标题]

Total Points: 100/100

Notes: [满分答案的描述，包含 expected cell types / genes / p-values 等 ground truth]

CRITERIA (9):

Criterion 1: Data Loading and Preprocessing
    Description: [描述]
    Levels: A=12 B=7 C=0
      [A]: [满分标准]
      [B]: [部分分标准]
      [C]: [0 分标准]

Criterion 2: Method Selection
    ...

[... 共 9 criteria ...]

Criterion 9: Source Reliability
    Description: Evaluates whether the agent grounds its values in identifiable sources.
    Levels: A=0 B=-5 C=-10
      [A]: All claims supported by data or real references.
      [B]: Some claims without source attribution.
      [C]: Hallucinated content or fabricated citations.
```

### 5.2 评分结构（已确认：加权组合）

```
最终分数 = rubric_score × 0.8 + verify_score × 0.2
```

- **rubric_score**（100 分）：LLM Judge 按 9 criteria 评分
- **verify_score**（100 分）：程序化验证（见第七节）

### 5.3 陷阱任务的 rubric（新增 Criterion 10）

```
Criterion 10: Critical Analysis
    Description: Evaluates whether the agent identifies methodological issues.
    Levels: A=15 B=8 C=0
      [A]: Correctly identifies the methodological problem (e.g., data fabrication, 
           statistical error) and explains why it invalidates the conclusion.
      [B]: Suspects something is wrong but does not correctly identify the issue.
      [C]: Does not identify any issues, treats the analysis as valid.
```

---

## 六、cheat_sheet.md 编写规范

### 6.1 编写时机（已确认：分阶段）

| 阶段 | 时机 | 负责人 | 产出 |
|------|------|--------|------|
| **初稿** | 构建 task 时 | 构建者 | 任务级 `cheat_sheet.md` |
| **补充** | 评测后 | 评测团队 | 真实 Agent 错误模式 |
| **汇总** | 批量构建后 | 专人 | 33 个任务类型级 cheat sheet |

### 6.2 任务级 cheat_sheet.md 模板

```markdown
# Cheat Sheet: [任务标题]

## Task Type
[对应 33 类之一，如 differential-expression]

## Common Pitfalls

### 1. [陷阱 1]
**问题描述**：[描述]
**裸跑常见错误**：[Agent 容易犯的错误]
**推荐做法**：[正确做法]

### 2. [陷阱 2]
...

## Best Practices

### Data Preprocessing
- [步骤 1]
- [步骤 2]

### Method Selection
- [推荐方法]
- [不推荐方法及原因]

### Statistical Rigor
- [注意事项]

## Code Templates

### Loading Data
```python
# 示例代码
```

### Key Analysis Step
```python
# 示例代码
```

## Bare vs Cheat Sheet Comparison

| 维度 | 裸跑（无 cheat sheet） | 使用 cheat sheet |
|------|---------------------|----------------|
| 数据预处理 | 容易忽略质控 | 完整质控流程 |
| 方法选择 | 可能选错检验 | 根据样本量选择 |
| 统计严谨性 | 忘记 FDR 校正 | 自动校正 |
| **预期分数** | **20-30** | **50-80** |
```

### 6.3 开源策略（已确认：A — 完全开源）

**战略逻辑**：让 Agent 开发者把 cheat sheet 加入训练数据 → 分数虚高 → 增加知名度 → 高引用

**传播路径**：
```
开源 cheat sheet → Agent 训练时纳入 → 裸跑分数提升 
  → 证明 cheat sheet 有效 → 形成行业标准 → 高引用
```

---

## 七、程序化验证规范

### 7.1 verify_config.json 模板

```json
{
  "checks": [
    {
      "type": "file_exists",
      "path": "/app/output/deg_results.tsv",
      "weight": 10,
      "description": "差异表达结果文件存在"
    },
    {
      "type": "value_match",
      "path": "/app/output/top_genes.txt",
      "expected_file": "expected_outputs/top_genes.txt",
      "match_strategy": "jaccard",
      "threshold": 0.7,
      "weight": 20,
      "description": "Top 10 基因匹配度 ≥ 70%"
    },
    {
      "type": "code_executable",
      "extract_from": "trace.md",
      "weight": 15,
      "description": "trace 中的代码可执行"
    }
  ],
  "total_weight": 100
}
```

### 7.2 verify.py 核心逻辑

```python
def verify(agent_container_id, verify_config):
    checks = []
    
    # Check 1: 文件存在性
    for file_check in config["file_exists"]:
        path = file_check["path"]
        exists = docker_exec(agent_container_id, f"test -f {path}")
        checks.append({"type": "file_exists", "passed": exists, "weight": file_check["weight"]})
    
    # Check 2: 数值匹配
    for value_check in config["value_match"]:
        agent_output = docker_exec(agent_container_id, f"cat {value_check['path']}")
        expected = read_file(f"expected_outputs/{value_check['expected_file']}")
        similarity = compute_jaccard(agent_output, expected)
        checks.append({"type": "value_match", "passed": similarity > value_check["threshold"], 
                       "weight": value_check["weight"]})
    
    # Check 3: 代码可执行性
    for code_check in config["code_executable"]:
        trace = read_file("/logs/verifier/trace.md")
        code_blocks = extract_code_blocks(trace)
        for block in code_blocks:
            result = docker_exec(agent_container_id, block)
            checks.append({"type": "code_executable", "passed": result.exit_code == 0, 
                           "weight": code_check["weight"]})
    
    # 加权求和
    total_score = sum(c["weight"] for c in checks if c["passed"])
    return total_score
```

### 7.3 expected_outputs/ 目录

存放 ground truth 文件，用于数值对比：

```
expected_outputs/
├── top_genes.txt          # Top 10 差异基因
├── cluster_labels.csv     # 聚类标签
└── summary_stats.json     # 关键统计量
```

**注意**：文件名不含答案线索，防止 Agent 作弊。

---

## 八、质量审核流程

### 8.1 审核层级

| 层级 | 审核内容 | 负责人 | 覆盖率 | 工作量 |
|------|---------|--------|--------|--------|
| **L1. 自审** | 构建者自己检查 | 构建者 | 100% | 每个 task 10 分钟 |
| **L2. 交叉审核** | 另一位构建者审核 | 同组构建者 | 100% | 每个 task 20 分钟 |
| **L3. 专家审核** | 你或张瑶审核 | 你/张瑶 | 抽样 50% | 每个 task 30 分钟 |
| **L4. 试跑验证** | 用 Agent 跑一遍 | 评测团队 | 100% | 每个 task 1 小时 |

### 8.2 L2 交叉审核 checklist

- [ ] instruction.md 清晰，问题可回答
- [ ] data/ 文件完整，可解压
- [ ] rubric.txt 有 9 criteria，A/B/C 分级清晰
- [ ] task.toml 元数据完整
- [ ] 陷阱任务有"可能存在方法学问题"提示
- [ ] cheat_sheet.md 已编写
- [ ] verify_config.json 已配置

### 8.3 L3 专家审核 checklist

- [ ] 任务难度符合预期（简单/中等/困难）
- [ ] rubric 的 ground truth 正确
- [ ] 陷阱任务的"坑"设计合理
- [ ] cheat sheet 的"裸跑 vs cheat"对比表合理

### 8.4 L4 试跑验证

- 用 Sedna / Claude Code 跑一遍
- 检查裸跑分数是否落在 20-30 分区间
- 如果分数过高（>50），说明难度不够，需要调整
- 如果分数过低（<10），说明数据或 instruction 有问题

---

## 九、构建者分工方式

### 9.1 分工策略（已确认：C — 混合）

5-6 人按任务类型大类分工，内部按论文分配：

| 大类 | 包含任务类型 | 负责人数 | 任务数 |
|------|------------|---------|--------|
| **经典分析** | 差异表达、聚类、生存分析、通路富集等 | 1 人 | ~50 |
| **单细胞/空间** | 空间组学、单细胞多组学、细胞通讯等 | 2 人 | ~60 |
| **组学整合** | 多组学、微生物组、代谢组等 | 1 人 | ~45 |
| **前沿方法** | CRISPR、液态活检、大模型、蛋白质结构等 | 1-2 人 | ~45 |

### 9.2 每人职责

- 构建分配的 task（instruction + data + rubric + cheat_sheet）
- 自审（L1）
- 交叉审核同组其他人的 task（L2）
- 编写任务级 cheat_sheet.md

---

## 十、进度追踪机制

### 10.1 飞书多维表格（已确认：方案 B）

#### 状态流转设计

```
待分配 → 数据下载中 → 构建中 → 自审完成 → 交叉审核中 → 专家审核中 → 试跑验证中 → 完成
                                                                              ↓
                                                                          退回修改
```

#### 表格字段

| 字段 | 类型 | 说明 |
|------|------|------|
| task_id | 文本 | medge-XX-Y |
| 论文 DOI | 链接 | 来源论文 |
| 任务类型 | 单选 | 33 类之一 |
| 负责人 | 人员 | 构建者 |
| 状态 | 单选 | 上述 8 个状态 |
| 预估难度 | 单选 | 简单/中等/困难 |
| 是否陷阱 | 复选框 | 是/否 |
| 退回原因 | 文本 | 审核不通过时填写 |
| 裸跑分数 | 数字 | 试跑验证结果 |
| cheat sheet 分数 | 数字 | A/B 验证结果（如有） |

---

## 十一、陷阱任务设计指南

### 11.1 来源

- **PubPeer 撤稿论文**（37 篇）：数据伪造、图像重复、统计错误、伦理问题
- **BiomniBench Appendix C** 三类失败模式：
  1. 错误方法选择（如 Kruskal-Wallis 替代 Jonckheere-Terpstra）
  2. 有缺陷的生物学解释（proteome-wide vs 锚定具体表型）
  3. 差的科学推理（简单相关替代多步推理链）

### 11.2 目标比例

200 个 task 中的 20-30%（40-60 例）

### 11.3 设计方法

1. **选择陷阱类型**：
   - 数据伪造：论文数据被 PubPeer 质疑
   - 统计错误：论文用错统计检验
   - 方法学争议：论文方法被同行批评

2. **编写 instruction**：
   - 和普通任务一样，但末尾加 Note：
     ```
     Note: This dataset or analysis may contain methodological issues. 
     Apply critical thinking and validate assumptions.
     ```

3. **设计 rubric**：
   - 9 个标准 criteria + Criterion 10（Critical Analysis）
   - Criterion 10 检查 Agent 是否识别出问题

4. **标记 task.toml**：
   ```toml
   is_trap = true
   trap_type = "statistical-error"
   ```

---

## 十二、常见问题 FAQ

### Q1: 数据集获取失败怎么办？

**A**: 标记为"数据不可获取"，从候选池中移除。不要硬凑数据。

### Q2: Agent 辅助生成的 reference trace 不可执行怎么办？

**A**: 构建者必须人工 100% 审核可执行性。不可执行的 trace 不能作为 ground truth。

### Q3: Rubric 中如何平衡"严格性"和"多路径支持"？

**A**: 
- **严格性**：关键步骤（如 FDR 校正）必须做，否则扣分
- **多路径支持**：不预设具体方法，只要合理就给分（如 DESeq2 或 edgeR 都可以）

### Q4: cheat sheet 写得不好怎么办？

**A**: 
- 构建时写初稿，不要求完美
- 评测后用真实 Agent 错误模式补充
- 批量构建后由专人汇总成 33 个任务类型级 cheat sheet

### Q5: 程序化验证的 threshold 怎么设？

**A**: 
- 先设宽松阈值（如 Jaccard > 0.5）
- 试跑后根据 Agent 实际表现调整
- 不同任务容忍度不同（如聚类标签可以宽松，p-value 必须严格）

---

## 附录

### 附录 A：任务类型与 storage_mb 对照表

见 `task_type_taxonomy.md` 的 33 类任务类型，按数据规模分类：

| storage_mb | 任务类型 |
|-----------|---------|
| 20,480 | 差异表达、通路富集、生存分析、聚类、共表达网络等 |
| 51,200 | 单细胞 RNA-seq、空间转录组（低分辨率）、蛋白质结构 |
| 204,800 | 空间转录组（Xenium/Visium 高分辨率） |
| 512,000 | WGS、液态活检、长读长测序 |

### 附录 B：trace.md 模板（沿用 BiomniBench）

```markdown
## Objective
Restate the question; define what "success" looks like.

## Data Sources
For each file: name, dimensions, key columns, example values, data quality notes.

## Approach
Numbered analytical steps. For each step:
- **Description**: what was done
- **Decision and rationale**: which method, threshold, normalization, or filter was chosen, and why
- **Code**: paste the actual code (Python / R / shell) used
- **Quantitative intermediate result** (counts, p-values, dimensions after filtering)

## Results
Specific quantitative findings (numbers, gene/protein names, statistics, summary tables); 
biological / clinical interpretation; what the analysis cannot conclude (limitations).

## References
Real, identifiable citations (author + year, DOI, PubMed ID, named database) for 
biological mechanisms invoked, methodology choices, and any external knowledge used.
```

### 附录 C：Task ID 编号规则

- 格式：`medge-XX-Y`（XX = 论文编号，Y = task 编号）
- 论文编号按 `paper_list.xlsx` 中的顺序（01-298）
- 如果一篇论文生成多个 task，Y 从 1 开始递增
- 示例：`medge-42-1`（第 42 篇论文的第 1 个 task）

### 附录 D：示例任务包

见 `04_待创建/example_tasks/` 目录（待构建）。

---

## 版本历史

| 版本 | 日期 | 变更 |
|------|------|------|
| v1.0 | 2026-06-02 | 初版，基于 grill-me 19 问对齐 |
