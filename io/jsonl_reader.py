import orjson

def read_jsonl(path, sample_size=None):
    with open(path, "rb") as f:
        for i, line in enumerate(f):
            if sample_size and i >= sample_size:
                break
            try:
                yield orjson.loads(line)
            except:
                continue
