#!/usr/bin/env bash
# Fail if a file tracked by Git LFS is still an un-smudged pointer stub.
# Packaging a pointer instead of the real network yields an engine that starts
# but cannot load its weights, so refuse to build rather than ship it.
set -euo pipefail

for f in "$@"; do
  [[ -f "$f" ]] || { echo "check_lfs: missing file $f" >&2; exit 1; }
  if head -c 64 "$f" | grep -aq '^version https://git-lfs.github.com/spec/'; then
    echo "check_lfs: $f is a Git LFS pointer, not the real file." >&2
    echo "Run 'git lfs pull' (CI: actions/checkout with lfs: true)." >&2
    exit 1
  fi
done
