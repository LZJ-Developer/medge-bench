#!/usr/bin/env python3
"""
将 GPT-2 报告中验证通过的论文导入 paper_list.xlsx
"""

import json
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from datetime import datetime

def import_papers():
    xlsx_path = '/home/lzj/project/medgeSedna/medge_bench/02_论文清单/paper_list.xlsx'
    json_path = '/home/lzj/project/medgeSedna/medge_bench/02_论文清单/doi验证/gpt2_extract_summary.json'

    # 加载提取结果
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    cns_papers = data['cns_papers']
    pubpeer_papers = data['pubpeer_papers']

    # 加载 Excel
    wb = load_workbook(xlsx_path)

    # ===== 导入 CNS 正样本 =====
    ws_cns = wb['CNS正样本集']
    headers = [cell.value for cell in next(ws_cns.iter_rows(min_row=1, max_row=1))]

    # 找到当前最大行号
    current_row = ws_cns.max_row + 1

    # 定义颜色
    green_fill = PatternFill(start_color='90EE90', end_color='90EE90', fill_type='solid')  # 浅绿：完美匹配
    yellow_fill = PatternFill(start_color='FFFF00', end_color='FFFF00', fill_type='solid')  # 黄色：待审核
    orange_fill = PatternFill(start_color='FFA500', end_color='FFA500', fill_type='solid')  # 橙色：DOI待验证

    imported_count = 0
    review_count = 0
    pending_count = 0

    for paper in cns_papers:
        status = paper.get('status', '')

        # 准备行数据
        row_data = {
            '序号': current_row - 1,
            '任务类型编号': '',  # 待分配
            '任务类型': paper.get('task_type', ''),
            '论文标题': paper.get('title', ''),
            'DOI': paper.get('doi', ''),
            '期刊': paper.get('journal', ''),
            '年份': paper.get('year', ''),
            '疾病领域': paper.get('disease_area', ''),
            '数据源': paper.get('data_source', ''),
            '数据可用性': paper.get('data_availability', ''),
            '预估难度': paper.get('difficulty', ''),
            '适合构建陷阱': paper.get('trap_suitability', ''),
            '核心入选理由': paper.get('rationale', ''),
            'Biomni重叠': '否',
            '验证状态': '',
            'Crossref标题': paper.get('crossref_title', ''),
            'Crossref期刊': paper.get('crossref_journal', ''),
            '标题相似度': f"{paper.get('title_similarity', 0):.0%}" if paper.get('title_similarity') else '',
            '来源': 'GPT-2调研报告',
        }

        # 设置验证状态和颜色
        if status == 'valid_match':
            row_data['验证状态'] = '✅ DOI有效+标题匹配'
            fill = green_fill
            imported_count += 1
        elif status == 'valid_partial':
            row_data['验证状态'] = '⚠️ DOI有效+部分匹配'
            fill = yellow_fill
            review_count += 1
        elif status == 'valid_mismatch':
            row_data['验证状态'] = '⚠️ DOI有效+标题不匹配'
            fill = yellow_fill
            review_count += 1
        else:  # invalid
            row_data['验证状态'] = '❌ DOI待验证 (2025/2026预发表)'
            fill = orange_fill
            pending_count += 1

        # 写入行
        for col_idx, header in enumerate(headers, 1):
            cell = ws_cns.cell(row=current_row, column=col_idx)
            cell.value = row_data.get(header, '')
            cell.fill = fill

        current_row += 1

    # ===== 导入 PubPeer 负样本 =====
    ws_pub = wb['PubPeer负样本集']
    pub_headers = [cell.value for cell in next(ws_pub.iter_rows(min_row=1, max_row=1))]
    pub_row = ws_pub.max_row + 1

    pubpeer_imported = 0

    for paper in pubpeer_papers:
        status = paper.get('status', '')

        row_data = {
            '序号': pub_row - 1,
            '问题类型': paper.get('issue_type', ''),
            '论文标题': paper.get('title', ''),
            'DOI': paper.get('doi', ''),
            '期刊': paper.get('journal', ''),
            '年份': paper.get('year', ''),
            'PubPeer链接': paper.get('pubpeer_url', ''),
            '核心问题描述': paper.get('issue_summary', ''),
            '陷阱任务设计方案': paper.get('trap_design', ''),
            '数据可用性': paper.get('data_availability', ''),
            '验证状态': '',
            'Crossref标题': paper.get('crossref_title', ''),
            '标题相似度': f"{paper.get('title_similarity', 0):.0%}" if paper.get('title_similarity') else '',
            '来源': 'GPT-2调研报告',
        }

        # 设置验证状态
        if status.startswith('valid'):
            row_data['验证状态'] = '✅ DOI有效'
            fill = green_fill
            pubpeer_imported += 1
        else:
            row_data['验证状态'] = '❌ DOI待验证'
            fill = orange_fill

        # 写入行
        for col_idx, header in enumerate(pub_headers, 1):
            cell = ws_pub.cell(row=pub_row, column=col_idx)
            cell.value = row_data.get(header, '')
            cell.fill = fill

        pub_row += 1

    # 保存
    wb.save(xlsx_path)
    wb.close()

    # 输出统计
    print("=" * 80)
    print("GPT-2 调研报告论文导入完成")
    print("=" * 80)
    print(f"\nCNS 正样本集:")
    print(f"  ✅ 完美匹配 (绿色): {imported_count} 篇")
    print(f"  ⚠️  待审核 (黄色): {review_count} 篇")
    print(f"  ❌ DOI待验证 (橙色): {pending_count} 篇")
    print(f"  总计新增: {imported_count + review_count + pending_count} 篇")
    print(f"\nPubPeer 负样本集:")
    print(f"  ✅ 有效导入: {pubpeer_imported} 篇")
    print(f"\n✓ 已保存: {xlsx_path}")

    # 更新统计
    print("\n" + "=" * 80)
    print("更新后论文清单统计")
    print("=" * 80)

    wb = load_workbook(xlsx_path, read_only=True)
    for sheet_name in ['BiomniBench已用论文', 'CNS正样本集', 'PubPeer负样本集']:
        if sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            count = ws.max_row - 1  # 减去表头
            print(f"  {sheet_name}: {count} 篇")
    wb.close()

if __name__ == '__main__':
    import_papers()
