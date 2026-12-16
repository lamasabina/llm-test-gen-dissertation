"""
Final 30-run experiment. Saves:
  - generated test .py files → results/final/generated_tests/
  - JUnit XML files → results/final/junit_xml/
  - final CSV → results/final/results_final_30.csv
"""
import sys
import shutil
from pathlib import Path
sys.path.insert(0, "scripts")

from experiment_runner import ExperimentRunner
import glob
import tempfile

r = ExperimentRunner()

# Override CSV path
r.csv_path = Path("results/final/results_final_30.csv")
r.csv_path.parent.mkdir(parents=True, exist_ok=True)

print("=" * 60)
print("FINAL 30-RUN EXPERIMENT (with saved tests + JUnit XML)")
print("=" * 60)

for method in ("schemathesis", "llm_zero_shot", "llm_few_shot"):
    for rep in range(1, 11):
        print(f"\n--- {method} rep {rep} ---")
        row = r.run_one(method=method, benchmark="sock-shop", budget_min=5, rep=rep)
        print(f"  LLM: {row.get('verified_coverage_pct')}% | Oracle: {row.get('verified_via_oracle_pct')}%")

        # Copy the generated test file (if LLM)
        run_id = row.get("run_id", "")
        py_src = Path(f"results/processed/{run_id}.py")
        if py_src.exists():
            dst = Path(f"results/final/generated_tests/{run_id}.py")
            shutil.copy(py_src, dst)

        # Copy the JUnit XML file
        junit_src = Path(tempfile.gettempdir()) / f"pytest_{run_id}.xml"
        if junit_src.exists():
            dst = Path(f"results/final/junit_xml/{run_id}.xml")
            shutil.copy(junit_src, dst)
        # For schemathesis, copy the shared /tmp/schem_junit.xml
        if method == "schemathesis":
            schem_xml = Path("/tmp/schem_junit.xml")
            if schem_xml.exists():
                dst = Path(f"results/final/junit_xml/{run_id}.xml")
                shutil.copy(schem_xml, dst)

print(f"\n✅ Final 30 runs complete → results/final/results_final_30.csv")
print(f"   Generated tests: results/final/generated_tests/")
print(f"   JUnit XML:      results/final/junit_xml/")
