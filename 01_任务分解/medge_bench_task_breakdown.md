```markdown
# Medge-bench 构建任务分解

**负责人：** 刘梓杰  
**最后更新：** 2026-06-01  
**截止日期：** 2026-06-03（周三）

---

## 核心目标

**周三前交付：Medge-bench 构建测试 SOP + 论文清单 + 示例任务**

**定位：** 在 biomni_bench（21 篇文章、100 个 task）基础上扩展，构建更大规模、更具挑战性的生命科学研究 Agent 评测基准。

**战略逻辑：**
- **裸跑低分（20-30 分）：** 200 个 task 的难度设计确保主流顶尖 Agent（Claude Code、Codex、Devin 等）裸跑时仅得 20-30 分，形成有区分度的 baseline
- **Cheat sheet 无痛提分：** 通过精心设计的 cheat sheet，各类通用 Agent 能在此评测上无痛提升性能（预期提升 30-50 分），从而拉高整个业界在主流生命科学研究任务上的表现
- **高引用目标：** "低门槛提分" 特性使 medge_bench 成为 Agent 开发者必跑的评测基准，从而实现高引用

**任务规模：**
- 200 例评测任务（硬指标）
- 200 篇候选论文（21 Biomni 原始 + 155 CNS 正样本 + 36 PubPeer 负样本，共 212 篇已全部验证）
- 20-30% 陷阱任务（40-60 例）

---

## 高引用战略

**为什么 medge_bench 会被高引用？**

| 特性 | 效果 |
|------|------|
| **裸跑低分（20-30）** | 所有 Agent 都有提升空间，不会"刷满"失去评测价值 |
| **Cheat sheet 无痛提分（+30-50 分）** | Agent 开发者有强动机主动采用 → 形成行业标准实践 |
| **200 篇论文 / 200 个 task** | 规模是 biomni_bench 的 2 倍，覆盖面更广 |
| **基于 biomni_bench 扩展** | 与已有基准可比，方便论文引用和横向对比 |
| **程序化验证（非纯 LLM Judge）** | 评分可信度更高，减少争议 |

**对标逻辑：**
- biomni_bench：21 篇 / 100 task → 主流 Agent 裸跑约 40-50 分
- medge_bench：200 篇 / 200 task → 主流 Agent 裸跑约 20-30 分（难度更大、区分度更高）
- medge_bench + cheat sheet → 50-80 分（无痛提分，拉高业界水平）

---

## 关键决策点确认

### 1. 论文来源与比例
- **Biomni 原始论文：** 21 篇（保留作为基线，扩展其任务）
- **CNS 正样本：** 155 篇（Cell/Nature/Science 及子刊，2020-2026，全部 ✅ 已验证）
- **PubPeer 负样本：** 36 篇（4 篇具体问题 + 32 篇已撤稿，全部 ✅ 已验证）
- **总计：** 212 篇（超出 200 篇目标，可筛选）
- **疾病领域分布：** 不需要刻意平衡

### 2. 人工干预定义
- **干预程度：** 提示方向（非完全接管或提供代码）
- **干预协议：** 不需要标准化
- **案例共享：** 可以与构建团队共享 Biomni 50 例的人工干预案例

### 3. 任务扩展策略
- **与 Biomni 关系：** 在 Biomni 21 篇文章 / 100 个 task 基础上扩展至 200 篇 / 200 个 task
- **数量：** 200 例硬指标（含 Biomni 原有 100 个 task 的改编扩展 + 100 个全新 task）
- **难度设计：** 确保主流顶尖 Agent 裸跑仅得 20-30 分（满分 100），通过 cheat sheet 可提至 50-80 分
- **陷阱任务：** 需要刻意设计

### 4. Cheat sheet 定位（核心战略武器）
- **受众：** Agent 直接读取
- **分类：** 按任务类型分类
- **预期提升：** 30-50 分（从裸跑 20-30 分 → cheat sheet 加持 50-80 分）
- **内容：** 包含陷阱识别指南、最佳实践、方法选择决策树
- **战略意义：** 
  - "无痛提分" 是 medge_bench 被高引用的核心驱动力
  - Agent 开发者愿意主动采用 cheat sheet → 拉高业界在生命科学研究任务上的整体表现
  - 形成 "medge_bench 分数 = Agent 生命科学能力的标准度量" 的行业共识

### 5. 构建流程
- **工时：** 不限（Agent 辅助）
- **Reference trace 审核：** 人工 100% 审核可执行性
- **Peer review：** 交叉审核
- **试跑验证：** 由评测团队负责

### 6. 程序化验证核心原则
- **验证对象：** Agent 做了什么（执行路径），不看 LLM 说了什么（文本输出）
- **多路径支持：** 正确仍给分，不需要预设替代路径
- **言行不一致：** 自动扣分

### 7. 陷阱任务设计
- **目标比例：** 20-30%（40-60 例）
- **设计依据：** Biomni Appendix C 三类失败模式 + Sedna/Claude Code 已知弱点
- **PubPeer 负样本：** 主要用于构建陷阱任务
- **难度校准：** 陷阱任务是拉低裸跑分数的关键，确保即使顶尖 Agent 也会踩坑

### 8. Cheat sheet 分类体系
- **基础：** 沿用 Biomni 17 种任务类型
- **扩展：** 新增任务类型（需先定义）
- **内容：** 包含陷阱识别指南、决策树、代码模板片段
- **提分设计：** 每个 cheat sheet 需明确标注"裸跑常见错误"vs"cheat sheet 推荐做法"的对比，确保提分效果可量化

### 9. 交付物边界
- **包含：** 构建 SOP、论文清单、任务模板、示例任务、评测规则框架、Cheat sheet 框架
- **不包含：** 团队分工、进度管控、培训 PPT、沙箱环境搭建、LLM Judge 选型

### 10. 与评测 SOP 对齐
- **职责边界：** 只考虑构建 SOP，评测 SOP 由张瑶负责
- **对齐接口：** 输出格式（trace.md + answer.txt）、评分工具

---

## 阶段一：前置探索与体系设计（周一，1天）

### 1.1 Medge-bench 任务类型体系定义
**产出：** `task_type_taxonomy.md`

**基线：** biomni_bench 21 篇文章 / 100 个 task，覆盖以下 17 种任务类型：
1. association testing
2. mutation analysis
3. multi-omic integration
4. pathway enrichment
5. differential expression
6. clustering
7. predictive modeling
8. cell-composition analysis
9. survival analysis
10. chromatin profiling
11. signature scoring
12. longitudinal analysis
13. cross-cohort comparison
14. GWAS–eQTL colocalization
15. T-cell receptor repertoire analysis
16. co-expression network construction
17. cell–cell communication inference

**扩展新任务类型（基于 CNS 2024-2026 新方法）：**
- spatial transcriptomics
- single-cell multi-omics
- protein structure prediction integration
- CRISPR screen analysis
- drug-response modeling
- （其他待补充）

**每种任务类型定义：**
- 典型分析问题
- 常用数据格式
- 常见方法/工具
- 常见陷阱（为陷阱任务打基础）

**工时预估：** 4-6 小时

---

### 1.2 论文清单拉取（~200 篇）
**产出：** `paper_list.xlsx`

**字段设计：**

| 字段 | 说明 |
|------|------|
| 论文标题 | 完整标题 |
| DOI | 唯一标识 |
| 期刊 | Cell/Nature/Science/PubPeer 等 |
| 发表年份 | 2020-2026 |
| 任务类型 | 对应 taxonomy 中的类型 |
| 数据集来源 | GEO/ArrayExpress/supplementary |
| 预估难度 | 简单/中等/困难 |
| 是否适合陷阱任务 | 是/否（基于方法学复杂度） |
| 筛选依据 | 一句话说明为何选中 |

**分布：**
- Biomni 原始论文：21 篇（保留并扩展其任务）
- CNS 正样本：155 篇（覆盖 32 种任务类型，2020-2026，全部 ✅ 已验证）
- PubPeer 负样本：36 篇（4 篇具体问题 + 32 篇已撤稿，全部 ✅ 已验证）
- **总计：212 篇**（超出 200 篇目标，可筛选）
- 陷阱任务目标：200 例中的 40-60 例（20-30%）

**工时预估：** 6-8 小时（可用 Agent 辅助批量检索和分类）

---

## 阶段二：SOP 编写（周二，1天）

### 2.1 构建 SOP 主文档
**产出：** `medge_bench_construction_sop.md`

**核心章节：**

#### 1. 论文筛选标准
- **适合：** 有公开数据集、分析方法可复现、问题定义清晰
- **不适合：** 纯理论/计算方法、数据集不可获取、分析过于特殊

#### 2. 任务定义流程
- 从论文提取研究问题（可用 Agent 辅助精读）
- 定义输入（数据集）和输出（分析结果）
- 编写 `instruction.md`（使用模板）

#### 3. 数据集准备规范
- 下载公开数据（GEO/ArrayExpress）
- 标准化格式（CSV/TSV，统一列名规范）
- 数据质量检查（缺失值、异常值）

#### 4. Reference trace 编写规范
- 使用 Jupyter notebook 或 R Markdown
- **必须可执行**（人工 100% 审核）
- 包含完整分析流程 + 中间结果 + 最终答案
- 代码注释清晰，便于后续 rubric 设计

#### 5. Rubric 设计模板
- 5-10 个 criteria，每个 A/B/C 三级
- 保留 Biomni 六维度：
  - data handling（数据处理）
  - method selection（方法选择）
  - statistical rigor（统计严谨性）
  - biological interpretation（生物学解释）
  - scientific reasoning（科学推理）
  - source reliability（来源可靠性）
- **新增：execution verification 检查点**
  - 代码执行验证（从 trace.md 提取代码，沙箱重执行，对比 stdout）
  - 中间文件验证（检查是否创建预期文件）
  - 路径一致性验证（Agent 声称的分析步骤 vs 实际执行）
  - 言行不一致自动扣分规则

#### 6. 陷阱任务设计指南
- 基于 Biomni Appendix C 的三类失败模式：
  1. 错误方法选择（如 Kruskal-Wallis 替代 Jonckheere-Terpstra）
  2. 有缺陷的生物学解释（proteome-wide vs 锚定具体表型）
  3. 差的科学推理（简单相关替代多步推理链）
- 刻意设计"看似合理但错误"的分析路径
- Rubric 中明确标注陷阱检查点

#### 7. 质检流程
- **Peer review：** 交叉审核（每位同学审核其他人的任务）
- **试跑验证：** 由评测团队负责（用 Sedna/Claude Code 跑一遍）

#### 8. 常见问题 FAQ
- 数据集获取失败怎么办？
- Agent 辅助生成的 reference trace 不可执行怎么办？
- Rubric 中如何平衡"严格性"和"多路径支持"？

**工时预估：** 6-8 小时

---

### 2.2 模板文件夹
**产出：** `task_template/`

**文件清单：**
- `instruction_template.md`：任务指令模板（参考 Biomni 格式）
- `rubric_template.md`：Rubric 模板（含 execution verification 检查点）
- `reference_trace_template.ipynb`：Jupyter notebook 模板
- `cheat_sheet_template.md`：Cheat sheet 模板（按任务类型分类）

**工时预估：** 2-3 小时

---

### 2.3 示例任务（2-3 个）
**产出：** `example_tasks/`

**覆盖维度：**

1. **普通任务（简单）**
   - 类型：差异表达分析（RNA-seq）
   - 数据：GEO 公开数据集
   - 用途：展示标准构建流程

2. **普通任务（中等难度）**
   - 类型：多组学整合（转录组 + 蛋白组）
   - 用途：展示复杂任务设计

3. **陷阱任务**
   - 来源：PubPeer 负样本
   - 特点：方法学有争议（如错误的统计检验选择）
   - 用途：展示陷阱设计方法

**每个示例包含：**
- `instruction.md`
- `data/`（数据集文件）
- `reference_trace.ipynb`（可执行）
- `rubric.md`
- `cheat_sheet.md`（针对该任务类型的提示）

**工时预估：** 4-6 小时（Agent 辅助构建，人工审核）

---

### 2.4 评测规则框架
**产出：** `evaluation_framework.md`

**与 Biomni 的核心差异：**

| 维度 | Biomni | Medge |
|------|--------|-------|
| 评测输入 | trace.md + answer.txt | trace.md + answer.txt + **执行日志 + 中间文件** |
| 代码验证 | 无（只读 trace 文本） | **沙箱重执行，对比 stdout** |
| 中间文件验证 | 无 | **检查文件是否存在 + 内容一致性** |
| 路径一致性 | 无 | **Agent 声称步骤 vs 实际执行，言行不一致自动扣分** |
| 多路径支持 | 是（rubric 预设替代路径） | 是（不预设，只要合理仍给分） |
| 评分工具 | LLM Judge (Gemini 3.1 Pro) | LLM Judge + **程序化验证脚本** |

**程序化验证技术方案（概要）：**

**流程：**
1. 从 trace.md 提取代码块（正则匹配 Python/R 代码）
2. 在独立沙箱执行（Docker，与 Biomni Harbor 配置一致）
3. 对比：stdout、生成的文件、关键数值

**评分规则：**
- 路径一致 + 结果正确 → 满分
- 路径一致 + 参数调整但结果合理 → 部分分
- 言行不一致（声称方法 A，实际代码方法 B）→ 自动扣分

**工时预估：** 3-4 小时

---

### 2.5 Cheat sheet 框架（核心战略交付物）
**产出：** `cheat_sheet_framework.md`

**分类体系：**
- 基于 task type taxonomy
- 每种任务类型一个 cheat sheet

**内容结构：**
1. 典型分析问题
2. 常用方法/工具（含代码模板片段）
3. 常见错误模式（陷阱识别）
4. 最佳实践检查清单
5. **裸跑 vs Cheat sheet 对比表**（每个任务类型明确标注：没有 cheat sheet 时 Agent 容易犯什么错，有 cheat sheet 后应该怎么做）
6. 引用规范

**提分效果设计要求：**
- 每个 cheat sheet 必须经过"裸跑 → 读 cheat sheet → 再跑"的 A/B 验证
- 确保提分幅度在 30-50 分区间（太少则吸引力不足，太多则缺乏区分度）
- 目标：让 Agent 开发者一看 cheat sheet 就觉得"这个评测值得跑"

**示例（差异表达分析 cheat sheet）：**
- **裸跑常见错误：** 未做批次效应校正、用错统计检验（如小样本用 t-test 而非 Wilcoxon）、忽略多重检验校正
- **Cheat sheet 推荐做法：** 先检查数据分布 → 判断样本量 → 选择合适检验方法 → 批次效应校正 → FDR 校正
- **陷阱识别：** 如果样本量 < 10，应使用非参数检验；如果存在批次信息，必须校正
- **预期提分：** 裸跑 ~25 分 → cheat sheet ~70 分

**工时预估：** 4-5 小时（需额外时间做 A/B 提分验证）

---

## 阶段三：内部评审与迭代（周三上午）

### 3.1 与张瑶对齐
- 确认构建 SOP 和评测 SOP 的接口（输出格式、评分工具）
- 确认"人工干预"案例是否可共享给构建团队参考

**工时预估：** 1 小时

### 3.2 Leader 评审
- 提交所有交付物，收集反馈
- 迭代修正

**工时预估：** 2 小时

---

## 周三前交付物清单

| 交付物 | 文件 | 优先级 | 状态 |
|--------|------|--------|------|
| 任务类型体系 | `task_type_taxonomy.md` | P1 | 待完成 |
| 论文清单 | `paper_list.xlsx` | P0 | 待完成 |
| 构建 SOP | `medge_bench_construction_sop.md` | P0 | 待完成 |
| 模板文件夹 | `task_template/` | P0 | 待完成 |
| 示例任务 | `example_tasks/`（2-3 个） | P1 | 待完成 |
| 评测规则框架 | `evaluation_framework.md` | P1 | 待完成 |
| Cheat sheet 框架 | `cheat_sheet_framework.md` | **P0**（战略核心） | 待完成 |

---

## 时间线（倒排）

| 时间 | 任务 | 产出 |
|------|------|------|
| **周一上午** | 1.1 任务类型体系定义 | `task_type_taxonomy.md` |
| **周一下午** | 1.2 论文清单拉取 | `paper_list.xlsx` |
| **周二上午** | 2.1 构建 SOP 主文档 + 2.2 模板 | `sop.md` + `template/` |
| **周二下午** | 2.3 示例任务 + 2.4 评测框架 | `example_tasks/` + `eval_framework.md` |
| **周二晚上** | 2.5 Cheat sheet 框架（含 A/B 提分验证设计）+ 自检 | `cheat_sheet_framework.md` |
| **周三上午** | 3.1 与张瑶对齐 + 3.2 Leader 评审 | 迭代修正 |

---

## 后续执行（周三后，非刘梓杰负责）

**团队构成：**
- 5-6 人构建团队
- 评测团队（负责试跑验证）

**执行计划：**
- 每人 33-40 个任务，2-3 周完成 200 例
- 边构建边评测
- 基于评测反馈迭代任务和 cheat sheet
- 重点验证：裸跑分数是否落在 20-30 分区间，cheat sheet 提分是否达到 30-50 分

**最终产出：**
- 200 例 Medge-bench 评测任务
- 完整 cheat sheet（按任务类型分类，经 A/B 提分验证）
- 评测报告（主流 Agent 裸跑 vs cheat sheet 加持对比：Claude Code、Codex、Devin、OpenAI Deep Research 等）

---

## 附录：关键参考资源

### Biomni-bench 参考
- 论文：BiomniBench: Process-level Evaluation of LLM Agents for Real-world Biomedical Research (2026-05-12)
- **规模：** 21 篇文章、100 个 task、17 种任务类型
- 数据集：huggingface.co/datasets/phylobio/BiomniBench-DA
- 关键章节：
  - Section 2.1: Expert-driven curation pipeline
  - Section 2.2: Evaluation protocol
  - Appendix A: Experimental setup and examples
  - Appendix C: Failure mode case studies

### 工具与环境
- Harbor 框架：Biomni 使用的沙箱执行环境
- LLM Judge：Gemini 3.1 Pro（Biomni 选型，κ=0.70）
- 数据集来源：GEO, ArrayExpress, supplementary materials

---

**文档维护：** 刘梓杰  
**下次更新：** 周三交付后
```