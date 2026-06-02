# Medge-bench 构建 TODO

> 最后更新: 2026-06-02

## 已完成

- [x] BiomniBench-DA 评测机制分析（飞书文档 `VzXKdAIt3oMcY4xSmX1cvnv4ndg`）
- [x] 论文原文核实与飞书文档修正（5 节完整版）
- [x] plan.md 任务分解与 15 问 grill-me 对齐
- [x] `01_任务分解/medge_bench_task_breakdown.md` — 任务分解文档
- [x] `01_任务分解/task_type_taxonomy.md` — 29 类任务类型定义
- [x] `03_调研报告/生物医学LLM评测基准调研_gemini.md` — DeepResearch 调研报告（29 类任务 + 候选论文）
- [x] `02_论文清单/paper_list.xlsx` — 论文清单（215 篇 CNS + 22 篇 PubPeer + 21 篇 Biomni 已用）
- [x] `03_调研报告/harbor.md` — Harbor 框架调研
- [x] 目录结构整理（00_参考资料/01_任务分解/02_论文清单/03_调研报告/04_待创建）
- [x] **P0 DOI/数据验证**（2026-06-02 完成）
  - [x] 批量验证 258 篇论文 DOI → 25 pass / 70 mismatch / 163 http_error
  - [x] 验证 22 篇 PubPeer URL → 1 ok / 3 404 / 1 placeholder / 17 待搜索
  - [x] 标记 3 篇问题论文（Oncoscience / medRxiv / GLP-1）
  - [x] BiomniBench 21 篇交叉比对 → 0 DOI 重叠 ✅
  - [x] `02_论文清单/doi验证/p0_validation_report.md` — 完整验证报告

## 待办

### P0-A — DOI 修正（验证已完成，进入修正阶段）

> 验证结果：258 篇中仅 25 篇 DOI 有效且匹配，233 篇需修正  
> 详见：`02_论文清单/doi验证/p0_validation_report.md`

- [ ] **CNS正样本集 209 篇 DOI 修正**（151 http_error + 58 mismatch）
  - 使用 Crossref 标题反查 API 搜索正确 DOI
  - 对无法反查的论文，使用 PubMed / Google Scholar 手动搜索
- [ ] **PubPeer负样本集 19 篇 DOI 修正**（12 http_error + 7 mismatch）
- [ ] **BiomniBench已用论文 5 篇 DOI 修正**（已有前期建议 DOI，见 `doi_title_validation_review.tsv`）
- [ ] 更新 paper_list.xlsx 中所有修正后的 DOI
- [ ] 重新运行 `validate_dois.py` 确认修正结果

### P0-B — PubPeer URL 修正

- [ ] 替换 STAP 论文占位符 URL（`B9BF2D3E83DF32CAEFFDAC159A2A94`）
- [ ] 修复 3 个 404 URL（确认论文是否仍在 PubPeer）
- [ ] 搜索 17 篇"待搜索"论文的实际 PubPeer URL

### P0-C — 问题论文决策

