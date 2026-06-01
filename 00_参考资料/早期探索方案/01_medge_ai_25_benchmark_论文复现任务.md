# Medge AI 2.5 benchmark构建

## 论文复现任务

有直接资料参考的科研级数据分析（金标准，评价指标是完成率和复现情况，银标准是专家打分）<cite doc-id="OHLrwcC5Liy9EKk6xn5cHOIDnog" file-type="wiki" title="基于公开生物医学数据库的大模型Agent科研复现能力评测研究计划" type="doc"></cite>

- CHARLS数据库论文复现（完成demo，需要严格实验，N≈10）
- UKB数据库论文复现（完成demo，需要严格实验，N≈10）
- 私有数据库论文复现（协和推进中，N≈5）

### 复现论文

### 论文1

<figure view-type="Preview"><source href="https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/authcode/?code=ODRmZWI0NGRjNjU1N2ZlMGQ3NDAyYjQzZmYyZjY4YWRfYjkwZDFmMGFjODhjNGRlNWExMTY0NWJjMmYxNTQyZDdfSUQ6NzYyMTg2NjQ2NTEwMTI4NjM1N18xNzc5OTM5OTA0OjE3Nzk5NDM1MDRfVjM" mime="application/pdf" token="DY2MbR8EPoSTgfxL1Sbcj5b7nTd"/></figure>

### 论文2

<figure view-type="Preview"><source href="https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/authcode/?code=Mjk4ZmUzNmU4NmU1ZGJkOGNjZjIxOGNhMmU5NzUxMDRfYjhlMjgyOTllODk3MjUxZDVhYzQ3YjI4NDhhYTE1ZjFfSUQ6NzYyMTg2ODE2ODYwOTE1NjI4OV8xNzc5OTM5OTA0OjE3Nzk5NDM1MDRfVjM" mime="application/pdf" token="MyUMbdg4goITjMx8a0zcGc82nke"/></figure>

### 论文3

<figure view-type="Preview"><source href="https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/authcode/?code=M2E0MTM4ZDYyNjMzZTE4ZmQ3NDQxNDk5MDBhYWIwN2RfODY3YWQ3ZjZlMzljNjBkZTA5MzAyNWE1OTE4MTQyNjJfSUQ6NzYyMTg2ODIzMzAyOTEyNzM5MF8xNzc5OTM5OTA0OjE3Nzk5NDM1MDRfVjM" mime="application/pdf" token="Zhc1bpZNQoLUkGxHrwxcGNaKn0W"/></figure>

### 论文4

<figure view-type="Preview"><source href="https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/authcode/?code=NTk4NGUzZDlkMDI3N2VjNTUwZWQzOThjZDY1ZDExMjhfYTQwMTJmZDlhNTdjNjJiNzBhOTliYWQ4NTYyOGEzYzFfSUQ6NzYyMTg2ODM2MDEzMjc0MjA3M18xNzc5OTM5OTA0OjE3Nzk5NDM1MDRfVjM" mime="application/pdf" token="KDHxbTGyFoQJ6SxjqppczddMnff"/></figure>

### 论文5

<figure view-type="Preview"><source href="https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/authcode/?code=ZTk4ZTk1NGU4ZjcyYjY2YmNmZTcxNTEyZjI1NjkzNmRfOWNjNmVmMDcwMzY2NTE4YmM3ZTA1ZDQyNDRkYzVkYjdfSUQ6NzYyMTg2ODc1ODE4OTU1ODcxMl8xNzc5OTM5OTA0OjE3Nzk5NDM1MDRfVjM" mime="application/pdf" token="WKXWbkl0Yo23Spx6s1ZcQ7ynn4e"/></figure>

### 论文6

<figure view-type="Preview"><source href="https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/authcode/?code=ZTRhOGMwNzdiNWFkYTdiYTc1ZDZmZDhlZTQxY2YyMmZfNjZjZGM2NTZhNTM2MWEyY2QxYTQ2YzU0OGFkNGJhMTNfSUQ6NzYyMTg2ODgyMjAxMTMzMzg1Nl8xNzc5OTM5OTA0OjE3Nzk5NDM1MDRfVjM" mime="application/pdf" token="JmWubE2gvoHxWPxYOQgcxb7Qnaf"/></figure>

资料

复现资料

通过网盘分享的文件：论文复现6篇
链接: https://pan.baidu.com/s/1FXfX0W5ntvrOq-7696qfaA?pwd=4vpb 提取码: 4vpb
--来自百度网盘超级会员v4的分享
有6篇文章 剩下的文章使用的数据实在太大了

负样本

<cite type="user" user-id="ou_cb18935ca2073c9af99db1bc4acd1dfd" user-name="利友诚"></cite> 找到一例负样本 这个文章是明确有问题的通过网盘分享的文件：Macrophages depletion alleviates lung injury by modulating AKT3GXP4 following ventilator associated pneumonia.rar
链接: https://pan.baidu.com/s/1l-uTS2pnK5a5v_DlqzZsSQ?pwd=v4gp 提取码: v4gp

1. 创新能力

   1. 研究计划设计（银标准，专家打分）（完成demo，需要严格实验，N≈10）
   2. 无直接资料参考的科研级数据分析（银标准，专家打分）（完成demo，需要严格实验，N≈20）

      1. 给定研究计划基于给定数据库数据分析（N≈10）
      2. 给定模糊方向的数据分析（N≈5）
      3. 自主数据分析（N≈5）