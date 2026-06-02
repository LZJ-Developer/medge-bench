# /// script
# dependencies = [
#   "anthropic==0.75.0",
# ]
# ///

"""
MedgeBench LLM Judge
复用 BiomniBench 的 llm_judge.py，增加对 MedgeBench 的支持
"""

import json
import os
import re
from pathlib import Path

from anthropic import Anthropic


def parse_rubric_levels(rubric_text: str) -> dict[str, dict[str, int]]:
    """Parse the rubric into {criterion_<N>: {"A": pts, "B": pts, "C": pts}}."""
    out: dict[str, dict[str, int]] = {}
    parts = re.split(r"^Criterion\s+(\d+)\s*:", rubric_text, flags=re.MULTILINE)
    for i in range(1, len(parts), 2):
        n = parts[i].strip()
        body = parts[i + 1] if i + 1 < len(parts) else ""
        levels: dict[str, int] = {}

        # Current format: single "Levels: A=X B=Y C=0" header
        m = re.search(r"Levels:\s*((?:[A-Z]=\d+\s*)+)", body)
        if m:
            for lm in re.finditer(r"([A-Z])=(\d+)", m.group(1)):
                levels[lm.group(1).upper()] = int(lm.group(2))

        # Legacy fallback: per-line "[A] (N points)"
        if not levels:
            for lm in re.finditer(r"\[([A-Z])\]\s*\(\s*(\d+)\s*points?\s*\)", body):
                levels[lm.group(1).upper()] = int(lm.group(2))

        if levels:
            out[f"criterion_{n}"] = levels
    return out


def main():
    # Read rubric from tests directory
    rubric_path = Path("/tests/rubric.txt")
    if rubric_path.exists():
        rubric = rubric_path.read_text()
    else:
        print("ERROR: rubric.txt not found in /tests/")
        reward_path = Path("/logs/verifier/reward.json")
        reward_path.parent.mkdir(parents=True, exist_ok=True)
        reward_path.write_text(json.dumps({"score": 0}, indent=2))
        return

    # Read agent outputs
    trace_path = Path("/logs/verifier/trace.md")
    answer_path = Path("/logs/verifier/answer.txt")

    trace_content = trace_path.read_text() if trace_path.exists() else ""
    answer_content = answer_path.read_text() if answer_path.exists() else ""

    if not trace_content and not answer_content:
        print("No output files found. Score: 0")
        reward_path = Path("/logs/verifier/reward.json")
        reward_path.parent.mkdir(parents=True, exist_ok=True)
        reward_path.write_text(json.dumps({"score": 0}, indent=2))
        return

    # Initialize Anthropic client
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    # Build evaluation prompt
    prompt = f"""You are an expert evaluator for a data analysis task.

Evaluate the agent's work using the following rubric:

{rubric}

Here is the agent's analysis trace:

<trace>
{trace_content if trace_content else "[No trace file provided]"}
</trace>

Here is the agent's final answer:

<answer>
{answer_content if answer_content else "[No answer file provided]"}
</answer>

For each criterion in the rubric, choose ONE level: A, B, or C — based purely on which level description best describes the agent's work. Do not output numerical points; the score for each level is computed automatically from the rubric.

You MUST respond with a JSON object in exactly this format:
{{
  "criteria": {{
    "criterion_1": {{"level": "A", "reason": "<one-sentence explanation>"}},
    "criterion_2": {{"level": "B", "reason": "<one-sentence explanation>"}},
    ...
  }},
  "overall_reasoning": "<short summary>"
}}

Each "level" value must be exactly the single character "A", "B", or "C". Only output the JSON object, nothing else."""

    # Call LLM
    response = client.messages.create(
        model=os.getenv("MODEL_NAME", "claude-sonnet-4-6"),
        max_tokens=8192,
        messages=[{"role": "user", "content": prompt}],
    )

    response_text = response.content[0].text
    print(f"Raw response (first 1000 chars): {response_text[:1000]}...")

    # Parse JSON from response
    try:
        start_idx = response_text.find('{')
        if start_idx != -1:
            brace_count = 0
            end_idx = start_idx
            for i, char in enumerate(response_text[start_idx:], start_idx):
                if char == '{':
                    brace_count += 1
                elif char == '}':
                    brace_count -= 1
                    if brace_count == 0:
                        end_idx = i + 1
                        break
            json_str = response_text[start_idx:end_idx]
            result = json.loads(json_str)
        else:
            result = json.loads(response_text)

        criteria = result.get("criteria", {})
        reasoning = result.get("overall_reasoning", "No reasoning provided")

        # Map level letters to point values
        criterion_levels = parse_rubric_levels(rubric)

        for k, c in list(criteria.items()):
            if not isinstance(c, dict):
                continue
            allowed = criterion_levels.get(k, {})
            level = (c.get("level") or "").strip().upper()
            if level in allowed:
                c["score"] = allowed[level]
            else:
                c["score"] = 0

        # Sum scores
        criterion_sum = sum(
            int(c.get("score", 0))
            for c in criteria.values()
            if isinstance(c, dict)
        )
        total_score = criterion_sum

    except (json.JSONDecodeError, ValueError) as e:
        print(f"Failed to parse JSON: {e}")
        total_score = 0
        criteria = {}
        reasoning = f"Failed to parse response: {str(e)}"

    # Clamp score
    total_score = max(0, min(100, total_score))

    print(f"Total Score: {total_score}/100")
    print(f"Criteria: {json.dumps(criteria, indent=2)}")
    print(f"Reasoning: {reasoning}")

    # Write reward.json (Harbor requirement: single "score" key)
    reward_path = Path("/logs/verifier/reward.json")
    reward_path.parent.mkdir(parents=True, exist_ok=True)
    reward_path.write_text(json.dumps({"score": total_score}, indent=2))

    # Write detailed evaluation
    evaluation_data = {
        "total_score": total_score,
        "criteria": criteria,
        "reasoning": reasoning
    }
    evaluation_path = Path("/logs/verifier/evaluation.json")
    evaluation_path.write_text(json.dumps(evaluation_data, indent=2))


if __name__ == "__main__":
    main()
