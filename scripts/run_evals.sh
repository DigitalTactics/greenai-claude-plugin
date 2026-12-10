#!/usr/bin/env bash
# Run the plugin eval suite with claude plugin eval (uses model calls on your account).
# The plugin folder (plugins/greenai-guide) holds only what the plugin directory accepts, so the evals live at the top
# of the repository. This script copies the plugin and the evals into a temporary folder, runs them there and copies
# the results back to evals/results/.
# Trigger and review cases run with the plugin only (no baseline arm) so the Skill graders are scored.
# The MCP case starts the real greenai.guide server (read-only, unauthenticated).
set -euo pipefail
cd "$(dirname "$0")/.."
RUNS="${RUNS:-3}"
REPO="$PWD"
STAGE="$(mktemp -d)"
trap 'mkdir -p "$REPO/evals/results"; cp -r "$STAGE/greenai-guide/evals/results/." "$REPO/evals/results/" 2>/dev/null || true; rm -rf "$STAGE"' EXIT
cp -r plugins/greenai-guide "$STAGE/greenai-guide"
rsync -a --exclude results evals/ "$STAGE/greenai-guide/evals/"
cd "$STAGE/greenai-guide"
claude plugin eval . --tag trigger no-trigger --runs "$RUNS" --ablation none --trust-plugin --no-publish
# Edit and Write are granted so the no-edit graders test the command, not the sandbox. The real greenai.guide server
# runs because the review links each suggestion to the page address the MCP tools return.
claude plugin eval . --tag review --runs "$RUNS" --ablation none --scaffold --allow-real-servers --mocks off \
  --allow-tools Edit Write "mcp__plugin_greenai-guide_greenai-guide__*" --trust-plugin --no-publish
claude plugin eval . --tag mcp --runs "$RUNS" --ablation none --allow-real-servers --mocks off \
  --allow-tools "mcp__plugin_greenai-guide_greenai-guide__*" --trust-plugin --no-publish
