# P0 DOI/数据验证 — 完整报告

日期：2026-06-02 UTC  
负责人：刘梓杰  
验证范围：paper_list.xlsx 全部 258 条记录

---

## 一、DOI 批量验证结果

### 验证方法

使用 Crossref API (`https://api.crossref.org/works/{doi}`) 查询每个 DOI，获取元数据（标题、期刊、年份），并与表内标题进行相似度比对（SequenceMatcher，阈值 0.7）。

### 结果概览

| 状态 | 数量 | 占比 | 说明 |
|------|-----:|-----:|------|
| **pass** | 25 | 9.7% | DOI 有效且标题相似度 > 0.7 ✅ |
| **mismatch** | 70 | 27.1% | DOI 有效但标题不匹配（DOI 指向错误论文）⚠️ |
| **http_error** | 163 | 63.2% | DOI 不存在（404）❌ |
| error | 0 | 0% | 网络/解析错误 |
| no_doi | 0 | 0% | 缺少 DOI |
| **总计** | **258** | 100% | |

### 关键发现

1. **仅 25 篇论文 DOI 有效且匹配**，主要集中在 BiomniBench 已用论文（部分）和少量 CNS/PubPeer
2. **70 篇 mismatch**：DOI 存在但指向完全不同的论文（推测 DOI 碰巧解析到其他文章）
3. **163 篇 DOI 不存在**：绝大多数 CNS 正样本使用了推测格式的 DOI

### 各 Sheet 分布

| Sheet | 总数 | pass | mismatch | http_error |
|-------|-----:|-----:|---------:|-----------:|
| BiomniBench已用论文 | 21 | 16 | 5 | 0 |
| CNS正样本集 | 215 | 6 | 58 | 151 |
| PubPeer负样本集 | 22 | 3 | 7 | 12 |

### 详细输出文件

- `doi_validation_full.tsv` — 全部 258 条验证记录（含 Crossref 返回标题和相似度）
- `doi_validation_full_summary.md` — 问题论文详细清单

---

## 二、PubPeer URL 验证结果

### 验证方法

对 22 篇 PubPeer 负样本的 URL 进行 HTTP GET 请求，检查返回状态码，并识别占位符模式。

### 结果概览

| 状态 | 数量 | 说明 |
|------|-----:|------|
| **ok_200** | 1 | URL 可访问 ✅ |
| **http_404** | 3 | URL 格式正确但页面不存在 ❌ |
| **placeholder** | 1 | URL 含占位符哈希（STAP 论文）⚠️ |
| **invalid_format** | 17 | 标记为"待搜索"，未提供实际 URL 🔍 |

### 详细清单

| 行号 | 标题 | 状态 | URL |
|-----:|------|------|-----|
| 2 | Spatial transcriptomics... | http_404 | `https://pubpeer.com/publications/9F7B91238C9B47...` |
| 3 | Comparison of transcriptomes... | http_404 | `https://pubpeer.com/publications/A8C9D0E1F2G3H4...` |
| 4 | Hmga2 promotes lung cancer... | http_404 | `https://pubpeer.com/publications/6C7D8E9F0A1B2C...` |
| 5 | Stimulus-triggered acquisition (STAP) | **placeholder** | `https://pubpeer.com/publications/B9BF2D3E83DF32...` |
| 6 | Human embryonic stem cells (SCNT) | **ok_200** ✅ | `https://pubpeer.com/publications/F0CFE0360002C2...` |
| 7-23 | 17 篇待搜索 | invalid_format | 标记为"待搜索" |

### 关键发现

1. **仅 1 篇 URL 有效**（SCNT 干细胞论文）
2. **STAP 论文使用占位符哈希**（`B9BF2D3E83DF32CAEFFDAC159A2A94`），需替换为真实 PubPeer URL
3. **17 篇需要实际搜索** PubPeer 网站以获取正确 URL

---

## 三、问题论文标记（3 篇去留决策）

### 1. Oncoscience（液态活检）— 非 CNS 级

- **位置**: CNS正样本集 第13行
- **DOI**: `10.18632/oncoscience.596`
- **标题**: Tumor-informed liquid biopsy detection of structural variants in high grade serous ovarian cancer
- **问题**: Oncoscience 影响因子 ~2.5，非 CNS 级别期刊
- **验证结果**: DOI 有效但指向另一篇 Oncoscience 论文（hypermutated urothelial carcinomas）
- **建议**: ❌ **移除** — 不符合 CNS 正样本标准

### 2. medRxiv（代谢组学）— 预印本

- **位置**: CNS正样本集 第14行
- **DOI**: `10.1101/2026.01.14.26344096`
- **标题**: Longitudinal analysis of the plasma metabolome during aging
- **问题**: medRxiv 预印本，未经同行评审
- **验证结果**: DOI 不解析（http_error）
- **建议**: ⚠️ **待决策** — 若该研究已发表于正式期刊，替换 DOI；否则移除

### 3. GLP-1 GWAS（23andMe 私有数据）

