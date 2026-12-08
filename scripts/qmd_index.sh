#!/usr/bin/env bash
# Build or refresh the project-local qmd search index for this repo.
# Requires qmd: npm install -g @tobilu/qmd  (or: bun install -g @tobilu/qmd)
# Keyword (BM25) search works after `qmd update`. `qmd embed` downloads the
# embedding model from Hugging Face on first run (~330 MB) and adds vectors.
set -euo pipefail
cd "$(dirname "$0")/.."
command -v qmd >/dev/null || { echo "qmd not found: npm install -g @tobilu/qmd" >&2; exit 1; }
python3 scripts/build_index.py --apply
qmd update
if [[ "${1:-}" != "--no-embed" ]]; then
  qmd embed
fi
qmd status
