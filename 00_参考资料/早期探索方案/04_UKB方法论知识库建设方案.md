# UKB 方法论知识库建设方案

> 基于之前讨论整理。目标：从 UK Biobank 相关发表论文中系统提取方法论知识，构建 Schema Awareness skill 的动态知识底座。

---

## 背景与动机

### 我们在建什么

一个针对大规模生物医学数据库（规模超过 UK Biobank，约 50 万参与者、4000+ 字段，涵盖基因组、影像、EHR、问卷）的多智能体挖掘系统。系统的目标是支持三类研究模式：研究者主导的假设验证、文献缺口驱动的发现、以及数据驱动的探索性分析。

### 核心挑战：表型定义是研究问题本身，不是已知输入

在 GWAS 或 PheWAS 这类分析里，"样本"不是一个查询参数，而是一个需要研究决策的对象。同一个疾病——比如高血压——在不同研究问题下有完全不同的合理定义：

- 用自报数据（field 6150）？用 ICD 编码（I10）？用 GP records？还是三者合并？
- 服降压药的人算病例还是排除？
- 重复测量的血压值（field 4079）取哪次？

这些判断决定了队列质量，进而决定统计效力和结果的可解释性。错误的表型定义不会产生报错，只会产生噪声——而这种噪声在生物库规模的数据里很难被发现。

### 现有工具的盲区

当前主流的 EHR 分析工具和 biobank 数据访问接口（ukbREST、PHESANT 等）解决的是**数据提取**问题——给定一个字段列表，返回对应数据。但它们不回答"这个研究问题应该用哪些字段、怎么组合、为什么"。这个判断目前完全依赖研究者的领域经验，无法系统化，也无法规模化。

### 知识库要解决的问题

UK Biobank 自 2018 年开放以来，已有超过 8000 篇发表论文。这些论文的方法部分隐含着一个巨大的、从未被系统整理的**方法论知识库**：哪些字段组合被反复验证为某类疾病的可靠表型定义，哪些协变量集合是某类分析的事实标准，哪些排除标准在特定研究问题下是必要的。

这些知识散落在文献里，研究者每次都要重新做文献综述才能获取。我们的目标是把它们提取出来、结构化存储，让系统中的 Schema Awareness skill 能在运行时实时调用——把"需要人工查文献才能回答的方法论问题"变成"可以自动查询的知识库"。

### 为什么这是竞争壁垒而非普通功能

这个知识库有两个特性使它难以被复制：

第一，它是**从实践中提炼的**，不是从教科书或文档里来的。8000 篇论文里的方法选择，是经过同行评审、在真实数据上验证过的实践经验，比任何通用的生物统计指南都更贴近 biobank 分析的实际需求。

第二，随着系统积累自己的历史分析记录（方式 B，见第一节），知识库会逐渐沉淀**针对我们自己数据库特性的方法论知识**——这部分知识不存在于任何公开文献中，是完全独有的资产。

---

## 一、为什么要做这件事

### 核心问题

元数据层能告诉你**字段是什么**，但 Schema Awareness skill 真正需要回答的是**字段在研究语境下意味着什么**。

同一个 field（如 field 4079，舒张压自动测量值），在不同研究问题下需要不同的处理方式：服降压药的参与者要不要排除？重复测量取哪次？不同 recruitment center 之间有没有系统性差异？这些判断不在静态元数据里，但在已发表的研究实践中是有迹可循的。

### 两条建设路径

[Sheet: 建设路径对比 - token=YIcIs4P6rhciwGtn7HvcSdrCnSe, sheet-id=4OXO6w]

方式 A 先行，方式 B 在系统积累分析记录后自然启动。两者最终合并为同一知识库。

---

## 二、方式 A 的技术方案

### 2.1 数据获取

**PMC 全文来源**

```text
FTP: https://ftp.ncbi.nlm.nih.gov/pub/pmc/oa_bulk/
格式: JATS XML
方法部分标签: <sec sec-type="methods">
```

**论文筛选**

- UKB 官网维护发表论文目录（含 ~8549 篇摘要的 Schema 19）
- PubMed 补充检索：

```text
"UK Biobank" AND (
  "genome-wide association" OR
  "phenome-wide" OR
  "Mendelian randomization" OR
  "survival analysis"
)
```

目标体量：5000–8000 篇方法论内容密集的论文。

---

### 2.2 提取层设计

提取目标分四类，难度递增：

#### 容易（正则 + 规则）

UKB field 编号格式固定（`field [0-9]+` 或 `data field [0-9]+`），正则扫描覆盖率约 80%。

#### 中等（NER + 字典消歧）

field 的口语化描述 → 编号映射。例如：

- "self-reported hypertension" → field 6150
- "touchscreen questionnaire" → 对应字段系列

方法：以 UKB 官方数据字典为锚点，构建描述 → field 号对照表，做 NER + 消歧。

#### 难（LLM 结构化提取）

协变量选择的理由、排除标准的临床逻辑、表型定义的多源整合决策。用 LLM 从方法部分提取结构化 JSON。

#### 暂跳过

分析软件的具体参数、版本信息、计算资源细节——对 Schema Awareness skill 帮助有限。

---

### 2.3 目标数据结构

每篇论文产出一条结构化记录：

