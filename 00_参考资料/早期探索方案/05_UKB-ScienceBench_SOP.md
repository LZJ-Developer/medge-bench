# UKB-ScienceBench 任务材料构建标准操作流程（SOP）

> 本文档描述从论文获取到评测数据包构建的完整操作流程。

---

## 一、获取论文列表

### 1.1 官方来源：UKB Publications 数据库

**访问地址：**

```text
https://www.ukbiobank.ac.uk/enable-your-research/publications
```

这是 UKB 官方维护的已发表研究库，所有获批研究者发表后须在此登记，目前收录 7000+ 篇。

**筛选操作：**

- 按 Disease Area 筛选（Cardiovascular、Metabolic、Mental Health 等）
- 按 Data Type 筛选（Genomics、Phenotypic、Imaging 等）
- 按 Year 筛选（建议优先 2021 年后）
- 导出结果为 CSV（页面右上角 Export 按钮）

导出字段包含：标题、作者、期刊、DOI、发表年份、研究领域标签。这份 CSV 即为后续所有操作的 Paper List 基础。

### 1.2 补充来源：PubMed

UKB 官方库偶有收录延迟，用 PubMed 补充：

**访问地址：**

```text
https://pubmed.ncbi.nlm.nih.gov/
```

**检索式（直接复制使用）：**

```text
"UK Biobank"[tiab] AND ("cohort study" OR "genome-wide" OR
"Mendelian randomization" OR "polygenic risk")
AND ("2022"[dp] OR "2023"[dp] OR "2024"[dp])
```

导出方式：勾选目标文献 → Send to → Citation Manager → 选 PubMed 格式或 CSV。

### 1.3 按 Track 分类

UKB 官方 Publications 库的 Data Type 标签与本 benchmark 的 Track 对应关系如下：

[Sheet: Track分类对应 - token=ZnVUs2Jebh5l7Lt5GGecPoWRnBc, sheet-id=996ErY]

**操作建议：** 从导出的 CSV 中用关键词过滤，人工确认分类，建立一个 Paper List 表格，列包含：task_id、DOI、Track、优先级（高/中/低）、是否 OA。

---

## 二、论文获取

### 2.1 判断是否开放获取

**访问 Unpaywall：**

```text
https://unpaywall.org/
```

输入 DOI，直接返回是否有合法免费全文链接。也可安装 Unpaywall 浏览器插件，在 PubMed 页面自动显示 OA 状态。

**优先获取渠道（按顺序尝试）：**

1. **PubMed Central（PMC）**

```text
https://www.ncbi.nlm.nih.gov/pmc/
```

1. 搜索 DOI 或标题，免费下载 OA 全文 PDF。
2. **期刊官网** 直接访问 DOI 链接（`https://doi.org/[DOI]`），通过机构 VPN 访问可获取订阅内容。
3. **作者主页 / 机构知识库** 很多作者在个人主页或 ResearchGate 上传了自存档版本。
4. **Semantic Scholar**

```text
https://www.semanticscholar.org/
```

1. 部分论文有 PDF 直接下载链接。
2. **直接联系通讯作者** 发邮件说明用于构建科学 benchmark 研究，通常 1-2 天内回复并附 PDF，成功率较高。

### 2.2 文件命名规范

下载后按以下规范命名：

```text
[task_id]_[第一作者姓]_[年份].pdf
示例：UKB-A-001_Smith_2023.pdf
```

建立文件夹结构：

```text
papers/
├── track_A/
├── track_B/
├── track_C/
└── ...
```

---

## 三、论文 OCR 与信息提取

### 3.1 OCR 工具选择

大多数近年论文 PDF 本身是可复制文本（非扫描件），直接用文本提取即可，不需要真正的 OCR。

**推荐工具：**

- **Marker**（推荐，专为学术 PDF 设计）

```text
https://github.com/VikParuchuri/marker
```

