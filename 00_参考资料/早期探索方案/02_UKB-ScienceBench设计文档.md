# UKB-ScienceBench：基于 UK Biobank 的 Scientist 智能体 Benchmark 设计文档

> **版本**：v0.3
> 参考：[UKB 方法论知识库建设方案](03_UKB方法论知识库建设方案.md) [UKB-ScienceBench 任务材料构建标准操作流程（SOP）](04_UKB-ScienceBench_SOP.md)

---

## 一、总体设计理念

### 1.1 核心定位

> **给定 UK Biobank 数据子集与一篇已发表文献的 Methods 描述，智能体能否通过分析复现该研究的核心结果？**

### 1.2 金标准与辅助指标的关系

本 benchmark 采用**主任务 + 诊断性子指标**的两层结构：

```text
主任务（Gold Standard）
└── 复现论文核心结果表格（HR/OR/β + 95%CI + 样本量）

诊断性子指标（辅助，用于诊断失败原因，不计入排行榜主指标）
├── 表型定义是否正确
├── 协变量选择是否完整
├── 统计模型是否恰当
└── 代码是否可无报错执行
```

### 1.3 Track 划分依据

Track 按**研究方法论范式**划分，而非 UKB 官方的数据模态分类。

UKB 官方按数据模态分类（基因组、蛋白组、代谢组、影像、体格测量、认知、精神健康、饮食生活方式、病历记录等），回答的是"有什么数据"。本 benchmark 的 Track 回答的是"研究者用这些数据做什么分析"，即方法论范式的视角，便于诊断模型在不同分析范式下的能力差异。

基于对 UKB 文献的系统梳理，主流方法论范式共 7 类，覆盖绝大多数 UKB 发表论文：

[Sheet: Track 划分 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=mpriVU]

### 1.4 MVP 范围

**MVP（最小可行版本）实现 Track A + B + C**，理由：

- 三者合计覆盖约 80% 的 UKB 文献
- 方法论跨度最大（纯表型分析 → 遗传分析 → 因果推断），能充分区分模型能力
- 数据构建可行性最高（A 用合成数据，C 用公开 summary statistics，B 两者均可）

Track D-G 列入后续版本路线图，保持接口一致，便于扩展。

### 1.5 防训练数据污染策略

**复现型任务（Track A/B/C/D/E/F/G 主任务）**： 防污染靠**效应量偏移**，而非论文时间限制。合成数据的 ground truth 在原文效应量基础上施加 ±5-15% 随机偏移，使模型即使记住原文数字也无法直接得分，对论文发表时间无强制要求。

**生成型任务（假设提出、研究设计建议等，若未来引入）**： 此类任务无法用代码验证，模型可能直接复述原文 Discussion，此时才需要优先选取训练截止后发表的论文（2023 年后）来防止记忆性复述。

---

## 二、Benchmark 结构设计

### 2.1 七个 Track 详细说明

---

#### Track A：观察性流行病学（Observational Epidemiology）

**✅ MVP**

研究设计：前瞻性队列研究、横断面研究、巢式病例对照研究

核心分析流水线：

```text
Step 1  表型构建      ── 用 ICD-10 + 自报数据 + 生物标志物阈值定义病例
Step 2  样本筛选      ── 执行排除标准（患病人群、缺失、血缘相关）
Step 3  协变量整理    ── 年龄、性别、BMI、评估中心、PCA 等
Step 4  模型执行      ── Cox / Logistic / 线性回归
Step 5  结果输出      ── HR/OR/β + 95%CI + p 值 + N

金标准：Step 5 输出与 ground truth 的数值一致性
```

典型研究问题示例：

- 睡眠时长与心血管疾病风险（Cox 回归）
- BMI 与抑郁症状关联（Logistic 回归）
- 饮食模式与全因死亡率（竞争风险模型）
- 运动量与癌症发病风险（时依协变量 Cox）

子任务标注：

- A-basic：单暴露单结局，协变量明确列出
- A-confounder：需识别并选择合适协变量
- A-interaction：含亚组分析或交互项
- A-sensitivity：含排除标准变更或暴露重定义的敏感性分析

---

