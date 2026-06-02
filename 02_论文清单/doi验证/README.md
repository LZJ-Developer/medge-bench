# DOI 验证目录索引

> 最后更新: 2026-06-02  
> 负责人: 刘梓杰

---

## 快速导航

### 我应该看哪个文件？

| 你的目的 | 阅读文件 | 预计时间 |
|---------|---------|---------|
| 了解整体进展和结论 | [p0_validation_report.md](p0_validation_report.md) | 5 分钟 |
| 查看需要人工审查的 173 篇论文 | [doi_review_needed.md](doi_review_needed.md) | 按需查阅 |
| 了解 DOI 修正详情 | [p0a_correction_report.md](p0a_correction_report.md) | 3 分钟 |
| 了解 PubPeer URL 问题 | [p0b_pubpeer_report.md](p0b_pubpeer_report.md) | 3 分钟 |
| 了解 3 篇问题论文决策 | [p0c_problem_papers_report.md](p0c_problem_papers_report.md) | 3 分钟 |

---

## 文件清单（按用途分类）

### 阶段报告（必读）

| 文件 | 说明 | 状态 |
|------|------|------|
| **p0_validation_report.md** | P0 验证阶段完整报告：258 篇论文验证结果、问题论文标记、BiomniBench 交叉比对 | ✅ 完成 |
| **p0a_correction_report.md** | P0-A 修正第一阶段：60 条高置信度修正，通过率 9.7% → 32.9% | ✅ 完成 |
| **p0b_pubpeer_report.md** | P0-B PubPeer URL 分析：21 篇需要 URL，技术限制说明 | ✅ 完成 |
| **p0c_problem_papers_report.md** | P0-C 问题论文决策：3 篇论文去留建议 | ✅ 完成 |

### 待办清单（需人工处理）

| 文件 | 说明 | 状态 |
|------|------|------|
| **doi_review_needed.md** | 173 篇待审查论文清单（按相似度排序，相似度 < 0.7） | ⚠️ 待处理 |

### 验证数据（中间产物）

| 文件 | 说明 | 状态 |
|------|------|------|
| doi_validation_full.tsv | 第二轮完整验证记录（258 条，修正后） | ✅ 最新 |
| doi_validation_full_summary.md | 第二轮验证摘要（问题论文清单） | ✅ 最新 |
| doi_corrections.tsv | 233 条修正建议（新旧 DOI、相似度、action） | ✅ 已应用 60 条 |

### 历史数据（第一版验证，已归档）

> 已移动到 `archive/` 子目录

| 文件 | 说明 | 状态 |
|------|------|------|
| archive/doi_title_validation.tsv | 第一版验证记录（41 篇） | 🗑️ 已弃用 |
| archive/doi_title_validation_enhanced.tsv | 第一版增强验证（41 篇） | 🗑️ 已弃用 |
| archive/doi_title_validation_review.tsv | 第一版人工复核（41 篇） | 🗑️ 已弃用 |
| archive/doi_title_validation_summary.md | 第一版验证摘要 | 🗑️ 已弃用 |

---

## 验证流程回顾

```
第一阶段：验证（P0）
├─ validate_dois.py 批量验证 258 篇论文
├─ 结果：25 pass / 70 mismatch / 163 http_error
└─ 输出：p0_validation_report.md

第二阶段：修正（P0-A）
├─ fix_dois.py 使用 Crossref 标题反查搜索正确 DOI
├─ apply_corrections.py 应用 60 条高置信度修正（相似度 > 0.7）
├─ 结果：通过率 9.7% → 32.9%
└─ 输出：p0a_correction_report.md + doi_review_needed.md

第三阶段：分析（P0-B/C）
├─ PubPeer URL 问题分析（无法程序化构造）
├─ 3 篇问题论文去留决策
└─ 输出：p0b_pubpeer_report.md + p0c_problem_papers_report.md
```

---

## 下一步行动

### 立即可做（预计 1-2 小时）

1. **执行 P0-C 移除**：从 `paper_list.xlsx` 删除 GLP-1 GWAS (CNS#8) 和 Oncoscience (CNS#13)
2. **搜索 4 篇 PubPeer URL**：访问 pubpeer.com 搜索 Row 2-5 的论文
3. **查询 medRxiv 发表状态**：确认 CNS#14 是否已发表于正式期刊

### 批量构建阶段（分散在 2 周）

1. **审查 173 篇论文**：读取 `doi_review_needed.md`，确认或替换
2. **搜索 17 篇 PubPeer URL**：为每个问题类型选取真实问题论文
3. **补充 2-3 篇替代论文**：替换移除的问题论文

---

## 关键数据摘要

| 指标 | 数值 |
|------|-----:|
| 总论文数 | 258 |
| DOI 有效且匹配 | 85 (32.9%) |
| DOI 待审查 | 173 (67.1%) |
| PubPeer URL 有效 | 1 / 22 (4.5%) |
| 问题论文建议移除 | 2 篇 |
| BiomniBench 重叠 | 0 ✅ |

---

## 脚本清单

| 脚本 | 用途 | 运行状态 |
|------|------|----------|
| `validate_dois.py`（上级目录） | DOI 批量验证（Crossref 直查 + 标题相似度） | ✅ 已运行 2 次 |
| `fix_dois.py`（上级目录） | DOI 修正搜索（Crossref 标题反查） | ✅ 已运行 1 次 |
| `apply_corrections.py`（上级目录） | 应用高置信度修正到 xlsx | ✅ 已运行 1 次 |
| `search_pubpeer.py`（上级目录） | PubPeer 搜索指南 | ✅ 已运行 1 次 |

---

## 文件关系图

```
p0_validation_report.md (总报告)
├─ p0a_correction_report.md (DOI修正)
│  └─ doi_corrections.tsv (修正建议)
│     └─ doi_review_needed.md (173篇待审查)
├─ p0b_pubpeer_report.md (PubPeer URL)
└─ p0c_problem_papers_report.md (问题论文)

验证数据流:
doi_validation_full.tsv (最新验证记录)
└─ doi_validation_full_summary.md (最新验证摘要)

历史数据（已弃用）:
doi_title_validation*.tsv/.md (第一版验证，41篇)
```
