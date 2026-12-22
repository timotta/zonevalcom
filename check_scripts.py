#!/usr/bin/env python3
"""Syntax-checks every <script> block in the built pages with node --check.

Usage: check_scripts.py [docs|docs-local]  (default: docs)
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "docs"
if not target.is_dir():
    print(f"target directory not found: {target}")
    sys.exit(2)

node = shutil.which("node")
if node is None:
    print("node is not installed or not on PATH")
    sys.exit(2)

failures = 0
checked = 0

for html in sorted(target.rglob("*.html")):
    content = html.read_text(encoding="utf-8")
    for i, block in enumerate(re.findall(r"<script[^>]*>(.*?)</script>", content, re.S)):
        if not block.strip():
            continue
        checked += 1
        path = None
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
                f.write(block)
                path = f.name
            result = subprocess.run([node, "--check", path], capture_output=True, text=True)
            if result.returncode != 0:
                failures += 1
                print(f"SYNTAX ERROR in {html.name} (script #{i + 1}):")
                print(result.stderr.strip()[:400])
        finally:
            if path:
                Path(path).unlink(missing_ok=True)

print(f"checked {checked} script blocks, {failures} syntax errors")
sys.exit(1 if failures or checked == 0 else 0)
