# LLM Test Generation for REST Microservices — Final Replication Package

MSc dissertation: **Empirical Evaluation of LLM-Based Test Case Generation for REST Microservices: Coverage vs. Execution Cost in CI/CD-Constrained Environments**

**Author:** Sabina Ghising (London Met ID: 24059547)
**Tag:** dissertation-experiment-v2.0

## What This Study Compares
- **Code Llama 7B** (zero-shot and few-shot) via Ollama
- **Schemathesis 4.25.2** (property-based testing)
- **Benchmark:** Sock Shop (10 REST operations, OpenAPI 3.0)
- **Budget:** 5-minute per run
- **Repetitions:** 10 per method (30 runs total)

## Key Results (v1.8 / final dataset)
| Method | Attempted | Oracle verified | LLM verified |
|---|---|---|---|
| LLM zero-shot | 72.0% | 43.0% | 18.0% |
| LLM few-shot | 73.0% | 42.0% | 12.0% |
| Schemathesis | 100.0% | 60.0% | 0.0% |

Kruskal-Wallis H = 16.218, p < 0.001. See `results/final/` for the dataset.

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
