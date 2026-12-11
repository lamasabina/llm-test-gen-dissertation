import sys
sys.path.insert(0, "scripts")
from experiment_runner import ExperimentRunner

r = ExperimentRunner()

print("=" * 60)
print("RE-RUNNING SUSPECT ZERO-SHOT RUNS WITH JUNIT XML PARSER")
print("=" * 60)

for rep in (2,):
    print(f"\n--- llm_zero_shot rep {rep} (re-scored) ---")
    row = r.run_one(method="llm_zero_shot", benchmark="sock-shop", budget_min=5, rep=rep)
    print(f"  Attempted coverage: {row.get('api_operation_coverage_pct')}%")
    print(f"  Verified coverage:  {row.get('verified_coverage_pct')}%")
    print(f"  Tests passed:       {row.get('tests_passed')}")
    print(f"  Tests failed:       {row.get('tests_failed')}")