- 本地运行，将 PDF 转为结构化 Markdown，保留标题层级和表格结构，对 Methods 段落提取效果好。
- **Adobe Acrobat**（备选，处理扫描件） OCR 功能 → 导出为 Word 或纯文本。适合少量扫描件处理。
- **GROBID**（备选，批量处理）

```text
https://github.com/kermitt2/grobid
```

- 专为学术论文设计，可批量提取结构化元数据（摘要、Methods、参考文献等），有 REST API 接口。

**操作建议：** 先用 Marker 批量跑，对输出质量差的单篇用 Acrobat 补充处理。

### 3.2 需要提取的内容

对每篇论文，需要人工阅读并提取以下信息，填入 Paper Extraction Sheet（建议用 Notion 或 Airtable 管理）：

**样本信息：**

- 最终分析样本量（N total、N cases）
- 排除标准（逐条列出）
- 随访时间（如适用）

**暴露变量：**

- 变量名称
- UKB Field ID（如论文有写）
- 具体定义方式（连续/分类/ICD 码）

**结局变量：**

- 变量名称
- 定义方式（ICD 码列表、自报、生物标志物阈值）
- 事件发生时间如何计算

**协变量列表：**

- 所有调整变量（完整列表）
- 是否分主模型/完全调整模型

**统计模型：**

- 模型类型（Cox/Logistic/线性/混合效应等）
- 软件和 R 包（如有写）

**核心结果：**

- 主要分析的数字（estimate + 95%CI + p 值 + N）
- 对应的是论文哪张表的哪一行

---

## 四、构建任务材料包

### 4.1 在 UKB 环境中提取数据并复现

**这一步在你自己的 UKB 安全计算环境中完成。**

操作流程：

1. 根据 Paper Extraction Sheet 中的字段列表，从 UKB 原始数据中提取对应 Field ID
2. 按论文的排除标准筛选样本
3. 按论文描述定义暴露变量和结局变量
4. 运行对应统计模型
5. 记录输出结果——这就是 ground truth

**关于结果与原文的偏差：** 复现结果与原文数字存在小幅偏差是正常的（原因可能是 UKB 数据版本、轻微的协变量差异等）。以你自己跑出来的结果为准，同时记录与原文的偏差大小，纳入任务难度评估。

### 4.2 任务材料包文件结构

每个任务一个文件夹：

```text
task_UKB-A-001/
├── task.json              # 任务描述（对外公开）
├── paper_excerpt.md       # 改写后的方法描述（对外公开）
├── data_schema.md         # 字段说明（对外公开）
└── ground_truth.json      # 评估标准（不公开，仅用于评估）
```

**task.json 包含字段：**

- task_id、track、difficulty
- source_paper（DOI、标题、期刊、年份）
- instruction（任务指令，你改写的语言）
- required_output_format（模型需要输出的字段和格式）
- allowed_tools
- time_limit_minutes

**paper_excerpt.md 写法：** 不要直接复制原文。将 Methods 关键信息改写为任务描述语言。

示例改写方式：

```text
原文：We used Cox proportional hazards regression models,
      adjusting for age, sex, BMI, smoking status, and
      assessment centre.

改写：请使用 Cox 比例风险回归模型分析暴露与结局的关联。
      需要调整的协变量包括：年龄、性别、BMI、吸烟状态、
      评估中心。请输出完全调整模型的 HR、95%CI 和 p 值。
```

**data_schema.md 包含内容：**

- 数据文件的列名列表
- 每列对应的 UKB Field ID
- 变量含义和单位
- 缺失值编码说明（UKB 特有的 -1/-3/-7 等）
- 不包含任何实际数值

**ground_truth.json 包含内容：**

- estimate、ci_lower、ci_upper、p_value、n_cases、n_total
- tolerance（每个字段的可接受误差范围）
- diagnostic_checkpoints（中间步骤的预期数值范围）
- notes（与原文偏差说明）

### 4.3 质量检查清单

每个任务完成后逐项确认：

