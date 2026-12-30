#!/usr/bin/env python3
"""Refresh the checkout-local QMD index, check inventory and search isolation.

Run from any directory with Python 3 and qmd 2.9+ (tested 2.9.0).
Keyword indexing and integrity checks finish before optional model downloads.
"""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
COLLECTIONS = {"wiki": ROOT / "wiki", "sources": ROOT / "sources",
               "pending": ROOT / "agenda/llm-wiki-ops/pending-ingestions"}

def run(cmd, capture=False):
    result = subprocess.run(cmd, cwd=ROOT, check=True, text=True,
                            encoding="utf-8", errors="replace",
                            stdout=subprocess.PIPE if capture else None)
    return result.stdout or ""

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-embed", action="store_true", help="BM25 only, no model download")
    parser.add_argument("--verify-only", action="store_true", help="Verify existing index, do not rebuild")
    parser.add_argument("--embed-pending", action="store_true", help="Also embed explicitly excluded review drafts")
    args = parser.parse_args()
    qmd = shutil.which("qmd")
    if not qmd:
        parser.error("qmd not found; install npm install -g @tobilu/qmd@2.9.0")
    if not args.verify_only:
        run([sys.executable, "scripts/build_index.py", "--apply"])
        run([sys.executable, "scripts/validate_wiki.py"])
        run([qmd, "update"])
    if not (ROOT / ".qmd/index.sqlite").is_file():
        raise SystemExit("No project-local index.sqlite; refusing to validate a global index")
    listed = run([qmd, "collection", "list"], capture=True)
    if not re.search(r"(?m)^pending\s+\(qmd://pending/\)\s+\[excluded\]", listed):
        raise SystemExit("Pending collection is not excluded from default searches")
    for name, directory in COLLECTIONS.items():
        expected = {p.relative_to(directory).as_posix() for p in directory.rglob("*.md") if p.is_file()}
        actual = set(re.findall(r"qmd://" + name + r"/([^\r\n]+)", run([qmd, "ls", name], capture=True)))
        if actual != expected:
            raise SystemExit(f"{name}: index differs: missing={sorted(expected-actual)} stale={sorted(actual-expected)}")
        print(f"PASS {name}: {len(expected)} indexed Markdown documents")
    results = json.loads(run([qmd, "search", "Meta-Harness", "--json"], capture=True))
    if not results or any(not x["file"].startswith(("qmd://wiki/", "qmd://sources/")) for x in results):
        raise SystemExit("Default BM25 search missing known document or contains non-admitted collection")
    result = json.loads(run([qmd, "search", "not admitted", "-c", "pending", "--json"], capture=True))
    if result and any(not x["file"].startswith("qmd://pending/") for x in result):
        raise SystemExit("Explicit pending search escaped its collection")
    print("PASS default BM25 scope and pending collection isolation")
    if not args.no_embed and not args.verify_only:
        for name in ("wiki", "sources") + (("pending",) if args.embed_pending else ()):
            run([qmd, "embed", "-c", name, "--timeout", "0"])
    run([qmd, "status"])

if __name__ == "__main__":
    main()
