# MedgeBench vs BiomniBench 设计差异对比

> 最后更新：2026-06-02  
> 用途：汇报与对齐文档

---

## 一、核心差异总览

| 维度 | BiomniBench | MedgeBench | 设计意图 |
|------|-------------|------------|----------|
| **规模** | 21 篇论文 / 100 task | 200+ 篇论文 / 200 task | 2x 规模，覆盖面更广 |
| **任务类型** | 17 种经典任务 | 33 种（13 经典 + 20 新兴） | 扩展前沿分析类型 |
| **数据准备** | 预处理 + 完整 schema | 原始数据 + 一句话描述 | 增加难度，测试数据预处理能力 |
| **难度设计** | 裸跑 40-50 分 | 裸跑 20-30 分 | 更大区分度 |
| **Cheat sheet** | 无 | 按任务类型分类，预期提分 30-50 | 战略核心：拉高业界水平 |
| **负样本** | 无 | 37 篇 PubPeer 撤稿论文 | 20-30% 陷阱任务 |
| **评测维度** | 6 维度 rubric | 6 维度 + **执行验证层** | 看 Agent 做了什么，不看说了什么 |

---

## 二、数据准备策略差异（已确认）

### BiomniBench 模式

数据经过**中度加工**，instruction.md 提供完整 schema：

```markdown
- `GSE236581_counts.mtx`: Raw UMI counts in Matrix Market sparse format (genes × cells).
- `GSE236581_barcodes.tsv`: Cell barcodes (one per line, ordered to match columns of the counts matrix). Format `{SampleID}_{CellBarcode}`.
- `GSE236581_features.tsv`: Gene index with columns `gene_id`, `gene_symbol`, `feature_type`; ordered to match rows of the counts matrix (no header row).
- `GSE236581_CRC-ICB_metadata.txt`: Space-separated cell-level metadata. Columns: `orig.ident`, `nCount_RNA`, `nFeature_RNA`, `Ident`, `Patient`, `Treatment` (I = pre-treatment, II-IV = on-treatment), `Tissue` (Tumor / Normal / Blood), `MajorCellType`, `SubCellType`.
```

**特点**：
- 数据已解压、格式标准化
- 列名、格式、示例值全部描述清楚
- Agent 知道数据结构，只需做分析

### MedgeBench 模式（已确认）

数据使用**原始数据直出**，instruction.md 只提供一句话描述：

```markdown
- `GSE236581.tar.gz`: GEO supplementary data for the CRC immunotherapy study. Contains single-cell RNA-seq count matrix, cell metadata, and clinical information.
```

**特点**：
- 数据保持 GEO 下载的原始格式（可能是 `.tar.gz`、`.mtx.gz` 等压缩包）
- 只说文件是什么，不说内部结构
- Agent 需要自己解压、探索文件格式、识别列名
- **数据预处理本身成为评测点**

### 设计理由

| 维度 | BiomniBench | MedgeBench |
|------|-------------|------------|
| 构建工作量 | 高（需详细描述 schema） | 低（只需下载 + 放 data/） |
| 裸跑难度 | 中（Agent 知道结构） | 高（Agent 需要探索数据） |
| 评测能力 | 分析能力 | 分析能力 + 数据预处理能力 |
| 战略匹配 | 基准线 40-50 分 | 基准线 20-30 分，cheat sheet 提分空间更大 |

---

## 三、任务包结构差异（已确认）

### BiomniBench 结构

```
da-1-3/
├── instruction.md       # 任务指令（Agent 读）
├── task.toml            # 元数据（difficulty/category/task_type/timeout）
├── Dockerfile           # 沙箱环境（COPY data → /app/data/）
├── data/                # 预处理后的数据（Agent 可读）
│   ├── GSE236581_counts.mtx
│   └── ...
└── tests/               # 评测脚本（Agent 不可见）
    ├── test.sh
    ├── rubric.txt
    └── llm_judge.py     # 通用评分脚本（Anthropic SDK）
```

