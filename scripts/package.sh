#!/usr/bin/env bash
# Builds dist/anime-canon-assistant-<version>-firefox.zip and -chrome.zip (manifest.json at the zip root).
# Chrome's build drops the Firefox-only "browser_specific_settings" key so it loads without warnings.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 - <<'PY' || { echo "No bundled data. Run: python scripts/build_data.py"; exit 1; }
import json, sys
sys.exit(0 if json.load(open("extension/data/index.json")) else 1)
PY
src=$(cat extension/data/_source.txt 2>/dev/null || echo unknown)
if [ "$src" != "data-src/shows" ] && [ "${ALLOW_LOCAL:-}" != "1" ]; then
  echo "extension/data was built from '$src', not data-src/shows. Rebuild with: python scripts/build_data.py"
  echo "(Set ALLOW_LOCAL=1 only for a private test build you will not publish.)"; exit 1
fi
version=$(python3 -c "import json;print(json.load(open('extension/manifest.json'))['version'])")
mkdir -p dist
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT

ff="dist/anime-canon-assistant-${version}-firefox.zip"; rm -f "$ff"
(cd extension && zip -qr "../$ff" . -x '*.DS_Store' 'icons/icon.svg' 'data/_source.txt')

cp -r extension "$tmp/chrome"
python3 - "$tmp/chrome/manifest.json" <<'PY'
import json, sys
p = sys.argv[1]; m = json.load(open(p)); m.pop("browser_specific_settings", None)
json.dump(m, open(p, "w"), indent=2)
PY
ch="dist/anime-canon-assistant-${version}-chrome.zip"; rm -f "$ch"
(cd "$tmp/chrome" && zip -qr "$OLDPWD/$ch" . -x '*.DS_Store' 'icons/icon.svg' 'data/_source.txt')
echo "Built $ff and $ch"
