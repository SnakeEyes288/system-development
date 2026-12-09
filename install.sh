#!/usr/bin/env bash
# Universal System Development Skill - Auto-Installer for macOS / Linux
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=========================================================="
echo " 🚀 System Development Skill - Multi-Agent Installer"
echo "=========================================================="

TARGETS=(
  "$HOME/.gemini/config/skills/system-development"
  "$HOME/.agents/skills/system-development"
  "$HOME/.claude/skills/system-development"
  "$HOME/.codex/skills/system-development"
)

ITEMS=("SKILL.md" "CONTEXT.md" "README.md" "references" "scripts" "tests" "docs")

for dest in "${TARGETS[@]}"; do
  mkdir -p "$dest"
  if [[ "$(cd "$dest" && pwd -P)" == "$(cd "$SCRIPT_DIR" && pwd -P)" ]]; then continue; fi
  if [[ -f "$dest/SKILL.md" ]] && grep -Eq '^name: system-development[[:space:]]*$' "$dest/SKILL.md"; then
    archive=""
    for item in assets/ui-catalog references/ui-catalog.md references/ui-matrix.md scripts/ui_catalog.py scripts/ui_matrix.py tests/test_ui_catalog.py tests/test_ui_matrix.py; do
      if [[ -e "$dest/$item" ]]; then
        if [[ -z "$archive" ]]; then
          archive="$(mktemp -d)"
          echo "Previous UI catalog files: $archive"
        fi
        mkdir -p "$archive/$(dirname "$item")"
        mv -- "$dest/$item" "$archive/$item"
      fi
    done
  fi
  for item in "${ITEMS[@]}"; do
    if [ -e "$SCRIPT_DIR/$item" ]; then
      cp -R "$SCRIPT_DIR/$item" "$dest/"
    fi
  done
  echo " [OK] Installed successfully to: $dest"
done

echo ""
echo "🎉 Installation complete! Available to your AI Agents."
