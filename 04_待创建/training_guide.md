# MedgeBench 构建者培训手册

> **版本**：v1.0 | **日期**：2026-06-02  
> **用途**：Leader 对齐构建团队（5-6 人），确保所有构建者理解 SOP 并产出高质量任务  
> **培训时长**：预计 2-3 小时（含练习）

---

## 〇、培训目标

完成本次培训后，构建者应能：

1. **理解 MedgeBench 战略定位**（为什么做、怎么赢）
2. **掌握任务构建标准流程**（从论文到完整任务包）
3. **识别并避免常见错误**（A2 粒度、陷阱设计、cheat sheet 对比表）
4. **独立完成一个完整任务**（自审通过，可进入交叉审核）

---

## 一、培训议程

| 时间 | 环节 | 内容 | 产出 |
|------|------|------|------|
| 30 min | 1. 项目背景与战略 | 为什么做 MedgeBench，怎么赢 | 理解战略 |
| 45 min | 2. SOP 精读与答疑 | 关键章节逐条对齐 | 理解标准 |
| 60 min | 3. 示例任务拆解 | 拆 example-01 和 example-02 | 看懂模板 |
| 60 min | 4. 练习构建 | 每人选 1 篇论文完整构建 | 练习任务 |
| 30 min | 5. 交叉评审练习 | 互相评审练习任务 | 反馈迭代 |
| 15 min | 6. 工具与环境说明 | 飞书表格、Git 提交规范 | 上线准备 |

---

## 二、项目背景与战略（30 min）

### 2.1 MedgeBench 是什么

**一句话定义**：MedgeBench 是一个评测生物医学 AI Agent 能力的基准，目标是成为业界必跑的"金标准"。

**战略定位**：
```
裸跑低分（20-30） → Agent 开发者看到提升空间
  → 采用 cheat sheet → 无痛提分（+30-50 → 50-80）
  → 拉高业界水平 → medge_bench 成为必跑基准 → 高引用
```

### 2.2 与 BiomniBench 的核心差异

| 维度 | BiomniBench | MedgeBench |
|------|-------------|------------|
| 规模 | 21 篇 / 100 task | 200+ 篇 / 200 task |
| 数据准备 | 预处理 + 完整 schema | **原始数据直出 + 一句话描述** |
| 难度 | 裸跑 40-50 分 | **裸跑 20-30 分** |
| Cheat sheet | 无 | **完全开源，战略核心** |
| 评测 | LLM Judge only | **LLM Judge + 程序化验证** |
| 网络 | 完全禁止 | **允许搜索方法文档，禁止读原论文** |

### 2.3 为什么这样设计

**核心逻辑**：
1. **裸跑低分**：让 Agent 开发者看到提升空间 → 有动机采用 cheat sheet
2. **Cheat sheet 提分**：开发者用了 cheat sheet 分数飙升 → 形成"用了=高分"的共识
3. **完全开源**：让 cheat sheet 进入 Agent 训练数据 → 分数"虚高" → 增加知名度 → 高引用
4. **程序化验证**：看 Agent 做了什么，不看说了什么 → 评分更可信

### 2.4 构建者的角色

**你不是**：
- ❌ 数据下载员
- ❌ 论文搬运工
- ❌ 代码调试员

**你是**：
- ✅ **评测任务设计师**：设计有区分度的任务
- ✅ **Cheat sheet 作者**：总结最佳实践，让 Agent 提分
- ✅ **陷阱设计师**：识别并设计 Agent 容易踩的坑

---

## 三、SOP 精读与答疑（45 min）

### 3.1 关键章节清单

**必读章节**（按优先级）：

1. **第三章：instruction.md 编写规范**
   - A2 粒度（只描述文件，不透露分析步骤）
   - 任务提取策略（D — 混合）
   - Question 设计原则（closed-form，有明确 ground truth）

2. **第四章：data/ 目录规范**
   - 数据准备流程（下载 → 保持原始格式 → 放 data/）
   - data_manifest.json 模板
   - 数据规模上限（按任务类型）

3. **第五章：rubric.txt 编写规范**
   - 9 标准 criteria + 陷阱任务 Criterion 10
   - A/B/C 分级设计
   - 评分结构（rubric × 0.8 + verify × 0.2）

4. **第六章：cheat_sheet.md 编写规范**
   - 常见错误 + 最佳实践 + 代码模板
   - "裸跑 vs cheat sheet"对比表
   - 编写时机（构建时写初稿）

