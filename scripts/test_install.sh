#!/usr/bin/env bash
# Check which harnesses install.sh writes to. Runs against a temporary HOME.
set -euo pipefail

INSTALL="$(cd "$(dirname "$0")" && pwd)/install.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

# check <case> <existing harness dirs> <expected harnesses> [VAR=value...]
check() {
  local name="$1" existing="$2" expected="$3" home="$TMP/$1" actual="" dir
  shift 3
  mkdir -p "$home"
  for dir in $existing; do mkdir -p "$home/.$dir"; done
  env -u INSTALL_CLAUDE -u INSTALL_GROK -u INSTALL_CODEX HOME="$home" "$@" bash "$INSTALL" >/dev/null
  for dir in claude codex grok; do
    if [[ -f "$home/.$dir/skills/principal-software-architect/SKILL.md" ]]; then actual+="$dir "; fi
  done
  if [[ -f "$home/.claude/agents/principal-software-architect.md" ]]; then actual+="agent "; fi
  if [[ "${actual% }" != "$expected" ]]; then
    echo "FAIL $name: expected '$expected', got '${actual% }'" >&2
    exit 1
  fi
  echo "ok $name"
}

check clean-home "" "claude grok agent"
check detects-codex "codex" "claude codex grok agent"
check forces-codex "" "claude codex grok agent" INSTALL_CODEX=1
check opts-out "claude codex grok" "" INSTALL_CLAUDE=0 INSTALL_CODEX=0 INSTALL_GROK=0
check only-codex "claude codex grok" "codex" INSTALL_CLAUDE=0 INSTALL_GROK=0