#### Track B：遗传关联分析（Genetic Association / GWAS / PheWAS）

**✅ MVP**

研究设计：全基因组关联研究（GWAS）、表型组关联研究（PheWAS）、候选变异分析

核心分析流水线：

```text
Step 1  表型 QC       ── 连续表型异常值处理、秩正态变换（IRNT）
Step 2  样本 QC       ── 亲缘过滤（kinship > 0.0442）、祖先分层（PCA）
Step 3  关联检验      ── 线性/Logistic 回归（含 PCA 协变量 + 年龄 + 性别）
Step 4  结果整理      ── 曼哈顿图、QQ 图、λ_GC、显著位点列表

金标准：Step 4 显著 SNP 列表与效应量（β + SE）与 ground truth 一致性
```

典型研究问题示例：

- 某血液生物标志物（如 CRP、LDL）的 GWAS
- 某疾病表型的基因组关联扫描
- 某 SNP 在 100 个表型上的 PheWAS

子任务标注：

- B-gwas：完整 GWAS 流程
- B-phewas：单 SNP 多表型扫描
- B-candidate：候选变异效应验证

---

#### Track C：Mendelian Randomization

**✅ MVP**

研究设计：两样本 MR、多变量 MR（MVMR）

**注：Track C 直接使用公开 GWAS summary statistics（OpenGWAS/Pan-UKBB），无需合成数据。**

核心分析流水线：

```text
Step 1  工具变量筛选  ── p < 5e-8、LD 剪枝（r² < 0.001）、F 统计量 > 10
Step 2  数据协调      ── 对齐效应等位基因、去除回文 SNP、Steiger 过滤
Step 3  MR 主分析     ── IVW 方法
Step 4  敏感性分析    ── MR-Egger、加权中位数、MR-PRESSO
Step 5  结果整理      ── 因果效应估计 + 异质性检验 + 多效性检验

金标准：IVW 因果效应（OR + 95%CI）与敏感性分析结论方向一致性
```

典型研究问题示例：

- BMI → 冠心病的因果效应（两样本 MR）
- 教育年限 → 抑郁症的因果推断
- 多暴露同时调整的 MVMR（如 LDL + HDL → 卒中）

子任务标注：

- C-twosample：标准两样本 MR
- C-mvmr：多变量 MR
- C-sensitivity：敏感性分析解读

---

#### Track D：预测建模与机器学习（Predictive Modeling / ML）

**后续版本 v1.1**

研究设计：疾病风险预测模型、生物年龄估计、表型预测

核心分析流水线：

```text
Step 1  特征工程      ── 特征选择、缺失值填充、标准化
Step 2  模型训练      ── Logistic/Cox/XGBoost/随机森林/神经网络
Step 3  模型验证      ── 交叉验证、独立测试集评估
Step 4  性能评估      ── AUC、C-index、校准曲线、NRI/IDI

金标准：测试集 AUC / C-index 与 ground truth 的一致性
```

典型研究问题示例：

- 基于 50+ 变量预测 10 年心血管事件（C-index 复现）
- 多组学特征融合预测 T2D 发病（AUC 复现）

---

#### Track E：多基因风险评分（Polygenic Risk Scores）

**后续版本 v1.1**

研究设计：PRS 构建、验证与临床应用评估

核心分析流水线：

```text
Step 1  基础 GWAS     ── summary statistics 准备（可用公开数据）
Step 2  PRS 构建      ── PRSice-2 / LDpred2 / C+T 方法
Step 3  PRS 验证      ── 目标样本中的增量 R² / AUC
Step 4  临床效用      ── 高风险组 OR、与传统风险因子的联合预测

金标准：PRS 在测试集中的增量预测性能（ΔR² / ΔAUC）
```

---

#### Track F：纵向与重复测量分析（Longitudinal Analysis）

**后续版本 v1.2**

研究设计：多次随访数据的轨迹分析、时间趋势

核心分析流水线：

```text
Step 1  纵向数据整理  ── 宽格式→长格式，处理 instance 0/1/2/3
Step 2  轨迹建模      ── 线性混合效应模型、增长曲线模型
Step 3  变化量分析    ── 随时间变化的暴露效应
Step 4  结果输出      ── 随机效应估计、固定效应 + 95%CI

金标准：固定效应系数与 ground truth 的数值一致性
```

