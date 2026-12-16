import sys
sys.path.insert(0, "scripts")
from experiment_runner import ExperimentRunner

r = ExperimentRunner()

print("=" * 60)
print("RE-RUNNING ALL 15 EXPERIMENTS WITH ORACLE")
print("=" * 60)

for method in ("schemathesis", "llm_zero_shot", "llm_few_shot"):
    for rep in range(1, 6):
        print(f"\n--- {method} rep {rep} ---")
        row = r.run_one(method=method, benchmark="sock-shop", budget_min=5, rep=rep)
        print(f"  LLM: {row.get('verified_coverage_pct')}% | Oracle: {row.get('verified_via_oracle_pct')}%")
