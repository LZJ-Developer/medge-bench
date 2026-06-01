# DOI-标题一致性校验报告

日期：2026-06-01 UTC

输入文件：`medge_bench/paper_list.xlsx`

校验方法：
- 用 Crossref DOI 直查获取 DOI 元数据标题。
- 对直查失败、标题低相似度或疑似错配的记录，用 Crossref 标题反查候选 DOI。
- 对关键疑似错配项，补充 PubMed/PMC、Nature、DOAJ、NIST、ScienceDirect 等公开页面人工核验。

输出文件：
- `medge_bench/doi_title_validation.tsv`：Crossref DOI 直查原始结果。
- `medge_bench/doi_title_validation_enhanced.tsv`：增加标题反查候选 DOI。
- `medge_bench/doi_title_validation_review.tsv`：人工复核后的最终建议。
- `medge_bench/paper_list.xlsx`：新增 `DOI标题校验` sheet；未改动原始 DOI 列。

## 结果概览

共校验 41 条带 DOI 的论文记录。

| 结论 | 数量 | 说明 |
|---|---:|---|
| 通过 / 可接受 | 21 | DOI 与标题一致，或标题为短称/略写但 DOI 可确认正确 |
| 需修正 DOI / DOI+标题 | 15 | 当前 DOI 指向无关论文、摘要、erratum、推荐记录，或 DOI 字符错误 |
| 需人工确认目标论文 | 5 | 当前 DOI 不解析或指向无关论文；表内标题也不像正式论文题名，不能直接替换 |

## 高置信修正建议

| Sheet | 行 | 当前 DOI | 建议 DOI | 备注 |
|---|---:|---|---|---|
| BiomniBench已用论文 | 4 | `10.1016/j.lungcan.2025.108222` | `10.1016/j.cell.2025.03.018` | 当前 DOI 指向 Lung Cancer 记录，标题无关 |
| BiomniBench已用论文 | 8 | `10.1200/adn.20.200203` | `10.1038/s41591-022-01829-9` | 当前 DOI 指向 NSCLC 记录；建议 DOI 对应 PRINCE trial |
| BiomniBench已用论文 | 10 | `10.4049/jimmunol.208.supp.165.17` | `10.1126/science.abi9591` | 当前 DOI 是 Journal of Immunology 摘要；建议 DOI 为 Science 正文 |
| BiomniBench已用论文 | 12 | `10.1001/jamainternmed.2025.1161` | `10.1038/s41591-025-04023-9` | 当前 DOI 指向 JAMA Internal Medicine 记录 |
| BiomniBench已用论文 | 13 | `10.36290/aim.2026.002` | `10.1038/s41591-025-03956-5` | 当前 DOI 期刊不匹配 Nature Medicine |
| BiomniBench已用论文 | 16 | `10.1126/science.adr4064` | `10.1126/science.abf1970` | 当前 DOI 是 erratum，不是正文 |
| BiomniBench已用论文 | 17 | `10.1158/1538-7445.sabcs19-es4-3` | `10.1016/j.ccell.2018.08.008` | 当前 DOI 是会议摘要；建议 DOI 为 Cancer Cell 正文 |
| BiomniBench已用论文 | 20 | `10.31525/ct1-nct04074824` | `10.1016/j.xgen.2024.100668` | 当前 DOI 指向临床/Case Medical Research 类记录 |
| BiomniBench已用论文 | 21 | `10.3410/f.741286029.793594116` | `10.1038/s41467-021-26840-5` | 当前 DOI 是 Faculty Opinions 推荐记录 |
| CNS正样本 | 5 | `10.1038/s41592-020-01050-y` | `10.1038/s41592-020-01050-x` | DOI 尾字符错误；正式标题为 totalVI 论文 |
| CNS正样本 | 11 | `10.1038/s43587-023-00557-y` | `10.1038/s43587-023-00557-0` | DOI 尾字符错误；表内标题为概括性描述 |
| CNS正样本 | 13 | `10.18632/oncoscience.596` | `10.18632/oncoscience.645` | 当前 DOI 指向另一篇 Oncoscience 论文 |
| CNS正样本 | 15 | `10.1016/j.celrep.2025.101234` | `10.1016/j.xgen.2025.101104` | 当前 DOI 不解析；正式记录为 Cell Genomics |
| PubPeer负样本 | 2 | `10.1038/s41586-024-07172-5` | `10.1038/s41586-023-07011-6` | 当前 DOI 不解析；标题反查返回 Nature 论文 |
| PubPeer负样本 | 4 | `10.1038/nature13585` | `10.1038/nature12785` | 当前 DOI 指向无关 Nature 论文 |

## 需人工确认目标论文

| Sheet | 行 | 当前 DOI | 候选 DOI | 说明 |
|---|---:|---|---|---|
| CNS正样本 | 4 | `10.1016/j.cell.2024.10.012` |  | 当前 DOI 指向 Cell 无关论文；表内标题未找到高置信正式 DOI |
| CNS正样本 | 8 | `10.1038/s41586-026-04283-y` | `10.1038/s41586-026-10330-z` | 若目标是 2026 Nature GLP1 药物反应 GWAS，正式题名应改为 `Genetic predictors of GLP1 receptor agonist weight loss and side effects` |
| CNS正样本 | 9 | `10.1038/s41591-025-03482-w` | `10.1038/s41591-025-03645-3` | 候选为 Nature Medicine GLP1-RA 体重变化研究；表内标题不是正式题名 |
| CNS正样本 | 10 | `10.1038/s41586-026-04982-x` | `10.1038/s41586-026-10542-3` | 候选为 Nature 正式论文；表内标题像新闻标题 |
| CNS正样本 | 14 | `10.1101/2026.01.14.26344096` |  | 当前 medRxiv DOI 未解析，标题搜索未找到高置信记录 |

## 主要核验来源

- Crossref API: https://api.crossref.org/works
- Nature Medicine PRINCE trial: https://pmc.ncbi.nlm.nih.gov/articles/PMC9205784/
- Nature / HMGA2: https://www.nature.com/articles/nature12785
- PubMed / Science lupus paper: https://pubmed.ncbi.nlm.nih.gov/35389781/
- PubMed / KIR+CD8+ Science paper: https://pubmed.ncbi.nlm.nih.gov/35258337/
- DOAJ / neonatal metabolites: https://doaj.org/article/65f91462a55142efacffd88d41831ce2
- Nature / Universal transcriptomic hallmarks: https://www.nature.com/articles/s41586-026-10542-3
- PubMed / GLP1 predictors: https://pubmed.ncbi.nlm.nih.gov/41951734/
- NIST / HG002 Cell Genomics paper: https://www.nist.gov/publications/characterization-subclonal-variants-hg002-genome-bottle-reference-material-resource
