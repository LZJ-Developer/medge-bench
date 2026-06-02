#!/usr/bin/env python3
"""
从 GPT-2 调研报告中提取论文，验证 DOI，检查重复，准备导入 paper_list.xlsx
"""

import re
import json
import urllib.request
import urllib.parse
import time
from pathlib import Path
from openpyxl import load_workbook

def parse_markdown_tables(text):
    """解析 markdown 中的所有表格"""
    tables = []
    lines = text.split('\n')
    current_table = []
    in_table = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith('|') and stripped.endswith('|'):
            if not in_table:
                in_table = True
                current_table = []
            current_table.append(stripped)
        else:
            if in_table and current_table:
                tables.append(current_table)
                current_table = []
                in_table = False

    if in_table and current_table:
        tables.append(current_table)

    result = []
    for table in tables:
        if len(table) < 3:
            continue
        headers = [c.strip() for c in table[0].split('|')[1:-1]]
        rows = []
        for row_line in table[2:]:
            cells = [c.strip() for c in row_line.split('|')[1:-1]]
            rows.append(cells)
        result.append({'headers': headers, 'rows': rows})

    return result

def extract_papers_from_report(md_path):
    """从报告中提取 CNS 和 PubPeer 论文"""
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    tables = parse_markdown_tables(content)

    cns_papers = []
    pubpeer_papers = []

    for table in tables:
        headers = table['headers']
        rows = table['rows']

        # 检测表格类型
        if 'Title' in headers and 'DOI' in headers and 'Task Type' in headers:
            # CNS 正样本表格
            col_map = {h: i for i, h in enumerate(headers)}
            for row in rows:
                if len(row) < len(headers):
                    continue
                paper = {
                    'title': row[col_map.get('Title', 0)],
                    'doi': row[col_map.get('DOI', 1)],
                    'journal': row[col_map.get('Journal', 2)],
                    'year': row[col_map.get('Year', 3)],
                    'task_type': row[col_map.get('Task Type', 4)],
                    'disease_area': row[col_map.get('Disease Area', 5)] if 'Disease Area' in col_map else '',
                    'data_source': row[col_map.get('Data Source', 6)] if 'Data Source' in col_map else '',
                    'data_availability': row[col_map.get('Data Availability', 7)] if 'Data Availability' in col_map else '',
                    'difficulty': row[col_map.get('Estimated Difficulty', 8)] if 'Estimated Difficulty' in col_map else '',
                    'trap_suitability': row[col_map.get('Trap Suitability', 9)] if 'Trap Suitability' in col_map else '',
                    'rationale': row[col_map.get('Selection Rationale', 10)] if 'Selection Rationale' in col_map else '',
                    'source': 'gpt2_report',
                }
                cns_papers.append(paper)

        elif 'Title' in headers and 'DOI' in headers and 'PubPeer URL' in headers:
            # PubPeer 负样本表格
            col_map = {h: i for i, h in enumerate(headers)}
            for row in rows:
                if len(row) < len(headers):
                    continue
                paper = {
                    'title': row[col_map.get('Title', 0)],
                    'doi': row[col_map.get('DOI', 1)],
                    'journal': row[col_map.get('Journal', 2)],
                    'year': row[col_map.get('Year', 3)],
                    'pubpeer_url': row[col_map.get('PubPeer URL', 4)],
                    'issue_type': row[col_map.get('Issue Type', 5)] if 'Issue Type' in col_map else '',
                    'issue_summary': row[col_map.get('Issue Summary', 6)] if 'Issue Summary' in col_map else '',
                    'trap_design': row[col_map.get('Trap Design Idea', 7)] if 'Trap Design Idea' in col_map else '',
                    'data_availability': row[col_map.get('Data Availability', 8)] if 'Data Availability' in col_map else '',
                    'source': 'gpt2_report',
                }
                pubpeer_papers.append(paper)

    return cns_papers, pubpeer_papers

def validate_doi(doi):
    """使用 Crossref API 验证 DOI"""
    try:
        url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
        req = urllib.request.Request(url, headers={'User-Agent': 'MedgeBench/1.0 (mailto:liuzijie@medge.ai)'})
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())
            msg = data.get('message', {})
            title = msg.get('title', [''])[0] if msg.get('title') else ''
            container = msg.get('container-title', [''])[0] if msg.get('container-title') else ''
            return {
                'valid': True,
                'crossref_title': title,
                'journal': container,
            }
    except urllib.error.HTTPError as e:
        return {'valid': False, 'error': f'HTTP {e.code}'}
    except Exception as e:
        return {'valid': False, 'error': str(e)[:50]}

def title_similarity(a, b):
    """简单的标题相似度"""
    from difflib import SequenceMatcher
    a = re.sub(r'[^a-z0-9]', '', a.lower())
    b = re.sub(r'[^a-z0-9]', '', b.lower())
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a, b).ratio()

def load_existing_dois(xlsx_path):
    """从 paper_list.xlsx 加载现有 DOI"""
    wb = load_workbook(xlsx_path, read_only=True)
    existing_dois = set()

    for sheet_name in ['BiomniBench已用论文', 'CNS正样本集', 'PubPeer负样本集']:
        if sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            headers = [cell.value for cell in next(ws.iter_rows(min_row=1, max_row=1))]
            doi_col = headers.index('DOI') if 'DOI' in headers else None
            if doi_col is not None:
                for row in ws.iter_rows(min_row=2, values_only=True):
                    if row[doi_col]:
                        existing_dois.add(str(row[doi_col]).strip())

    wb.close()
    return existing_dois