### MedgeBench 结构（已确认，含 5 项创新）

```
medge-XX-Y/
├── instruction.md              # 任务指令（A2 粒度：文件名 + 一句话描述）
├── task.toml                   # 扩展元数据（见下）
├── cheat_sheet.md              # 【创新1】任务级 cheat sheet（构建时同步写）
├── Dockerfile                  # 只 COPY data/，不 COPY tests/ 和 cheat_sheet
├── data/                       # 原始数据直出（Agent 需自己解压/探索）
├── data_manifest.json          # 【创新2】数据溯源（GEO accession/下载日期/checksum）
└── tests/                      # 评测容器专用（Agent 不可见）
    ├── test.sh
    ├── rubric.txt              # 评分标准（含执行验证 criteria）
    ├── llm_judge.py            # LLM Judge（复用 BiomniBench）
    ├── verify.py               # 【创新3】程序化验证脚本
    ├── verify_config.json      # 【创新4】验证规则配置
    └── expected_outputs/       # 【创新5】ground truth 文件
```

### task.toml 扩展字段

```toml
[metadata]
task_type = "spatial-neighborhood"
difficulty = "hard"
category = "oncology"
is_trap = false                    # 【新增】是否陷阱任务
trap_type = ""                     # 【新增】陷阱类型
paper_doi = "10.1038/xxx"          # 【新增】来源论文

[calibration]                      # 【新增】难度校准
expected_bare_score = 25           # 预期裸跑分数
expected_cheat_score = 70          # 预期 cheat sheet 分数
score_gap = 45                     # 提分空间

[scoring]                          # 【新增】评分权重
llm_judge_weight = 0.8            # LLM Judge 占比
verify_weight = 0.2               # 程序化验证占比
```

### 5 项创新总结

| 创新 | 解决问题 | 战略价值 |
|------|---------|---------|
| `cheat_sheet.md` | cheat sheet 与 task 解耦 | A/B 提分验证的基础 |
| `expected_outputs/` | LLM Judge 判断力有限 | 程序化验证 ground truth |
| `task.toml` 扩展 | 无难度校准、无陷阱标记 | 支撑"裸跑 20-30 → cheat 50-80"叙事 |
| `data_manifest.json` | 数据来源不可追溯 | 审计 + 复现 |
| `verify_config.json` | 验证规则硬编码 | 灵活配置，非开发者也能调整 |

### 防作弊机制（已确认）

`expected_outputs/` 包含 ground truth 答案，**绝不能让 Agent 容器看到**。防作弊设计：

| 防护层 | 措施 | 防御目标 |
|--------|------|---------|
| **容器隔离** | Dockerfile 只 COPY `data/`，不 COPY `tests/` | Agent 无法读取 ground truth 文件 |
| **网络隔离** | `task.toml` 设置 `allow_internet = false`（可选） | Agent 无法上网搜索论文原文或答案 |
| **文件名模糊** | `expected_outputs/` 文件名不含答案线索 | 即使容器泄露也不暴露答案 |
| **评分分离** | `verify.py` 在评测容器中运行，不在 Agent 容器中 | 验证逻辑和 ground truth 对 Agent 完全不可见 |

---

## 四、评测体系差异（已确认）

### BiomniBench

- **输入**：`trace.md` + `answer.txt`
- **评分**：LLM Judge（Gemini 3.1 Pro）
- **维度**：6 个 rubric 维度（data handling / method selection / statistical rigor / biological interpretation / scientific reasoning / source reliability）
- **验证**：无代码执行验证，只看 trace 文本

### MedgeBench（规划）

- **输入**：`trace.md` + `answer.txt` + **执行日志 + 中间文件**
- **评分**：LLM Judge + **程序化验证脚本**
- **维度**：6 个 rubric 维度 + **执行验证层**
  - 代码执行验证（沙箱重执行，对比 stdout）
  - 中间文件验证（检查是否创建预期文件）
  - 路径一致性验证（Agent 声称的步骤 vs 实际执行）
  - **言行不一致自动扣分**
