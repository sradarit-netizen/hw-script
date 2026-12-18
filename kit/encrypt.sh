#!/usr/bin/env bash
# The pages contain everyone's answers, so lock them before they go on the PUBLIC repo.
# Usage: bash encrypt.sh "<password>"   ->  out/locked/teach.html + out/locked/journey.html
set -e
cd "$(dirname "$0")"
[ -n "$1" ] || { echo 'give a password: bash encrypt.sh "<password>"'; exit 1; }
for f in teach journey; do npx --yes staticrypt out/$f.html -p "$1" --short --template-title "TeamLab · password" -d out/locked; done
echo "Copy both files from out/locked/ to the repo root (replace teach.html and journey.html). Never touch index.html."
