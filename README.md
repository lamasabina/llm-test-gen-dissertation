# LLM Test Generation for REST Microservices — Final Replication Package

MSc dissertation: **Empirical Evaluation of LLM-Based Test Case Generation for REST Microservices: Coverage vs. Execution Cost in CI/CD-Constrained Environments**

**Author:** Sabina Ghising (London Met ID: 24059547)
**Tag:** dissertation-experiment-v2.5

## Key Results (n=10 per method)

| Method | Attempted | Scoped Oracle | Own Check |
|---|---|---|---|
| LLM zero-shot | 62.0% | **43.0%** | 15.0% |
| LLM few-shot | 67.0% | **42.0%** | 17.0% |
| Schemathesis | 100.0% | **60.0%** | 0.0% |

**Hypothesis tests (scoped oracle, n=10):**
- Kruskal-Wallis H = 5.420, **p = 0.0665** (not significant at α = 0.05)
- Pairwise: zero-shot vs Schemathesis p = 0.1148 (NS); few-shot vs Schemathesis **p = 0.0146** (Sig)
- Bonferroni threshold for two comparisons: **α = 0.0167**. Few-shot vs Schemathesis (0.0146) passes; zero-shot vs Schemathesis (0.1148) does not.

**Note on attempted coverage:** The attempted coverage figures (62.0%/67.0%) are lower than the earlier 72.0%/73.0% because `coverage_from_pytest.py` was updated to handle additional LLM test-naming formats. All 10 runs per method are retained; no runs were excluded.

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
