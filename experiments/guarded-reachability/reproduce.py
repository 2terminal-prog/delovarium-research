"""Standalone teaching example, independently authored for this draft."""
from itertools import product
import json

worlds = {"A", "B"}
supports = [set(w for w, flag in zip(sorted(worlds), mask) if flag)
            for mask in product((False, True), repeat=2)]
cases = false_union = disagreements = 0
for first, second in product(supports, repeat=2):
    cases += 1
    union_reachable = bool(first) and bool(second)
    reference = any(w in first and w in second for w in worlds)
    guarded = bool(first & second)
    false_union += union_reachable and not reference
    disagreements += guarded != reference
assert (cases, false_union, disagreements) == (16, 2, 0)
print(json.dumps({"cases": cases, "false_union_reachability": false_union,
                  "intersection_reference_disagreements": disagreements}, indent=2))
