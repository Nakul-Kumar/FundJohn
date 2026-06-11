#!/usr/bin/env python3
"""Small CI guard for obvious committed broker/webhook secrets.

This is not a replacement for gitleaks/trufflehog; it is a fast local guard
that catches the exact classes of mistakes FundJohn/ChappieFund must not make:
Discord webhooks, Alpaca key names assigned to literal values, and common API
secret variable assignments outside examples/docs/tests.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.pytest_cache'}
ALLOW_SUFFIXES = {'.md', '.mdx'}
ALLOW_FILES = {'.env.example'}
PATTERNS = [
    re.compile(r'https://discord\.com/api/webhooks/\d+/[A-Za-z0-9_.-]+'),
    re.compile(r'ALPACA_(?:API_)?SECRET\s*=\s*[A-Za-z0-9_/-]{16,}'),
    re.compile(r'APCA_API_SECRET_KEY\s*=\s*[A-Za-z0-9_/-]{16,}'),
    re.compile(r'(?:ANTHROPIC|OPENAI|TAVILY)_API_KEY\s*=\s*[A-Za-z0-9_/-]{16,}'),
]

violations: list[str] = []
for path in ROOT.rglob('*'):
    if not path.is_file():
        continue
    if any(part in SKIP_DIRS for part in path.parts):
        continue
    rel = path.relative_to(ROOT)
    if path.name in ALLOW_FILES or path.suffix in ALLOW_SUFFIXES:
        continue
    try:
        text = path.read_text(errors='ignore')
    except Exception:
        continue
    for idx, line in enumerate(text.splitlines(), start=1):
        for pat in PATTERNS:
            if pat.search(line):
                violations.append(f'{rel}:{idx}: {pat.pattern}')

if violations:
    print('Potential committed secret/webhook patterns found:')
    print('\n'.join(violations))
    sys.exit(1)
print('secret-pattern-scan: ok')
