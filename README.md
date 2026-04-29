# Data Analysis Agent Pro (Competition-Grade)

## Features
- Modular multi-agent architecture
- Schema inference (nested JSON)
- Field statistics (top-K, null ratio)
- Anomaly detection (length-based outliers)
- Streaming JSONL processing (large-scale ready)
- Parquet support (optional)
- Config-driven execution

## Install
```bash
pip install -r requirements.txt
```

## Run
```bash
python scripts/run_analysis.py --config configs/default.yaml
```

## Input
JSONL file (one JSON per line)

## Output
- report.json
- report.txt

## Scale Tips
- Use sampling for quick EDA
- Increase chunk size for throughput
- Extend with multiprocessing (hooks provided)

## Project Structure
agents/         # Agent modules
core/           # Orchestrator
io/             # Data readers
utils/          # Helpers
configs/        # Config files
scripts/        # Entry points
tests/          # Basic tests
