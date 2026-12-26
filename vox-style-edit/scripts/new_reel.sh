#!/bin/bash
# bash new_reel.sh <folder> [tall|wide] [example]   makes an empty reel folder ("example" fills it with the finished Moon reel). Existing files are kept.
set -e
S="$(cd "$(dirname "$0")/.." && pwd)"; D="${1:?Give a folder name}"; mkdir -p "$D"/{photos,voice,img,out,sounds}
cp -R "$S/engine" "$D/"; mv "$D/engine/index.html" "$D/index.html"; cp -n "$S"/sounds/*.wav "$D/sounds/" 2>/dev/null || true
[ -f "$D/settings.js" ] || { [ "$2" = wide ] && echo 'window.SIZE={W:1920,H:1080};' || echo 'window.SIZE={W:1080,H:1920};'; } > "$D/settings.js"
if [ "$3" = example ]; then cp -Rn "$S/example/." "$D/" 2>/dev/null || true; fi
[ -f "$D/words.js" ] || echo 'window.WORDS={};' > "$D/words.js"
[ -f "$D/script.txt" ] || : > "$D/script.txt"
echo "Ready: $D"
