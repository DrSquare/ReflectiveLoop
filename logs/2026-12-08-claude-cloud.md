---
date: 2026-12-08
agent: claude
host: cloud
model: "Claude; exact model identifier not recorded"
---

## [2026-12-08] maintenance | search | Add project-local qmd index

- Owner asked to integrate qmd and index the wiki. Added `.qmd/index.yml` with three collections using repo-relative paths: `wiki`, `sources`, and `pending` (the not-admitted review drafts, excluded from unscoped searches). Contexts mark `pending` as not citable. Models are qmd 2.9.0's built-in defaults, so the checked-in config needs no `qmd trust` approval.
- Added `scripts/qmd_index.sh` (regenerates index.md, then `qmd update` and `qmd embed`), `.mcp.json` registering `qmd mcp` for Claude Code, a `.gitignore` for the local index database, a README setup section, and an AGENTS.md pointer under rule 2 and the startup checklist.
- Verified with qmd 2.9.0: keyword index built (26 wiki, 22 source, 8 pending files); `qmd search "skill library"` returns wiki and source pages; the pending draft is found only with `-c pending`; the MCP server starts and lists `query`, `get`, `multi_get`, `status`, `metadata`.
- Vector embeddings were not built here: the drafting session's network policy refuses huggingface.co, where the embedding model is hosted. Run `scripts/qmd_index.sh` locally to add vectors. Admitted-paper counts are unchanged at 22.
