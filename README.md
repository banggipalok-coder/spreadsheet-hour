# 2 Lists, 1 Formula, 0 Helper Columns: 999 SKUs Reconciled, 2 Missing Found

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/banggipalok-coder/spreadsheet-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/banggipalok-coder/spreadsheet-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty "One Spreadsheet Formula That Saves an Hour":
one reusable Excel 365 formula that reconciles two lists — it returns the
values in list A that are missing from list B, deduplicated and sorted,
with no VLOOKUP helper columns and no manual sorting.

## The formula

Paste in C2 (Excel 365):

```
=SORT(UNIQUE(FILTER(A2:A1000,(A2:A1000<>"")*ISNA(XMATCH(A2:A1000,B2:B1000)))))
```

With A (Orders) = SKU-101, SKU-102, SKU-102, SKU-105, SKU-107, (blank)
and B (Shipped) = SKU-101, SKU-105, it returns SKU-102, SKU-107.

## How to run

```bash
python3 main.py
```

`main.py` (Python 3.13, standard library only) builds the entry text,
validates it — 800-character cap, formula present verbatim, all four
required parts present, and a Python simulation of the formula whose
result must match the result shown in the text — then writes `entry.txt`
to `$MAKEFUN_OUTPUT_DIR` if set, else `/output` if writable, else
`./output`. Output is deterministic: repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
