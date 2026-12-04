#!/usr/bin/env bash
# Build a private Galatea package: the public skill plus your own taste.
#
# Keep your taste in personal/ at the repo root (git-ignored, never committed):
#   personal/taste.md       replaces skills/galatea/references/taste.md
#   personal/benchmarks/    is copied over skills/galatea/references/benchmarks/
#
# Run:     scripts/build-personal-skill.sh
# Output:  dist/galatea.skill, a zip with galatea/SKILL.md at its top level.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
skill="$root/skills/galatea"
personal="$root/personal"
out="$root/dist/galatea.skill"

if [ ! -d "$personal" ]; then
  echo "No personal/ folder in $root." >&2
  echo "Create it with your taste.md and/or a benchmarks/ folder, then run this again." >&2
  exit 1
fi
command -v zip >/dev/null 2>&1 || { echo "zip is not installed." >&2; exit 1; }
if git -C "$root" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  for dir in personal dist; do
    git -C "$root" check-ignore -q "$dir" ||
      echo "Warning: $dir/ is not ignored by git. Add it to .gitignore so it never gets committed." >&2
  done
fi

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

cp -R "$skill" "$tmp/galatea"
if [ -f "$personal/taste.md" ]; then
  cp "$personal/taste.md" "$tmp/galatea/references/taste.md"
fi
if [ -d "$personal/benchmarks" ]; then
  cp -R "$personal/benchmarks/." "$tmp/galatea/references/benchmarks/"
fi

# Leave out local clutter: Python caches, Finder files and eval results.
find "$tmp/galatea" -type d -name '__pycache__' -prune -exec rm -rf {} +
find "$tmp/galatea" -type f \( -name '.DS_Store' -o -name '*.pyc' \) -delete
rm -rf "$tmp/galatea/evals/results"

mkdir -p "$root/dist"
rm -f "$out"
(cd "$tmp" && zip -qrX "$out" galatea)

files="$(zipinfo -1 "$out" | grep -vc '/$')"
bytes="$(wc -c < "$out" | tr -d ' ')"
echo "Built ${out#"$root"/}: $(du -h "$out" | cut -f1 | tr -d ' ') ($bytes bytes), $files files."
