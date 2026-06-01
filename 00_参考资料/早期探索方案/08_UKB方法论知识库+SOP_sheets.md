# UKB方法论知识库建设方案 + SOP 嵌入电子表格数据

## 一、UKB方法论知识库建设方案 (token=YIcIs4P6rhciwGtn7HvcSdrCnSe)

### 建设路径对比 (4OXO6w)

| 路径 | 来源 | 现有工作 | 评估 |
|------|------|---------|------|
| 方式 A：从文献蒸馏 | UKB 相关发表论文 | 有相关但不完全一样的工作（Binkheder 2025, Yan 2024） | 有技术挑战，但可行 |
| 方式 B：从历史分析记录积累 | 系统内用户的历史分析决策 | 基本没有先例 | 系统运行后才能启动，是长期竞争壁垒 |

### Human-in-Loop 路由 (06vGNB)

| 模式 | 触发条件 | 工作流 |
|------|---------|--------|
| **O1** 人工驱动 | 假设明确 + 方法已知 | 研究者提问 → 系统执行 → 研究者解读 |
| **O2** 人工筛选 | 方向不清晰 | 系统生成候选方案 → 研究者选择 → 系统深入分析 |
| **O3** 自动探索 | 纯探索 / 新数据 | 全自动运行 → 定期人工审计 |

### 扩展优先级 (N9uCB2)

| 来源 | 优先级 | 核心价值 |
|------|--------|---------|
| FinnGen | 第二阶段 | 与 UKB 有大量联合分析，方法论对比直接可用 |
| All of Us | 第三阶段 | 多族裔纳入的标准化策略 |
| BBJ | 第三阶段 | 非欧洲人群的协变量和表型定义调整 |
| 方法论比较论文 | 随时穿插 | 显式方法对比，可作为提取质量验证基准 |

## 二、UKB-ScienceBench SOP (token=ZnVUs2Jebh5l7Lt5GGecPoWRnBc)

### Track 分类对应 (996ErY)

| Track | 对应 UKB Data Type 标签 | 补充筛选关键词 |
|-------|------------------------|---------------|
| A 观察性流行病学 | Phenotypic | Cox, logistic, hazard ratio |
| B 遗传关联分析 | Genomics | GWAS, genome-wide, PheWAS |
| C MR 因果推断 | Genomics | Mendelian randomization, causal |
| D 预测建模 | Phenotypic / Genomics | prediction, AUC, machine learning |
| E PRS | Genomics | polygenic risk score, PRS |
| F 纵向分析 | Phenotypic | longitudinal, repeated measures, trajectory |
| G 多模态整合 | Imaging + Genomics | imaging, multimodal, brain MRI |

### Master Tracking Sheet (RZiQ6b)

| 字段 | 说明 |
|------|------|
| task_id | 唯一编号 |
| DOI | 论文 DOI |
| track | A/B/C/D/E/F/G |
| difficulty | L1/L2/L3/L4 |
| pdf_status | 已获取/待获取/无法获取 |
| extraction_status | 待提取/已提取/已验证 |
| reproduction_status | 待复现/复现成功/复现偏差大 |
| deviation_from_paper | 与原文数字的偏差百分比 |
| expert_reviewed | 是/否 |
| notes | 备注 |

### classified.csv 列 (OpGxDv)

| 列名 | 说明 |
|------|------|
| date | 发表日期 |
| title | 论文标题 |
| detail_url | UKB 详情页 URL |
| authors | 作者列表 |
| journal | 期刊名称 |
| disease_tags | UKB 官网 disease 标签（若有） |
| doi | DOI |
| abstract | 摘要 |
| project_url | 关联 UKB 项目页 URL |
| tracks | 自动分类的 Track 标签（可多个，用 | 分隔） |