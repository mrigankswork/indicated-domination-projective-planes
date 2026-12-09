#!/bin/sh
# Reproduce the biplane and non-symmetric results with both searches and compare them.
#   ./run.sh            biplanes + 19 non-symmetric designs (about 10 s)
#   ./run.sh triplanes  also the 78 triplanes (downloads them; about 8 min for each search)
set -e
cd "$(dirname "$0")"
cc -O2 -o claude_rank_search claude_rank_search.c
files="data/sol-biplane16-01.json data/sol-biplane16-02.json data/sol-biplane16-03.json"
files="$files $(python3 -c "import json;print(' '.join(d['file'] for d in json.load(open('data/candidate-queue.json'))))")"
if [ "$1" = triplanes ]; then
  python3 fetch_triplanes.py data
  files="$files $(ls data/sol-spence25-*.json data/sol-library25-*.json)"
fi
python3 claude_rank_search.py --engine c --min --sing $files > rerun-claude.log
python3 search_b_plus_one.py $files > rerun-sol.jsonl
python3 compare_results.py rerun-claude.log rerun-sol.jsonl
