#!/usr/bin/env bash
# Run the plugin eval suite with claude plugin eval (uses model calls on your account).
# Trigger and review cases run with the plugin only (no baseline arm) so the Skill graders are scored.
# The MCP case starts the real greenai.guide server (read-only, unauthenticated).
set -euo pipefail
cd "$(dirname "$0")/.."
RUNS="${RUNS:-3}"
claude plugin eval . --tag trigger no-trigger --runs "$RUNS" --ablation none --trust-plugin --no-publish
# Edit and Write are granted so the no-edit graders test the command, not the sandbox.
claude plugin eval . --tag review --runs "$RUNS" --ablation none --scaffold --allow-tools Edit Write --trust-plugin --no-publish
claude plugin eval . --tag mcp --runs "$RUNS" --ablation none --allow-real-servers --mocks off \
  --allow-tools "mcp__plugin_greenai_greenai-guide__*" --trust-plugin --no-publish
