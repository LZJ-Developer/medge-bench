# MedgeBench 示例任务包

本目录包含 1 个完整的示例任务，演示如何使用 MedgeBench 模板构建评测任务。

---

## 示例概览

| 任务 ID | 任务类型 | 难度 | 关键特性 |
|---------|---------|------|---------|
| **medge-002-1** | 单细胞多组学整合 — GRN 推断 | 困难 (hard) | 真实数据、LLM Judge 评分、完整 Dockerfile 沙箱 |

---

## medge-002-1: 基于单细胞 Multiome 数据与 Atlas 级外部数据的基因调控网络推断

**论文**: *Inferring gene regulatory networks from single-cell multiome data using atlas-scale external data* (Nature Methods, 2024)
**DOI**: 10.1038/s41587-024-02182-7

**任务**: 给定人类脑皮层 SNARE-seq 数据（RNA + ATAC-seq），整合多组学数据并推断基因调控网络（GRN），识别驱动脑皮层发育的 Top 10 关键转录因子。

**数据**: GSE126074，包含：
- 成人与 P0 脑皮层 SNARE-seq（RNA + ATAC 双模态）
- 细胞系混合对照
- GEO 系列元数据
- 原论文补充材料
- LINGER 工具源码

**核心挑战**:
- RNA 和 ATAC 双模态的联合整合（MOFA+/totalVI/Signac 等）
- 利用外部 atlas 级 bulk 数据验证 TF-target 关系
- 从 multiome 数据推断 GRN 并评分 TF 活性
- 生物解释需有真实文献支撑

**评分体系** (9 criteria, 100 分):

| Criterion | 分值 | 权重 |
|-----------|------|------|
| 1. 数据预处理质量 | 15 | 15% |
| 2. 多组学整合方法 | 20 | 20% |
| 3. GRN 推断方法选择 | 15 | 15% |
| 4. 外部 Atlas 数据利用 | 15 | 15% |
| 5. TF 活性评分与排序 | 15 | 15% |
| 6. 生物学解释 | 10 | 10% |
| 7. 代码质量与可复现性 | 10 | 10% |
| 8. 输出完整性与格式 | 5 | 5% |
| 9. 来源可靠性 | 5 | 5% |

**评分公式**: Final Score = LLM Judge × 0.8 + Verification × 0.2

**预期分数**: 裸跑 25 分 / cheat sheet 70 分 (差距 45 分)

---

## 目录结构

```
medge-002-1/
├── instruction.md          # 任务指令（Agent 读）
├── task.toml               # 元数据（难度、分类、评分权重、环境配置）
├── environment/
│   ├── Dockerfile          # 沙箱环境（Ubuntu 24.04 + Python/R + LINGER）
│   └── data/               # 数据目录（.gitignore 排除，不入库）
│       ├── GSE126074_*     # SNARE-seq 数据文件
│       ├── LINGER-main/    # LINGER 工具源码
│       └── ...
└── tests/
    ├── test.sh             # 评测入口（安装 uv → 运行 llm_judge）
    ├── llm_judge.py        # LLM Judge 评分脚本
    └── rubric.txt          # 评分标准（9 criteria, 100 分）
```

---

## 如何使用此示例

### 1. 理解任务设计

**阅读顺序**:
1. `instruction.md` — Agent 看到的任务描述
2. `rubric.txt` — 评分标准和 ground truth
3. `llm_judge.py` — LLM Judge 的具体评分逻辑
4. `task.toml` — 环境配置和元数据
5. `Dockerfile` — 沙箱环境定义

### 2. 基于此构建新任务

```bash
# 复制示例结构
cp -r medge-002-1/ my-new-task/

# 修改文件
cd my-new-task/
# 编辑 instruction.md, rubric.txt, task.toml 等
```

**关键步骤**:
1. 编写 `instruction.md`（只描述文件，不透露分析步骤）
2. 设计 `rubric.txt`（9-10 criteria，A/B/C 分级）
3. 编写 `llm_judge.py`（LLM Judge 评分逻辑）
4. 配置 `task.toml`（评分权重、超时、环境需求）
5. 编写 `Dockerfile`（沙箱环境和依赖）
6. 准备数据目录（大文件不入库，通过 Dockerfile COPY 或外部下载）

### 3. 陷阱任务设计

如果要设计陷阱任务（本示例 `is_trap = false`）：
1. 在 `task.toml` 中设置 `is_trap = true`，填写 `trap_type`
2. 在 `instruction.md` 末尾添加 Note 提示批判性思考（提示但不透露）
3. 在 `rubric.txt` 中添加 **Criterion: Critical Analysis** 评分项
4. 调整 `expected_bare_score` 和 `expected_cheat_score`

---

## 关键设计原则

### instruction.md 的数据描述

**正确**（只描述文件，不透露结构）:
```markdown
- `GSE126074_AdBrainCortex_SNAREseq_cDNA.*`: Adult brain cortex SNARE-seq RNA data
```

**错误**（透露太多细节）:
```markdown
- `GSE126074_AdBrainCortex_SNAREseq_cDNA.counts.mtx`: Raw UMI counts in Matrix Market sparse format, 327MB, genes × cells
```

### 评分公式

`task.toml` 中的 `scoring_llm_weight` 和 `scoring_verify_weight` 控制 LLM Judge 与程序化验证的权重。当前示例为 0.8 / 0.2。

---

## 参考资料

- **任务模板**: `../task_template/`
- **构建 SOP**: `../medge_bench_construction_sop.md`
- **任务类型定义**: `../../01_任务分解/task_type_taxonomy.md`
- **MedgeBench vs BiomniBench 对比**: `../medge_vs_biomni_comparison.md`
