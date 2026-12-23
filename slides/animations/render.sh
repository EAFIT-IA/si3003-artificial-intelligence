#!/usr/bin/env bash
# Renderiza las animaciones de una clase y copia los mp4 a slides/media/<clase>/.
# Uso: ./render.sh clase01   (requiere: pip install manim; no necesita LaTeX)
set -euo pipefail
cd "$(dirname "$0")"
clase="${1:?uso: ./render.sh claseNN}"
scenes=$(grep -oP '^class \K\w+(?=\(Scene\))' "$clase.py")
manim -qh --disable_caching -v WARNING "$clase.py" $scenes
mkdir -p "../media/$clase"
for s in $scenes; do
  cp "media/videos/$clase/1080p60/$s.mp4" "../media/$clase/$s.mp4"
done
echo "Listo: ../media/$clase/"
