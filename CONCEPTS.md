# Concepts — One Spreadsheet Formula That Saves an Hour

Scored 1–5 on novelty / specificity / legibility / twist / feasibility /
verifiability. Judged pairwise: works exactly as written first, then manual
work saved, example clarity, checklist catching real errors. Cap 1000 chars.

| # | Idea (domain) | Formula sketch | N | S | L | T | F | V | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Invoice reconciliation: IDs in A with no match in bank refs C | FILTER + COUNTIF=0, IFERROR | 3 | 5 | 5 | 4 | 5 | 5 | **develop** |
| 2 | Arisan: one-cell list of who hasn't paid, WhatsApp-ready | TEXTJOIN+FILTER blank-paid | 4 | 5 | 5 | 5 | 5 | 5 | **develop** |
| 3 | Warung stock: items below reorder point, sorted by urgency | SORT(FILTER(...)) | 3 | 4 | 4 | 3 | 4 | 5 | reject: two ideas in one |
| 4 | Shift roster: overnight hours 22:00–06:00 without negatives | MOD(end-start,1)*24 | 3 | 4 | 4 | 4 | 5 | 5 | reject: per-row, minutes not an hour |
| 5 | Photo renaming list: sequential names from a folder listing | TEXT+SEQUENCE | 3 | 3 | 3 | 3 | 4 | 4 | reject: niche, Sheets/Excel diverge |
| 6 | Class attendance: % present ignoring excused blanks | COUNTIF/COUNTA variants | 2 | 4 | 4 | 2 | 5 | 5 | reject: plain COUNTIF, obvious |
| 7 | Subscription renewals: next charge date from start + cycle | EDATE + MOD arithmetic | 3 | 4 | 3 | 3 | 3 | 3 | reject: month-end edge cases risky |
| 8 | Delivery routes: total km from odometer pairs, blanks skipped | SUMPRODUCT differences | 2 | 3 | 3 | 2 | 4 | 4 | reject: SUMPRODUCT opacity |
| 9 | Duplicate flag keeping first occurrence | COUNTIF($A$2:A2,A2)>1 | 2 | 4 | 4 | 2 | 5 | 5 | reject: well-known trick |
| 10 | Split "Name - 0812…" contact cell into phone only | REGEXEXTRACT | 3 | 4 | 4 | 3 | 4 | 4 | reject: Sheets-only, format-fragile |
| 11 | Running balance that ignores text-number rows | SUMPRODUCT(--ISNUMBER) | 2 | 3 | 2 | 2 | 4 | 4 | reject: illegible in 1000 chars |
| 12 | Split a bill unevenly with rounding remainder to payer | ROUND + remainder row | 3 | 4 | 3 | 4 | 3 | 3 | reject: needs helper column |
| 13 | Find first empty slot in a booking column | MATCH(TRUE,INDEX(ISBLANK...)) | 3 | 3 | 2 | 3 | 3 | 3 | reject: array-entry differences |
| 14 | Age in years+months for class registration | DATEDIF | 2 | 3 | 4 | 2 | 5 | 5 | reject: DATEDIF quirks, small saving |

## Best two, developed

**A. Arisan unpaid list** —
`=IFERROR(TEXTJOIN(", ",TRUE,FILTER(A2:A,(A2:A<>"")*(B2:B=0))),"all paid")`.
Charming, concrete, one cell ready to paste into WhatsApp. Weakness: an
arisan has ~20 names; scanning them by eye costs minutes, not an hour, so it
loses on the second judging criterion against any bulk-list formula.

**B. Invoice reconciliation (chosen)** —
`=IFERROR(FILTER(A2:A,(A2:A<>"")*(COUNTIF(C2:C,A2:A)=0)),"✓ all matched")`.
Month-end: hundreds of invoice IDs vs bank transfer references, compared by
eye line by line, is a genuine hour. One paste spills exactly the unpaid IDs.
COUNTIF-with-array-criteria inside FILTER is a standard idiom in both Google
Sheets and Excel 365; FILTER/TEXTJOIN-class functions are absent from older
Excel, which the checklist states honestly. Every checklist trap is certain:
spill blockage (#REF!), header row counted if ranges start at row 1,
duplicate IDs repeating, one-direction-only checking, pre-365 #NAME?, and
stray copy-paste spaces hiding a match (advice: TRIM, phrased as a fix, not a
guaranteed mechanism). Deliberately NOT claimed: leading-zero mismatch,
because COUNTIF coerces numeric-looking text in both apps, so that trap
would be false for this formula.

Logic verified in verify.py against the printed example plus edge cases:
blank rows in A, duplicate IDs, everything matched, extra refs in C,
text IDs, header exclusion.
