from collections import defaultdict

class AnomalyAgent:
    def __init__(self):
        self.lengths = defaultdict(list)

    def process(self, record):
        for k, v in record.items():
            if isinstance(v, (str, list)):
                self.lengths[k].append(len(v))

    def detect(self):
        anomalies = {}
        for k, vals in self.lengths.items():
            if len(vals) < 10:
                continue
            mean = sum(vals) / len(vals)
            std = (sum((x - mean) ** 2 for x in vals) / len(vals)) ** 0.5
            outliers = [x for x in vals if abs(x - mean) > 3 * std]
            if outliers:
                anomalies[k] = {
                    "mean": mean,
                    "std": std,
                    "outliers_sample": outliers[:5]
                }
        return anomalies