- [ ] task.json 中的指令无歧义，不包含结果数字
- [ ] paper_excerpt.md 是改写版本，非原文复制
- [ ] data_schema.md 字段与 UKB 原始数据一致
- [ ] ground_truth.json 已通过独立脚本验证（跑一遍能复现）
- [ ] 任务可在 45 分钟内由熟练分析师完成（L1-L2）
- [ ] 诊断检查点的范围合理（不过窄也不过宽）

---

## 五、批量管理建议

**用 Airtable 或 Notion 维护 Master Tracking Sheet，字段包括：**

[Sheet: Master Tracking Sheet - token=ZnVUs2Jebh5l7Lt5GGecPoWRnBc, sheet-id=RZiQ6b]

**执行顺序建议：**

先横向做 Pilot（每个 Track 各做 1 个任务，端到端打通），再纵向扩展（Track A 做完再做 Track B）。不要同时推进所有 Track，容易失控。

## 六、附录：UKB官网爬虫SOP

# UKB Publications 爬虫标准操作流程

> 目标：爬取 ukbiobank.ac.uk/discoveries-and-impact/publications/ 全部论文列表， 提取元数据，并按方法论 Track 自动分类。

---

## 一、环境准备

安装依赖：

```bash
pip install requests beautifulsoup4 pandas tqdm time
```

建立项目目录：

```text
ukb_crawler/
├── 01_crawl_list.py       # 爬取列表页
├── 02_crawl_detail.py     # 爬取详情页（DOI + 摘要）
├── 03_classify.py         # 关键词自动分类 Track
├── data/
│   ├── raw_list.csv       # 列表页原始结果
│   ├── raw_detail.csv     # 详情页原始结果
│   └── classified.csv     # 分类后最终结果
└── logs/
    └── failed_urls.txt    # 失败记录
```

---

## 二、第一步：爬取列表页

**目标：** 获取所有论文的标题、详情页 URL、作者、期刊、日期、disease 标签。

**URL 规律：**

```text
第 1 页：https://www.ukbiobank.ac.uk/discoveries-and-impact/publications/
第 2 页：https://www.ukbiobank.ac.uk/discoveries-and-impact/publications/page/2/
第 N 页：https://www.ukbiobank.ac.uk/discoveries-and-impact/publications/page/N/
共 1169 页，每页 10 条，约 11,690 条记录
```

**HTML 结构说明（通过观察页面源码得到）：**

每篇论文是一个 `<li>` 元素，内部结构大致如下：

- 日期：`<time>` 标签
- 标题 + 详情链接：`<a>` 标签
- 作者：`<dt>` 为 "Author(s)"，对应 `<dd>`
- 期刊：`<dt>` 为 "Journal"，对应 `<dd>`
- Disease 标签：`<ul>` 内的 `<li>` 标签（若有）

**`01_crawl_list.py` 代码：**

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from tqdm import tqdm

BASE_URL = "https://www.ukbiobank.ac.uk/discoveries-and-impact/publications/"
HEADERS = {"User-Agent": "Mozilla/5.0 (research bot; contact: your@email.com)"}
TOTAL_PAGES = 1169
OUTPUT = "data/raw_list.csv"
FAILED_LOG = "logs/failed_list_pages.txt"

results = []
failed = []

