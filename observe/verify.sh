#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lean Observe.lean > "$tmp/axioms.log"
diff -u axioms.log "$tmp/axioms.log"
if grep -Eq 'sorryAx|error:' "$tmp/axioms.log"; then exit 1; fi
python3 study.py "$tmp/results" > "$tmp/log"
diff -u log "$tmp/log"
diff -ru results "$tmp/results"
python3 paired.py > "$tmp/paired.log"
diff -u paired.log "$tmp/paired.log"
echo PASS
