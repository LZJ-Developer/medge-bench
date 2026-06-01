# BioAgent-Repro 嵌入电子表格数据

## 主要目标 (7AeZrD)

| 序号 | 目标 | 可量化指标 |
|------|------|-----------|
| O1 | 构建5个标准化科研复现任务数据包 | 5个完整Agent数据包，覆盖基因组学核心分析方法 |
| O2 | 实现至少3篇论文的端到端自动复现 | 关键图表数值与原文误差 < 5% |
| O3 | 完成主流大模型横向评测 | 覆盖GLM-4、GPT-4o、Claude 3.5至少3个模型 |
| O4 | 发布公开可访问的复现平台 | 在线演示系统，支持交互式运行 |

## Task-01 基本信息 (PqHRqf)

| 字段 | 内容 |
|------|------|
| 论文标题 | Benchmarking Mendelian randomization methods for causal inference using genome-wide association study summary statistics |
| 作者 | Hu, X., Cai, M., Xiao, J., Wan, X., Wang, Z., Zhao, H., & Yang, C. |
| 期刊 | The American Journal of Human Genetics |
| 年份 | 2024 |
| DOI | https://doi.org/10.1016/j.ajhg.2024.06.002 |
| 复现难度 | ⭐⭐⭐（中等） |
| Agent展示价值 | ⭐⭐⭐⭐⭐（极高，方法对比框架完整） |

## Task-02 基本信息 (XrlMgT)

| 字段 | 内容 |
|------|------|
| 论文标题 | LDpred2: better, faster, stronger |
| 作者 | Privé, F., Arbel, J., & Vilhjálmsson, B. J. |
| 期刊 | Bioinformatics |
| 年份 | 2021 |
| DOI | https://doi.org/10.1093/bioinformatics/btaa1029 |
| 复现难度 | ⭐⭐（较低，教程完善） |
| Agent展示价值 | ⭐⭐⭐⭐⭐（极高，是PRS领域标准工具） |

## Task-03 基本信息 (ETOerP)

| 字段 | 内容 |
|------|------|
| 论文标题 | Adjusting for genetic confounders in transcriptome-wide association studies improves discovery of risk genes of complex traits |
| 作者 | Zhao, S., Crouse, W., Qian, S., Luo, K., Stephens, M., & He, X. |
| 期刊 | Nature Genetics |
| 年份 | 2024 |
| DOI | https://doi.org/10.1038/s41588-023-01648-9 |
| 复现难度 | ⭐⭐⭐⭐（较高，需要eQTL数据） |
| Agent展示价值 | ⭐⭐⭐⭐⭐（Nature Genetics，展示方法论理解能力） |

## Task-04 基本信息 (S9p0uP)

| 字段 | 内容 |
|------|------|
| 论文标题 | Sharing GWAS summary statistics results in more citations |
| 作者 | Reales, G., & Wallace, C. |
| 期刊 | Communications Biology |
| 年份 | 2023 |
| DOI | https://doi.org/10.1038/s42003-023-04497-8 |
| 复现难度 | ⭐（最低，完全公开数据和代码） |
| Agent展示价值 | ⭐⭐⭐⭐（含元科学意义，适合首个Demo） |

## Task-05 基本信息 (Gp7y6p)

| 字段 | 内容 |
|------|------|
| 论文标题 | Global Biobank analyses provide lessons for developing polygenic risk scores across diverse cohorts |
| 作者 | Privé, F., et al. (Global Biobank Meta-analysis Initiative) |
| 期刊 | Cell Genomics |
| 年份 | 2022 |
| DOI | https://doi.org/10.1016/j.xgen.2022.100193 |
| 复现难度 | ⭐⭐⭐（中等） |
| Agent展示价值 | ⭐⭐⭐⭐（跨群体公平性，社会影响大） |

## 评分维度与权重 (pZL5Rp)

| 维度 | 权重 | 评分说明 |
|------|------|---------|
| 数值准确性 | 0.4 | 关键指标与原文的数值吻合程度 |
| 流程完整性 | 0.25 | 是否完成了所有指定分析步骤 |
| 错误处理能力 | 0.15 | 遇到环境/数据问题时的自主修复能力 |
| 报告质量 | 0.1 | 复现报告的结构化程度和可读性 |
| 代码规范性 | 0.1 | 生成代码的可读性和注释完整性 |

## 未能读取的 Sheet

- LAnva4 (参与评测的模型) - API 返回 `wrong startRange` 错误