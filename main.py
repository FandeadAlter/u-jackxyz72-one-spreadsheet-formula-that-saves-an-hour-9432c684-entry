import os

ENTRY = """Invoices with no matching bank transfer — Google Sheets / Excel 365

Paste in E2; unpaid IDs spill below it:
=IFERROR(FILTER(A2:A,(A2:A<>"")*(COUNTIF(C2:C,A2:A)=0)),"✓ all matched")

A: Invoice   C: Transfer ref
INV-101      INV-103
INV-102      INV-101
INV-103
INV-104      INV-105
INV-105
Result, E2:E3 → INV-102, INV-104

When: month-end reconciliation — instead of eyeballing 500 invoice numbers against the bank statement, one paste lists exactly which never got paid.

Error checklist:
• Keep cells under E2 empty: the result spills; blocked spill = #REF!
• Start both ranges at row 2, or the header itself counts as unmatched.
• A duplicate ID in A repeats in the result — often a double entry.
• One direction only: transfers in C with no invoice aren't flagged; swap A and C for that side.
• Pre-365 Excel has no FILTER (#NAME?) — use Sheets or Excel 365.
• A pair you know matches still listed? Stray copy-paste spaces: TRIM both ID columns.
"""

if __name__ == "__main__":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
