"""
Re-score the saved generated test files against the OAS oracle.
Does NOT regenerate any LLM output.
"""
import sys
import json
import csv
import re
from pathlib import Path

sys.path.insert(0, "scripts")
from oracle import OASOracle
from test_executor import execute_test_file

OAS = "config/sock-shop-oas.json"
oracle = OASOracle(OAS)

# Find all saved generated test files from November + December
test_files = sorted(Path("results/processed").glob("llm_*.py"))
print(f"Found {len(test_files)} saved test files")

rows = []
for tf in test_files:
    print(f"  Processing: {tf.name}")
    # Re-run the file to capture HTTP requests
    result = execute_test_file(tf, timeout_s=120)
    captured = result.get("captured_requests", [])
    verified, attempted, _ = oracle.verify_captured(captured)

    rows.append({
        "run_id": tf.stem,
        "captured_requests": len(captured),
        "attempted_ops": attempted,
        "verified_ops": verified,
        "verified_pct": round(verified / 10 * 100, 2) if attempted else 0.0,
    })

# Write to a new CSV
with open("results/raw/oracle_rescored.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["run_id", "captured_requests", "attempted_ops", "verified_ops", "verified_pct"])
    w.writeheader()
    w.writerows(rows)

print(f"\n✅ Re-scored {len(rows)} files → results/raw/oracle_rescored.csv")
