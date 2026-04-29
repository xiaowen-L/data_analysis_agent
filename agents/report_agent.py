import orjson

class ReportAgent:
    def generate(self, schema, stats, anomalies, output_path):
        report = {
            "schema": schema,
            "stats": stats,
            "anomalies": anomalies
        }
        with open(output_path, "wb") as f:
            f.write(orjson.dumps(report, option=orjson.OPT_INDENT_2))
