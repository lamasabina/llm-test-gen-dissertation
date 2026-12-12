import sys
sys.path.insert(0, "scripts")
from experiment_runner import ExperimentRunner

r = ExperimentRunner()

print("=" * 60)
print("ITEM #3: ADDING 5 REPETITIONS PER METHOD (reps 6-10)")
print("=" * 60)

for method in ("schemathesis", "llm_zero_shot", "llm_few_shot"):
    for rep in range(6, 11):
        print(f"\n--- {method} rep {rep} ---")
        row = r.run_one(method=method, benchmark="sock-shop", budget_min=5, rep=rep)
        print(f"  LLM: {row.get('verified_coverage_pct')}% | Oracle: {row.get('verified_via_oracle_pct')}%")
