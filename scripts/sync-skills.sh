#!/usr/bin/env bash
#
# Link every skill in ./skills into the global skills directories used by
# the coding agents on this machine. The repository stays the single source
# of truth; agents read the skills through symlinks.
#
# Usage:
#   ./scripts/sync-skills.sh              # create/update links
#   ./scripts/sync-skills.sh --dry-run    # show what would change
#   ./scripts/sync-skills.sh --prune      # also drop links to deleted skills
#   ./scripts/sync-skills.sh --skill tdd  # operate on one skill
#
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_ROOT="$REPO_ROOT/skills"

# Every personally authored skill carries this namespace prefix. "/" is not
# legal in a skill name (agents require ^[a-z0-9-]+$), so a hyphen is used.
PREFIX="nz-"

# Global skills directories, one line per agent. `<agent-home>` must already
# exist for the target to be managed, so syncing on a machine without a given
# agent is a no-op for that agent.
TARGET_DIRS=(
  "$HOME/.agents/skills"   # Kimi Code CLI (shared canonical store)
  "$HOME/.codex/skills"    # Codex   ($CODEX_HOME/skills)
  "$HOME/.claude/skills"   # Claude Code
  "$HOME/.zcode/skills"    # ZCode
  "$HOME/.cursor/skills"   # Cursor
)

DRY_RUN=0
PRUNE=0
ONLY=""

usage() {
  sed -n '2,12p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
  exit "${1:-0}"
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=1 ;;
    --prune)   PRUNE=1 ;;
    --skill)   ONLY="${2:-}"; shift ;;
    -h|--help) usage 0 ;;
    *) echo "unknown argument: $1" >&2; usage 1 ;;
  esac
  shift
done

if [[ ! -d "$SKILLS_ROOT" ]]; then
  echo "error: $SKILLS_ROOT does not exist" >&2
  exit 1
fi

errors=0
links=0
updated=0
removed=0

warn()  { printf '  warning: %s\n' "$*" >&2; }
error() { printf '  error:   %s\n' "$*" >&2; errors=$((errors + 1)); }
plan()  { printf '  %s %s\n' "$([[ $DRY_RUN -eq 1 ]] && echo 'would' || echo '     ')" "$*"; }

# Read a top-level key from the YAML frontmatter of SKILL.md.
frontmatter_value() {
  local md="$1" key="$2" value
  value="$(awk -v key="$key" '
    NR == 1 && $0 != "---" { exit }
    NR > 1 && $0 == "---" { exit }
    NR > 1 && index($0, key ":") == 1 {
      sub("^" key ":[[:space:]]*", "")
      print
      exit
    }
  ' "$md")"
  value="${value%\"}"; value="${value#\"}"
  value="${value%\'}"; value="${value#\'}"
  printf '%s' "$value"
}

validate_skill() {
  local name="$1" dir="$SKILLS_ROOT/$1" md="$SKILLS_ROOT/$1/SKILL.md"
  local fm_name fm_desc

  if [[ ! -f "$md" ]]; then
    error "$name: missing SKILL.md"
    return 1
  fi

  if [[ "$name" != "$PREFIX"* ]]; then
    error "$name: skill names must start with '$PREFIX'"
  fi

  if [[ ! "$name" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
    error "$name: invalid skill name (use lowercase letters, digits and single hyphens)"
  fi

  fm_name="$(frontmatter_value "$md" name)"
  fm_desc="$(frontmatter_value "$md" description)"

  if [[ -z "$fm_name" ]]; then
    error "$name: SKILL.md frontmatter has no name"
  elif [[ "$fm_name" != "$name" ]]; then
    error "$name: frontmatter name '$fm_name' does not match directory name"
  fi

  if [[ -z "$fm_desc" ]]; then
    error "$name: SKILL.md frontmatter has no description"
  fi

  [[ $errors -eq 0 ]]
}

# Create or repair the link for one skill in one target directory.
link_into() {
  local name="$1" skill_dir="$2" target="$3" dest="$target/$name" current=""

  if [[ -L "$dest" ]]; then
    current="$(readlink "$dest")"
    if [[ "$current" == "$skill_dir" ]]; then
      return 0
    fi
    # Replace links that point into this repo (stale path) or are broken.
    if [[ "$current" == "$REPO_ROOT"/* || ! -e "$dest" ]]; then
      plan "update $dest -> $skill_dir"
      updated=$((updated + 1))
      if [[ $DRY_RUN -eq 0 ]]; then
        rm -f "$dest"
        ln -s "$skill_dir" "$dest"
      fi
      return 0
    fi
    error "$name: $dest is a symlink to $current (owned by something else)"
    return 1
  fi

  if [[ -e "$dest" ]]; then
    error "$name: $dest exists and is not a symlink; move it away first"
    return 1
  fi

  plan "link   $dest -> $skill_dir"
  links=$((links + 1))
  if [[ $DRY_RUN -eq 0 ]]; then
    ln -s "$skill_dir" "$dest"
  fi
}

# Remove repo-owned links whose skill folder no longer exists.
prune_target() {
  local target="$1" entry current name
  [[ -d "$target" ]] || return 0
  for entry in "$target"/*; do
    [[ -L "$entry" ]] || continue
    current="$(readlink "$entry")"
    case "$current" in
      "$REPO_ROOT"/skills/*)
        name="$(basename "$current")"
        if [[ -n "$ONLY" && "$name" != "$ONLY" ]]; then
          continue
        fi
        if [[ ! -d "$SKILLS_ROOT/$name" ]]; then
          plan "remove $entry (skill no longer in repo)"
          removed=$((removed + 1))
          [[ $DRY_RUN -eq 1 ]] || rm -f "$entry"
        fi
        ;;
    esac
  done
}

names=()
for dir in "$SKILLS_ROOT"/*/; do
  [[ -d "$dir" ]] || continue
  name="$(basename "$dir")"
  [[ "$name" == .* ]] && continue
  [[ -n "$ONLY" && "$name" != "$ONLY" ]] && continue
  names+=("$name")
done

if [[ ${#names[@]} -eq 0 ]]; then
  echo "no skills found in $SKILLS_ROOT" >&2
  exit 1
fi

echo "Repository: $REPO_ROOT"
[[ $DRY_RUN -eq 1 ]] && echo "Mode:       dry run"
echo

echo "Validating ${#names[@]} skill(s)..."
for name in "${names[@]}"; do
  validate_skill "$name" || true
done

if [[ $errors -gt 0 ]]; then
  echo
  echo "Validation failed; no links changed." >&2
  exit 1
fi
echo "  ok"
echo

for target in "${TARGET_DIRS[@]}"; do
  parent="$(dirname "$target")"
  if [[ ! -d "$parent" ]]; then
    echo "Skipping $target (agent not installed)"
    continue
  fi

  if [[ ! -d "$target" ]]; then
    if [[ $DRY_RUN -eq 1 ]]; then
      echo "Would create $target"
    else
      mkdir -p "$target"
      echo "Created $target"
    fi
  fi

  echo "Syncing -> $target"
  for name in "${names[@]}"; do
    link_into "$name" "$SKILLS_ROOT/$name" "$target" || true
  done

  if [[ $PRUNE -eq 1 ]]; then
    prune_target "$target"
  fi
  echo
done

if [[ $errors -gt 0 ]]; then
  echo "Finished with $errors error(s)." >&2
  exit 1
fi

echo "Done: $links created, $updated updated, $removed removed."
