# medge_bench 资料索引

基于 BiomniBench-DA 构建超集 medge_bench 的准备资料。

**目标**: 构建 200 例评测任务（175 正样本 + 25 负样本），覆盖 29 种任务类型，包含程序化验证层。

**负责人**: 刘梓杰  
**截止日期**: 2026-06-03（周三）交付 SOP + 论文清单

---

## 目录结构

```
medge_bench/
├── README.md              # 本文件
├── TODO.md                # 待办事项与进度追踪
├── plan.md                # leader 任务分配（张瑶/刘梓杰分工）
│
├── 00_参考资料/            # 历史文档与参考材料
│   ├── BiomniBench原始论文/  # BiomniBench-DA 论文 PDF 转换
│   ├── 早期探索方案/         # 5月28日的初步方案（01-08）
│   └── 竞品调研/            # 其他评测框架调研（待补充）
│
├── 01_任务分解/            # 任务规划与类型定义
│   ├── medge_bench_task_breakdown.md  # 刘梓杰任务分解（15问grill-me对齐）
│   └── task_type_taxonomy.md          # 29种任务类型体系定义
│
├── 02_论文清单/            # 论文筛选与验证
│   ├── paper_list.xlsx    # 主论文清单（215 CNS + 22 PubPeer）
│   ├── paper_list.before_doi_*.xlsx  # 验证前备份
│   └── doi验证/            # DOI/标题验证结果
│
├── 03_调研报告/            # 调研与竞品分析
│   ├── DeepResearch.md    # DeepResearch 提示词
│   ├── deep-research-report_gpt.md      # GPT-4 调研报告
│   ├── 生物医学LLM评测基准调研_gemini.md # Gemini 调研报告
│   └── harbor.md          # Harbor 沙箱框架调研
│
└── 04_待创建/              # 周三前需交付的文档（空目录）
    ├── task_template/     # 任务模板（instruction/rubric/trace）
    ├── example_tasks/     # 2-3个完整示例任务包
    └── (待创建)           # SOP/评测框架/cheat sheet
```

---

## 核心文档说明

### 01_任务分解/

| 文档 | 说明 | 状态 |
|------|------|------|
| `medge_bench_task_breakdown.md` | 刘梓杰的完整任务分解，包含阶段划分、交付物、风险缓解 | ✅ 完成 |
| `task_type_taxonomy.md` | 29种任务类型定义（17经典+12新兴），每类含：定义、典型问题、数据格式、工具、陷阱、代表性论文 | ✅ 完成 |

### 02_论文清单/

| 文档 | 说明 | 状态 |
|------|------|------|
| `paper_list.xlsx` | 主论文清单，215篇CNS正样本 + 22篇PubPeer负样本 + 21篇Biomni已用标记 | ⚠️ DOI/URL待验证 |
| `doi验证/*.tsv` | DOI/标题批量验证的中间结果 | ✅ 完成 |

**论文分布**:
- CNS正样本: 215篇（覆盖全部29种任务类型）
- PubPeer负样本: 22篇（5篇详细 + 17篇待搜索）
- Biomni已用: 21篇（黄色标记，避免数据重叠）

### 03_调研报告/

| 文档 | 说明 | 状态 |
|------|------|------|
| `DeepResearch.md` | 用于Google DeepResearch的提示词（辅助任务类型定义+论文筛选） | ✅ 完成 |
| `deep-research-report_gpt.md` | GPT-4生成的调研报告（任务类型体系+候选论文） | ✅ 完成 |
| `生物医学LLM评测基准调研_gemini.md` | Gemini生成的调研报告（29类任务+175+25论文候选） | ✅ 完成 |
| `harbor.md` | Harbor沙箱框架调研（运行时配置、评测链路角色） | ✅ 完成 |

### 00_参考资料/

| 目录 | 说明 |
|------|------|
| `BiomniBench原始论文/` | BiomniBench-DA论文（MinerU转换的Markdown，67KB） |
| `早期探索方案/` | 5月28日的8份初步方案（UKB-ScienceBench/BioAgent-Repro等），已被6月1日的新方案取代 |
| `竞品调研/` | 其他评测框架调研（待补充） |

---

## 关键决策记录

从 `medge_bench_task_breakdown.md` 的15问grill-me中提取：

| 决策点 | 结论 |
|--------|------|
| 评测哲学 | 看Agent做了什么，不看LLM说了什么（路径一致性） |
| 正确结果 | 正确仍然给分，不用预设替代路径 |
| 言行不一致 | 自动扣分（如声称做了但未执行） |
| 程序化验证 | 100%任务覆盖，检查分析路径与LLM输出一致性 |
| Cheat sheet | Agent直接读取，按任务类型分类，预期提升10分 |
| 参考trace | Agent辅助生成，工时不限，交叉验证由测评团队负责 |
| 论文问题比例 | 7:1不需要（论文本身有问题的比例） |
| 任务类型 | Biomni 17经典 + 12新兴 = 29类 |

---

## 周三前交付物（P0）

从 `TODO.md` 提取：

- [ ] `task_type_taxonomy.md` — 29类任务类型定义（**已完成**，在01_任务分解/）
- [ ] `medge_bench_construction_sop.md` — 构建SOP主文档
- [ ] `task_template/` — 任务模板（instruction/rubric/trace/cheat sheet）
- [ ] `example_tasks/` — 2-3个完整示例任务包
- [ ] `evaluation_framework.md` — 评测规则框架（程序化验证层设计）
- [ ] `cheat_sheet_framework.md` — Cheat sheet大纲
- [ ] DOI/URL批量验证 — paper_list.xlsx中的215+22篇

---

## 飞书文档

| 文档 | 链接 | 说明 |
|------|------|------|
| Medgebench评测方案对标BiomniBench-DA的潜在优势 | [VzXKdAIt3oMcY4xSmX1cvnv4ndg](https://medge-ai.feishu.cn/docx/VzXKdAIt3oMcY4xSmX1cvnv4ndg) | 工作汇报文档（5节完整版） |

---

## 历史文档层次关系（00_参考资料/早期探索方案/）

```
01 论文复现任务 (docx)
 └── 03 BioAgent-Repro (wiki, 子文档)

02 UKB-ScienceBench 设计文档 (wiki, 核心)
 ├── 04 UKB 方法论知识库建设方案 (wiki, 引用)
 ├── 05 UKB-ScienceBench SOP (wiki, 引用)
 └── 嵌入电子表格 (06/07/08)
```

**注意**: 这些早期方案（5月28日）已被6月1日的新方案取代，仅供参考。