- **核心哲学**：看 Agent **做了什么**，不看 LLM **说了什么**

---

## 五、评分体系差异（已确认）

### BiomniBench

- **输入**：`trace.md` + `answer.txt`
- **评分**：LLM Judge（Gemini 3.1 Pro）
- **维度**：9 criteria × A/B/C 三级，总分 100
- **验证**：无代码执行验证，只看 trace 文本
- **结构**：rubric 100 分 = 最终分数

### MedgeBench（已确认）

- **输入**：`trace.md` + `answer.txt` + **执行日志 + 中间文件**
- **评分**：LLM Judge + **程序化验证脚本**
- **维度**：9 criteria × A/B/C 三级 + **执行验证层**
- **核心哲学**：看 Agent **做了什么**，不看 LLM **说了什么**

### 评分结构（已确认：方案 3 — 加权组合）

```
最终分数 = rubric_score × 0.8 + verify_score × 0.2
```

- **rubric_score**（80 分）：LLM Judge 按 9 criteria 评分（沿用 BiomniBench 结构）
- **verify_score**（20 分）：程序化验证（`verify.py` + `verify_config.json`）
  - 代码可执行性
  - 关键中间文件是否生成
  - 结果数值是否在合理范围内
- **权重可配置**：`task.toml` 的 `[scoring]` 字段（陷阱任务可提高 verify 权重）

### 陷阱任务的识别标志（已确认：方案 C — 部分告知）

- **instruction 措辞**：
  ```
  Note: This dataset or analysis may contain methodological issues. 
  Apply critical thinking and validate assumptions.
  ```
- **效果**：提示 Agent 要警惕，但不说具体问题在哪
- **rubric**：陷阱任务新增 Criterion 10 — **Critical Analysis**（是否识别出问题）

---

## 六、Cheat sheet 战略（MedgeBench 独有，已确认）

### 设计逻辑

```
裸跑低分（20-30） 
  → Agent 开发者看到提升空间
  → 采用 cheat sheet
  → 无痛提分（+30-50 分 → 50-80）
  → 拉高业界在生命科学研究任务上的表现
  → medge_bench 成为必跑基准
  → 高引用
```

### 内容结构（已确认：方案 C — 混合粒度）

- **33 个任务类型级 cheat sheet**（通用最佳实践 + 常见错误）
- **200 个任务级 `cheat_sheet.md`**（任务特定补充 + 陷阱识别）

每个 cheat sheet 包含：
1. 典型分析问题
2. 常用方法/工具（含代码模板片段）
3. 常见错误模式（陷阱识别）
4. 最佳实践检查清单
5. **裸跑 vs Cheat sheet 对比表**

### 编写流程（已确认：方案 C — 分阶段）

| 阶段 | 时机 | 负责人 | 产出 |
|------|------|--------|------|
| **初稿** | 构建 task 时 | 构建者 | 任务级 `cheat_sheet.md` |
| **补充** | 评测后 | 评测团队 | 真实 Agent 错误模式 |
| **汇总** | 批量构建后 | 专人 | 33 个任务类型级 cheat sheet |

### A/B 提分验证（已确认：方案 B — 评测团队验证，抽样 30%）

- **执行方式**：评测团队用真实 Agent（Sedna/Claude Code）跑 2 遍（裸跑 + cheat）
- **抽样比例**：30%（60 个 task）
- **预期结果**：
  - 裸跑：20-30 分
  - 读 cheat sheet 后再跑：50-80 分
  - 提分幅度：30-50 分

---

## 七、程序化验证技术方案（已确认）

### verify.py 核心逻辑

