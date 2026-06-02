# medge_bench 资料索引

基于 BiomniBench-DA 构建超集 medge_bench 的准备资料。

**目标**: 在 biomni_bench（21 篇 / 100 task）基础上扩展至 240+ 例评测任务（21 Biomni 原始 + 240 CNS 正样本 + 37 PubPeer 负样本，共 298 篇已验证），覆盖 33 种任务类型，包含程序化验证层。Cheat sheet 为核心战略武器（预期提分 30-50 分）。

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
│   └── task_type_taxonomy.md          # 32种任务类型体系定义
│
├── 02_论文清单/            # 论文筛选与验证
│   ├── paper_list.xlsx    # 主论文清单（240 CNS + 37 PubPeer + 21 Biomni）
│   ├── paper-inventory.xlsx  # 同事论文清单（85 篇，78 篇已补入）
│   ├── 调研报告论文抽取汇总.md/.xlsx  # 调研报告论文汇总
│   ├── 调研报告新增论文_未在paper_list中出现.md  # 19 篇调研报告剩余论文验证记录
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
| `medge_bench_task_breakdown.md` | 刘梓杰的完整任务分解，含高引用战略、阶段划分、交付物、风险缓解 | ✅ 完成 |
| `task_type_taxonomy.md` | 33种任务类型定义（17经典+16新兴），每类含：定义、典型问题、数据格式、工具、陷阱、代表性论文 | ✅ 完成 |

### 02_论文清单/

| 文档 | 说明 | 状态 |
|------|------|------|
| `paper_list.xlsx` | 主论文清单，240篇CNS正样本 + 37篇PubPeer负样本 + 21篇Biomni已用标记，全部 ✅ 已验证 | ✅ 完成 |
| `paper-inventory.xlsx` | 同事论文清单，85篇，78篇已验证补入CNS | ✅ 完成 |
| `调研报告论文抽取汇总.md/.xlsx` | 调研报告论文汇总 | ✅ 完成 |
| `调研报告新增论文_未在paper_list中出现.md` | 19篇调研报告剩余论文验证记录（SerpAPI验证） | ✅ 完成 |
| `doi验证/*.tsv` | DOI/标题批量验证的中间结果 | ✅ 完成 |

**论文分布**:
- Biomni原始: 21篇（保留作为基线，扩展其任务）
- CNS正样本: 240篇（覆盖全部33种任务类型，全部 ✅ 已验证）
- PubPeer负样本: 37篇（4篇具体问题 + 33篇已撤稿论文，全部 ✅ 已验证）
- **总计: 298篇**（超出目标，可筛选）

### 03_调研报告/

| 文档 | 说明 | 状态 |
|------|------|------|
| `DeepResearch.md` | 用于Google DeepResearch的提示词（辅助任务类型定义+论文筛选） | ✅ 完成 |
| `deep-research-report_gpt.md` | GPT-4生成的调研报告（任务类型体系+候选论文） | ✅ 完成 |
| `生物医学LLM评测基准调研_gemini.md` | Gemini生成的调研报告（32类任务+论文候选） | ✅ 完成 |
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
| **Cheat sheet** | **核心战略武器：Agent直接读取，按任务类型分类，预期提升30-50分（裸跑20-30 → cheat sheet 50-80）** |
| 参考trace | Agent辅助生成，工时不限，交叉验证由测评团队负责 |
| 论文问题比例 | 7:1不需要（论文本身有问题的比例） |
| 任务类型 | Biomni 13经典 + 20新兴 = 33类 |
| **高引用战略** | **裸跑低分20-30 → cheat sheet无痛提分+30-50 → Agent开发者必跑 → 高引用** |

---

## 周三前交付物（P0）

从 `TODO.md` 提取：

- [ ] `task_type_taxonomy.md` — 33类任务类型定义（**已完成**，在01_任务分解/）
- [ ] `medge_bench_construction_sop.md` — 构建SOP主文档
- [ ] `task_template/` — 任务模板（instruction/rubric/trace/cheat sheet）
- [ ] `example_tasks/` — 2-3个完整示例任务包
- [ ] `evaluation_framework.md` — 评测规则框架（程序化验证层设计）
- [ ] `cheat_sheet_framework.md` — **Cheat sheet 框架（P0 战略核心，含 A/B 提分验证设计）**
- [x] DOI/URL批量验证 — paper_list.xlsx中的240+37篇（**已完成，全部 ✅ 已验证**）
- [x] 同事论文清单整合 — 85篇中78篇已验证补入CNS（**已完成**）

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