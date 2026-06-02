#!/usr/bin/env python3
"""
应用 DOI 修正到 paper_list.xlsx
"""

from openpyxl import load_workbook
import csv

def apply_corrections():
    """读取修正建议，应用到 xlsx"""
    xlsx_path = "02_论文清单/paper_list.xlsx"
    corrections_path = "02_论文清单/doi验证/doi_corrections.tsv"

    # 读取修正建议
    corrections = {}
    with open(corrections_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    headers = lines[0].strip().split('\t')
    sheet_idx = headers.index('sheet')
    row_idx = headers.index('row')
    old_doi_idx = headers.index('old_doi')
    new_doi_idx = headers.index('new_doi')
    similarity_idx = headers.index('similarity')
    action_idx = headers.index('action')
    new_title_idx = headers.index('new_title')
    new_journal_idx = headers.index('new_journal')
    new_year_idx = headers.index('new_year')

    for line in lines[1:]:
        fields = line.strip().split('\t')

        # 跳过字段不足的行
        if len(fields) < max(sheet_idx, row_idx, old_doi_idx, new_doi_idx, similarity_idx, action_idx) + 1:
            continue

        sheet = fields[sheet_idx]
        try:
            row = int(fields[row_idx])
        except (ValueError, IndexError):
            continue

        key = (sheet, row)
        corrections[key] = {
            'old_doi': fields[old_doi_idx],
            'new_doi': fields[new_doi_idx] if len(fields) > new_doi_idx else '',
            'similarity': float(fields[similarity_idx]) if len(fields) > similarity_idx and fields[similarity_idx] else 0.0,
            'action': fields[action_idx] if len(fields) > action_idx else '',
            'new_title': fields[new_title_idx] if len(fields) > new_title_idx else '',
            'new_journal': fields[new_journal_idx] if len(fields) > new_journal_idx else '',
            'new_year': fields[new_year_idx] if len(fields) > new_year_idx else '',
        }

    print(f"读取修正建议: {len(corrections)} 条")

    # 加载 xlsx
    wb = load_workbook(xlsx_path)

    applied_count = 0
    skipped_count = 0
    review_count = 0

    sheets_to_process = ['BiomniBench已用论文', 'CNS正样本集', 'PubPeer负样本集']

    for sheet_name in sheets_to_process:
        if sheet_name not in wb.sheetnames:
            continue

        ws = wb[sheet_name]
        rows = list(ws.iter_rows(values_only=True))
        headers = rows[0]

        # 找到 DOI 列
        doi_col = None
        for i, h in enumerate(headers):
            if h == 'DOI':
                doi_col = i
                break

        if doi_col is None:
            print(f"⚠️  {sheet_name}: 找不到 DOI 列")
            continue

        # 应用修正
        for row_num in range(2, len(rows) + 1):  # 从第2行开始（跳过表头）
            key = (sheet_name, row_num)

            if key not in corrections:
                continue

            corr = corrections[key]

            # 只应用高置信度替换
            if corr['action'] == 'replace':
                old_value = ws.cell(row_num, doi_col + 1).value
                new_doi = corr['new_doi']

                if old_value != new_doi:
                    ws.cell(row_num, doi_col + 1).value = new_doi
                    applied_count += 1
                    print(f"✅ {sheet_name}#{row_num}: {old_value} → {new_doi}")
            else:
                review_count += 1

    # 保存
    wb.save(xlsx_path)
    wb.close()

    print(f"\n✅ 已应用 {applied_count} 条修正")
    print(f"⚠️  {review_count} 条待审查（相似度 < 0.7）")
    print(f"📝 已保存到: {xlsx_path}")

    # 生成审查报告
    generate_review_report(corrections)

def generate_review_report(corrections):
    """生成待审查论文报告"""
    report_path = "02_论文清单/doi验证/doi_review_needed.md"

    review_cases = []
    for key, corr in corrections.items():
        if corr['action'] == 'review':
            review_cases.append({
                'sheet': key[0],
                'row': key[1],
                'old_doi': corr['old_doi'],
                'suggested_doi': corr['new_doi'],
                'similarity': corr['similarity'],
                'suggested_title': corr['new_title'],
                'suggested_journal': corr['new_journal'],
                'suggested_year': corr['new_year'],
            })

    # 按相似度排序
    review_cases.sort(key=lambda x: x['similarity'], reverse=True)

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# DOI 待审查论文清单\n\n")
        f.write(f"共 {len(review_cases)} 篇论文需要人工审查（相似度 < 0.7）\n\n")
        f.write("## 建议处理方式\n\n")
        f.write("1. **相似度 0.5-0.7**: 可能是正确论文但标题略有差异，建议人工确认后接受\n")
        f.write("2. **相似度 < 0.5**: 标题可能不匹配真实论文，需要重新搜索或替换为真实论文\n\n")
        f.write("## 待审查清单\n\n")
        f.write("| Sheet | 行号 | 旧 DOI | 建议 DOI | 相似度 | 建议标题 | 期刊 | 年份 |\n")
        f.write("|-------|-----:|--------|----------|-------:|----------|------|------|\n")

        for case in review_cases:
            title_short = (case['suggested_title'][:50] + '...') if len(case['suggested_title']) > 50 else case['suggested_title']
            f.write(f"| {case['sheet']} | {case['row']} | `{case['old_doi']}` | `{case['suggested_doi']}` | {case['similarity']:.2f} | {title_short} | {case['suggested_journal']} | {case['suggested_year']} |\n")

        f.write(f"\n## 统计\n\n")
        high_conf = sum(1 for c in review_cases if c['similarity'] >= 0.5)
        low_conf = sum(1 for c in review_cases if c['similarity'] < 0.5)
        f.write(f"- 相似度 0.5-0.7: {high_conf} 篇\n")
        f.write(f"- 相似度 < 0.5: {low_conf} 篇\n")

    print(f"📝 审查报告已写入: {report_path}")

if __name__ == '__main__':
    apply_corrections()