def main():
    md_path = '/home/lzj/project/medgeSedna/medge_bench/03_调研报告/deep-research-report_gpt_2.md'
    xlsx_path = '/home/lzj/project/medgeSedna/medge_bench/02_论文清单/paper_list.xlsx'

    print("=" * 80)
    print("GPT-2 调研报告论文提取与验证")
    print("=" * 80)

    # 提取论文
    print("\n[1/4] 从 markdown 提取论文...")
    cns_papers, pubpeer_papers = extract_papers_from_report(md_path)
    print(f"  CNS 正样本: {len(cns_papers)} 篇")
    print(f"  PubPeer 负样本: {len(pubpeer_papers)} 篇")

    # 加载现有 DOI
    print("\n[2/4] 加载现有论文 DOI...")
    existing_dois = load_existing_dois(xlsx_path)
    print(f"  现有 DOI: {len(existing_dois)} 个")

    # 验证 DOI 并检查重复
    print("\n[3/4] 验证 DOI 并检查重复...")
    all_new_papers = cns_papers + pubpeer_papers
    duplicates = []
    valid_new = []

    for i, paper in enumerate(all_new_papers, 1):
        doi = paper['doi']
        title_short = paper['title'][:50]
        print(f"  [{i}/{len(all_new_papers)}] {doi[:35]:35s} | {title_short}...", end='')

        # 检查重复
        if doi in existing_dois:
            print(" ⚠️  重复")
            paper['status'] = 'duplicate'
            duplicates.append(paper)
            continue

        # 验证 DOI
        result = validate_doi(doi)
        if result['valid']:
            sim = title_similarity(paper['title'], result['crossref_title'])
            paper['doi_valid'] = True
            paper['crossref_title'] = result['crossref_title']
            paper['crossref_journal'] = result['journal']
            paper['title_similarity'] = sim
            if sim > 0.8:
                print(f" ✅ 匹配 ({sim:.0%})")
                paper['status'] = 'valid_match'
            elif sim > 0.5:
                print(f" ⚠️  部分匹配 ({sim:.0%})")
                paper['status'] = 'valid_partial'
            else:
                print(f" ❌ 标题不匹配 ({sim:.0%})")
                paper['status'] = 'valid_mismatch'
        else:
            print(f" ❌ 无效 ({result.get('error', 'unknown')})")
            paper['doi_valid'] = False
            paper['status'] = 'invalid'

        valid_new.append(paper)
        time.sleep(0.3)

    # 分类统计
    cns_new = [p for p in valid_new if p in cns_papers]
    pubpeer_new = [p for p in valid_new if p in pubpeer_papers]

    cns_valid = sum(1 for p in cns_new if p.get('status', '').startswith('valid'))
    pubpeer_valid = sum(1 for p in pubpeer_new if p.get('status', '').startswith('valid'))

    print(f"\n[4/4] 统计结果")
    print(f"  总提取: {len(all_new_papers)} 篇")
    print(f"  重复: {len(duplicates)} 篇")
    print(f"  新增: {len(valid_new)} 篇")
    print(f"\n  CNS 正样本新增: {len(cns_new)} 篇 (DOI 有效: {cns_valid})")
    print(f"  PubPeer 负样本新增: {len(pubpeer_new)} 篇 (DOI 有效: {pubpeer_valid})")

    # 状态分布
    status_counts = {}
    for p in valid_new:
        s = p.get('status', 'unknown')
        status_counts[s] = status_counts.get(s, 0) + 1

    print(f"\n  状态分布:")
    for s, c in sorted(status_counts.items()):
        print(f"    {s}: {c}")

    # 保存结果
    output_path = '/home/lzj/project/medgeSedna/medge_bench/02_论文清单/doi验证/gpt2_extract_summary.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'cns_papers': cns_new,
            'pubpeer_papers': pubpeer_new,
            'duplicates': duplicates,
            'stats': {
                'total_extracted': len(all_new_papers),
                'duplicates': len(duplicates),
                'new_papers': len(valid_new),
                'cns_new': len(cns_new),
                'pubpeer_new': len(pubpeer_new),
                'cns_valid_doi': cns_valid,
                'pubpeer_valid_doi': pubpeer_valid,
                'status_counts': status_counts,
            }
        }, f, ensure_ascii=False, indent=2)

    print(f"\n  详细结果已保存: {output_path}")

    # 按任务类型统计
    print("\n" + "=" * 80)
    print("CNS 正样本按任务类型分布")
    print("=" * 80)
    task_counts = {}
    for p in cns_new:
        tt = p.get('task_type', 'Unknown')
        task_counts[tt] = task_counts.get(tt, 0) + 1

    for tt, count in sorted(task_counts.items(), key=lambda x: -x[1]):
        print(f"  {tt}: {count}")

    # DOI 验证状态一览
    print("\n" + "=" * 80)
    print("DOI 验证状态一览")
    print("=" * 80)
    for p in valid_new:
        status = p.get('status', 'unknown')
        doi = p['doi']
        title = p['title'][:55]
        icon = '✅' if 'match' in status else '⚠️' if 'partial' in status else '❌'
        sim = p.get('title_similarity', 0)
        print(f"  {icon} {doi:40s} | {sim:.0%} | {title}")

if __name__ == '__main__':
    main()
