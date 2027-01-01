#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SVG="$ROOT/assets/og-cover.svg"
PNG="$ROOT/assets/og-cover.png"

if ! command -v rsvg-convert >/dev/null 2>&1; then
  echo "rsvg-convert is required (install librsvg2-bin)." >&2
  exit 1
fi

rsvg-convert --width 1200 --height 630 --output "$PNG" "$SVG"
echo "Rendered $PNG"
