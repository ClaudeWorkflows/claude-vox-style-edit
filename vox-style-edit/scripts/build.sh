#!/bin/bash
# bash build.sh <reel folder> [draft|final]   pictures, sound, film and checks in one go
set -e
H="$(cd "$(dirname "$0")" && pwd)"; PY="$HOME/.cache/reel-maker/venv/bin/python"; R="${1:?Give the reel folder}"; M="${2:-final}"
node "$H/render.mjs" "$R" info; node "$H/render.mjs" "$R" "$M"; "$PY" "$H/mix.py" "$R" "$M"
if [ "$M" = draft ]; then "$PY" "$H/check.py" "$R" out/draft.mp4; else "$PY" "$H/check.py" "$R"; fi
