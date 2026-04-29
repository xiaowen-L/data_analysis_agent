from collections import defaultdict, Counter

class StatsAgent:
    def __init__(self):
        self.count = 0
        self.null_count = defaultdict(int)
        self.value_counter = defaultdict(Counter)

    def process(self, record):
        self.count += 1
        for k, v in record.items():
            if v is None:
                self.null_count[k] += 1
            elif isinstance(v, (str, int, float)):
                self.value_counter[k][v] += 1

    def get_stats(self):
        stats = {}
        for k in self.value_counter:
            stats[k] = {
                "top_values": self.value_counter[k].most_common(5),
                "null_ratio": self.null_count[k] / max(1, self.count)
            }
        return stats
