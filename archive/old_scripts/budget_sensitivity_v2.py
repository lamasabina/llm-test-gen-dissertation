"""
Proper budget sensitivity: 10 reps x 3 methods x 2 budgets (30s, 60s).
Writes rows to results/final/budget_sensitivity_30_60.csv.
Timeout rows are written too (verified=0, no tests).
"""
import sys
import csv
from pathlib import Path
sys.path.insert(0, "scripts")
from experiment_runner import ExperimentRunner

OUT = Path("results/final/budget_sensitivity_30_60.csv")
OUT.parent.mkdir(parents=True, exist_ok=True)

rows = []
r = ExperimentRunner()

print("=" * 60)
print("BUDGET SENSITIVITY: 10 reps x 3 methods x 2 budgets (30s, 60s)")
print("=" * 60)

for budget_min in [0.5, 1]:  # 30s, 60s
    for method in ["llm_zero_shot", "llm_few_shot", "schemathesis"]:
        for rep in range(1, 11):
            print(f"\n--- {method} rep {rep} @ {budget_min*60:.0f}s ---")
            try:
                row = r.run_one(
                    method=method,
                    benchmark="sock-shop",
                    budget_min=budget_min,
                    rep=rep,
                )
                rows.append({
                    "budget_s": int(budget_min * 60),
                    "method": method,
                    "rep": rep,
                    "generation_time_s": row.get("generation_time_s", ""),
                    "execution_time_s": row.get("execution_time_s", ""),
                    "total_time_s": row.get("total_method_time_s", ""),
                    "timeout": row.get("timeout", False),
                    "verified_cov_pct": row.get("verified_coverage_pct", ""),
                    "oracle_cov_pct": row.get("verified_via_oracle_pct", ""),
                    "exit_status": row.get("exit_status", ""),
                })
                print(f"  total={row.get('total_method_time_s')}s  "
                      f"timeout={row.get('timeout')}  "
                      f"oracle={row.get('verified_via_oracle_pct')}%")
            except Exception as e:
                print(f"  ❌ {e}")
                rows.append({
                    "budget_s": int(budget_min * 60),
                    "method": method,
                    "rep": rep,
                    "generation_time_s": "",
                    "execution_time_s": "",
                    "total_time_s": "",
                    "timeout": True,
                    "verified_cov_pct": 0,
                    "oracle_cov_pct": 0,
                    "exit_status": f"error: {str(e)[:50]}",
                })

with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"\n✅ Wrote {OUT} with {len(rows)} rows")
