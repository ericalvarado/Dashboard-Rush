# Dashboard Rush v1

A browser game for data visualization students. Players act as junior data analysts and build a one-screen dashboard for a customer in a hurry. There are three levels: IT Help Desk, Soda Sales and Superstore.

| Folder or file | What it holds |
|---|---|
| `site/` | The game, ready for GitHub Pages. `site/README.md` has the deploy steps and explains how to edit questions and scoring. |
| `datasets/` | The source data. The site does not need it at runtime; it is used only to rebuild the game. |
| `PROMPTS.md` | The prompts used to build the game with Claude, in order. |

## Datasets

| File | Level | Notes |
|---|---|---|
| `it-help-desk.csv` | 1 · IT Help Desk | IBM Watson Analytics IT Help Desk sample, 100,000 tickets |
| `soda-sales.csv` | 2 · Soda Sales | 3,725 rows exported from the workbook's "PQ Soda Sales Data" sheet; `Date` is DD-MM-YYYY |
| `BUA610_Module_1_Workbook_with_Charts.xlsx` | 2 · Soda Sales | The original workbook, kept for reference |
| `superstore.csv` | 3 · Superstore | 9,994 order lines, 2014–2017; `Order Date` is DD/MM/YYYY |

## Rebuild the game from the data

```
cd site
pip install pandas numpy
python3 tools/build.py
```

The build script reads `../datasets` by default and rewrites `site/index.html`.
