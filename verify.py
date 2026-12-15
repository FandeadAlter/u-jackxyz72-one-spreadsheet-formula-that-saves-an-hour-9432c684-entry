"""Verify the entry formula's logic by reimplementing it in Python.

Formula (Google Sheets / Excel 365), pasted in E2:
  =IFERROR(FILTER(A2:A,(A2:A<>"")*(COUNTIF(C2:C,A2:A)=0)),"✓ all matched")

Semantics modelled: keep each non-blank A cell whose value occurs zero
times in column C; if none survive, FILTER errors and IFERROR yields
the message. COUNTIF comparison here is exact string equality, matching
the example's text IDs (INV-###)."""
from collections import Counter


def unmatched(invoices, refs):
    counts = Counter(refs)
    kept = [a for a in invoices if a != "" and counts.get(a, 0) == 0]
    return kept if kept else "✓ all matched"


# The exact example printed in the entry
A = ["INV-101", "INV-102", "INV-103", "INV-104", "INV-105"]
C = ["INV-103", "INV-101", "", "INV-105", ""]
print("example:", unmatched(A, C))
assert unmatched(A, C) == ["INV-102", "INV-104"]

# Edge cases
print("blank rows in A skipped:", unmatched(["INV-1", "", "INV-2"], ["INV-1"]))
assert unmatched(["INV-1", "", "INV-2"], ["INV-1"]) == ["INV-2"]

print("duplicates repeat:", unmatched(["INV-9", "INV-9"], ["INV-1"]))
assert unmatched(["INV-9", "INV-9"], ["INV-1"]) == ["INV-9", "INV-9"]

print("all matched -> message:", unmatched(["INV-1", "INV-2"], ["INV-2", "INV-1"]))
assert unmatched(["INV-1", "INV-2"], ["INV-2", "INV-1"]) == "✓ all matched"

print("extra ref in C not flagged:", unmatched(["INV-1"], ["INV-1", "INV-777"]))
assert unmatched(["INV-1"], ["INV-1", "INV-777"]) == "✓ all matched"

print("empty sheet -> message:", unmatched(["", ""], ["", ""]))
assert unmatched(["", ""], ["", ""]) == "✓ all matched"

print("order preserved as in A:", unmatched(["B-3", "B-1", "B-2"], ["B-1"]))
assert unmatched(["B-3", "B-1", "B-2"], ["B-1"]) == ["B-3", "B-2"]

print("ALL CHECKS PASS")
