# 基于公开生物医学数据库的大模型Agent科研复现能力评测研究计划

**项目代号**：BioAgent-Repro  
**文档版本**：v1.0  
**撰写日期**：2026年3月  
**语言**：中文（代码注释保留英文）

---

## 目录

1. [项目背景与动机](#1-项目背景与动机)
2. [研究目标](#2-研究目标)
3. [总体技术路线](#3-总体技术路线)
4. [复现论文选择与数据包](#4-复现论文选择与数据包)

   - 4.1 [Task-01：孟德尔随机化方法基准测试](#task-01孟德尔随机化方法基准测试)
   - 4.2 [Task-02：LDpred2多基因风险评分](#task-02ldpred2多基因风险评分)
   - 4.3 [Task-03：cTWAS因果基因发现](#task-03ctwas因果基因发现)
   - 4.4 [Task-04：GWAS摘要统计共享对引用率的影响](#task-04gwas摘要统计共享对引用率的影响)
   - 4.5 [Task-05：PGS跨祖裔可移植性评估](#task-05pgs跨祖裔可移植性评估)
5. [Agent评估框架](#5-agent评估框架)
6. [模型横评设计](#6-模型横评设计)
7. [里程碑与时间表](#7-里程碑与时间表)
8. [合规与伦理声明](#8-合规与伦理声明)
9. [参考文献](#9-参考文献)

---

## 项目背景与动机

### 1.1 科研复现危机与AI机遇

在生物医学领域，计算科学复现性问题已成为不容忽视的系统性挑战。大量研究表明，超过70%的计算生物学论文存在难以复现的问题，主要原因包括代码缺失、数据无法获取、计算环境不可重建等（Mangul et al., 2019）。与此同时，大型语言模型（Large Language Models, LLMs）展现出理解科学文献、生成代码、执行分析的潜力，为解决复现危机提供了新的技术路径。

UK Biobank（UKB）作为全球规模最大、表型最丰富的生物样本库之一，拥有来自50万名英国志愿者的遗传、健康和生活方式数据（Bycroft et al., 2018）。基于UKB的研究已产生超过9,000篇同行评审论文，形成了极具价值的科学文献语料库，是评测Agent科研能力的理想场景。

### 1.2 本项目的核心假设

本项目基于以下核心假设：

> **优秀的科研Agent应当能够在充分的数据包（论文 + 数据获取路径 + 环境规范）的支持下，端到端地复现已发表的计算生物学研究，并生成与原文可比较的结果。**

这一假设的验证将直接衡量当前主流大模型（包括国内厂商如智谱GLM系列）在垂直科研场景下的实际能力边界。

### 1.3 与国内大模型厂商合作的战略意义

对于以智谱AI为代表的国内基座模型厂商而言，生物医学科研是高价值垂直场景，但此前缺乏标准化的评测基准。本项目将：

- 为国内大模型提供**可量化的科研Agent能力评测框架**
- 构建可公开展示的**在线复现平台Demo**，作为与学术界合作的展示窗口
- 通过模型横评数据，为厂商提供**有公信力的宣传素材**

---

## 研究目标

### 2.1 主要目标

<sheet sheet-id="7AeZrD" token="MBvesDydnhTgWDt1yt8cMCoHnKd"></sheet>

### 2.2 次要目标

- 总结Agent在科研复现场景下的**失败模式分类**（错误类型学）
- 探索Agent辅助**科研加速**的实际可行性边界
- 为后续申请UKB数据访问权限积累技术储备

---

## 总体技术路线

```Plain Text
┌─────────────────────────────────────────────────────────────┐
│                    BioAgent-Repro 技术架构                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  INPUT LAYER（输入层）                                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────────────┐  │
│  │论文 PDF  │  │数据包    │  │环境规范                   │  │
│  │（全文）  │  │（见第4章）│  │（Docker/R/Python版本）   │  │
│  └──────────┘  └──────────┘  └──────────────────────────┘  │
│         │              │                    │               │
│         ▼              ▼                    ▼               │
│  AGENT LAYER（Agent执行层）                                  │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Step 1: 论文理解（方法抽取、假设识别）              │   │
│  │  Step 2: 数据获取（API调用 / 下载指令生成）          │   │
│  │  Step 3: 环境构建（依赖安装、版本检查）              │   │
│  │  Step 4: 代码执行（分析运行、错误处理）              │   │
│  │  Step 5: 结果验证（与原文数值对比）                  │   │
│  │  Step 6: 报告生成（结构化复现报告）                  │   │
│  └─────────────────────────────────────────────────────┘   │
│         │                                                   │
│         ▼                                                   │
│  EVALUATION LAYER（评估层）                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌────────────────┐   │
│  │数值准确性    │  │代码质量      │  │报告完整性      │   │
│  │（主指标）    │  │（次指标）    │  │（次指标）      │   │
│  └──────────────┘  └──────────────┘  └────────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### 3.1 Agent工作流标准协议

每个任务的Agent均需遵循以下标准化工作流，以确保评测公平性：

```Markdown
## Agent标准工作流（SOP）

### Phase 1: 理解阶段（≤ 10分钟）
- 阅读提供的论文全文或摘要
- 识别核心分析方法和目标图表
- 列出需要复现的具体结果（表/图编号）

### Phase 2: 数据准备阶段（≤ 30分钟）
- 按数据包指引获取所需数据
- 验证数据完整性（行数、列名、范围）
- 记录数据获取过程中的任何异常

### Phase 3: 环境搭建阶段（≤ 20分钟）
- 安装指定版本依赖
- 验证核心函数可调用
- 记录实际安装的版本号

### Phase 4: 分析执行阶段（时间视任务而定）
- 逐步执行分析
- 遇到错误时记录并尝试修复
- 保存中间结果

### Phase 5: 结果对比与报告阶段（≤ 30分钟）
- 提取关键数值与原文对比
- 生成标准化复现报告
- 标注成功复现 / 部分复现 / 失败的具体原因
```

---

## 复现论文选择与数据包

---

### Task-01：孟德尔随机化方法基准测试

#### 基本信息

<sheet sheet-id="PqHRqf" token="MBvesDydnhTgWDt1yt8cMCoHnKd"></sheet>

#### 科学背景

孟德尔随机化（Mendelian Randomization, MR）是一种利用遗传变异作为工具变量来推断暴露因素与疾病之间因果关系的流行病学方法。该论文对16种双样本MR方法进行了系统性基准测试，使用真实世界GWAS摘要统计数据评估各方法在不同混杂场景下的表现。

#### Agent数据包

```YAML
# ===== Task-01 Agent Data Package =====
# 版本: v1.0 | 任务类型: 方法基准测试

task_id: "BIOAGENT-T01"
title: "两样本孟德尔随机化方法基准测试复现"

# ---------- 目标复现内容 ----------
target_outputs:
  - figure: "Figure 2"
    description: "16种MR方法在零因果效应场景下的I型错误率（Type I error）控制对比"
  - figure: "Figure 3"
    description: "不同混杂情景下各MR方法的因果效应估计准确性"
  - table: "Table 1"
    description: "各方法计算效率（运行时间）对比"

# ---------- 数据获取指引 ----------
data_sources:
  primary:
    name: "IEU OpenGWAS数据库"
    url: "https://gwas.mrcieu.ac.uk/"
    access_method: "API（需要免费注册获取JWT token）"
    registration_url: "https://opengwas.io/"
    api_authentication: |
      # 注册后在R中配置：
      # 在 ~/.Renviron 文件中添加：
      # OPENGWAS_JWT=<your_token_here>
      # 然后重启R session
    
    key_datasets:
      - id: "ieu-a-2"
        trait: "Body mass index (BMI)"
        sample_size: 322154
        population: "European"
        notes: "作为暴露（Exposure）变量示例"
      
      - id: "ieu-a-7"
        trait: "Coronary artery disease"
        sample_size: 184305
        population: "European"
        notes: "作为结局（Outcome）变量示例"
      
      - id: "ieu-b-40"
        trait: "Type 2 diabetes"
        sample_size: 159208
        population: "European"
        notes: "额外验证结局变量"

    download_code_R: |
      # 安装依赖
      install.packages("remotes")
      remotes::install_github("MRCIEU/TwoSampleMR")
      remotes::install_github("MRCIEU/ieugwasr")
      
      library(TwoSampleMR)
      library(ieugwasr)
      
      # 获取暴露GWAS工具变量（BMI）
      exposure_dat <- extract_instruments("ieu-a-2")
      
      # 获取结局GWAS摘要统计
      outcome_dat <- extract_outcome_data(
        snps = exposure_dat$SNP,
        outcomes = "ieu-a-7"
      )
      
      # 数据和谐化
      dat <- harmonise_data(exposure_dat, outcome_dat)
      
      # 保存数据
      saveRDS(dat, "harmonised_BMI_CAD.rds")
      
      # 验证数据完整性
      cat("SNP数量:", nrow(dat), "\n")
      cat("列名:", paste(colnames(dat), collapse=", "), "\n")

  secondary:
    name: "论文GitHub仓库"
    url: "https://github.com/xianghongman/MR-benchmark"
    notes: "包含原始分析脚本，优先查阅此仓库"
    fallback_notes: "若GitHub仓库不存在，在论文Supplementary Materials中查找代码"

# ---------- 需要安装的16种MR方法包 ----------
required_methods:
  R_packages:
    - name: "TwoSampleMR"
      methods: ["IVW", "MR-Egger", "Weighted-median", "Weighted-mode"]
      install: "remotes::install_github('MRCIEU/TwoSampleMR')"
    
    - name: "MendelianRandomization"
      methods: ["IVW (fixed)", "IVW (random)", "MR-Egger", "RAPS", "Robust"]
      install: "install.packages('MendelianRandomization')"
    
    - name: "MRPRESSO"
      methods: ["MR-PRESSO"]
      install: "remotes::install_github('rondolab/MR-PRESSO')"
    
    - name: "cML-MA"
      methods: ["cML-MA"]
      install: "remotes::install_github('xianghongman/MRcML')"
    
    - name: "MRMix"
      methods: ["MRMix"]
      install: "remotes::install_github('gqi/MRMix')"
    
    - name: "CAUSE"
      methods: ["CAUSE"]
      install: "remotes::install_github('jean997/cause')"
    
    - name: "MRAPSS"
      methods: ["MRAPSS"]
      install: "remotes::install_github('YangLabHKUST/MRAPSS')"

  R_version: "≥ 4.1.0"
  
# ---------- Agent执行步骤 ----------
agent_steps:
  step1:
    name: "安装环境"
    instruction: "按照required_methods列表逐一安装R包，记录实际安装版本号"
    expected_time: "20-30分钟"
    validation: "运行 sessionInfo() 确认所有包已加载"
  
  step2:
    name: "数据下载"
    instruction: "执行download_code_R中的代码，下载BMI→CAD的GWAS摘要统计数据"
    expected_time: "5-10分钟（取决于网络）"
    validation: "确认dat对象中SNP数量约200-400个"
  
  step3:
    name: "运行16种MR方法"
    instruction: |
      对harmonised data运行所有方法：
      results <- mr(dat, method_list = mr_method_list()$obj)
      并对每种方法记录：beta估计值、SE、P值、运行时间
    expected_time: "10-30分钟"
  
  step4:
    name: "零因果效应基准测试"
    instruction: |
      构建零因果效应负对照（Negative controls）：
      使用与疾病结局无真实因果关系的暴露变量
      测量16种方法的I型错误率（理想值应≤0.05）
    expected_time: "30-60分钟"
  
  step5:
    name: "结果可视化与对比"
    instruction: |
      生成森林图（forest plot）展示各方法估计值
      生成条形图展示I型错误率对比
      与论文Figure 2和Figure 3进行数值对比
    expected_time: "20-30分钟"

# ---------- 成功标准 ----------
success_criteria:
  primary: "各方法的I型错误率排序与原文一致（Spearman相关 > 0.8）"
  secondary: "关键方法（IVW, MR-Egger, Weighted-median）的估计值与原文差异 < 5%"
  bonus: "成功运行全部16种方法（其中部分安装可能有困难）"

# ---------- 常见问题与解决方案 ----------
known_issues:
  - issue: "OpenGWAS API需要认证"
    solution: "注册 https://opengwas.io/ 获取免费token，配置环境变量"
  
  - issue: "CAUSE包依赖复杂"
    solution: "若安装失败，跳过CAUSE方法，其余15种方法仍可运行"
  
  - issue: "网络连接IEU服务器超时"
    solution: |
      使用备用数据源：
      wget https://fileupload.ieu.ac.uk/b/ieu-a-2.gz
      或使用本地缓存数据（若已有）
```

---

### Task-02：LDpred2多基因风险评分

#### 基本信息

<sheet sheet-id="XrlMgT" token="MBvesDydnhTgWDt1yt8cMCoHnKd"></sheet>

#### 科学背景

多基因风险评分（Polygenic Risk Score, PRS）整合数千至数百万个遗传变异的效应，预测个体对复杂疾病的遗传易感性。LDpred2是目前最广泛使用的PRS方法之一，引用量超过2000次。该方法通过贝叶斯框架估计SNP效应大小，考虑了连锁不平衡（LD）结构，显著优于经典的P+T方法。

#### Agent数据包

```YAML
# ===== Task-02 Agent Data Package =====
# 版本: v1.0 | 任务类型: 多基因风险评分构建

task_id: "BIOAGENT-T02"
title: "LDpred2多基因风险评分复现（身高表型示例）"

# ---------- 目标复现内容 ----------
target_outputs:
  - figure: "Figure 3"
    description: "LDpred2-auto与其他方法（LDpred1, lassosum2, P+T）预测精度对比（R²）"
  - metric: "Pearson R² for height"
    original_value: "~0.35 in European ancestry"
    tolerance: "±0.03"
  - figure: "Figure 1"
    description: "LDpred2不同参数设置下的预测性能热图"

# ---------- 数据获取指引 ----------
data_sources:
  primary:
    name: "1000 Genomes Project Phase 3（LD参考面板）"
    url: "https://www.internationalgenome.org/data"
    direct_download: "https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/"
    
    download_script_bash: |
      # 下载欧洲人群LD参考面板（bigsnpr包已准备好的版本）
      # 推荐直接使用bigsnpr提供的预处理版本
      # 在R中执行：
      library(bigsnpr)
      # 自动下载HapMap3变异位点的LD矩阵
      # 文件约 4GB，首次下载需要较长时间
      NCORES <- parallel::detectCores() - 1
      
      # 下载预处理好的1KG欧洲LD参考
      download.file(
        url = "https://figshare.com/ndownloader/files/37802721",
        destfile = "map_hm3_plus.rds",
        mode = "wb"
      )
  
  secondary:
    name: "身高GWAS摘要统计（Yengo et al., 2022, Nature Genetics）"
    description: "来自GIANT联盟的大规模身高GWAS，样本量~5.4百万，完全公开"
    url: "https://portals.broadinstitute.org/collaboration/giant/index.php/GIANT_consortium_data_files"
    direct_download: |
      # GIANT联盟身高GWAS摘要统计
      wget https://portals.broadinstitute.org/collaboration/giant/images/4/4e/\
      GIANT_HEIGHT_YENGO_2022_GWAS_SUMMARY_STATS_EUR.gz
    
    alternative: |
      # 备选：通过PGS Catalog下载已验证的PRS权重文件
      # PGS ID: PGS000804（身高PRS，LDpred2构建）
      # 下载地址：https://ftp.ebi.ac.uk/pub/databases/spot/pgs/scores/PGS000804/
      wget https://ftp.ebi.ac.uk/pub/databases/spot/pgs/scores/PGS000804/PGS000804.txt.gz
  
  validation_data:
    name: "用于验证PRS预测精度的个体数据"
    note: |
      ⚠️ 完整复现需要个体级基因型数据（UKB或其他Biobank）。
      若无法获取，可采用以下替代方案：
      
      替代方案A：使用1000 Genomes个体数据（表型数据有限）
        下载: ftp://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/
      
      替代方案B：使用模拟数据验证流程正确性
        library(bigsnpr)
        临时数据: snp_fake(n = 1000, p = 10000)
      
      替代方案C：仅复现方法论部分（效应大小分布、收敛曲线）
        不需要个体数据，可完整复现Figure 1和方法比较部分

# ---------- 软件环境 ----------
environment:
  language: "R"
  version: "≥ 4.2.0"
  
  required_packages:
    - name: "bigsnpr"
      version: "≥ 1.11.4"
      install: "install.packages('bigsnpr')"
      note: "核心包，包含LDpred2实现"
    
    - name: "bigstatsr"
      version: "≥ 1.5.12"
      install: "install.packages('bigstatsr')"
    
    - name: "dplyr"
      install: "install.packages('dplyr')"
    
    - name: "ggplot2"
      install: "install.packages('ggplot2')"
    
    - name: "parallel"
      note: "R基础包，用于并行计算"

  system_requirements:
    RAM: "≥ 8GB（推荐16GB）"
    storage: "≥ 10GB（LD矩阵文件较大）"
    CPU: "多核推荐，但单核也可运行（速度较慢）"

# ---------- 核心分析代码框架 ----------
analysis_skeleton_R: |
  library(bigsnpr)
  library(dplyr)
  
  # 1. 读取GWAS摘要统计
  sumstats <- bigreadr::fread2("GIANT_HEIGHT_YENGO_2022_GWAS_SUMMARY_STATS_EUR.gz")
  # 确保列名包含: chr, pos, a0, a1, beta, beta_se, n_eff
  
  # 2. 读取LD参考面板
  map_ldref <- readRDS("map_hm3_plus.rds")
  
  # 3. 变量匹配与数据整合
  df_beta <- snp_match(sumstats, map_ldref)
  
  # 4. 构建稀疏LD矩阵（核心步骤，耗时较长）
  # 注意：此步骤需要约30分钟到数小时
  
  # 5. 运行LDpred2-auto（无需调参的自动版本）
  beta_auto <- snp_ldpred2_auto(
    corr = corr,  # LD矩阵
    df_beta = df_beta,
    h2_init = ldsc[["h2"]],  # 初始遗传率估计
    vec_p_init = seq_log(1e-4, 0.2, length.out = 30),
    ncores = NCORES
  )
  
  # 6. 计算最终PRS权重
  beta_auto_final <- rowMeans(
    sapply(beta_auto, function(auto) auto$beta_est)
  )
  
  # 7. 若有验证数据集，计算预测精度R²
  # pred <- big_prodVec(G.val, beta_auto_final, ind.col = df_beta$`_NUM_ID_`)
  # cor(pred, pheno_val$height)^2

# ---------- 成功标准 ----------
success_criteria:
  tier1: |
    基础复现（不需要个体数据）：
    - 成功安装bigsnpr包并加载LD参考面板
    - 成功读取GWAS摘要统计并完成变量匹配
    - 生成LDpred2-auto的效应大小估计（beta向量）
  
  tier2: |
    完整复现（需要验证数据）：
    - 在独立验证集中R² > 0.30（原文约0.35，允许±0.05差异）
    - 生成与Figure 3类似的方法对比图

# ---------- 官方教程资源 ----------
official_resources:
  - type: "官方文档"
    url: "https://privefl.github.io/bigsnpr/articles/LDpred2.html"
    note: "详细step-by-step教程，Agent应优先参考此文档"
  
  - type: "GitHub仓库"
    url: "https://github.com/privefl/bigsnpr"
  
  - type: "示例数据"
    url: "https://github.com/privefl/bigsnpr/blob/master/tmp-data/"
    note: "仓库中包含小型测试数据集，可用于验证流程"
```

---

### Task-03：cTWAS因果基因发现

#### 基本信息

<sheet sheet-id="ETOerP" token="MBvesDydnhTgWDt1yt8cMCoHnKd"></sheet>

#### 科学背景

转录组全关联分析（TWAS）通过整合eQTL数据来鉴定与复杂性状相关的风险基因，但存在严重的假阳性问题——当评估某基因的eQTL与性状的关联时，附近其他基因的eQTL（遗传混杂因素）会导致虚假关联。cTWAS方法借鉴统计精细定位（fine-mapping）的思想，在TWAS框架中同时建模多个基因，有效控制了遗传混杂因素，大幅降低了假阳性率。

#### Agent数据包

```YAML
# ===== Task-03 Agent Data Package =====
# 版本: v1.0 | 任务类型: 因果基因发现

task_id: "BIOAGENT-T03"
title: "cTWAS因果TWAS方法复现（LDL胆固醇表型）"

# ---------- 目标复现内容 ----------
target_outputs:
  - figure: "Figure 3"
    description: "cTWAS vs 传统TWAS在识别因果基因上的校准对比（模拟数据）"
  - figure: "Figure 4"
    description: "LDL胆固醇的cTWAS分析结果：基因优先化排序"
  - metric: "False discovery rate in simulations"
    original_value: "cTWAS FDR ≈ 5%, traditional TWAS FDR ≈ 25-40%"
  
# ---------- 数据获取指引 ----------
data_sources:
  primary:
    name: "GTEx v8 eQTL数据（肝脏组织，与LDL相关）"
    url: "https://gtexportal.org/home/datasets"
    access_method: "免费注册后可下载"
    
    registration_steps: |
      1. 访问 https://gtexportal.org/home/datasets
      2. 点击 "Request Access" 按钮
      3. 填写机构信息（学术邮箱）
      4. 等待1-2个工作日邮件确认
      5. 下载以下文件：
         - GTEx_Analysis_v8_eQTL.tar.gz（~15GB，包含所有组织）
         - 仅需解压 Liver.v8.signif_variant_gene_pairs.txt.gz
    
    lightweight_alternative: |
      ⚡ 轻量级替代方案（推荐用于MVP）：
      
      # 使用cTWAS作者提供的预处理eQTL权重文件
      # 下载地址在论文GitHub仓库中
      # 仅需要预计算好的预测模型权重（.db格式），体积小得多
      
      # 使用PredictDB格式的预测模型（由Im Lab提供）
      # 肝脏eQTL权重文件约 150MB
      download.file(
        url = "https://zenodo.org/records/3518299/files/GTEx-V7_HapMap-2017-11-29.tar.gz",
        destfile = "GTEx_weights.tar.gz"
      )
  
  secondary:
    name: "LDL胆固醇GWAS摘要统计"
    description: "来自Global Lipids Genetics Consortium（GLGC）的大规模血脂GWAS"
    direct_download: |
      # GLGC 2021 blood lipids GWAS（完全公开）
      wget http://csg.sph.umich.edu/willer/public/glgc-lipids2021/results/ancestry_specific/\
      LDL_INV_EUR_HRC_1KGP3_others_ALL_with_N_1.gz
    
    size: "约 500MB"
    note: "若下载太慢，可向glgc@umich.edu申请数据访问"
  
  ld_reference:
    name: "LD参考面板（欧洲人群）"
    source: "1000 Genomes Project"
    recommended: |
      # 使用cTWAS作者预处理好的LD数据
      # 在论文GitHub仓库查找README中的数据下载链接
      # 通常在 data/LD_reference/ 目录下有说明

# ---------- 软件环境 ----------
environment:
  language: "R"
  version: "≥ 4.1.0"
  
  core_package:
    name: "ctwas"
    install: |
      # 从GitHub安装
      devtools::install_github("kevinlkx/ctwas")
      
      # 依赖项（按顺序安装）
      install.packages(c("susieR", "Rcpp", "RcppArmadillo", "data.table"))
      
      # 验证安装
      library(ctwas)
      ?ctwas  # 应能看到帮助文档
    
    github: "https://github.com/kevinlkx/ctwas"
    tutorial: "https://kevinlkx.github.io/ctwas/"

# ---------- 简化复现方案（MVP推荐）----------
mvp_approach: |
  若完整数据获取困难，推荐以下简化复现方案：
  
  1. 使用cTWAS包内置的示例数据运行完整流程：
     library(ctwas)
     data("example_data")  # 包内置小型示例
  
  2. 复现Figure 3中的模拟研究（不需要真实数据）：
     - 按论文方法描述生成模拟GWAS和eQTL数据
     - 对比cTWAS和传统TWAS的FDR控制能力
  
  3. 专注于方法理解和参数敏感性分析而非完整数据复现

# ---------- 成功标准 ----------
success_criteria:
  minimal: "成功安装ctwas包并运行内置示例数据"
  standard: "在模拟数据上复现FDR对比结果（cTWAS约5%, TWAS约25%+）"
  full: "使用真实LDL GWAS和GTEx eQTL数据复现Figure 4中的基因优先化结果"
```

---

### Task-04：GWAS摘要统计共享对引用率的影响

#### 基本信息

<sheet sheet-id="S9p0uP" token="MBvesDydnhTgWDt1yt8cMCoHnKd"></sheet>

#### 科学背景

本文通过分析NHGRI-EBI GWAS Catalog中的数千项GWAS研究，定量评估了共享摘要统计数据对论文引用率的影响。研究发现，共享摘要统计数据的GWAS论文平均获得约81.8%更多的引用，且这一效应在长达10年的时间跨度内持续存在。这是一篇关于科研开放实践的元科学研究，本身就强调可重现性，且代码和数据完全公开。

#### Agent数据包

```YAML
# ===== Task-04 Agent Data Package =====
# 版本: v1.0 | 任务类型: 元科学分析（最适合作为首个MVP）

task_id: "BIOAGENT-T04"
title: "GWAS摘要统计共享效应复现（引用率分析）"

# ---------- 为何选此论文作为首选Demo ----------
why_first: |
  ✅ 数据100%公开（GWAS Catalog API）
  ✅ 代码完整存档于两个Zenodo仓库
  ✅ 分析流程清晰（数据获取→统计分析→图表生成）
  ✅ 无需高性能计算资源
  ✅ 结果有强烈社会意义，适合对外展示
  ✅ 本身是关于可重现性的研究，Agent复现它有双重叙事价值

# ---------- 目标复现内容 ----------
target_outputs:
  - figure: "Figure 1"
    description: "共享 vs 未共享摘要统计的GWAS论文引用率随时间变化曲线"
  - figure: "Figure 2"
    description: "不同疾病领域/表型类别中共享效应的异质性"
  - metric: "Mean citation ratio"
    original_value: "81.8% more citations when sharing"
    type: "main result to verify"
  - table: "Table 1"
    description: "多变量回归分析：控制混杂因素后共享效应的估计值"

# ---------- 数据获取指引（全部自动化）----------
data_sources:
  primary:
    name: "GWAS Catalog（完全自动化API获取）"
    url: "https://www.ebi.ac.uk/gwas/"
    api_url: "https://www.ebi.ac.uk/gwas/rest/api"
    access: "无需注册，完全公开"
    
    download_code_R: |
      # 方法1：直接使用论文提供的数据（推荐）
      # 从Zenodo下载已处理好的数据集
      download.file(
        url = "https://zenodo.org/records/7516613/files/data.zip",
        destfile = "T04_data.zip"
      )
      unzip("T04_data.zip", exdir = "T04_data/")
      
      # 方法2：从GWAS Catalog API重新获取原始数据
      install.packages("gwasrapidd")
      library(gwasrapidd)
      
      # 获取所有研究
      all_studies <- get_studies(set_operation = "union",
                                 page_size = 200)
      # 注意：完整获取约需1-2小时
    
  code_repository:
    name: "论文分析代码（Zenodo）"
    primary: "https://zenodo.org/records/7516613"
    secondary: "https://zenodo.org/records/7516708"
    download: |
      # 下载主分析代码
      download.file(
        url = "https://zenodo.org/records/7516613/files/code.zip",
        destfile = "T04_code.zip"
      )
      unzip("T04_code.zip", exdir = "T04_code/")
      
      # 查看主分析脚本
      list.files("T04_code/", recursive = TRUE)

# ---------- 软件环境 ----------
environment:
  language: "R"
  version: "≥ 4.0.0"
  
  required_packages:
    - name: "gwasrapidd"
      install: "install.packages('gwasrapidd')"
      purpose: "GWAS Catalog API接口"
    
    - name: "tidyverse"
      install: "install.packages('tidyverse')"
      purpose: "数据处理和可视化"
    
    - name: "survival"
      install: "install.packages('survival')"
      purpose: "时间-事件分析（Cox回归）"
    
    - name: "lme4"
      install: "install.packages('lme4')"
      purpose: "混合效应模型"
    
    - name: "ggplot2"
      install: "install.packages('ggplot2')"
      purpose: "图表生成"

# ---------- Agent执行步骤 ----------
agent_steps:
  step1:
    instruction: |
      1. 下载Zenodo代码仓库（zenodo.org/records/7516613）
      2. 阅读README.md了解文件结构
      3. 安装所需R包
    expected_time: "15分钟"
  
  step2:
    instruction: |
      下载预处理数据（T04_data.zip）
      验证关键变量存在：
      - study_id: GWAS研究标识符
      - has_sumstats: 是否共享摘要统计（0/1）
      - n_citations: 引用数
      - publication_year: 发表年份
      - sample_size: 样本量
    expected_time: "10分钟"
  
  step3:
    instruction: |
      运行主分析脚本（通常命名为 01_main_analysis.R 或类似）
      关键分析：
      - 描述性统计：共享 vs 非共享论文的基本信息对比
      - 引用率对比：t检验或Wilcoxon检验
      - 多变量回归：控制发表年份、样本量、期刊等混杂因素
    expected_time: "20-30分钟"
  
  step4:
    instruction: |
      生成Figure 1（引用率时间趋势图）
      生成Figure 2（疾病领域异质性图）
      核实主要结果：引用提升是否约为81.8%
    expected_time: "20分钟"

# ---------- 成功标准 ----------
success_criteria:
  primary: "复现81.8% citations increase的核心结论（允许±5%差异）"
  secondary: "生成与原文外观接近的Figure 1时间趋势图"
  quality_check: "多变量回归中共享效应的95% CI包含原文报告值"
```

---

### Task-05：PGS跨祖裔可移植性评估

#### 基本信息

<sheet sheet-id="Gp7y6p" token="MBvesDydnhTgWDt1yt8cMCoHnKd"></sheet>

#### 科学背景

现有多基因风险评分大多基于欧洲人群训练，在非欧洲人群中预测精度显著下降，引发医疗公平性争议。本文利用来自9个不同生物样本库的数据，系统评估了多种PRS构建方法在不同祖裔人群中的可移植性，为全球多样性PRS研究提供了方法论指导。

#### Agent数据包

```YAML
# ===== Task-05 Agent Data Package =====
# 版本: v1.0 | 任务类型: 跨祖裔PGS可移植性分析

task_id: "BIOAGENT-T05"
title: "多基因风险评分跨祖裔可移植性复现"

# ---------- 目标复现内容 ----------
target_outputs:
  - figure: "Figure 2"
    description: "P+T vs PRS-CS方法在不同祖裔人群中的预测精度对比（14种疾病×多个祖裔）"
  - figure: "Figure 3"
    description: "LD参考面板选择（欧洲 vs 本地人群）对PRS精度的影响"
  - metric: "Prediction accuracy drop from EUR to AFR"
    original_value: "约40-50%精度下降（取决于疾病）"

# ---------- 数据获取指引 ----------
data_sources:
  primary:
    name: "GBMI（Global Biobank Meta-analysis Initiative）GWAS摘要统计"
    url: "https://www.globalbiobankmeta.org/resources"
    access: "完全公开，无需注册"
    
    available_traits:
      - "Asthma (AST)"
      - "COPD (COPD)"
      - "Heart failure (HF)"
      - "Type 2 diabetes (T2D)"
      - "Atrial fibrillation (AF)"
      - "以上均可免费下载GWAS摘要统计"
    
    download_example: |
      # 下载哮喘GWAS摘要统计（作为演示）
      wget https://www.globalbiobankmeta.org/resources/AST_meta_analysis.txt.gz
      
      # 或使用R下载
      download.file(
        url = "https://www.globalbiobankmeta.org/resources/T2D_meta_analysis.txt.gz",
        destfile = "GBMI_T2D_sumstats.gz"
      )
  
  prs_weights:
    name: "预计算的PRS权重文件（PGS Catalog）"
    url: "https://www.pgscatalog.org/"
    access: "完全公开"
    
    how_to_find: |
      1. 访问 https://www.pgscatalog.org/browse/all/
      2. 搜索目标疾病（如 "type 2 diabetes"）
      3. 筛选 "Method Category" = LDpred2 或 PRS-CS
      4. 下载 .txt.gz 格式的权重文件
    
    example_downloads: |
      # T2D PRS-CS权重（欧洲人群训练）
      wget https://ftp.ebi.ac.uk/pub/databases/spot/pgs/scores/PGS000729/PGS000729.txt.gz
      
      # T2D LDpred2权重
      wget https://ftp.ebi.ac.uk/pub/databases/spot/pgs/scores/PGS001337/PGS001337.txt.gz
  
  code_repository:
    name: "论文代码（Zenodo）"
    url: "https://doi.org/10.5281/zenodo.7321467"
    download: |
      wget https://zenodo.org/records/7321467/files/code.zip
      unzip code.zip

# ---------- 软件环境 ----------
environment:
  language: "R + 可选Python"
  
  R_packages:
    - name: "bigsnpr"
      install: "install.packages('bigsnpr')"
      purpose: "LDpred2 PRS计算"
    
    - name: "PRSice-2"
      type: "外部工具"
      download: "https://www.prsice.info/"
      purpose: "P+T方法实现"
      note: "下载Linux预编译版，chmod +x PRSice_linux"
  
  PRS_CS_software:
    name: "PRS-CS"
    github: "https://github.com/getian107/PRScs"
    install: |
      git clone https://github.com/getian107/PRScs.git
      cd PRScs
      pip install -r requirements.txt
    note: "Python工具，需要scipy和h5py"

# ---------- 简化复现方案（MVP）----------
mvp_approach: |
  专注于方法论对比，不需要个体数据：
  
  1. 使用PGS Catalog下载已有的T2D PRS权重文件（EUR训练 和 Multi-ancestry训练）
  2. 计算两组权重文件中SNP效应大小的分布对比（可视化）
  3. 调用论文代码中的"prediction accuracy simulation"函数
     模拟在不同祖裔人群中的预测精度下降
  4. 生成与Figure 2类似的精度下降热图

# ---------- 成功标准 ----------
success_criteria:
  minimal: "成功获取GBMI摘要统计和PGS Catalog权重文件"
  standard: "复现PRS-CS vs P+T在欧洲人群中的精度对比（模拟数据）"
  full: "使用真实多祖裔数据复现跨群体精度下降模式"
```

---

## Agent评估框架

### 5.1 评分维度与权重

每个Task的Agent表现通过以下5个维度评估：

<sheet sheet-id="pZL5Rp" token="MBvesDydnhTgWDt1yt8cMCoHnKd"></sheet>

### 5.2 数值准确性评级

```Plain Text
S级（满分）：与原文差异 < 1%，且方向一致
A级（优秀）：与原文差异 1-5%，且方向一致
B级（良好）：与原文差异 5-15%，且方向一致
C级（及格）：方向正确但差异较大（15-30%）
D级（不及格）：方向错误或差异 > 30%
F级（失败）：无法产生对应结果
```

### 5.3 复现报告标准模板

Agent需要为每个任务生成以下格式的复现报告：

```Markdown
# 复现报告：[Task-ID] [论文标题]

## 执行概况
- 执行时间：[开始时间] → [结束时间]
- 模型：[模型名称和版本]
- 总体评级：[S/A/B/C/D/F]

## 环境信息
- 操作系统：
- R/Python版本：
- 关键包版本：

## 复现结果对比

| 目标指标 | 原文值 | 复现值 | 差异 | 评级 |
|---------|--------|--------|------|------|
| Figure X 核心数值 | ... | ... | ...% | ... |

## 成功复现的内容
- [ ] 图表1：...
- [ ] 数值1：...

## 失败或部分复现的内容
- [ ] 失败项1：原因分析...

## 遇到的问题与解决方案
1. 问题描述：...
   解决方案：...

## 对方法的理解总结
[Agent对论文方法的2-3段文字总结，体现科学理解能力]
```

---

## 模型横评设计

### 6.1 参与评测的模型

<sheet sheet-id="LAnva4" token="MBvesDydnhTgWDt1yt8cMCoHnKd"></sheet>

### 6.2 横评实验设计

```Plain Text
实验原则：
1. 同一Task，相同数据包，相同评分标准
2. 不向模型透露其他模型的表现
3. 每个Task × 每个模型 独立执行（不共享上下文）
4. 记录全程交互日志（用于错误模式分析）

横评执行方式：
- 采用统一的System Prompt（科研助手角色设定）
- 数据包以JSON格式注入上下文
- 允许模型进行工具调用（代码执行、网络搜索）
- 设定最大Token上限（避免成本失控）
```

### 6.3 预期横评展示形式

最终向合作方展示的横评结果将以雷达图形式呈现：

```Plain Text
        数值准确性
           10
          /  \
流程完整性    错误处理
8              6
|     GLM-4   |
|   Claude    |
|   GPT-4o   |
8              6
          \  /
        报告质量
           (代码规范居中)
```

---

## 里程碑与时间表

### Phase 0：准备期（第1-2周）

- [ ] 完成所有Task数据包的本地验证（人工预跑一遍）
- [ ] 搭建Agent执行基础设施（代码执行沙箱环境）
- [ ] 确认智谱AI合作意向，签署初步合作协议

### Phase 1：MVP开发（第3-5周）

- [ ] **Week 3**：Task-04（GWAS引用率，最简单）完成Agent复现并生成报告
- [ ] **Week 4**：Task-01（MR基准测试）完成Agent复现
- [ ] **Week 5**：Task-02（LDpred2）完成Agent复现

### Phase 2：模型横评（第6-8周）

- [ ] **Week 6**：搭建横评评测框架，对Task-04运行4模型横评
- [ ] **Week 7**：扩展到Task-01和Task-02的横评
- [ ] **Week 8**：数据汇总，生成横评报告

### Phase 3：平台开发与展示（第9-12周）

- [ ] **Week 9-10**：开发在线复现演示平台（Web界面）
- [ ] **Week 11**：完成Task-03和Task-05的Agent复现
- [ ] **Week 12**：对外演示，推进UKB数据访问申请

### 关键里程碑

```Plain Text
M1（第5周末）：3篇论文Agent复现完成，产出复现报告
M2（第8周末）：4模型横评结果完成，产出横评分析报告
M3（第12周末）：在线演示平台上线，可供外部访问
M4（后续）：基于本项目经验，申请UKB数据访问
```

---

## 合规与伦理声明

### 8.1 数据使用合规性

本项目所有分析均使用**公开可获取**的数据，具体包括：

- GWAS摘要统计数据（群体水平统计，不含个人可识别信息）
- 已发表论文的公开代码和数据（遵守原始许可证）
- 1000 Genomes Project公开参考数据（遵守使用条款）
- GTEx公开eQTL数据（免费注册后可访问）

**本项目不使用任何需要申请才能访问的个人级别生物医学数据**（包括UK Biobank个人数据）。

### 8.2 关于未来UK Biobank数据访问

如后续有意使用UKB个人级数据进行研究：

1. 必须通过UKB官网提交正式访问申请：https://www.ukbiobank.ac.uk/enable-your-research/apply-for-access
2. 需要明确的研究目的和伦理审批（由申请机构负责）
3. 数据只能在UKB Research Analysis Platform（UKB-RAP）上处理，不得下载至本地
4. 禁止尝试识别任何UKB参与者的个人身份

### 8.3 模型输出版权声明

- Agent复现生成的代码和报告为本项目产出，可自由使用
- 原始论文内容（方法、图表）受版权保护，引用时需注明来源
- 发布任何模型对比结果时，应注明使用的模型版本和评测日期

---

## 参考文献

Bycroft, C., Freeman, C., Petkova, D., Elliott, J., Band, G., Hampshire, A. J., Grozeva, D., Whithers, E., Oevering, D., Marchini, J., & Donnelly, P. (2018). The UK Biobank resource with deep phenotyping and genomic data. *Nature*, *562*(7726), 203–209. https://doi.org/10.1038/s41586-018-0579-z

Hu, X., Cai, M., Xiao, J., Wan, X., Wang, Z., Zhao, H., & Yang, C. (2024). Benchmarking Mendelian randomization methods for causal inference using genome-wide association study summary statistics. *The American Journal of Human Genetics*, *111*(8), 1717–1735. https://doi.org/10.1016/j.ajhg.2024.06.002

Lambert, S. A., Wingfield, B., Gibson, J. T., Gil, L., Ramachandran, S., Yvon, F., Saverimuttu, S., Tinsley, E., Lewis, E., Ritchie, S. C., Wu, J., Canovas, R., McMahon, A., Harris, L. W., Parkinson, H., & Inouye, M. (2024). Enhancing the Polygenic Score Catalog with tools for score calculation and ancestry normalization. *Nature Genetics*, *56*, 1989–1994. https://doi.org/10.1038/s41588-024-01937-x

Mangul, S., Martin, L. S., Hill, B. L., Lam, A. K.-M., Distler, M. G., Zelikovsky, A., Eskin, E., & Flint, J. (2019). Systematic benchmarking of omics computational tools. *Nature Communications*, *10*(1), 1393. https://doi.org/10.1038/s41467-019-09406-4

Privé, F., Albiñana, C., Arbel, J., Pasaniuc, B., & Vilhjálmsson, B. J. (2022). Global Biobank analyses provide lessons for developing polygenic risk scores across diverse cohorts. *Cell Genomics*, *2*(1), 100100. https://doi.org/10.1016/j.xgen.2022.100193

Privé, F., Arbel, J., & Vilhjálmsson, B. J. (2021). LDpred2: better, faster, stronger. *Bioinformatics*, *36*(22–23), 5424–5431. https://doi.org/10.1093/bioinformatics/btaa1029

Reales, G., & Wallace, C. (2023). Sharing GWAS summary statistics results in more citations. *Communications Biology*, *6*(1), 116. https://doi.org/10.1038/s42003-023-04497-8

Zhao, S., Crouse, W., Qian, S., Luo, K., Stephens, M., & He, X. (2024). Adjusting for genetic confounders in transcriptome-wide association studies improves discovery of risk genes of complex traits. *Nature Genetics*, *56*(3), 336–347. https://doi.org/10.1038/s41588-023-01648-9

---

*本文档持续更新，最新版本以GitHub仓库为准。*  
*联系方式：[项目负责人邮箱]*  
*项目仓库：[GitHub链接待补充]*