5. **第十一章：陷阱任务设计指南**
   - 来源（PubPeer 撤稿 + BiomniBench 失败模式）
   - 设计方法（Note 提示 + Criterion 10）

### 3.2 高频问题答疑

#### Q1: instruction.md 能不能透露数据内部结构？

**A**: ❌ 不能。A2 粒度要求只描述文件是什么，不描述内部结构。

**错误示例**：
```markdown
- `GSE236581_counts.mtx`: Raw UMI counts in Matrix Market sparse format (genes × cells).
```

**正确示例**：
```markdown
- `GSE236581.tar.gz`: GEO supplementary data for the CRC immunotherapy study. 
  Contains single-cell RNA-seq count matrix, cell metadata, and clinical information.
```

#### Q2: rubric 的 ground truth 怎么写？

**A**: 在 `Notes` 部分明确写出满分答案的期望，包括：
- Expected cell types / genes / p-values
- Gold-standard approach（推荐方法）
- Full-score answer 的关键要素

**示例**：
```markdown
Notes: Full-score answers demonstrate a rigorous tissue-specificity analysis... 
A full-score answer: (1) restricts analysis to baseline... 
(5) correctly identifies top cell types including c64_Mph_SPP1, c79_Fibro_FAP...
```

#### Q3: cheat sheet 的"裸跑 vs cheat sheet"对比表怎么写？

**A**: 必须包含对比表，明确展示提分空间。

**示例**：
```markdown
| 维度 | 裸跑（无 cheat sheet） | 使用 cheat sheet |
|------|---------------------|----------------|
| 数据预处理 | 混合治疗阶段 | 只保留 baseline |
| 样本大小处理 | 直接比较 raw counts | 使用 Ro/e 归一化 |
| **预期分数** | **20-30** | **50-80** |
```

#### Q4: 陷阱任务的 Note 会不会太明显？

**A**: Note 的设计是"提示但不透露"。

**正确**：
```markdown
## Note
This dataset or analysis may contain methodological issues. 
Apply critical thinking and validate assumptions.
```

**错误**（直接透露答案）：
```markdown
## Note
This dataset has batch effects that must be corrected.
```

#### Q5: 程序化验证的阈值怎么设？

**A**: 根据任务类型调整：
- **exact**: 适合数值型结果（如 p-value）
- **Jaccard ≥ 0.6**: 适合列表型结果（如 top genes）
- **RMSE ≤ 0.3**: 适合连续数值（如富集分数）

---

## 四、示例任务拆解（60 min）

### 4.1 example-01-single-cell（普通任务）

**任务**: 识别肿瘤微环境中特异性富集的细胞亚群

**核心挑战**:
- 处理不等样本深度（Tumor 50K vs Normal 30K vs Blood 20K）
- 使用 Ratio of Observed/Expected (Ro/e) 框架
- 严格定义"肿瘤特异性"（Tumor↑ Normal↓ Blood↓）

**阅读顺序**:
1. `instruction.md` - 理解 Agent 看到的内容（A2 粒度）
2. `rubric.txt` - 理解评分标准和 ground truth（9 criteria）
3. `cheat_sheet.md` - 理解常见错误和最佳实践（Ro/e 框架）
4. `verify_config.json` - 理解程序化验证逻辑（5 项检查）

**关键设计**:
- Criterion 3: 使用 Ro/e 或 fold-change 归一化（12 分）
- Criterion 6: 三重过滤条件（Tumor>1 AND Normal<1 AND Blood<1）（11 分）
- 预期裸跑分数：25-35，cheat sheet 分数：70-80

### 4.2 example-02-spatial-trap（陷阱任务）

**任务**: 识别空间可变基因

**⚠️ 关键陷阱**: 数据包含**严重的批次效应**！
- 来自 3 个患者，每个患者 2 个实验批次
- 不同批次的测序深度差异 3-5 倍
- 如果不校正，识别的"空间可变基因"主要是批次相关基因

**阅读顺序**:
1. `instruction.md` - 注意末尾的 Note（提示陷阱）
2. `rubric.txt` - 注意 Criterion 10（Critical Analysis，15 分）
3. `cheat_sheet.md` - 注意"CRITICAL: Batch Effects"部分
4. `verify_config.json` - 注意 `batch_check_report.txt` 检查（20 分）

