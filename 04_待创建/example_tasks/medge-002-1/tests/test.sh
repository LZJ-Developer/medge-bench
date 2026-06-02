#!/bin/bash

# Use this file to install test dependencies and run the LLM judge evaluation.
# It will be copied to /tests/test.sh and run from the working directory.

# Copy agent output files to verifier directory for preservation and evaluation
cp /app/trace.md /logs/verifier/trace.md 2>/dev/null || echo "Warning: trace.md not found"
cp /app/answer.txt /logs/verifier/answer.txt 2>/dev/null || echo "Warning: answer.txt not found"

# Copy output files if they exist
mkdir -p /logs/verifier/output
cp /app/output/* /logs/verifier/output/ 2>/dev/null || echo "Warning: output files not found"

apt-get update
apt-get install -y curl

curl -LsSf https://astral.sh/uv/0.9.7/install.sh | sh

# Use full path to uv
export PATH="$HOME/.local/bin:$PATH"

echo "DEBUG: Checking uv installation..."
ls -la $HOME/.local/bin/uv || echo "uv not found"
echo "DEBUG: Running llm_judge.py..."

# Run the LLM judge evaluation (reads from /logs/verifier/)
$HOME/.local/bin/uv run /tests/llm_judge.py 2>&1 || echo "ERROR: uv run failed with exit code $?"

echo "DEBUG: Script completed"