典型研究问题示例：

- 体重变化轨迹与代谢综合征风险
- 认知功能随时间衰退的影响因素

---

#### Track G：多模态整合（Multi-modal Integration）

**后续版本 v1.2**

研究设计：影像 + 遗传 + 表型联合分析

核心分析流水线：

```text
Step 1  影像表型整理  ── 脑/心脏 MRI 衍生指标读取与 QC
Step 2  多模态对齐    ── 影像样本与遗传/临床数据的合并
Step 3  关联分析      ── 遗传变异/临床指标与影像表型的关联
Step 4  中介分析      ── 路径：遗传 → 影像表型 → 疾病（若文章有）

金标准：主要关联效应量的数值一致性
```

---

### 2.2 各 Track 对比总览

[Sheet: 各Track对比总览 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=Y01HbN]

---

### 2.3 难度分级

[Sheet: 难度分级 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=cD7sTb]

L1-L3 为主要评估范围（占 90%），L4 作为 ceiling test。

---

### 2.4 任务条目结构（Task Schema）

```json
{
  "task_id": "UKB-A-023",
  "track": "A",
  "difficulty": "L3",
  "source_paper": {
    "doi": "10.xxxx/xxxxx",
    "title": "...",
    "journal": "Nature Medicine",
    "year": 2023
  },
  "context": {
    "paper_methods_excerpt": "Methods 段落节选（含变量定义、模型、协变量）",
    "data_schema": "字段名称及含义说明（不含数值）",
    "data_file": "task_data/UKB-A-023/data.csv"
  },
  "primary_task": {
    "instruction": "请复现该论文 Table 2 中主要分析的结果（完全调整模型）",
    "required_output": {
      "format": "JSON",
      "fields": ["estimate", "ci_lower", "ci_upper", "p_value", "n_cases", "n_total"]
    }
  },
  "ground_truth": {
    "estimate": 0.87,
    "ci_lower": 0.81,
    "ci_upper": 0.93,
    "p_value": 1.2e-5,
    "n_cases": 4821,
    "n_total": 198432,
    "note": "HR，Cox 比例风险模型，完全调整"
  },
  "diagnostic_checkpoints": [
    {
      "cp_id": "cp1",
      "description": "表型定义后的病例数",
      "expected_range": [4700, 4950]
    },
    {
      "cp_id": "cp2",
      "description": "最终分析样本量",
      "expected_range": [195000, 202000]
    }
  ],
  "allowed_tools": ["python", "R", "bash"],
  "time_limit_minutes": 45
}
```

---

## 三、数据构建方案

### 3.1 数据来源策略

```text
Track A / D / F / G：合成数据
  └── 基于 UKB 公开统计特征生成，植入精确控制的效应量
  └── 工具：adversarial random forests (ARF)

Track B：合成基因型数据
  └── 用 hapgen2 / PLINK --simulate 生成符合 LD 结构的合成基因型
  └── 表型由线性模型从基因型生成，植入目标效应 SNP

Track C：公开 GWAS Summary Statistics（直接可用，无需合成）
  └── OpenGWAS / IEU：https://gwas.mrcieu.ac.uk/
  └── Pan-UKBB：https://pan.ukbb.broadinstitute.org/
  └── Neale Lab UKBB GWAS：http://www.nealelab.is/uk-biobank

Track E：合成 + 公开
  └── Summary statistics 用公开数据；目标样本表型用合成数据
```

### 3.2 合成数据生成流程（Track A/D/F/G）

```text
Step 1  确定字段
  └── 依据论文 Methods 列出所需 Field ID
  └── 参考 UKB Data Showcase 获取分布特征

Step 2  获取统计特征
  └── 均值/标准差/分位数    → UKB 官方 Data Showcase
  └── 相关矩阵             → 论文 Table 1 / 补充材料
  └── 发病率/暴露率         → 论文正文

Step 3  生成合成数据
  └── 连续变量：多变量正态 + 分位数变换还原真实分布
  └── 二值结局：Logistic 模型，保留发病率
  └── 时间-事件数据：Weibull，保留中位随访时间

Step 4  植入 ground truth（防污染关键步骤）
  └── 在合成数据中精确控制暴露-结局效应量
  └── 在原文效应量基础上施加 ±5-15% 的随机偏移
       → 使模型即使记住原文数字也无法直接得分
  └── 记录偏移后的真实参数作为评估 ground truth

Step 5  质量验证
  └── 标准分析脚本跑一遍，确认输出与植入参数一致
  └── Table 1 统计特征与原文接近
```