```json
{
  "pmcid": "PMC7654321",
  "phenotype": "type 2 diabetes",
  "phenotype_definition": {
    "primary_fields": [21001, 2443, 20002],
    "icd_codes": ["E11"],
    "sources": ["self-report", "hospital_records", "GP_records"],
    "case_definition": "ICD E11 OR self-report code 1223",
    "exclusion": "type 1 diabetes (ICD E10), gestational diabetes"
  },
  "covariates": {
    "standard": ["age", "sex", "BMI", "20 PCs"],
    "phenotype_specific": ["HbA1c", "family history"],
    "rationale": "confounding for metabolic traits"
  },
  "sample_filters": {
    "ancestry": "European",
    "relatedness": "unrelated (kinship < 0.0884)",
    "n_cases": 21450,
    "n_controls": 312000
  },
  "analysis_type": "GWAS",
  "software": "BOLT-LMM",
  "year": 2023
}
```

---

### 2.4 LLM 提取的 Prompt 设计原则

不要用通用 prompt 让 LLM"总结方法部分"，要给它一个 schema 让它填空：

```text
你是一个生物医学研究方法论提取器。
从以下 UK Biobank 研究的方法部分，提取结构化信息。

规则：
- 只提取明确陈述的内容，不要推断
- UK Biobank field 编号格式为纯数字（如 21001，4080）
- 如果某项信息不存在，填 null，不要猜测
- ICD 编码要标注版本（ICD-9/ICD-10）

输出严格 JSON，不要任何解释文字：
{schema}

方法部分原文：
[METHODS_TEXT]
```

**验证策略**：对同一表型的多篇论文提取结果做 field 号集合一致性检验。若 10 篇糖尿病研究中 8 篇都提到 field 2443，则该提取可信。

---

## 三、知识库的使用方式

### 3.1 Schema Awareness Skill 的查询逻辑

```text
输入: 研究问题 = "房颤的 GWAS"

查询知识库 →
  表型: atrial fibrillation
  历史方法论摘要:
    - 最常用 field 组合: ICD I48 (83%) + field 6150_4 自报 (67%) + GP records (41%)
    - 标准协变量: age/sex/20PCs + 抗心律失常药物
    - 中位样本量: 7,200 cases / 280,000 controls
    - 参考文献: [PMCID 列表]

输出给 Orchestrator:
  ⚠ 你的数据库中 GP records 覆盖率为 67%（低于 UKB 的 81%）
  → 建议结合住院记录可提升覆盖
  ✓ 样本量足够检测 OR > 1.15 的效应
```

### 3.2 主动质量检查机制

Schema Awareness skill 不仅回答"这些 fields 存在"，更要主动返回**研究情境下的质量警告**：

- 当前数据库中某 field 与 UKB 的相关性是否符合预期
- 表型覆盖率与 UKB 基准的差异及可能原因
- 已有 phenotyping 算法的文献引用

这是 Orchestrator 做 O1/O2/O3 路由决策的输入依据（见第四节）。

---

## 四、系统架构中的位置

### 4.1 整体架构回顾

```text
研究者提问 / 文献缺口信号 / 数据异常信号
          ↓
     Orchestrator Agent
     ├── 任务分类（假设验证 / 探索发现 / 队列构建）
     ├── 查询 Schema Awareness Skill ← [本文档建设的知识库]
     └── 人机协作路由决策

          ↓
  专业 Agent 层
  ├── Cohort Builder Agent
  ├── Analysis Agent（调用执行技能）
  └── Interpretation Agent（结果 + 文献整合）
```

### 4.2 Human-in-Loop 路由

[Sheet: Human-in-Loop路由 - token=YIcIs4P6rhciwGtn7HvcSdrCnSe, sheet-id=06vGNB]

强制回 O1 的情况：有临床/发表影响的分析结果，无论初始分类如何。

---

## 五、执行计划

### 阶段一：概念验证（建议先做）

1. 随机抽取 **100 篇** UKB 方法论密集的论文
2. 跑完整提取 pipeline
3. **手工验证 20 篇**的提取质量（需要领域专家参与）
4. 根据验证结果调整 prompt 和消歧规则
5. 评估是否值得全量处理

成功标准：20 篇验证集中，field 编号提取准确率 > 85%，表型定义的核心要素（case/control 定义 + 主要协变量）提取完整率 > 70%。

### 阶段二：全量处理

- 目标：5000–8000 篇论文
- 按研究类型分批（GWAS → PheWAS → MR → 生存分析）
- 每批完成后更新 Schema Awareness skill 的知识库

### 阶段三：持续更新

- 设置 PubMed/PMC 新文献监控
- 新论文自动入队提取
- 方式 B（历史分析记录）在系统积累足够用户分析后并入

---

## 六、其他数据库的扩展策略（暂 hold）

当前 focus 在 UKB。未来扩展的优先级：

[Sheet: 扩展优先级 - token=YIcIs4P6rhciwGtn7HvcSdrCnSe, sheet-id=N9uCB2]

扩展时机：当前数据库的人群构成与 UKB（主要欧洲人）差异显著时，优先引入 FinnGen 或 BBJ。

---

*文档基于 2026 年 2 月对话整理，涵盖架构设计、技术方案、执行计划三个层面。后续可根据概念验证结果更新。*