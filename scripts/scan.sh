#!/usr/bin/env bash
set -euo pipefail
IMAGE="${1:?usage: scan.sh <image>}"
mkdir -p results
NAME="$(echo "$IMAGE" | tr '/:@' '___')"
JSON="results/${NAME}.json"

echo "Scanning ${IMAGE} ..."
./bin/clairctl report --host http://localhost:6060/ -o json "$IMAGE" > "${JSON}.tmp"
mv "${JSON}.tmp" "$JSON"
python3 scripts/summary.py "$JSON" "results/${NAME}.md"
