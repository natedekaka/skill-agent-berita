#!/usr/bin/env bash
# Pasang skill-agent-berita tanpa menimpa skill/folder yang sudah ada.
set -euo pipefail

SKILL_ID="skill-agent-berita"
REPO_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ALL_AGENTS=false

usage() {
  cat <<'EOF'
Skill Agent Berita — installer

Usage:
  ./install.sh             Pasang ke ~/.agents/skills/skill-agent-berita
  ./install.sh --all       Pasang juga ke Claude, Codex, dan OpenCode global
  ./install.sh --help      Tampilkan bantuan

Custom target:
  SKILL_INSTALL_DIR="$PWD/.opencode/skills/skill-agent-berita" ./install.sh
  SKILL_INSTALL_DIR="$HOME/.claude/skills/skill-agent-berita" ./install.sh

Installer memakai symlink. File yang sudah ada tidak ditimpa atau dihapus.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --all)
      ALL_AGENTS=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Opsi tidak dikenal: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

link_target() {
  local target="$1"
  local parent
  parent="$(dirname -- "$target")"
  mkdir -p -- "$parent"

  if [[ -L "$target" ]]; then
    local current
    current="$(readlink "$target" || true)"
    if [[ "$current" == "$REPO_DIR" ]]; then
      echo "Sudah terpasang: $target -> $REPO_DIR"
    else
      echo "Lewati $target (symlink lain sudah ada; tidak ditimpa)."
    fi
    return 0
  fi

  if [[ -e "$target" ]]; then
    echo "Lewati $target (file/folder sudah ada; tidak ditimpa)."
    return 0
  fi

  ln -s -- "$REPO_DIR" "$target"
  echo "Skill terpasang: $target -> $REPO_DIR"
}

link_base() {
  link_target "$1/$SKILL_ID"
}

chmod +x "$REPO_DIR/install.sh" "$REPO_DIR/scripts/check_article.py"

if [[ -n "${SKILL_INSTALL_DIR:-}" ]]; then
  link_target "$SKILL_INSTALL_DIR"
else
  link_base "$HOME/.agents/skills"
  if $ALL_AGENTS; then
    link_base "$HOME/.claude/skills"
    link_base "$HOME/.codex/skills"
    link_base "$HOME/.config/opencode/skills"
  fi
fi

if command -v python3 >/dev/null 2>&1; then
  if python3 -c 'import yaml' >/dev/null 2>&1; then
    echo "Pemeriksaan format siap: python3 \"$REPO_DIR/scripts/check_article.py\" article.md --strict"
  else
    echo "Catatan: checker opsional perlu PyYAML. Pasang dengan: python3 -m pip install pyyaml"
  fi
else
  echo "Catatan: checker opsional perlu Python 3; skill itu sendiri tetap bisa dipakai."
fi

cat <<EOF

Selesai. Skill ID: $SKILL_ID
OpenCode: ketik /reload atau mulai sesi baru. Agent lain: mulai sesi baru atau reload skills.

Contoh prompt:
  @$SKILL_ID Buat berita terverifikasi tentang [topik], klasifikasikan otomatis,
  sebutkan sumber + ketidakpastian, dan siapkan output WhatsApp siap copy-paste.
EOF
