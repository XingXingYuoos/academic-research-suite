#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$ROOT/skills/academic-research-suite"
if [ ! -f "$SRC/SKILL.md" ]; then
  SRC="$ROOT"
fi

TARGETS=(
  "$HOME/.agents/skills/academic-research-suite"
  "$HOME/.claude/skills/academic-research-suite"
  "$HOME/.codex/skills/academic-research-suite"
)
if [ -d "$HOME/.gemini/config" ]; then
  TARGETS+=("$HOME/.gemini/config/skills/academic-research-suite")
fi

for DST in "${TARGETS[@]}"; do
  mkdir -p "$(dirname "$DST")"
  rm -rf "$DST"
  mkdir -p "$DST"
  cp -R "$SRC/SKILL.md" "$SRC/README.md" "$SRC/agents" "$SRC/figure_gallery" "$SRC/references" "$SRC/scripts" "$SRC/templates" "$DST/"
  echo "Installed -> $DST"
done

if command -v python3 >/dev/null 2>&1; then
  python3 "${TARGETS[0]}/scripts/verify_suite.py"
fi
