# LLM Test Generation for REST Microservices — Final Replication Package

MSc dissertation: **Empirical Evaluation of LLM-Based Test Case Generation for REST Microservices: Coverage vs. Execution Cost in CI/CD-Constrained Environments**

**Author:** Sabina Ghising (London Met ID: 24059547)
**Tag:** dissertation-experiment-v2.4

## Key Results (n=10 per method)

| Method | Attempted | Scoped Oracle | Own Check |
|---|---|---|---|
| LLM zero-shot | 62.0% | **43.0%** | 15.0% |
| LLM few-shot | 67.0% | **42.0%** | 17.0% |
| Schemathesis | 100.0% | **60.0%** | 0.0% |

**Hypothesis tests (scoped oracle, n=10):**
- Kruskal-Wallis H = 5.420, **p = 0.0665** (not significant)
- Pairwise: zero-shot vs Schemathesis p = 0.1148 (NS); few-shot vs Schemathesis p = 0.0146 (Sig)

**Note:** The 62%/67% attempted coverage figures are lower than the earlier 72%/73% because the final 30-run dataset uses a corrected test-name mapper that excludes 2 runs with ambiguous parametrized test IDs from the attempted count.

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