- [ ] Oncoscience (液态活检, CNS#13) → ❌ 移除，补充其他 CNS 论文
- [ ] medRxiv (代谢组学, CNS#14) → ⚠️ 搜索是否已发表于正式期刊
- [ ] GLP-1 GWAS (23andMe, CNS#8) → ⚠️ 确认数据可用性，不可用则替换

### P0 — 周三前交付物

- [x] `01_任务分解/task_type_taxonomy.md` — 29 类任务体系定义（**已完成**）
- [ ] `04_待创建/medge_bench_construction_sop.md` — 构建 SOP 主文档
  - 论文筛选标准
  - 任务定义流程
  - 数据集准备规范
  - 参考 trace 编写规范
  - Rubric 设计模板
  - 质量审核流程
- [ ] `04_待创建/task_template/` — 模板文件
  - instruction.md 模板
  - rubric 模板（含执行验证检查项）
  - reference trace 模板
  - cheat sheet 模板
- [ ] `04_待创建/example_tasks/` — 2-3 个完整示例任务包
- [ ] `04_待创建/evaluation_framework.md` — 评测规则框架（程序化验证层设计）
- [ ] `04_待创建/cheat_sheet_framework.md` — Cheat sheet 大纲

### P1 — SOP 评审（周三）

- [ ] 与张瑶对齐评测 SOP 与构建 SOP 的一致性
- [ ] 请 leader 评审 SOP 文档
- [ ] 收集反馈并迭代

### P1 — 招募准备

- [ ] 整理招募说明（任务描述、技能要求、工时预估）
- [ ] 准备简化版培训材料
- [ ] 确定 5-6 人分工方式（按论文 or 按任务类型）

### P2 — 周三后执行（2 周）

- [ ] 批量构建：5-6 人并行，每人 25-30 任务
- [ ] 边构建边评测
- [ ] Cheat sheet 编写（汇总构建经验 + 常见错误模式）

## 关键决策记录

| 决策 | 结论 | 来源 |
|------|------|------|
| 评测哲学 | 看 Agent 做了什么，不看 LLM 说了什么 | grill-me Q12 |
| 正确结果处理 | 正确仍然给分，不用预设替代路径 | grill-me Q12 |
| 言行不一致 | 自动扣分 | grill-me Q12 |
| 论文问题比例 | 7:1 不需要（论文本身有问题的比例） | grill-me Q1 |
| Cheat sheet | Agent 直接读取，按任务类型分类，预期提升 10 分 | grill-me Q4 |
| 参考 trace | Agent 辅助生成，工时不限，交叉验证由测评团队负责 | grill-me Q5 |
| 程序化验证 | 100% 任务覆盖，看分析路径和 LLM 文本输出是否一致 | grill-me Q6 |
| 论文叙事 | 定义全面的生命科学研究任务，开源 cheat sheet | plan.md |
| 任务类型 | Biomni 17 经典 + 12 新兴 = 29 类 | 调研报告 |

## 文件索引

```
medge_bench/
├── plan.md                          # leader 任务分配
├── README.md                        # 目录结构说明
├── TODO.md                          # 本文件
│
├── 00_参考资料/
│   ├── BiomniBench原始论文/
│   │   └── MinerU_markdown_BiomniBench_*.md  # BiomniBench 原始论文（67KB）
│   ├── 早期探索方案/                          # 5月28日的初步方案（01-08）
│   └── 竞品调研/                              # 其他评测框架调研（待补充）
│
├── 01_任务分解/
│   ├── medge_bench_task_breakdown.md          # 刘梓杰任务分解（15问对齐）
│   └── task_type_taxonomy.md                  # 29类任务类型定义 ✅
│
├── 02_论文清单/
│   ├── paper_list.xlsx                        # 论文清单（215 CNS + 22 PubPeer + 21 Biomni）
│   ├── paper_list.before_doi_fill.xlsx        # DOI填充前备份
│   ├── paper_list.before_doi_title_validation.xlsx  # DOI验证前备份
│   └── doi验证/
│       ├── doi_title_validation*.tsv          # DOI/标题验证结果（前期41篇）
│       ├── doi_title_validation_summary.md    # 前期验证总结
│       ├── doi_validation_full.tsv            # 完整258篇验证记录 ✅ NEW
│       ├── doi_validation_full_summary.md     # 完整验证摘要 ✅ NEW
│       └── p0_validation_report.md            # P0验证完整报告 ✅ NEW
│
├── 03_调研报告/
│   ├── DeepResearch.md                        # DeepResearch 提示词
│   ├── deep-research-report_gpt.md            # GPT-4 调研报告
│   ├── 生物医学LLM评测基准调研_gemini.md       # Gemini 调研报告
│   └── harbor.md                              # Harbor 框架调研
│
└── 04_待创建/
    ├── task_template/                         # 任务模板（待创建）
    ├── example_tasks/                         # 示例任务包（待创建）
    ├── medge_bench_construction_sop.md        # 构建SOP（待创建）
    ├── evaluation_framework.md                # 评测框架（待创建）
    └── cheat_sheet_framework.md               # Cheat sheet（待创建）
```
