#!/usr/bin/env bash
# Build the store upload zip: the zip root must contain manifest.json.
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(python3 -c "import json;print(json.load(open('extension/manifest.json'))['version'])")
mkdir -p dist
out="dist/anime-canon-assistant-${version}.zip"
rm -f "$out"
(cd extension && zip -qr "../$out" . -x '*.DS_Store' 'icons/icon.svg')
echo "Built $out"; unzip -l "$out" | tail -n +4 | head -n -2