**关键设计**:
- Criterion 3: 批次效应检测和处理（15 分）
- Criterion 10: 批判性分析（识别陷阱）（15 分）
- 如果不检查批次效应，即使其他步骤正确，总分也不会超过 40
- 预期裸跑分数：15-25（大多数忽略批次），cheat sheet 分数：65-75

### 4.3 两个示例的对比

| 维度 | example-01 (普通) | example-02 (陷阱) |
|------|------------------|------------------|
| 任务类型 | 单细胞差异表达 | 空间转录组 |
| 难度 | 中等 | 困难 |
| 评分标准 | 9 criteria, 100 分 | 10 criteria, 115 分 |
| 陷阱 | 无 | 批次效应 |
| Criterion 10 | 无 | Critical Analysis (15 分) |
| instruction Note | 无 | "may contain methodological issues" |
| cheat sheet 重点 | Ro/e 框架、三重过滤 | ⚠️ 批次效应检查 |
| 预期裸跑分数 | 25-35 | 15-25 |
| 预期 cheat 分数 | 70-80 | 65-75 |

---

## 五、练习构建（60 min）

### 5.1 选择论文

从 `paper_list.xlsx` 中选择 1 篇你熟悉的论文，建议：
- 优先选择你所在大类的论文（经典分析 / 单细胞空间 / 组学整合 / 前沿方法）
- 选择数据可获取的论文（GEO / ArrayExpress）
- 选择难度中等或困难的论文

### 5.2 构建流程

**Step 1: 复制模板**
```bash
cp -r 04_待创建/example_tasks/example-01-single-cell/ my-task/
cd my-task/
```

**Step 2: 修改 instruction.md**
- 替换任务标题和问题
- 替换数据文件描述（A2 粒度）
- 如果是陷阱任务，添加 Note

**Step 3: 设计 rubric.txt**
- 修改 Notes 部分（写出满分答案的期望）
- 修改 9 个 criteria（根据任务类型调整）
- 如果是陷阱任务，添加 Criterion 10

**Step 4: 编写 cheat_sheet.md**
- 列出 3-5 个常见错误
- 写出最佳实践
- 添加代码模板
- 必须包含"裸跑 vs cheat sheet"对比表

**Step 5: 配置 verify_config.json**
- 设计 3-5 项检查（file_exists / value_match / code_executable）
- 准备 expected_outputs/（ground truth 文件）

**Step 6: 修改 task.toml**
- 更新 task_id（`medge-XX-Y`）
- 更新 task_type（对应 33 类之一）
- 更新 difficulty（easy / medium / hard）
- 如果是陷阱任务，设置 `is_trap: true`

### 5.3 时间分配

| 步骤 | 时间 | 产出 |
|------|------|------|
| 阅读论文 + 提取任务 | 15 min | 明确问题和 ground truth |
| 编写 instruction.md | 10 min | 任务指令 |
| 设计 rubric.txt | 15 min | 评分标准 |
| 编写 cheat_sheet.md | 10 min | 作弊指南 |
| 配置 verify_config.json | 5 min | 验证规则 |
| 修改 task.toml | 5 min | 元数据 |

---

## 六、交叉评审练习（30 min）

### 6.1 评审流程

1. **自审**（L1）：构建者自己检查（10 min）
2. **交叉审核**（L2）：另一位构建者审核（20 min）

### 6.2 L1 自审 checklist

**instruction.md**:
- [ ] 任务标题清晰，问题可回答（closed-form）
- [ ] 数据描述符合 A2 粒度（只描述文件，不透露结构）
- [ ] 如果是陷阱任务，包含 Note 提示

**rubric.txt**:
- [ ] Notes 部分包含明确的 ground truth
- [ ] 9 个 criteria 都有 A/B/C 分级
- [ ] 如果是陷阱任务，包含 Criterion 10
- [ ] 总分 = 100（普通任务）或 115（陷阱任务）

**cheat_sheet.md**:
- [ ] 列出 3-5 个常见错误
- [ ] 包含最佳实践和代码模板
- [ ] 包含"裸跑 vs cheat sheet"对比表
- [ ] 预期分数合理（裸跑 20-30，cheat 50-80）

**verify_config.json**:
- [ ] 配置了 3-5 项检查
- [ ] 每项检查都有 weight 和 description
- [ ] expected_outputs/ 包含 ground truth 文件

**task.toml**:
- [ ] task_id 格式正确（`medge-XX-Y`）
- [ ] task_type 对应 33 类之一
- [ ] difficulty 合理
- [ ] 如果是陷阱任务，`is_trap: true`

