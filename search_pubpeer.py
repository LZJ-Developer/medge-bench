#!/usr/bin/env python3
"""
搜索 PubPeer 获取论文链接
PubPeer 没有公开 API，使用网页搜索 + DOI 构造
"""

import urllib.request
import urllib.parse
import json

def search_pubpeer_via_doi(doi):
    """尝试通过 DOI 访问 PubPeer"""
    # PubPeer 支持通过 DOI 直接访问
    url = f"https://pubpeer.com/publications/{doi}"

    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as resp:
            if resp.getcode() == 200:
                return url
    except:
        pass

    return None

def search_pubpeer_via_title(title):
    """通过标题搜索 PubPeer（使用 Google 搜索）"""
    # 构造 Google 搜索 URL
    query = f'site:pubpeer.com "{title}"'
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"

    # 注意：Google 搜索可能需要验证码，这里仅作示例
    print(f"  提示：手动搜索 '{title}' on pubpeer.com")
    return None

# 需要搜索的论文列表
papers_to_search = [
    # STAP 论文（已知问题论文）
    {
        'row': 5,
        'title': 'Stimulus-triggered acquisition of pluripotency',
        'doi': '10.1038/scibx.2014.240',
        'note': 'STAP 细胞论文，已撤稿，PubPeer 应有记录'
    },
    # 404 论文
    {
        'row': 2,
        'title': 'Spatial transcriptomics reveal neuron-astrocyte synergy',
        'doi': '10.1038/s41586-023-07011-6',
        'note': 'URL 返回 404'
    },
    {
        'row': 3,
        'title': 'Comparison of transcriptomes between human and mouse',
        'doi': '10.1073/pnas.1413624111',
        'note': 'URL 返回 404'
    },
    {
        'row': 4,
        'title': 'Hmga2 promotes lung cancer progression',
        'doi': '10.1038/nature13585',
        'note': 'URL 返回 404'
    },
]

print("PubPeer 搜索指南")
print("=" * 80)
print()

for paper in papers_to_search:
    print(f"行 {paper['row']}: {paper['title']}")
    print(f"  DOI: {paper['doi']}")
    print(f"  说明: {paper['note']}")
    print(f"  搜索方法:")
    print(f"    1. 访问 https://pubpeer.com")
    print(f"    2. 搜索标题或 DOI")
    print(f"    3. 复制正确的 URL")
    print()

print("\n待搜索论文（17 篇）")
print("=" * 80)
print()
print("以下论文的标题描述的是问题类型而非具体论文，建议：")
print("1. 为每个问题类型选取 1-2 篇知名的问题论文")
print("2. 在 PubPeer 搜索这些论文")
print("3. 记录 URL 到 paper_list.xlsx")
print()

problem_types = [
    (7, "Multiple comparison issues", "建议选取：知名 GWAS 撤稿论文"),
    (8, "Overinterpretation of correlational findings", "建议选取：微生物组-疾病关联的争议论文"),
    (9, "Image duplication", "建议选取：Elisabeth Bik 揭露的图片重复论文"),
    (10, "Statistical method discrepancy", "建议选取：统计方法使用不当的知名案例"),
    (11, "Selective reporting", "建议选取：药物筛选阳性结果选择性报告"),
    (12, "Underpowered single-cell studies", "建议选取：样本量过小的单细胞研究"),
    (13, "Batch effects", "建议选取：批次效应未校正的 RNA-seq 论文"),
    (14, "Data leakage in ML", "建议选取：临床预测模型数据泄露案例"),
    (15, "Parametric tests on non-normal data", "建议选取：非正态数据误用参数检验"),
    (16, "Inappropriate CRISPR controls", "建议选取：CRISPR 筛选对照组问题"),
    (17, "RNA-seq normalization artifacts", "建议选取：标准化方法导致假阳性"),
    (18, "Cell line cross-contamination", "建议选取：HeLa 污染案例"),
    (19, "Failure to reproduce metabolomics", "建议选取：代谢组学不可重复论文"),
    (20, "Over-clustering in single-cell", "建议选取：单细胞过度聚类案例"),
    (21, "Gene annotation errors", "建议选取：基因注释错误影响分析"),
    (22, "Unadjusted confounders", "建议选取：混杂因素未调整的观察性研究"),
    (23, "Low power in rare disease genomics", "建议选取：罕见病统计力不足"),
]

for row, problem, suggestion in problem_types:
    print(f"行 {row:2d}: {problem}")
    print(f"        {suggestion}")
    print()

print("\n" + "=" * 80)
print("建议的知名问题论文（供参考）")
print("=" * 80)
print()

famous_problem_papers = [
    ("STAP cells", "Obokata et al. 2014 Nature", "10.1038/nature12968", "已撤稿，学术不端"),
    ("HeLa contamination", "Korch et al. 2015", "10.1093/jnci/djv172", "细胞系交叉污染"),
    ("p-hacking example", "Head et al. 2015 PLoS Biol", "10.1371/journal.pbio.1002106", "p-hacking 争议"),
    ("Image duplication", "Bik et al. 2016 mBio", "10.1128/mBio.00809-16", "图片重复检测"),
    ("Batch effects", "Leek et al. 2010 Nat Rev Genet", "10.1038/nrg2825", "批次效应问题综述"),
]

for name, citation, doi, issue in famous_problem_papers:
    print(f"{name}:")
    print(f"  引用: {citation}")
    print(f"  DOI: {doi}")
    print(f"  问题: {issue}")
    print(f"  PubPeer: https://pubpeer.com/publications/{doi}")
    print()
