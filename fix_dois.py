#!/usr/bin/env python3
"""
DOI 修正脚本：使用 Crossref 标题反查搜索正确 DOI
"""

import json
import urllib.request
import urllib.parse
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

def search_crossref_by_title(title, max_results=3):
    """使用 Crossref API 按标题搜索论文"""
    # URL encode 标题
    params = urllib.parse.urlencode({
        'query.title': title,
        'rows': max_results
    })
    url = f"https://api.crossref.org/works?{params}"

    req = urllib.request.Request(url, headers={
        'User-Agent': 'MedgeBench/1.0 (mailto:liuzijie@medge.ai)'
    })

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
            items = data.get('message', {}).get('items', [])

            results = []
            for item in items:
                item_title = item.get('title', [''])[0] if item.get('title') else ''
                doi = item.get('DOI', '')
                journal = item.get('container-title', [''])[0] if item.get('container-title') else ''
                year = item.get('issued', {}).get('date-parts', [[None]])[0][0]

                sim = similarity(title, item_title)

                results.append({
                    'doi': doi,
                    'title': item_title,
                    'journal': journal,
                    'year': year,
                    'similarity': sim
                })

            return results
    except Exception as e:
        print(f"  ⚠️  搜索失败: {e}", file=sys.stderr)
        return []

def fix_dois():
    """读取验证结果，搜索正确 DOI"""
    xlsx_path = "02_论文清单/paper_list.xlsx"
    wb = load_workbook(xlsx_path, read_only=True)

    # 读取验证结果
    tsv_path = "02_论文清单/doi验证/doi_validation_full.tsv"
    with open(tsv_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    headers = lines[0].strip().split('\t')
    status_idx = headers.index('status')
    doi_idx = headers.index('doi')
    title_idx = headers.index('title')
    sheet_idx = headers.index('sheet')
    row_idx = headers.index('row')

    # 计算最小必需字段数
    min_fields = max(status_idx, doi_idx, title_idx, sheet_idx, row_idx) + 1

    # 筛选需要修正的记录
    to_fix = []
    for line in lines[1:]:
        fields = line.strip().split('\t')

        # 跳过字段不足的行
        if len(fields) < min_fields:
            continue

        status = fields[status_idx]

        if status in ('http_error', 'mismatch'):
            to_fix.append({
                'sheet': fields[sheet_idx],
                'row': int(fields[row_idx]),
                'old_doi': fields[doi_idx],
                'title': fields[title_idx],
                'status': status
            })

    print(f"需要修正的论文: {len(to_fix)} 篇", file=sys.stderr)

    wb.close()

    # 搜索正确 DOI
    corrections = []

    for i, record in enumerate(to_fix, 1):
        print(f"[{i}/{len(to_fix)}] {record['sheet']}#{record['row']}: {record['title'][:60]}...", file=sys.stderr)

        results = search_crossref_by_title(record['title'])

        if results:
            best = max(results, key=lambda x: x['similarity'])

            corrections.append({
                'sheet': record['sheet'],
                'row': record['row'],
                'old_doi': record['old_doi'],
                'new_doi': best['doi'],
                'new_title': best['title'],
                'new_journal': best['journal'],
                'new_year': best['year'],
                'similarity': best['similarity'],
                'status': record['status'],
                'action': 'replace' if best['similarity'] > 0.7 else 'review'
            })

            print(f"  ✅ 找到匹配 (相似度: {best['similarity']:.2f}): {best['doi']}", file=sys.stderr)
        else:
            corrections.append({
                'sheet': record['sheet'],
                'row': record['row'],
                'old_doi': record['old_doi'],
                'new_doi': '',
                'new_title': '',
                'new_journal': '',
                'new_year': '',
                'similarity': 0,
                'status': record['status'],
                'action': 'not_found'
            })
            print(f"  ❌ 未找到匹配", file=sys.stderr)

        # 避免 API 限速
        time.sleep(0.3)

    # 输出修正建议
    output_path = "02_论文清单/doi验证/doi_corrections.tsv"
    with open(output_path, 'w', encoding='utf-8') as f:
        cols = ['sheet', 'row', 'old_doi', 'new_doi', 'similarity', 'action', 'new_title', 'new_journal', 'new_year']
        f.write('\t'.join(cols) + '\n')
        for c in corrections:
            f.write('\t'.join(str(c.get(col, '')) for col in cols) + '\n')

    print(f"\n✅ 修正建议已写入: {output_path}", file=sys.stderr)

    # 统计
    replace_count = sum(1 for c in corrections if c['action'] == 'replace')
    review_count = sum(1 for c in corrections if c['action'] == 'review')
    not_found_count = sum(1 for c in corrections if c['action'] == 'not_found')

    print(f"\n统计:", file=sys.stderr)
    print(f"  replace (相似度 > 0.7): {replace_count}", file=sys.stderr)
    print(f"  review (相似度 0-0.7): {review_count}", file=sys.stderr)
    print(f"  not_found: {not_found_count}", file=sys.stderr)

if __name__ == '__main__':
    fix_dois()
