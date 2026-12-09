#!/bin/bash
# Build, check the axioms, replay every file in the kernel (leanchecker). Run inside lean/ after `lake exe cache get`.
set -eo pipefail
cd "$(dirname "$0")"
MODS="PlaneCore PlaneGame PlaneStatement PlanePG PlaneTextbook"
python3 -I ../scripts/lean_guard.py toolchain lean-toolchain
python3 -I ../scripts/lean_guard.py scan $(printf '%s.lean ' $MODS) PlaneAxioms.lean
lake build
out="$(lake env lean PlaneAxioms.lean | tr -s '\n ' ' ')"
echo "$out" | sed "s/' depends/&/g; s/ '/\n'/g"
n=$(grep -o 'depends on axioms: \[propext, Classical.choice, Quot.sound\]' <<<"$out" | wc -l | tr -d ' ')
all=$(grep -o 'depends on axioms' <<<"$out" | wc -l | tr -d ' ')
want=$(grep -c '^#print axioms' PlaneAxioms.lean)
[ "$n" = "$want" ] && [ "$all" = "$want" ] || { echo "axiom check failed: $n of $want"; exit 1; }
echo "$out" | python3 -I ../scripts/lean_guard.py axioms "$want"
for m in $MODS; do printf 'leanchecker %s: ' $m; lake env leanchecker $m; echo ok; done
echo "ALL CHECKS PASSED"
