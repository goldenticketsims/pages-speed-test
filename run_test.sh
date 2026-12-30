#!/bin/bash
# run from a clone of the test repo: bash run_test.sh FIRST LAST  -> one small change pushed every 2 minutes, amending like the live loops
for n in $(seq $1 $2); do
  echo "{\"n\":$n,\"at\":\"$(date -u +%FT%TZ)\"}" > stamp.json
  git add stamp.json && git commit -q --amend -m "public lookup data $(date -u +%H:%M)" && git push -q --force-with-lease origin HEAD:main && echo "pushed $n $(date -u +%T)"
  sleep 120
done
