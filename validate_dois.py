#!/usr/bin/env python3
"""
批量验证 paper_list.xlsx 中的所有 DOI
输出: doi_validation_full.tsv 和 doi_validation_full_summary.md
"""

import json
import urllib.request
import urllib.error
from openpyxl import load_workbook
from difflib import SequenceMatcher
import time
import sys

def similarity(a, b):
    """计算两个字符串的相似度"""
    if not a or not b:
        return 0.0
    a = str(a).lower().strip()
    b = str(b).lower().strip()
    return SequenceMatcher(None, a, b).ratio()

def fetch_crossref(doi):
    """查询 Crossref API 获取 DOI 元数据"""
    url = f"https://api.crossref.org/works/{doi}"
    req = urllib.request.Request(url, headers={
        'User-Agent': 'MedgeBench/1.0 (mailto:liuzijie@medge.ai)'
    })
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
            msg = data.get('message', {})
            title = msg.get('title', [''])[0] if msg.get('title') else ''
            journal = msg.get('container-title', [''])[0] if msg.get('container-title') else ''
            year = msg.get('issued', {}).get('date-parts', [[None]])[0][0]
            return {
                'status': 'ok',
                'title': title,
                'journal': journal,
                'year': year,
                'url': msg.get('URL', ''),
            }
    except urllib.error.HTTPError as e:
        return {'status': 'http_error', 'code': e.code, 'error': str(e)}
    except Exception as e:
        return {'status': 'error', 'error': str(e)}