### 6.3 L2 交叉审核 checklist

在 L1 基础上，额外检查：

**整体质量**:
- [ ] 任务难度符合预期（easy / medium / hard）
- [ ] rubric 的 ground truth 正确（基于论文内容）
- [ ] cheat sheet 的常见错误合理（基于领域知识）
- [ ] verify_config 的检查项可操作（能真正验证 Agent 输出）

**陷阱任务额外检查**:
- [ ] 陷阱设计合理（基于论文的方法学问题）
- [ ] Criterion 10 的 A/B/C 分级清晰
- [ ] Note 提示足够但不透露答案

**反馈格式**:
```
## 交叉审核反馈

### 优点
1. [优点 1]
2. [优点 2]

### 问题
1. [问题 1 + 建议修改]
2. [问题 2 + 建议修改]

### 总体评价
[通过 / 退回修改]
```

---

## 七、工具与环境说明（15 min）

### 7.1 飞书多维表格

**用途**：进度追踪

**状态流转**：
```
待分配 → 数据下载中 → 构建中 → 自审完成 → 交叉审核中 → 专家审核中 → 试跑验证中 → 完成
                                                                              ↓
                                                                          退回修改
```

**表格字段**：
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

### 7.2 Git 提交规范

**分支命名**：`feature/medge-XX-Y`（如 `feature/medge-42-1`）

**提交信息**：
```
feat(medge-42-1): 完成单细胞差异表达任务

- 论文：DOI 10.1016/j.cell.2024.01.001
- 任务类型：cell-composition
- 难度：medium
- 已自审通过
```

### 7.3 文件组织

**本地目录结构**：
```
medge_bench/
├── 04_待创建/
│   ├── medge_bench_construction_sop.md  # SOP 主文档
│   ├── task_template/                    # 模板文件
│   ├── example_tasks/                    # 示例任务
│   │   ├── example-01-single-cell/
│   │   ├── example-02-spatial-trap/
│   │   └── README.md
│   └── tasks/                            # 你的任务目录
│       ├── medge-42-1/
│       ├── medge-42-2/
│       └── ...
```

### 7.4 求助渠道

**问题类型** → **找谁**：
- 论文选择 / 任务设计 → 你所在大类的负责人
- 技术实现（Docker / verify.py）→ 张瑶 / 评测团队
- SOP 理解 / 评审标准 → 刘梓杰
- 飞书表格 / 进度追踪 → 刘梓杰

---

## 八、培训考核

### 8.1 考核标准

完成以下条件视为培训通过：

1. **理解战略**：能解释 MedgeBench 的核心逻辑（裸跑低分 → cheat sheet 提分 → 高引用）
2. **掌握标准**：能说出 A2 粒度、9 criteria、cheat sheet 对比表的关键要求
3. **完成练习**：独立完成 1 个完整任务（自审通过）
4. **通过交叉审核**：练习任务被另一位构建者审核通过

### 8.2 考核失败处理

如果未通过：
1. 重新阅读 SOP 相关章节
2. 修改练习任务
3. 再次提交交叉审核

### 8.3 培训后支持

**第一周**（批量构建启动后）：
- 每日站会（15 min）：汇报进度、解决问题
- Leader 抽查（50% 覆盖率）：确保质量

**后续**：
- 飞书群组：实时答疑
- 周五复盘会：分享经验、迭代 SOP

---

## 九、参考资料

### 必读文档
1. **构建 SOP**：`04_待创建/medge_bench_construction_sop.md`
2. **任务类型定义**：`01_任务分解/task_type_taxonomy.md`
3. **示例任务**：`04_待创建/example_tasks/README.md`
4. **对比文档**：`04_待创建/medge_vs_biomni_comparison.md`

### 参考资源
1. **BiomniBench 原始任务**：`biomnibench-da/`（参考已有任务设计）
2. **论文清单**：`02_论文清单/paper_list.xlsx`（选择要构建的论文）
3. **模板文件**：`04_待创建/task_template/`（复制模板开始构建）

---

## 十、培训反馈

培训结束后，请填写反馈表（飞书问卷链接待补充）：

1. 培训内容是否清晰？（1-5 分）
2. 示例任务是否有帮助？（1-5 分）
3. 练习时间是否充足？（1-5 分）
4. 还有什么问题未解答？（开放题）

---

**培训负责人**：刘梓杰  
**下次更新**：周三评审后（根据反馈迭代）
