"""
Re-score all runs using the JUnit XML oracle.
For each saved JUnit XML, compute verified_ops and attempted_ops.
"""
import sys
import csv
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, "scripts")
from oracle import OASOracle

OAS = "config/sock-shop-oas.json"
oracle = OASOracle(OAS)

# Find all JUnit XML files (they're in /tmp or saved per run)
import glob
import tempfile
junit_files = sorted(glob.glob(str(Path(tempfile.gettempdir()) / "pytest_*.xml")))
print(f"Found {len(junit_files)} JUnit XML files")

rows = []
for jf in junit_files:
    try:
        verified, attempted, per_test = oracle.verify_junit(jf)
        run_id = Path(jf).stem.replace("pytest_", "")
        rows.append({
            "run_id": run_id,
            "verified_ops": verified,
            "attempted_ops": attempted,
            "verified_pct": round(verified / 10 * 100, 2) if attempted else 0.0,
        })
    except Exception as e:
        print(f"  ERROR: {jf} → {e}")

# Write CSV
with open("results/raw/oracle_rescored_v2.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["run_id", "verified_ops", "attempted_ops", "verified_pct"])
    w.writeheader()
    w.writerows(rows)

print(f"\n✅ Re-scored {len(rows)} JUnit XML files → results/raw/oracle_rescored_v2.csv")
