# Medge-bench 构建 TODO

> 最后更新: 2026-06-02

## 当前状态总览

| 指标 | 数值 | 目标 | 进度 |
|------|------|------|------|
| Biomni原始论文 | 21 篇 | 21 篇（基线） | ✅ |
| CNS正样本集 | **240 篇** | 175 篇 | ✅ **超额 65 篇** |
| PubPeer负样本集 | **37 篇** | 25 篇 | ✅ 超额 |
| 论文总计 | **298 篇** | 221 篇 | ✅ 超额 |
| 任务类型覆盖 | **33 种** | 17+ 种 | ✅ |
| 已验证论文 | **298 篇 (100%)** | 100% | ✅ 完成 |
| 构建SOP/模板 | 未开始 | — | 待启动 |
| Cheat sheet框架 | 未开始 | — | **P0 战略核心** |

---

## 已完成

### 基础建设
- [x] BiomniBench-DA 评测机制分析（飞书文档 `VzXKdAIt3oMcY4xSmX1cvnv4ndg`）
- [x] 论文原文核实与飞书文档修正（5 节完整版）
- [x] plan.md 任务分解与 15 问 grill-me 对齐
- [x] `01_任务分解/medge_bench_task_breakdown.md` — 任务分解文档
- [x] `01_任务分解/task_type_taxonomy.md` — 任务类型定义（已扩展至 33 类）
- [x] `03_调研报告/harbor.md` — Harbor 框架调研
- [x] 目录结构整理（00_参考资料/01_任务分解/02_论文清单/03_调研报告/04_待创建）

### 调研报告整合（6 轮 DeepResearch）
- [x] `生物医学LLM评测基准调研_gemini.md` → 来源_gemini sheet (15 篇)
- [x] `deep-research-report_gpt.md` → 来源_gpt_1 sheet (21 篇)
- [x] `deep-research-report_gpt_2.md` → 来源_gpt_2 sheet (49 篇, 46重叠)
- [x] `deep-research-report_gpt_3.md` → 来源_gpt_3 sheet (34 篇)
- [x] `deep-research-report_gpt_4.md` → 来源_gpt_4 sheet (7 篇新增)
- [x] `deep-research-report_gpt_5.md` → 来源_gpt_5 sheet (20 篇, 18新增)
- [x] `deep-research-report_gpt_6.md` → 来源_gpt_6 sheet (31 篇, 28新增)

### DOI/标题验证（多轮清理）
- [x] P0 DOI批量验证: 258 篇 → 25 pass / 70 mismatch / 163 http_error
- [x] P0-A DOI修正第一阶段: 60条高置信修正, 通过率 9.7% → 32.9%
- [x] P0-B PubPeer URL分析: 21篇需要URL, PubPeer内部哈希无法程序化构造
- [x] P0-C 问题论文处理: GLP-1/Oncoscience/medRxiv 已移除
- [x] GPT-2报告整合: 49篇论文导入, 重新验证307篇
- [x] **CrossRef+Scholar深度验证**: 发现73.2%论文DOI/标题不匹配（LLM幻觉）
- [x] 删除 149+4 篇完全无效论文
- [x] 45篇候选论文 SerpAPI Google Scholar 验证: 10确认/23标题修正/8弱匹配/4删除
- [x] GPT-6报告整合: 28篇全部验证通过, CrossRef+Scholar 双确认
- [x] **CNS正样本最终验证: 240篇全部 ✅ 已验证**
- [x] **PubPeer负样本最终验证: 37篇全部 ✅ 已验证（33已撤稿 + 4其他）**

### 数据整理与归一化
- [x] 任务类型命名统一: 40种 → 32种（合并12组重复命名）
- [x] 任务类型编号重分配: 按数量降序编号 1-32
- [x] 验证状态归一化: 30+种变体 → 3种（✅已验证/⚠️标题已更新/🔍弱匹配待确认）
- [x] 来源字段归一化: 统一为 gemini / gpt_1~gpt_6
- [x] 数据可用性归一化: Yes/Partial → 是/部分
- [x] 预估难度归一化: Hard/Medium → 困难/中等
- [x] Biomni重叠字段补空: 28处 → "否"
- [x] 删除 PubMed 工作列 (17-21) 和临时 sheet (DOI严格核验/DOI修正提案)

### PubPeer负样本集重建
- [x] 验证原有 25 篇: 发现 19 篇 (76%) 为 LLM 虚构, 保留 6 篇真实论文
- [x] PubMed API 拉取 440 篇 CNS 撤稿论文
- [x] 筛选 2015+ 生物医学相关: 82 篇
- [x] CrossRef + Scholar 验证 30 篇: 30/30 通过
- [x] 新增 30 篇到 PubPeer负样本集, 总计 36 篇
- [x] **新增 STAP 撤稿论文 (Nature 2014)**: 小保方晴子数据伪造事件, 总计 37 篇