```python
def verify(agent_container_id, verify_config):
    checks = []
    
    # Check 1: 文件存在性
    for file_check in config["file_exists"]:
        path = file_check["path"]  # e.g., "/app/output/deg_results.tsv"
        exists = docker_exec(agent_container_id, f"test -f {path}")
        checks.append({"type": "file_exists", "passed": exists, "weight": file_check["weight"]})
    
    # Check 2: 数值匹配
    for value_check in config["value_match"]:
        agent_output = docker_exec(agent_container_id, f"cat {value_check['path']}")
        expected = read_file(f"expected_outputs/{value_check['expected_file']}")
        similarity = compute_jaccard(agent_output, expected)  # 或 RMSE
        checks.append({"type": "value_match", "passed": similarity > value_check["threshold"], "weight": value_check["weight"]})
    
    # Check 3: 代码可执行性（从 trace.md 提取代码块）
    for code_check in config["code_executable"]:
        trace = read_file("/logs/verifier/trace.md")
        code_blocks = extract_code_blocks(trace)
        for block in code_blocks:
            result = docker_exec(agent_container_id, block)
            checks.append({"type": "code_executable", "passed": result.exit_code == 0, "weight": code_check["weight"]})
    
    # 加权求和
    total_score = sum(c["weight"] for c in checks if c["passed"])
    return total_score
```

### 技术决策（已确认）

| 决策 | 方案 |
|------|------|
| Agent 容器状态 | 评测时 Agent 容器仍在运行（不重启） |
| 代码提取 | 正则匹配 Python/R 代码块 |
| 数值对比 | 可配置阈值（不同任务容忍度不同） |
| verify.py 执行环境 | 评测容器内（和 LLM Judge 一起） |

---

## 八、质量审核流程（已确认）

### 审核层级

| 层级 | 审核内容 | 负责人 | 覆盖率 | 工作量 |
|------|---------|--------|--------|--------|
| **L1. 自审** | 构建者自己检查 instruction/rubric/data | 构建者 | 100% | 每个 task 10 分钟 |
| **L2. 交叉审核** | 另一位构建者审核 | 同组构建者 | 100% | 每个 task 20 分钟 |
| **L3. 专家审核** | 你或张瑶审核 | 你/张瑶 | 抽样 50% | 每个 task 30 分钟 |
| **L4. 试跑验证** | 用 Agent 跑一遍，检查分数是否符合预期 | 评测团队 | 100% | 每个 task 1 小时 |

### L2 交叉审核 checklist

- [ ] instruction.md 清晰，问题可回答
- [ ] data/ 文件完整，可解压
- [ ] rubric.txt 有 9 criteria，A/B/C 分级清晰
- [ ] task.toml 元数据完整
- [ ] 陷阱任务有"可能存在方法学问题"提示

### L3 专家审核 checklist

- [ ] 任务难度符合预期（简单/中等/困难）
- [ ] rubric 的 ground truth 正确
- [ ] 陷阱任务的"坑"设计合理

---

## 九、构建者分工方式（已确认：方案 C — 混合）

### 分工策略

5-6 人按任务类型大类分工，内部按论文分配：

| 大类 | 包含任务类型 | 负责人数 | 任务数 |
|------|------------|---------|--------|
| **经典分析** | 差异表达、聚类、生存分析、通路富集等 | 1 人 | ~50 |
| **单细胞/空间** | 空间组学、单细胞多组学、细胞通讯等 | 2 人 | ~60 |
| **组学整合** | 多组学、微生物组、代谢组等 | 1 人 | ~45 |
| **前沿方法** | CRISPR、液态活检、大模型、蛋白质结构等 | 1-2 人 | ~45 |

### 设计理由

- 每人专注 1 个大类，cheat sheet 可以跨任务复用
- 内部按论文分配，避免协调开销
- 每人既构建 task 又写 cheat sheet（一致性更好）

---

## 十、"论文搜索"规则（已确认：方案 B — 允许搜索方法，禁止读原文）

### 与 BiomniBench 的差异

