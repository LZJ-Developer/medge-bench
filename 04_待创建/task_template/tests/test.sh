#!/bin/bash

# MedgeBench 评测脚本
# 用途：复制 Agent 输出 → 运行 LLM Judge → 运行程序化验证

set -e

echo "=== MedgeBench Evaluation ==="

# Step 1: 复制 Agent 输出到 verifier 目录
echo "[1/4] Copying agent outputs..."
cp /app/trace.md /logs/verifier/trace.md 2>/dev/null || echo "Warning: trace.md not found"
cp /app/answer.txt /logs/verifier/answer.txt 2>/dev/null || echo "Warning: answer.txt not found"

# Step 2: 安装 uv（Python 包管理器）
echo "[2/4] Installing uv..."
apt-get update -qq
apt-get install -y -qq curl
curl -LsSf https://astral.sh/uv/0.9.7/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"

# Step 3: 运行 LLM Judge（80% 权重）
echo "[3/4] Running LLM Judge..."
uv run /tests/llm_judge.py 2>&1 || {
    echo "ERROR: LLM Judge failed"
    echo '{"score": 0}' > /logs/verifier/reward.json
    exit 1
}

# 读取 LLM Judge 分数
llm_score=$(python3 -c "import json; print(json.load(open('/logs/verifier/reward.json'))['score'])")
echo "LLM Judge score: $llm_score / 100"

# Step 4: 运行程序化验证（20% 权重）
echo "[4/4] Running programmatic verification..."
if [ -f /tests/verify.py ]; then
    uv run /tests/verify.py 2>&1 || {
        echo "Warning: Programmatic verification failed, using 0"
        verify_score=0
    }

    # 读取验证分数
    if [ -f /logs/verifier/verify_score.json ]; then
        verify_score=$(python3 -c "import json; print(json.load(open('/logs/verifier/verify_score.json'))['score'])")
    else
        verify_score=0
    fi
    echo "Verification score: $verify_score / 100"
else
    echo "No verify.py found, skipping programmatic verification"
    verify_score=0
fi

# Step 5: 加权组合最终分数
echo "=== Computing final score ==="
python3 << EOF
import json

llm_score = $llm_score
verify_score = $verify_score
llm_weight = 0.8
verify_weight = 0.2

final_score = int(llm_score * llm_weight + verify_score * verify_weight)
final_score = max(0, min(100, final_score))

print(f"LLM Judge: {llm_score} × {llm_weight} = {llm_score * llm_weight}")
print(f"Verification: {verify_score} × {verify_weight} = {verify_score * verify_weight}")
print(f"Final score: {final_score} / 100")

# 写入最终分数（Harbor 要求）
with open('/logs/verifier/reward.json', 'w') as f:
    json.dump({"score": final_score}, f, indent=2)

# 写入详细评估数据
eval_data = {
    "llm_score": llm_score,
    "verify_score": verify_score,
    "llm_weight": llm_weight,
    "verify_weight": verify_weight,
    "final_score": final_score
}
with open('/logs/verifier/evaluation_summary.json', 'w') as f:
    json.dump(eval_data, f, indent=2)
EOF

echo "=== Evaluation complete ==="
