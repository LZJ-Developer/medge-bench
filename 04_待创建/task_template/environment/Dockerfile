FROM medge-base:latest

# 基础镜像已包含：
# - Python 3 + pip
# - R + R packages
# - 常用工具（curl, wget, git）

# 复制数据到容器（Agent 可读）
COPY data/* /app/data/

# 禁止复制以下内容（Agent 不可见）：
# - tests/（评测脚本）
# - cheat_sheet.md（作弊指南）
# - expected_outputs/（ground truth）

WORKDIR /app
