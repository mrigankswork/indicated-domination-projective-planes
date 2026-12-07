#!/bin/bash
# Reproduces every computation quoted in DESIGNS.md. Needs gcc, g++, python3; pynauty optional.
set -eo pipefail
cd "$(dirname "$0")"
gcc -O2 -o game game.c; gcc -O2 -o longest longest.c; g++ -O2 -std=c++17 -o plus_one plus_one.cpp
python3 make_designs.py
echo "== gamma_i (exact minimax) and longest play, designs with at most 26 vertices"
for d in k3_edges triples4 k4_edges quads5 k5_edges triples5 k6_edges d6_3_2 triples6 fano fano_complement two_fanos fano_twice ag2_2 ag2_3 ag3_2_planes biplane11 biplane11_complement pg2_3 pg2_3_complement; do
  printf '%-22s ' "$d"; ./game < "data/$d.txt" | tr '\n' ' '; ./longest < "data/$d.txt"
done
echo "== does a legal play of length b+1 exist? (exhaustive)"
for d in fano_complement pg2_3 pg2_3_complement pg3_2_planes_complement biplane16_1 biplane16_2 biplane16_3; do
  printf '%-24s ' "$d"; ./plus_one < "data/$d.txt"
done
echo "== which criteria apply"; python3 criteria.py
echo "== Steiner triple systems of orders 13 and 15"; python3 sts.py
echo "== biplanes: rank-16 obstructions"; python3 biplane_obstruction.py
python3 -c "import pynauty" 2>/dev/null && python3 biplane_classes.py || echo "(pynauty not installed: skipping isomorphism check)"
if [ "${FULL:-0}" = 1 ]; then echo "== packing equality case on the ten STS(15) (about 5 minutes)"; python3 sts15_equality.py; else echo "(set FULL=1 to run the 5-minute STS(15) equality check)"; fi
echo "ALL DESIGN CHECKS FINISHED"
