"""
analysis.py - a tiny sales analysis for the Git & GitHub live demo.
Uses only built-in Python (no installs needed).

Run:  python analysis.py      (Mac/Linux: python3 analysis.py)
"""
import csv
from collections import defaultdict

revenue_by_region = defaultdict(int)
total_revenue = 0

with open("data/sales_small.csv") as f:
    for row in csv.DictReader(f):
        revenue = int(row["quantity"]) * int(row["unit_price"])
        revenue_by_region[row["region"]] += revenue
        total_revenue += revenue

print(f"Total revenue: Rs {total_revenue:,}")
print("Revenue by region:")
for region, value in sorted(revenue_by_region.items(), key=lambda x: -x[1]):
    print(f"  {region:<6} Rs {value:,}")
