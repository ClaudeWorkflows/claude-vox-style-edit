#!/bin/bash
# Checks what this computer has and prepares the rest in ~/.cache/reel-maker. Nothing else on the computer is changed.
#   bash setup.sh          only look and report
#   bash setup.sh install  download the missing parts
set -e
H="$HOME/.cache/reel-maker"; ok=1; say(){ printf '%-14s %s\n' "$1" "$2"; }
command -v ffmpeg >/dev/null && say ffmpeg ready || { say ffmpeg "missing: joins pictures and sound (Mac: brew install ffmpeg)"; ok=0; }
command -v node >/dev/null && say node ready || { say node "missing: draws the pictures (get it from nodejs.org)"; ok=0; }
command -v python3 >/dev/null && say python3 ready || { say python3 "missing: cuts out photos and mixes sound (get it from python.org)"; ok=0; }
if [ "$1" = install ]; then
  [ $ok = 1 ] || { echo "Install the missing tools above first."; exit 1; }
  mkdir -p "$H"; [ -d "$H/venv" ] || python3 -m venv "$H/venv"
  "$H/venv/bin/pip" install -q --upgrade pip
  "$H/venv/bin/pip" install -q numpy scipy pillow opencv-python-headless onnxruntime rembg pymatting pocketsphinx
  (cd "$H" && { [ -f package.json ] || echo '{"private":true}' > package.json; } && npm install --silent playwright && npx playwright install chromium)
fi
[ -x "$H/venv/bin/python" ] && "$H/venv/bin/python" -c "import numpy,scipy,PIL,cv2,onnxruntime,rembg,pymatting,pocketsphinx" 2>/dev/null && say "photo+sound" ready || say "photo+sound" "missing: run  bash setup.sh install"
[ -d "$H/node_modules/playwright" ] && say browser ready || say browser "missing: run  bash setup.sh install"
echo "Python to use: $H/venv/bin/python"