for page in tqdm(range(1, TOTAL_PAGES + 1)):
    url = BASE_URL if page == 1 else f"{BASE_URL}page/{page}/"

    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # 每篇论文对应一个 <li> 元素，在结果列表中
        items = soup.select("ul.publications-list li")
        # 注意：实际 CSS 选择器需根据真实 HTML 调整
        # 建议先手动查看一页源码确认选择器

        for item in items:
            # 标题和详情链接
            title_tag = item.find("a")
            title = title_tag.get_text(strip=True) if title_tag else ""
            detail_url = title_tag["href"] if title_tag else ""

            # 日期
            date_tag = item.find("time")
            date = date_tag.get_text(strip=True) if date_tag else ""

            # 作者和期刊（通过 dt/dd 配对提取）
            author, journal = "", ""
            dts = item.find_all("dt")
            dds = item.find_all("dd")
            for dt, dd in zip(dts, dds):
                label = dt.get_text(strip=True)
                value = dd.get_text(strip=True)
                if "Author" in label:
                    author = value
                elif "Journal" in label:
                    journal = value

            # Disease 标签（不是每篇都有）
            tag_items = item.select("ul li")
            tags = [t.get_text(strip=True) for t in tag_items]
            tags_str = "|".join(tags)

            results.append({
                "date": date,
                "title": title,
                "detail_url": detail_url,
                "authors": author,
                "journal": journal,
                "disease_tags": tags_str,
                "page": page
            })

    except Exception as e:
        failed.append(url)
        with open(FAILED_LOG, "a") as f:
            f.write(f"{url}\t{str(e)}\n")

    time.sleep(1.5)  # 礼貌延迟，避免被封

# 保存
pd.DataFrame(results).to_csv(OUTPUT, index=False)
print(f"完成：{len(results)} 条记录，{len(failed)} 个页面失败")
```

**运行时间预估：** 1169 页 × 1.5 秒 ≈ 30 分钟。

**运行完成后检查：**

- `raw_list.csv` 行数应在 11,500-11,700 之间
- `detail_url` 列应全部以 `https://www.ukbiobank.ac.uk/publications/` 开头
- `failed_list_pages.txt` 中的失败页面重新跑一遍

---

## 三、第二步：爬取详情页

**目标：** 对每篇论文请求详情页，补充 DOI 和摘要。

**详情页结构（基于实际观察）：**

- DOI：`<dt>` 为 "DOI"，对应 `<dd>` 内的 `<a>` 标签
- 摘要：`<h2>Abstract</h2>` 后的 `<p>` 标签
- 关联项目：`<h2>Related projects</h2>` 后的链接

**`02_crawl_detail.py` 代码：**

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from tqdm import tqdm

INPUT = "data/raw_list.csv"
OUTPUT = "data/raw_detail.csv"
FAILED_LOG = "logs/failed_detail_urls.txt"
HEADERS = {"User-Agent": "Mozilla/5.0 (research bot; contact: your@email.com)"}

df = pd.read_csv(INPUT)
details = []
failed = []

for _, row in tqdm(df.iterrows(), total=len(df)):
    url = row["detail_url"]
    if not url or not url.startswith("http"):
        continue

    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # 提取 DOI
        doi = ""
        dts = soup.find_all("dt")
        dds = soup.find_all("dd")
        for dt, dd in zip(dts, dds):
            if "DOI" in dt.get_text():
                doi_link = dd.find("a")
                doi = doi_link.get_text(strip=True) if doi_link else dd.get_text(strip=True)

        # 提取摘要
        abstract = ""
        abstract_heading = soup.find("h2", string=lambda t: t and "Abstract" in t)
        if abstract_heading:
            abstract_p = abstract_heading.find_next("p")
            if abstract_p:
                abstract = abstract_p.get_text(strip=True)

        # 提取关联项目 URL
        project_url = ""
        project_heading = soup.find("h2", string=lambda t: t and "Related projects" in t)
        if project_heading:
            project_link = project_heading.find_next("a")
            if project_link:
                project_url = project_link.get("href", "")

        details.append({
            "detail_url": url,
            "doi": doi,
            "abstract": abstract,
            "project_url": project_url
        })

    except Exception as e:
        failed.append(url)
        with open(FAILED_LOG, "a") as f:
            f.write(f"{url}\t{str(e)}\n")

    time.sleep(1.0)

