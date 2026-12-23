#!/usr/bin/env bash
# Regenerate "Ravi Karri - Resume.pdf" from resume.md.
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -x .venv/bin/python ]; then
  uv venv .venv --python 3.13
  uv pip install --python .venv/bin/python -r requirements.txt
fi

./.venv/bin/python build.py
