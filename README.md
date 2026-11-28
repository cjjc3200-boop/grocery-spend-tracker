# Grocery Spend Tracker

Compares what you actually spend on groceries against the USDA's official food-plan budgets.

![Your spend vs USDA food plans](charts/grocery_compare.png)

## What it does

1. Reads your monthly grocery totals from `data/my_spending.csv`.
2. Reads the USDA benchmark costs from `data/usda_plans.csv` (real USDA figures for a reference family of four).
3. Prints your average monthly spend next to each USDA plan budget.
4. Saves a bar chart comparing them.

## The finding

For a **reference family of four** (man and woman 20–50, children 6–8 and 9–11), the USDA's **October 2026** monthly budgets are:

| Plan | Monthly |
|---|---|
| Thrifty | $1,024.60 |
| Low-Cost | $1,129.00 |
| Moderate-Cost | $1,392.70 |
| Liberal | $1,684.60 |

The gap between the Thrifty and Liberal plans is **$660 a month — about $7,920 a year** for the same household eating a healthy diet at home. Where you land on that range is one of the biggest controllable line items in a family budget.

> **How these were derived, honestly:** USDA publishes the **Thrifty** figure directly for the reference family. The other three plans are published **per person**, so the Low-Cost, Moderate and Liberal numbers above are the sum of four individual rows (each adult 20–50 and each child's age band) from the same October 2026 report. The CSV's `source` column records which is which.

## How to run it

```bash
pip install matplotlib
python main.py
```

Python 3.7+.

## The comparison trap

The USDA figures cover **food prepared at home only**. They exclude restaurant meals, takeout and alcohol. If your grocery number includes any of those, it is not comparable and the script will make you look like an overspender when you are not. The script prints that reminder on every run for exactly this reason.

## File formats

`data/my_spending.csv` — one row per month:

```
month,grocery_spend
2026-01,1180.00
```

`data/usda_plans.csv`:

```
plan,monthly_cost,source
```

## Where the data comes from

**USDA Food Plans: Monthly Cost of Food Reports** — [fna.usda.gov](https://www.fna.usda.gov/research/cnpp/usda-food-plans/cost-food-monthly-reports). Figures are the October 2026 report.

## Files

```
grocery-spend-tracker/
├── README.md
├── main.py
├── charts/
│   └── grocery_compare.png
└── data/
    ├── my_spending.csv
    └── usda_plans.csv
```
