# 调研报告新增论文：未在 paper_list.xlsx 中出现

- 来源汇总表：`medge_bench/02_论文清单/调研报告论文抽取汇总.xlsx`
- Excel：`medge_bench/02_论文清单/调研报告新增论文_未在paper_list中出现.xlsx`
- 数量：19
- **SerpAPI 验证日期**：2026-06-02

## 验证结果汇总

| 状态 | 数量 | 说明 |
|------|------|------|
| ✅ 已补入 CNS | 2 | #7, #9 真实论文，DOI 已修正 |
| ✅ 已补入 PubPeer | 1 | #6 STAP 撤稿论文 |
| ⚠️ 已在 CNS（重复） | 1 | #15 scFoundation |
| ❌ LLM 虚构 | 15 | CrossRef 404 + SerpAPI 无结果 |

## 详细列表

| # | DOI | 标题 | 来源 | CrossRef | SerpAPI | 处理 |
|---:|---|---|---|---|---|---|
| 1 | `10.1016/j.cell.2016.11.039` | Dissecting Immune Circuits by Linking CRISPR-Pooled Screens with Single-Cell RNA-Seq | gpt | ✅ Cell 2016 | — | 已在 gpt_1 来源表中，CNS 中已存在 |
| 2 | `10.1016/j.foodchem.2025.128540` | Cui et al. (Food Chemistry 2025) | gemini | ❌ 404 | ❌ 无匹配 | LLM 虚构 |
| 3 | `10.1016/j.lungcan.2024.107567` | Felip et al. (Lung Cancer 2024) | gemini | ⚠️ DOI 指向无关论文 | ❌ 无 Felip 匹配 | LLM 虚构 DOI |
| 4 | `10.1016/j.semcancer.2025.03.002` | Tomuleasa et al. (Seminars in Cancer Biology 2025) | gemini | ✅ 但标题为肠道微生物组 | — | 非 CNS 期刊，不补入 |
| 5 | `10.1038/nature-pathology-2025` | Beatson-AI Consortium (Nature 2025) | gemini | ❌ 404（非法 DOI 格式） | ❌ 无结果 | LLM 虚构 |
| 6 | `10.1038/nature12968` | Stimulus-triggered acquisition of pluripotency (STAP) | gemini | ✅ **RETRACTED** | ✅ 确认为撤稿论文 | **已补入 PubPeer 负样本集** |
| 7 | `10.1038/nature12785` | HMGA2 functions as a competing endogenous RNA to promote lung cancer progression | gemini | ✅ Nature 2014 (原 DOI `nature13585` 错误) | ✅ sim=1.0 | **已补入 CNS (row 161)** |
| 8 | `10.1038/s41587-024-02119-2` | Yan et al. (Nature Biotechnology 2024) | gemini | ❌ 404 | ❌ 无 Yan+空间 匹配 | LLM 虚构 |
| 9 | `10.1038/s41587-023-01767-y` | Dictionary learning for integrative, multimodal and scalable single-cell analysis (Seurat v5) | gemini | ✅ Nature Biotechnology 2024 | ✅ sim=1.0 | **已补入 CNS (row 162)** |
| 10 | `10.1038/s41587-025-01923-4` | Ohue et al. (Nature Biotechnology 2025) | gemini | ❌ 404 | ❌ Ohue 做蛋白非空间 | LLM 虚构 |
| 11 | `10.1038/s41588-025-02080-x` | Vannan et al. (Nat Genet 2025) | gpt_5 | ✅ 空间转录组肺癌 | — | 已在 gpt_5 来源表中 |
| 12 | `10.1038/s41588-025-02400-1` | Orenbuch et al. (Nat Genet 2025) | gpt_5 | ✅ 蛋白质组疾病遗传学 | — | 已在 gpt_5 来源表中 |
| 13 | `10.1038/s41591-025-03120-x` | Hillman et al. (Nature Medicine 2025) | gemini | ❌ 404 | ❌ Hillman 做肠道非 NatMed | LLM 虚构 |
| 14 | `10.1038/s41592-024-02175-x` | Jin et al. (Nature Methods 2024) | gemini | ❌ 404 | ❌ Jin 的论文是 NatComm 2025 | LLM 虚构 |
| 15 | `10.1038/s41592-024-02204-7` | Hao et al. (Nature Methods 2024) | gemini | ❌ 404 | ✅ 找到 scFoundation (不同 DOI) | ⚠️ **已在 CNS 中（重复）** |
| 16 | `10.1038/s43587-026-01066-6` | Kuo et al. (Nat Aging 2026) | gpt_5 | ✅ 但标题为表观时钟预测生存（非 Kuo 原论文） | — | DOI 指向无关论文，已在 gpt_5 来源表 |
| 17 | `10.1128/spectrum.04157-24` | Al-Mulla et al. (Microbiology Spectrum 2025) | gemini | ❌ 404 | ❌ 无匹配 | LLM 虚构 |
| 18 | `10.1158/2159-8290.CD-25-1034` | Theodoris et al. (Cancer Discovery 2026) | gemini | ❌ 404 | ❌ 无匹配 | LLM 虚构 |
| 19 | `10.7554/eLife.97870` | Marin et al. (eLife 2024) | gemini | ✅ 但标题为结核分枝杆菌泛基因组 | ❌ 无 Marin 匹配 | DOI 指向无关论文，LLM 虚构 |
