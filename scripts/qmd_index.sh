#!/usr/bin/env bash
# Compatible wrapper; Python entry point also works on Windows.
set -euo pipefail
cd "$(dirname "$0")/.."
exec python3 scripts/qmd_sync.py "$@"
