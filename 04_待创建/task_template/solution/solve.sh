#!/bin/bash
# Harbor solution/solve.sh - Oracle agent 参考解法
# 用途：验证任务可解性，确保 reference trace 能跑通
#
# 本脚本从 reference trace 中提取关键代码并执行
# Agent 不会看到此脚本（solution/ 不会被 COPY 到 Agent 容器）

set -e

echo "=== Oracle Agent: Running reference solution ==="

# TODO: 构建者需要填充以下内容：
# 1. 从 reference trace 中提取可执行代码
# 2. 按顺序执行分析步骤
# 3. 验证输出文件符合预期

# 示例模板：
# python3 << 'PYTHON_EOF'
# import scanpy as sc
# # ... reference trace 代码 ...
# PYTHON_EOF

echo "=== Oracle Agent: Solution complete ==="