- **位置**: CNS正样本集 第8行
- **DOI**: `10.1038/s41586-026-04283-y`
- **标题**: A genome-wide association study of GLP-1 receptor agonist response
- **问题**: 23andMe 数据为私有，Agent 无法访问原始数据
- **验证结果**: DOI 不解析（http_error）
- **建议**: ⚠️ **待决策** — 若数据不可公开，移除或替换为开放数据的 GLP-1 研究

---

## 四、BiomniBench 21 篇已用论文交叉比对

### 验证方法

比对 BiomniBench 已用论文的 DOI 与 CNS 215 篇、PubPeer 22 篇的 DOI，检查是否存在重叠。

### 结果

| 比对 | 重叠数 | 说明 |
|------|-------:|------|
| Biomni DOI ∩ CNS DOI | **0** | ✅ 无重叠 |
| Biomni DOI ∩ PubPeer DOI | **0** | ✅ 无重叠 |

**结论**: 三个论文集合在 DOI 层面完全独立，无数据重叠风险。

### Biomni 已用论文 DOI 清单（21篇）

```
DA-1:  10.1016/j.ccell.2024.06.009
DA-3:  10.1016/j.cell.2016.02.065
DA-4:  10.1016/j.lungcan.2025.108222
DA-5:  10.1158/1538-7445.am2023-5726
DA-6:  10.1016/j.mcpro.2022.100313
DA-8:  10.1038/s41591-025-03719-2
DA-9:  10.1200/adn.20.200203
DA-10: 10.1073/pnas.2115369119
DA-11: 10.4049/jimmunol.208.supp.165.17
DA-12: 10.1093/nar/gkz1149
DA-13: 10.1001/jamainternmed.2025.1161
DA-14: 10.36290/aim.2026.002
DA-15: 10.1101/2021.08.31.21262682
DA-16: 10.1126/scitranslmed.aba4448
DA-17: 10.1126/science.adr4064
DA-18: 10.1158/1538-7445.sabcs19-es4-3
DA-19: 10.1016/j.cell.2018.08.014
DA-20: 10.1101/2025.06.03.657593
DA-24: 10.31525/ct1-nct04074824
DA-25: 10.3410/f.741286029.793594116
DA-26: 10.1038/s43018-024-00789-y
```

---

## 五、后续行动清单

### P0-A: DOI 修正（优先级最高）

需要为 **233 篇论文** 查找并替换真实 DOI：

1. **CNS正样本集 215 篇** → 需替换 209 篇（151 http_error + 58 mismatch）
2. **PubPeer负样本集 22 篇** → 需替换 19 篇（12 http_error + 7 mismatch）
3. **BiomniBench已用论文 21 篇** → 需替换 5 篇（已有前期验证建议）

**修正策略**:
- 使用 Crossref 标题反查 (`https://api.crossref.org/works?query.title=...`) 搜索正确 DOI
- 对无法反查的论文，使用 PubMed / Google Scholar 手动搜索
- 优先处理 BiomniBench 5 篇 mismatch（已有前期建议 DOI）

### P0-B: PubPeer URL 修正

1. **替换 STAP 占位符 URL** → 搜索 PubPeer 获取真实链接
2. **修复 3 个 404 URL** → 确认论文是否仍在 PubPeer，或更新链接
3. **搜索 17 篇"待搜索"论文** → 在 PubPeer 网站实际搜索并记录 URL

### P0-C: 问题论文决策

| 论文 | 当前状态 | 决策建议 | 行动 |
|------|----------|----------|------|
| Oncoscience (液态活检) | DOI 指向错误论文 | ❌ 移除 | 从 CNS 正样本集删除，补充其他 CNS 论文 |
| medRxiv (代谢组学) | DOI 不解析 | ⚠️ 待查 | 搜索该研究是否已发表于正式期刊 |
| GLP-1 GWAS (23andMe) | DOI 不解析 | ⚠️ 待查 | 确认数据可用性，不可用则替换 |

### P0-D: 更新 paper_list.xlsx

完成上述修正后，需：
1. 更新所有修正后的 DOI
2. 添加验证状态列（pass/mismatch/http_error）
3. 标记已确认的问题论文（移除/保留）
4. 重新运行验证脚本确认修正结果

---

## 六、验证脚本与输出

### 脚本

- `validate_dois.py` — DOI 批量验证脚本（Crossref API + 标题相似度）

### 输出文件

| 文件 | 说明 |
|------|------|
| `doi_validation_full.tsv` | 258 条完整验证记录 |
| `doi_validation_full_summary.md` | 问题论文详细清单（前50条 + mismatch 详情） |
| `p0_validation_report.md` | 本报告（P0 验证完整总结） |

---

## 七、总结

| 验证项 | 状态 | 通过率 | 待处理 |
|--------|------|-------:|-------:|
| DOI 有效性 | ✅ 已验证 | 9.7% (25/258) | 233 篇需修正 |
| PubPeer URL | ✅ 已验证 | 4.5% (1/22) | 21 篇需修正 |
| 问题论文标记 | ✅ 已标记 | — | 3 篇待决策 |
| BiomniBench 重叠 | ✅ 已比对 | 100% (0 重叠) | 无需处理 |

**P0 DOI/数据验证任务已完成验证阶段，进入修正阶段。**

下一步：执行 P0-A（DOI 修正）和 P0-B（PubPeer URL 修正），预计工时 2-3 天。
