"""
rescore_schemathesis.py — run Schemathesis 10 times, save each JUnit XML,
score each run separately with the oracle.
"""
import csv
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "scripts")
from schemathesis_oracle import verify_schemathesis_junit

OAS = "config/sock-shop-oas.json"
URL = "http://localhost:80"
OUT = Path("results/raw/schemathesis_junit")
OUT.mkdir(parents=True, exist_ok=True)

rows = []
for rep in range(1, 11):
    xml = OUT / f"schem_rep{rep}.xml"
    if xml.exists():
        xml.unlink()
    print(f"\n--- Schemathesis rep {rep} ---")
    subprocess.run([
        "schemathesis", "run", OAS, "--url", URL,
        "--max-examples", "10", "--no-color",
        "--report=junit", f"--report-junit-path={xml}"
    ])
    r = verify_schemathesis_junit(xml, OAS)
    rows.append({
        "rep": rep,
        "strict_pct": r["strict_pct"],
        "scoped_pct": r["scoped_pct"],
        "attempted": r["attempted"],
        "strict_ops": r["strict_ops"],
        "scoped_ops": r["scoped_ops"],
        "total_ops": r["total_ops"],
    })
    print(f"  strict={r['strict_pct']}%  scoped={r['scoped_pct']}%  attempted={r['attempted']}")

with open("results/raw/schemathesis_rescored.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"\n✅ Wrote results/raw/schemathesis_rescored.csv")
