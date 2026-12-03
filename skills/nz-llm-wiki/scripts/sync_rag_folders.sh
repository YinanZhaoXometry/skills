#!/usr/bin/env bash
# Mirror the wiki (and optionally raw notes) from a flat vault into folders a RAG
# app (e.g. Cherry Studio) indexes. Idempotent: copies new/changed files and
# removes files deleted from the vault. RAG apps keep their own copy, so
# re-index the knowledge base in the app after each sync.
#
# Usage: sync_rag_folders.sh <vault> <dest> [raw-prefix ...]
#   sync_rag_folders.sh ~/vault ~/rag-kb raw.myblog
#   -> <dest>/wiki/ (wiki.md + wiki.*.md), <dest>/raw.myblog/ (raw.myblog.md + raw.myblog.*.md)
set -euo pipefail
[[ $# -ge 2 ]] || { sed -n '2,10p' "$0"; exit 1; }
VAULT="${1%/}"; DEST="${2%/}"; shift 2
mkdir -p "$DEST/wiki"
rsync -a --delete --delete-excluded --include='wiki.md' --include='wiki.*.md' --exclude='*' "$VAULT/" "$DEST/wiki/"
summary="wiki=$(find "$DEST/wiki" -name '*.md' | wc -l | tr -d ' ')"
for p in "$@"; do
  mkdir -p "$DEST/$p"
  rsync -a --delete --delete-excluded --include="$p.md" --include="$p.*.md" --exclude='*' "$VAULT/" "$DEST/$p/"
  summary+=" $p=$(find "$DEST/$p" -name '*.md' | wc -l | tr -d ' ')"
done
echo "$(date '+%F %T') $summary"
