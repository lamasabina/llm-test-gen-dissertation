import json
import csv
import sys
from pathlib import Path

sys.path.insert(0, "scripts")
from experiment_runner import CSV_COLUMNS

json_files = sorted(Path("results/raw").glob("*.json"))
print(f"Found {len(json_files)} JSON files")

rows = []
for jf in json_files:
    data = json.loads(jf.read_text())
    row = {col: data.get(col, "") for col in CSV_COLUMNS}
    if not row["run_id"]:
        row["run_id"] = jf.stem
    # If verified_via_oracle_pct is missing from JSON, try alternate keys
    if not row["verified_via_oracle_pct"]:
        row["verified_via_oracle_pct"] = data.get("oracle_coverage_pct", "")
    rows.append(row)

out = Path("results/raw/results_rebuilt.csv")
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
    w.writeheader()
    w.writerows(rows)

print(f"✅ Rebuilt {len(rows)} rows with {len(CSV_COLUMNS)} columns → {out}")
print(f"Header: {CSV_COLUMNS}")
