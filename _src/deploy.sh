#!/bin/sh
# Publish only the built website to the gh-pages branch.
# The generator (_src/), README, LICENSE and .gitignore stay on main and are not served at hinduquest.com.
# Run after committing on main:  sh _src/deploy.sh
set -e
cd "$(dirname "$0")/.."
git fetch -q origin +refs/heads/gh-pages:refs/remotes/origin/gh-pages
TMP=$(mktemp -d); IDX=$(mktemp -u)
git archive HEAD | tar -x -C "$TMP"
rm -rf "$TMP/_src" "$TMP/README.md" "$TMP/LICENSE" "$TMP/.gitignore"
GIT_INDEX_FILE="$IDX" git --work-tree="$TMP" add -A
TREE=$(GIT_INDEX_FILE="$IDX" git write-tree)
rm -rf "$TMP" "$IDX"
PARENT=$(git rev-parse origin/gh-pages)
if [ "$(git rev-parse "$PARENT^{tree}")" = "$TREE" ]; then echo "gh-pages already up to date"; exit 0; fi
C=$(git commit-tree "$TREE" -p "$PARENT" -m "Publish site from main $(git rev-parse --short HEAD)")
git -c push.negotiate=true push -q origin "$C:refs/heads/gh-pages"
echo "Published $C"
