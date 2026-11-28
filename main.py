#!/usr/bin/env python3
"""Compare your grocery spending against the USDA food-plan budgets.

Usage:
    pip install matplotlib
    python main.py

Reads: data/my_spending.csv   (month, grocery_spend)
       data/usda_plans.csv    (plan, monthly_cost, source)
"""

import csv
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SPEND_FILE = os.path.join(BASE, "data", "my_spending.csv")
PLANS_FILE = os.path.join(BASE, "data", "usda_plans.csv")
CHART_FILE = os.path.join(BASE, "charts", "grocery_compare.png")


def load_spending(path):
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        return []
    out = []
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            try:
                out.append((row["month"], float(row["grocery_spend"])))
            except (KeyError, TypeError, ValueError):
                continue
    return out


def load_plans(path):
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        return []
    out = []
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            try:
                out.append((row["plan"], float(row["monthly_cost"])))
            except (KeyError, TypeError, ValueError):
                continue
    return out


def main():
    spending = load_spending(SPEND_FILE)
    plans = load_plans(PLANS_FILE)
    if not spending:
        print("No spending data to compare. Add rows to data/my_spending.csv.")
        return 0
    if not plans:
        print("No USDA plan data. The file is empty or unreadable.")
        return 0

    avg = sum(v for _, v in spending) / len(spending)

    print("Grocery Spend Tracker")
    print("-" * 58)
    print("Months on record: %d" % len(spending))
    print("Your average monthly grocery spend: $%s" % format(avg, ",.2f"))
    print()
    print("USDA food-plan monthly budgets (family of four):")
    for name, cost in plans:
        diff = avg - cost
        sign = "over" if diff > 0 else "under"
        print(
            "  %-16s $%s   (you are $%s %s)"
            % (name, format(cost, ",.2f"), format(abs(diff), ",.2f"), sign)
        )

    lo = min(c for _, c in plans)
    hi = max(c for _, c in plans)
    print()
    print(
        "Range across plans: $%s a month ($%s a year) for the same household."
        % (format(hi - lo, ",.2f"), format((hi - lo) * 12, ",.2f"))
    )
    print(
        "\nNote: USDA figures cover food prepared AT HOME only."
    )
    print("If your number includes restaurants or alcohol, it is not comparable.")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nmatplotlib not installed -- skipping chart.")
        return 0

    labels = [p[0] for p in plans] + ["You"]
    values = [p[1] for p in plans] + [avg]
    colors = ["#14110f"] * len(plans) + ["#c1440e"]
    plt.figure(figsize=(9, 6))
    plt.bar(labels, values, color=colors)
    plt.ylabel("Monthly grocery spend (USD)")
    plt.title("Your grocery spend vs USDA food plans (family of four)")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    os.makedirs(os.path.dirname(CHART_FILE), exist_ok=True)
    plt.savefig(CHART_FILE, dpi=150)
    print("\nChart saved to %s" % CHART_FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
