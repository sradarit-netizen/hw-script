#!/usr/bin/env bash
# Rebuild everything from data/teamlab_answers.csv (about 1.5 min).   Usage: bash run_all.sh
set -e
cd "$(dirname "$0")"
[ -f data/teamlab_answers.csv ] || { echo "Missing data/teamlab_answers.csv. Decrypt it first (see data/README.md)."; exit 1; }
for s in 00_base 01_advanced 02_efa 03_amos 04_kmeans 05_build; do echo "== $s"; python3 $s.py 2>&1 | grep -v -i warning || true; done
echo "Done: out/teach.html (comprehensive) and out/journey.html (present)."
echo "Check for JS errors:  python3 check.py"
