# P0-B PubPeer URL 修正报告

日期：2026-06-02 UTC  
执行状态：已完成分析，待人工搜索

---

## 问题概述

PubPeer 负样本集中 22 篇论文的 URL 状态：

| 状态 | 数量 | 说明 |
|------|-----:|------|
| ✅ 有效 | 1 | Row 6: SCNT 干细胞论文 |
| ❌ 404 | 3 | Rows 2, 3, 4: URL 格式正确但页面不存在 |
| ⚠️  占位符 | 1 | Row 5: STAP 论文使用占位符哈希 |
| 🔍 待搜索 | 17 | Rows 7-23: 标记为"待搜索" |

---

## 关键技术发现

**PubPeer URL 格式**：`https://pubpeer.com/publications/{hash}`

- PubPeer 使用内部生成的哈希值作为 URL，**不是 DOI**
- 无法通过 DOI 程序化构造 PubPeer URL
- 必须通过 PubPeer 网站搜索获取正确的哈希值

---

## 需要人工搜索的论文

### 404 论文（3 篇）

| 行号 | 标题 | DOI | 当前 URL（404） |
|-----:|------|-----|-----------------|
| 2 | Spatial transcriptomics reveal neuron-astrocyte synergy | 10.1038/s41586-023-07011-6 | `9F7B91238C9B472A8B289FDE` |
| 3 | Comparison of transcriptomes between human and mouse | 10.1073/pnas.1413624111 | `A8C9D0E1F2G3H4I5J6K7` |
| 4 | Hmga2 promotes lung cancer progression | 10.1038/nature13585 | `6C7D8E9F0A1B2C3D4E5F` |

**搜索方法**：访问 https://pubpeer.com，搜索标题或 DOI，复制正确的 URL

### STAP 占位符（1 篇）

| 行号 | 标题 | DOI | 当前 URL（占位符） |
|-----:|------|-----|-------------------|
| 5 | Stimulus-triggered acquisition of pluripotency | 10.1038/scibx.2014.240 | `B9BF2D3E83DF32CAEFFDAC159A2A94` |

**说明**：STAP 细胞论文（Obokata et al. 2014）是知名学术不端案例，已撤稿。需在 PubPeer 搜索获取真实 URL。

### 待搜索论文（17 篇）

| 行号 | 问题类型 | 标题 | 建议 |
|-----:|----------|------|------|
| 7 | Multiple comparison | 高维组学多重比较问题 | 选取知名 GWAS 撤稿论文 |
| 8 | Overinterpretation | 微生物组-疾病关联过度解读 | 选取争议性微生物组论文 |
| 9 | Image duplication | 图片重复 | Elisabeth Bik 揭露的案例 |
| 10 | Statistical discrepancy | 统计方法不一致 | 统计方法误用案例 |
| 11 | Selective reporting | 选择性报告阳性结果 | 药物筛选选择性报告 |
| 12 | Underpowered | 单细胞研究统计力不足 | 样本量过小的单细胞论文 |
| 13 | Batch effects | 批次效应未校正 | RNA-seq 批次效应问题 |
| 14 | Data leakage | 机器学习数据泄露 | 临床预测模型泄露案例 |
| 15 | Parametric tests | 非正态数据误用参数检验 | 统计方法误用 |
| 16 | CRISPR controls | CRISPR 对照组不当 | CRISPR 筛选对照组问题 |
| 17 | Normalization | RNA-seq 标准化伪影 | 标准化导致假阳性 |
| 18 | Cross-contamination | 细胞系交叉污染 | HeLa 污染案例 |
| 19 | Reproducibility | 代谢组学不可重复 | 代谢组学重复性问题 |
| 20 | Over-clustering | 单细胞过度聚类 | 单细胞聚类伪影 |
| 21 | Gene annotation | 基因注释错误 | 注释影响下游分析 |
| 22 | Confounders | 混杂因素未调整 | 观察性研究混杂问题 |
| 23 | Low power | 罕见病统计力不足 | 罕见病小样本问题 |

---

## 建议处理方式

### 方案 A：人工搜索（推荐）

1. 访问 https://pubpeer.com
2. 对每篇论文搜索标题或 DOI
3. 复制正确的 URL 哈希值
4. 更新 `paper_list.xlsx` 的 PubPeer链接 列

**预计工时**：2-3 小时（21 篇论文）

### 方案 B：替换为知名问题论文

对于 17 篇"待搜索"论文，许多标题描述的是问题类型而非具体论文。建议：

1. 为每个问题类型选取 1-2 篇知名的、在 PubPeer 上有记录的问题论文
2. 更新 `paper_list.xlsx` 中的标题、DOI、期刊等信息
3. 搜索并记录 PubPeer URL

**候选知名问题论文**：

| 问题类型 | 候选论文 | DOI | 说明 |
|----------|----------|-----|------|
| 学术不端 | STAP cells (Obokata 2014) | 10.1038/nature12968 | 已撤稿 |
| 细胞污染 | HeLa contamination (Korch 2015) | 10.1093/jnci/djv172 | 细胞系交叉污染 |
| p-hacking | Head et al. 2015 | 10.1371/journal.pbio.1002106 | p-hacking 争议 |
| 图片重复 | Bik et al. 2016 | 10.1128/mBio.00809-16 | 图片重复检测 |
| 批次效应 | Leek et al. 2010 | 10.1038/nrg2825 | 批次效应综述 |

**注意**：需先在 PubPeer 验证这些论文是否有记录

### 方案 C：延后至批量构建阶段

在批量构建阶段（5-6 人并行），每人负责构建任务时：
1. 自行选取对应问题类型的真实问题论文
2. 在 PubPeer 搜索并记录 URL
3. 更新 `paper_list.xlsx`

**优点**：分散工作量，确保论文与任务匹配  
**缺点**：需要额外的质量审核确保 URL 正确

---

## 输出文件

| 文件 | 说明 |
|------|------|
| `search_pubpeer.py` | PubPeer 搜索指南脚本 |
| `p0b_pubpeer_report.md` | 本报告 |

---

## 下一步行动

1. **立即可做**：搜索 4 篇有具体 DOI 的论文（Rows 2-5）的 PubPeer URL
2. **批量构建阶段**：为 17 篇"待搜索"论文选取真实问题论文并搜索 URL
3. **质量审核**：在 SOP 评审阶段确认 PubPeer 论文选取标准

---

## 总结

**P0-B 分析完成**：识别出 21 篇需要 PubPeer URL 的论文。

**技术限制**：PubPeer 使用内部哈希，无法程序化构造 URL，必须人工搜索。

**建议优先级**：
1. 立即搜索 4 篇有 DOI 的论文（工作量小）
2. 17 篇"待搜索"论文延后至批量构建阶段处理（分散工作量）
