#!/usr/bin/env python3
"""Starter learning template: summarise the sample SLA CSV.
Sample only - no real ticket data."""
import csv, sys, collections
path = sys.argv[1] if len(sys.argv) > 1 else "it-support-sla-template.csv"
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(f"SLA rows: {len(rows)}")
for r in rows:
    print(r["priority"], "| response:", r["response_target_sample"], "| resolution:", r["resolution_target_sample"])
