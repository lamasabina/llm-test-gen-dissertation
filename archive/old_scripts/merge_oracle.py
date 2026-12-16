import csv
from pathlib import Path

rebuilt = list(csv.DictReader(open("results/raw/results_rebuilt.csv")))
old = list(csv.DictReader(open("results/raw/results_corrupted_backup.csv")))

print(f"Rebuilt rows: {len(rebuilt)}")
print(f"Old rows: {len(old)}")

# Build a lookup: run_id → old row
lookup = {r["run_id"]: r for r in old}
print(f"Old run_ids: {len(lookup)}")

# Merge oracle values
merged = 0
for r in rebuilt:
    rid = r["run_id"]
    if rid in lookup:
        old_row = lookup[rid]
        # Try to find oracle value in old row (may be in "cce" or another column due to header shift)
        for col in old_row.keys():
            if col == "verified_via_oracle_pct":
                r["verified_via_oracle_pct"] = old_row[col]
                merged += 1
                break

# Write merged
out = Path("results/raw/results_merged.csv")
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rebuilt[0].keys()))
    w.writeheader()
    w.writerows(rebuilt)

print(f"✅ Merged {merged} oracle values → {out}")