### 同事论文清单整合 (2026-06-02)
- [x] `paper-inventory.xlsx` 导入 → 来源_同事 sheet (85 篇)
- [x] CrossRef + SerpAPI 验证 85 篇: 77 通过 / 6 重复 / 2 失败
- [x] 补入 78 篇到 CNS正样本集 (含 1 篇 DOI 修正: cold exposure 表观记忆)
- [x] 任务类型映射: 33 类全部覆盖, 0 篇 '其他任务'

---

## 待办

### P0 — 正样本集补全

- [x] ~~补充 14 篇论文达到 175 目标~~ → **已超额完成: 240 篇 CNS（目标 175，超额 65 篇）**

- [x] ~~处理 8 篇弱匹配论文~~ → **已完成: 2 篇修正DOI补入, 6 篇确认为LLM虚构已删除, SerpAPI交叉验证确认**

- [x] ~~处理 25 篇标题已更新论文~~ → **已完成: 全部 CrossRef 验证 sim=1.000, 状态已更新为 ✅ 已验证**

- [x] ~~72 篇未标注来源论文补标来源~~ → **部分完成: 3 篇通过标题匹配补标, 67 篇因LLM改写无法追溯（来源标为'同事'或空）**

### P0 — PubPeer负样本集增强

- [ ] **补充 PubPeer 链接**（37 篇均缺失）
  - 逐篇在 pubpeer.com 搜索, 填入讨论页 URL
  - 优先处理: #1 空间转录组、#4 泛癌真菌、#5/#6 已撤稿微生物组、#37 STAP

- [ ] **补充核心问题描述**
  - 当前仅标注 "PubMed标记为撤稿论文"
  - 逐篇查阅撤稿通知, 记录具体撤稿原因（数据伪造/图像重复/统计错误/伦理问题等）

- [ ] **细化陷阱任务设计方案**
  - 当前为模板文本, 需针对每篇论文定制具体陷阱设计

- [ ] **问题类型细化**
  - 28 篇统一标为 "已撤稿", 应细分为: 数据伪造/图像操纵/统计误用/剽窃/伦理违规等

### P1 — 构建 SOP 与模板（周三前交付）

- [ ] `04_待创建/medge_bench_construction_sop.md` — 构建 SOP 主文档
  - 论文筛选标准
  - 任务定义流程（从论文到评测任务的转化步骤）
  - 数据集准备规范（GEO/SRA/EGA 数据获取 + 清洗标准化）
  - 参考 trace 编写规范（Jupyter/R Markdown, 必须可执行）
  - Rubric 设计模板（Biomni A/B/C 三级 + 执行验证检查点）
  - 质量审核流程（peer review 机制）

- [ ] `04_待创建/task_template/` — 模板文件
  - instruction.md 模板
  - rubric 模板（含执行验证检查项）
  - reference trace 模板
  - cheat sheet 模板

- [ ] `04_待创建/example_tasks/` — 2-3 个完整示例任务包
  - 选取不同任务类型的论文, 完整走一遍构建流程
  - 建议选取: CRISPR筛选(最多) / 空间组学(新兴) / 液态活检(高价值)

- [ ] `04_待创建/evaluation_framework.md` — 评测规则框架
  - 代码执行验证（沙箱重执行 + stdout 对比）
  - 中间数据产物验证（文件系统审计 + ground truth 对比）
  - 结果一致性检查（声称 vs 实际）
  - 程序化验证层设计（100% 覆盖）

- [ ] `04_待创建/cheat_sheet_framework.md` — **Cheat sheet 框架（P0 战略核心）**
  - 按 33 种任务类型分类
  - 常见错误模式汇总
  - 最佳实践指南
  - **每个任务类型含"裸跑 vs cheat sheet"对比表**
  - **A/B 提分验证设计：裸跑 → 读 cheat sheet → 再跑，确保提分 30-50 分**

### P1 — SOP 评审（周三）

- [ ] 与张瑶对齐评测 SOP 与构建 SOP 的一致性
- [ ] 请 leader 评审 SOP 文档
- [ ] 收集反馈并迭代

### P1 — 招募准备

- [ ] 整理招募说明（任务描述、技能要求、工时预估）
- [ ] 准备简化版培训材料
- [ ] 确定 5-6 人分工方式（按论文 or 按任务类型）

### P2 — 批量构建（周三后, 2 周）

- [ ] 5-6 人并行, 每人 40-48 任务
- [ ] 边构建边评测
- [ ] Cheat sheet 编写（汇总构建经验 + 常见错误模式 + 裸跑 vs cheat sheet 对比表）
- [ ] **A/B 提分验证：确保裸跑 20-30 分 → cheat sheet 50-80 分**

---

## 根目录脚本清理

以下脚本为验证/整理过程中的临时脚本, 建议归档或清理:

| 脚本 | 用途 | 建议 |
|------|------|------|
| `validate_dois.py` | 早期DOI验证 | 归档到 `02_论文清单/doi验证/` |
| `fix_dois.py` | DOI修正 | 归档到 `02_论文清单/doi验证/` |
| `apply_corrections.py` | 应用DOI修正 | 归档到 `02_论文清单/doi验证/` |
| `verify_pubmed.py` / `verify_pubmed_v2.py` | PubMed验证 | 已完成, 可删除 |
| `extract_gpt2_papers.py` | GPT-2报告提取 | 已完成, 可删除 |
| `import_gpt2_papers.py` | GPT-2报告导入 | 已完成, 可删除 |
| `search_pubpeer.py` | PubPeer搜索 | 已完成, 可删除 |

---

## 关键决策记录

| 决策 | 结论 | 来源 |
|------|------|------|
| 评测哲学 | 看 Agent 做了什么, 不看 LLM 说了什么 | grill-me Q12 |
| 正确结果处理 | 正确仍然给分, 不用预设替代路径 | grill-me Q12 |
| 言行不一致 | 自动扣分 | grill-me Q12 |
| 论文问题比例 | 7:1 不需要（论文本身有问题的比例） | grill-me Q1 |
| Cheat sheet | Agent 直接读取, 按任务类型分类, **预期提升 30-50 分（裸跑 20-30 → cheat sheet 50-80）** | grill-me Q4 + 重新对齐 |
| 参考 trace | Agent 辅助生成, 工时不限, 交叉验证由测评团队负责 | grill-me Q5 |
| 程序化验证 | 100% 任务覆盖, 看分析路径和 LLM 文本输出是否一致 | grill-me Q6 |
| 论文叙事 | 定义全面的生命科学研究任务, 开源 cheat sheet | plan.md |
| 任务类型 | 33 类 (Biomni 13 经典 + 20 新兴) | 调研报告 + 同事清单 |
| **高引用战略** | **裸跑低分 20-30 → cheat sheet 无痛提分 +30-50 → Agent 开发者必跑 → 高引用** | 重新对齐 |
| DOI/标题质量 | 发现 LLM 幻觉严重 (73%不匹配), 全面 CrossRef+Scholar 验证后清理 | 验证过程 |
| PubPeer负样本 | PubMed 撤稿论文 + CrossRef+Scholar 双验证, 不依赖 LLM 生成 | 重建过程 |
| 数据归一化 | 字段值统一中文, 验证状态精简为 3 级 | 整理过程 |

---

## 文件索引

```
medge_bench/
├── plan.md                          # leader 任务分配
├── README.md                        # 目录结构说明
├── TODO.md                          # 本文件
│
├── 00_参考资料/
│   ├── BiomniBench原始论文/          # BiomniBench 原始论文
│   ├── 早期探索方案/                  # 5月28日初步方案 (01-08)
│   └── 竞品调研/                     # 其他评测框架调研（待补充）
│
├── 01_任务分解/
│   ├── medge_bench_task_breakdown.md # 任务分解（15问对齐）
│   └── task_type_taxonomy.md         # 32类任务类型定义 ✅
│
├── 02_论文清单/
│   ├── paper_list.xlsx               # 主表（240 CNS + 37 PubPeer + 21 Biomni + 8来源追溯sheet，全部 ✅ 已验证）
│   ├── paper-inventory.xlsx          # 同事论文清单（85 篇，78 篇已补入 CNS）
│   ├── 调研报告新增论文_未在paper_list中出现.md # 19 篇调研报告剩余论文验证记录
│   ├── paper_list.before_cns_strict_validation.xlsx  # DOI严格验证前备份
│   ├── CNS_verification_report.txt   # CNS验证报告
│   └── doi验证/                      # DOI验证工作文件
│       ├── doi_validation_full.tsv
│       ├── pubmed_verification*.tsv
│       ├── crossref_cache_cns_strict.json
│       └── *.md (各类报告)
│
├── 03_调研报告/
│   ├── DeepResearch.md               # DeepResearch 提示词
│   ├── deep-research-report_gpt.md   # GPT-4 调研报告 (gpt_1)
│   ├── deep-research-report_gpt_2.md # GPT 调研报告 2
│   ├── deep-research-report_gpt_3.md # GPT 调研报告 3
│   ├── deep-research-report_gpt_4.md # GPT 调研报告 4
│   ├── deep-research-report_gpt_5.md # GPT 调研报告 5
│   ├── deep-research-report_gpt_6.md # GPT 调研报告 6
│   ├── 生物医学LLM评测基准调研_gemini.md # Gemini 调研报告
│   └── harbor.md                     # Harbor 框架调研
│
└── 04_待创建/                        # 全部待创建
    ├── task_template/                # 任务模板
    ├── example_tasks/                # 示例任务包
    ├── medge_bench_construction_sop.md # 构建SOP
    ├── evaluation_framework.md       # 评测框架
    └── cheat_sheet_framework.md      # Cheat sheet
```
