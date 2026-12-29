#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
OJ="$HOME/.openjarvis"
export PATH="$HOME/.local/bin:$PATH"
command -v jarvis >/dev/null || curl -fsSL https://open-jarvis.github.io/OpenJarvis/install.sh | bash
mkdir -p "$OJ"
for f in SOUL USER MEMORY; do
  [ -e "$OJ/$f.md" ] || cp "$HERE/templates/$f.md" "$OJ/$f.md"
done
[ -e "$OJ/config.toml" ] && cp "$OJ/config.toml" "$OJ/config.toml.bak.$(date +%s)"
python3 "$HERE/configure.py" "$OJ/config.toml"
if [ -d "$OJ/src" ]; then
  (cd "$OJ/src" && uv pip install --python "$OJ/.venv/bin/python" -e ".[speech]" kokoro)
fi
echo "Done. Edit $OJ/USER.md, then run: jarvis chat --voice"
