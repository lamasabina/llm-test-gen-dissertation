"""
Budget sensitivity check: run LLM zero-shot with 30s, 60s, 120s budgets.
Measure whether the model finishes before the budget.
"""
import sys
import time
sys.path.insert(0, "scripts")
from experiment_runner import ExperimentRunner

r = ExperimentRunner()

print("=" * 60)
print("BUDGET SENSITIVITY CHECK")
print("=" * 60)

for budget_min in [0.5, 1, 2]:  # 30s, 60s, 120s
    print(f"\n--- Budget: {budget_min*60:.0f} seconds ---")
    try:
        row = r.run_one(method="llm_zero_shot", benchmark="sock-shop",
                        budget_min=budget_min, rep=1)
        print(f"  Generation: {row.get('generation_time_s')}s  "
              f"Execution: {row.get('execution_time_s')}s  "
              f"Total: {row.get('total_method_time_s')}s  "
              f"Timed out: {row.get('timeout')}")
    except Exception as e:
        print(f"  ❌ {e}")
