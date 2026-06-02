# P0-C 问题论文决策报告

日期：2026-06-02 UTC  
执行状态：分析完成，待决策

---

## 3 篇问题论文详情

### 1. GLP-1 GWAS（CNS正样本集 第8行，序号7）

| 字段 | 值 |
|------|-----|
| 任务类型 | 药物反应建模（#22） |
| 论文标题 | A genome-wide association study of GLP-1 receptor agonist response |
| DOI | `10.1164/ajrccm-conference.2012.185.1_meetingabstracts.a2512` |
| 期刊 | Nature（标注）→ 实际指向 AJRCCM 会议摘要 |
| 年份 | 2026（推测） |
| 疾病领域 | Metabolic |
| 数据源 | 23andMe Research DB |
| 数据可用性 | Partial |
| 核心入选理由 | GLP-1受体激动剂反应GWAS |

**问题分析**：
1. ❌ DOI 修正后指向 AJRCCM 会议摘要，不是 Nature 论文
2. ❌ 23andMe 数据为私有数据，Agent 无法访问
3. ❌ 年份 2026 为推测值
4. ⚠️ 数据可用性标记为 Partial，不确定是否有公开数据

**决策建议**：❌ **移除**

**理由**：
- 数据不可获取（23andMe 私有），Agent 无法完成任务
- DOI 指向会议摘要，非正式论文
- 任务类型 #22（药物反应建模）可从其他公开数据的 GLP-1 研究中选取替代论文

**替代方案**：
- 搜索使用公开数据（如 UK Biobank、FinnGen）的 GLP-1 药物反应 GWAS
- 或选择其他药物反应建模论文（如 warfarin 剂量、statin 反应等）

---

### 2. Oncoscience 液态活检（CNS正样本集 第13行，序号12）

| 字段 | 值 |
|------|-----|
| 任务类型 | 液态活检（#25） |
| 论文标题 | Tumor-informed liquid biopsy detection of structural variants in high grade serous ovarian cancer |
| DOI | `10.18632/oncoscience.645` |
| 期刊 | Oncoscience |
| 年份 | 2026（推测） |
| 疾病领域 | Oncology |
| 数据源 | Patient cfDNA sequencing |
| 数据可用性 | Yes |
| 核心入选理由 | 循环SV拷贝定量 |

**问题分析**：
1. ❌ Oncoscience 影响因子 ~2.5，非 CNS 级别期刊（Cell/Nature/Science 及其子刊）
2. ❌ 年份 2026 为推测值
3. ✅ 数据可用性标记为 Yes
4. ✅ 任务类型 #25（液态活检）是新兴任务类型，需要保留

**决策建议**：❌ **移除，替换为 CNS 级液态活检论文**

**理由**：
- 不符合 CNS 正样本集的期刊标准
- 液态活检是重要任务类型，需保留但替换为高质量论文

**替代方案**：
- 从 Nature Medicine、Nature Biotechnology、Cancer Cell 等 CNS 子刊中选取液态活检论文
- 候选方向：
  * ctDNA 早期癌症检测（如 GRAIL、Galleri 研究）
  * 循环肿瘤 DNA 监测（如 TRACERx 研究）
  * 液体活检指导治疗决策

---

### 3. medRxiv 代谢表观互作（CNS正样本集 第14行，序号13）

| 字段 | 值 |
|------|-----|
| 任务类型 | 代谢表观互作（#27） |
| 论文标题 | Longitudinal analysis of the plasma metabolome in depression and anxiety |
| DOI | `10.1101/2026.01.14.26344096` |
| 期刊 | medRxiv（预印本） |
| 年份 | 2026（推测） |
| 疾病领域 | Metabolic |
| 数据源 | NESDA cohort (6-year) |
| 数据可用性 | Yes |
| 适合构建陷阱 | 是 |
| 核心入选理由 | 精神疾病纵向质谱波动图谱 |

**问题分析**：
1. ❌ medRxiv 为预印本服务器，未经同行评审
2. ❌ 年份 2026 为推测值
3. ✅ 数据可用性标记为 Yes（NESDA cohort）
4. ✅ 适合构建陷阱（标记为"是"）
5. ⚠️ 任务类型 #27（代谢表观互作）是新兴任务类型

**决策建议**：⚠️ **待查，可能保留或替换**

**理由**：
- 预印本质量不确定，需检查是否已发表于正式期刊
- NESDA cohort 数据可能公开可用
- 代谢表观互作是新兴任务类型，论文选择有限

**行动方案**：
1. **搜索该研究是否已发表**：在 PubMed、Google Scholar 搜索标题，查看是否已发表于正式期刊
2. **若已发表**：更新 DOI、期刊、年份信息，保留
3. **若未发表**：评估预印本质量（引用数、作者背景），决定是否保留或替换

**替代方案**（若需替换）：
- 从 Cell Metabolism、Nature Metabolism 等期刊选取代谢-表观遗传互作论文
- 候选方向：
  * 代谢物调控组蛋白修饰
  * 代谢重编程与 DNA 甲基化
  * 营养感应通路与表观遗传

---

## 决策汇总

| 论文 | 当前状态 | 建议决策 | 行动 |
|------|----------|----------|------|
| GLP-1 GWAS (CNS#8) | DOI 指向会议摘要，23andMe 私有数据 | ❌ 移除 | 替换为公开数据的药物反应 GWAS |
| Oncoscience (CNS#13) | 非 CNS 级期刊 | ❌ 移除 | 替换为 CNS 级液态活检论文 |
| medRxiv (CNS#14) | 预印本，未同行评审 | ⚠️ 待查 | 搜索是否已发表于正式期刊 |

---

## 对任务类型覆盖的影响

| 任务类型 | 编号 | 当前论文数 | 移除后 | 需补充 |
|----------|-----:|-----------:|-------:|-------:|
| 药物反应建模 | #22 | 7 | 6 | 1 |
| 液态活检 | #25 | 6 | 5 | 1 |
| 代谢表观互作 | #27 | 5 | 4-5 | 0-1 |

**总计**：移除 2-3 篇，需补充 2-3 篇 CNS 级论文

---

## 下一步行动

### 立即可做

1. **执行移除**：从 `paper_list.xlsx` 删除 CNS#8 和 CNS#13
2. **搜索替代论文**：
   - 1 篇药物反应建模（公开数据 GWAS）
   - 1 篇液态活检（CNS 级期刊）
3. **查询 medRxiv 论文**：确认是否已发表于正式期刊

### 搜索建议

**药物反应建模替代论文**：
- 关键词：`"pharmacogenomics" OR "drug response GWAS" OR "warfarin dosing" OR "statin response"`
- 期刊：Nature Genetics、Nature Medicine、AJHG
- 数据源：UK Biobank、FinnGen、eMERGE

**液态活检替代论文**：
- 关键词：`"liquid biopsy" OR "ctDNA" OR "circulating tumor DNA" OR "early cancer detection"`
- 期刊：Nature Medicine、Nature Biotechnology、Cancer Cell
- 数据源：TRACERx、GRAIL、DELFI

---

## 输出文件

| 文件 | 说明 |
|------|------|
| `p0c_problem_papers_report.md` | 本报告 |

---

## 总结

**P0-C 分析完成**：3 篇问题论文已分析，建议移除 2 篇（GLP-1、Oncoscience），1 篇待查（medRxiv）。

**影响**：需补充 2-3 篇 CNS 级论文以维持任务类型覆盖。

**建议优先级**：
1. 立即移除 GLP-1 和 Oncoscience 论文
2. 搜索替代论文（预计 1-2 小时）
3. 查询 medRxiv 论文发表状态（预计 10 分钟）