# 合并到原始数据
detail_df = pd.DataFrame(details)
merged = df.merge(detail_df, on="detail_url", how="left")
merged.to_csv(OUTPUT, index=False)
print(f"完成：{len(details)} 条，{len(failed)} 条失败")
```

**运行时间预估：** 11,690 条 × 1 秒 ≈ 3-4 小时。

**建议分批运行：** 每次处理 1000 条，结果追加到同一 CSV，避免中途中断丢失全部进度。

---

## 四、第三步：关键词自动分类 Track

**目标：** 基于标题 + 摘要的关键词，为每篇论文分配 Track 标签。

**分类规则（按优先级顺序匹配，一篇论文可标注多个 Track）：**

```python
TRACK_RULES = {
    "C_MR": [
        "mendelian randomization", "mendelian randomisation",
        "instrumental variable", "causal effect", "two-sample mr"
    ],
    "B_GWAS": [
        "genome-wide association", "gwas", "genome wide",
        "loci", "snp", "single nucleotide", "phewas",
        "phenome-wide"
    ],
    "E_PRS": [
        "polygenic risk score", "polygenic score", "prs",
        "genome-wide polygenic"
    ],
    "G_Multimodal": [
        "mri", "imaging", "brain volume", "multimodal",
        "magnetic resonance", "cardiac imaging", "neuroimaging"
    ],
    "F_Longitudinal": [
        "longitudinal", "repeated measures", "trajectory",
        "mixed effects", "random effects", "time-varying",
        "change over time"
    ],
    "D_Prediction": [
        "prediction model", "predictive model", "machine learning",
        "deep learning", "random forest", "xgboost", "neural network",
        "auc", "c-index", "risk score"
    ],
    "A_Observational": [
        "cohort", "prospective", "hazard ratio", "cox regression",
        "logistic regression", "odds ratio", "incidence",
        "cross-sectional", "case-control"
    ],
}
```

注意 C_MR 排在 B_GWAS 之前，因为 MR 论文标题里通常也含 GWAS 相关词，优先匹配更特异的 Track。

**`03_classify.py` 代码：**

```python
import pandas as pd

INPUT = "data/raw_detail.csv"
OUTPUT = "data/classified.csv"

TRACK_RULES = { ... }  # 见上方规则字典

def classify(row):
    text = " ".join([
        str(row.get("title", "")),
        str(row.get("abstract", ""))
    ]).lower()

    matched = []
    for track, keywords in TRACK_RULES.items():
        if any(kw in text for kw in keywords):
            matched.append(track)

    if not matched:
        return "Unknown"
    return "|".join(matched)

df = pd.read_csv(INPUT)
df["tracks"] = df.apply(classify, axis=1)

# 统计各 Track 数量
for track in TRACK_RULES:
    count = df["tracks"].str.contains(track).sum()
    print(f"{track}: {count} 篇")

print(f"Unknown: {(df['tracks'] == 'Unknown').sum()} 篇")
df.to_csv(OUTPUT, index=False)
```

---

## 五、输出结果说明

最终 `classified.csv` 包含以下列：

[Sheet: classified.csv列 - token=ZnVUs2Jebh5l7Lt5GGecPoWRnBc, sheet-id=OpGxDv]

---

## 六、后续人工处理建议

**需要人工确认的情况：**

- `tracks = Unknown`：关键词未命中，需人工判断
- `tracks` 含多个标签：需确认主 Track
- Track A（观察性研究）数量会非常大，需要进一步按疾病领域筛选

**筛选高质量任务候选论文的额外过滤条件（在 classified.csv 上操作）：**

- 期刊筛选：Nature/Lancet/NEJM/BMJ/JAMA 系列优先
- 年份筛选：2021 年后
- 有 DOI 的论文（确保能获取全文）
- Abstract 长度 > 200 字（说明研究有足够方法描述）

---

## 七、注意事项

- 爬取前确认 `robots.txt`：`https://www.ukbiobank.ac.uk/robots.txt`
- User-Agent 里写上联系邮箱，表明学术用途
- 分批保存，每 500 条写一次磁盘，避免中断丢数据
- 详情页爬取建议在非工作时间运行，减少对服务器的影响
- CSS 选择器需要在运行前手动验证：打开任意一个列表页，右键查看源码，确认 `<li>` 的实际 class 名称后再修改代码