### 3.3 文献筛选与任务设计流程

```text
Stage 1  文献筛选
  └── 检索词："UK Biobank" + 目标方法/表型，时间不限（防污染靠效应量偏移）
  └── 纳入：Methods 足够详细可复现；结果以数值形式报告；复杂度 ≥ L2
  └── 排除：纯描述性统计；依赖未公开特殊申请数据；原始基因组数据不可模拟

Stage 2  任务设计
  └── 提取 Methods 关键信息（表型定义、排除标准、协变量、模型）
  └── 确定主任务 ground truth（核心结果表格中的一行或一列）
  └── 设计 2-3 个诊断检查点
  └── 生成配套合成数据，验证可复现性

Stage 3  专家验证
  └── 流行病学/遗传学专家确认 ground truth 可接受范围
  └── 独立分析师用标准脚本验证（偏差 < 5% 接受）

Stage 4  Pilot 测试
  └── GPT-4o + Claude Sonnet 各跑一遍
  └── 调整 time limit 和 tolerance 参数
```

---

## 四、评估体系设计

### 4.1 评估设计原则

> **能用程序验证的，绝不用 LLM Judge；LLM Judge 仅作为最后手段，且需结构化 Rubric + 一致性控制。**

参考工作的评估方式对比：

[Sheet: 参考工作评估方式 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=fDrTf6]

### 4.2 主指标：数值准确性（Numerical Accuracy）

适用于所有 Track 的主任务输出。

```python
def score_primary_result(pred: dict, gt: dict) -> float:
    scores = {}

    # 效应量（权重 0.5）
    rel_err = abs(pred["estimate"] - gt["estimate"]) / abs(gt["estimate"])
    if   rel_err <= 0.03: scores["estimate"] = 1.0
    elif rel_err <= 0.07: scores["estimate"] = 0.7
    elif rel_err <= 0.15: scores["estimate"] = 0.3
    else:                 scores["estimate"] = 0.0

    # 置信区间宽度（权重 0.2）
    ci_width_pred = pred["ci_upper"] - pred["ci_lower"]
    ci_width_gt   = gt["ci_upper"]   - gt["ci_lower"]
    ci_err = abs(ci_width_pred - ci_width_gt) / ci_width_gt
    if   ci_err <= 0.10: scores["ci"] = 1.0
    elif ci_err <= 0.20: scores["ci"] = 0.5
    else:                scores["ci"] = 0.0

    # 统计显著性方向（权重 0.1）
    scores["significance"] = 1.0 if (pred["p_value"] < 0.05) == (gt["p_value"] < 0.05) else 0.0

    # 样本量（权重 0.2）
    n_err = abs(pred["n_total"] - gt["n_total"]) / gt["n_total"]
    if   n_err <= 0.02: scores["sample_size"] = 1.0
    elif n_err <= 0.05: scores["sample_size"] = 0.5
    else:               scores["sample_size"] = 0.0

    weights = {"estimate": 0.5, "ci": 0.2, "significance": 0.1, "sample_size": 0.2}
    return sum(scores[k] * weights[k] for k in weights)
```

容忍度参考：

[Sheet: 容忍度参考 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=LcBmT2]

### 4.3 辅助指标 1：代码可执行性

全自动，在标准 Docker 环境中运行：

```bash
docker run --network none ukb-bench:latest \
    bash -c "timeout 2700 python /submission/analysis.py"
```

```text
评分规则（程序化）：
  无报错完整运行             +0.4
  输出文件存在且 JSON 格式合法 +0.3
  关键字段（estimate/ci/p）均有值 +0.3

代码可执行性是前提条件：若代码无法运行，主指标自动得 0 分。
```

