#!/usr/bin/env bash
# File: build.sh | Author: AI Assistant | Created: 2026-12-31
# Purpose: Test an episode's code, then build its narration, video and thumbnail.
# Usage: scripts/build.sh ep02
set -euo pipefail
cd "$(dirname "$0")/.."
EP="episodes/${1:?usage: scripts/build.sh epNN}"
for t in "$EP"/test_*.py; do
  # Concept episodes have no code, so an unmatched pattern is skipped, not an error.
  if [ -e "$t" ]; then .venv/bin/python "$t"; else echo "no code tests in $EP"; fi
done
.venv/bin/python src/narrate.py "$EP" .venv/kokoro-v1.0.onnx .venv/voices-v1.0.bin
node src/render.cjs "$EP" "$EP/$1.mp4"
ffmpeg -y -loglevel error -ss 5.4 -i "$EP/$1.mp4" -frames:v 1 "$EP/thumbnail.jpg"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of compact "$EP/$1.mp4"
