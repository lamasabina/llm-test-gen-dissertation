# LLM Test Generation for REST Microservices — Final Replication Package

MSc dissertation: **Empirical Evaluation of LLM-Based Test Case Generation for REST Microservices: Coverage vs. Execution Cost in CI/CD-Constrained Environments**

**Author:** Sabina Ghising (London Met ID: 24059547)
**Tag:** dissertation-experiment-v3.0-final

## Key Results (n=10 per method)

| Method | Attempted | Scoped Oracle | Own Check |
|---|---|---|---|
| LLM zero-shot | 62.0% | **43.0%** | 15.0% |
| LLM few-shot | 67.0% | **42.0%** | 17.0% |
| Schemathesis | 100.0% | **60.0%** | 10.0% |

**Hypothesis tests (scoped oracle, n=10):**
- Kruskal-Wallis H = 5.420, **p = 0.0665** (not significant at α = 0.05)
- Pairwise: zero-shot vs Schemathesis p = 0.1148 (NS); few-shot vs Schemathesis **p = 0.0146** (Sig)
- Bonferroni threshold: **α = 0.0167**. Few-shot vs Schemathesis (0.0146) passes; zero-shot (0.1148) does not.

**Own-check hypothesis tests (n=10):**
- Kruskal-Wallis H = 3.31, **p = 0.19** (not significant)
- Zero-shot vs Schemathesis p = 0.69 (NS); few-shot vs Schemathesis **p = 0.0146** (Sig)

**Correction (v3.0):** Earlier versions reported Schemathesis "own check" as 0%. A bug in `schemathesis_runner.py` deleted the JUnit report before it was read. The corrected value is 10% (strict). The live runner now scores every method from its saved JUnit XML.

**Budget sensitivity:** 30s binds for both LLM methods; 60s binds only for few-shot; 300s (main experiment) does not bind.

## Reproducing
1. Install Python 3.13, Docker, Ollama.
2. `ollama pull codellama:7b-instruct-q4_K_M`
3. `python3 scripts/run_final_30.py`
4. `python3 scripts/final_analysis.py`

## Contents
- `scripts/` — 11 Python modules (orchestration, generation, execution, coverage, oracle, failure analysis)
- `config/` — `experiment.yaml`, OpenAPI spec
- `results/final/` — Final 30-run dataset, generated tests, JUnit XML
- `results/figures/` — Figures 1–5
- `benchmarks/sock-shop/` — Docker Compose + OpenAPI

## License
MIT (see LICENSE)

## Data Location

The **final dataset** is `results/final/results_final_30.csv`. The files in `results/raw/` (including `results.csv` and `reconciled_results.csv`) contain pilot runs from earlier iterations and are **not** the final data. Use `results/final/` for all thesis numbers.

## Which script produces which thesis number

| Thesis item | Source |
|---|---|
| Main results (all metrics) | `results/final/results_final_30.csv` via `scripts/final_analysis.py` |
| Timeouts and sensitivity | `results/final/budget_sensitivity_30_60.csv` (timeouts and LLM verified only; Schemathesis own-check not measured) |
| Failure categories | `results/final/failure_analysis_final.csv` (n = 227) |
| Schemathesis findings | `results/raw/schemathesis_junit/` |
