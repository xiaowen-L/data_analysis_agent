from collections import defaultdict
from utils.type_utils import detect_type

class SchemaAgent:
    def __init__(self):
        self.schema = defaultdict(set)

    def process(self, record, prefix=""):
        for k, v in record.items():
            key = f"{prefix}.{k}" if prefix else k
            self.schema[key].add(detect_type(v))

            if isinstance(v, dict):
                self.process(v, key)
            elif isinstance(v, list):
                for item in v[:3]:
                    if isinstance(item, dict):
                        self.process(item, key + "[]")

    def get_schema(self):
        return {k: list(v) for k, v in self.schema.items()}
