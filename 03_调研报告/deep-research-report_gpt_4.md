([nature.com](https://www.nature.com/articles/s41467-024-46435-0)) |

**微生物组多组学**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Microbiome–metabolome dynamics associated with impaired glucose control and responses to lifestyle changes | 10.1038/s41591-025-03642-6 | Nature Medicine | 2025 | Microbiome multi-omics integration | Metabolic / endocrine | HRA000020; HRA000933; controlled-access lifestyle cohort data | Partial | Hard | Yes | 设计上天然包含时间、干预与多模态联动，适合高价值评测。([nature.com](https://www.nature.com/articles/s41591-025-03642-6)) |
| Faecal metabolites as a readout of habitual diet capture dietary interactions with the gut microbiome | 10.1038/s41467-025-66046-7 | Nature Communications | 2025 | Microbiome multi-omics integration | Metabolic / nutrition | ENA: PRJEB98467; PRJEB39223 | Yes | Medium | Yes | 适合做 diet–microbiome–metabolite 三角关系分析，并检查 agent 如何处理高维相关与混杂。([nature.com](https://www.nature.com/articles/s41467-025-66046-7)) |
| A multi-omics spatial framework for host-microbiome dissection within the intestinal tissue microenvironment | 10.1038/s41467-025-56237-7 | Nature Communications | 2025 | Microbiome multi-omics integration | Gastrointestinal / general biology | Zenodo bundle 14345113 | Yes | Hard | Yes | 少见的 host–microbiome 空间多组学，虽然稀缺，但非常适合拉开 benchmark 上限。([nature.com](https://www.nature.com/articles/s41467-025-56237-7)) |

**代谢组与空间代谢组学**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Spatially resolved integrative analysis of transcriptomic and metabolomic changes in tissue injury studies | 10.1038/s41467-025-68003-w | Nature Communications | 2026 | Metabolomics and spatial metabolomics integration | General biology / tissue injury | GEO: GSE267904; BioStudies S-BSST1409; MetaboLights MTBLS13445 | Yes | Hard | Yes | 直接就是“空间转录组 + 空间代谢组”的 benchmark 天然样本。([nature.com](https://www.nature.com/articles/s41467-025-68003-w)) |
| Spatial multimodal analysis of transcriptomes and metabolomes in tissues | 10.1038/s41587-023-01937-y | Nature Biotechnology | 2024 | Metabolomics and spatial metabolomics integration | General biology | Mendeley Data deposition（论文给出） | Yes | Hard | Yes | 这是空间跨模态配准的代表作，适合构造 registration、feature alignment 和 spatial interpretation 任务。([nature.com](https://www.nature.com/articles/s41587-023-01937-y)) |

**生物年龄 / 衰老时钟**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Proteomic aging clock predicts mortality and risk of common age-related diseases in diverse populations | 10.1038/s41591-024-03164-7 | Nature Medicine | 2024 | Biological age and aging clock modeling | Aging / general medicine | UK Biobank; China Kadoorie Biobank | Partial | Medium | Yes | 适合作为“biomarker modeling vs. mechanism inference”区别任务，且跨人群泛化问题真实存在。([nature.com](https://www.nature.com/articles/s41591-024-03164-7)) |

**结构约束的变异效应分析**

| Title | DOI | Journal | Year | Task Type | Disease Area | Data Source | Data Availability | Estimated Difficulty | Trap Suitability | Selection Rationale |
|---|---|---:|---:|---|---|---|---|---|---|---|
| Site-saturation mutagenesis of 500 human protein domains | 10.1038/s41586-024-08370-4 | Nature | 2025 | Structure-informed variant effect analysis | Human genetics / general biology | GEO: GSE265942; PFAM; AlphaFold DB; gnomAD; ClinVar | Yes | Hard | Yes | 结构、DMS、临床变异三者闭环，极适合设计“从功能分数到临床解释”的陷阱任务。([nature.com](https://www.nature.com/articles/s41586-024-08370-4)) |

本轮高置信正样本一共 **27 篇**。按本轮人工标注，它们在任务类型上的分布大致为：空间 / 病理联动 4 篇，paired single-cell multiome 2 篇，CRISPR 扰动 1 篇，药物反应 / 治疗结局 4 篇，long-read 4 篇，cfDNA 5 篇，microbiome multi-omics 3 篇，metabolomics 2 篇，aging clock 1 篇，structure-informed variant effect 1 篇。疾病领域上，本轮明显向肿瘤倾斜，这并非失衡错误，而是因为 2024–2026 的新范式论文本身就强烈集中在精密肿瘤学、免疫治疗响应和液体活检上。难度分布上，“Hard” 占主导，符合 Medge-bench 想要区分 agent 上限的设计目标。

## PubPeer 负样本现状

本轮没有把任何论文正式纳入 PubPeer 负样本表。原因需要说清楚：当前环境可以稳定打开 PubPeer 的 publication 页面，至少能拿到题目、期刊和 DOI 级元数据；例如，Wikipedia 的 PubPeer 索引页可以直接跳转到具体论文的 PubPeer 页面，而 PubPeer 页面本身也能返回文章头信息。([en.wikipedia.org](https://en.wikipedia.org/wiki/Wikipedia%3APubPeer/Table))

但在同一环境里，**评论正文并没有稳定解析出来**。在这种情况下，如果继续写 “Issue Type / Issue Summary / Trap Design Idea”，就会把“可能存在的评论主题”误当成“已经核实的评论事实”。对一个打算专门构造“陷阱任务”的 benchmark 来说，这样做风险太高。以本轮标准，宁可留空，也不应该把负样本集合写成传闻列表。([pubpeer.com](https://pubpeer.com/publications/AC87BB9CEA6944C5233FB12C8B7808))

因此，更严格的结论是：**25 篇 PubPeer 负样本总体上是可行的，但不适合在当前自动化抓取条件下仓促完成**。负样本收集最好改成单独一轮：逐 DOI 定位 PubPeer，人工核对评论正文，再做 issue typing 和 trap design。否则，负样本会变成整个基准里最不稳的一层。

## 可行性评估

如果把问题回到第一性原理，Medge-bench 并不是在收集“流行技术名词”，而是在收集 **可以被独立抽出来、能暴露 agent 失误模式、且有公开数据闭环的真实分析任务**。按这个标准，论文充足、值得优先做成任务包的类型，优先级大致如下。

第一梯队是 **liquid biopsy / cfDNA fragmentomics、long-read isoform analysis、空间组学与病理联动、药物反应与治疗结局建模**。这些类型的共同点是：近三年高影响论文多、公开数据仓库成熟、任务边界清楚，而且特别容易暴露 agent 的“看起来会做，实际上做错”的问题，比如 cohort 泄漏、受控开放数据误判、低 ctDNA 样本过拟合、短读长 workflow 生搬硬套到 long-read、把空间共定位误说成互作机制等。cfDNA 和长读长两类，进入终版 175 池时最有希望各自做到 **>10 篇**。([nature.com](https://www.nature.com/articles/s43018-026-01116-3))

第二梯队是 **CRISPR multimodal perturbation、paired single-cell multiome、microbiome multi-omics、spatial metabolomics**。这些类型科学价值极高，也非常能拉开 agent 能力差距，但问题在于：有的原始数据大，有的配准复杂，有的公开件并不总是“一键可跑”。因此它们更适合做“高分辨率难题”，而不是一上来就承担 benchmark 的主容量。paired single-cell multiome 在 CNS 体系里并不算稀缺，但真正同时兼顾 paired modality、明确生物问题、并且数据足够开放的论文数量，还是明显少于传统单细胞转录组。([nature.com](https://www.nature.com/articles/s41591-024-03011-9))

第三梯队是 **aging clock** 与 **structure-informed variant effect analysis**。这两类并不是不重要，而是它们更容易滑向“通用预测建模”而非“端到端生物数据分析”。如果 benchmark 想强调“agent 像科学家一样做分析”，这两类应该保留，但不宜过量，否则任务池会向纯 prediction benchmark 倾斜。严格限在 Nature / Cell / Science 及用户列出的那些子刊里，aging clock 方向目前相对稀缺；structure + experimental integration 则更稀缺，尤其是既有高影响力、又有公开 DMS / 临床数据闭环、还能抽象成通用任务的论文并不多。([nature.com](https://www.nature.com/articles/s41586-024-08370-4))

关于“最终 175 篇正样本是否可行”，判断是 **可行，但不能只靠这些新增类型来凑**。新增类型本身会非常有价值，但数量还不足以独立撑满 175；真正稳妥的方案，是把本轮新增类型作为高杠杆“新范式层”，再系统回填 BiomniBench-DA 已覆盖但仍然高价值的经典任务层，例如 differential expression、pathway enrichment、cell composition、survival、chromatin profiling、cross-cohort comparison、mutation analysis 等。这样做的好处，是 final pool 会同时有“经典基础题”和“新范式硬题”，既能测底座，也能测上限。([biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.05.12.724604v2.full.pdf))

关于 “25 篇 PubPeer 负样本是否可行”，结论是 **可行，但最好拆成专门的负样本核验轮次**。从论文池角度看，高影响生物医学论文中当然不缺 PubPeer 讨论；真正难的是，把“有评论”提升到“评论主题已核真、可抽象成可评测陷阱”的程度。本轮最大的限制，不是候选不足，而是评论正文抓取和问题归类可靠性不足。负样本的优先顺序建议先集中在五种最容易转成 benchmark trap 的问题：样本泄漏 / 统计误用、多重比较与 FDR 错配、病理 / 影像分层错误、相关性过度推断因果、以及代码 / 方法描述与结果不一致。

如果只看 Medge-bench 的先构建次序，最推荐的排序是：**cfDNA fragmentomics → 空间组学与病理联动 → long-read isoform → drug-response / pharmacogenomics → paired single-cell multiome → microbiome multi-omics → CRISPR multimodal perturbation → spatial metabolomics → aging clock → structure-informed variant analysis**。这样排序的本质理由，不是“谁更前沿”，而是“谁最能同时满足公开数据、任务可切分、复现链条清楚、agent 容易犯错”这四个条件。

本轮仍有两个明确限制。其一，BiomniBench-DA 的 21 篇源论文列表未提供，因此本文只能把“是否重叠”标成待核对，而不能严格去重。其二，PubPeer 负样本没有在本轮强行落表，是为了避免把未被正文核实的评论写成事实。这两点不是缺口掩饰，而是为了让 Medge-bench 从一开始就把“可核验性”放在“数量完成度”前面。