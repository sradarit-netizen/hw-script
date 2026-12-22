#!/usr/bin/env bash
# Rebuild everything (about 3 min).   Usage: bash run_all.sh [path/to/questionnaire.sav]
set -e -o pipefail
cd "$(dirname "$0")"
PY=$(command -v python3 || command -v python)
if [ -z "$TEAMLAB_DATA" ]; then "$PY" prepare_data.py "$@"; fi
for s in 00_base 01_advanced 02_efa 03_amos 04_kmeans 05_build; do echo "== $s"; "$PY" -W ignore $s.py || { echo "STOPPED at $s.py: fix this before using the pages."; exit 1; }; done
echo "Done: out/teach.html (comprehensive) and out/journey.html (present)."
echo "Check for JS errors:  $PY check.py"