### 4.4 辅助指标 2：诊断检查点

程序化数值范围检验，不计入主排行榜，用于分析模型失败位置：

```python
def check_diagnostic(agent_output: dict, checkpoint: dict) -> bool:
    val = agent_output.get(checkpoint["cp_id"])
    if val is None:
        return False
    lo, hi = checkpoint["expected_range"]
    return lo <= val <= hi
```

### 4.5 辅助指标 3：分析决策质量

参考 BLADE 的集合匹配方法，程序化评估：

```python
# 协变量选择（集合 F1）
def score_variable_selection(pred_vars: list, gt_vars: list) -> dict:
    pred_set = set(normalize(v) for v in pred_vars)
    gt_set   = set(normalize(v) for v in gt_vars)
    tp = len(pred_set & gt_set)
    fp = len(pred_set - gt_set)
    fn = len(gt_set  - pred_set)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall    = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
    return {"precision": precision, "recall": recall, "f1": f1}

# 统计模型选择（分类匹配）
def score_model_choice(pred_model: str, gt_model: str) -> float:
    model_map = {
        "cox":          ["cox", "cox regression", "cox proportional hazards"],
        "logistic":     ["logistic", "logistic regression"],
        "linear":       ["linear", "ols", "linear regression"],
        "linear_mixed": ["lme", "lmer", "linear mixed", "mixed effects"],
        "ivw":          ["ivw", "inverse variance weighted"],
    }
    def canonicalize(s):
        for k, aliases in model_map.items():
            if any(a in s.lower() for a in aliases):
                return k
        return s.lower()
    return 1.0 if canonicalize(pred_model) == canonicalize(gt_model) else 0.0
```

### 4.6 Track C 特有评估（MR）

```python
# 工具变量数量（数值范围检验）
def score_iv_count(pred_n: int, gt_n: int) -> float:
    ratio = pred_n / gt_n
    return 1.0 if 0.85 <= ratio <= 1.15 else (0.5 if 0.7 <= ratio <= 1.3 else 0.0)

# 因果方向一致性（方向匹配）
def score_causal_direction(pred_or: float, gt_or: float) -> float:
    return 1.0 if (pred_or > 1) == (gt_or > 1) else 0.0

# 多效性检验结论（二值匹配）
def score_pleiotropy(pred_p: float, gt_p: float) -> float:
    return 1.0 if (pred_p < 0.05) == (gt_p < 0.05) else 0.0
```

### 4.7 LLM Judge 使用范围（严格限制）

**仅在以下情况使用，且占总分比例上限 10%：**

当任务要求撰写"局限性分析"或"结果解读"段落时，优先将其转为结构化 MCQ：

```text
示例 MCQ 转化：
  原问题：请分析该研究的主要局限性
  转化后：以下哪项是该研究最主要的局限性？
    A. 样本量不足，统计效能偏低
    B. 观察性设计，无法排除残余混杂    ← 正确答案
    C. 随访时间过短，无法捕捉长期效应
    D. 结局定义不一致
  → 可完全程序化评分
```

若确实无法 MCQ 化，使用 LLM Judge 时：

- 评判模型：GPT-4o
- 每题独立评判 3 次，取多数
- Rubric 中每个评分点均为二值判断（有/无）
- inter-judge 一致性 < 80% 的题目移除

### 4.8 综合评分体系

```text
任务主分
= 数值准确性得分（0-1） × 代码可执行性（0/1，前提条件）

MVP Overall Score
= Track A 均分 × 0.40
+ Track B 均分 × 0.30
+ Track C 均分 × 0.30

Full Version Overall Score（Track D-G 上线后调整权重）
= Track A × 0.25
+ Track B × 0.20
+ Track C × 0.20
+ Track D × 0.15
+ Track E × 0.10
+ Track F × 0.05
+ Track G × 0.05

排行榜展示
├── 主指标：Overall Score
└── 诊断性报告（不计入排名）
    ├── 各 Track 检查点通过率
    ├── 协变量选择 F1
    ├── 模型选择准确率
    └── 代码可执行率
```

---

## 五、评估环境规范

