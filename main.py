"""One Spreadsheet Formula That Saves an Hour.

Writes entry.txt: a single Google Sheets spill formula
(MAP + UNIQUE + FILTER + SUMIF) that turns a pasted column of
customer/amount rows into per-customer totals, with a worked
example, a when-to-use line and an error checklist.
The text is capped at 1000 characters by the competition gate.
"""

import os

ENTRY = """ONE FORMULA (Google Sheets, paste in D1, nothing to drag down):
=MAP(UNIQUE(FILTER(A2:A,A2:A<>"")),LAMBDA(k,{k,SUMIF(A2:A,k,B2:B)}))

EXAMPLE: orders in A:B (customer, amount) -> spill in D:E
A       B      D      E
Ana     120    Ana    150
Budi    75     Budi   100
Ana     30
(blank) 999
Budi    25
Each customer once, first-seen order, with their total; FILTER drops the blank row, so 999 is never totalled under no name.

WHEN TO USE IT: the weekly roll-up you rebuild by hand. Paste fresh orders over A:B (40 or 4,000 rows); totals are done - no pivot refresh, no drag-down.

ERROR CHECKLIST:
- #REF! "would overwrite": clear D:E below/right of D1.
- Total too low: text amounts ("120", left-aligned) are ignored by SUMIF - Format B as Number, re-paste.
- Wrong numbers silently: SUMIF(A2:A,k,B2:B) is criteria first, sum last; swapped, it totals A.
- Header listed as a customer: start both ranges at row 2.
- Name with * or ? ("A*") over-matches "Ana": SUMIF wildcards - rename it in A.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
