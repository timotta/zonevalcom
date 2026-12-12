#!/usr/bin/env python3
"""Syntax-checks every <script> block in the built pages with node --check."""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

DOCS = Path(__file__).parent / "docs"
failures = 0
checked = 0

for html in sorted(DOCS.rglob("*.html")):
    content = html.read_text(encoding="utf-8")
    for i, block in enumerate(re.findall(r"<script>(.*?)</script>", content, re.S)):
        if not block.strip():
            continue
        checked += 1
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write(block)
            path = f.name
        result = subprocess.run(["node", "--check", path], capture_output=True, text=True)
        if result.returncode != 0:
            failures += 1
            print(f"SYNTAX ERROR in {html.name} (script #{i + 1}):")
            print(result.stderr.strip()[:400])
        Path(path).unlink()

print(f"checked {checked} script blocks, {failures} syntax errors")
sys.exit(1 if failures else 0)
