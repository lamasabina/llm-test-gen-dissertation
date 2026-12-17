"""Re-run the 20 LLM runs with the fixed oracle."""
import sys
from pathlib import Path
sys.path.insert(0, "scripts")
from experiment_runner import ExperimentRunner

r = ExperimentRunner()
r.csv_path = Path("results/final/results_final_30_rerun.csv")

for method in ("llm_zero_shot", "llm_few_shot"):
    for rep in range(1, 11):
        print(f"\n--- {method} rep {rep} ---")
        row = r.run_one(method=method, benchmark="sock-shop",
                        budget_min=5, rep=rep)
        print(f"  strict={row.get('verified_coverage_pct')}%  "
              f"scoped={row.get('verified_via_oracle_pct')}%")