```dockerfile
FROM ubuntu:22.04

# Python 环境
RUN pip install pandas numpy scipy statsmodels lifelines \
    scikit-learn matplotlib seaborn pyarrow rpy2

# R 环境
RUN Rscript -e "install.packages(c(
    'survival', 'TwoSampleMR', 'MendelianRandomization',
    'ieugwasr', 'data.table', 'ggplot2', 'tableone', 'lme4'
))"

# 命令行工具
RUN apt-get install -y plink2

# 资源限制
# CPU：4 核，内存：16 GB
# 时间：45 min（L1-L2）/ 90 min（L3-L4）
# 网络：禁用（--network none，防止检索答案）
```

---

## 六、执行路线图

### 阶段划分

```text
MVP ──────────────────────────────────────────────────────► v1.0 发布
 │                                                            │
 ├── 里程碑 1：基础设施                                        │
 │    ├── Docker 评估环境搭建与验证                             │
 │    ├── 合成数据生成 pipeline（ARF）                          │
 │    ├── 自动评估脚本（数值准确性 + 代码执行）                   │
 │    └── Task Schema 规范定稿                                 │
 │                                                            │
 ├── 里程碑 2：Track A（观察性流行病学）                         │
 │    ├── 文献收集 20 篇，任务设计 15 个（L1×3, L2×7, L3×5）   │
 │    ├── 合成数据生成 + 质量验证                               │
 │    ├── 专家审核 ground truth                                │
 │    └── Pilot 测试（GPT-4o + Claude）                       │
 │                                                            │
 ├── 里程碑 3：Track B（遗传关联）                              │
 │    ├── 文献收集 15 篇，任务设计 12 个                        │
 │    ├── 合成基因型数据生成（hapgen2）                          │
 │    └── 专家审核 + Pilot 测试                                │
 │                                                            │
 ├── 里程碑 4：Track C（MR）                                   │
 │    ├── 文献收集 15 篇，任务设计 12 个                        │
 │    ├── 公开 summary statistics 数据准备（OpenGWAS/Pan-UKBB）│
 │    └── 专家审核 + Pilot 测试                                │
 │                                                            │
 └── 里程碑 5：MVP 集成与发布                                   │
      ├── 三个 Track 联合运行（≥ 5 个模型评测）                  │
      ├── Leaderboard 搭建                                     │
      ├── 人类基线建立（流行病学博士生）                          │
      └── GitHub + HuggingFace 开源发布 ──────────────────────►│


v1.0 ────────────────────────────────────────────────────► v2.0
 │                                                            │
 ├── 里程碑 6：Track D（预测建模 / ML）                         │
 ├── 里程碑 7：Track E（PRS）                                  │
 ├── 里程碑 8：Track F（纵向分析）                              │
 └── 里程碑 9：Track G（多模态整合）─────────────────────────►│
```

### 各里程碑交付物

[Sheet: 里程碑交付物 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=qPVheO]

---

## 七、目标规模

### MVP（v1.0）

[Sheet: MVP规模 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=hb2MQR]

### 完整版（v2.0）

[Sheet: 完整版规模 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=X5YNVH]

### 预期模型表现基线

[Sheet: 预期模型表现基线 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=UQFqQF]

---

## 附录 A：参考工作评估方式总结

[Sheet: 参考工作评估方式总结 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=mZA51Z]

## 附录 B：公开数据来源

[Sheet: 公开数据来源 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=n8Sn11]

## 附录 C：UKB 常用 Field ID 速查

[Sheet: UKB常用FieldID速查 - token=HKSUs4C1QhAIFfttblccVgyKnhe, sheet-id=PVld19]

## 附录 D：关键参考文献

- **BLADE**：Gu et al., EMNLP 2024. Benchmarking Language Model Agents for Data-Driven Science.
- **BixBench**：arXiv 2503.00096. A Comprehensive Benchmark for LLM-based Agents in Computational Biology.
- **ScienceAgentBench**：Chen et al., 2024. Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery.
- **ARF 合成数据**：arXiv 2508.14936. Can synthetic data reproduce real-world findings in epidemiology?
- **UKB 数据资源**：Bycroft et al., Nature 2018. The UK Biobank resource with deep phenotyping and genomic data.