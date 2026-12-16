# Experimental Environment

## Hardware
- **Chip:** Apple M2 (8-core CPU, 8-core GPU, 8GB unified memory)
- **Model:** MacBook Air M2, 512GB SSD
- **OS:** macOS 15.1 (Sequoia)
- **Thermal:** Fanless — possible thermal throttling during sustained runs

## Software
- Python 3.13.14
- Docker Desktop 24.0.7
- Ollama 0.5.x
- Model: codellama:7b-instruct-q4_K_M
- Temperature: 0.2
- Seeds: 42 + rep
- Schemathesis 4.25.2
- pytest 9.1.1

## Run Dates
- Reps 1–5: 11 December 2026
- Reps 6–10: 12 December 2026
- Schemathesis re-runs: 16 December 2026

## Known Limitations
- Warm-up was added after the 30 runs; first run of each batch may include model-load time.
- 8GB RAM is a proxy for a small CI runner, not an equivalent.
- TrainTicket excluded due to 33–66GB RAM requirement.
