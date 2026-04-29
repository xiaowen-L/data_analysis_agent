from agents.schema_agent import SchemaAgent
from agents.stats_agent import StatsAgent
from agents.anomaly_agent import AnomalyAgent
from agents.report_agent import ReportAgent

class Orchestrator:
    def __init__(self):
        self.schema_agent = SchemaAgent()
        self.stats_agent = StatsAgent()
        self.anomaly_agent = AnomalyAgent()
        self.report_agent = ReportAgent()

    def run(self, data_iter, output_path):
        for record in data_iter:
            self.schema_agent.process(record)
            self.stats_agent.process(record)
            self.anomaly_agent.process(record)

        schema = self.schema_agent.get_schema()
        stats = self.stats_agent.get_stats()
        anomalies = self.anomaly_agent.detect()

        self.report_agent.generate(schema, stats, anomalies, output_path)
