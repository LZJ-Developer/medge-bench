# UKB-ScienceBench 嵌入电子表格数据

## Track 划分依据 (mpriVU)

| Track | 方法论范式 | UKB 文献占比（估计） |
|-------|-----------|---------------------|
| A | 观察性流行病学 | ~45% |
| B | 遗传关联分析（GWAS/PheWAS） | ~20% |
| C | Mendelian Randomization | ~15% |
| D | 预测建模与机器学习 | ~10% |
| E | 多基因风险评分（PRS） | ~5% |
| F | 纵向与重复测量分析 | ~3% |
| G | 多模态整合 | ~2% |

## 各 Track 对比总览 (Y01HbN)

| Track | MVP | 数据来源 | 核心工具 | 金标准类型 |
|-------|-----|---------|---------|-----------|
| A 观察性流行病学 | ✅ | 合成数据 | R: survival, Python: lifelines | HR/OR/β 数值 |
| B 遗传关联分析 | ✅ | 合成基因型数据 | plink2, regenie | β + SE，显著位点 |
| C MR 因果推断 | ✅ | 公开 summary stats | R: TwoSampleMR | IVW OR + 方向 |
| D 预测建模 | 后续 | 合成数据 | sklearn, xgboost | AUC / C-index |
| E PRS | 后续 | 公开 + 合成 | PRSice2, LDpred2 | ΔR² / ΔAUC |
| F 纵向分析 | 后续 | 合成纵向数据 | R: lme4, nlme | 固定效应系数 |
| G 多模态 | 后续 | 合成多模态数据 | 多工具 | 关联效应量 |

## 难度分级 (cD7sTb)

| 级别 | 描述 | 典型特征 |
|------|------|---------|
| L1 | 给定完整步骤，直接执行 | Methods 已说明所有细节，只需翻译为代码 |
| L2 | 需补充合理的默认决策 | Methods 未完全说明协变量，需基于领域知识补全 |
| L3 | 完整流水线复现 | 复现论文主表，需完整执行 Step 1-5 |
| L4 | 超出论文范围的探索 | 发现论文未报告的亚组异质性或额外分析 |

## 参考工作评估方式总结 (mZA51Z)

| 工作 | 核心评估方式 | LLM Judge | 主指标 |
|------|-------------|-----------|--------|
| BLADE (EMNLP 2024) | 集合匹配、AST 比较、分类匹配 | 不使用 | Variable F1、Model match |
| BixBench (2025) | submit_answer 数值对比；MCQ | 仅 open-answer | Accuracy |
| ScienceAgentBench (2024) | 代码执行 + 程序化成功标准 | 不使用 | Success Rate, CodeBERTScore |

## 里程碑交付物 (qPVheO)

| 里程碑 | 关键交付物 |
|--------|-----------|
| 1 基础设施 | Docker 镜像、合成数据生成脚本、评估脚本、Task Schema 文档 |
| 2 Track A | 15 个任务 JSON + 合成数据集 + 验证报告 |
| 3 Track B | 12 个任务 JSON + 合成基因型数据 + 验证报告 |
| 4 Track C | 12 个任务 JSON + summary stats 数据包 + 验证报告 |
| 5 MVP 发布 | 完整 benchmark 包 + Leaderboard + benchmark paper draft |
| 6-9 扩展 | 各 Track 任务包，与 MVP 格式完全兼容 |

## MVP 规模 (hb2MQR)

| 维度 | 目标 |
|------|------|
| Track 数 | 3（A + B + C） |
| 总任务数 | 39 个 |
| 难度分布 | L1:L2:L3:L4 = 10:45:35:10 |
| 数值类问题占比 | ≥ 70% |
| LLM Judge 题目占比 | ≤ 10% |
| 覆盖疾病领域 | 心血管、代谢、精神、肌骨、神经 |

## 完整版规模 (X5YNVH)

| 维度 | 目标 |
|------|------|
| Track 数 | 7 |
| 总任务数 | 100+ |
| 覆盖 UKB 文献比例 | ~95% 主流方法论 |

## 预期模型表现基线 (UQFqQF)

| 模型 | 预期 MVP Overall Score |
|------|------------------------|
| 当前 SOTA（GPT-4o / Claude Sonnet） | 25-40% |
| 专业微调模型 | 45-60% |
| 流行病学博士生（人类基线） | 70-85% |

## 公开数据来源 (n8Sn11)

| 数据 | 地址 | 适用 Track |
|------|------|-----------|
| OpenGWAS / IEU | https://gwas.mrcieu.ac.uk/ | C, E |
| Pan-UKBB summary stats | https://pan.ukbb.broadinstitute.org/ | C, E |
| Neale Lab UKBB GWAS | http://www.nealelab.is/uk-biobank | C, E |
| UKB Data Showcase（统计特征） | https://biobank.ndph.ox.ac.uk/showcase/ | 合成数据生成参考 |

## 未能读取的 Sheet

以下 sheet-id 因 API 返回 `wrong startRange` 错误未能读取（可能已被删除或 ID 变更）：

- fDrTf6 (参考工作评估方式)
- LcBmT2 (容忍度参考)
- PVld19 (UKB 常用 Field ID 速查)