def validate_all():
    """读取 xlsx，验证所有 DOI，输出结果"""
    xlsx_path = "02_论文清单/paper_list.xlsx"
    wb = load_workbook(xlsx_path, read_only=True)

    results = []
    total = 0

    sheets_to_process = [
        ('BiomniBench已用论文', 'DOI', '论文标题'),
        ('CNS正样本集', 'DOI', '论文标题'),
        ('PubPeer负样本集', 'DOI', '论文标题'),
    ]

    for sheet_name, doi_col_name, title_col_name in sheets_to_process:
        ws = wb[sheet_name]
        rows = list(ws.iter_rows(values_only=True))
        headers = rows[0]

        # 找到列索引
        doi_idx = None
        title_idx = None
        for i, h in enumerate(headers):
            if h == doi_col_name:
                doi_idx = i
            if h == title_col_name:
                title_idx = i

        if doi_idx is None:
            print(f"⚠️  {sheet_name}: 找不到 DOI 列")
            continue

        for row_num, row in enumerate(rows[1:], start=2):
            doi = row[doi_idx]
            title = row[title_idx] if title_idx is not None else ''

            if not doi:
                results.append({
                    'sheet': sheet_name,
                    'row': row_num,
                    'doi': '',
                    'title': title,
                    'status': 'no_doi',
                    'crossref_title': '',
                    'similarity': '',
                    'journal': '',
                    'year': '',
                })
                continue

            total += 1
            print(f"[{total}] {sheet_name}#{row_num}: {doi}", file=sys.stderr)

            meta = fetch_crossref(doi)

            if meta['status'] == 'ok':
                sim = similarity(title, meta['title'])
                status = 'pass' if sim > 0.7 else 'mismatch'
                results.append({
                    'sheet': sheet_name,
                    'row': row_num,
                    'doi': doi,
                    'title': title,
                    'status': status,
                    'crossref_title': meta['title'],
                    'similarity': f"{sim:.2f}",
                    'journal': meta['journal'],
                    'year': meta['year'],
                })
            else:
                results.append({
                    'sheet': sheet_name,
                    'row': row_num,
                    'doi': doi,
                    'title': title,
                    'status': meta['status'],
                    'crossref_title': '',
                    'similarity': '',
                    'journal': '',
                    'year': '',
                })

            # 避免 API 限速
            time.sleep(0.2)

    wb.close()

    # 输出 TSV
    tsv_path = "02_论文清单/doi验证/doi_validation_full.tsv"
    with open(tsv_path, 'w', encoding='utf-8') as f:
        cols = ['sheet', 'row', 'doi', 'title', 'status', 'crossref_title', 'similarity', 'journal', 'year']
        f.write('\t'.join(cols) + '\n')
        for r in results:
            f.write('\t'.join(str(r.get(c, '')) for c in cols) + '\n')

    print(f"\n✅ TSV 已写入: {tsv_path}", file=sys.stderr)

    # 统计
    stats = {}
    for r in results:
        s = r['status']
        stats[s] = stats.get(s, 0) + 1

    # 输出摘要
    summary = []
    summary.append("# DOI 批量验证完整报告\n")
    summary.append(f"日期：2026-06-02 UTC\n")
    summary.append(f"输入文件：`02_论文清单/paper_list.xlsx`\n")
    summary.append(f"验证范围：BiomniBench已用论文 (21) + CNS正样本集 (215) + PubPeer负样本集 (22) = 共 258 条\n")
    summary.append(f"验证方法：Crossref API 直查 + 标题相似度比对\n\n")

    summary.append("## 结果概览\n\n")
    summary.append("| 状态 | 数量 | 说明 |\n")
    summary.append("|------|-----:|------|\n")
    summary.append(f"| pass | {stats.get('pass', 0)} | DOI 有效且标题相似度 > 0.7 |\n")
    summary.append(f"| mismatch | {stats.get('mismatch', 0)} | DOI 有效但标题不匹配（可能 DOI 错误或标题不一致） |\n")
    summary.append(f"| http_error | {stats.get('http_error', 0)} | DOI 不存在或无法访问 (404 等) |\n")
    summary.append(f"| error | {stats.get('error', 0)} | 网络/解析错误 |\n")
    summary.append(f"| no_doi | {stats.get('no_doi', 0)} | 记录缺少 DOI |\n")
    summary.append(f"| **总计** | **{len(results)}** | |\n\n")

    # 问题论文详细列表
    problems = [r for r in results if r['status'] not in ('pass',)]
    if problems:
        summary.append("## 问题论文清单（需人工处理）\n\n")
        summary.append("| Sheet | 行号 | DOI | 状态 | 论文标题 | Crossref标题 | 相似度 |\n")
        summary.append("|-------|-----:|-----|------|----------|--------------|--------|\n")
        for r in problems[:50]:  # 最多显示50条
            title_short = (r['title'][:40] + '...') if len(str(r['title'])) > 40 else r['title']
            cr_title_short = (r['crossref_title'][:40] + '...') if len(str(r['crossref_title'])) > 40 else r['crossref_title']
            summary.append(f"| {r['sheet']} | {r['row']} | `{r['doi']}` | {r['status']} | {title_short} | {cr_title_short} | {r['similarity']} |\n")

    # mismatch 详情
    mismatches = [r for r in results if r['status'] == 'mismatch']
    if mismatches:
        summary.append("\n## 标题不匹配详情（可能是 DOI 错误或标题简化）\n\n")
        for r in mismatches[:30]:
            summary.append(f"### {r['sheet']} 第{r['row']}行\n")
            summary.append(f"- **DOI**: `{r['doi']}`\n")
            summary.append(f"- **表内标题**: {r['title']}\n")
            summary.append(f"- **Crossref标题**: {r['crossref_title']}\n")
            summary.append(f"- **相似度**: {r['similarity']}\n")
            summary.append(f"- **期刊**: {r['journal']}\n\n")

    summary_path = "02_论文清单/doi验证/doi_validation_full_summary.md"
    with open(summary_path, 'w', encoding='utf-8') as f:
        f.write(''.join(summary))

    print(f"✅ 摘要已写入: {summary_path}", file=sys.stderr)
    print(f"\n统计: {stats}", file=sys.stderr)

if __name__ == '__main__':
    validate_all()
