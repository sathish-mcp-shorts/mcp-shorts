#!/usr/bin/env bash
# File: setup.sh | Author: AI Assistant | Created: 2026-12-31
# Purpose: Install Python tools and the voice model into .venv/ (safe to re-run).
set -euo pipefail
cd "$(dirname "$0")/.."
command -v ffmpeg >/dev/null || { echo "ffmpeg is required" >&2; exit 1; }
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
BASE=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  # Download to a temporary name so an interrupted download is never mistaken for a good file.
  [ -f ".venv/$f" ] || { curl -sSfL -o ".venv/$f.part" "$BASE/$f" && mv ".venv/$f.part" ".venv/$f"; }
done
echo "setup ok"
