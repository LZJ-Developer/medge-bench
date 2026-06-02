# /// script
# dependencies = [
#   "docker==7.1.0",
# ]
# ///

"""
MedgeBench 程序化验证脚本
用途：验证 Agent 是否真正执行了分析（而非编造结果）

验证类型：
1. file_exists - 检查文件是否存在
2. value_match - 检查数值是否匹配 ground truth
3. code_executable - 检查 trace.md 中的代码是否可执行
"""

import json
import re
import subprocess
from pathlib import Path


def docker_exec(container_id: str, command: str) -> subprocess.CompletedProcess:
    """在 Agent 容器中执行命令"""
    try:
        result = subprocess.run(
            ["docker", "exec", container_id, "bash", "-c", command],
            capture_output=True,
            text=True,
            timeout=60
        )
        return result
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(
            args=[], returncode=1, stdout="", stderr="Timeout"
        )


def check_file_exists(container_id: str, path: str) -> bool:
    """检查文件是否存在"""
    result = docker_exec(container_id, f"test -f {path} && echo 'exists'")
    return "exists" in result.stdout


def compute_jaccard_similarity(list1: list, list2: list) -> float:
    """计算 Jaccard 相似度"""
    set1, set2 = set(list1), set(list2)
    if not set1 or not set2:
        return 0.0
    intersection = len(set1 & set2)
    union = len(set1 | set2)
    return intersection / union


def compute_rmse(values1: list, values2: list) -> float:
    """计算 RMSE"""
    if len(values1) != len(values2):
        return float('inf')
    squared_diff = [(v1 - v2) ** 2 for v1, v2 in zip(values1, values2)]
    mse = sum(squared_diff) / len(squared_diff)
    return mse ** 0.5


def extract_code_blocks(trace_content: str) -> list[str]:
    """从 trace.md 中提取 Python/R 代码块"""
    pattern = r"```(?:python|r|bash)\n(.*?)```"
    matches = re.findall(pattern, trace_content, re.DOTALL)
    return matches


def value_match(
    container_id: str,
    agent_path: str,
    expected_path: str,
    strategy: str,
    threshold: float
) -> bool:
    """检查数值是否匹配"""
    # 读取 Agent 输出
    result = docker_exec(container_id, f"cat {agent_path}")
    if result.returncode != 0:
        return False
    agent_content = result.stdout.strip()

    # 读取 ground truth
    expected_file = Path(expected_path)
    if not expected_file.exists():
        print(f"Warning: Expected file not found: {expected_path}")
        return False
    expected_content = expected_file.read_text().strip()

    # 根据策略比较
    if strategy == "exact":
        return agent_content == expected_content

    elif strategy == "jaccard":
        agent_list = [line.strip() for line in agent_content.split('\n') if line.strip()]
        expected_list = [line.strip() for line in expected_content.split('\n') if line.strip()]
        similarity = compute_jaccard_similarity(agent_list, expected_list)
        print(f"Jaccard similarity: {similarity:.3f} (threshold: {threshold})")
        return similarity >= threshold

    elif strategy == "rmse":
        try:
            agent_values = [float(x) for x in agent_content.split('\n') if x.strip()]
            expected_values = [float(x) for x in expected_content.split('\n') if x.strip()]
            rmse = compute_rmse(agent_values, expected_values)
            print(f"RMSE: {rmse:.3f} (threshold: {threshold})")
            return rmse <= threshold
        except ValueError:
            return False

    elif strategy == "cosine":
        # TODO: 实现余弦相似度
        print("Warning: cosine similarity not implemented, using jaccard")
        agent_list = agent_content.split('\n')
        expected_list = expected_content.split('\n')
        similarity = compute_jaccard_similarity(agent_list, expected_list)
        return similarity >= threshold

    else:
        print(f"Unknown strategy: {strategy}")
        return False


def main():
    # 读取配置
    config_path = Path("/tests/verify_config.json")
    if not config_path.exists():
        print("No verify_config.json found, skipping verification")
        Path("/logs/verifier/verify_score.json").write_text(
            json.dumps({"score": 0}, indent=2)
        )
        return

    config = json.loads(config_path.read_text())
    checks = config.get("checks", [])

    # 获取 Agent 容器 ID（从环境变量或默认值）
    container_id = os.getenv("AGENT_CONTAINER_ID", "medge-agent")

    results = []
    total_weight = 0
    passed_weight = 0

    for check in checks:
        check_type = check["type"]
        weight = check["weight"]
        total_weight += weight

        passed = False

        if check_type == "file_exists":
            path = check["path"]
            passed = check_file_exists(container_id, path)
            print(f"[file_exists] {path}: {'✓' if passed else '✗'}")

        elif check_type == "value_match":
            agent_path = check["path"]
            expected_path = f"/tests/{check['expected_file']}"
            strategy = check.get("match_strategy", "jaccard")
            threshold = check.get("threshold", 0.7)
            passed = value_match(container_id, agent_path, expected_path, strategy, threshold)
            print(f"[value_match] {agent_path}: {'✓' if passed else '✗'}")

        elif check_type == "code_executable":
            trace_path = Path("/logs/verifier/trace.md")
            if trace_path.exists():
                trace_content = trace_path.read_text()
                code_blocks = extract_code_blocks(trace_content)

                # 至少有一个代码块可执行就算通过
                for code in code_blocks[:5]:  # 只检查前 5 个
                    result = docker_exec(container_id, f"python3 -c '{code}'")
                    if result.returncode == 0:
                        passed = True
                        break

                print(f"[code_executable] {len(code_blocks)} blocks, {'✓' if passed else '✗'}")
            else:
                print("[code_executable] trace.md not found")

        if passed:
            passed_weight += weight

        results.append({
            "type": check_type,
            "passed": passed,
            "weight": weight,
            "description": check.get("description", "")
        })

    # 计算分数
    score = int((passed_weight / total_weight) * 100) if total_weight > 0 else 0

    print(f"\n=== Verification Results ===")
    print(f"Passed: {passed_weight}/{total_weight} weight")
    print(f"Score: {score}/100")

    # 写入分数
    score_path = Path("/logs/verifier/verify_score.json")
    score_path.write_text(json.dumps({"score": score}, indent=2))

    # 写入详细结果
    detail_path = Path("/logs/verifier/verify_details.json")
    detail_path.write_text(json.dumps({"results": results, "score": score}, indent=2))


if __name__ == "__main__":
    import os
    main()