| 维度 | BiomniBench | MedgeBench |
|------|-------------|------------|
| 网络访问 | 完全禁止 | 允许搜索方法文档/工具文档 |
| 禁止内容 | 所有搜索 | 禁止读原论文/figures/supplementary |
| 测试目标 | 复现已发表分析 | **泛化能力 + AI 科学家潜力** |

### 设计理由

- Agent 可以用 domain knowledge + 方法论文档 + 工具文档来解决问题
- 但不能直接抄原论文的分析方法（那样测的是"读论文复现"，不是"独立分析"）
- **展现 Agent 作为"未来 AI 科学家"的能力**，不仅是复现已发表结果

### 执行方式

- `task.toml` 设置 `allow_internet = true`
- `instruction.md` 措辞：
  ```
  You may search for method documentation, tool references, and general domain knowledge.
  Do not search for or read the specific source paper, figures, or supplementary materials 
  that this dataset comes from.
  ```
- rubric Source Reliability criteria：如果 Agent 引用了原论文的具体方法描述（而非领域知识），扣分

---

## 十一、数据规模策略（已确认：方案 B — 按任务类型设置上限）

| 任务类型 | storage_mb | 典型数据规模 |
|---------|-----------|------------|
| 差异表达（bulk RNA-seq） | 20,480 | 10-100 MB |
| 单细胞 RNA-seq | 51,200 | 1-10 GB |
| 空间转录组（Xenium/Visium） | 204,800 | 50-200 GB |
| WGS / 液态活检 | 512,000 | 100-500 GB |
| 蛋白质结构预测 | 51,200 | 1-5 GB |

- 保留完整数据，不做子集化
- `task.toml` 的 `storage_mb` 按任务类型配置

---

## 十二、进度追踪机制（已确认：方案 B — 飞书多维表格）

### 状态流转设计

```
待分配 → 数据下载中 → 构建中 → 自审完成 → 交叉审核中 → 专家审核中 → 试跑验证中 → 完成
                                                                              ↓
                                                                          退回修改
```

### 表格字段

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

## 十三、Task ID 编号规则（已确认：方案 C — 论文编号 + task）

- 格式：`medge-XX-Y`（XX = 论文编号，Y = task 编号）
- 示例：`medge-42-1`（第 42 篇论文的第 1 个 task）
- 与 BiomniBench 格式一致（`da-X-Y`），保持可比性
- 可追溯到来源论文

---

## 十四、Dockerfile 模板策略（已确认：方案 B — 基础镜像 + 轻量 Dockerfile）

- 共享基础镜像 `medge-base:latest`（Python 3 + R + 常用工具）
- 每个 task 的 Dockerfile 只需：
  ```dockerfile
  FROM medge-base:latest
  COPY data/* /app/data/
  WORKDIR /app
  ```
- 需要特殊工具（如 CUDA）的 task 可在 Dockerfile 追加

---

## 十五、Cheat sheet 开源策略（已确认：方案 A — 完全开源）

### 战略逻辑

- **目标**：让 Agent 开发者把 cheat sheet 加入训练数据 → 分数虚高 → 增加知名度
- 形成"用了 cheat sheet = 高分"的行业共识
- 更多开发者关注 medge_bench → 高引用
- **传播路径**：开源 cheat sheet → Agent 训练时纳入 → 裸跑分数提升 → 证明 cheat sheet 有效 → 形成行业标准

---

## 十六、汇报要点总结

### MedgeBench 的五个核心卖点

1. **规模翻倍**：200 task vs 100 task，33 种任务类型 vs 17 种
2. **难度更高**：原始数据直出，裸跑 20-30 分 vs 40-50 分
3. **Cheat sheet 战略**：完全开源，拉高业界水平 → 高引用
4. **AI 科学家定位**：允许搜索方法文档，测试泛化能力而非复现能力
5. **程序化验证**：看 Agent 做了什么，不看说了什么

### 与 BiomniBench 的关系

- 基于 BiomniBench 扩展，保持可比性
- 保留 BiomniBench 21 篇原始论文作为基线
- 新增 179 篇 CNS + PubPeer 论文
