import argparse
import yaml
from core.orchestrator import Orchestrator
from io.jsonl_reader import read_jsonl

def main(config_path):
    with open(config_path) as f:
        cfg = yaml.safe_load(f)

    data_iter = read_jsonl(cfg["input_path"], cfg.get("sample_size"))
    orch = Orchestrator()
    orch.run(data_iter, cfg["output_path"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    args = parser.parse_args()
    main(args.config)
